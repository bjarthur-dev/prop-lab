"""Same live-chance test for NFL props (yards, catches, carries). Weeks split in half: fit early, test late.
    python engine/study_live_nfl.py  -> Record/Live Chance Test NFL.md + data/live_bt/model_nfl.json"""
import glob, json, re, sys, unicodedata
import numpy as np, pandas as pd
from scipy.optimize import brentq, minimize
from scipy.stats import nbinom
sys.path.insert(0, "engine"); from study_live_chance import sf; from market_backtest import imp
MK = {"player_reception_yds": ("receiver_player_name", "receiving_yards", 26), "player_receptions": ("receiver_player_name", "complete_pass", 1.2), "player_rush_yds": ("rusher_player_name", "rushing_yards", 23), "player_rush_attempts": ("rusher_player_name", "rush_attempt", 1.5), "player_pass_yds": ("passer_player_name", "passing", 20)}
W = {"pinnacle": 2.0, "fanduel": 1.5}
def ab(n): n = unicodedata.normalize("NFKD", str(n)).encode("ascii", "ignore").decode(); n = re.sub(r"\s+(Jr\.?|Sr\.?|I{2,3}|IV|V)$", "", n.strip()); p = n.split(); return (p[0][0] + "." + " ".join(p[1:])).lower() if len(p) > 1 else n.lower()
def odds():
    fr = []
    for f in glob.glob("data/odds/nfl/*/*.csv"):
        try: d = pd.read_csv(f, low_memory=False)
        except Exception: continue
        if "player" not in d.columns or "market" not in d.columns: continue
        if "over" not in d.columns:
            if "side" not in d.columns: continue
            d = d.pivot_table(index=["snap_et", "game", "start_et", "book", "market", "player", "line"], columns="side", values="price", aggfunc="last").reset_index().rename(columns={"Over": "over", "Under": "under"})
        if {"over", "under"} <= set(d.columns): fr.append(d[["snap_et", "game", "start_et", "book", "market", "player", "line", "over", "under"]])
    o = pd.concat(fr, ignore_index=True); o = o[o.market.isin(MK)]
    for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
    o = o.dropna(); o = o[(o.over != 0) & (o.under != 0) & (pd.to_datetime(o.snap_et, utc=True) < pd.to_datetime(o.start_et, utc=True)) & (o.book != "pick6")]; a, b = imp(o.over), imp(o.under); o["p"] = a / (a + b); o["w"] = o.book.map(W).fillna(1); o["date"] = pd.to_datetime(o.start_et, utc=True).dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d")
    k = ["date", "game", "player", "market", "line", "snap_et"]; g = o[o.book != "draftkings"].assign(wp=lambda d: d.w * d.p).groupby(k).agg(wp=("wp", "sum"), w=("w", "sum"), n=("book", "nunique")).reset_index(); d = o[o.book == "draftkings"].merge(g, on=k, suffixes=("", "_o")); d = d[d.n >= 2].sort_values("snap_et").drop_duplicates(["date", "player", "market"], keep="last"); d["f"] = (.7 * d.wp / d.w_o + .3 * d.p - .01).clip(.04, .96); return d
