"""Does the favourites sleeve have a tide, a cut, or anything a learner could use? Writes reports/fav_tide_results.md.
Run: python fav_tide_study.py [--fetch-limit N]
     (reads the fav_backtest caches read-only; writes data/fav_tide_bets.pkl and data/fav_tide_paths.pkl, gitignored)

Pre-registered 2026-11-30, before any result was seen. Same bets as fav_backtest.py: favourite side 0.85-0.97 at its
decision time, volume >= $1,000, clean 1/0 settlements, its costs and fee table, its clusters (sports: game day,
non-sports: event; keyed group|cluster as in its pooled figures) and its cluster bootstrap. p values are two-sided
cluster-bootstrap p; Holm (correlations.holm) across sports / non-sports / pooled within each part.
  Part 1, the tide: trend = favourite price at decision (the fav_backtest price) - the hourly price nearest 72h earlier,
    taken from 60-84h earlier (none there -> skipped, counted). Buckets: falling (trend <= -0.03), flat, rising
    (>= +0.03). Test: ROI(rising) - ROI(falling). Pass: 95% CI excludes 0, Holm p < 0.05, and both chronological
    halves have the same sign as the whole.
  Part 2, cut v1: entry = price + 1c (fav_backtest's entry cost c). After entry, the first hourly price q of the held
    side with q <= c - 0.15 -> sell at s = max(q - 0.01, 0), paying rate*s*(1-s) per share on the sale:
    pnl = (s - rate*s*(1-s) - c - rate*p*(1-p)) / c. Otherwise hold to resolution (fav_backtest pnl). Path = hourly
    points after the decision up to the market's close. Paired (cut - hold) per bet. Pass ("the cut helps"): 95% CI
    entirely above 0, Holm p < 0.05, both halves positive.
  Part 3, a learner: outcome = favourite won. Inputs known at entry: logit(price), group, log(1 + days from decision to
    scheduled end), log lifetime volume (mild look-ahead, as in fav_backtest), 72h trend, sports. Bets with a trend,
    sorted by decision time: the first 70% fit, the rest (all decided at or after the cut-off time) judge. Two L2
    logistic regressions (penalty 1 on standardised inputs, intercept free): price only vs all inputs. Judging-set log
    loss, improvement = price-only minus full, cluster-bootstrap CI; ROI of the half of judging bets with the highest
    (full-model probability - price) against ROI of all judging bets. Placebo: outcomes shuffled within group 200
    times, both models refit, improvement recomputed. Pass: CI excludes 0 (above), the real improvement beats >= 95%
    of the shuffles, and the top-half ROI beats the all-bets ROI.
  A part's verdict is "passes" if any of its three populations passes.
Hourly paths: CLOB /prices-history, fidelity=60, <= 14-day startTs/endTs windows (as pm_study), <= 3 requests at a time,
<= 1,500 HTTP calls in total including retries. The fav_backtest cache holds one price per market, and one bet needs
at least one window, so only a sample fits: a random permutation of all bets (seed SEED, all groups together) is
walked and bets are taken while their planned windows fit in BUDGET - RESERVE. Bets not in that sample, or whose
windows failed, are counted as skipped in every part. Only token 0's history is stored by fav_backtest; when the
favourite is token 1 its price is taken as 1 - token 0's price.
"""
import math
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests

import fav_backtest as F
from correlations import holm

SRC = r"c:\Users\tyler\quant-trading\data"  # fav_backtest caches, read only (written only by fav_backtest.py)
PATHS = "data/fav_tide_paths.pkl"            # this script's network cache (written only by this script)
BETS = "data/fav_tide_bets.pkl"              # the rebuilt fav_backtest bet list (written only by this script)
OUT = "reports/fav_tide_results.md"
CLOB = "https://clob.polymarket.com"
UA = {"User-Agent": "research-client"}
SEED = 20261130
BUDGET, RESERVE, WORKERS = 1500, 60, 3
LOOK, LOOK_LO, LOOK_HI = 72, 60, 84          # hours before the decision
FALL, RISE = -0.03, 0.03
CUT_DROP, CUT_SLIP = 0.15, 0.01
EPS = 1e-9
NB = 2000
N_PLACEBO = 200
PENALTY = 1.0
H, D = F.H, F.D
WIN = 14 * D


