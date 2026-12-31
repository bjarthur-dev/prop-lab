"""Which narrow range is best? Every 3-point band of the rating, fair chance and value, and odds bands, at the first look.  python engine/study_ranges.py -> Record/Best Range Study.md
Guards against fooling ourselves: (1) the best band is found on odd weeks and scored on even weeks, and the other way round; (2) a shuffle test asks how good the best of N bands looks when the band means nothing; (3) ranges resample whole days."""
import sys, time; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
from study_picks import sides, boot
B = .3; NS = 400
def prep():
    X = sides(); X = X[X.op.notna() & X.ohit.notna()].copy(); X["roi"] = X.ohit * X.od - 1; X["rb"] = X.ohit * (1 + (X.od - 1) * (1 + B)) - 1; X["ev"] = X.op * X.od - 1; X["evb"] = X.op * (1 + (X.od - 1) * (1 + B)) - 1
    X["wk"] = pd.to_datetime(X.date).dt.isocalendar().week.astype(int) % 2; X["am"] = np.where(X.od >= 2, (X.od - 1) * 100, -100 / (X.od - 1)); return X
def table(X, key, col="roi", mn=150):
    g = X.groupby(key).agg(n=("roi", "size"), hit=("ohit", "mean"), said=("op", "mean"), roi=("roi", "mean"), rb=("rb", "mean"), ev=("ev", "mean")); return g[g.n >= mn]
def windows(v, y, lo, n, W):   # every possible start for a band W wide (W = 0 means "this and up"): picks, mean, z
    c, a, q = (np.bincount(v - lo, w, n) for w in (np.ones(len(v)), y, y * y)); C = lambda x: np.concatenate([[0], np.cumsum(x)])
    f = (lambda x: x[::-1].cumsum()[::-1]) if W == 0 else (lambda x: C(x)[np.minimum(np.arange(n) + W, n)] - C(x)[:n]); N, S, Q = f(c), f(a), f(q); m = S / np.maximum(N, 1); return N, m, m / np.sqrt(np.maximum(Q / np.maximum(N, 1) - m * m, 1e-9) / np.maximum(N, 1))
def check(X, v, W, mn=150):
    v = v.values.astype(int); lo, n = v.min(), v.max() - v.min() + 1; y = X.roi.values; N, m, _ = windows(v, y, lo, n, W); ok = N >= mn; b = int(np.where(ok, m, -9).argmax()); inb = lambda i, u: (u >= lo + i) & ((u < lo + i + W) if W else True); H = []
    for h in (0, 1):
        k = (X.wk == h).values; N1, m1, _ = windows(v[k], y[k], lo, n, W); i = int(np.where(N1 >= mn / 2, m1, -9).argmax()); z = inb(i, v[~k]); H.append((lo + i, m1[i], int(N1[i]), y[~k][z].mean() if z.any() else np.nan, int(z.sum()), y[~k].mean()))
    e = y - X.ev.values; e = e - e.mean(); z0 = windows(v, e, lo, n, W)[2][b]; r = np.random.default_rng(3); return lo + b, m[b], int(N[b]), H, np.mean([np.where(ok, windows(v, r.permutation(e), lo, n, W)[2], -9).max() >= z0 for _ in range(NS)]), int(ok.sum()), inb(b, v)
if __name__ == "__main__":
    X = prep(); P = lambda v: f"{v:+.1%}"; U = [("Rating", X["or"].astype(int), 1), ("Fair chance %", np.floor(X.op * 100 + 1e-9), 1), ("Value %", np.floor(X.ev * 100 + 1e-9), 1), ("Odds, in steps of 5 cents from even", np.floor(np.where(X.am > 0, X.am - 100, X.am + 100) / 5 + 1e-9), 5)]; U = [(a, pd.Series(np.asarray(b), index=X.index), c) for a, b, c in U]
    o = [f"# Which range is best?\n\n{len(X):,} rated sides, {X.date.nunique()} days, first look, no boost. Updated {time.strftime('%Y-%m-%d')} by `engine/study_ranges.py`. The app's Best range page does the same with any filter.\n\nEvery possible start is tried, not just round numbers. **Luck** = how often the best band looks this good when the number means nothing (we want 5% or less). **Unseen weeks** = find the best band on half the weeks, then score it on the other half.\n\n| number | width | best band | sides | return | 90% range | with 30% boost | luck | unseen weeks | average there |\n|---|---|---|---:|---:|---|---:|---:|---|---|"]
    for sub, mask in (("", np.ones(len(X), bool)), ("rated 70+: ", (X["or"] >= 70).values)):
        for nm, v, st in U:
            for W in (3, 5, 10, 0):
                Q = X[mask]; a, m, n, H, luck, tried, inb = check(Q, v[mask], W, 150 if not sub else 100); z = Q[inb]; lo, hi = boot(z, "roi", 400); o.append(f"| {sub}{nm} | {W or 'and up'} | {a * st}{'+' if not W else f' to {(a + W) * st - (st if nm[0] in 'RO' else 0)}'} | {n:,} | {P(m)} | {P(lo)} to {P(hi)} | {P(z.rb.mean())} | {luck:.0%} | " + ", ".join(f"{P(h[3])} ({h[4]})" for h in H) + " | " + ", ".join(P(h[5]) for h in H) + " |"); print(o[-1], flush=True)
    open("Record/Best Range Study.md", "w").write("\n".join(o) + "\n")
