# When to go heavier into certain stocks: decision odds, 2026-11-23

Rules written in tilt_odds.py before the run. Base = the live book (inverse-vol, fully invested).

|                                                                  |   P(arm grows faster) |   CAGR arm |   CAGR base |   Sharpe arm |   Sharpe base |   MaxDD arm |   MaxDD base |   P 1st half |   P 2nd half |
|:-----------------------------------------------------------------|----------------------:|-----------:|------------:|-------------:|--------------:|------------:|-------------:|-------------:|-------------:|
| ew: heavier in the volatile names | end-2014 list (decides)      |                 0.266 |      0.202 |       0.209 |        0.920 |         0.982 |      -0.369 |       -0.335 |        0.561 |        0.237 |
| trend: heavier in what has been rising | end-2014 list (decides) |                 0.819 |      0.223 |       0.209 |        1.022 |         0.982 |      -0.341 |       -0.335 |        0.767 |        0.719 |
| dip: heavier in what just fell | end-2014 list (decides)         |                 0.001 |      0.156 |       0.209 |        0.766 |         0.982 |      -0.379 |       -0.335 |        0.137 |        0.000 |
| ew: heavier in the volatile names | shipped list (reported)      |                 0.997 |      0.364 |       0.328 |        1.249 |         1.230 |      -0.443 |       -0.417 |        0.999 |        0.693 |
| trend: heavier in what has been rising | shipped list (reported) |                 0.440 |      0.327 |       0.328 |        1.204 |         1.230 |      -0.410 |       -0.417 |        0.522 |        0.416 |
| dip: heavier in what just fell | shipped list (reported)         |                 0.008 |      0.286 |       0.328 |        1.090 |         1.230 |      -0.445 |       -0.417 |        0.025 |        0.059 |

- Decision: **no change**: no tilt clears the bar