# ---------------- the bet list (fav_backtest's, rebuilt from its caches without any network) ----------------
def load_bets():
    if os.path.exists(BETS):
        return pd.read_pickle(BETS)  # written only by this script
    meta = {}
    orig = F.candidates

    def cand(e, group, sports):  # fav_backtest's rows, plus the market's scheduled end and close time
        rows = orig(e, group, sports)
        if rows:
            by = {str(m["id"]): m for m in e["markets"]}
            for r in rows:
                m = by[r["mid"]]
                meta[r["mid"]] = (F.ts(m.get("endDate")), F.ts(m.get("closedTime")))
        return rows

    def fetch(name, tag, lag, key="tag_id"):  # never refetched: a missing cache is an error
        return pd.read_pickle(os.path.join(SRC, f"fav_events_{'s_' if key == 'series_id' else ''}{name}.pkl"))

    F.candidates, F.fetch_tag = cand, fetch
    try:
        cands = F.build_candidates()
    finally:
        F.candidates = orig
    cache = pd.read_pickle(os.path.join(SRC, "fav_prices.pkl"))
    sm = cands.sample(frac=1, random_state=11).groupby("group").head(F.CAP).copy()  # fav_backtest.priced's sample
    sm["p0"] = sm["mid"].map(lambda k: cache.get(k)).astype(float)
    b = F.bets(sm)
    b["end"] = b["mid"].map(lambda k: meta[k][0])
    b["closed"] = b["mid"].map(lambda k: meta[k][1])
    b = b.reset_index(drop=True)
    os.makedirs("data", exist_ok=True)
    pd.to_pickle(b, BETS)
    return b


# ---------------- pure pieces (tested offline) ----------------
def bucket(trend):
    t = round(float(trend), 9)
    return "falling" if t <= FALL else ("rising" if t >= RISE else "flat")


def trend_of(s, dec, p):
    """p minus the hourly favourite price nearest dec-72h within [dec-84h, dec-60h] (ties: the earlier); nan if none."""
    lo, hi, mid = dec - LOOK_HI * H, dec - LOOK_LO * H, dec - LOOK * H
    w = s[(s.index >= lo) & (s.index <= hi)]
    if w.empty:
        return np.nan
    dist = np.abs((w.index - mid).total_seconds())
    return float(p - w.iloc[int(np.argmin(dist))])


def cut_pnl(p, q, rate):
    """Profit per $1 from buying at p (+1c, fee rate*p*(1-p)) and selling at q - 1c (fee rate*s*(1-s))."""
    c = p + F.SPREAD
    s = max(q - CUT_SLIP, 0.0)
    return (s - rate * s * (1 - s) - c - rate * p * (1 - p)) / c


def simulate_cut(path, p, won, rate):
    """path: hourly favourite prices after entry (up to close). Returns (pnl, cut?, time, sale price q)."""
    trig = p + F.SPREAD - CUT_DROP
    hit = path[path <= trig + EPS]
    if len(hit):
        q = float(hit.iloc[0])
        return cut_pnl(p, q, rate), True, hit.index[0], q
    return float(F.pnl(p, won, rate)), False, None, np.nan


def time_split(dec, frac=0.7):
    """Boolean mask of the fit set: decisions before the decision time of the bet at position ceil(frac*n)."""
    order = np.sort(np.asarray(dec))
    cut = order[int(math.ceil(frac * len(order)))]
    return np.asarray(dec) < cut


def windows(dec, closed):
    a, b = dec - (LOOK_HI + 1) * H, max(closed, dec) + H
    out = []
    while a < b:
        out.append((int(a.timestamp()), int(min(a + WIN, b).timestamp())))
        a = a + WIN
    return out


def plan(b, budget=BUDGET - RESERVE, seed=SEED):
    """Random prefix of all bets whose windows fit the request budget."""
    perm = np.random.default_rng(seed).permutation(len(b))
    take, used = [], 0
    for i in perm:
        k = len(windows(b.dec.iat[i], b.closed.iat[i]))
        if used + k > budget:
            break
        take.append(i)
        used += k
    return sorted(take), used


# ---------------- network ----------------
class Fetcher:
    def __init__(self):
        self.c = pd.read_pickle(PATHS) if os.path.exists(PATHS) else {"n_requests": 0, "w": {}}
        self.lock = threading.Lock()

    def call(self, key):
        token, a, b = key
        for i in range(4):
            with self.lock:
                if self.c["n_requests"] >= BUDGET:
                    return None
                self.c["n_requests"] += 1
            try:
                r = requests.get(f"{CLOB}/prices-history", params=dict(market=token, startTs=a, endTs=b, fidelity=60),
                                 headers=UA, timeout=60)
            except requests.RequestException:
                time.sleep(2 ** i)
                continue
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(min(2 ** (i + 1), 30))
                continue
            if r.status_code != 200:
                return None
            return [(int(p["t"]), float(p["p"])) for p in r.json().get("history", [])]
        return None

    def run(self, keys, limit=None):
        todo = [k for k in keys if k not in self.c["w"]]
        if limit is not None:
            todo = todo[:limit]
        print(f"fetching {len(todo)} windows ({self.c['n_requests']} requests used so far)", flush=True)
        for i in range(0, len(todo), 60):
            part = todo[i:i + 60]
            with ThreadPoolExecutor(WORKERS) as ex:
                for k, v in zip(part, ex.map(self.call, part)):
                    self.c["w"][k] = v
            pd.to_pickle(self.c, PATHS)
            print(f"  {min(i + 60, len(todo))}/{len(todo)}  requests used {self.c['n_requests']}", flush=True)
            if self.c["n_requests"] >= BUDGET:
                break
        return self.c


