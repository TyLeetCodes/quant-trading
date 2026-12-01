"""Offline tests for any_favorites.py (fake Gamma + CLOB, temp DB). Run: py test_any_favorites.py"""

import contextlib
import io
import json
import os
import tempfile
from datetime import datetime, timedelta, timezone

import db
import any_favorites as af

NOW = datetime.now(timezone.utc)


def mk(mid, p_yes, days=14, vol=50_000, tags=("politics",), fee_type="politics_fees", rate=0.04,
       source="https://official.example.gov", desc="Resolves per the official results.", q=None):
    return {"id": mid, "slug": mid, "question": q or f"Will {mid} happen?", "closed": False,
            "endDate": (NOW + timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ"), "volumeNum": vol,
            "outcomes": '["Yes", "No"]', "outcomePrices": json.dumps([str(p_yes), str(round(1 - p_yes, 3))]),
            "clobTokenIds": json.dumps([f"{mid}-Y", f"{mid}-N"]), "tags": [{"slug": t} for t in tags],
            "feeType": fee_type, "feeSchedule": {"rate": rate} if rate is not None else None,
            "resolutionSource": source, "description": desc}


class Resp:
    def __init__(self, data, code=200):
        self.data, self.status_code = data, code

    def json(self):
        return self.data

    def raise_for_status(self):
        pass


def main():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "t.sqlite3")
    markets = [
        mk("yes-fav", 0.93),                                   # enters YES
        mk("no-fav", 0.05),                                    # enters NO (priced 0.95)
        mk("geo", 0.92, tags=("geopolitics",), rate=None),     # enters, fee 0 by category fallback
        mk("too-soon", 0.93, days=3),                          # < 7 days left
        mk("too-far", 0.93, days=45),                          # > 30 days left
        mk("thin", 0.93, vol=5_000),                           # volume < $10k
        mk("sport", 0.93, tags=("sports",), fee_type="sports_fees_v3"),
        mk("btc", 0.93, tags=("crypto",), fee_type="crypto_fees_v2"),
        mk("stock", 0.93, tags=("finance",), fee_type="finance_prices_fees", q="Will NVDA close above $200?"),
        mk("subj", 0.93, source="", desc="The primary resolution source for this market will be a consensus of "
                                         "credible reporting."),
        mk("nosrc", 0.93, source="", desc="Resolves Yes if it happens."),
        mk("wide", 0.93),                                      # spread 0.05 > 0.03
        mk("mid", 0.60),                                       # no side in range
    ]
    books = {"wide-Y": (0.89, 0.94, 100, 100)}
    resolved = {}

    def fake_get(url, params=None, **kw):
        if "/markets/" in url:
            mid = url.rsplit("/", 1)[1]
            return Resp(resolved.get(mid, {"closed": False}))
        return Resp(markets if (params or {}).get("offset", 0) == 0 else [])

    def fake_book(token):
        if token in books:
            return books[token]
        m = next(m for m in markets if token in m["clobTokenIds"])
        p = float(json.loads(m["outcomePrices"])[0 if token.endswith("-Y") else 1])
        return (round(p - 0.01, 3), round(p + 0.01, 3), 100, 100)

    af.requests.get = fake_get
    af.public_book = fake_book

    af.log_entries(quiet=True)
    af.log_entries(quiet=True)  # idempotent
    conn = db.get_connection()
    rows = conn.execute("SELECT market_id, side, entry_ask, fee_rate, category FROM any_fav_trades ORDER BY id").fetchall()
    assert rows == [("yes-fav", "Yes", 0.94, 0.04, "politics"), ("no-fav", "No", 0.96, 0.04, "politics"),
                    ("geo", "Yes", 0.93, 0.0, "geopolitics")], rows
    skips = dict(conn.execute("SELECT market_id, reason FROM any_fav_skips").fetchall())
    assert skips == {"subj": "subjective wording", "nosrc": "no official source named"}, skips
    conn.close()

    # cut v1 (shadow exit). yes-fav entered at 0.94 (rate 0.04): bid exactly on the trigger 0.79 -> cut.
    # geo entered at 0.93 (rate 0): bid 0.80 is above its 0.78 trigger -> no cut. no-fav: empty book -> no cut.
    books.update({"yes-fav-Y": (0.79, 0.81, 100, 100), "geo-Y": (0.80, 0.82, 100, 100),
                  "no-fav-N": (None, None, 0.0, 0.0)})
    af.cuts(quiet=True)
    books["yes-fav-Y"] = (0.50, 0.52, 100, 100)  # falls further: the first cut stands
    af.cuts(quiet=True)
    conn = db.get_connection()
    cut = {r[0]: r[1:] for r in conn.execute("SELECT market_id, cut_at, cut_bid, cut_pnl_per_dollar, status, "
                                             "pnl_per_dollar FROM any_fav_trades")}
    conn.close()
    yes_cut = (0.79 - 0.04 * 0.79 * 0.21 - 0.94 - 0.04 * 0.94 * 0.06) / 0.94
    assert cut["yes-fav"][0] and cut["yes-fav"][1] == 0.79 and abs(cut["yes-fav"][2] - yes_cut) < 1e-9, cut
    assert cut["yes-fav"][3:] == ("open", None), cut   # the bet itself is untouched
    assert cut["geo"][:3] == (None, None, None) and cut["no-fav"][:3] == (None, None, None), cut
    first_cut = cut["yes-fav"][:3]

    # settlement: YES favourite wins; NO favourite loses (YES resolved 1); geo still unresolved
    resolved["yes-fav"] = {"closed": True, "outcomePrices": '["1", "0"]'}
    resolved["no-fav"] = {"closed": True, "outcomePrices": '["1", "0"]'}
    resolved["geo"] = {"closed": True, "outcomePrices": '["0.6", "0.4"]'}  # closed, not final: stays open
    af.settle(quiet=True)
    conn = db.get_connection()
    got = {r[0]: (r[1], r[2]) for r in conn.execute("SELECT market_id, status, pnl_per_dollar FROM any_fav_trades")}
    conn.close()
    assert got["geo"] == ("open", None)
    assert got["yes-fav"][0] == "won" and abs(got["yes-fav"][1] - (0.06 / 0.94 - 0.04 * 0.94 * 0.06 / 0.94)) < 1e-9
    assert got["no-fav"][0] == "lost" and abs(got["no-fav"][1] - (-1 - 0.04 * 0.96 * 0.04 / 0.96)) < 1e-9

    # the cut survives settlement unchanged; another run adds nothing
    af.cuts(quiet=True)
    conn = db.get_connection()
    assert conn.execute("SELECT cut_at, cut_bid, cut_pnl_per_dollar FROM any_fav_trades WHERE market_id='yes-fav'"
                        ).fetchone() == first_cut
    assert conn.execute("SELECT COUNT(*) FROM any_fav_trades WHERE cut_at IS NOT NULL").fetchone()[0] == 1
    conn.close()

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        af.report()
    text = out.getvalue()
    print(text, end="")
    yes_hold = 0.06 / 0.94 - 0.04 * 0.94 * 0.06 / 0.94
    no_hold = -1 - 0.04 * 0.96 * 0.04 / 0.96
    hold, with_cuts = (yes_hold + no_hold) / 2, (yes_cut + no_hold) / 2
    assert f"holding to resolution {hold:+.2%} vs with cuts {with_cuts:+.2%} over 2 settled" in text, text
    assert "1 cut, of which 1 went on to win (cut cost money) and 0 to lose (cut saved money)" in text, text

    old_shape_db()
    print("test_any_favorites: all passed")


