"""Trains the live win chance model (home win, spread and total) from data/live_bt/samples_*.csv.gz and grades it on seasons it never saw.
    python engine/train_live.py            -> data/live_bt/model_game.json + Record/Live Game Model Test.md
Final margin = margin now + what the pregame spread still has left to give + the value of having the ball, with spread-out luck for the time left.
A few numbers per sport, so the app can run it. A large tree model on the same facts is the yardstick."""
import json, sys, numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm, t as tdist
from sklearn.ensemble import HistGradientBoostingClassifier
T = dict(nba=2880, mbb=2400, cfb=3600, nfl=3600); NAME = dict(nba="NBA", mbb="College basketball", cfb="College football", nfl="NFL"); HOLD = dict(nba=[2025, 2026], mbb=[2026], cfb=[2025], nfl=[2024, 2025])
ll = lambda y, p: -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)); cl = lambda p: np.clip(p, .002, .998)
def load(s):
    d = pd.read_csv(f"data/live_bt/samples_{s}.csv.gz"); d = d[d.sp.notna() & (d.sp.abs() < 60)].copy(); d["sp"] *= -1 if s in ("nba", "mbb") else 1; d["r"] = d.sec / T[s]; d["m"] = d.hs - d["as"]; d["f"] = d.fh - d.fa; d["pt"] = d.hs + d["as"]; d["ft"] = d.fh + d.fa
    d["yl"] = d.yl.fillna(50).clip(0, 100); d["w"] = 1 / d.groupby("g").g.transform("size"); return d
def parts(q, d, s):     # mean and spread of (final margin - margin now)
    a, b, s0, s1, s2, c0, c1, k = q; r = d.r.values; foot = s in ("nfl", "cfb"); sec = d.sec.values
    ball = d.ball.values * (c0 + c1 * (50 - d.yl.values) / 50) * (1 - np.exp(-sec / 90)) if foot else 0
    mu = -d.sp.values * a * r ** np.exp(b) + ball + k * d.m.values * r
    sd = np.sqrt(np.exp(s0) ** 2 * r + np.exp(s1) ** 2 * r ** 2 + np.exp(s2) ** 2 * np.minimum(r * 8, 1)); return mu, np.maximum(sd, .35)
def pw(q, d, s, L=0.0):
    mu, sd = parts(q, d, s); z = d.m.values + mu + L; return cl(norm.cdf(z / sd))
def fit(d, s):
    y = (d.f > 0).astype(float).values; f = (d.f - d.m).values; w = d.w.values
    def loss(q):
        mu, sd = parts(q, d, s); p = cl(norm.cdf((d.m.values + mu) / sd)); nll = -(y * np.log(p) + (1 - y) * np.log(1 - p)); g = .5 * ((f - mu) / sd) ** 2 + np.log(sd)
        return np.sum(w * (nll + .15 * g)) / w.sum()
    x = np.array([1., 0., np.log(11.), np.log(3.), np.log(1.), 2. if s in ("nfl", "cfb") else 0, 1.5 if s in ("nfl", "cfb") else 0, 0.])
    return minimize(loss, x, method="Nelder-Mead", options=dict(maxiter=2600, maxfev=2600, xatol=1e-4, fatol=1e-7)).x
def tot_parts(q, d, s):
    a, w0, w1, s0, s1 = q; r = d.r.values; done = np.maximum(1 - r, .02); base = d.tot.values; pace = d.pt.values / done; w = w0 * done ** np.exp(w1); mu = ((1 - w) * base * a + w * pace) * r
    return mu, np.sqrt(np.exp(s0) ** 2 * r + np.exp(s1) ** 2 * r ** 2 + .3)
def fit_tot(d, s):
    left = (d.ft - d.pt).values; w = d.w.values
    def loss(q): mu, sd = tot_parts(q, d, s); return np.sum(w * (.5 * ((left - mu) / sd) ** 2 + np.log(sd))) / w.sum()
    return minimize(loss, [1., .3, 0., np.log(14.), np.log(5.)], method="Nelder-Mead", options=dict(maxiter=1500)).x
