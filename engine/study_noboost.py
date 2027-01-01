"""Can anything make money with no boost? Bitcoin contracts at DraftKings' and Kalshi's real costs, and DraftKings props taken the moment they look mispriced.
    python engine/study_noboost.py -> "Record/No Boost Study.md" + data/noboost.json
Every rule is chosen on the first 60% of days and judged on the last 40%. Ranges resample whole days. One bet a day is shown too, because contracts on the same day mostly win or lose together."""
import glob, json, os, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
rg = np.random.default_rng(7); T = []; say = lambda s="": (print(s, flush=True), T.append(s)); J = {}
def rng(r, day, n=3000):
    g = pd.DataFrame(dict(r=np.asarray(r), d=np.asarray(day))).groupby("d").r.agg(["sum", "size"]).to_numpy(float)
    if len(g) < 8: return (np.nan,) * 3
    a = g[rg.integers(0, len(g), (n, len(g)))].sum(1); return (g[:, 0].sum() / g[:, 1].sum(), *np.quantile(a[:, 0] / a[:, 1], [.05, .95]))
p = lambda v: "–" if v != v else f"{v:+.1%}"
def split(d): D = sorted(d.day.unique()); c = D[int(len(D) * .6)]; return d.day < c, d.day >= c, c
def bitcoin():
    import study_btc_long as L
    d = L.load(); d = d[(d.left >= 55)].copy(); a, b, c = split(d)
    S = pd.concat([d.assign(side="Above", m=d.mid, o=d.our, w=d.yes), d.assign(side="Below", m=1 - d.mid, o=1 - d.our, w=1 - d.yes)], ignore_index=True); S["gap"] = S.o - S.m; S["lab"] = S.src.str[:6]
    cost = {"DraftKings (103, 2c fee)": lambda m: m + .015 + .02, "DraftKings (104, 2c fee)": lambda m: m + .02 + .02, "Kalshi (1c spread, its fee)": lambda m: m + .005 + np.ceil(700 * m * (1 - m)) / 1e4, "Kalshi, resting order": lambda m: m - .005 + np.ceil(175 * m * (1 - m)) / 1e4}
    say(f"## Bitcoin\n\n{len(d):,} prices, {d.day.nunique()} days, {d.day.min()} to {d.day.max()}. Rules picked before {c}, judged after.\n"); G = []
    for lo, hi in ((0, .15), (.15, .3), (.3, .45), (.45, .55), (.55, .7), (.7, .8), (.8, .9), (.9, .97)):
        for g in (-1, 0, .02, .04, .06):
            for t0, t1, tn in ((55, 1201, "any time"), (55, 270, "1 to 4.5 hours"), (270, 1201, "5 to 20 hours")):
                x = S[S.m.between(lo, hi) & (S.gap >= g) & S.left.between(t0, t1)]; e, l = x[x.day < c], x[x.day >= c]
                if e.day.nunique() < 30 or l.day.nunique() < 20: continue
                G.append(dict(lo=lo, hi=hi, g=g, t=tn, n=len(x), e=e, l=l))
    for nm, f in cost.items():
        R = []
        for z in G: r = lambda q: np.where(q.w == 1, 1 / f(q.m) - 1, -1); E = rng(r(z["e"]), z["e"].day, 800); R.append((E[1], E[0], z, r))
        R.sort(key=lambda q: -q[0]); ok = [q for q in R if q[0] > 0]
        say(f"### {nm}\n\n{len(ok)} of {len(G)} rules were clearly ahead on the early days.\n\n| side's price | our model says | time left | early return | later return | later range | later bets | one a day, later |\n|---|---|---|---:|---:|---|---:|---|"); J.setdefault("btc", {})[nm] = []
        for lo5, e5, z, r in R[:6]:
            l = z["l"]; k = rng(r(l), l.day); o = l.sort_values(["day", "gap"], ascending=[True, False]).drop_duplicates("day"); q = rng(r(o), o.day); say(f"| {z['lo']:.0%} to {z['hi']:.0%} | {'anything' if z['g'] < 0 else f'{z_g(z)} or more better'} | {z['t']} | {p(e5)} | {p(k[0])} | {p(k[1])} to {p(k[2])} | {len(l):,} | {p(q[0])} ({p(q[1])} to {p(q[2])}), {len(o)} |"); J["btc"][nm].append(dict(lo=z["lo"], hi=z["hi"], g=z["g"], t=z["t"], early=e5, later=k[0], a=k[1], b=k[2], n=len(l), one=q[0], oa=q[1], ob=q[2], days=len(o)))
        say()
    return S, c
