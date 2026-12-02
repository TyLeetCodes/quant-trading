# Selling rules: decision odds, 2026-11-23

Rules written in exit_odds.py before the run. 'live' = the current book.

|                                         |   P vs live |   P 1st half |   P 2nd half |   CAGR arm |   CAGR live |   MaxDD arm |   MaxDD live |   Sharpe arm |   Sharpe live |   avg invested |
|:----------------------------------------|------------:|-------------:|-------------:|-----------:|------------:|------------:|-------------:|-------------:|--------------:|---------------:|
| stop 20% | end-2014 list (decides)      |       0.004 |        0.000 |        0.141 |      0.165 |       0.223 |      -0.293 |       -0.341 |        0.948 |         1.022 |          0.894 |
| stop 10% | end-2014 list (decides)      |       0.004 |        0.000 |        0.176 |      0.126 |       0.223 |      -0.166 |       -0.341 |        0.933 |         1.022 |          0.708 |
| stretch trim | end-2014 list (decides)  |       0.097 |        0.319 |        0.121 |      0.211 |       0.223 |      -0.336 |       -0.341 |        1.018 |         1.022 |          0.945 |
| jump trim | end-2014 list (decides)     |       0.058 |        0.074 |        0.203 |      0.218 |       0.223 |      -0.341 |       -0.341 |        1.014 |         1.022 |          0.994 |
| new-high trim | end-2014 list (decides) |       0.010 |        0.064 |        0.067 |      0.192 |       0.223 |      -0.308 |       -0.341 |        0.978 |         1.022 |          0.805 |
| stop 20% | shipped list (reported)      |       0.000 |        0.000 |        0.061 |      0.227 |       0.327 |      -0.320 |       -0.410 |        1.099 |         1.204 |          0.877 |
| stop 10% | shipped list (reported)      |       0.000 |        0.001 |        0.090 |      0.163 |       0.327 |      -0.201 |       -0.410 |        1.044 |         1.204 |          0.691 |
| stretch trim | shipped list (reported)  |       0.013 |        0.021 |        0.170 |      0.285 |       0.327 |      -0.397 |       -0.410 |        1.173 |         1.204 |          0.894 |
| jump trim | shipped list (reported)     |       0.019 |        0.072 |        0.081 |      0.318 |       0.327 |      -0.409 |       -0.410 |        1.192 |         1.204 |          0.991 |
| new-high trim | shipped list (reported) |       0.003 |        0.005 |        0.113 |      0.276 |       0.327 |      -0.397 |       -0.410 |        1.133 |         1.204 |          0.808 |

- Decision: **no selling rule is added**: none clears the bar

## This dip, shipped list (reported)

|               |   6 Oct to 20 Nov (the fall) |   6 Oct to 23 Nov (with the rebound) |   invested on 20 Nov |
|:--------------|-----------------------------:|-------------------------------------:|---------------------:|
| live book     |                       -0.196 |                               -0.152 |                0.987 |
| stop 20%      |                       -0.155 |                               -0.146 |                0.533 |
| stop 10%      |                       -0.069 |                               -0.065 |                0.250 |
| stretch trim  |                       -0.181 |                               -0.137 |                0.987 |
| jump trim     |                       -0.196 |                               -0.152 |                0.987 |
| new-high trim |                       -0.180 |                               -0.135 |                0.987 |