def fav_series(c, r):
    pts, ok = {}, True
    for a, b in windows(r["dec"], r["closed"]):
        v = c["w"].get((r["token"], a, b))
        if v is None:
            ok = False
            continue
        pts.update(v)
    if not ok:
        return None
    s = pd.Series({pd.Timestamp(t, unit="s", tz="UTC"): x for t, x in pts.items()}, dtype=float).sort_index()
    return s if r["p0"] >= 0.5 else 1 - s


# ---------------- statistics ----------------
def keyed(df):
    return df.assign(key=df.group + "|" + df.cluster.astype(str))


def boot_draws(keys, seed):
    codes, uniq = pd.factorize(keys)
    idx = np.random.default_rng(seed).integers(0, len(uniq), (NB, len(uniq)))
    return codes, len(uniq), idx


def csum(codes, k, x):
    return np.bincount(codes, weights=np.asarray(x, float), minlength=k)


def pboot(boot, est):
    boot = boot[~np.isnan(boot)]
    if not len(boot):
        return np.nan
    return float(min(1.0, 2 * min((boot <= 0).mean(), (boot >= 0).mean())))


def diff_boot(df, a_mask, b_mask, val, seed=0):
    """mean(val | a) - mean(val | b) and its cluster-bootstrap draws (a, b from one cluster resample)."""
    codes, k, idx = boot_draws(df.key, seed)
    v = df[val].to_numpy(float)
    sa, ca = csum(codes, k, v * a_mask), csum(codes, k, a_mask)
    sb, cb = csum(codes, k, v * b_mask), csum(codes, k, b_mask)
    with np.errstate(invalid="ignore", divide="ignore"):
        boot = sa[idx].sum(1) / ca[idx].sum(1) - (sb[idx].sum(1) / cb[idx].sum(1) if b_mask is not None else 0)
    est = v[a_mask.astype(bool)].mean() - v[b_mask.astype(bool)].mean()
    return est, boot


def mean_boot(df, val, seed=0):
    codes, k, idx = boot_draws(df.key, seed)
    s, c = csum(codes, k, df[val]), csum(codes, k, np.ones(len(df)))
    return float(df[val].mean()), s[idx].sum(1) / c[idx].sum(1)


def ci(boot):
    return np.nanpercentile(boot, 2.5), np.nanpercentile(boot, 97.5)


def halves(df, f):
    d = df.sort_values("dec")
    h = len(d) // 2
    return f(d.iloc[:h]), f(d.iloc[h:])


def pct(x):
    return F.pct(x)


# ---------------- logistic regression (L2, Newton) ----------------
def logit(x):
    x = np.clip(np.asarray(x, float), 1e-6, 1 - 1e-6)
    return np.log(x / (1 - x))


def fit_lr(X, y, lam=PENALTY, iters=50):
    X1 = np.column_stack([np.ones(len(X)), X])
    w = np.zeros(X1.shape[1])
    pen = np.full(X1.shape[1], lam)
    pen[0] = 0.0
    for _ in range(iters):
        q = 1 / (1 + np.exp(-(X1 @ w)))
        g = X1.T @ (y - q) - pen * w
        Hm = (X1 * (q * (1 - q))[:, None]).T @ X1 + np.diag(pen)
        step = np.linalg.solve(Hm, g)
        w += step
        if np.abs(step).max() < 1e-8:
            break
    return w


def predict(w, X):
    return 1 / (1 + np.exp(-(np.column_stack([np.ones(len(X)), X]) @ w)))


def logloss(y, q):
    q = np.clip(q, 1e-12, 1 - 1e-12)
    return -(y * np.log(q) + (1 - y) * np.log(1 - q))


def design(d, fit):
    """Price-only and full design matrices, standardised on the fit rows; groups one-hot from the fit rows."""
    num = pd.DataFrame({"lp": logit(d.p), "days": np.log1p(d.days), "lvol": np.log(d.vol), "trend": d.trend,
                        "sports": d.sports.astype(float)})
    mu, sd = num[fit].mean(), num[fit].std(ddof=0).replace(0, 1)
    z = (num - mu) / sd
    groups = sorted(d.group[fit].unique())
    G = np.column_stack([(d.group == g).to_numpy(float) for g in groups])
    return z[["lp"]].to_numpy(), np.column_stack([z.to_numpy(), G])