z_g = lambda z: f"{z['g'] * 100:.0f} points"
dec = lambda o: np.where(o < 0, 1 + 100 / np.abs(np.where(o == 0, 1, o)), 1 + o / 100)
def props():
    P = pd.concat([pd.read_csv(f) for f in glob.glob("data/picks/*.csv.gz")], ignore_index=True); P = P[(P.played == 1) & P.actual.notna()].copy(); P["day"] = P.date; L = []
    for r in P.itertuples():   # every look through the day, both sides
        for t, l, o, u, f, tr, n in json.loads(r.path):
            if f is None or not o or not u or t >= r.start or r.actual == l: continue
            L.append((r.date, r.sport, r.market, r.player, l, (r.start - t) / 3600, "Over", o, f, tr, n, int(r.actual > l), t, r.c_f if r.c_line == l else np.nan)); L.append((r.date, r.sport, r.market, r.player, l, (r.start - t) / 3600, "Under", u, 1 - f, tr, n, int(r.actual < l), t, 1 - r.c_f if r.c_line == l else np.nan))
    d = pd.DataFrame(L, columns="day sport market player line hrs side od f tr n w t cf".split()).sort_values("t"); d["D"] = dec(d.od.to_numpy(float)); d["ev"] = d.f * d.D - 1; d["r"] = np.where(d.w == 1, d.D - 1, -1); D = sorted(d.day.unique()); c = D[int(len(D) * .6)]
    say(f"## DraftKings props, no boost\n\n{len(d):,} prices on {len(P):,} finished props, {D[0]} to {D[-1]}. You bet the first time it looks mispriced. Rules picked before {c}, judged after.\n\n| worth at least | books | sport | early return | later return | later range | later bets | beat the closing chance by |\n|---|---|---|---:|---:|---|---:|---:|"); J["props"] = []
    for sp in ("all", "nba", "nfl", "nhl"):
        for ev in (0, .01, .02, .03, .05):
            for nb in (3, 6):
                x = d[(d.ev >= ev) & (d.n >= nb) & ((d.sport == sp) | (sp == "all"))].drop_duplicates(["day", "sport", "market", "player", "side"]); e, l = x[x.day < c], x[x.day >= c]
                if len(e) < 40 or len(l) < 30: continue
                E, k = rng(e.r, e.day), rng(l.r, l.day); cl = (l.cf * l.D - 1).mean(); say(f"| {ev:.0%} | {nb}+ | {sp.upper()} | {p(E[0])} | {p(k[0])} | {p(k[1])} to {p(k[2])} | {len(l):,} | {p(cl)} |"); J["props"].append(dict(ev=ev, nb=nb, sp=sp, early=E[0], later=k[0], a=k[1], b=k[2], n=len(l), close=cl))
    return d, c
if __name__ == "__main__":
    bitcoin(); props(); J["at"] = int(pd.Timestamp.now().timestamp())
    json.dump(J, open("data/noboost.json", "w"), default=float); open("Record/No Boost Study.md", "w").write("---\ndescription: Tested whether Bitcoin contracts or DraftKings props can make money with no boost. Read before placing anything unboosted.\n---\n# Betting with no boost\n\nBuilt by `engine/study_noboost.py`.\n\n" + "\n".join(T) + "\n")
