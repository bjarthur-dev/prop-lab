"""Live chance of an NBA prop: pregame fair price + what the player has so far + time left + score margin. Fit on the first half of the season, checked on the second.
    python engine/study_live_chance.py  -> Record/Live Chance Test.md + data/live_bt/model.json (numbers the app uses)
Model: the pregame fair price at the line gives his expected full-game total mu. Expected rest = r * (K*mu + x) / (K + 1 - r) * exp(-b * margin * r_late), a gamma-Poisson update; rest ~ negative binomial (variance/mean = v)."""
import json, sys
import numpy as np, pandas as pd
from scipy.optimize import brentq, minimize
from scipy.stats import nbinom, poisson
sys.path.insert(0, "engine"); from market_backtest import norm
from study_dk_sleep import build
PHI = json.load(open("data/dispersion.json"))["nba"]; C = {"player_points": ["pts"], "player_rebounds": ["reb"], "player_assists": ["ast"], "player_threes": ["fg3m"], "player_points_rebounds_assists": ["pts", "reb", "ast"]}
def sf(n, m, v):  # P(rest > n)
    m = np.maximum(m, 1e-6); v = max(v, 1.0005); p = 1 / v; k = m * p / (1 - p); return np.where(n < 0, 1.0, nbinom.sf(np.maximum(n, 0), k, p))
def rest(mu, x, r, mar, K, b, a): return a * r * (K * mu + x) / (K + 1 - r) * np.exp(-b * np.abs(mar) / 10 * (1 - r))
def main():
    s = build(); s = s[(s.side == "over") & (s.nb >= 2)].copy(); s["f"] = (.7 * s.fo + .3 * s.p - .015).clip(.03, .97)
    P = pd.read_csv("data/live_bt/plays.csv.gz"); G = pd.read_csv("data/live_bt/games.csv"); G = G[G.bad == 0]; P = P[P.game.isin(G.game)]; P["k"] = P.name.map(norm); mg = {g: {int(k): v[1] - v[0] for k, v in json.loads(z).items()} for g, z in zip(G.game, G.score)}
    gp = {k: v for k, v in P.groupby(["date", "k"])}; R = []
    for t in s.itertuples():
        z = gp.get((t.date, t.k))
        if z is None: continue
        cols = C[t.market]; v = z[cols].sum(axis=1).to_numpy(); sec = z.sec.to_numpy(); game = z.game.iloc[0]
        if abs(v.sum() - t.actual) > .1: continue
        phi = PHI[t.market]; q = 1 / phi; mu = brentq(lambda m: nbinom.sf(int(np.floor(t.line)), m * q / (1 - q), q) - t.f, .02, 90)
        for el in (360, 720, 1080, 1440, 1800, 2160, 2520, 2700):
            b = int(el // 120) - 1; m = mg[game]; mar = next((m[i] for i in range(b, -1, -1) if i in m), 0)
            R.append((t.date, t.market, t.line, t.f, mu, el, v[sec <= el].sum(), mar, int(t.actual > t.line)))
    d = pd.DataFrame(R, columns="date market line f mu el x mar win".split()); d["r"] = 1 - d.el / 2880; days = sorted(d.date.unique()); cut = days[len(days) // 2]; FINAL = "final" in sys.argv; d["tr"] = (d.date < cut) | FINAL; M = {}; d["p"] = np.nan
    for mk in C:
        a = d[(d.market == mk)]; q = a[a.tr & (a.x < a.line)]; n = np.floor(q.line - q.x).to_numpy()
        def nll(w): p = np.clip(sf(n, rest(q.mu, q.x, q.r, q.mar, np.exp(w[0]), w[1], w[2]).to_numpy(), 1 + np.exp(w[3])), 1e-4, 1 - 1e-4); return -np.mean(np.where(q.win == 1, np.log(p), np.log(1 - p)))
        w = minimize(nll, [0, .1, 1, np.log(PHI[mk] - 1)], method="Nelder-Mead", options=dict(maxiter=700)).x; M[mk] = dict(K=round(float(np.exp(min(w[0], 12))), 3), b=round(float(w[1]), 4), a=round(float(w[2]), 4), v=round(float(1 + np.exp(w[3])), 3), phi=PHI[mk])
        m = M[mk]; d.loc[a.index, "p"] = np.where(a.x > a.line, 1.0, sf(np.floor(a.line - a.x).to_numpy(), rest(a.mu, a.x, a.r, a.mar, m["K"], m["b"], m["a"]).to_numpy(), m["v"]))
    json.dump(M, open("data/live_bt/model.json", "w"), indent=1)
    if FINAL: print(M); return
    t = d[~d.tr & (d.x < d.line)].copy(); B = lambda p, y: float(np.mean((p - y) ** 2)); out = [f"# Live chance test (NBA props)\n\n{d.groupby(['date','market']).ngroups} day-markets, {len(d)//8:,} props, {len(G)} games. Fit on {days[0]} to {cut}, tested on later games only, props not already decided.\n\n### When we say X%, how often does it happen? (test games)\n"]
    t["bin"] = pd.cut(t.p, [0, .05, .15, .25, .35, .45, .55, .65, .75, .85, .95, 1]); out.append(t.groupby("bin", observed=True).agg(n=("win", "size"), said=("p", "mean"), happened=("win", "mean")).mul([1, 100, 100]).round(1).to_markdown())
    out.append("\n### Error by time (lower is better; 'pregame' keeps the pregame chance, 'pace' stretches his pace so far)\n"); t["pace"] = np.clip(sf(np.floor(t.line - t.x).to_numpy(), (t.x / (1 - t.r) * t.r).to_numpy(), 1.5), .001, .999)
    out.append(t.groupby("el").apply(lambda q: pd.Series(dict(n=len(q), live=B(q.p, q.win), pregame=B(q.f, q.win), pace=B(q.pace, q.win), said=100 * q.p.mean(), happened=100 * q.win.mean())), include_groups=False).round(3).to_markdown()); out.append("\n### By market\n"); out.append(t.groupby("market").apply(lambda q: pd.Series(dict(n=len(q), live=B(q.p, q.win), said=100 * q.p.mean(), happened=100 * q.win.mean())), include_groups=False).round(3).to_markdown())
    out.append("\n### By margin (second half, " + "test games)\n"); h = t[t.el >= 1440].copy(); h["mb"] = pd.cut(h.mar.abs(), [-1, 5, 10, 15, 20, 60]); out.append(h.groupby("mb", observed=True).agg(n=("win", "size"), said=("p", "mean"), happened=("win", "mean")).round(3).to_markdown()); out.append("\nModel: `" + json.dumps(M) + "`\n"); txt = "\n".join(out); open("Record/Live Chance Test.md", "w").write(txt); print(txt)
if __name__ == "__main__": main()
