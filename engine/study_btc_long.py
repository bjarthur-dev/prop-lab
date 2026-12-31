"""When our Bitcoin model and the market disagree on the longer timelines (30 minutes to 20 hours), who is right? And with a boost, which side should you take?
    python engine/study_btc_long.py -> "Record/Bitcoin Long Timeline Study.md" + data/predictions/btc_trust.json (how much of our model the app mixes in)
Data: Kalshi's daily contracts every hour (engine/cloud/btc_deep.py kalshi) and Polymarket's 4-hour up or down markets every few minutes (poly). Our model was fitted on candles before 2026-09-01, so later days are clean for it too.
Best share = how far to move from the market toward our model (0% = the market is all you need). Ranges resample whole days."""
import json, os, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_btc_model as M
rg = np.random.default_rng(4); H = "data/predictions/hist"; J = json.load(open("data/predictions/btc_model.json")); X = M.base("BTC"); s = np.array(J["season"]); CUT = pd.Timestamp("2026-09-01", tz="UTC").timestamp()
hz = lambda m: 15 if m <= 30 else 60 if m <= 150 else 240 if m <= 600 else 1440
def ours(d):   # d: t, left (minutes), strike -> spot and our chance
    d = d.copy(); d["T"] = (d.t // 300 * 300).astype(int); d = d.merge(X[["T", "lp", "how", "r2", *M.W]].dropna(), on="T"); d["spot"] = np.exp(d.lp); o = np.zeros(len(d))
    for h in (15, 60, 240, 1440):
        q = (d.left.map(hz) == h).to_numpy()
        if q.any(): z = d[q]; o[q] = M.chance(J["h"][str(h)]["P"], z, s, h, z.spot, z.strike, z.left * 60)
    d["our"] = np.clip(o, .01, .99); return d
def load():
    out = []
    if os.path.exists(f"{H}/deep_kalshi.csv.gz"):
        k = pd.read_csv(f"{H}/deep_kalshi.csv.gz"); k["left"] = (k.close - k.t) / 60; k = k[(k.left >= 60) & (k.left <= 1200) & (k.ask - k.bid <= .06) & (k.bid > 0)]; k["mid"] = (k.bid + k.ask) / 2; k["src"] = "Kalshi"; k["win"] = k.close; out.append(ours(k)[["src", "win", "t", "left", "strike", "spot", "mid", "our", "yes"]])
    if os.path.exists(f"{H}/deep_poly.csv.gz"):
        p = pd.read_csv(f"{H}/deep_poly.csv.gz"); S = X.set_index("T").lp; p["strike"] = np.exp(p.start.map(S)); p["left"] = (p.start + 14400 - p.t) / 60; p = p.dropna(subset=["strike"]); L = []
        for lf in (230, 180, 120, 60, 30): q = p[(p.left >= lf - 1) & (p.left <= lf + 9)].sort_values("left").drop_duplicates("start"); L.append(q)
        q = pd.concat(L); q["mid"] = q.p; q["yes"] = q.up; q["src"] = "Polymarket 4 hour"; q["win"] = q.start; out.append(ours(q)[["src", "win", "t", "left", "strike", "spot", "mid", "our", "yes"]])
    d = pd.concat(out, ignore_index=True); d = d[d.mid.between(.04, .96)]; d["day"] = pd.to_datetime(d.t, unit="s").dt.date; d["b"] = pd.cut(d.left, [0, 45, 90, 150, 270, 480, 1201], labels=["30 min", "1 hour", "2 hours", "3 to 4 hours", "5 to 8 hours", "9 to 20 hours"]); return d
def share(x):   # best weight on our model, with a day-resampled 90% range
    d1 = x.our - x.mid; g = pd.DataFrame(dict(a=d1 * (x.yes - x.mid), c=d1 ** 2)).groupby(x.day).sum().to_numpy(); i = rg.integers(0, len(g), (3000, len(g))); R = g[i, 0].sum(1) / g[i, 1].sum(1); return g[:, 0].sum() / g[:, 1].sum(), *np.quantile(R, [.05, .95])
def pay(p, w, b, fee=.02): return np.where(w == 1, (1 - p - fee) * (1 + b) / (p + fee), -1.)
def roi(r, day):
    g = pd.DataFrame(dict(r=r, d=day)).groupby("d").r.agg(["sum", "size"]).to_numpy(float); a = g[rg.integers(0, len(g), (3000, len(g)))].sum(1); return g[:, 0].sum() / g[:, 1].sum(), *np.quantile(a[:, 0] / a[:, 1], [.05, .95])
if __name__ == "__main__":
    d = load(); d.to_pickle("/tmp/long.pkl"); T = []; say = lambda *a: (print(*a, flush=True), T.append(" ".join(map(str, a)))); br = lambda p, y: ((p - y) ** 2).mean(); pc = lambda v: f"{v:+.0%}"
    say(f"{len(d):,} price checks on {d.win.nunique():,} contracts-days, {d.day.min()} to {d.day.max()}.\n\n## Who is closer?\n\n| market | time left | checks | days | market's error | our error | best share of ours | range |\n|---|---|---:|---:|---:|---:|---:|---|"); W = {}
    for (src, b), x in d.groupby(["src", "b"], observed=True):
        if x.day.nunique() < 20: continue
        a, lo, hi = share(x); W[f"{src}|{b}"] = dict(n=len(x), days=int(x.day.nunique()), a=round(float(a), 3), lo=round(float(lo), 3), hi=round(float(hi), 3)); say(f"| {src} | {b} | {len(x):,} | {x.day.nunique()} | {br(x.mid, x.yes):.4f} | {br(x.our, x.yes):.4f} | {pc(a)} | {pc(lo)} to {pc(hi)} |")
    for nm, x in (("all, 1 to 8 hours", d[d.left.between(55, 480)]),): a, lo, hi = share(x); W["all"] = dict(n=len(x), days=int(x.day.nunique()), a=round(float(a), 3), lo=round(float(lo), 3), hi=round(float(hi), 3)); say(f"| both | {nm} | {len(x):,} | {x.day.nunique()} | {br(x.mid, x.yes):.4f} | {br(x.our, x.yes):.4f} | {pc(a)} | {pc(lo)} to {pc(hi)} |")
    say("\n## When they disagree\n\nThe side our model likes more than the market does.\n\n| gap | time left | checks | days | market said | we said | it won | who was closer |\n|---|---|---:|---:|---:|---:|---:|---|")
    d["sd"] = np.sign(d.our - d.mid); up = d.sd > 0; d["m2"] = np.where(up, d.mid, 1 - d.mid); d["o2"] = np.where(up, d.our, 1 - d.our); d["w2"] = np.where(up, d.yes, 1 - d.yes); d["gap"] = d.o2 - d.m2; G = []
    for g, lo, hi in (("2 to 4 points", .02, .04), ("4 to 7 points", .04, .07), ("7+ points", .07, 1)):
        for nm, q in (("30 min to 2 hours", d.left <= 150), ("3 to 8 hours", d.left.between(151, 480)), ("9 to 20 hours", d.left > 480)):
            x = d[q & d.gap.between(lo, hi)]
            if x.day.nunique() < 15: continue
            m, o, w = x.m2.mean(), x.o2.mean(), x.w2.mean(); G.append(dict(gap=g, left=nm, n=len(x), m=round(m, 3), o=round(o, 3), w=round(w, 3))); say(f"| {g} | {nm} | {len(x):,} | {x.day.nunique()} | {m:.1%} | {o:.1%} | {w:.1%} | {'the market' if abs(w - m) < abs(w - o) else 'our model'} |")
    say("\n## With a 30% boost, which side?\n\nCost = market price plus half of DraftKings' cut plus the 2 cent fee. Prices add to 103. Checks 1 to 20 hours out.\n\n| how you pick the side | bets | won | return | 90% range |\n|---|---:|---:|---:|---|"); z = d[d.left >= 55].copy(); ca, cb = z.mid + .015, 1 - z.mid + .015; z = z[(ca < .9) & (cb < .9)]; ca, cb = z.mid + .015, 1 - z.mid + .015; ev = lambda p, c, b=.3: p * (1 + (1 - c - .02) * (1 + b) / (c + .02)) - 1; ra, rb = pay(ca, z.yes, .3), pay(cb, 1 - z.yes, .3); R = {}
    for nm, k, pick in (("the side our model likes, any gap", "our", ev(z.our, ca) > ev(1 - z.our, cb)), ("the side the market makes best with the boost", "mkt", ev(z.mid, ca) > ev(1 - z.mid, cb)), ("the opposite of our model", "anti", ev(z.our, ca) <= ev(1 - z.our, cb)), ("always the favorite", "fav", z.mid > .5), ("always the underdog", "dog", z.mid <= .5), ("always up", "up", z.mid > -1), ("always down", "down", z.mid < -1)):
        r = np.where(pick, ra, rb); w = np.where(pick, z.yes, 1 - z.yes); a, lo, hi = roi(r, z.day); R[k] = dict(n=len(z), won=round(float(w.mean()), 3), roi=round(float(a), 3), lo=round(float(lo), 3), hi=round(float(hi), 3)); say(f"| {nm} | {len(z):,} | {w.mean():.1%} | {a:+.1%} | {lo:+.1%} to {hi:+.1%} |")
    say("\n## By the price you pay, 30% boost\n\n| price of your side | bets | return | 90% range |\n|---|---:|---:|---|"); Z = []
    for lo0, hi0 in ((.18, .25), (.25, .35), (.35, .45), (.45, .55), (.55, .65), (.65, .75), (.75, .9)):
        q = [(ca, z.yes, ra), (cb, 1 - z.yes, rb)]; r = np.concatenate([np.asarray(R1)[(c >= lo0) & (c < hi0)] for c, _, R1 in q]); dy = np.concatenate([z.day[(c >= lo0) & (c < hi0)] for c, _, _ in q]); wn = np.concatenate([np.asarray(w1)[(c >= lo0) & (c < hi0)] for c, w1, _ in q]); cm = np.concatenate([np.asarray(c)[(c >= lo0) & (c < hi0)] for c, _, _ in q]).mean(); a, lo, hi = roi(r, dy); Z.append([lo0, hi0, len(r), round(float(a), 3), round(float(lo), 3), round(float(hi), 3), round(float(wn.mean()), 4), round(float(cm), 4)]); say(f"| {lo0:.0%} to {hi0:.0%} | {len(r):,} | {a:+.1%} | {lo:+.1%} to {hi:+.1%} |")
    say("\n## The app's rule, by period, 30% boost\n\nBest estimate = 70% market and 30% our model. Take the better side if it costs 45 to 85% and is worth 5% or more.\n\n| period | bets | won | it said | it got | 90% range |\n|---|---:|---:|---:|---:|---|"); RL = {}
    pb = .7 * z.mid + .3 * z.our; ea = np.where((ca >= .45) & (ca <= .85), ev(pb, ca), -9); eb = np.where((cb >= .45) & (cb <= .85), ev(1 - pb, cb), -9); tk = np.maximum(ea, eb) >= .05; rr = np.where(ea >= eb, ra, rb); ww = np.where(ea >= eb, z.yes, 1 - z.yes); ee = np.maximum(ea, eb); mo = pd.to_datetime(z.day)
    for nm, q in (("all", mo > "2000"), ("April to June", mo < "2026-07-01"), ("July to September", (mo >= "2026-07-01") & (mo < "2026-10-01")), ("October to December", mo >= "2026-10-01"), ("1 to 4.5 hours left", z.left <= 270), ("5 to 20 hours left", z.left > 270)):
        q = tk & q.to_numpy(); a, lo, hi = roi(rr[q], z.day.to_numpy()[q]); RL[nm] = dict(n=int(q.sum()), won=round(float(ww[q].mean()), 3), said=round(float(ee[q].mean()), 3), roi=round(float(a), 3), lo=round(float(lo), 3), hi=round(float(hi), 3)); say(f"| {nm} | {q.sum():,} | {ww[q].mean():.1%} | {ee[q].mean():+.1%} | {a:+.1%} | {lo:+.1%} to {hi:+.1%} |")
    fv = np.maximum(z.mid, 1 - z.mid) + .015; fw = np.where(z.mid > .5, z.yes, 1 - z.yes); fr = pay(fv, fw, .3); q = ((fv >= .55) & (fv < .78)).to_numpy(); g = pd.Series(np.asarray(fr)[q]).groupby(mo.dt.strftime("%b").to_numpy()[q], sort=False).mean(); say("\nFavorites at 55 to 78%, by month: " + ", ".join(f"{k} {v:+.0%}" for k, v in g.items()) + ". With no boost they returned " + f"{roi(np.asarray(pay(fv, fw, 0))[q], z.day.to_numpy()[q])[0]:+.1%}.")
    say("\n## Is our stated chance right on its own?\n\n| we said | checks | it happened | market said |\n|---|---:|---:|---:|"); C = []
    for lo0 in np.arange(.1, .9, .1): x = d[d.our.between(lo0, lo0 + .1) & (d.left >= 55)]; C.append([round(float(x.our.mean()), 3), round(float(x.yes.mean()), 3), round(float(x.mid.mean()), 3), len(x)]); say(f"| {x.our.mean():.0%} | {len(x):,} | {x.yes.mean():.0%} | {x.mid.mean():.0%} |")
    al = W["all"]; SAY = f"Over {d.day.nunique()} days of real contracts, only about {round(al['a'] * 100)}% of a gap like that turned out to be real, so we count a cautious part of it."
    SAY2 = f"Against {len(d):,} real market prices, our model was as accurate as the market from 1 to 20 hours out, and mixing the two beat either one. It isn't better than the market by itself."
    json.dump(dict(n=len(d), win=int(d.win.nunique()), days=int(d.day.nunique()), a=str(d.day.min()), z=str(d.day.max()), share=W, gap=G, side=R, price=Z, cal=C, rule=RL, mix=[.2, .3, .25, .4], say=SAY, say2=SAY2), open("data/predictions/btc_trust.json", "w"), indent=1)
    open("Record/Bitcoin Long Timeline Study.md", "w").write("---\ndescription: Tested whether our Bitcoin model beats the market from 30 minutes to 20 hours out, and which side to take with a boost. Read before trusting a model gap.\n---\n# Bitcoin on the longer timelines\n\nBuilt by `engine/study_btc_long.py`.\n\n" + "\n".join(T) + "\n")
