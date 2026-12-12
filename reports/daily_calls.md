# Daily calls: what the machine predicted and what came true

Updated after the close on 2026-12-11. Rules "v4 2026-11-23", written in daily_calls.py before the first call. It never trades.

Each day after the close the machine ranks the S&P 500 stocks for three horizons. The top third is *favoured*, the bottom third *avoided*. A call is **right** if favoured did better than avoided, measured from the next morning's open (the first price anyone could trade at) and before trading costs. Moves that the whole market or a whole sector made are taken out first, so a call is about what is particular to each stock.

**Shock watch:** 2 market-wide shock days in the last 21 sessions (latest 2026-11-23, +4.7%). After a shock the market's moves have run about twice their normal size for a month, in either direction, and the direction has not been predictable. Nothing here acts on it; reports/news_stop_odds.md shows what holding half the book after a shock would have done. **How sharp the instrument is:** over next 21 sessions one day's ranking score wobbles by 0.116. If the 503 stocks moved independently it would be 0.045, so the list carries the information of about 74 independent stocks (about 28 before the market and the sectors were taken out).

The entries:

- **The learner**: all the price patterns combined, with near-copies sharing one weight. It speaks only when the whole crowd of patterns beats luck; otherwise "no view".
- **The trend ranking**: a plain 12-month trend. The yardstick.
- **The trend on calm days**: the same trend, standing aside while its own bet has been wilder than usual.
- **Busy month, quiet month**: last month's winners keep going if they traded unusually heavily, and turn back if they were quiet.
- **Earnings surprise**: stocks that beat the earnings forecast at their latest report, for 63 sessions after it.
- **About to report**: stocks due to report earnings within about a week.
- **Profitability**: companies with more gross profit per dollar of assets, as first reported.

## The fast answer: each entry's record on the past

Every fifth session since 2019 each call was rebuilt with only what was known that day, among the companies that were in the index that day (dead ones included), then checked against what followed. Only calls that do not overlap are counted. "A coin gets" is the range pure luck lands in 19 times out of 20. An entry **passes** if it was right more often than a coin would be 19 times in 20 and its average gap is clearly above zero (t of 2 or more). Several entries are read here, so one narrow pass can be luck.

| Board | Horizon | Who | Calls | Right | A coin gets | Favoured minus avoided | t | Its worst 5% of calls | Past test |
|---|---|---|---|---|---|---|---|---|---|
| market | next 21 sessions (official) | learner | 0 | | | | | | never had a view |
| market | next 21 sessions (official) | trend ranking | 74 | 41 (55%) | 29 to 45 | +0.05% | +0.2 | -6.64% | yardstick |
| market | next 21 sessions (official) | trend, calm days | 31 | 20 (65%) | 10 to 21 | +0.66% | +1.8 | -4.86% | no better than a coin |
| market | next 21 sessions (official) | busy/quiet month | 74 | 27 (36%) | 29 to 45 | -0.31% | -2.4 | -2.49% | no better than a coin |
| market | next 21 sessions (official) | earnings surprise | 74 | 38 (51%) | 29 to 45 | -0.01% | -0.1 | -3.09% | no better than a coin |
| market | next 21 sessions (official) | profitability | 74 | 36 (49%) | 29 to 45 | +0.05% | +0.4 | -2.52% | no better than a coin |
| market | next 5 sessions (side board) | learner | 0 | | | | | | never had a view |
| market | next 5 sessions (side board) | trend ranking | 369 | 194 (53%) | 166 to 203 | +0.00% | +0.0 | -3.88% | yardstick |
| market | next 5 sessions (side board) | trend, calm days | 133 | 73 (55%) | 55 to 78 | +0.06% | +0.4 | -4.70% | no better than a coin |
| market | next 5 sessions (side board) | about to report | 356 | 192 (54%) | 160 to 196 | +0.06% | +0.8 | -3.03% | no better than a coin |
| market | next session (side board) | learner | 117 | 55 (47%) | 48 to 69 | -0.01% | -0.3 | -0.82% | no better than a coin |
| market | next session (side board) | trend ranking | 370 | 183 (49%) | 166 to 204 | -0.02% | -0.6 | -1.32% | yardstick |
| market | next session (side board) | trend, calm days | 134 | 71 (53%) | 56 to 78 | +0.02% | +0.5 | -1.35% | no better than a coin |
| book | next 21 sessions (official) | learner | 0 | | | | | | never had a view |
| book | next 21 sessions (official) | trend ranking | 74 | 38 (51%) | 29 to 45 | +0.41% | +0.5 | -19.94% | yardstick |
| book | next 21 sessions (official) | trend, calm days | 31 | 15 (48%) | 10 to 21 | -0.43% | -0.4 | -14.92% | no better than a coin |
| book | next 5 sessions (side board) | learner | 0 | | | | | | never had a view |
| book | next 5 sessions (side board) | trend ranking | 369 | 192 (52%) | 166 to 203 | +0.05% | +0.3 | -8.78% | yardstick |
| book | next 5 sessions (side board) | trend, calm days | 133 | 68 (51%) | 55 to 78 | -0.19% | -0.6 | -9.19% | no better than a coin |
| book | next session (side board) | learner | 117 | 59 (50%) | 48 to 69 | -0.06% | -0.4 | -4.70% | no better than a coin |
| book | next session (side board) | trend ranking | 370 | 192 (52%) | 166 to 204 | +0.00% | +0.0 | -3.28% | yardstick |
| book | next session (side board) | trend, calm days | 134 | 74 (55%) | 56 to 78 | +0.13% | +1.1 | -2.73% | no better than a coin |