OLD_SCHEMA = """
CREATE TABLE any_fav_trades (
    id INTEGER PRIMARY KEY AUTOINCREMENT, logged_at TEXT NOT NULL, category TEXT, slug TEXT, question TEXT,
    end_date TEXT, side TEXT NOT NULL, market_id TEXT NOT NULL, outcome_idx INTEGER, token_id TEXT NOT NULL UNIQUE,
    entry_ask REAL NOT NULL, fee_rate REAL, fee_per_share REAL, volume REAL,
    status TEXT NOT NULL DEFAULT 'open', settled_at TEXT, pnl_per_dollar REAL
);
CREATE TABLE any_fav_skips (
    token_id TEXT PRIMARY KEY, logged_at TEXT NOT NULL, market_id TEXT, question TEXT, reason TEXT NOT NULL
);
"""


def old_shape_db():
    """A ledger made before cut v1 (like the committed paper_favorites.sqlite3) upgrades in place."""
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "old.sqlite3")
    conn = db.get_connection()
    conn.executescript(OLD_SCHEMA)
    conn.execute("INSERT INTO any_fav_trades (logged_at, category, slug, question, end_date, side, market_id, "
                 "outcome_idx, token_id, entry_ask, fee_rate, fee_per_share, volume, status, settled_at, "
                 "pnl_per_dollar) VALUES ('2026-11-20T00:00:00Z','politics','s','Q?','2026-12-01T00:00:00Z','Yes',"
                 "'m1',0,'old-1',0.93,0.04,0.0026,20000,'won','2026-12-01T01:00:00Z',0.0725)")
    conn.execute("INSERT INTO any_fav_trades (logged_at, category, side, market_id, outcome_idx, token_id, "
                 "entry_ask, fee_rate, fee_per_share) VALUES ('2026-11-21T00:00:00Z','tech','No','m2',1,'old-2',"
                 "0.95,0.04,0.0019)")
    conn.execute("INSERT INTO any_fav_skips VALUES ('tok','2026-11-21T00:00:00Z','m3','Q3?','subjective wording')")
    conn.commit()
    before = conn.execute("SELECT * FROM any_fav_trades ORDER BY id").fetchall()
    conn.close()
    af.public_book = lambda token: (None, None, 0.0, 0.0)   # empty book: no cut
    af.cuts(quiet=True)
    conn = db.get_connection()
    cols = [r[1] for r in conn.execute("PRAGMA table_info(any_fav_trades)")]
    after = conn.execute("SELECT * FROM any_fav_trades ORDER BY id").fetchall()
    skips = conn.execute("SELECT COUNT(*) FROM any_fav_skips").fetchone()[0]
    conn.close()
    assert cols[-3:] == ["cut_at", "cut_bid", "cut_pnl_per_dollar"], cols
    assert [r[:-3] for r in after] == before and all(r[-3:] == (None, None, None) for r in after), after
    assert skips == 1
    af.report()  # reads the upgraded table


if __name__ == "__main__":
    main()
