"""Offline tests for tennis_favorites.py (fake Gamma + CLOB, temp DB). Run: py test_tennis_favorites.py

Added 2026-11-30 with cut v1 (fav_cuts.py); the entry and settlement checks pin today's behaviour so the
cut can be shown not to change it.
"""

import contextlib
import io
import json
import os
import tempfile
from datetime import datetime, timedelta, timezone

import db
import tennis_favorites as tf

TOMORROW = (datetime.now(timezone.utc) + timedelta(days=1)).strftime("%Y-%m-%d")


def event(slug, p0, closed=False, title="Bogota: A vs B"):
    return {"slug": slug, "title": title, "markets": [
        {"id": f"{slug}-m", "question": title, "groupItemTitle": None, "closed": closed,
         "outcomes": '["Player A", "Player B"]', "outcomePrices": json.dumps([str(p0), str(round(1 - p0, 3))]),
         "clobTokenIds": json.dumps([f"{slug}-0", f"{slug}-1"])}]}


class Resp:
    def __init__(self, data):
        self.data = data

    def json(self):
        return self.data

    def raise_for_status(self):
        pass


def main():
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "t.sqlite3")
    a, b, c = f"atp-aaa-bbb-{TOMORROW}", f"wta-ccc-ddd-{TOMORROW}", f"atp-eee-fff-{TOMORROW}"
    events = [event(a, 0.90), event(b, 0.12),            # A at 0.90 enters; in b, Player B (0.88) enters
              event(c, 0.85), event(f"atp-doubles-x-y-{TOMORROW}", 0.90)]  # c enters; doubles never
    books, settled = {}, {}

    def fake_get(url, params=None, **kw):
        params = params or {}
        if "slug" in params:
            return Resp(settled.get(params["slug"], []))
        return Resp(events if params.get("offset", 0) == 0 else [])

    def fake_book(token):
        if token in books:
            return books[token]
        slug, idx = token.rsplit("-", 1)
        ev = next(e for e in events if e["slug"] == slug)
        p = float(json.loads(ev["markets"][0]["outcomePrices"])[int(idx)])
        return (round(p - 0.01, 2), round(p + 0.01, 2), 100, 100)

    tf.requests.get = fake_get
    tf.public_book = fake_book

    tf.log_entries(quiet=True)
    tf.log_entries(quiet=True)  # idempotent
    conn = db.get_connection()
    rows = conn.execute("SELECT slug, player, entry_ask FROM tennis_fav_trades ORDER BY id").fetchall()
    conn.close()
    assert rows == [(a, "Player A", 0.91), (b, "Player B", 0.89), (c, "Player A", 0.86)], rows

    # cut v1 (shadow exit). a: entry 0.91, trigger 0.76, bid falls to 0.60 -> cut.
    # b: entry 0.89, trigger 0.74, bid 0.80 -> no cut. c: empty book -> no cut.
    books.update({f"{a}-0": (0.60, 0.62, 100, 100), f"{b}-1": (0.80, 0.82, 100, 100), f"{c}-0": (None, None, 0, 0)})
    tf.cuts(quiet=True)
    books[f"{a}-0"] = (0.20, 0.22, 100, 100)  # falls further: the first cut stands
    tf.cuts(quiet=True)
    conn = db.get_connection()
    cut = {r[0]: r[1:] for r in conn.execute("SELECT slug, cut_at, cut_bid, cut_pnl_per_dollar, status, "
                                             "pnl_per_dollar FROM tennis_fav_trades")}
    conn.close()
    a_cut = (0.60 - 0.05 * 0.60 * 0.40 - 0.91 - 0.05 * 0.91 * 0.09) / 0.91
    assert cut[a][0] and cut[a][1] == 0.60 and abs(cut[a][2] - a_cut) < 1e-9, cut
    assert cut[a][3:] == ("open", None), cut   # the bet itself is untouched
    assert cut[b][:3] == (None, None, None) and cut[c][:3] == (None, None, None), cut
    first_cut = cut[a][:3]

    # settlement exactly as before: a's favourite recovers and wins (the cut cost money), b's favourite loses
    settled[a] = [event(a, 1.0, closed=True)]
    settled[b] = [event(b, 1.0, closed=True)]  # Player A won, so our Player B lost
    tf.settle(quiet=True)
    tf.cuts(quiet=True)  # after settlement: nothing new, the cut stays as recorded
    conn = db.get_connection()
    got = {r[0]: r[1:] for r in conn.execute("SELECT slug, status, pnl_per_dollar, cut_at, cut_bid, "
                                             "cut_pnl_per_dollar FROM tennis_fav_trades")}
    conn.close()
    a_hold = 0.09 / 0.91 - 0.05 * 0.91 * 0.09 / 0.91
    b_hold = -1 - 0.05 * 0.89 * 0.11 / 0.89
    assert got[a][0] == "won" and abs(got[a][1] - a_hold) < 1e-9 and got[a][2:] == first_cut, got
    assert got[b][0] == "lost" and abs(got[b][1] - b_hold) < 1e-9 and got[b][2:] == (None, None, None), got
    assert got[c][:2] == ("open", None), got

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        tf.report()
    text = out.getvalue()
    print(text, end="")
    hold, with_cuts = (a_hold + b_hold) / 2, (a_cut + b_hold) / 2
    assert f"holding to resolution {hold:+.2%} vs with cuts {with_cuts:+.2%} over 2 settled" in text, text
    assert "1 cut, of which 1 went on to win (cut cost money) and 0 to lose (cut saved money)" in text, text

    old_shape_db()
    print("test_tennis_favorites: all passed")


