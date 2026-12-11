# Daily review

One entry per trading day: what happened, why, and what was changed. Written by the daily review routine
(first entry by hand, 2026-11-23). The routine may repair plumbing; it never changes the trading rules.

## 2026-11-23

- Equity $97,628 at the close ($97,939 logged at 15:30), up 2.8% on the day. The bot ended the day about 96% in stocks.
- What went wrong: the buy orders queued on Saturday filled at Monday's open, after the gap, about 8% above Friday's
  closes. Cause: a forced run sent market orders while the market was shut. Fixed: a forced run no longer trades when
  the market is closed.
- Also repaired: track.py compared the account with the retired cut-loss model. It now compares with the book the bot
  actually holds.
- Changed by decision, not as a repair: trend tilt on; monthly self-review added; neural network added as a
  challenger (it failed its test and is not live).
- test_monitor.py and test_model.py pass. One session is on the missed list (2026-11-19).

## 2026-11-24

- Equity $96,045 at 15:30, down 1.9% on the day ($97,939 on 11-23); about 98% in stocks; regime risk-off; 4.0% below the $100,000 peak.
- Today's session is logged and rebalanced; the missed list did not grow (still only 2026-11-19).
- No code change to the order or logging path since the last review; the owner's commits were research studies, the network lab and workflow additions, not repairs.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so the model side of track.py reads 0% (live +1.01% over 2 days). Not a defect.
- Nothing to fix.

## 2026-11-25

- Equity $94,624 at 15:30, down 1.5% on the day ($96,045 on 11-24); about 97% in stocks; regime risk-off; 5.4% below the $100,000 peak (dd_tier still 0).
- Today's session is logged and rebalanced; the missed list did not grow (still only 2026-11-19). Only the bots' own commits in the last 36 hours.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so the model side of track.py reads 0% (live -0.48% over 3 days). Not a defect.
- Nothing to fix.

## 2026-11-26

- US market closed for Thanksgiving; no session, no row expected (last row 2026-11-25, $94,624). Missed list unchanged.

## 2026-11-27

- Half day (close 13:00 ET). No session row: the bot did not trade, last row stays 2026-11-25 ($94,624, about 97% in stocks, risk-off). The missed list will add 2026-11-27 at the next session (monitor.py records misses only when the market is open).
- Why: a pre-market news-watch trigger started loop_monitor.py at 04:06 ET. It waited for the open in 5-minute steps, used up its 5h40 budget, hit DEADLINE at 09:51 ET and exited. The concurrency group held the market-day triggers behind it, and the next run fired at 14:11 ET, after the close. On 11-24 and 11-25 the same early start happened, but a later trigger still covered 15:30. On a half day nothing did.
- Fixed: loop_monitor.py waits for the open only when it is at most 75 minutes away. An earlier start takes one snapshot and exits, which leaves the job budget to a trigger nearer the open. Test added in test_monitor.py; it fails without the change.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -0.48% over 3 days).
- Idea, not acted on: monitor.py could also record a missed session after the close, so the missed list grows on the day itself.

## 2026-11-30

- No session row for today: last row stays 2026-11-25 ($94,624, about 97% in stocks, risk-off). Not traded on 11-27 or 11-30. state.json in the repo is still from 11-27 (missed list only shows 2026-11-19), because no run state has reached GitHub since then.
- Why, part 1: GitHub cron fired no monitor start in the 12:17-20:17 UTC market window today (only 03:43 and 09:00 UTC, then a manual run at 22:34 UTC after the close). That is GitHub's best-effort scheduling, not code.
- Why, part 2 (code defect): signals/prediction_markets.csv grows by ~1 MB each pass and reached 100 MiB on 11-27. Every push since then (last good one 11-27 13:35 UTC) was rejected by GitHub ("exceeds 100.00 MB"), and the job still reported success. So no state, equity row or missed date from any run would have been saved, even if a run had traded.
- Fixed: signals.py now drops the oldest snapshot rows once the file passes 90 MB, cutting it to 75 MB (older rows stay in git history). Test added in test_monitor.py; it fails without the change. Side effect: scorecard.ipo() only sees the markets still in the file.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -0.48% over 3 days).
- Idea, not acted on: loop_monitor.py should fail the job when its git push is rejected, so a blocked push shows up red instead of green.

## 2026-12-01

- Equity $98,690 at 15:30, up 4.3% since the last logged session ($94,624 on 11-25); about 95% in stocks; regime risk-off; 1.3% below the $100,000 peak (dd_tier 0).
- Today's session is logged and rebalanced. The missed list grew to 2026-11-19, 11-27 and 11-30: the two new dates are the sessions explained in the 11-27 and 11-30 entries, now recorded as expected. Only the bots' own "monitor state" commits in the last 36 hours.
- Pushes work again: signals/prediction_markets.csv is about 78 MB after yesterday's trim, so state and today's equity row reached GitHub.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live +3.79% over 4 days; the 4.30% "gap" on 12-01 is just the live move against a model read as 0%).
- Nothing to fix.

## 2026-12-02

