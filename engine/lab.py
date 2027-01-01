"""The lab: tries new ways to set every chance the app shows, and only lets one in when it beats the current way on days it never saw. Runs every morning (database.yml).
    python engine/lab.py  -> data/live_model.json (what is switched on), data/lab_state.json (the history of every idea), data/app/lab.json, Record/Lab Report.md
An idea goes through three gates:
  1 testing  every week it is refitted on the past only, then scored on the next week
  2 trial    it won clearly (99.5% sure after counting how many ideas we try), then it has to keep winning on 10 new days
  3 live     engine/app_board.py and the Bitcoin page use it. If it does worse than the old way over its live days, it is switched off by itself.
Nothing else can change a chance, so a bad week or a lucky pattern can't get in.
It also looks for patterns (which kinds of props beat their price), finds them on the first 60% of days and checks them on the rest."""
import glob, json, os, sys, time; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
rng = np.random.default_rng(5); lg = lambda p: np.log(np.clip(p, .01, .99) / (1 - np.clip(p, .01, .99))); sg = lambda x: 1 / (1 + np.exp(-x)); dec = lambda o: np.where(o < 0, 1 + 100 / np.abs(o), 1 + o / 100)
ll = lambda p, y: -(y * np.log(np.clip(p, .01, .99)) + (1 - y) * np.log(1 - np.clip(p, .01, .99)))
LIVE, STATE = "data/live_model.json", "data/lab_state.json"; TRIAL = 10
rd = lambda f, z: json.load(open(f)) if os.path.exists(f) else z
def gain(day, a, b, y, q):   # how much b beats a (log loss x1000), whole days resampled
    g = pd.DataFrame(dict(d=np.asarray(day), x=np.asarray(ll(a, y) - ll(b, y)))).groupby("d").x.agg(["sum", "size"]).to_numpy(float)
    i = rng.integers(0, len(g), (6000, len(g))); s = g[i].sum(1); r = s[:, 0] / s[:, 1]; return g[:, 0].sum() / g[:, 1].sum() * 1e3, float(np.quantile(r, q)) * 1e3, float(np.quantile(r, 1 - q)) * 1e3, len(g)
def fit(X, off, y, pen):   # logistic regression around the chance we already have. Every weight is pulled toward 0, which means "change nothing"
    w = np.zeros(X.shape[1])
    for _ in range(25):
        p = sg(off + X @ w); H = (X * (p * (1 - p))[:, None]).T @ X + np.diag(pen); s = np.linalg.solve(H, X.T @ (y - p) - pen * w); w += s
        if np.abs(s).max() < 1e-7: break
    return w
def walk(d, X, pen, step=7, warm=.35):   # refit weekly on the past, score the next week
    D = np.array(sorted(d.day.unique())); a = int(len(D) * warm); out = np.full(len(d), np.nan); dv = d.day.values
    for i in range(a, len(D), step):
        tr = dv < D[i]; te = (dv >= D[i]) & (dv <= D[min(i + step, len(D)) - 1]); out[te] = sg(d.off.values[te] + X[te] @ fit(X[tr], d.off.values[tr], d.y.values[tr], pen))
    return out
# ---- the features every idea is built from. app_board.py makes the same ones, so what is tested is what goes live
def feats(d, names):
    f = {"one": np.ones(len(d)), "slope": d.off.values, "proj": d.dpj.values if "dpj" in d else 0, "books": (d.n.values - 5) / 5 if "n" in d else 0, "out": d.out.values * np.sign(1) if "out" in d else 0, "opp": d.o.values if "o" in d else 0, "score": d.sc.values if "sc" in d else 0, "ours": d.dour.values if "dour" in d else 0, "far": d.off.values * np.abs(d.off.values), "low": (d.c_line.values <= 1.5) * 1. if "c_line" in d else 0}
    return np.column_stack([f[n] if n in f else f[n.split("@")[0]] * (d.mk.values == n.split("@")[1]) for n in names])
def props():
    H = pd.read_pickle("engine/out/proj_hist.pkl"); H = H[H.c_f.notna() & (H.actual != H.c_line)].copy(); fx = rd("data/over_fix.json", dict(fix={}))["fix"]; H["f"] = np.clip(H.c_f + [fx.get(f"{s}|{m}", fx.get(f"{s}|*", 0)) for s, m in zip(H.sport, H.market)], .02, .98)
    H["y"] = (H.actual > H.c_line).astype(float); H["off"] = lg(H.f); H["dpj"] = np.clip(lg(H.pj) - H.off, -1.5, 1.5); H["n"] = H.c_n; H["day"] = H.date; return H
