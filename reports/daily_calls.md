# Daily calls: what the machine predicted and what came true

Updated after the close on 2026-12-04. Rules "v4 2026-11-23", written in daily_calls.py before the first call. It never trades.

Each day after the close the machine ranks the S&P 500 stocks for three horizons. The top third is *favoured*, the bottom third *avoided*. A call is **right** if favoured did better than avoided, measured from the next morning's open (the first price anyone could trade at) and before trading costs. Moves that the whole market or a whole sector made are taken out first, so a call is about what is particular to each stock.

**Shock watch:** 4 market-wide shock days in the last 21 sessions (latest 2026-11-23, +4.7%). After a shock the market's moves have run about twice their normal size for a month, in either direction, and the direction has not been predictable. Nothing here acts on it; reports/news_stop_odds.md shows what holding half the book after a shock would have done. **How sharp the instrument is:** over next 21 sessions one day's ranking score wobbles by 0.116. If the 503 stocks moved independently it would be 0.045, so the list carries the information of about 74 independent stocks (about 28 before the market and the sectors were taken out).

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
| market | next 21 sessions (official) | trend ranking | 73 | 42 (58%) | 28 to 45 | +0.07% | +0.2 | -6.68% | yardstick |
| market | next 21 sessions (official) | trend, calm days | 30 | 18 (60%) | 10 to 20 | +0.64% | +1.7 | -4.80% | no better than a coin |
| market | next 21 sessions (official) | busy/quiet month | 73 | 27 (37%) | 28 to 45 | -0.28% | -2.1 | -2.50% | no better than a coin |
| market | next 21 sessions (official) | earnings surprise | 73 | 37 (51%) | 28 to 45 | -0.03% | -0.2 | -2.83% | no better than a coin |
| market | next 21 sessions (official) | profitability | 73 | 33 (45%) | 28 to 45 | +0.04% | +0.3 | -2.53% | no better than a coin |
| market | next 5 sessions (side board) | learner | 0 | | | | | | never had a view |
| market | next 5 sessions (side board) | trend ranking | 368 | 196 (53%) | 165 to 203 | +0.01% | +0.1 | -3.88% | yardstick |
| market | next 5 sessions (side board) | trend, calm days | 132 | 73 (55%) | 55 to 77 | +0.06% | +0.4 | -4.71% | no better than a coin |
| market | next 5 sessions (side board) | about to report | 355 | 192 (54%) | 159 to 196 | +0.06% | +0.8 | -3.03% | no better than a coin |
| market | next session (side board) | learner | 113 | 51 (45%) | 46 to 67 | +0.00% | +0.0 | -0.76% | no better than a coin |
| market | next session (side board) | trend ranking | 369 | 182 (49%) | 166 to 203 | -0.01% | -0.5 | -1.33% | yardstick |
| market | next session (side board) | trend, calm days | 133 | 69 (52%) | 55 to 78 | +0.02% | +0.5 | -1.37% | no better than a coin |
| book | next 21 sessions (official) | learner | 0 | | | | | | never had a view |
| book | next 21 sessions (official) | trend ranking | 73 | 37 (51%) | 28 to 45 | +0.19% | +0.2 | -19.94% | yardstick |
| book | next 21 sessions (official) | trend, calm days | 30 | 14 (47%) | 10 to 20 | -0.78% | -0.6 | -14.92% | no better than a coin |
| book | next 5 sessions (side board) | learner | 0 | | | | | | never had a view |
| book | next 5 sessions (side board) | trend ranking | 368 | 190 (52%) | 165 to 203 | +0.03% | +0.1 | -8.78% | yardstick |
| book | next 5 sessions (side board) | trend, calm days | 132 | 66 (50%) | 55 to 77 | -0.28% | -0.8 | -9.19% | no better than a coin |
| book | next session (side board) | learner | 113 | 57 (50%) | 46 to 67 | +0.00% | +0.0 | -3.94% | no better than a coin |
| book | next session (side board) | trend ranking | 369 | 192 (52%) | 166 to 203 | +0.00% | +0.1 | -3.28% | yardstick |
| book | next session (side board) | trend, calm days | 133 | 74 (56%) | 55 to 78 | +0.11% | +0.9 | -2.73% | no better than a coin |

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
| market | next 5 sessions (side board) | trend ranking | 1 | 1 | 0 to 1 | +0.05% | 4 of 4 | yardstick |
| market | next 5 sessions (side board) | trend, calm days | 1 | 1 | 0 to 1 | +0.05% | 4 of 4 | not yet: evidence 1.5 of the 20 needed (failed the past test) |
| market | next 5 sessions (side board) | about to report | 1 | 0 | 0 to 1 | -0.12% | 0 of 3 | not yet: evidence 0.5 of the 20 needed (failed the past test) |
| market | next session (side board) | learner | 6 | 4 | 1 to 5 | +0.01% | 4 of 6 | not yet: evidence 3.8 of the 20 needed (failed the past test) |
| market | next session (side board) | trend ranking | 6 | 3 | 1 to 5 | -0.02% | 3 of 6 | yardstick |
| market | next session (side board) | trend, calm days | 6 | 3 | 1 to 5 | -0.02% | 3 of 6 | not yet: evidence 0.5 of the 20 needed (failed the past test) |
| book | next 21 sessions (official) | learner | 0 | | | | | nothing has come due yet |
| book | next 21 sessions (official) | trend ranking | 0 | | | | | nothing has come due yet |
| book | next 21 sessions (official) | trend, calm days | 0 | | | | | nothing has come due yet |
| book | next 5 sessions (side board) | learner | 0 | | | | | nothing has come due yet |
| book | next 5 sessions (side board) | trend ranking | 1 | 0 | 0 to 1 | -2.69% | 1 of 4 | yardstick |
| book | next 5 sessions (side board) | trend, calm days | 1 | 0 | 0 to 1 | -2.69% | 1 of 4 | not yet: evidence 0.5 of the 20 needed (failed the past test) |
| book | next session (side board) | learner | 6 | 4 | 1 to 5 | +0.21% | 4 of 6 | not yet: evidence 3.8 of the 20 needed (failed the past test) |
| book | next session (side board) | trend ranking | 6 | 3 | 1 to 5 | -0.20% | 3 of 6 | yardstick |
| book | next session (side board) | trend, calm days | 6 | 3 | 1 to 5 | -0.20% | 3 of 6 | not yet: evidence 1.5 of the 20 needed (failed the past test) |