- Equity $98,581 at 15:30, down $109 (-0.11%) on the day; about 96% in stocks; regime risk-off; 1.4% below the $100,000 peak (dd_tier 0).
- Today's session is logged and rebalanced. The missed list is unchanged (2026-11-19, 11-27, 11-30). Only the bots' own "monitor state" commits in the last 36 hours; signals/prediction_markets.csv is about 73 MB, so the size cap is holding and pushes go through.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live +3.68% over 5 days).
- Nothing to fix.

## 2026-12-03

- Equity $98,043 at 15:30, down $538 (-0.55%) on the day; about 95% in stocks; regime risk-off; 2.0% below the $100,000 peak (dd_tier 0).
- Today's session is logged and rebalanced. The missed list is unchanged (2026-11-19, 11-27, 11-30). Only the bots' own "monitor state" and "network forward record" commits in the last 36 hours.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live +3.11% over 6 days).
- Nothing to fix.

## 2026-12-04

- Equity $94,845 at 15:30, down $3,199 (-3.26%) on the day; about 95% in stocks; regime risk-off; 5.2% below the $100,000 peak.
- Today's session is logged and rebalanced. The missed list is unchanged (2026-11-19, 11-27, 11-30). Only the bots' own "monitor state" commits in the last 36 hours; signals/prediction_markets.csv is about 81 MB, under the 90 MB cap.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -0.25% over 7 days). The day's loss could not be checked against QQQ from here; nothing in the files points to a plumbing error.
- Nothing to fix.

## 2026-12-07

- No session row for today (Monday, market open): last row stays 2026-12-04 ($94,845, about 95% in stocks, risk-off). state.json still says rebalanced 2026-12-04; the missed list is unchanged (2026-11-19, 11-27, 11-30) because no monitor pass has run since to record today.
- Why: no "monitor state" commit reached GitHub after 08:58 UTC (the hourly 09-11:47 pre-market passes and the whole 12:17-20:17 UTC market window are absent), while the separate daily.yml job pushed fine at 14:02 UTC, so pushes work and the snapshot file is 82 MB, under the 90 MB cap. Either GitHub fired no monitor run, or one run hung and held the concurrency group. This session's GitHub API access is refused (403 from the proxy), so the Actions run list could not be read to tell which; no code changed in the last 36 hours other than the bots' own commits.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -0.25% over 7 days).
- Nothing changed: the cause is not visible from here, so no code fix.
- Idea, not acted on: yfinance downloads in monitor.py have no timeout of their own; a hung download would block the job until its 355-minute timeout and queue every later monitor start behind it. Check today's Actions log for a run stuck in "Monitor loop".

## 2026-12-08

- Equity $94,736 at 15:30, down $109 (-0.11%) from the last logged session (2026-12-04); about 96% in stocks; regime risk-off; 5.3% below the $100,000 peak.
- Today's session is logged and rebalanced (state.json rebalanced 2026-12-08). The missed list grew by 2026-12-07, yesterday's absent session already described in that entry; no new miss today. Monitor passes are committing every few minutes again through the market window, and only the bots' own "monitor state" commits appear in the local history (this clone is shallow from 17:47 UTC and the GitHub API is refused here, so earlier commits today could not be listed). signals/prediction_markets.csv is about 83 MB, under the 90 MB cap.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -0.37% over 8 days).
- Nothing to fix; the cause of the 2026-12-07 gap is still not visible from here.

## 2026-12-09

- Equity $92,900 at 15:30, down $1,836 (-1.94%) on the day; about 95% in stocks; regime risk-off; 7.1% below the $100,000 peak.
- Today's session is logged and rebalanced (state.json rebalanced 2026-12-09). The missed list is unchanged (2026-11-19, 11-27, 11-30, 12-07). Only the bots' own "monitor state", "daily state" and "network forward record" commits in the last 36 hours; signals/prediction_markets.csv is about 83 MB, under the 90 MB cap.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -2.30% over 9 days).
- Nothing to fix.

## 2026-12-10

- Equity $91,843 at 15:30, down $1,057 (-1.14%) on the day; about 95% in stocks; regime risk-off; 8.2% below the $100,000 peak.
- Today's session is logged and rebalanced (state.json rebalanced 2026-12-10). The missed list is unchanged (2026-11-19, 11-27, 11-30, 12-07). Only the bots' own "monitor state" commits in the last 36 hours (this clone is shallow, so its root commit lists every file; no code commits on top of it); signals/prediction_markets.csv is about 86 MB, under the 90 MB cap.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -3.41% over 10 days).
- Nothing to fix.

## 2026-12-11

- Equity $92,519 at 15:30, up $675 (+0.74%) on the day; about 94% in stocks; regime risk-off; 7.5% below the $100,000 peak.
- Today's session is logged and rebalanced (state.json rebalanced 2026-12-11). The missed list is unchanged (2026-11-19, 11-27, 11-30, 12-07). Only the bots' own "monitor state" commits in the last 36 hours; signals/prediction_markets.csv is about 79 MB, under the 90 MB cap.
- test_monitor.py passes. test_model.py and track.py could not get prices: this sandbox is refused by Yahoo Finance (403), so they are not counted as defects (track.py: live -2.70% over 11 days).
- Nothing to fix.
