"""
"Cut v1": a shadow early exit for the paper favourites sleeves (tennis_, sport_, any_favorites.py).
================================================================================
Added 2026-11-30 at the owner's request ("add a thing to polymarket to just cut the bet if you want").

A cut never changes the pre-registered record. The bet stays open and settles exactly as before
(status, pnl_per_dollar and each sleeve's pass bar are untouched); the cut is written in three extra
columns beside it so holding and cutting can be compared on the same bets.

Rule, fixed 2026-11-30 before any cut was recorded:
  On every run, for each open bet with no cut yet, read the public order book of the token held.
  If the best bid is at or below entry_ask - CUT_DROP (0.15), record the cut: the time, that bid, and
  the profit per $1 staked from selling at that bid. Entry cost and entry fee are as the sleeve
  already books them (stake buys 1/entry_ask shares, fee_per_share paid on each); the sale pays the
  same fee formula, rate * bid * (1 - bid) per share, at the sleeve's own rate. No bid in the book,
  no cut. One cut per bet, the first time it triggers; later runs never move it.

  cut_pnl_per_dollar = (bid - rate * bid * (1 - bid) - entry_ask - fee_per_share) / entry_ask

What to expect: at the moment of a cut the market price is roughly a fair estimate of what the bet is
worth, so cutting should be about neutral before the spread and the exit fee, i.e. slightly negative.
The question is whether it trims the rare total losses (-100%) by more than it gives up on the bets
that recover. The bot only looks when the workflow runs (a few times a day at best), so the recorded
bid can be far below the trigger: a match can go from 0.90 to 0.10 between two runs.

What history says (fav_tide_study.py, reports/fav_tide_results.md, run the same evening on a random 1,305 of
the 9,418 backtest bets, hourly prices): this rule would have cost money. Holding returned -1.3% per dollar,
cutting -8.0%, a difference of -6.7 points (95% interval -8.4 to -5.1). 448 bets were cut and 340 of them
went on to win: most dips recover. That check looked every hour, where the live bot looks a few times a day,
so the live record may differ; it is kept as a shadow column for that reason, and nothing acts on it.
"""

import requests

CUT_DROP = 0.15          # cut v1 trigger: best bid <= entry_ask - CUT_DROP
EPS = 1e-9               # float slack so a bid exactly on the trigger counts
CUT_COLUMNS = (("cut_at", "TEXT"), ("cut_bid", "REAL"), ("cut_pnl_per_dollar", "REAL"))
# for the CREATE TABLE statements of new databases
CUT_COLUMNS_SQL = ",\n    ".join(f"{name} {kind}" for name, kind in CUT_COLUMNS)


def ensure_cut_columns(conn, table):
    """Add the cut columns to an existing table that predates them (in place, no row is touched)."""
    have = {r[1] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    added = [name for name, _ in CUT_COLUMNS if name not in have]
    for name, kind in CUT_COLUMNS:
        if name not in have:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {name} {kind}")
    if added:
        conn.commit()
    return added


def cut_pnl(entry_ask, fee_per_share, bid, rate):
    """Profit per $1 staked from selling at `bid`, after the entry fee and the same fee formula on the sale."""
    sale_fee = rate * bid * (1 - bid)
    return (bid - sale_fee - entry_ask - (fee_per_share or 0.0)) / entry_ask


def record_cuts(conn, table, book, now_iso, rate=None, rate_column=None):
    """
    Apply cut v1 to every open, uncut bet in `table`. `book(token)` returns (bid, ask, ask_size, bid_size)
    like polymarket_exec.public_book. The fee rate is the constant `rate`, or the row's `rate_column`.
    Returns the number of cuts recorded on this run.
    """
    ensure_cut_columns(conn, table)
    cols = "id, token_id, entry_ask, fee_per_share" + (f", {rate_column}" if rate_column else "")
    rows = conn.execute(f"SELECT {cols} FROM {table} WHERE status='open' AND cut_at IS NULL").fetchall()
    n = 0
    for row in rows:
        pid, token, ask, fee = row[:4]
        r = row[4] if rate_column else rate
        try:
            bid = book(token)[0]
        except (requests.RequestException, ValueError, KeyError, TypeError):
            continue
        if bid is None or ask is None or bid > ask - CUT_DROP + EPS:
            continue
        n += conn.execute(f"UPDATE {table} SET cut_at=?, cut_bid=?, cut_pnl_per_dollar=? "
                          f"WHERE id=? AND cut_at IS NULL",
                          (now_iso, bid, cut_pnl(ask, fee, bid, r or 0.0), pid)).rowcount
    conn.commit()
    return n


def cut_lines(rows):
    """
    rows: (status, pnl_per_dollar, cut_pnl_per_dollar) for settled won/lost bets.
    Returns report lines comparing holding to resolution with cuts applied.
    """
    rows = [r for r in rows if r[0] in ("won", "lost") and r[1] is not None]
    if not rows:
        return [f"cut v1 (bid <= entry - {CUT_DROP:.2f}, shadow): no settled bets yet"]
    n = len(rows)
    hold = sum(r[1] for r in rows) / n
    with_cuts = sum(r[2] if r[2] is not None else r[1] for r in rows) / n
    cut = [r for r in rows if r[2] is not None]
    won_after = sum(1 for r in cut if r[0] == "won")
    lost_after = len(cut) - won_after
    return [f"cut v1 (bid <= entry - {CUT_DROP:.2f}, shadow): mean ROI holding to resolution {hold:+.2%} "
            f"vs with cuts {with_cuts:+.2%} over {n} settled; {len(cut)} cut, of which {won_after} went on to "
            f"win (cut cost money) and {lost_after} to lose (cut saved money)"]