def ideas(sp, d):
    m = [x for x in d.mk.unique() if (d.mk == x).sum() > 800]; k = 400.
    return {"Straighten the scale": (["one", "slope"], k), "Add our projection": (["proj"], k), "Our projection, trusted by stat": ([f"proj@{x}" for x in m], k), "Our projection plus the scale": (["one", "slope", "proj"], k), "Missing teammates": (["out"], k), "Opponent and expected score": (["opp", "score"], k), "Longshots and lines of 1.5 or less": (["far", "low"], k), "Longshots, low lines and our projection": (["far", "low", "proj"], k), "Everything together": (["one", "slope", "proj", "out", "opp", "score", "books"] + [f"one@{x}" for x in m], k)}
def grade(key, title, d, I, base, S, L, now, q=.0025):
    """Score every idea for one market and move it through the gates."""
    T = []; st = S.setdefault(key, {}); cur = L.get(key); days = d.day.nunique()
    for nm, (names, k) in I.items():
        X = feats(d, names); pen = np.full(len(names), k); p = walk(d, X, pen); ok = ~np.isnan(p); g, lo, hi, nd = gain(d.day.values[ok], base[ok], p[ok], d.y.values[ok], q); h = d.day.values[ok] >= sorted(set(d.day.values[ok]))[nd // 2]; late = float((ll(base[ok][h], d.y.values[ok][h]) - ll(p[ok][h], d.y.values[ok][h])).mean() * 1e3)
        w = fit(X, d.off.values, d.y.values, pen); z = st.setdefault(nm, dict(since=now[:10], stage="testing")); last = str(max(d.day)); new = lambda a: (lambda i: (int(pd.Series(d.day.values[i]).nunique()), float((ll(base[i], d.y.values[i]) - ll(p[i], d.y.values[i])).mean() * 1e3) if i.any() else 0.))(ok & (d.day.values.astype(str) > a))
        if z["stage"] in ("testing", "switched off") and lo > 0 and late > 0 and nd >= 25: z.update(stage="trial", at=last)
        elif z["stage"] == "trial":
            n, v = new(z["at"]); z["new"] = [n, round(v, 3)]
            if n >= TRIAL: z.update(stage="live" if v > 0 and lo > 0 else "testing", at=last)
        elif z["stage"] == "live":
            n, v = new(z["at"]); z["new"] = [n, round(v, 3)]
            if n >= 7 and v < 0: z.update(stage="switched off", at=last)
        T.append(dict(name=nm, gain=round(g, 3), lo=round(lo, 3), hi=round(hi, 3), late=round(late, 3), n=int(ok.sum()), days=nd, stage=z["stage"], new=z.get("new"), w={a: round(float(b), 4) for a, b in zip(names, w)}))
    on = [t for t in T if t["stage"] == "live"]
    if on: b = max(on, key=lambda t: t["gain"]); L[key] = dict(name=b["name"], w=b["w"], at=now)
    else: L.pop(key, None)
    for t in T: print(key, t["name"], t["gain"], [t["lo"], t["hi"]], t["stage"], flush=True)
    return dict(key=key, title=title, n=len(d), days=int(days), a=str(min(d.day)), z=str(max(d.day)), live=L.get(key, {}).get("name"), rows=sorted(T, key=lambda t: -t["gain"]))
def btc():
    import study_btc_long as B
    d = B.load().sort_values("t"); d = d[d.left >= 25].copy(); mix = np.array([.2, .3, .25, .4]); ix = np.digitize(d.left, [90, 150, 480]); d["f"] = d.mid + mix[ix] * (d.our - d.mid); d["y"] = d.yes.astype(float); d["off"] = lg(d.f); d["dour"] = np.clip(lg(d.our) - lg(d.mid), -1.5, 1.5); d["mk"] = np.array(["1h", "2h", "4h", "day"])[ix]; d["day"] = d.day.astype(str); return d.reset_index(drop=True)
# ---- patterns
def patterns(H, S):
    d = H.copy(); r = [pd.DataFrame(dict(day=d.date, sport=d.sport, mk=d.mk, side=s, f=d.f if s == "over" else 1 - d.f, y=d.y if s == "over" else 1 - d.y, D=dec(d.c_over if s == "over" else d.c_under), n=d.c_n, line=d.c_line, mv=(d.c_line - d.o_line) * (1 if s == "over" else -1), pj=d.pj if s == "over" else 1 - d.pj, out=d.out, h=d.h, b2b=d.b2b, sc=d.sc, o=d.o)) for s in ("over", "under")]; r = pd.concat(r, ignore_index=True); r["roi"] = r.y * r.D - 1; r["e"] = r.y - r.f
    q = r.groupby(["sport", "mk"]).line.rank(pct=True); C = {"any": np.ones(len(r), bool), "favorite (58%+)": r.f >= .58, "underdog (under 42%)": r.f <= .42, "near even": r.f.between(.46, .54), "low line": q < .25, "high line": q > .75, "8+ other books": r.n >= 8, "4 or fewer books": r.n <= 4, "line moved our way": r.mv > 0, "line moved against us": r.mv < 0, "our projection likes it by 6+": r.pj - r.f >= .06, "our projection hates it by 6+": r.pj - r.f <= -.06, "regulars missing": r.out >= .15, "home": r.h == 1, "away": r.h == 0, "second night in a row": r.b2b == 1, "team expected to score a lot": r.sc > .03, "team expected to score little": r.sc < -.03, "soft opponent": r.o > .05, "tough opponent": r.o < -.05}
    D = sorted(r.day.unique()); cut = D[int(len(D) * .6)]; A = (r.day < cut).values; out = []
    for (sp, mk, sd), ix in r.groupby(["sport", "mk", "side"]).indices.items():
        for c, m in C.items():
            i = ix[np.asarray(m)[ix]]; a = i[A[i]]; b = i[~A[i]]
            if len(a) < 120 or len(b) < 60: continue
            f = lambda j: (lambda g: (g["sum"].sum() / g["count"].sum(), np.sqrt((g["sum"] - g["count"] * g["sum"].sum() / g["count"].sum()).pow(2).sum()) / g["count"].sum()))(r.iloc[j].groupby("day").e.agg(["sum", "count"])); ea, sa = f(a); eb, sb = f(b)
            out.append(dict(k=f"{sp}|{mk}|{sd}|{c}", sp=sp, m=mk, sd=sd, c=c, n1=len(a), e1=ea, z1=ea / max(sa, 1e-6), r1=float(r.roi.values[a].mean()), n2=len(b), e2=eb, z2=eb / max(sb, 1e-6), r2=float(r.roi.values[b].mean())))
    P = pd.DataFrame(out); from math import erfc
    P["p"] = [.5 * erfc(z / 2 ** .5) for z in P.z1]; P = P.sort_values("p").reset_index(drop=True); ok = P.p <= .10 * (np.arange(len(P)) + 1) / len(P); keep = ok[::-1].cummax()[::-1]; found = P[keep & (P.e1 > 0)]; st = S.setdefault("patterns", {}); today = max(r.day)
    for x in found.itertuples(): st.setdefault(x.k, dict(found=today))
    top = pd.concat([found, P[P.k.isin(st.keys())], P[(P.e1 > 0)].head(12)]).drop_duplicates("k"); R = []
    for x in top.itertuples():
        g = x.k in st; R.append(dict(sp=x.sp, m=x.m, sd=x.sd, c=x.c, n1=x.n1, e1=round(x.e1, 4), r1=round(x.r1, 4), n2=x.n2, e2=round(x.e2, 4), z2=round(x.z2, 2), r2=round(x.r2, 4), found=g, state="held up" if g and x.e2 > 0 and x.z2 > 1.64 else "faded" if x.e2 <= 0 else "not sure yet"))
    base = r[~A]; return dict(tried=len(P), found=int(len(found)), cut=cut, rows=sorted(R, key=lambda t: (-(t["state"] == "held up"), -t["e2"]))[:24], money=int(sum(t["state"] == "held up" and t["r2"] > 0 for t in R)))
def acc(H):   # how close the projections land, next to the sportsbooks' own lines
    o = []
    for (sp, m), x in H.groupby(["sport", "mk"]):
        if len(x) > 300: o.append(dict(sp=sp, m=m, n=len(x), ours=round(float((x.mu - x.actual).abs().mean()), 3), line=round(float((x.c_line - x.actual).abs().mean()), 3), bias=round(float((x.mu - x.actual).mean()), 3), w=round(float(((x.pj > .5) == (x.y == 1)).mean()), 3)))
    return o
def recent():   # how the app's own favorites did lately, at the last price before the game
    P = pd.concat([pd.read_csv(f) for f in glob.glob("data/picks/*.csv.gz")], ignore_index=True); P = P[(P.played == 1) & P.actual.notna() & P.c_f.notna() & (P.actual != P.c_line)]; fx = rd("data/over_fix.json", dict(fix={}))["fix"]; o = []
    f = np.clip(P.c_f + [fx.get(f"{s}|{m}", fx.get(f"{s}|*", 0)) for s, m in zip(P.sport, P.market)], .02, .98); R = pd.concat([pd.DataFrame(dict(sp=P.sport, d=P.date, p=f if s == "over" else 1 - f, D=dec(P["c_" + s]), y=((P.actual > P.c_line) == (s == "over")) * 1.)) for s in ("over", "under")]); R["v"] = R.p * R.D - 1; R["rk"] = R.groupby(["sp", "d"]).v.rank(ascending=False, method="first"); R = R[R.rk <= 25]
    for sp, x in R.groupby("sp"):
        D = sorted(x.d.unique())
        for nm, days in (("Last day", D[-1:]), (f"Last {min(14, len(D))} days", D[-14:])): z = x[x.d.isin(days)]; o.append(dict(sp=sp, when=nm, d=D[-1], days=len(days), n=len(z), hit=round(float(z.y.mean()), 3), said=round(float(z.p.mean()), 3), roi=round(float((z.y * z.D - 1).mean()), 3)))
    return o
def main():
    S = rd(STATE, {}); L = rd(LIVE, {}); now = time.strftime("%Y-%m-%dT%H:%M"); R = []; H = props()
    for sp, t in (("nba", "NBA props"), ("nfl", "NFL props"), ("nhl", "NHL props")):
        d = H[H.sport == sp].sort_values("date").reset_index(drop=True)
        if d.day.nunique() >= 10 and len(d) > 1500: R.append(grade(sp, t, d, ideas(sp, d), d.f.values, S, L, now))
    try: d = btc(); R.append(grade("btc", "Bitcoin", d, {"Straighten the scale": (["slope"], 3000.), "Long shots are worse than they look": (["far"], 3000.), "Trust our model more or less": (["ours"], 3000.), "Trust it by time left": ([f"ours@{x}" for x in ("1h", "2h", "4h", "day")], 3000.), "Everything together": (["slope", "far"] + [f"ours@{x}" for x in ("1h", "2h", "4h", "day")], 3000.)}, d.f.values, S, L, now))
    except Exception as e: print("bitcoin skipped", repr(e)[:200])
    P = patterns(H, S); A = acc(H); J = dict(at=int(time.time()), recent=recent(), live=L, markets=R, patterns=P, acc=A, trial=TRIAL); json.dump(J, open("data/app/lab.json", "w"), separators=(",", ":"), default=float); json.dump(S, open(STATE, "w"), indent=0, default=float); json.dump(L, open(LIVE, "w"), indent=0)
    O = ["---\ndescription: Every idea for better chances, how it does on days it never saw, and which ones are switched on. Rebuilt daily.\n---\n# Lab report\n", f"`python engine/lab.py`, {now}. Gain is log loss x1000 against what the app uses now. An idea needs its whole 99.5% range above zero, then {TRIAL} more winning days, before it goes live. It is switched off by itself if it does worse once live.\n"]
    for m in R: O += [f"## {m['title']}: {m['n']:,} checks, {m['a']} to {m['z']}\n", "| idea | gain | range | second half | stage |\n|---|---:|---|---:|---|", *[f"| {t['name']} | {t['gain']:+.2f} | {t['lo']:+.2f} to {t['hi']:+.2f} | {t['late']:+.2f} | {t['stage']} |" for t in m["rows"]], ""]
    O += [f"## Patterns: {P['tried']:,} tried, {P['found']} passed the first 60% of days, checked after {P['cut']}\n", "| pattern | early edge | later edge | later return at DraftKings | state |\n|---|---:|---:|---:|---|", *[f"| {t['sp'].upper()} {t['m'].replace('_', ' ')} {t['sd']}, {t['c']} | {t['e1']:+.1%} ({t['n1']:,}) | {t['e2']:+.1%} ({t['n2']:,}) | {t['r2']:+.1%} | {t['state']} |" for t in P["rows"]], "\n## How close our projections land\n", "| stat | props | our average miss | the line's average miss |\n|---|---:|---:|---:|", *[f"| {a['sp'].upper()} {a['m'].replace('_', ' ')} | {a['n']:,} | {a['ours']} | {a['line']} |" for a in A]]; open("Record/Lab Report.md", "w").write("\n".join(O) + "\n")
if __name__ == "__main__": main()