def learner_gain(d, fit, y, Xp, Xf):
    jd = ~fit
    qp = predict(fit_lr(Xp[fit], y[fit]), Xp[jd])
    qf = predict(fit_lr(Xf[fit], y[fit]), Xf[jd])
    return logloss(y[jd], qp), logloss(y[jd], qf), qf


# ---------------- the parts ----------------
POPS = (("sports", lambda d: d[d.sports]), ("non-sports", lambda d: d[~d.sports]), ("pooled", lambda d: d))


def part1(t):
    rows, tests = [], []
    for name, sel in POPS:
        d = sel(t)
        for bk in ("falling", "flat", "rising"):
            x = d[d.bucket == bk]
            if len(x):
                r, lo, hi, _ = F.cluster_stats(x.assign(cluster=x.key))
                rows.append(dict(pop=name, bucket=bk, n=len(x), clusters=x.key.nunique(), win=x.won.mean(),
                                 price=x.p.mean(), trend=x.trend.mean(), roi=r, lo=lo, hi=hi))
        ri, fa = (d.bucket == "rising").to_numpy(float), (d.bucket == "falling").to_numpy(float)
        est, boot = diff_boot(d, ri, fa, "pnl", seed=1)
        h1, h2 = halves(d, lambda x: x[x.bucket == "rising"].pnl.mean() - x[x.bucket == "falling"].pnl.mean())
        tests.append(dict(pop=name, est=est, lo=ci(boot)[0], hi=ci(boot)[1], p=pboot(boot, est), h1=h1, h2=h2,
                          nan_draws=int(np.isnan(boot).sum())))
    adj = holm({r["pop"]: r["p"] for r in tests})
    for r in tests:
        r["holm"] = adj[r["pop"]]
        r["pass"] = bool((r["lo"] > 0 or r["hi"] < 0) and r["holm"] < 0.05
                         and np.sign(r["h1"]) == np.sign(r["h2"]) == np.sign(r["est"]))
    return pd.DataFrame(rows), pd.DataFrame(tests)


def part2(c):
    tests = []
    for name, sel in POPS:
        d = sel(c)
        est, boot = mean_boot(d, "dcut", seed=2)
        h1, h2 = halves(d, lambda x: x.dcut.mean())
        cut = d[d.cut]
        tests.append(dict(pop=name, n=len(d), clusters=d.key.nunique(), ncut=len(cut), cut_won=int(cut.won.sum()),
                          cut_lost=int((1 - cut.won).sum()), hold=d.pnl.mean(), withcut=d.pnl_cut.mean(), est=est,
                          lo=ci(boot)[0], hi=ci(boot)[1], p=pboot(boot, est), h1=h1, h2=h2,
                          q_cut=cut.q.mean() if len(cut) else np.nan,
                          hold_cut=cut.pnl.mean() if len(cut) else np.nan,
                          cut_cut=cut.pnl_cut.mean() if len(cut) else np.nan))
    adj = holm({r["pop"]: r["p"] for r in tests})
    for r in tests:
        r["holm"] = adj[r["pop"]]
        r["pass"] = bool(r["lo"] > 0 and r["holm"] < 0.05 and r["h1"] > 0 and r["h2"] > 0)
    return pd.DataFrame(tests)