## The tally on new days

New days confirm or contradict the past. Only calls that do not overlap are counted. "Evidence" starts at 1 and 20 confirms; it can be read every day without fooling ourselves, because luck alone reaches 20 at most 1 time in 20.

| Board | Horizon | Who | Calls counted | Right | A coin gets | Favoured minus avoided | All calls, overlapping | Says |
|---|---|---|---|---|---|---|---|---|
| market | next 21 sessions (official) | learner | 0 | | | | | nothing has come due yet |
| market | next 21 sessions (official) | trend ranking | 0 | | | | | nothing has come due yet |
| market | next 21 sessions (official) | trend, calm days | 0 | | | | | nothing has come due yet |
| market | next 21 sessions (official) | busy/quiet month | 0 | | | | | nothing has come due yet |
| market | next 21 sessions (official) | earnings surprise | 0 | | | | | nothing has come due yet |
| market | next 21 sessions (official) | profitability | 0 | | | | | nothing has come due yet |
| market | next 5 sessions (side board) | learner | 0 | | | | | nothing has come due yet |
| market | next 5 sessions (side board) | trend ranking | 2 | 2 | 0 to 2 | +0.11% | 6 of 7 | yardstick |
| market | next 5 sessions (side board) | trend, calm days | 2 | 2 | 0 to 2 | +0.11% | 6 of 7 | not yet: evidence 2.3 of the 20 needed (failed the past test) |
| market | next 5 sessions (side board) | about to report | 2 | 0 | 0 to 2 | -0.92% | 0 of 6 | not yet: evidence 0.5 of the 20 needed (failed the past test) |
| market | next session (side board) | learner | 11 | 7 | 2 to 9 | +0.04% | 7 of 11 | not yet: evidence 3.8 of the 20 needed (failed the past test) |
| market | next session (side board) | trend ranking | 11 | 3 | 2 to 9 | -0.14% | 3 of 11 | yardstick |
| market | next session (side board) | trend, calm days | 11 | 3 | 2 to 9 | -0.14% | 3 of 11 | not yet: evidence 0.5 of the 20 needed (failed the past test) |
| book | next 21 sessions (official) | learner | 0 | | | | | nothing has come due yet |
| book | next 21 sessions (official) | trend ranking | 0 | | | | | nothing has come due yet |
| book | next 21 sessions (official) | trend, calm days | 0 | | | | | nothing has come due yet |
| book | next 5 sessions (side board) | learner | 0 | | | | | nothing has come due yet |
| book | next 5 sessions (side board) | trend ranking | 2 | 1 | 0 to 2 | +0.04% | 3 of 7 | yardstick |
| book | next 5 sessions (side board) | trend, calm days | 2 | 1 | 0 to 2 | +0.04% | 3 of 7 | not yet: evidence 0.7 of the 20 needed (failed the past test) |
| book | next session (side board) | learner | 11 | 6 | 2 to 9 | +0.13% | 6 of 11 | not yet: evidence 3.8 of the 20 needed (failed the past test) |
| book | next session (side board) | trend ranking | 11 | 4 | 2 to 9 | -0.38% | 4 of 11 | yardstick |
| book | next session (side board) | trend, calm days | 11 | 4 | 2 to 9 | -0.38% | 4 of 11 | not yet: evidence 1.5 of the 20 needed (failed the past test) |

## The calls made after the close on 2026-12-11

### The next 21 sessions (official)

