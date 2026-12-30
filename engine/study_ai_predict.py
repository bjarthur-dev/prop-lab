"""Can a trained model call Bitcoin better than a coin flip, or better than the market price? -> "Record/Predictions AI Test.md"

Fixed before running (12/30):
 A. Direction: 3 years of 5-minute candles. Train on the past, test on the next 60 days, roll forward. Horizons 15 min, 1h, 4h. Non-overlapping tests.
 B. Versus price: settled Kalshi contracts. Model sees the market price AND the chart, trains on earlier days only. Must beat the price's own error,
    and make money at DK-like cost (mid + 2c + 2c fee) when it disagrees by 3+ points.
Pass = better than the baseline with a 90% range (whole days resampled) that excludes zero.
"""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_predictions as S
from sklearn.ensemble import HistGradientBoostingClassifier as GB
from sklearn.linear_model import LogisticRegression as LR
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
H = S.H
def feats(d, bar):
    p = np.log(d.close); r = p.diff(); X = pd.DataFrame(index=d.index); n = lambda m: max(1, int(m / bar))
    for m in (5, 15, 30, 60, 120, 240, 720, 1440): X[f"mom{m}"] = p.diff(n(m))
    for m in (30, 60, 240, 1440): X[f"vol{m}"] = r.rolling(max(2, n(m))).std()
    for m in (60, 240, 1440): lo, hi = d.low.rolling(n(m)).min(), d.high.rolling(n(m)).max(); X[f"pos{m}"] = (d.close - lo) / (hi - lo).replace(0, np.nan)
    up, dn = r.clip(lower=0).rolling(max(2, n(70))).mean(), (-r.clip(upper=0)).rolling(max(2, n(70))).mean(); X["rsi"] = up / (up + dn).replace(0, np.nan)
    X["volr"] = d.vol.rolling(n(30)).mean() / d.vol.rolling(n(1440)).mean(); e = lambda m: p.ewm(span=n(m)).mean(); X["macd"] = e(60) - e(240); X["trend"] = p - e(1440)
    t = pd.to_datetime(d.t, unit="s"); X["hr"] = t.dt.hour; X["dow"] = t.dt.dayofweek; return X
def boot(v, day, n=3000):
    g = pd.DataFrame(dict(v=v, d=day)).groupby("d").v.agg(["sum", "size"]).values; i = np.random.default_rng(0).integers(0, len(g), (n, len(g))); a = g[i].sum(1); return np.percentile(a[:, 0] / a[:, 1], [5, 95])