## The calls made after the close on 2026-12-04

### The next 21 sessions (official)

- Patterns that stand out one at a time: **20** of the learner's. Luck alone usually gives about 9 and rarely more than 55. About what luck gives.
- **The learner: no view.** The whole crowd of patterns is no better than luck here.
- **The trend ranking**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **56% that favoured beats avoided**, 44% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **51% that favoured beats avoided**, 49% that it does not.
- **The trend on calm days**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **56% that favoured beats avoided**, 44% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **48% that favoured beats avoided**, 52% that it does not.
- **Busy month, quiet month**, market: favours most COIN, INTU, HOOD, BIIB, PWR, NOW, CHTR, MSI, COHR, CLX; avoids most NVDA, WSM, EBAY, CNC, DASH, MCHP, AXON, TMUS, CMG, NOC. **40% that favoured beats avoided**, 60% that it does not.
- **Earnings surprise**, market: favours most CHTR, SKYD, DDOG, XYZ, CNC, COIN, OKTA, WY, CLX, MRNA; avoids most UBER, MGM, BA, MOS, SPG, MAA, REG, AXON, WYNN, GOOGL. **51% that favoured beats avoided**, 49% that it does not.
- **Profitability**, market: favours most TPR, FICO, SNDK, RL, DPZ, VRSN, GWW, FAST, IDXX, INCY; avoids most WY, TSN, CPT, MRNA, KHC, KDP, HRL, OMC, INTC, BA. **46% that favoured beats avoided**, 54% that it does not.

### The next 5 sessions (side board)