- Patterns that stand out one at a time: **19** of the learner's. Luck alone usually gives about 9 and rarely more than 55. About what luck gives.
- **The learner: no view.** The whole crowd of patterns is no better than luck here.
- **The trend ranking**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **54% that favoured beats avoided**, 46% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **51% that favoured beats avoided**, 49% that it does not.
- **The trend on calm days**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **59% that favoured beats avoided**, 41% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **49% that favoured beats avoided**, 51% that it does not.
- **Busy month, quiet month**, market: favours most BIIB, COIN, AXON, CHTR, NOW, SNDK, SMCI, CRM, AKAM, PANW; avoids most NVDA, AMD, WSM, DELL, APP, DPZ, META, ADI, ROST, BE. **39% that favoured beats avoided**, 61% that it does not.
- **Earnings surprise**, market: favours most CHTR, SKYD, DDOG, OKTA, XYZ, CNC, COIN, WY, CLX, SMCI; avoids most UBER, MGM, BA, MOS, SPG, MAA, REG, AXON, WYNN, GOOGL. **51% that favoured beats avoided**, 49% that it does not.
- **Profitability**, market: favours most TPR, FICO, SNDK, DPZ, VRSN, GWW, RL, FAST, INCY, DECK; avoids most WY, CPT, TSN, KHC, MRNA, F, KDP, BALL, HRL, OMC. **49% that favoured beats avoided**, 51% that it does not.

### The next 5 sessions (side board)

- Patterns that stand out one at a time: **28** of the learner's. Luck alone usually gives about 8 and rarely more than 46. About what luck gives.
- **The learner: no view.** The whole crowd of patterns is no better than luck here.
- **The trend ranking**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **53% that favoured beats avoided**, 47% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **52% that favoured beats avoided**, 48% that it does not.
- **The trend on calm days**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **55% that favoured beats avoided**, 45% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **51% that favoured beats avoided**, 49% that it does not.
- **About to report**, market: favours most FDX, LEN, FDS, ACN, PAYX, CTAS, MU, JBL, NKE, DRI; avoids most LVS, CMG, BKNG, WYNN, F, LULU, ABNB, GM, RL, ALGN. **53% that favoured beats avoided**, 47% that it does not.

### The next session (side board)

- Patterns that stand out one at a time: **99** of the learner's. Luck alone usually gives about 8 and rarely more than 58. More than luck: something real is in there.
- **The learner**, market: favours most PYPL, MRNA, SWKS, TRV, V, DGX, DELL, ADBE, LULU, TSLA; avoids most COF, APP, CI, LLY, HUM, WY, META, PCAR, RF, APTV. **49% that favoured beats avoided**, 51% that it does not.
  In the book: favours TSLA, AMD, ORCL; avoids META, AVGO, GOOGL. **51% that favoured beats avoided**, 49% that it does not.
- **The trend ranking**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **47% that favoured beats avoided**, 53% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **50% that favoured beats avoided**, 50% that it does not.
- **The trend on calm days**, market: favours most MRNA, MSI, KO, TGT, AIZ, EBAY, TRV, VTRS, VRSN, BEN; avoids most BSX, PODD, EXE, APTV, CSGP, NKE, INTU, ROL, LVS, COO. **50% that favoured beats avoided**, 50% that it does not.
  In the book: favours AAPL, AMD, AMZN; avoids ORCL, AVGO, NVDA. **53% that favoured beats avoided**, 47% that it does not.
- What the learner leans on most:
  - overnight return over 5 sessions: lower is better (strength 3.8)
  - sensitivity to small US stocks times its move over 21 sessions: lower is better (strength 2.2)
  - sensitivity to small US stocks times its move over 63 sessions: lower is better (strength 2.7)
  - where it closes in the day's range, average of 10 sessions: higher is better (strength 2.9)
  - overnight return over 252 sessions: lower is better (strength 1.3)
  - overnight return over 63 sessions, leaving out the latest 21: lower is better (strength 2.0)
  - sensitivity to energy stocks times its move over 63 sessions: lower is better (strength 0.2)
  - overnight return over 252 sessions, leaving out the latest 5: lower is better (strength 1.1)

## The chance that each of the bot's stocks beats the typical stock

"Beats the typical stock" means it does better than the middle stock of the index over that horizon, so 50% is a coin. The columns are the horizon in sessions and the entry. These numbers stay close to 50% because that is what the record supports.