def part3(t):
    d = t.sort_values("dec").reset_index(drop=True)
    fit = time_split(d.dec)
    y = d.won.to_numpy(float)
    Xp, Xf = design(d, fit)
    llp, llf, qf = learner_gain(d, fit, y, Xp, Xf)
    jd = d[~fit].copy()
    jd["gain"] = llp - llf
    est, boot = mean_boot(jd, "gain", seed=3)
    jd["edge"] = qf - jd.p.to_numpy()
    top = jd.sort_values("edge", ascending=False, kind="mergesort").iloc[:len(jd) // 2]
    rng = np.random.default_rng(SEED + 3)
    gidx = [np.flatnonzero((d.group == g).to_numpy()) for g in d.group.unique()]
    sh = []
    for _ in range(N_PLACEBO):
        ys = y.copy()
        for ix in gidx:
            ys[ix] = y[rng.permutation(ix)]
        a, b_, _ = learner_gain(d, fit, ys, Xp, Xf)
        sh.append(a.mean() - b_.mean())
    sh = np.array(sh)
    r_top = F.cluster_stats(top.assign(cluster=top.key))
    r_all = F.cluster_stats(jd.assign(cluster=jd.key))
    res = dict(n=len(d), n_fit=int(fit.sum()), n_judge=int((~fit).sum()), fit_first=d.dec[fit].min(),
               fit_last=d.dec[fit].max(), judge_first=d.dec[~fit].min(), judge_last=d.dec[~fit].max(),
               win_fit=y[fit].mean(), win_judge=y[~fit].mean(),
               ll_price=llp.mean(), ll_full=llf.mean(), est=est, lo=ci(boot)[0], hi=ci(boot)[1],
               beat=float((sh < est).mean()), sh_med=float(np.median(sh)), sh_95=float(np.percentile(sh, 95)),
               n_top=len(top), roi_top=r_top[0], top_lo=r_top[1], top_hi=r_top[2],
               roi_all=r_all[0], all_lo=r_all[1], all_hi=r_all[2],
               judge_clusters=jd.key.nunique())
    res["pass"] = bool(res["lo"] > 0 and res["beat"] >= 0.95 and res["roi_top"] > res["roi_all"])
    w = fit_lr(Xf[fit], y[fit])
    names = ["logit price", "log(1+days to end)", "log volume", "72h trend", "sports"] + \
            [f"group {g}" for g in sorted(d.group[fit].unique())]
    coefs = pd.Series(w[1:], index=names)
    return res, coefs


# ---------------- main ----------------
def build(b, c, take):
    rows = []
    for i in take:
        r = b.iloc[i].to_dict()
        s = fav_series(c, r)
        if s is None:
            rows.append(dict(i=i, fetched=False))
            continue
        tr = trend_of(s, r["dec"], r["p"])
        post = s[(s.index > r["dec"]) & (s.index <= r["closed"])]
        pc, did, when, q = simulate_cut(post, r["p"], r["won"], r["rate"])
        rows.append(dict(i=i, fetched=True, trend=tr, n_post=len(post), pnl_cut=pc, cut=did, cut_at=when, q=q))
    x = pd.DataFrame(rows).set_index("i")
    out = keyed(b.loc[x.index]).join(x)
    out["days"] = (out.end - out.dec) / D
    return out


def main():
    b = load_bets()
    take, planned = plan(b)
    keys = list(dict.fromkeys((b.token.iat[i], a, z) for i in take for a, z in windows(b.dec.iat[i], b.closed.iat[i])))
    lim = int(sys.argv[sys.argv.index("--fetch-limit") + 1]) if "--fetch-limit" in sys.argv else None
    c = Fetcher().run(keys, lim)
    if lim is not None:
        return
    s = build(b, c, take)
    got = s[s.fetched.astype(bool)].copy()
    got["cut"] = got.cut.astype(bool)
    got["dcut"] = got.pnl_cut - got.pnl
    t = got[got.trend.notna()].copy()
    t["bucket"] = t.trend.map(bucket)
    p1_rows, p1 = part1(t)
    p2 = part2(got)
    p3, coefs = part3(t)
    write_report(b, take, planned, c, s, got, t, p1_rows, p1, p2, p3, coefs)


def fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def write_report(b, take, planned, c, s, got, t, p1_rows, p1, p2, p3, coefs):
    nb, ns, nf, nt = len(b), len(s), len(got), len(t)
    v1, v2 = p1["pass"].any(), p2["pass"].any()
    pool1, pool2 = p1.set_index("pop").loc["pooled"], p2.set_index("pop").loc["pooled"]
    failed = int((~s.fetched).sum())
    cov = pd.DataFrame({"bets (fav_backtest)": b.groupby("group").size(),
                        "in random sample": s.groupby("group").size(),
                        "path fetched": got.groupby("group").size(),
                        "with 72h trend": t.groupby("group").size()}).fillna(0).astype(int)
    passing = [r for _, r in p1.iterrows() if r["pass"]]
    if passing:
        how = "; ".join(f"{r['pop']}: {'falling beat rising' if r.est < 0 else 'rising beat falling'}"
                        for r in passing)
        v1_word = f"passes for {', '.join(r['pop'] for r in passing)} only ({how})"
        if any(r.est < 0 for r in passing):
            v1_word += ", which is the opposite of following the tide"
    else:
        v1_word = "does not pass"
    thin = p1_rows[p1_rows["pop"].isin([r["pop"] for r in passing]) & ((p1_rows.n < 30) | (p1_rows.win >= 1.0))]
    v2_word = "passes" if v2 else ("does not pass; the cut cost money" if pool2.hi < 0 else "does not pass")
    L = ["# Tide, cut and learner on the favourites sleeve (pre-registered study)",
         f"Generated {pd.Timestamp.now(tz='UTC'):%Y-%m-%d} by `fav_tide_study.py`. Same bets, costs, fees and clusters as "
         "`fav_backtest.py` (window 2024-01-01 → 2026-11-20). Rules fixed before any result was seen (script docstring).",
         "", "## Verdicts", "",
         f"1. **Tide (follow the trend): {v1_word}.** Pooled, bets whose price rose ≥ 3¢ in "
         f"the 72 hours before entry returned {pct(pool1.est)} per $ more than bets whose price fell ≥ 3¢ "
         f"(95% CI [{pct(pool1.lo)}, {pct(pool1.hi)}], Holm p {fmt_p(pool1.holm)}; halves {pct(pool1.h1)} / "
         f"{pct(pool1.h2)}). Sports and non-sports separately: "
         + "; ".join(f"{r['pop']} {pct(r.est)} [{pct(r.lo)}, {pct(r.hi)}] {'pass' if r['pass'] else 'no pass'}"
                     for _, r in p1[p1['pop'] != 'pooled'].iterrows()) + "."
         + ("" if thin.empty else " **Read with care:** the passing result rests on "
            + "; ".join(f"{r['pop']} {r.bucket}: {r.n} bets, win rate {r.win:.3f}" for _, r in thin.iterrows())
            + ". A bucket in which every bet won gives the bootstrap no losing bet to resample, so its interval "
              "is far narrower than the real uncertainty"
            + "".join(f" (at this sample's {t.won.mean():.0%} win rate, {r.n} winners in a row happen "
                      f"{t.won.mean() ** r.n:.0%} of the time by luck alone)"
                      for _, r in thin[thin.win >= 1.0].head(1).iterrows())
            + ". The test passes as pre-registered; it is not a reason to change the sleeves."),
         f"2. **Cut v1 (sell if the price falls 15¢ below entry): {v2_word}.** Pooled, "
         f"cutting changed return per $ by {pct(pool2.est)} (holding {pct(pool2.hold)} → with the cut "
         f"{pct(pool2.withcut)}; 95% CI [{pct(pool2.lo)}, {pct(pool2.hi)}], Holm p {fmt_p(pool2.holm)}; halves "
         f"{pct(pool2.h1)} / {pct(pool2.h2)}). {int(pool2.ncut)} of {int(pool2.n)} bets were cut; "
         f"{int(pool2.cut_won)} of those would have won and {int(pool2.cut_lost)} would have lost.",
         f"3. **Learner (anything beyond price): {'passes' if p3['pass'] else 'does not pass'}.** On the last 30% of "
         f"bets, adding group, days to end, volume, 72h trend and sports to price changed log loss by "
         f"{p3['est']:+.4f} per bet (positive = better; 95% CI [{p3['lo']:+.4f}, {p3['hi']:+.4f}]); it beat "
         f"{p3['beat'] * 100:.0f}% of {N_PLACEBO} shuffled-outcome placebos (needs 95%). Betting only the half it "
         f"liked best returned {pct(p3['roi_top'])} per $ against {pct(p3['roi_all'])} for all judging bets.",
         "", f"**Sample.** fav_backtest's {nb:,} bets; the price cache holds one price per market, so hourly paths "
         f"had to be fetched, and the request budget covered a random {ns:,} of them ({ns / nb:.1%}, seed {SEED}, "
         f"drawn across all groups together). Paths fetched: {nf:,} ({failed} failed). Part 1 and Part 3 use the "
         f"{nt:,} of those with a price 60–84 h before the decision ({nf - nt:,} skipped for having none); Part 2 "
         f"uses all {nf:,}. Unsampled bets ({nb - ns:,}) count as skipped. Network: {c['n_requests']} CLOB requests "
         f"(budget {BUDGET}).", ""]
    # Part 1 tables
    L += ["## Part 1: the tide", "",
          "Trend = favourite price at the decision − its hourly price nearest 72 h earlier (60–84 h window). "
          "ROI/$ after the 1¢ spread and fees; CI = bootstrap over clusters (sports: game day; non-sports: event; "
          "keyed by group).", "",
          "| population | bucket | bets | clusters | win rate | avg price | avg trend | ROI/$ | 95% CI (cluster boot) |",
          "|---|---|---|---|---|---|---|---|---|"]
    for _, r in p1_rows.iterrows():
        L.append(f"| {r['pop']} | {r.bucket} | {r.n} | {r.clusters} | {r.win:.3f} | {r.price:.3f} | {r.trend:+.3f} | "
                 f"{pct(r.roi)} | [{pct(r.lo)}, {pct(r.hi)}] |")
    L += ["", "Test: ROI(rising) − ROI(falling).", "",
          "| population | rising − falling | 95% CI | p (boot, 2-sided) | Holm p | first half | second half | passes |",
          "|---|---|---|---|---|---|---|---|"]
    for _, r in p1.iterrows():
        L.append(f"| {r['pop']} | {pct(r.est)} | [{pct(r.lo)}, {pct(r.hi)}] | {fmt_p(r.p)} | {fmt_p(r.holm)} | "
                 f"{pct(r.h1)} | {pct(r.h2)} | {'yes' if r['pass'] else 'no'} |")
    # Part 2
    L += ["", "## Part 2: cut v1", "",
          "Entry = price + 1¢. Cut: first hourly price after entry at or below entry − 0.15; sold at that price − 1¢ "
          "with the same fee formula on the sale. Paired difference = return with the cut − return holding, same bet.",
          "", "| population | bets | clusters | cut | cut, then won | cut, then lost | hold ROI/$ | with cut ROI/$ | "
          "difference | 95% CI | p (boot) | Holm p | halves | passes |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in p2.iterrows():
        L.append(f"| {r['pop']} | {r.n} | {r.clusters} | {r.ncut} | {r.cut_won} | {r.cut_lost} | {pct(r.hold)} | "
                 f"{pct(r.withcut)} | {pct(r.est)} | [{pct(r.lo)}, {pct(r.hi)}] | {fmt_p(r.p)} | {fmt_p(r.holm)} | "
                 f"{pct(r.h1)} / {pct(r.h2)} | {'yes' if r['pass'] else 'no'} |")
    L += ["", "On the cut bets only (pooled): average sale-trigger price "
          f"{pool2.q_cut:.3f}; holding them returned {pct(pool2.hold_cut)} per $, cutting them {pct(pool2.cut_cut)}.",
          f"Bets with no hourly point after entry (cannot be cut, held): {int((got.n_post == 0).sum())}."]
    # Part 3
    L += ["", "## Part 3: what could a learner use", "",
          f"Bets with a 72h trend, by decision time: fit {p3['n_fit']:,} ({p3['fit_first']:%Y-%m-%d} → "
          f"{p3['fit_last']:%Y-%m-%d}, win rate {p3['win_fit']:.3f}), judge {p3['n_judge']:,} "
          f"({p3['judge_first']:%Y-%m-%d} → {p3['judge_last']:%Y-%m-%d}, win rate {p3['win_judge']:.3f}, "
          f"{p3['judge_clusters']} clusters). No bet in the judging set was decided before the last fitted bet.", "",
          "| measure | value |", "|---|---|",
          f"| log loss, price only | {p3['ll_price']:.4f} |",
          f"| log loss, price + other inputs | {p3['ll_full']:.4f} |",
          f"| improvement (price only − full) | {p3['est']:+.4f} [{p3['lo']:+.4f}, {p3['hi']:+.4f}] |",
          f"| placebo: shuffles the real improvement beats | {p3['beat'] * 100:.1f}% (shuffle median {p3['sh_med']:+.4f}, "
          f"95th pct {p3['sh_95']:+.4f}) |",
          f"| ROI/$, top half by (model − price), {p3['n_top']} bets | {pct(p3['roi_top'])} [{pct(p3['top_lo'])}, "
          f"{pct(p3['top_hi'])}] |",
          f"| ROI/$, all judging bets, {p3['n_judge']} bets | {pct(p3['roi_all'])} [{pct(p3['all_lo'])}, "
          f"{pct(p3['all_hi'])}] |",
          f"| passes | {'yes' if p3['pass'] else 'no'} |", "",
          "Fitted coefficients of the full model (standardised inputs; for reading only, not tested):", "",
          "| input | coefficient |", "|---|---|"] + [f"| {k} | {v:+.3f} |" for k, v in coefs.items()]
    L += ["", "## How each number was made", "",
          "- **Bets.** Rebuilt from fav_backtest's own caches with its own functions (`build_candidates`, its seeded "
          f"sample of ≤ {F.CAP} markets per group, `bets`): {nb:,} bets, identical to its report. No price was refetched.",
          "- **Sample for the paths.** All bets were put in one random order (seed "
          f"{SEED}); bets were taken from the top while their hourly windows (≤ 14 days each, from 85 h before the "
          f"decision to 1 h after the market closed) fitted in {BUDGET - RESERVE} requests, leaving {RESERVE} for "
          f"retries. {ns:,} bets, {planned} planned windows.",
          "- **Favourite's hourly price.** CLOB `/prices-history` at fidelity 60 for outcome 0's token (the only token "
          "fav_backtest stores); when the favourite was outcome 1 its price is 1 − outcome 0's.",
          "- **Trend.** The decision-time price is fav_backtest's (last hourly point ≤ decision); the earlier price is "
          "the hourly point closest to 72 h before (60–84 h window). Bucket edges −0.03 / +0.03 inclusive.",
          "- **Returns.** `fav_backtest.pnl`: (won − c)/c − rate·p(1−p)/c, c = p + 0.01, fee rates as fav_backtest "
          "(sports 0.03 → 0.05 from 2026-07-10, geopolitics 0, crypto 0.07, other non-sports 0.04). A cut sells at "
          "s = max(q − 0.01, 0): (s − rate·s(1−s) − c − rate·p(1−p))/c.",
          "- **Intervals.** 2,000 bootstrap draws over clusters (sports: game day; non-sports: event; keyed group|cluster "
          "as fav_backtest's pooled figures). For differences both sides come from the same draw. p = two-sided "
          "bootstrap p; Holm over sports / non-sports / pooled within each part. Halves = the population's bets in "
          "decision-time order, split at the middle.",
          f"- **Learner.** Logistic regressions with an L2 penalty of {PENALTY} on standardised inputs (fit-set mean "
          "and sd), fitted by Newton's method. Price enters as logit(price); days = scheduled end − decision; volume "
          "= lifetime volume (a mild look-ahead, as in fav_backtest: it includes trading after the bet). The 70/30 cut "
          "is a time: fit = decided before the 70th-percentile decision time, judge = at or after it. Placebo: "
          f"outcomes shuffled within group over all {p3['n']:,} bets, both models refit, {N_PLACEBO} times (seed "
          f"{SEED + 3}).", "",
          "## Coverage (bets by group)", "", cov.to_markdown(), "",
          "## What could not be done, and caveats", "",
          f"- **Not every bet.** The rules ask for every bet; one bet needs at least one request and the budget is "
          f"{BUDGET}, so only the random {ns / nb:.0%} sample above could be priced. The tests are the pre-registered "
          "ones on that sample; unpriced bets are counted as skipped. Intervals are correspondingly wider than a full "
          "run would give.",
          "- Hourly CLOB prices are a sampled mid/last, not an executable bid. The cut is checked once an hour, so a "
          "price that collapses within the hour (a game decided, a market resolved) is sold at the first hourly "
          "point below the trigger, which can be far below it; the live cut code reads the book only when the "
          "workflow runs, which is coarser still.",
          "- Outcome 1's price is taken as 1 − outcome 0's; real books differ by the spread.",
          f"- **No 72 h price for {nf - nt:,} of {nf:,} bets ({(nf - nt) / nf:.0%}):** the market did not exist yet. "
          "Worst: " + ", ".join(f"{g} {int(r['with 72h trend'])}/{int(r['path fetched'])}" for g, r in
                                cov[cov['path fetched'] >= 10].assign(sh=lambda x: x['with 72h trend'] / x['path fetched'])
                                .sort_values('sh').head(5).iterrows())
          + " (with a trend / fetched). Tennis and esports matches are mostly listed less than 2½ days before play, "
          "so the tide cannot be measured for them at 72 h.",
          f"- **Sports 'rising' is mostly listing, not news.** The average sports trend in the rising bucket is "
          f"{p1_rows.set_index(['pop', 'bucket']).loc[('sports', 'rising'), 'trend']:+.3f}: many game markets sit "
          "near their opening price three days out and move to the favourite's price as the game nears. Only "
          f"{p1_rows.set_index(['pop', 'bucket']).loc[('sports', 'falling'), 'n']} sports favourites fell ≥ 3¢.",
          f"- The cut triggers often: {int(pool2.ncut)} of {int(pool2.n)} bets ({pool2.ncut / pool2.n:.0%}) touched "
          f"entry − 15¢ at some hourly point, and {int(pool2.cut_won)} of those went on to win: most dips recover, "
          "so selling them locks in a loss on bets that would have paid.",
          "- As in fav_backtest: fees applied retroactively, survivorship (only cleanly settled markets), non-sports "
          "decision from the end date Gamma shows now, lifetime volume as a liquidity proxy."]
    L += ["", "## Facts to record at the moment a bet is placed (for a learner later)", "",
          "Only inputs this study found available at entry and free of look-ahead:", "",
          "- the price at entry (the price paid, and the CLOB hourly price at that moment);",
          "- the group (league / category) and whether it is sports;",
          "- the entry time and the market's scheduled end time (so days to scheduled end);",
          "- the favourite's CLOB hourly price 60–84 h before entry (the 72 h trend), or a note that the market did "
          "not exist yet;",
          "- the token held (and the other outcome's token), so the hourly path after entry can be scored for cuts;",
          "- then, when it settles, the outcome (won / lost).",
          "",
          "Not on the list: lifetime volume (known only after the market closes, so look-ahead). Volume traded up to "
          "entry would be a fair substitute, but this study did not have it and did not test it."]
    os.makedirs("reports", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L[:12]))
    print(f"... written {OUT}")


if __name__ == "__main__":
    main()