- Patterns that stand out one at a time: **38** of the learner's. Luck alone usually gives about 8 and rarely more than 60. About what luck gives.
- **The learner: no view.** The whole crowd of patterns is no better than luck here.
- **The trend ranking**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **54% that favoured beats avoided**, 46% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **51% that favoured beats avoided**, 49% that it does not.
- **The trend on calm days**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **55% that favoured beats avoided**, 45% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **50% that favoured beats avoided**, 50% that it does not.
- **About to report**, market: favours most FERG, NDSN, ADBE, AZO, CASY, COST, LULU, CIEN, AVGO, ORCL; avoids most FTNT, FFIV, CSCO, PANW, DDOG, TWLO, AKAM, OKTA, ECHO, NTAP. **53% that favoured beats avoided**, 47% that it does not.

### The next session (side board)

- Patterns that stand out one at a time: **98** of the learner's. Luck alone usually gives about 9 and rarely more than 59. More than luck: something real is in there.
- **The learner**, market: favours most PYPL, SWKS, MRNA, TWLO, V, DGX, AWK, CRM, LIN, COO; avoids most PCAR, LLY, APP, HUM, CI, TTWO, MS, APH, JPM, AMT. **47% that favoured beats avoided**, 53% that it does not.
  In the book: favours AMD, AAPL, MSFT; avoids GOOGL, META, AVGO. **51% that favoured beats avoided**, 49% that it does not.
- **The trend ranking**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **49% that favoured beats avoided**, 51% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **52% that favoured beats avoided**, 48% that it does not.
- **The trend on calm days**, market: favours most AES, TECH, MRNA, EBAY, TGT, TRV, VTRS, VRSN, KO, HST; avoids most BSX, PODD, EXE, ROL, CSGP, APTV, INTU, FIS, TSCO, PNR. **52% that favoured beats avoided**, 48% that it does not.
  In the book: favours MSFT, AAPL, AMZN; avoids ORCL, AVGO, NVDA. **55% that favoured beats avoided**, 45% that it does not.
- What the learner leans on most:
  - overnight return over 5 sessions: lower is better (strength 3.8)
  - sensitivity to small US stocks times its move over 21 sessions: lower is better (strength 2.1)
  - sensitivity to small US stocks times its move over 63 sessions: lower is better (strength 2.7)
  - where it closes in the day's range, average of 10 sessions: higher is better (strength 2.9)
  - overnight return over 252 sessions: lower is better (strength 1.3)
  - overnight return over 252 sessions, leaving out the latest 5: lower is better (strength 1.1)
  - sensitivity to emerging-market stocks times its move over 21 sessions: higher is better (strength 0.5)
  - overnight return over 63 sessions, leaving out the latest 21: lower is better (strength 2.0)

## The chance that each of the bot's stocks beats the typical stock

"Beats the typical stock" means it does better than the middle stock of the index over that horizon, so 50% is a coin. The columns are the horizon in sessions and the entry. These numbers stay close to 50% because that is what the record supports.

| Stock | 21: trend ranking | 21: trend, calm days | 5: trend ranking | 5: trend, calm days | 1: learner | 1: trend ranking | 1: trend, calm days |
|---|---|---|---|---|---|---|---|
| AAPL | 50.1% | 50.8% | 50.4% | 49.9% | 50.1% | 50.8% | 50.4% |
| AMD | 50.4% | 50.7% | 50.8% | 50.9% | 50.1% | 50.0% | 50.4% |
| AMZN | 50.1% | 50.8% | 50.4% | 49.9% | 51.0% | 50.8% | 50.4% |
| AVGO | 49.4% | 47.7% | 49.4% | 49.1% | 49.7% | 50.1% | 49.6% |
| GOOGL | 50.3% | 49.7% | 49.9% | 50.8% | 49.9% | 50.1% | 50.8% |
| META | 49.9% | 50.3% | 49.9% | 50.6% | 49.9% | 49.5% | 50.0% |
| MSFT | 50.1% | 50.8% | 50.4% | 49.9% | 50.4% | 50.8% | 50.4% |
| NVDA | 49.2% | 48.9% | 49.4% | 49.5% | 50.0% | 49.2% | 49.0% |
| ORCL | 48.7% | 47.0% | 49.1% | 47.8% | 51.0% | 49.9% | 48.4% |
| TSLA | 50.3% | 49.7% | 49.9% | 50.8% | 50.4% | 50.1% | 50.8% |

## Where the probabilities come from

