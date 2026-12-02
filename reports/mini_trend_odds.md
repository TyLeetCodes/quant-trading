# Mini trends and a learning rule: decision odds, 2026-11-23

Rules written in mini_trend_odds.py before the run. 'live' = the current book (long-trend tilt).

|                                       |   P vs live |   P 1st half |   P 2nd half |   P last 3 yrs |   P vs untilted |   CAGR arm |   CAGR live |   MaxDD arm |   MaxDD live |   turnover/yr |
|:--------------------------------------|------------:|-------------:|-------------:|---------------:|----------------:|-----------:|------------:|------------:|-------------:|--------------:|
| mini 5-day | end-2014 list (decides)  |       0.004 |        0.000 |        0.315 |          0.262 |           0.013 |      0.171 |       0.223 |      -0.379 |       -0.341 |        32.755 |
| mini 10-day | end-2014 list (decides) |       0.015 |        0.032 |        0.102 |          0.064 |           0.031 |      0.181 |       0.223 |      -0.369 |       -0.341 |        23.630 |
| mini 21-day | end-2014 list (decides) |       0.060 |        0.124 |        0.189 |          0.142 |           0.188 |      0.197 |       0.223 |      -0.363 |       -0.341 |        16.876 |
| mini 63-day | end-2014 list (decides) |       0.009 |        0.213 |        0.015 |          0.151 |           0.175 |      0.194 |       0.223 |      -0.398 |       -0.341 |        11.002 |
| learn | end-2014 list (decides)       |       0.004 |        0.174 |        0.004 |          0.015 |           0.074 |      0.185 |       0.223 |      -0.377 |       -0.341 |        18.165 |
| mini 5-day | shipped list (reported)  |       0.002 |        0.001 |        0.052 |          0.015 |           0.000 |      0.260 |       0.327 |      -0.442 |       -0.410 |        33.517 |
| mini 10-day | shipped list (reported) |       0.029 |        0.025 |        0.161 |          0.069 |           0.018 |      0.290 |       0.327 |      -0.434 |       -0.410 |        24.560 |
| mini 21-day | shipped list (reported) |       0.071 |        0.178 |        0.103 |          0.180 |           0.036 |      0.299 |       0.327 |      -0.463 |       -0.410 |        18.022 |
| mini 63-day | shipped list (reported) |       0.293 |        0.767 |        0.141 |          0.342 |           0.313 |      0.320 |       0.327 |      -0.457 |       -0.410 |        11.489 |
| learn | shipped list (reported)       |       0.252 |        0.025 |        0.694 |          0.728 |           0.268 |      0.317 |       0.327 |      -0.443 |       -0.410 |        17.430 |

- Decision: **the live tilt stays**: no arm clears the bar
- Share of days the learning rule held each trend length: end-2014 list: long 37%, 21-day 25%, 5-day 21%, 63-day 18%; shipped list: long 34%, 63-day 33%, 5-day 18%, 21-day 15%
