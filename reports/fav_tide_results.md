# Tide, cut and learner on the favourites sleeve (pre-registered study)
Generated 2026-12-01 by `fav_tide_study.py`. Same bets, costs, fees and clusters as `fav_backtest.py` (window 2024-01-01 → 2026-11-20). Rules fixed before any result was seen (script docstring).

## Verdicts

1. **Tide (follow the trend): passes for sports only (sports: falling beat rising), which is the opposite of following the tide.** Pooled, bets whose price rose ≥ 3¢ in the 72 hours before entry returned +4.4% per $ more than bets whose price fell ≥ 3¢ (95% CI [-4.0%, +13.7%], Holm p 0.466; halves -7.4% / +16.2%). Sports and non-sports separately: sports -7.4% [-12.1%, -3.1%] pass; non-sports +6.4% [-4.8%, +18.5%] no pass. **Read with care:** the passing result rests on sports falling: 16 bets, win rate 1.000. A bucket in which every bet won gives the bootstrap no losing bet to resample, so its interval is far narrower than the real uncertainty (at this sample's 93% win rate, 16 winners in a row happen 30% of the time by luck alone). The test passes as pre-registered; it is not a reason to change the sleeves.
2. **Cut v1 (sell if the price falls 15¢ below entry): does not pass; the cut cost money.** Pooled, cutting changed return per $ by -6.7% (holding -1.3% → with the cut -8.0%; 95% CI [-8.4%, -5.1%], Holm p <0.001; halves -7.8% / -5.6%). 448 of 1305 bets were cut; 340 of those would have won and 108 would have lost.
3. **Learner (anything beyond price): does not pass.** On the last 30% of bets, adding group, days to end, volume, 72h trend and sports to price changed log loss by -0.0113 per bet (positive = better; 95% CI [-0.0361, +0.0124]); it beat 64% of 200 shuffled-outcome placebos (needs 95%). Betting only the half it liked best returned -0.9% per $ against -0.6% for all judging bets.

**Sample.** fav_backtest's 9,418 bets; the price cache holds one price per market, so hourly paths had to be fetched, and the request budget covered a random 1,305 of them (13.9%, seed 20261130, drawn across all groups together). Paths fetched: 1,305 (0 failed). Part 1 and Part 3 use the 914 of those with a price 60–84 h before the decision (391 skipped for having none); Part 2 uses all 1,305. Unsampled bets (8,113) count as skipped. Network: 1440 CLOB requests (budget 1500).

## Part 1: the tide

Trend = favourite price at the decision − its hourly price nearest 72 h earlier (60–84 h window). ROI/$ after the 1¢ spread and fees; CI = bootstrap over clusters (sports: game day; non-sports: event; keyed by group).

| population | bucket | bets | clusters | win rate | avg price | avg trend | ROI/$ | 95% CI (cluster boot) |
|---|---|---|---|---|---|---|---|---|
| sports | falling | 16 | 16 | 1.000 | 0.915 | -0.042 | +7.9% | [+6.1%, +9.8%] |
| sports | flat | 237 | 196 | 0.941 | 0.905 | +0.004 | +2.6% | [-0.7%, +5.7%] |
| sports | rising | 198 | 172 | 0.924 | 0.906 | +0.225 | +0.6% | [-3.6%, +4.3%] |
| non-sports | falling | 56 | 55 | 0.839 | 0.903 | -0.053 | -8.6% | [-19.0%, +1.0%] |
| non-sports | flat | 263 | 251 | 0.935 | 0.934 | +0.001 | -1.2% | [-4.8%, +1.7%] |
| non-sports | rising | 144 | 141 | 0.917 | 0.926 | +0.126 | -2.2% | [-7.6%, +2.3%] |
| pooled | falling | 72 | 71 | 0.875 | 0.906 | -0.050 | -5.0% | [-13.8%, +2.5%] |
| pooled | flat | 500 | 447 | 0.938 | 0.920 | +0.002 | +0.6% | [-1.8%, +2.9%] |
| pooled | rising | 342 | 313 | 0.921 | 0.914 | +0.183 | -0.6% | [-3.7%, +2.3%] |

Test: ROI(rising) − ROI(falling).

| population | rising − falling | 95% CI | p (boot, 2-sided) | Holm p | first half | second half | passes |
|---|---|---|---|---|---|---|---|
| sports | -7.4% | [-12.1%, -3.1%] | <0.001 | <0.001 | -7.2% | -7.7% | yes |
| non-sports | +6.4% | [-4.8%, +18.5%] | 0.233 | 0.466 | -5.1% | +20.2% | no |
| pooled | +4.4% | [-4.0%, +13.7%] | 0.329 | 0.466 | -7.4% | +16.2% | no |

## Part 2: cut v1

Entry = price + 1¢. Cut: first hourly price after entry at or below entry − 0.15; sold at that price − 1¢ with the same fee formula on the sale. Paired difference = return with the cut − return holding, same bet.

| population | bets | clusters | cut | cut, then won | cut, then lost | hold ROI/$ | with cut ROI/$ | difference | 95% CI | p (boot) | Holm p | halves | passes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sports | 763 | 622 | 270 | 208 | 62 | -0.4% | -9.1% | -8.7% | [-11.0%, -6.5%] | <0.001 | <0.001 | -11.6% / -5.9% | no |
| non-sports | 542 | 502 | 178 | 132 | 46 | -2.5% | -6.4% | -3.8% | [-6.0%, -1.5%] | 0.002 | 0.002 | -3.0% / -4.7% | no |
| pooled | 1305 | 1124 | 448 | 340 | 108 | -1.3% | -8.0% | -6.7% | [-8.4%, -5.1%] | <0.001 | <0.001 | -7.8% / -5.6% | no |

On the cut bets only (pooled): average sale-trigger price 0.597; holding them returned -17.9% per $, cutting them -37.4%.
Bets with no hourly point after entry (cannot be cut, held): 6.

## Part 3: what could a learner use

Bets with a 72h trend, by decision time: fit 640 (2024-02-22 → 2026-07-29, win rate 0.928), judge 274 (2026-07-30 → 2026-11-18, win rate 0.923, 235 clusters). No bet in the judging set was decided before the last fitted bet.

| measure | value |
|---|---|
| log loss, price only | 0.2619 |
| log loss, price + other inputs | 0.2733 |
| improvement (price only − full) | -0.0113 [-0.0361, +0.0124] |
| placebo: shuffles the real improvement beats | 64.5% (shuffle median -0.0139, 95th pct -0.0047) |
| ROI/$, top half by (model − price), 137 bets | -0.9% [-6.1%, +4.5%] |
| ROI/$, all judging bets, 274 bets | -0.6% [-4.2%, +2.7%] |
| passes | no |

Fitted coefficients of the full model (standardised inputs; for reading only, not tested):

| input | coefficient |
|---|---|
| logit price | +0.444 |
| log(1+days to end) | -0.490 |
| log volume | -0.508 |
| 72h trend | -0.279 |
| sports | -0.163 |
| group ATP | +0.185 |
| group Bundesliga | -0.043 |
| group CS2 | +0.068 |
| group Dota | -0.555 |
| group EPL | +0.002 |
| group F1 | -0.032 |
| group La Liga | +0.349 |
| group Ligue 1 | +0.301 |
| group LoL | -0.007 |
| group MLS | +0.234 |
| group MMA/UFC | +0.296 |
| group NBA | +0.284 |
| group NCAAB | +0.558 |
| group NCAAF | +0.490 |
| group NFL | +0.277 |
| group Serie A | -0.412 |
| group UCL | +0.104 |
| group US politics | -0.559 |
| group Valorant | -0.517 |
| group WNBA | -0.546 |
| group WTA | -0.676 |
| group boxing | +0.286 |
| group cricket | -0.001 |
| group crypto | +0.145 |
| group culture/awards | +0.128 |
| group economics/Fed | -0.572 |
| group esports other | -0.344 |
| group geopolitics | +0.231 |
| group golf | -0.145 |
| group other soccer | -0.238 |
| group tech/companies | +0.173 |
| group weather | +0.237 |
| group world elections | +0.297 |

## How each number was made

- **Bets.** Rebuilt from fav_backtest's own caches with its own functions (`build_candidates`, its seeded sample of ≤ 2000 markets per group, `bets`): 9,418 bets, identical to its report. No price was refetched.
- **Sample for the paths.** All bets were put in one random order (seed 20261130); bets were taken from the top while their hourly windows (≤ 14 days each, from 85 h before the decision to 1 h after the market closed) fitted in 1440 requests, leaving 60 for retries. 1,305 bets, 1440 planned windows.
- **Favourite's hourly price.** CLOB `/prices-history` at fidelity 60 for outcome 0's token (the only token fav_backtest stores); when the favourite was outcome 1 its price is 1 − outcome 0's.
- **Trend.** The decision-time price is fav_backtest's (last hourly point ≤ decision); the earlier price is the hourly point closest to 72 h before (60–84 h window). Bucket edges −0.03 / +0.03 inclusive.
- **Returns.** `fav_backtest.pnl`: (won − c)/c − rate·p(1−p)/c, c = p + 0.01, fee rates as fav_backtest (sports 0.03 → 0.05 from 2026-07-10, geopolitics 0, crypto 0.07, other non-sports 0.04). A cut sells at s = max(q − 0.01, 0): (s − rate·s(1−s) − c − rate·p(1−p))/c.
- **Intervals.** 2,000 bootstrap draws over clusters (sports: game day; non-sports: event; keyed group|cluster as fav_backtest's pooled figures). For differences both sides come from the same draw. p = two-sided bootstrap p; Holm over sports / non-sports / pooled within each part. Halves = the population's bets in decision-time order, split at the middle.
- **Learner.** Logistic regressions with an L2 penalty of 1.0 on standardised inputs (fit-set mean and sd), fitted by Newton's method. Price enters as logit(price); days = scheduled end − decision; volume = lifetime volume (a mild look-ahead, as in fav_backtest: it includes trading after the bet). The 70/30 cut is a time: fit = decided before the 70th-percentile decision time, judge = at or after it. Placebo: outcomes shuffled within group over all 914 bets, both models refit, 200 times (seed 20261133).

## Coverage (bets by group)

| group           |   bets (fav_backtest) |   in random sample |   path fetched |   with 72h trend |
|:----------------|----------------------:|-------------------:|---------------:|-----------------:|
| ATP             |                   151 |                 29 |             29 |                2 |
| Bundesliga      |                   111 |                 17 |             17 |               17 |
| CS2             |                   142 |                 23 |             23 |                1 |
| Dota            |                   193 |                 29 |             29 |                7 |
| EPL             |                   127 |                 16 |             16 |               16 |
| F1              |                   452 |                 58 |             58 |               48 |
| La Liga         |                   144 |                 13 |             13 |               12 |
| Ligue 1         |                   103 |                 13 |             13 |               13 |
| LoL             |                   344 |                 59 |             59 |               40 |
| MLB             |                     3 |                  0 |              0 |                0 |
| MLS             |                    79 |                  9 |              9 |                9 |
| MMA/UFC         |                   108 |                 12 |             12 |                6 |
| NBA             |                   237 |                 29 |             29 |               26 |
| NCAAB           |                   438 |                 61 |             61 |               58 |
| NCAAF           |                   386 |                 50 |             50 |               46 |
| NFL             |                    39 |                  4 |              4 |                4 |
| Serie A         |                   142 |                 24 |             24 |               23 |
| UCL             |                   256 |                 38 |             38 |               24 |
| US politics     |                   571 |                 82 |             82 |               75 |
| Valorant        |                   133 |                 15 |             15 |                6 |
| WNBA            |                    93 |                 13 |             13 |                7 |
| WTA             |                   236 |                 24 |             24 |                3 |
| boxing          |                    53 |                  7 |              7 |                5 |
| cricket         |                   241 |                 27 |             27 |               14 |
| crypto          |                   379 |                 57 |             57 |               34 |
| culture/awards  |                   616 |                 98 |             98 |               92 |
| economics/Fed   |                   532 |                 76 |             76 |               72 |
| esports other   |                   232 |                 26 |             26 |               11 |
| geopolitics     |                   525 |                 72 |             72 |               65 |
| golf            |                   572 |                 85 |             85 |               27 |
| other soccer    |                   196 |                 27 |             27 |               26 |
| other tennis    |                   391 |                 55 |             55 |                0 |
| tech/companies  |                   380 |                 50 |             50 |               41 |
| weather         |                   360 |                 55 |             55 |               33 |
| world elections |                   453 |                 52 |             52 |               51 |

## What could not be done, and caveats

- **Not every bet.** The rules ask for every bet; one bet needs at least one request and the budget is 1500, so only the random 14% sample above could be priced. The tests are the pre-registered ones on that sample; unpriced bets are counted as skipped. Intervals are correspondingly wider than a full run would give.
- Hourly CLOB prices are a sampled mid/last, not an executable bid. The cut is checked once an hour, so a price that collapses within the hour (a game decided, a market resolved) is sold at the first hourly point below the trigger, which can be far below it; the live cut code reads the book only when the workflow runs, which is coarser still.
- Outcome 1's price is taken as 1 − outcome 0's; real books differ by the spread.
- **No 72 h price for 391 of 1,305 bets (30%):** the market did not exist yet. Worst: other tennis 0/55, CS2 1/23, ATP 2/29, WTA 3/24, Dota 7/29 (with a trend / fetched). Tennis and esports matches are mostly listed less than 2½ days before play, so the tide cannot be measured for them at 72 h.
- **Sports 'rising' is mostly listing, not news.** The average sports trend in the rising bucket is +0.225: many game markets sit near their opening price three days out and move to the favourite's price as the game nears. Only 16 sports favourites fell ≥ 3¢.
- The cut triggers often: 448 of 1305 bets (34%) touched entry − 15¢ at some hourly point, and 340 of those went on to win: most dips recover, so selling them locks in a loss on bets that would have paid.
- As in fav_backtest: fees applied retroactively, survivorship (only cleanly settled markets), non-sports decision from the end date Gamma shows now, lifetime volume as a liquidity proxy.

## Facts to record at the moment a bet is placed (for a learner later)

Only inputs this study found available at entry and free of look-ahead:

- the price at entry (the price paid, and the CLOB hourly price at that moment);
- the group (league / category) and whether it is sports;
- the entry time and the market's scheduled end time (so days to scheduled end);
- the favourite's CLOB hourly price 60–84 h before entry (the 72 h trend), or a note that the market did not exist yet;
- the token held (and the other outcome's token), so the hourly path after entry can be scored for cuts;
- then, when it settles, the outcome (won / lost).

Not on the list: lifetime volume (known only after the market closes, so look-ahead). Volume traded up to entry would be a fair substitute, but this study did not have it and did not test it.
