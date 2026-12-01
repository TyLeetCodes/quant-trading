"""Offline checks for fav_tide_study.py on made-up data. Run: python test_fav_tide_study.py"""
import numpy as np
import pandas as pd

import fav_tide_study as S

T = pd.Timestamp
H = pd.Timedelta(hours=1)

# bucket edges: -0.03 and +0.03 are inclusive, float noise does not move a bet across an edge
assert S.bucket(-0.03) == "falling" and S.bucket(0.03) == "rising"
assert S.bucket(0.90 - 0.93) == "falling" and S.bucket(0.88 - 0.85) == "rising"
assert S.bucket(-0.0299) == "flat" and S.bucket(0.0299) == "flat" and S.bucket(0.0) == "flat"
assert S.bucket(-0.5) == "falling" and S.bucket(0.2) == "rising"

# trend: nearest point to dec-72h inside 60-84h; none there -> nan
dec = T("2025-05-10 12:00", tz="UTC")
s = pd.Series({dec - 90 * H: 0.50, dec - 75 * H: 0.86, dec - 70 * H: 0.88, dec - 10 * H: 0.95})
assert abs(S.trend_of(s, dec, 0.90) - (0.90 - 0.88)) < 1e-12  # 70h is 2h from 72h, 75h is 3h
s2 = pd.Series({dec - 90 * H: 0.50, dec - 59 * H: 0.86})
assert np.isnan(S.trend_of(s2, dec, 0.90))
assert abs(S.trend_of(pd.Series({dec - 84 * H: 0.80}), dec, 0.90) - 0.10) < 1e-12  # window edge inclusive

# cut: a path that crosses the trigger (entry 0.90 + 0.01 = 0.91, trigger 0.76)
path = pd.Series([0.89, 0.80, 0.76, 0.40, 0.99], index=[dec + k * H for k in range(1, 6)])
pnl, cut, when, q = S.simulate_cut(path, 0.90, 1, 0.05)
assert cut and q == 0.76 and when == dec + 3 * H
# hand-computed: c = 0.91, entry fee 0.05*0.9*0.1 = 0.0045, s = 0.75, sale fee 0.05*0.75*0.25 = 0.009375
assert abs(pnl - (0.75 - 0.009375 - 0.91 - 0.0045) / 0.91) < 1e-12
assert abs(pnl - (-0.1910714286)) < 1e-9  # -0.173875 / 0.91
# a path that never reaches the trigger: held to resolution, fav_backtest's pnl
path2 = pd.Series([0.85, 0.7601, 0.80, 0.99], index=[dec + k * H for k in range(1, 5)])
pnl2, cut2, _, q2 = S.simulate_cut(path2, 0.90, 1, 0.05)
assert not cut2 and np.isnan(q2) and abs(pnl2 - ((1 - 0.91) / 0.91 - 0.0045 / 0.91)) < 1e-12
pnl3, cut3, _, _ = S.simulate_cut(path2, 0.90, 0, 0.05)
assert not cut3 and abs(pnl3 - (-1 - 0.0045 / 0.91)) < 1e-12
# an empty path is held; a price below 1c sells at 0, not below
assert not S.simulate_cut(pd.Series(dtype=float), 0.9, 1, 0.05)[1]
assert abs(S.cut_pnl(0.90, 0.005, 0.0) - (0 - 0.91) / 0.91) < 1e-12

# time split: fit strictly before judge, nothing in both, 70% fit when times are distinct
dts = pd.Series(pd.date_range("2025-01-01", periods=100, freq="h", tz="UTC")).sample(frac=1, random_state=0)
fit = S.time_split(dts)
assert fit.sum() == 70 and dts[fit].max() < dts[~fit].min()
tied = pd.Series([T("2025-01-01", tz="UTC")] * 5 + [T("2025-01-02", tz="UTC")] * 5)
ft = S.time_split(tied)  # a tie at the cut-off goes wholly to the judging side
assert not (set(tied[ft]) & set(tied[~ft]))

# windows: 14-day chunks from 85h before the decision to 1h after the close, no gap
w = S.windows(dec, dec + pd.Timedelta(days=20))
assert w[0][0] == int((dec - 85 * H).timestamp()) and w[-1][1] == int((dec + pd.Timedelta(days=20) + H).timestamp())
assert all(a2 == b1 for (_, b1), (a2, _) in zip(w, w[1:])) and len(w) == 2

# the regularised logistic regression recovers a strong made-up signal
rng = np.random.default_rng(0)
X = rng.normal(size=(2000, 1))
y = (rng.random(2000) < 1 / (1 + np.exp(-2 * X[:, 0]))).astype(float)
w = S.fit_lr(X, y)
assert 1.6 < w[1] < 2.4
print("all fav_tide_study tests passed")
