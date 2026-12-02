# Seeing the news and closing out: does the book lose less?

Rules written in news_stop_odds.py before the run. 'live book' is what the bot holds now. Alpaca daily bars from 2016.

|                                            |   P vs live |   P 1st half |   P 2nd half |   growth a year |   worst fall |   worst session |   worst 21 sessions |   Sharpe |
|:-------------------------------------------|------------:|-------------:|-------------:|----------------:|-------------:|----------------:|--------------------:|---------:|
| live book | end-2014 list (decides)        |     nan     |      nan     |      nan     |           0.219 |       -0.356 |          -0.120 |              -0.274 |    0.948 |
| close stop | end-2014 list (decides)       |       0.577 |        0.842 |        0.089 |           0.225 |       -0.339 |          -0.069 |              -0.150 |    1.080 |
| half after shock | end-2014 list (decides) |       0.386 |        0.724 |        0.081 |           0.209 |       -0.250 |          -0.060 |              -0.150 |    1.102 |
| stock stop | end-2014 list (decides)       |       0.144 |        0.115 |        0.394 |           0.210 |       -0.350 |          -0.117 |              -0.272 |    0.935 |
| tilt off, shock | end-2014 list (decides)  |       0.090 |        0.370 |        0.067 |           0.206 |       -0.345 |          -0.120 |              -0.282 |    0.907 |
| tilt off, wild | end-2014 list (decides)   |       0.220 |        0.615 |        0.090 |           0.206 |       -0.361 |          -0.120 |              -0.274 |    0.908 |
| gap stop | end-2014 list (decides)         |       0.449 |        0.651 |        0.117 |           0.216 |       -0.356 |          -0.054 |              -0.163 |    1.026 |
| live book | shipped list (reported)        |     nan     |      nan     |      nan     |           0.320 |       -0.411 |          -0.136 |              -0.299 |    1.103 |
| close stop | shipped list (reported)       |       0.393 |        0.711 |        0.058 |           0.311 |       -0.408 |          -0.078 |              -0.179 |    1.182 |
| half after shock | shipped list (reported) |       0.397 |        0.682 |        0.119 |           0.310 |       -0.312 |          -0.068 |              -0.169 |    1.277 |
| stock stop | shipped list (reported)       |       0.021 |        0.013 |        0.169 |           0.299 |       -0.417 |          -0.132 |              -0.296 |    1.065 |
| tilt off, shock | shipped list (reported)  |       0.129 |        0.225 |        0.194 |           0.306 |       -0.410 |          -0.134 |              -0.287 |    1.075 |
| tilt off, wild | shipped list (reported)   |       0.509 |        0.392 |        0.589 |           0.320 |       -0.411 |          -0.134 |              -0.290 |    1.115 |
| gap stop | shipped list (reported)         |       0.356 |        0.615 |        0.114 |           0.306 |       -0.411 |          -0.078 |              -0.215 |    1.138 |

- **Does any rule belong in the live book?** **No.** None grows faster than the live book by the standing bar.
- **Which lose less, and at what price?** 
  - **close stop**: worst fall smaller by 1.6% (end-2014 list) and 0.3% (shipped list); growth a year higher by 0.6% and lower by 0.9%.
  - **half after shock**: worst fall smaller by 10.6% (end-2014 list) and 9.9% (shipped list); growth a year lower by 1.0% and lower by 1.0%.
  - **tilt off, shock**: worst fall smaller by 1.0% (end-2014 list) and 0.1% (shipped list); growth a year lower by 1.2% and lower by 1.4%.

## Why closing out on the news helps less than it feels like it should

- Market shock-down days since 2018-09-28: 37. On those days the market fell -4.2% on average; 51% of that had already happened at the open, before any stop could act.
- In the 5 sessions after a close stop fired, the market returned +0.50% on average and was up 68% of the time (any 5 sessions: +0.37%, up 59%).
- Gap-down opens: 22. From that open to the same day's close the market returned +0.01% on average and rose 55% of the time.
- Times each rule fired: close stop 37, gap stop 22, any-shock 61, stock stop 125 stock-days.