Each starts from the entry's record on old days (above), pulled toward 50% and counted for at most 100 calls; every real result since is added on top, so the probabilities learn from what comes true.

| Entry | Horizon | Board | Its record on old days | Real results since | Chance today |
|---|---|---|---|---|---|
| trend ranking | next 21 sessions (official) | market | right in 58% of 73 calls | 0 of 0 | 56% |
| trend ranking | next 21 sessions (official) | book | right in 51% of 73 calls | 0 of 0 | 51% |
| trend, calm days | next 21 sessions (official) | market | right in 60% of 30 calls | 0 of 0 | 56% |
| trend, calm days | next 21 sessions (official) | book | right in 47% of 30 calls | 0 of 0 | 48% |
| busy/quiet month | next 21 sessions (official) | market | right in 37% of 73 calls | 0 of 0 | 40% |
| earnings surprise | next 21 sessions (official) | market | right in 51% of 73 calls | 0 of 0 | 51% |
| profitability | next 21 sessions (official) | market | right in 45% of 73 calls | 0 of 0 | 46% |
| trend ranking | next 5 sessions (side board) | market | right in 53% of 368 calls | 1 of 1 | 54% |
| trend ranking | next 5 sessions (side board) | book | right in 52% of 368 calls | 0 of 1 | 51% |
| trend, calm days | next 5 sessions (side board) | market | right in 55% of 132 calls | 1 of 1 | 55% |
| trend, calm days | next 5 sessions (side board) | book | right in 50% of 132 calls | 0 of 1 | 50% |
| about to report | next 5 sessions (side board) | market | right in 54% of 355 calls | 0 of 1 | 53% |
| learner | next session (side board) | market | right in 45% of 113 calls | 4 of 6 | 47% |
| learner | next session (side board) | book | right in 50% of 113 calls | 4 of 6 | 51% |
| trend ranking | next session (side board) | market | right in 49% of 369 calls | 3 of 6 | 49% |
| trend ranking | next session (side board) | book | right in 52% of 369 calls | 3 of 6 | 52% |
| trend, calm days | next session (side board) | market | right in 52% of 133 calls | 3 of 6 | 52% |
| trend, calm days | next session (side board) | book | right in 56% of 133 calls | 3 of 6 | 55% |

## Were the probabilities honest?

**Calls**: 55 scored, Brier score 0.2506 against a coin's 0.2500.

| Stated chance | How many | Came true |
|---|---|---|
| under 48% | 2 | 100% |
| 48 to 50% | 11 | 45% |
| 50 to 52% | 19 | 53% |
| 52 to 55% | 20 | 60% |
| over 55% | 3 | 33% |

**Stocks**: 260 scored, Brier score 0.2503 against a coin's 0.2500.

| Stated chance | How many | Came true |
|---|---|---|
| under 48% | 5 | 60% |
| 48 to 50% | 160 | 48% |
| 50 to 52% | 94 | 45% |
| 52 to 55% | 1 | 0% |


## What came due most recently

