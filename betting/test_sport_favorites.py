"""Offline tests for sport_favorites.py (fakes for Gamma + CLOB, temp DB). Run: py test_sport_favorites.py"""

import contextlib
import io
import json
import os
import tempfile
from datetime import datetime, timedelta, timezone

import db
import sport_favorites as sf

NOW = datetime.now(timezone.utc)


def _gst(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S+00")


def soccer_event(slug, home_p, start, draw_p=0.10, away_p=0.05):
    def mk(mid, title, p):
        return {"id": mid, "sportsMarketType": "moneyline", "groupItemTitle": title, "closed": False,
                "outcomes": '["Yes", "No"]', "outcomePrices": json.dumps([str(p), str(1 - p)]),
                "clobTokenIds": json.dumps([f"{mid}-Y", f"{mid}-N"]), "gameStartTime": start}
    return {"slug": slug, "title": "Home vs. Away", "markets": [
        mk(f"{slug}-h", "Home FC", home_p), mk(f"{slug}-d", "Draw (Home FC vs. Away FC)", draw_p),
        mk(f"{slug}-a", "Away FC", away_p)]}


def nba_event(slug, fav_p, start):
    return {"slug": slug, "title": "Dogs vs. Favs", "markets": [
        {"id": f"{slug}-ml", "sportsMarketType": "moneyline", "groupItemTitle": None, "closed": False,
         "outcomes": '["Dogs", "Favs"]', "outcomePrices": json.dumps([str(1 - fav_p), str(fav_p)]),
         "clobTokenIds": json.dumps([f"{slug}-0", f"{slug}-1"]), "gameStartTime": start},
        {"id": f"{slug}-sp", "sportsMarketType": "spreads", "groupItemTitle": "Spread -9.5", "closed": False,
         "outcomes": '["Favs", "Dogs"]', "outcomePrices": '["0.96", "0.04"]',
         "clobTokenIds": json.dumps([f"{slug}-s0", f"{slug}-s1"]), "gameStartTime": start}]}


class Resp:
    def __init__(self, data):
        self.data = data

    def json(self):
        return self.data

    def raise_for_status(self):
        pass


def main():
    tmp = tempfile.mkdtemp()
    db.DB_PATH = os.path.join(tmp, "t.sqlite3")
    later = _gst(NOW + timedelta(hours=5))
    soon = _gst(NOW + timedelta(minutes=10))
    events = [
        soccer_event("epl-hom-awa-2026-11-21", 0.85, later),     # enters Home FC YES
        soccer_event("epl-low-awa-2026-11-21", 0.75, later),     # 0.75: below the frozen 0.80 floor
        soccer_event("epl-soo-awa-2026-11-21", 0.85, soon),      # < 30 min to start
        soccer_event("epl-unk-awa-2026-11-21", 0.85, None),      # unknown start
        soccer_event("isp-hom-awa-2026-11-21", 0.85, later),     # league not in the frozen list
        soccer_event("lal-gap-awa-2026-11-21", 0.85, later),     # gaping book
        soccer_event("bun-drw-awa-2026-11-21", 0.05, later, draw_p=0.85),  # draw priced high: never bought
        nba_event("nba-dog-fav-2026-11-21", 0.90, later),        # enters Favs
        nba_event("nba-mid-fav-2026-11-21", 0.80, later),        # 0.80: below NBA floor
        nba_event("nhl-dog-fav-2026-11-21", 0.93, later),        # exploratory group: enters
        nba_event("nfl-dog-fav-2026-11-21", 0.98, later),        # 0.98: above the 0.97 cap
    ]
    books = {"lal-gap-awa-2026-11-21-h-Y": (0.70, 0.86, 100, 100)}
    settled_events = {}

    def fake_get(url, params=None, **kw):
        if "slug" in (params or {}):
            return Resp(settled_events.get(params["slug"], []))
        return Resp(events if params.get("offset", 0) == 0 else [])

    def fake_book(token):
        if token in books:
            return books[token]
        p = next(float(json.loads(m["outcomePrices"])[i]) for e in events for m in e["markets"]
                 for i, t in enumerate(json.loads(m["clobTokenIds"])) if t == token)
        return (round(p - 0.01, 2), round(p + 0.01, 2), 100, 100)

    sf.requests.get = fake_get
    sf.public_book = fake_book

    # sanity on what the generic discovery filter keeps
    assert {e["slug"] for e in sf.game_events(NOW)} == {e["slug"] for e in events} - {"isp-hom-awa-2026-11-21"}

    sf.log_entries(quiet=True)
    conn = db.get_connection()
    rows = conn.execute("SELECT tour, league, player, token_id, entry_ask FROM sport_fav_trades ORDER BY id").fetchall()
    assert rows == [("soccer", "epl", "Home FC", "epl-hom-awa-2026-11-21-h-Y", 0.86),
                    ("nba", "nba", "Favs", "nba-dog-fav-2026-11-21-1", 0.91),
                    ("other", "nhl", "Favs", "nhl-dog-fav-2026-11-21-1", 0.94)], rows
    conn.close()

    # idempotent: a second pass enters nothing new
    sf.log_entries(quiet=True)
    conn = db.get_connection()
    assert conn.execute("SELECT COUNT(*) FROM sport_fav_trades").fetchone()[0] == 3
    conn.close()

    # cut v1 (shadow exit). NBA favourite entered at 0.91 (trigger 0.76): bid falls to 0.70 -> one cut.
    # Soccer favourite at 0.86 (trigger 0.71) bids 0.85 -> no cut. NHL favourite: empty book -> no cut.
    books.update({"nba-dog-fav-2026-11-21-1": (0.70, 0.72, 100, 100),
                  "nhl-dog-fav-2026-11-21-1": (None, None, 0.0, 0.0)})
    sf.cuts(quiet=True)
    books["nba-dog-fav-2026-11-21-1"] = (0.40, 0.42, 100, 100)  # falls further: the first cut stands
    sf.cuts(quiet=True)
    conn = db.get_connection()
    cut = {r[0]: r[1:] for r in conn.execute("SELECT league, cut_at, cut_bid, cut_pnl_per_dollar, status, "
                                             "pnl_per_dollar FROM sport_fav_trades")}
    conn.close()
    nba_cut = (0.70 - 0.05 * 0.70 * 0.30 - 0.91 - 0.05 * 0.91 * 0.09) / 0.91
    assert cut["nba"][0] and cut["nba"][1] == 0.70 and abs(cut["nba"][2] - nba_cut) < 1e-9, cut
    assert cut["nba"][3:] == ("open", None), cut          # the bet itself is untouched
    assert cut["epl"][:3] == (None, None, None) and cut["nhl"][:3] == (None, None, None), cut
    first_cut = cut["nba"][:3]

    # settlement: soccer favourite wins, NBA favourite loses
    s = soccer_event("epl-hom-awa-2026-11-21", 1.0, later)
    s["markets"][0]["closed"] = True
    n = nba_event("nba-dog-fav-2026-11-21", 0.0, later)  # Favs resolved 0
    n["markets"][0]["closed"] = True
    settled_events.update({s["slug"]: [s], n["slug"]: [n]})
    sf.settle(quiet=True)
    conn = db.get_connection()
    res = dict(conn.execute("SELECT league, pnl_per_dollar FROM sport_fav_trades").fetchall())
    st = dict(conn.execute("SELECT league, status FROM sport_fav_trades").fetchall())
    conn.close()
    fee = 0.05 * 0.86 * 0.14
    assert st == {"epl": "won", "nba": "lost", "nhl": "open"}, st
    assert abs(res["epl"] - ((1 - 0.86) / 0.86 - fee / 0.86)) < 1e-9
    assert abs(res["nba"] - (-1 - 0.05 * 0.91 * 0.09 / 0.91)) < 1e-9

    # the cut survives settlement unchanged, and a run after settlement records nothing new
    sf.cuts(quiet=True)
    conn = db.get_connection()
    assert conn.execute("SELECT cut_at, cut_bid, cut_pnl_per_dollar FROM sport_fav_trades WHERE league='nba'"
                        ).fetchone() == first_cut
    assert conn.execute("SELECT COUNT(*) FROM sport_fav_trades WHERE cut_at IS NOT NULL").fetchone()[0] == 1
    conn.close()

    # pass bar
    assert sf.group_stats([0.05] * 299 + [0.06])[-1] is True
    assert sf.group_stats([0.05] * 299)[-1] is False                     # n < 300
    assert sf.group_stats([-0.05] * 150 + [0.2] * 150)[-1] is False      # first half negative
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        sf.report()
    text = out.getvalue()
    print(text, end="")
    hold_nba = -1 - 0.05 * 0.91 * 0.09 / 0.91
    assert f"holding to resolution {hold_nba:+.2%} vs with cuts {nba_cut:+.2%}" in text, text
    assert "1 cut, of which 0 went on to win (cut cost money) and 1 to lose (cut saved money)" in text, text

    old_shape_db()
    print("test_sport_favorites: all passed")


OLD_SCHEMA = """
CREATE TABLE sport_fav_trades (
    id INTEGER PRIMARY KEY AUTOINCREMENT, logged_at TEXT NOT NULL, tour TEXT, slug TEXT NOT NULL, title TEXT,
    match_date TEXT, player TEXT NOT NULL, market_id TEXT, outcome_idx INTEGER, token_id TEXT NOT NULL UNIQUE,
    entry_ask REAL NOT NULL, fee_per_share REAL, status TEXT NOT NULL DEFAULT 'open', settled_at TEXT,
    pnl_per_dollar REAL, league TEXT
);
"""


def old_shape_db():
    """A ledger made before cut v1 (like the committed paper_favorites.sqlite3) upgrades in place."""
    db.DB_PATH = os.path.join(tempfile.mkdtemp(), "old.sqlite3")
    conn = db.get_connection()
    conn.executescript(OLD_SCHEMA)
    conn.execute("INSERT INTO sport_fav_trades (logged_at, tour, slug, player, market_id, outcome_idx, token_id, "
                 "entry_ask, fee_per_share, status, settled_at, pnl_per_dollar, league) VALUES "
                 "('2026-11-20T00:00:00Z','nba','nba-a-b-2026-11-21','Favs','m',1,'old-1',0.90,0.0045,'won',"
                 "'2026-11-22T00:00:00Z',0.1061,'nba')")
    conn.execute("INSERT INTO sport_fav_trades (logged_at, tour, slug, player, market_id, outcome_idx, token_id, "
                 "entry_ask, fee_per_share, league) VALUES "
                 "('2026-11-20T00:00:00Z','soccer','epl-a-b-2026-11-29','Home','m2',0,'old-2',0.85,0.006,'epl')")
    conn.commit()
    before = conn.execute("SELECT * FROM sport_fav_trades ORDER BY id").fetchall()
    conn.close()
    sf.public_book = lambda token: (None, None, 0.0, 0.0)   # empty book: no cut
    sf.cuts(quiet=True)
    conn = db.get_connection()
    cols = [r[1] for r in conn.execute("PRAGMA table_info(sport_fav_trades)")]
    after = conn.execute("SELECT * FROM sport_fav_trades ORDER BY id").fetchall()
    conn.close()
    assert cols[-3:] == ["cut_at", "cut_bid", "cut_pnl_per_dollar"], cols
    assert [r[:-3] for r in after] == before and all(r[-3:] == (None, None, None) for r in after), after
    sf.report()  # reads the upgraded table


if __name__ == "__main__":
    main()
