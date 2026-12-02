# Decision odds, 2026-11-22

Rules written in growth_odds.py before the run.

## A. 90% book + 10% gold (arm) against 100% book

|                                    |   years |   P(arm grows faster) |   P(arm Sharpe higher) |   CAGR arm |   CAGR base |   Sharpe arm |   Sharpe base |   MaxDD arm |   MaxDD base |
|:-----------------------------------|--------:|----------------------:|-----------------------:|-----------:|------------:|-------------:|--------------:|------------:|-------------:|
| QQQ 2005-2026 (decides)            |  21.722 |                 0.390 |                  0.995 |      0.149 |       0.151 |        0.802 |         0.754 |      -0.494 |       -0.534 |
| end-2014 list, live book (decides) |  11.651 |                 0.164 |                  0.966 |      0.201 |       0.209 |        1.025 |         0.982 |      -0.312 |       -0.335 |
| shipped list, live book (reported) |  11.651 |                 0.025 |                  0.943 |      0.308 |       0.328 |        1.264 |         1.230 |      -0.388 |       -0.417 |

- Decision: **no gold sleeve**

## B. Fully invested (arm) against the frozen engine with T-bills on idle cash

|                          |   years |   P(arm grows faster) |   P(arm Sharpe higher) |   CAGR arm |   CAGR base |   Sharpe arm |   Sharpe base |   MaxDD arm |   MaxDD base |
|:-------------------------|--------:|----------------------:|-----------------------:|-----------:|------------:|-------------:|--------------:|------------:|-------------:|
| ^NDX 1986-2026 (decides) |  40.155 |                 0.739 |                  0.014 |      0.141 |       0.126 |        0.636 |         0.824 |      -0.829 |       -0.345 |
| end-2014 list (decides)  |  11.651 |                 0.981 |                  0.484 |      0.209 |       0.158 |        0.982 |         0.994 |      -0.335 |       -0.222 |
| shipped list (reported)  |  11.651 |                 0.994 |                  0.361 |      0.328 |       0.237 |        1.230 |         1.279 |      -0.417 |       -0.218 |

- Decision: **keep the fully invested override**