def direction(L):
    L += ["## A. Calling the direction from the chart (3 years)", "", "| coin | looks ahead | test calls | simple model right | bigger model right | 90% range | its most confident 10% | verdict |", "|---|---|---:|---:|---:|---|---:|---|"]
    for c in ("BTC", "ETH"):
        d = pd.read_csv(f"{H}/long_{c}.csv.gz").sort_values("t").reset_index(drop=True); X = feats(d, 5); O = X
        for m in (15, 60, 240):
            k = m // 5; ok = d.t.shift(-k) - d.t == m * 60; y = (d.close.shift(-k) > d.close).astype(int); idx = np.where(ok & X.notna().all(axis=1) & (d.t % (m * 60) == 0))[0]; T = d.t.values[idx]; out = []
            a = T[0] + 365 * 86400
            while a < T[-1]:
                tr = idx[T < a - m * 60]; te = idx[(T >= a) & (T < a + 60 * 86400)]
                if len(te):
                    g = GB(max_iter=150, learning_rate=.04, max_leaf_nodes=15, min_samples_leaf=100, l2_regularization=5, random_state=0).fit(X.iloc[tr], y.iloc[tr]); l = make_pipeline(StandardScaler(), LR(C=.05, max_iter=500)).fit(X.iloc[tr], y.iloc[tr])
                    out.append(pd.DataFrame(dict(y=y.iloc[te], g=g.predict_proba(X.iloc[te])[:, 1], l=l.predict_proba(X.iloc[te])[:, 1], day=d.t.iloc[te] // 86400)))
                a += 60 * 86400
            R = pd.concat(out); hg = ((R.g > .5) == R.y).astype(float); hl = ((R.l > .5) == R.y).astype(float); lo, hi = boot(hg.values, R.day.values); q = (R.g - .5).abs(); top = hg[q >= q.quantile(.9)].mean()
            L.append(f"| {c} | {m} min | {len(R):,} | {hl.mean():.1%} | {hg.mean():.1%} | {lo:.1%} to {hi:.1%} | {top:.1%} | {'beats a coin' if lo > .5 else 'coin flip'} |"); print(L[-1], flush=True)
    L += ["", "DraftKings-like cost needs about 54% right to break even with no boost.", ""]
def versus(L):
    P = []
    for a in ("BTC", "ETH"):
        s = pd.read_csv(f"{H}/spot_{a}.csv.gz").sort_values("t").reset_index(drop=True); F = feats(s, 1); F["t"] = s.t + 60
        for se, lf in ((f"KX{a}15M", [10, 5]), (f"KX{a}D", [45, 30, 15])): P.append(S.load(se, a, lf).merge(F, on="t"))
    D = pd.concat(P, ignore_index=True); D["lo"] = np.log(D.mid / (1 - D.mid)); D["dist"] = np.log(D.spot / D.strike) / np.sqrt(D.v * D.left.clip(lower=1)); D["btc"] = (D.asset == "BTC") * 1; D["hourly"] = D.series.str.endswith("D") * 1
    cols = ["lo", "mid", "model", "dist", "btc", "hourly", "left"] + [c for c in D if c[:3] in ("mom", "vol", "pos") and c not in ("mom", "vol")] + ["rsi", "macd", "trend", "hr"]; D[cols] = D[cols].replace([np.inf, -np.inf], np.nan).fillna(0)
    days = sorted(D.day.unique()); out = []
    for i in range(14, len(days), 3):
        tr = D[D.day < days[i]]; te = D[D.day.isin(days[i:i + 3])].copy(); g = GB(max_iter=120, learning_rate=.03, max_leaf_nodes=8, min_samples_leaf=150, l2_regularization=10, random_state=0).fit(tr[cols], tr.yes); l = make_pipeline(StandardScaler(), LR(C=.02, max_iter=800)).fit(tr[cols], tr.yes); te["g"] = g.predict_proba(te[cols])[:, 1]; te["l"] = l.predict_proba(te[cols])[:, 1]; out.append(te)
    R = pd.concat(out, ignore_index=True); br = lambda p: ((p - R.yes) ** 2)
    L += [f"## B. Against the market price ({len(R):,} checks, {R.day.min()} to {R.day.max()}, trained on earlier days only)", "", "| forecaster | error (lower is better) | trades when it disagrees by 3+ | profit per $1, no boost | 90% range | same, 40% boost | 90% range |", "|---|---:|---:|---:|---|---:|---|", f"| market price | {br(R.mid).mean():.4f} | - | - | - | - | - |"]
    for nm, k in (("simple model", "l"), ("bigger model", "g"), ("half model, half market", "h")):
        if k == "h": R["h"] = (R.g + R.mid) / 2
        sd = pd.Series(np.where(R[k] - R.mid >= .03, 1, np.where(R.mid - R[k] >= .03, -1, 0)), R.index); x = R[sd != 0]; r = S.roi(x, sd[sd != 0]); b = S.roi(x, sd[sd != 0], .4); a1, a2 = S.rng(r, x.day); b1, b2 = S.rng(b, x.day)
        L.append(f"| {nm} | {br(R[k]).mean():.4f} | {len(r):,} | {r.mean():+.1%} | {a1:+.0%} to {a2:+.0%} | {b.mean():+.1%} | {b1:+.0%} to {b2:+.0%} |")
    c = R[R.mid.between(.4, .6)]; Q = []
    for z in (1, -1): Q.append(S.roi(c, np.full(len(c), z), .4))
    pick = S.roi(c, np.where(c.g >= c.mid, 1, -1), .4); L += ["", f"With a 40% boost near 50/50: either side, no model {pd.concat(Q).mean():+.1%}; letting the model pick the side {pick.mean():+.1%} ({len(pick):,} trades, range {S.rng(pick, c.day)[0]:+.0%} to {S.rng(pick, c.day)[1]:+.0%})."]
if __name__ == "__main__":
    L = ["# Can a trained model predict crypto?", "", "Built by `engine/study_ai_predict.py`. Rules were fixed before running; every test period is after its training data.", ""]; versus(L); print("\n".join(L)); L.append(""); direction(L); open("Record/Predictions AI Test.md", "w").write("\n".join(L) + "\n")
