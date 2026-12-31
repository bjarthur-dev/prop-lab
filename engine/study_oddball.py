"""When DraftKings is the odd one out, who is right? And when is it worth waiting? NBA main props.
    python engine/study_oddball.py  -> Record/Oddball and Timing Study.md + data/app/timing.json
Every DK side at every pre-tip pull. fair_x = other books at DK's exact line; fair_s = other books moved to DK's line (negative binomial), so a DK line nobody else has still gets a price."""
import json, sys
import numpy as np, pandas as pd
from scipy.stats import nbinom
sys.path.insert(0, "engine"); from study_dk_sleep import load, W; from market_backtest import STAT, norm, dec
PHI = {**json.load(open("data/dispersion.json"))["nba"]}; rng = np.random.default_rng(5)
def grid(phi):
    mu = np.exp(np.linspace(np.log(.15), np.log(70), 900)); return mu, phi
G = {}
def tab(mk, L):   # P(over L) for a grid of means
    k = (mk, L)
    if k not in G: mu, phi = grid(PHI[mk]); p = 1 / phi; G[k] = nbinom.sf(np.floor(L), mu * p / (1 - p), p)
    return G[k]
MUg = grid(1)[0]
def mu_of(mk, L, p): return np.interp(p, tab(mk, L), MUg)
def ci(t, c, B=1000):
    g = t.groupby("date")[c].agg(["sum", "count"]).to_numpy()
    if len(g) < 8: return ""
    i = rng.integers(0, len(g), (B, len(g))); r = g[i, 0].sum(1) / np.maximum(g[i, 1].sum(1), 1); return f"{100*np.quantile(r,.05):+.0f} to {100*np.quantile(r,.95):+.0f}"
def build():
    o = load(); o = o[o.market.isin(PHI)].copy(); o["w"] = o.book.map(W).fillna(1.0); o["mu"] = 0.0
    for (mk, L), i in o.groupby(["market", "line"]).groups.items(): o.loc[i, "mu"] = mu_of(mk, L, o.loc[i, "p"].to_numpy())
    k = ["date", "snap_et", "player", "market"]; x = o[o.book != "draftkings"]
    m = x.sort_values("mu").groupby(k).agg(mumed=("mu", "median"), nany=("book", "nunique"), lmed=("line", "median"), musd=("mu", "std")).reset_index(); e = x.assign(wp=x.w * x.p).groupby(k + ["line"]).agg(wp=("wp", "sum"), w=("w", "sum"), nx=("book", "nunique")).reset_index(); e["fx"] = e.wp / e.w
    d = o[o.book == "draftkings"].drop(columns=["w"]).merge(m, on=k).merge(e[k + ["line", "fx", "nx"]], on=k + ["line"], how="left"); d["nx"] = d.nx.fillna(0); d["fs"] = 0.0
    for (mk, L), i in d.groupby(["market", "line"]).groups.items(): d.loc[i, "fs"] = np.interp(d.loc[i, "mumed"], MUg, tab(mk, L))
    d["mudk"] = d.mu; box = pd.read_csv("engine/data/players_2026-27.csv", low_memory=False); box = box[pd.to_numeric(box.MIN, errors="coerce").fillna(0) > 0].copy(); box["PRA"] = box.PTS + box.REB + box.AST; box["k"] = box.PLAYER_NAME.map(norm); box["date"] = box.GAME_DATE.astype(str).str[:10]; d["k"] = d.player.map(norm)
    d = d.merge(box[["k", "date", "TEAM_ABBREVIATION", "PTS", "REB", "AST", "FG3M", "PRA"]].drop_duplicates(["k", "date"]), on=["k", "date"]); d["act"] = [r[STAT[r["market"]]] for r in d[["market", "PTS", "REB", "AST", "FG3M", "PRA"]].to_dict("records")]; return d[d.act != d.line].sort_values("snap_et")