def main():
    P = pd.read_csv("engine/data/nfl/pbp_2026_slim.csv.gz", low_memory=False); P = P[P.two_point_attempt.fillna(0) == 0].copy(); P["passing"] = np.where(P.complete_pass == 1, P.yards_gained, 0); P["el"] = 3600 - P.game_seconds_remaining; P["date"] = P.game_date.astype(str).str[:10]; o = odds(); R = []; sc = pd.read_csv('engine/data/nfl/snap_counts_2026.csv', low_memory=False); sc = sc[pd.to_numeric(sc.offense_snaps, errors='coerce').fillna(0) > 0]; gd = P.drop_duplicates('game_id').set_index('game_id').date; sc['date'] = sc.game_id.map(gd); pl = {(a, ab(b).replace(' ', '')): (g, t) for a, b, g, t in zip(sc.date, sc.player, sc.game_id, sc.team)}; Z = 0
    for mk, (nm, col, phi) in MK.items():
        z = P[P[nm].notna()]; z = z.assign(k=z[nm].str.lower().str.replace(" ", "")); gp = dict(list(z.groupby(["date", "k"])))
        for t in o[o.market == mk].itertuples():
            q = gp.get((t.date, ab(t.player).replace(" ", "")))
            u0 = pl.get((t.date, ab(t.player).replace(" ", "")))
            if u0 is None or (q is not None and q.posteam.nunique() > 1): continue
            if q is None: q = P.iloc[:0]; Z += 1
            v = pd.to_numeric(q[col], errors="coerce").fillna(0).to_numpy(); tot = v.sum()
            if tot == t.line: continue
            c = 1 / phi; mu = brentq(lambda m: nbinom.sf(int(np.floor(t.line)), m * c / (1 - c), c) - t.f, .05, 600)
            G = P[P.game_id == u0[0]].sort_values("el")
            for el in (450, 900, 1350, 1800, 2250, 2700, 3150):
                h = G[(G.el <= el) & G.score_differential.notna() & G.posteam.notna()]; mar = 0
                if len(h): u = h.iloc[-1]; mar = u.score_differential if u.posteam == u0[1] else -u.score_differential
                R.append((t.date, mk, t.line, t.f, mu, el, v[q.el <= el].sum(), mar, int(tot > t.line)))
    d = pd.DataFrame(R, columns="date market line f mu el x mar win".split()); d["r"] = 1 - d.el / 3600; days = sorted(d.date.unique()); cut = sorted(d.date)[len(d) // 2]; FINAL = "final" in sys.argv; d["tr"] = (d.date < cut) | FINAL; M = {}; d["p"] = np.nan
    def rest(q, K, b, a, c): return a * q.r * (K * q.mu + np.maximum(q.x, 0)) / (K + 1 - q.r) * np.exp(-b * q.mar / 10 * (1 - q.r) - c * np.abs(q.mar) / 10 * (1 - q.r))
    for mk in MK:
        a = d[d.market == mk]
        if len(a) < 700: continue
        q = a[a.tr & (a.x < a.line)]; n = np.floor(q.line - q.x).to_numpy()
        def nll(w): p = np.clip(sf(n, rest(q, np.exp(min(w[0], 12)), w[1], w[2], w[4]).to_numpy(), 1 + np.exp(w[3])), 1e-3, 1 - 1e-3); return -np.mean(np.where(q.win == 1, np.log(p), np.log(1 - p))) + .001 * (w[1] ** 2 + w[4] ** 2)
        w = minimize(nll, [1, 0, 1, np.log(MK[mk][2] - 1), 0], method="Nelder-Mead", options=dict(maxiter=1500)).x; m = M[mk] = dict(K=round(float(np.exp(min(w[0], 12))), 3), b=round(float(w[1]), 4), a=round(float(w[2]), 4), c=round(float(w[4]), 4), v=round(float(1 + np.exp(w[3])), 3), phi=MK[mk][2]); d.loc[a.index, "p"] = np.where(a.x > a.line, 1.0, sf(np.floor(a.line - a.x).to_numpy(), rest(a, m["K"], m["b"], m["a"], m["c"]).to_numpy(), m["v"]))
    json.dump(M, open("data/live_bt/model_nfl.json", "w"), indent=1)
    if FINAL: print(M); return
    t = d[~d.tr & (d.x < d.line) & d.p.notna()].copy(); B = lambda p, y: float(np.mean((p - y) ** 2)); t["bin"] = pd.cut(t.p, [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1]); f = lambda q: pd.Series(dict(n=len(q), live=B(q.p, q.win), pregame=B(q.f, q.win), said=100 * q.p.mean(), happened=100 * q.win.mean()))
    txt = f"# Live chance test (NFL props)\n\n{len(d)//7:,} props, {len(days)} days. Fit before {cut}, tested after.\n\n" + t.groupby("bin", observed=True).agg(n=("win", "size"), said=("p", "mean"), happened=("win", "mean")).mul([1, 100, 100]).round(1).to_markdown() + "\n\n" + t.groupby("el").apply(f, include_groups=False).round(3).to_markdown() + "\n\n" + t.groupby("market").apply(f, include_groups=False).round(3).to_markdown() + "\n\nModel: `" + json.dumps(M) + "`\n"; open("Record/Live Chance Test NFL.md", "w").write(txt); print('zero games added', Z); print(txt)
if __name__ == "__main__": main()