| Stock | 21: trend ranking | 21: trend, calm days | 5: trend ranking | 5: trend, calm days | 1: learner | 1: trend ranking | 1: trend, calm days |
|---|---|---|---|---|---|---|---|
| AAPL | 50.7% | 53.1% | 51.1% | 52.7% | 50.0% | 49.5% | 50.6% |
| AMD | 50.1% | 51.0% | 50.4% | 50.1% | 50.1% | 50.6% | 50.5% |
| AMZN | 50.3% | 50.2% | 50.5% | 50.5% | 49.3% | 49.5% | 49.8% |
| AVGO | 49.4% | 47.7% | 49.6% | 49.1% | 50.3% | 50.3% | 49.7% |
| GOOGL | 50.4% | 50.5% | 49.9% | 49.4% | 49.7% | 49.8% | 49.6% |
| META | 50.0% | 50.4% | 49.8% | 50.5% | 50.3% | 49.7% | 50.2% |
| MSFT | 50.4% | 50.5% | 49.9% | 49.4% | 50.0% | 49.8% | 49.6% |
| NVDA | 49.2% | 48.8% | 49.4% | 49.3% | 49.6% | 49.2% | 48.8% |
| ORCL | 48.7% | 46.9% | 49.1% | 47.8% | 49.6% | 50.1% | 48.6% |
| TSLA | 50.2% | 49.7% | 49.7% | 50.4% | 49.5% | 50.4% | 51.1% |

## Where the probabilities come from

Each starts from the entry's record on old days (above), pulled toward 50% and counted for at most 100 calls; every real result since is added on top, so the probabilities learn from what comes true.

| Entry | Horizon | Board | Its record on old days | Real results since | Chance today |
|---|---|---|---|---|---|
| trend ranking | next 21 sessions (official) | market | right in 55% of 74 calls | 0 of 0 | 54% |
| trend ranking | next 21 sessions (official) | book | right in 51% of 74 calls | 0 of 0 | 51% |
| trend, calm days | next 21 sessions (official) | market | right in 65% of 31 calls | 0 of 0 | 59% |
| trend, calm days | next 21 sessions (official) | book | right in 48% of 31 calls | 0 of 0 | 49% |
| busy/quiet month | next 21 sessions (official) | market | right in 36% of 74 calls | 0 of 0 | 39% |
| earnings surprise | next 21 sessions (official) | market | right in 51% of 74 calls | 0 of 0 | 51% |
| profitability | next 21 sessions (official) | market | right in 49% of 74 calls | 0 of 0 | 49% |
| trend ranking | next 5 sessions (side board) | market | right in 53% of 369 calls | 2 of 2 | 53% |
| trend ranking | next 5 sessions (side board) | book | right in 52% of 369 calls | 1 of 2 | 52% |
| trend, calm days | next 5 sessions (side board) | market | right in 55% of 133 calls | 2 of 2 | 55% |
| trend, calm days | next 5 sessions (side board) | book | right in 51% of 133 calls | 1 of 2 | 51% |
| about to report | next 5 sessions (side board) | market | right in 54% of 356 calls | 0 of 2 | 53% |
| learner | next session (side board) | market | right in 47% of 117 calls | 7 of 11 | 49% |
| learner | next session (side board) | book | right in 50% of 117 calls | 6 of 11 | 51% |
| trend ranking | next session (side board) | market | right in 49% of 370 calls | 3 of 11 | 47% |
| trend ranking | next session (side board) | book | right in 52% of 370 calls | 4 of 11 | 50% |
| trend, calm days | next session (side board) | market | right in 53% of 134 calls | 3 of 11 | 50% |
| trend, calm days | next session (side board) | book | right in 55% of 134 calls | 4 of 11 | 53% |

## Were the probabilities honest?

**Calls**: 100 scored, Brier score 0.2532 against a coin's 0.2500.

| Stated chance | How many | Came true |
|---|---|---|
| under 48% | 4 | 75% |
| 48 to 50% | 21 | 38% |
| 50 to 52% | 37 | 43% |
| 52 to 55% | 33 | 48% |
| over 55% | 5 | 40% |

**Stocks**: 470 scored, Brier score 0.2500 against a coin's 0.2500.

| Stated chance | How many | Came true |
|---|---|---|
| under 48% | 9 | 44% |
| 48 to 50% | 256 | 52% |
| 50 to 52% | 204 | 55% |
| 52 to 55% | 1 | 0% |


## What came due most recently

