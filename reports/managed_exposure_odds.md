# Calculated risk: borrowing modestly, and more in calm times than after shocks

Rules written in managed_exposure_odds.py before the run. P = share of simulated histories in which the arm ends with more money than the current rule at 1x.

|                                                                       |   P base |   P 1st half |   P 2nd half |   P stress |   growth a year |   worst fall |
|:----------------------------------------------------------------------|---------:|-------------:|-------------:|-----------:|----------------:|-------------:|
| 1x (the current rule) | Nasdaq-100 since 1986 (decides)               |  nan     |      nan     |      nan     |    nan     |           0.137 |       -0.829 |
| steady 1.25x | Nasdaq-100 since 1986 (decides)                        |    0.865 |        0.500 |        0.963 |      0.725 |           0.148 |       -0.905 |
| steady 1.5x | Nasdaq-100 since 1986 (decides)                         |    0.805 |        0.434 |        0.948 |      0.646 |           0.155 |       -0.949 |
| 1.25x calm / 0.625x after a shock | Nasdaq-100 since 1986 (decides)   |    0.353 |        0.203 |        0.664 |      0.207 |           0.131 |       -0.897 |
| 1.5x calm / 0.75x after a shock | Nasdaq-100 since 1986 (decides)     |    0.570 |        0.239 |        0.916 |      0.370 |           0.140 |       -0.942 |
| 1x calm / 0.5x after a shock (B2.2) | Nasdaq-100 since 1986 (decides) |    0.091 |        0.181 |        0.161 |      0.084 |           0.119 |       -0.823 |
| 1x (the current rule) | end-2014 list (decides)                       |  nan     |      nan     |      nan     |    nan     |           0.223 |       -0.341 |
| steady 1.25x | end-2014 list (decides)                                |    0.994 |        0.973 |        0.907 |      0.967 |           0.264 |       -0.415 |
| steady 1.5x | end-2014 list (decides)                                 |    0.992 |        0.965 |        0.897 |      0.956 |           0.303 |       -0.483 |
| 1.25x calm / 0.625x after a shock | end-2014 list (decides)           |    0.686 |        0.624 |        0.640 |      0.583 |           0.233 |       -0.299 |
| 1.5x calm / 0.75x after a shock | end-2014 list (decides)             |    0.947 |        0.909 |        0.839 |      0.879 |           0.270 |       -0.354 |
| 1x calm / 0.5x after a shock (B2.2) | end-2014 list (decides)         |    0.109 |        0.158 |        0.260 |      0.131 |           0.194 |       -0.241 |
| 1x (the current rule) | shipped list (reported)                       |  nan     |      nan     |      nan     |    nan     |           0.327 |       -0.410 |
| steady 1.25x | shipped list (reported)                                |    0.998 |        0.997 |        0.892 |      0.992 |           0.396 |       -0.495 |
| steady 1.5x | shipped list (reported)                                 |    0.997 |        0.995 |        0.875 |      0.988 |           0.462 |       -0.571 |
| 1.25x calm / 0.625x after a shock | shipped list (reported)           |    0.843 |        0.732 |        0.793 |      0.785 |           0.357 |       -0.384 |
| 1.5x calm / 0.75x after a shock | shipped list (reported)             |    0.987 |        0.978 |        0.896 |      0.971 |           0.421 |       -0.451 |
| 1x calm / 0.5x after a shock (B2.2) | shipped list (reported)         |    0.109 |        0.100 |        0.379 |      0.144 |           0.292 |       -0.312 |

- **steady 1.25x**: **clears both bars: candidate B3.0**. Index since 1986: P 0.86 (stress 0.72), worst fall -90% against -83% at 1x. End-2014 list: P 0.99 (stress 0.97).
- **steady 1.5x**: grows faster, at a price (worst fall not bounded). Index since 1986: P 0.81 (stress 0.65), worst fall -95% against -83% at 1x. End-2014 list: P 0.99 (stress 0.96).
- **1.25x calm / 0.625x after a shock**: does not clear the growth bar. Index since 1986: P 0.35 (stress 0.21), worst fall -90% against -83% at 1x. End-2014 list: P 0.69 (stress 0.58).
- **1.5x calm / 0.75x after a shock**: does not clear the growth bar. Index since 1986: P 0.57 (stress 0.37), worst fall -94% against -83% at 1x. End-2014 list: P 0.95 (stress 0.88).
- **1x calm / 0.5x after a shock (B2.2)**: does not clear the growth bar. Index since 1986: P 0.09 (stress 0.08), worst fall -82% against -83% at 1x. End-2014 list: P 0.11 (stress 0.13).

## Reading: the steady multiple that would have grown fastest (base costs)

- Nasdaq-100 since 1986 (decides): 1.75x (15.7% a year). 0.50x 9.2%, 1.00x 13.7%, 1.25x 14.8%, 1.50x 15.5%, 2.00x 15.4%, 3.00x 9.2%
- end-2014 list (decides): 3.00x (46.0% a year). 0.50x 12.4%, 1.00x 22.3%, 1.25x 26.4%, 1.50x 30.3%, 2.00x 37.1%, 3.00x 46.0%
- shipped list (reported): 3.00x (74.8% a year). 0.50x 17.5%, 1.00x 32.7%, 1.25x 39.6%, 1.50x 46.2%, 2.00x 58.1%, 3.00x 74.8%

## What the bars do not show (written after the first run, 2026-11-23; no bar was changed)

- The calculated-risk bar counts points of worst fall. In the 2000-2002 crash the index at 1x fell 83% and at 1.25x 90%: 7 points, but that is 17 cents left of each dollar against 10 cents, about 40% less money at the bottom. Both are ruinous.
- On the index the advantage of 1.25x comes from the second half of the 40 years; in the first half it was a coin flip.
- The recent lists say the fastest growth was at 3x. That is a decade of unusually strong technology shares speaking, not a law: since 1986 the top is at about 1.75x, flat from 1.25x to 2x, and 3x did worse than 1x.