| Call made | Came due | Horizon | Board | Who | Favoured | Avoided | Result |
|---|---|---|---|---|---|---|---|
| 2026-12-03 | 2026-12-04 | next session (side board) | market | trend, calm days | -0.04% | -0.59% | right |
| 2026-12-03 | 2026-12-04 | next session (side board) | market | learner | -0.29% | -0.43% | right |
| 2026-12-03 | 2026-12-04 | next session (side board) | market | trend ranking | -0.04% | -0.59% | right |
| 2026-12-03 | 2026-12-04 | next session (side board) | book | trend, calm days | -1.13% | -2.70% | right |
| 2026-12-03 | 2026-12-04 | next session (side board) | book | learner | -2.14% | -1.87% | wrong |
| 2026-12-03 | 2026-12-04 | next session (side board) | book | trend ranking | -1.13% | -2.70% | right |
| 2026-11-27 | 2026-12-04 | next 5 sessions (side board) | market | trend, calm days | +1.17% | -0.70% | right |
| 2026-11-27 | 2026-12-04 | next 5 sessions (side board) | market | about to report | +0.51% | +1.06% | wrong |
| 2026-11-27 | 2026-12-04 | next 5 sessions (side board) | market | trend ranking | +1.17% | -0.70% | right |
| 2026-11-27 | 2026-12-04 | next 5 sessions (side board) | book | trend, calm days | -4.47% | -5.78% | right |
| 2026-11-27 | 2026-12-04 | next 5 sessions (side board) | book | trend ranking | -4.47% | -5.78% | right |
| 2026-11-25 | 2026-12-03 | next 5 sessions (side board) | market | trend, calm days | +2.42% | +0.05% | right |
| 2026-11-25 | 2026-12-03 | next 5 sessions (side board) | market | about to report | +0.07% | +3.89% | wrong |
| 2026-11-25 | 2026-12-03 | next 5 sessions (side board) | market | trend ranking | +2.42% | +0.05% | right |
| 2026-11-25 | 2026-12-03 | next 5 sessions (side board) | book | trend, calm days | -2.13% | +4.29% | wrong |
| 2026-11-25 | 2026-12-03 | next 5 sessions (side board) | book | trend ranking | -2.13% | +4.29% | wrong |
| 2026-11-24 | 2026-12-02 | next 5 sessions (side board) | market | trend, calm days | +4.45% | +3.33% | right |
| 2026-11-24 | 2026-12-02 | next 5 sessions (side board) | market | about to report | +5.72% | +5.84% | wrong |
| 2026-11-24 | 2026-12-02 | next 5 sessions (side board) | market | trend ranking | +4.45% | +3.33% | right |
| 2026-11-24 | 2026-12-02 | next 5 sessions (side board) | book | trend, calm days | +1.82% | +9.30% | wrong |
| 2026-11-24 | 2026-12-02 | next 5 sessions (side board) | book | trend ranking | +1.82% | +9.30% | wrong |
| 2026-11-30 | 2026-12-01 | next session (side board) | market | trend, calm days | +0.09% | +0.10% | wrong |
| 2026-11-30 | 2026-12-01 | next session (side board) | market | learner | +0.18% | +0.50% | wrong |
| 2026-11-30 | 2026-12-01 | next session (side board) | market | trend ranking | +0.09% | +0.10% | wrong |
| 2026-11-30 | 2026-12-01 | next session (side board) | book | trend, calm days | +0.50% | +0.13% | right |
| 2026-11-30 | 2026-12-01 | next session (side board) | book | learner | +2.43% | +1.20% | right |
| 2026-11-30 | 2026-12-01 | next session (side board) | book | trend ranking | +0.50% | +0.13% | right |
| 2026-11-23 | 2026-12-01 | next 5 sessions (side board) | market | trend, calm days | +3.61% | +3.57% | right |
| 2026-11-23 | 2026-12-01 | next 5 sessions (side board) | market | trend ranking | +3.61% | +3.57% | right |
| 2026-11-23 | 2026-12-01 | next 5 sessions (side board) | book | trend, calm days | +0.65% | +3.33% | wrong |
| 2026-11-23 | 2026-12-01 | next 5 sessions (side board) | book | trend ranking | +0.65% | +3.33% | wrong |
| 2026-11-27 | 2026-11-30 | next session (side board) | market | trend, calm days | -0.31% | -0.67% | right |
| 2026-11-27 | 2026-11-30 | next session (side board) | market | learner | -0.50% | -0.07% | wrong |
| 2026-11-27 | 2026-11-30 | next session (side board) | market | trend ranking | -0.31% | -0.67% | right |
| 2026-11-27 | 2026-11-30 | next session (side board) | book | trend, calm days | -0.66% | +1.99% | wrong |
| 2026-11-27 | 2026-11-30 | next session (side board) | book | learner | -0.47% | +3.86% | wrong |
| 2026-11-27 | 2026-11-30 | next session (side board) | book | trend ranking | -0.66% | +1.99% | wrong |
| 2026-11-25 | 2026-11-27 | next session (side board) | market | trend, calm days | +0.58% | +0.42% | right |
| 2026-11-25 | 2026-11-27 | next session (side board) | market | learner | +0.55% | +0.32% | right |
| 2026-11-25 | 2026-11-27 | next session (side board) | market | trend ranking | +0.58% | +0.42% | right |