R, M = [], {}
def cal(p, y): b = np.digitize(p, np.arange(.05, 1, .1)); return float(np.sum([abs(p[b == i].mean() - y[b == i].mean()) * (b == i).sum() for i in np.unique(b)]) / len(p))
for s in ("nba", "mbb", "cfb", "nfl"):
    d = load(s); te = d.y.isin(HOLD[s]); A, Z = d[~te], d[te]; q = fit(A, s); y = (Z.f > 0).astype(float).values; p = pw(q, Z, s)
    F = ["r", "m", "sp", "per"] + (["ball", "yl", "dn", "tg"] if s in ("nfl", "cfb") else []); X = lambda u: u[F].assign(z=u.m / np.sqrt(u.r + .005))
    gb = HistGradientBoostingClassifier(max_iter=250, learning_rate=.05, max_leaf_nodes=24, min_samples_leaf=400, l2_regularization=5, random_state=1).fit(X(A), A.f > 0, sample_weight=A.w); pg = cl(gb.predict_proba(X(Z))[:, 1])
    naive = cl(norm.cdf((Z.m - Z.sp * Z.r) / (dict(nba=12, mbb=12, cfb=14, nfl=14)[s] * np.sqrt(np.maximum(Z.r, 1e-4)))).astype(float)) if True else 0
    row = dict(s=s, n=len(Z), g=Z.g.nunique(), old=ll(y, naive), new=ll(y, p), tree=ll(y, pg), coin=.6931, err_old=cal(naive, y), err=cal(p, y), err_tree=cal(pg, y))
    # spreads at a random live line near the fair one
    rng = np.random.default_rng(3); mu, sd = parts(q, Z, s); L = -np.round(Z.m.values + mu + rng.normal(0, 4, len(Z))) + .5; yc = (Z.f.values + L > 0).astype(float); row["spr"] = ll(yc, pw(q, Z, s, L)); row["spr_err"] = cal(pw(q, Z, s, L), yc)
    buckets = [(0, .1), (.1, .25), (.25, .5), (.5, .75), (.75, 1.01)]; row["by"] = [(f"{int(a * 100)}-{int(min(b, 1) * 100)}%", int(((Z.r > a) & (Z.r <= b)).sum()), round(ll(y[(Z.r > a) & (Z.r <= b)], p[(Z.r > a) & (Z.r <= b)]), 4), round(ll(y[(Z.r > a) & (Z.r <= b)], pg[(Z.r > a) & (Z.r <= b)]), 4)) for a, b in buckets]
    qf = fit(d, s); M[s] = dict(q=[round(float(v), 4) for v in qf], T=T[s], games=int(d.g.nunique()), test=dict(err=round(row["err"] * 100, 2), ll=round(row["new"], 4), tree=round(row["tree"], 4), old=round(row["old"], 4), games=int(row["g"])))
    u = d[d.tot.between(25, 90)]
    if len(u) > 5000:
        tr, tz = u[~u.y.isin(HOLD[s])], u[u.y.isin(HOLD[s])]; qt = fit_tot(tr, s); mu, sd = tot_parts(qt, tz, s); L = np.round(tz.pt + mu + rng.normal(0, 5, len(tz))) + .5; po = cl(1 - norm.cdf((L - tz.pt.values - mu) / sd)); yo = (tz.ft.values > L).astype(float); row["tot_err"] = cal(np.asarray(po), np.asarray(yo)); M[s]["qt"] = [round(float(v), 4) for v in fit_tot(u, s)]
    R.append(row); print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()}, [round(float(v), 3) for v in qf], M[s].get("qt"), flush=True)
json.dump(M, open("data/live_bt/model_game.json", "w"), indent=1); json.dump(R, open("/tmp/lv/R.json", "w"), default=float)