| Call made | Came due | Horizon | Board | Who | Favoured | Avoided | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-10 | 2026-12-11 | next session (side board) | market | trend, calm days | -0.41% | -0.22% | wrong |
| 2026-12-10 | 2026-12-11 | next session (side board) | market | learner | +0.10% | -0.44% | right |
| 2026-12-10 | 2026-12-11 | next session (side board) | market | trend ranking | -0.41% | -0.22% | wrong |
| 2026-12-10 | 2026-12-11 | next session (side board) | book | trend, calm days | +0.87% | +3.09% | wrong |
| 2026-12-10 | 2026-12-11 | next session (side board) | book | learner | +1.87% | +1.46% | right |
| 2026-12-10 | 2026-12-11 | next session (side board) | book | trend ranking | +0.87% | +3.09% | wrong |
| 2026-12-04 | 2026-12-11 | next 5 sessions (side board) | market | trend, calm days | -4.62% | -2.73% | wrong |
| 2026-12-04 | 2026-12-11 | next 5 sessions (side board) | market | about to report | -4.23% | -2.49% | wrong |
| 2026-12-04 | 2026-12-11 | next 5 sessions (side board) | market | trend ranking | -4.62% | -2.73% | wrong |
| 2026-12-04 | 2026-12-11 | next 5 sessions (side board) | book | trend, calm days | -2.69% | +5.21% | wrong |
| 2026-12-04 | 2026-12-11 | next 5 sessions (side board) | book | trend ranking | -2.69% | +5.21% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | market | trend, calm days | -2.03% | -1.52% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | market | learner | -2.03% | -1.72% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | market | trend ranking | -2.03% | -1.52% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | book | trend, calm days | -3.00% | -2.22% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | book | learner | -3.17% | -1.89% | wrong |
| 2026-12-09 | 2026-12-10 | next session (side board) | book | trend ranking | -3.00% | -2.22% | wrong |
| 2026-12-03 | 2026-12-10 | next 5 sessions (side board) | market | trend, calm days | -3.99% | -4.17% | right |
| 2026-12-03 | 2026-12-10 | next 5 sessions (side board) | market | about to report | -5.33% | -3.96% | wrong |
| 2026-12-03 | 2026-12-10 | next 5 sessions (side board) | market | trend ranking | -3.99% | -4.17% | right |
| 2026-12-03 | 2026-12-10 | next 5 sessions (side board) | book | trend, calm days | -2.77% | -5.54% | right |
| 2026-12-03 | 2026-12-10 | next 5 sessions (side board) | book | trend ranking | -2.77% | -5.54% | right |
| 2026-12-08 | 2026-12-09 | next session (side board) | market | trend, calm days | +0.28% | +0.47% | wrong |
| 2026-12-08 | 2026-12-09 | next session (side board) | market | learner | +0.46% | +0.52% | wrong |
| 2026-12-08 | 2026-12-09 | next session (side board) | market | trend ranking | +0.28% | +0.47% | wrong |
| 2026-12-08 | 2026-12-09 | next session (side board) | book | trend, calm days | +1.37% | +1.93% | wrong |
| 2026-12-08 | 2026-12-09 | next session (side board) | book | learner | +1.52% | -0.25% | right |
| 2026-12-08 | 2026-12-09 | next session (side board) | book | trend ranking | +1.37% | +1.93% | wrong |
| 2026-12-07 | 2026-12-08 | next session (side board) | market | trend, calm days | -0.21% | +0.17% | wrong |
| 2026-12-07 | 2026-12-08 | next session (side board) | market | learner | +0.12% | +0.00% | right |
| 2026-12-07 | 2026-12-08 | next session (side board) | market | trend ranking | -0.21% | +0.17% | wrong |
| 2026-12-07 | 2026-12-08 | next session (side board) | book | trend, calm days | +1.74% | +0.45% | right |
| 2026-12-07 | 2026-12-08 | next session (side board) | book | learner | -0.90% | -0.54% | wrong |
| 2026-12-07 | 2026-12-08 | next session (side board) | book | trend ranking | +1.74% | +0.45% | right |
| 2026-12-04 | 2026-12-07 | next session (side board) | market | trend, calm days | -1.17% | -1.01% | wrong |
| 2026-12-04 | 2026-12-07 | next session (side board) | market | learner | -0.95% | -0.99% | right |
| 2026-12-04 | 2026-12-07 | next session (side board) | market | trend ranking | -1.17% | -1.01% | wrong |
| 2026-12-04 | 2026-12-07 | next session (side board) | book | trend, calm days | +0.08% | +0.82% | wrong |
| 2026-12-04 | 2026-12-07 | next session (side board) | book | learner | +0.40% | +0.73% | wrong |
| 2026-12-04 | 2026-12-07 | next session (side board) | book | trend ranking | +0.08% | +0.82% | wrong |
