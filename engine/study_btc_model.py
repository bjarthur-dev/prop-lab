"""Our own Bitcoin chance model against the market. Is it good enough to fill in where Kalshi has no matching target, and does it add anything where it does?
    python engine/study_btc_model.py -> "Record/Bitcoin Model Study.md" + data/predictions/btc_model.json (numbers the app uses)
Model: chance of closing above K = heavy-tailed curve of log(price/K) / (expected swing x square root of time left).
Expected swing blends the last 15 min, 1 h, 4 h, 24 h and 7 days of real movement with the usual swing for that hour of the week. Fitted on 5-minute candles 2024-01 to 2026-08,
checked on 2026-09 on, then on settled Kalshi contracts (11/21 to 12/28) it never saw. The contract settles on a 60-second average, so 40 seconds come off the time left."""
import json, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_predictions as S
from scipy.stats import t as T, norm
from scipy.optimize import minimize
H = S.H; W = {"15m": 3, "1h": 12, "4h": 48, "24h": 288, "7d": 2016}
def base(a):
    d = pd.read_csv(f"{H}/long_{a}.csv.gz").sort_values("t").drop_duplicates("t").set_index("t"); d = d.reindex(range(int(d.index[0]), int(d.index[-1]) + 1, 300)); lp = np.log(d.close).ffill(); r = lp.diff(); r2 = r ** 2
    X = pd.DataFrame({k: r2.rolling(n, min_periods=n).mean() for k, n in W.items()}); X["lp"] = lp; X["T"] = X.index + 300; h = pd.to_datetime(X["T"], unit="s"); X["how"] = h.dt.dayofweek * 24 + h.dt.hour; X["r2"] = r2.values; return X
def seas(X, cut):   # usual variance by hour of week, relative to average
    z = X[X["T"] < cut]; hr = z.index.to_series().add(0).pipe(lambda q: (pd.to_datetime(q, unit="s").dt.dayofweek * 24 + pd.to_datetime(q, unit="s").dt.hour)); m = z.r2.clip(upper=z.r2.quantile(.999)).groupby(hr.values).mean(); m = pd.concat([m, m, m]).rolling(3, center=True).mean().iloc[168:336]; return (m / m.mean()).to_numpy()
def fwd(s, how, mins):   # average seasonal factor over the next `mins`
    n = max(1, int(np.ceil(mins / 60))); return np.mean([s[(how + i) % 168] for i in range(n)], axis=0)
def parts(X, s, mins):   # past variance per window with the hour-of-week pattern taken out, and the pattern for the window ahead
    h = X.how.to_numpy(); return np.column_stack([X[k].to_numpy() / (fwd(s, h - max(1, n // 12), n * 5) if n < 288 else 1.) for k, n in W.items()]), fwd(s, h, mins)
def var(P, X, s, mins, pre=None):   # expected variance per 5 minutes over the window
    w = np.exp(P[:5]) / np.exp(P[:5]).sum(); A, F = pre or parts(X, s, mins); return (A @ w) * F * np.exp(P[5])
def fit(X, s, mins, cut):
    n = mins // 5; y = (X.lp.shift(-n) - X.lp); z = X.assign(y=y)[(X["T"] % (1800 if mins < 240 else 3600) == 0) & (X["T"] < cut - mins * 60)].dropna(); pre = parts(z, s, mins); yy = z.y.to_numpy()
    def nll(P): v = var(P, z, s, mins, pre) * n; nu = 2.2 + np.exp(P[6]); sc = np.sqrt(v * (nu - 2) / nu); return -(T.logpdf(yy / sc, nu) - np.log(sc)).mean()
    return minimize(nll, [0, 0, 0, 0, 0, 0, 1.], method="Nelder-Mead", options=dict(maxiter=700, xatol=2e-3, fatol=1e-6)).x
def chance(P, X, s, mins, spot, K, secs): v = var(P, X, s, mins) * np.maximum(secs - 40, 5) / 300; nu = 2.2 + np.exp(P[6]); return T.cdf(np.log(spot / K) / np.sqrt(v * (nu - 2) / nu), nu)
if __name__ == "__main__":
    out = []; J = {}; say = lambda *a: (print(*a, flush=True), out.append(" ".join(map(str, a)))); cut = pd.Timestamp("2026-09-01", tz="UTC").timestamp()
    X = base("BTC"); s = seas(X, cut); J["season"] = [round(float(v), 3) for v in s]; J["h"] = {}
    say("| looks ahead | weights on 15m/1h/4h/24h/7d | tail | inside its 50% range | 80% | 95% | simple 1h swing: 50% | 80% | 95% |\n|---|---|---|---:|---:|---:|---:|---:|---:|")
    for mins in (15, 60, 240, 1440):
        P = fit(X, s, mins, cut); n = mins // 5; z = X.assign(y=X.lp.shift(-n) - X.lp)[(X["T"] % (mins * 60) == 0) & (X["T"] >= cut)].dropna(); w = np.exp(P[:5]) / np.exp(P[:5]).sum(); nu = 2.2 + np.exp(P[6]); sd = np.sqrt(var(P, z, s, mins) * n); u = T.cdf(z.y / (sd * np.sqrt((nu - 2) / nu)), nu); u0 = norm.cdf(z.y / np.sqrt(z["1h"] * n))
        J["h"][mins] = dict(w=[round(float(v), 4) for v in w], k=round(float(np.exp(P[5])), 4), nu=round(float(nu), 2)); c = lambda u, a: f"{np.mean(np.abs(u-.5) < a/2):.0%}"; say(f"| {mins} min ({len(z)} checks) | {' / '.join(f'{v:.0%}' for v in w)} | {nu:.1f} | {c(u,.5)} | {c(u,.8)} | {c(u,.95)} | {c(u0,.5)} | {c(u0,.8)} | {c(u0,.95)} |")
        J["h"][mins]["P"] = [float(v) for v in P]
    say("\n## Against real contracts it never saw\n\n| contract | checks | days | market error | our model | old swing model | half and half | best share of our model | range |\n|---|---:|---:|---:|---:|---:|---:|---:|---|")
    rg = np.random.default_rng(2)
    for se, lefts in (("KXBTC15M", (10, 5)), ("KXBTCD", (45, 30, 15))):
        q = S.load(se, "BTC", list(lefts)); allq = q
        for lf in lefts:
            x = allq[allq.left == lf].merge(X.dropna(), left_on="t", right_on="T"); P = J["h"][15 if lf <= 15 else 60]["P"]; x["our"] = np.clip(chance(P, x, s, 15 if lf <= 15 else 60, x.spot, x.strike, lf * 60), .01, .99); y = x.yes; b = lambda p: ((p - y) ** 2).mean(); d1 = x.our - x.mid; g = pd.DataFrame(dict(a=d1 * (y - x.mid), c=d1 ** 2)).groupby(x.day).sum().to_numpy(); i = rg.integers(0, len(g), (2000, len(g))); R = g[i, 0].sum(1) / g[i, 1].sum(1)
            say(f"| {se} {lf} min left | {len(x):,} | {x.day.nunique()} | {b(x.mid):.4f} | {b(x.our):.4f} | {b(x.model.clip(.01,.99)):.4f} | {b((x.mid+x.our)/2):.4f} | {(d1*(y-x.mid)).sum()/(d1**2).sum():+.0%} | {np.quantile(R,.05):+.0%} to {np.quantile(R,.95):+.0%} |")
    json.dump(J, open("data/predictions/btc_model.json", "w")); open("/tmp/btcm.txt", "w").write("\n".join(out))