OLD_SCHEMA = """
CREATE TABLE tennis_fav_trades (
    id INTEGER PRIMARY KEY AUTOINCREMENT, logged_at TEXT NOT NULL, tour TEXT, slug TEXT NOT NULL, title TEXT,
    match_date TEXT, player TEXT NOT NULL, market_id TEXT, outcome_idx INTEGER, token_id TEXT NOT NULL UNIQUE,
    entry_ask REAL NOT NULL, fee_per_share REAL, status TEXT NOT NULL DEFAULT 'open', settled_at TEXT,
    pnl_per_dollar REAL
);
"""


def old_shape_db():
    """A ledger made before cut v1 (like the committed paper_favorites.sqlite3) upgrades in place."""
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "old.sqlite3")
    conn = db.get_connection()
    conn.executescript(OLD_SCHEMA)
    conn.execute("INSERT INTO tennis_fav_trades (logged_at, tour, slug, player, market_id, outcome_idx, token_id, "
                 "entry_ask, fee_per_share, status, settled_at, pnl_per_dollar) VALUES ('2026-11-20T00:00:00Z',"
                 "'atp','atp-a-b-2026-11-21','A','m',0,'old-1',0.90,0.0045,'lost','2026-11-22T00:00:00Z',-1.005)")
    conn.execute("INSERT INTO tennis_fav_trades (logged_at, tour, slug, player, market_id, outcome_idx, token_id, "
                 "entry_ask, fee_per_share) VALUES ('2026-11-29T00:00:00Z','wta','wta-c-d-2026-12-01','C','m2',1,"
                 "'old-2',0.93,0.0033)")
    conn.commit()
    before = conn.execute("SELECT * FROM tennis_fav_trades ORDER BY id").fetchall()
    conn.close()
    tf.public_book = lambda token: (None, None, 0.0, 0.0)   # empty book: no cut
    tf.cuts(quiet=True)
    conn = db.get_connection()
    cols = [r[1] for r in conn.execute("PRAGMA table_info(tennis_fav_trades)")]
    after = conn.execute("SELECT * FROM tennis_fav_trades ORDER BY id").fetchall()
    conn.close()
    assert cols[-3:] == ["cut_at", "cut_bid", "cut_pnl_per_dollar"], cols
    assert [r[:-3] for r in after] == before and all(r[-3:] == (None, None, None) for r in after), after
    tf.report()  # reads the upgraded table


if __name__ == "__main__":
    main()