def sides(d):
    S = []
    for s in ("over", "under"):
        t = d.copy(); t["side"] = s; t["D"] = dec(t[s]); f = np.where(t.nx >= 2, t.fx, t.fs); t["q"] = np.where(s == "over", f, 1 - f); t["qdk"] = np.where(s == "over", t.p, 1 - t.p); t["win"] = ((t.act > t.line) == (s == "over")).astype(int); S.append(t)
    s = pd.concat(S, ignore_index=True); s["ev"] = s.q * s.D - 1; s["roi"] = s.win * s.D - 1; return s
def main():
    d = build(); s = sides(d); T = []; key = ["date", "k", "market"]; first = s.drop_duplicates(key + ["side"], keep="first").copy(); last = d.drop_duplicates(key, keep="last")[key + ["mumed", "mudk", "mins"]].rename(columns={"mumed": "mu_o2", "mudk": "mu_d2", "mins": "mins2"}); first = first.merge(last, on=key); days = sorted(first.date.unique()); cut = days[len(days) // 2]; first["h"] = np.where(first.date < cut, "1st", "2nd")
    def row(n, t): return dict(group=n, n=len(t), said=f"{100*t.q.mean():.1f}", hit=f"{100*t.win.mean():.1f}", dk_says=f"{100*t.qdk.mean():.1f}", edge=f"{100*t.ev.mean():+.1f}%", real=f"{100*t.roi.mean():+.1f}%", range90=ci(t, "roi"), h1=f"{100*t[t.h=='1st'].roi.mean():+.0f}", h2=f"{100*t[t.h=='2nd'].roi.mean():+.0f}")
    tb = lambda n, L: T.append(f"\n### {n}\n\n" + pd.DataFrame([row(a, b) for a, b in L if len(b) >= 30]).to_markdown(index=False) + "\n")
    f = first; f["cls"] = np.select([f.nx >= 6, f.nx >= 4, f.nx >= 2, f.nany >= 3], ["6+ same line", "4-5 same line", "2-3 same line", "nobody else has DK's line"], "too few")
    tb("Is the fair price right when few books match DK's line? (all sides)", [(c, f[f.cls == c]) for c in ("6+ same line", "4-5 same line", "2-3 same line", "nobody else has DK's line")]); g = f[f.ev >= .0]
    tb("Best-priced sides (0%+), by how many books match", [(c, g[g.cls == c]) for c in ("6+ same line", "4-5 same line", "2-3 same line", "nobody else has DK's line")]); g3 = f[f.ev >= .03]; tb("Big gaps (3%+), by how many books match", [(c, g3[g3.cls == c]) for c in ("6+ same line", "4-5 same line", "2-3 same line", "nobody else has DK's line")])
    f["ld"] = np.where(f.side == "over", f.lmed - f.line, f.line - f.lmed); tb("DK's line is different from the others, betting the friendly side", [("DK line half a point or more better", f[(f.ld >= .5) & (f.ld < 1)]), ("1 point or more better", f[f.ld >= 1])]); tb("  and the price is still fair or better", [("half point+ better, 0%+", f[(f.ld >= .5) & (f.ev >= 0)]), ("half point+ better, 3%+", f[(f.ld >= .5) & (f.ev >= .03)])])
    # who moves: DK's implied mean vs the others', first look to last look
    z = f[f.side == "over"].copy(); z = z[z.mins - z.mins2 >= 90]; z["gap"] = (z.mudk / z.mumed - 1); z["gap2"] = z.mu_d2 / z.mu_o2 - 1; z["dk_move"] = (z.mu_d2 / z.mudk - 1) * -np.sign(z.gap); z["o_move"] = (z.mu_o2 / z.mumed - 1) * np.sign(z.gap); R = []
    for a, b in ((.0, .02), (.02, .04), (.04, .07), (.07, .5)): q = z[(z.gap.abs() > a) & (z.gap.abs() <= b)]; act = (np.sign(q.gap) * (q.act - (q.mumed + q.mudk) / 2)).mean(); R.append(dict(dk_off_by=f"{100*a:.0f}-{100*b:.0f}%", n=len(q), start_gap=f"{100*q.gap.abs().mean():.1f}%", end_gap=f"{100*(q.gap2*np.sign(q.gap)).mean():.1f}%", dk_moved_to_others=f"{100*q.dk_move.mean():+.1f}%", others_moved_to_dk=f"{100*q.o_move.mean():+.1f}%"))
    T.append("\n### When DK disagrees, who moves by tip-off?\n\n" + pd.DataFrame(R).to_markdown(index=False) + "\n"); z["w"] = z.gap.abs() > .03; q = z[z.w]; A = np.vstack([q.mumed, q.mudk]).T; c = np.linalg.lstsq(A, q.act, rcond=None)[0]; boot = []
    for _ in range(400): dd = rng.choice(days, len(days)); i = np.concatenate([np.where(q.date == u)[0] for u in dd]); boot.append(np.linalg.lstsq(A[i], q.act.to_numpy()[i], rcond=None)[0])
    boot = np.array(boot); T.append(f"\nWhen DK is 3%+ off, the actual result is best explained by {c[0]:.2f} x the others + {c[1]:.2f} x DK (90% range for DK's share {np.quantile(boot[:,1],.05):.2f} to {np.quantile(boot[:,1],.95):.2f}, n={len(q)}).\n")
    # patterns
    n = f[f.ev >= -.03]; tb("Near-fair sides by market and side", [(f"{m[7:]} {sd}", n[(n.market == m) & (n.side == sd)]) for m in PHI for sd in ("over", "under")]); u = f[f.side == "under"]; u = u.assign(x=u.win - u.q); a = u[u.h == "1st"].groupby("k").x.agg(["mean", "count"]); b = u[u.h == "2nd"].groupby("k").x.agg(["mean", "count"]); j = a.join(b, lsuffix="1", rsuffix="2").dropna(); j = j[(j.count1 >= 25) & (j.count2 >= 25)]; T.append(f"\n### Do player patterns repeat?\n\n{len(j)} players with 25+ props in each half. How far each beat or missed his price in the first half vs the second: correlation {j.mean1.corr(j.mean2):+.2f}. The 15 best 'unders' of the first half: {100*j.sort_values('mean1',ascending=False).head(15).mean1.mean():+.1f} points then, {100*j.sort_values('mean1',ascending=False).head(15).mean2.mean():+.1f} after.\n")
    t = f.assign(x=f.win - f.q)[f.side == "under"]; a = t[t.h == "1st"].groupby("TEAM_ABBREVIATION").x.mean(); b = t[t.h == "2nd"].groupby("TEAM_ABBREVIATION").x.mean(); T.append(f"Teams: correlation {a.corr(b):+.2f}.\n")
    # timing: best boosted slip available at each pull, graded by the last fair price and by results
    s["hr"] = s.mins / 60; fin = d.drop_duplicates(key + ["line"], keep="last")[key + ["line", "fx", "fs", "nx"]]; fin["cf"] = np.where(fin.nx >= 2, fin.fx, fin.fs); s = s.merge(fin[key + ["line", "cf"]], on=key + ["line"], how="left"); s["cq"] = np.where(s.side == "over", s.cf, 1 - s.cf); s["pp"] = .7 * s.q + .3 * s.qdk - np.where(s.side == "over", .015, 0); s["v"] = s.pp * s.D - 1; el = s[(s.nx >= 4) & (s.pp >= .4)]
    st = el.groupby(["date", "snap_et"]).agg(hr=("hr", "min")).reset_index(); R = []; best = {}
    for (dt, sn), q in el.groupby(["date", "snap_et"]):
        q = q.sort_values("v", ascending=False).drop_duplicates("k"); h = float(np.median(q.hr))
        if len(q) < 12: continue
        for K in (1, 3): top = q.head(K); R.append(dict(date=dt, h=h, K=K, v=float(np.prod(1 + top.v) - 1), cv=float(np.prod(top.cq * top.D) - 1), win=float(np.prod(top.win * top.D) - 1), n=len(q)))
    r = pd.DataFrame(R); r["b"] = pd.cut(r.h, [0, 1.5, 3, 5, 7, 10, 14], labels=["under 1.5h", "1.5-3h", "3-5h", "5-7h", "7-10h", "10-14h"]); T.append("\n### Best slip on the board by hours to tip (before any boost)\n\nv = what it looked worth, cv = valued at the last fair price\n\n" + r.groupby(["K", "b"], observed=True).agg(pulls=("v", "size"), looked=("v", "mean"), p25=("v", lambda x: x.quantile(.25)), p75=("v", lambda x: x.quantile(.75)), at_close=("cv", "mean")).mul([1, 100, 100, 100, 100]).round(1).to_markdown() + "\n")
    # paired: today's best now vs the best available later the same day
    P = []
    for K in (1, 3):
        for dt, q in r[r.K == K].groupby("date"):
            q = q.sort_values("h", ascending=False)
            for i in range(len(q) - 1): lt = q.iloc[i + 1:]; P.append(dict(K=K, h=q.h.iloc[i], now=q.v.iloc[i], later=lt.v.max(), last=lt.v.iloc[-1], cvnow=q.cv.iloc[i], cvl=lt.cv.iloc[lt.v.argmax()]))
    P = pd.DataFrame(P); P["hb"] = pd.cut(P.h, [1, 3, 6, 9, 14]); P["nb"] = P.groupby("K").now.transform(lambda x: pd.qcut(x, 4, labels=["weak", "ok", "good", "great"])); P["better_later"] = P.cvl > P.cvnow; T.append("\n### Place now or wait? (all pairs of pulls on the same day, valued at the last fair price)\n\n" + P.groupby(["K", "nb"], observed=True).agg(n=("now", "size"), now=("now", "mean"), now_true=("cvnow", "mean"), later_true=("cvl", "mean"), wait_wins=("better_later", "mean")).mul([1, 100, 100, 100, 100]).round(1).to_markdown() + "\n\n" + P.groupby(["K", "hb"], observed=True).agg(n=("now", "size"), now=("now", "mean"), now_true=("cvnow", "mean"), later_true=("cvl", "mean"), wait_wins=("better_later", "mean")).mul([1, 100, 100, 100, 100]).round(1).to_markdown() + "\n")
    # same slip: what happens to a leg at or above fair if you wait
    Q = []; e = s[(s.nx >= 4) & (s.v >= -.01)].drop_duplicates(key + ["side"], keep="first"); l2 = s.sort_values("snap_et").drop_duplicates(key + ["side"], keep="last")[key + ["side", "line", "D", "hr"]].rename(columns={"line": "l2", "D": "D2", "hr": "hr2"}); e = e.merge(l2, on=key + ["side"]); e = e[e.hr - e.hr2 >= 1.5]; same = e[e.line == e.l2]; T.append(f"\n### If you wait on a near-fair DK leg\n\n{len(e)} legs. The line itself changed on {100*(e.line!=e.l2).mean():.0f}%. When it didn't, DK's price got worse {100*(same.D2<same.D).mean():.0f}% of the time, better {100*(same.D2>same.D).mean():.0f}%. Average change {100*(same.q*(same.D2-same.D)).mean():+.1f}% of value.\n")
    json.dump({str(K): {str(b): [round(float(x), 4) for x in (q.v.quantile(.25), q.v.median(), q.v.quantile(.75))] for b, q in r[r.K == K].groupby("b", observed=True)} for K in (1, 3)}, open("data/app/timing.json", "w"))
    txt = f"# Oddball and timing study\n\nNBA main props, {days[0]} to {days[-1]}, {len(first)//2:,} player props at first look, {len(d):,} DK quotes in all.\n" + "".join(T); open("Record/Oddball and Timing Study.md", "w").write(txt); print(txt)
if __name__ == "__main__": main()
