# A neural network that refits every month: decision odds

Rules in mlp_odds.py. Variant: v1 baseline. Judged from 2022-01-01 on; 'live' = the current book (long-trend tilt).

|                             |   mlp: a neural network refitted every month | end-2014 list (decides) |   mlp: a neural network refitted every month | shipped list (reported) |
|:----------------------------|-----------------------------------------------------------------------:|-----------------------------------------------------------------------:|
| sessions judged             |                                                               1233.000 |                                                               1233.000 |
| P vs live                   |                                                                  0.117 |                                                                  0.657 |
| P 1st half                  |                                                                  0.051 |                                                                  0.403 |
| P 2nd half                  |                                                                  0.350 |                                                                  0.785 |
| CAGR arm                    |                                                                  0.147 |                                                                  0.250 |
| CAGR live                   |                                                                  0.190 |                                                                  0.236 |
| MaxDD arm                   |                                                                 -0.376 |                                                                 -0.443 |
| MaxDD live                  |                                                                 -0.337 |                                                                 -0.407 |
| rank IC                     |                                                                 -0.047 |                                                                  0.038 |
| IC t                        |                                                                 -1.186 |                                                                  0.802 |
| whole window: P vs live     |                                                                  0.064 |                                                                  0.962 |
| whole window: P vs untilted |                                                                  0.068 |                                                                  0.958 |

- Decision: **the live tilt stays**: the network does not clear the bar
