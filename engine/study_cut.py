"""DraftKings' cut (how far the two sides' chances add past 100%) by sport and market, from every logged pick and game line.
    python engine/study_cut.py -> data/cut_ref.json (10/30/50/70/90th percentiles, used by the app's Tight lines) and prints whether a low cut paid better"""
import glob, json
import numpy as np, pandas as pd
imp = lambda o: np.where(o > 0, 100 / (o + 100), -o / (-o + 100)); dec = lambda o: np.where(o > 0, 1 + o / 100, 1 - 100 / o)
d = pd.concat([pd.read_csv(f, usecols=["date", "sport", "game", "player", "market", "c_line", "c_over", "c_under", "c_f", "actual", "played"]) for f in glob.glob("data/picks/*.csv.gz")], ignore_index=True)
d = d[d.c_over.notna() & d.c_under.notna() & (d.c_over != 0) & (d.c_under != 0)].copy(); d["cut"] = imp(d.c_over) + imp(d.c_under) - 1; d = d[d.cut.between(0, .2)]
even = lambda a, b: np.abs(imp(a) - imp(b)) <= .08
G = []
for f in glob.glob("data/odds/*/20*/games_*.csv"):
    try: x = pd.read_csv(f, usecols=["snap_et", "home", "away", "book", "market", "name", "point", "price"])
    except Exception: continue
    x = x[x.book == "draftkings"]; x["sport"] = f.split("/")[2]; G.append(x)
g = pd.concat(G, ignore_index=True).dropna(subset=["price"]); g = g[g.market.isin(["h2h", "spreads", "totals"])]; g["d"] = g.snap_et.str[:10]; g = g.sort_values("snap_et")
w = g.groupby(["sport", "market", "d", "home", "away", "snap_et"]).price.agg(["first", "last", "size"]).reset_index(); w = w[w["size"] == 2].drop_duplicates(["sport", "market", "d", "home", "away"], keep="last"); w["cut"] = imp(w["first"]) + imp(w["last"]) - 1; w = w[w.cut.between(0, .2)]
Q = lambda x: [round(float(v), 4) for v in np.quantile(x, [.1, .3, .5, .7, .9])]; out = {}
for (s, m), x in d.groupby(["sport", "market"]):
    if len(x) >= 60: out[f"{s}|{m}"] = Q(x.cut) + [len(x)]
for s, x in d.groupby("sport"): out[f"{s}|prop"] = Q(x.cut) + [len(x)]
for (s, m), x in w.groupby(["sport", "market"]):
    if len(x) >= 40: out[f"{s}|{m}"] = Q(x.cut) + [len(x)]
for m, x in w.groupby("market"): out[f"all|{m}"] = Q(x.cut) + [len(x)]
out["all|prop"] = Q(d.cut) + [len(d)]
json.dump(out, open("data/cut_ref.json", "w"), separators=(",", ":"))
for k, v in out.items(): print(f"{k:42s} normal {v[2]*100:.1f}%  low {v[0]*100:.1f}  high {v[4]*100:.1f}  n {v[5]}")
if __name__ == "__main__":
    rng = np.random.default_rng(5); r = d[d.actual.notna() & (d.played == 1) & (d.actual != d.c_line)].copy(); ov = r.actual > r.c_line; r["ret"] = (np.where(ov, dec(r.c_over), 0) - 1 + np.where(ov, 0, dec(r.c_under)) - 1) / 2; r["pct"] = r.groupby(["sport", "market"]).cut.rank(pct=True); r["ev"] = even(r.c_over, r.c_under)
    fv = np.where(r.c_f.notna(), np.maximum(r.c_f * dec(r.c_over), (1 - r.c_f) * dec(r.c_under)) - 1, np.nan); r["best"] = fv; bo = (r.c_f * dec(r.c_over)) > ((1 - r.c_f) * dec(r.c_under)); r["rb"] = np.where(bo, np.where(ov, dec(r.c_over), 0), np.where(ov, 0, dec(r.c_under))) - 1
    def ci(x, c):
        D = x.date.unique(); z = {k: v.values for k, v in x.groupby("date")[c]}; return np.percentile([np.concatenate([z[k] for k in rng.choice(D, len(D))]).mean() for _ in range(300)], [5, 95]) * 100
    print("\nreturn by how DraftKings' cut compares with normal for that market")
    for nm, x in (("all", r), ("near even both sides", r[r.ev])):
        for a, b in ((0, .1), (.1, .3), (.3, .7), (.7, .9), (.9, 1.01)):
            y = x[(x.pct > a) & (x.pct <= b)]; z = y[y.c_f.notna()]; print(f"  {nm} {a:.0%}-{min(b,1):.0%}: n {len(y)} cut {y.cut.mean()*100:.1f}%  either side {y.ret.mean()*100:+.1f}%  better side promised {z.best.mean()*100:+.1f}% got {z.rb.mean()*100:+.1f}% ({ci(z,'rb').round(1)})")
