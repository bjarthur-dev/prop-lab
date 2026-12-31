"""Retrain the numbers the app runs on and keep the new ones only if they win on days they never saw.
    python engine/train.py  -> Record/Training Report.md + data/app/train.json. Changes no live numbers itself: a "switch" verdict is a flag to act on.
Rule: fit on the first two thirds of days, score on the last third. New beats current only if the whole 95% range of the improvement (whole days resampled) is above zero."""
import json, os, sys, time; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
from scipy.optimize import minimize
rng = np.random.default_rng(11); lg = lambda p: np.log(np.clip(p, .01, .99) / (1 - np.clip(p, .01, .99))); sg = lambda x: 1 / (1 + np.exp(-x))
ll = lambda p, y: -(y * np.log(np.clip(p, .01, .99)) + (1 - y) * np.log(1 - np.clip(p, .01, .99)))
def better(day, a, b, y):   # how much b improves on a in log loss x1000, with its day-resampled 95% range
    g = pd.DataFrame(dict(d=np.asarray(day), x=np.asarray(ll(a, y) - ll(b, y)))).groupby("d").x.agg(["sum", "size"]).to_numpy(float); i = rng.integers(0, len(g), (4000, len(g))); s = g[i].sum(1); q = s[:, 0] / s[:, 1]
    return g[:, 0].sum() / g[:, 1].sum() * 1e3, *(np.quantile(q, [.025, .975]) * 1e3)
def logit_fit(X, y): X = np.column_stack([np.ones(len(X)), X]); return minimize(lambda w: ll(sg(X @ w), y).mean() + 1e-4 * (w[1:] ** 2).sum(), np.r_[0, 1, np.zeros(X.shape[1] - 2)]).x
def use(w, X): return sg(np.column_stack([np.ones(len(X)), X]) @ w)
def table(te, day, y, base, C):
    out = []
    for n, p in C.items(): a, lo, hi = better(te[day], C[base], p, te[y]); out.append(dict(name=n, n=len(te), loss=float(ll(p, te[y]).mean()), d=a, lo=lo, hi=hi, verdict="in use" if n == base else "better" if lo > 0 else "worse" if hi < 0 else "no clear difference"))
    return out
def calib(p, y, bins): c = pd.cut(p, bins); return [dict(lo=float(i.left), hi=float(i.right), n=int(len(g)), said=float(g.p.mean()), hit=float(g.y.mean())) for i, g in pd.DataFrame(dict(p=np.asarray(p), y=np.asarray(y))).groupby(np.asarray(c), observed=True) if len(g) >= 40]
def props():
    import study_strength as S, study_dk_sleep as Z; from app_board import trust, HAIR
    m = S.rows(); b = pd.concat([pd.read_csv(f"engine/data/players_{y}.csv", low_memory=False) for y in ("2026-27",)]); b = b[pd.to_numeric(b.MIN, errors="coerce").fillna(0) > 0].copy(); b["PRA"] = b.PTS + b.REB + b.AST; b["PR"] = b.PTS + b.REB; b["PA"] = b.PTS + b.AST; b["RA"] = b.REB + b.AST; b["k"] = b.PLAYER_NAME.map(Z.norm); b["date"] = b.GAME_DATE.astype(str).str[:10]; G = {k: g for k, g in b.sort_values("date").groupby("k")}; L = []
    for r in m.itertuples():
        g = G[r.k]; v = g[Z.STAT[r.market]].to_numpy(float)[:np.searchsorted(g.date.values, r.date)]; sd = max(v.std(), .8) if len(v) else 1; L.append((np.clip((v[-1] - r.line) / sd, -3, 3), np.clip((np.median(v) - r.line) / sd, -2, 2)) if len(v) >= 8 else (0, 0))
    m[["last", "med"]] = L; m["tr"] = [trust(n, a, k) for n, a, k in zip(m.n, m.agree, m.market)]; m["app"] = m.own + m.tr * m.gap - HAIR;  D = sorted(m.date.unique()); cut = D[len(D) * 2 // 3]; tr, te = m[m.date < cut], m[m.date >= cut]
    t = float(np.clip((tr.gap * (tr.y - tr.own)).sum() / (tr.gap ** 2).sum(), 0, 1)); f = lambda d, c: np.column_stack([lg(d.app), *[d[x] for x in c]])
    C = {"App's fair chance (in use)": te.app, "Same, without the 1.5 point cut on overs": te.app + HAIR, "DraftKings' own price": te.own, "Average of the other books": te.fo, f"One flat trust, refit ({t:.0%}), with the cut": te.own + t * te.gap - HAIR, "App's chance, recalibrated": use(logit_fit(f(tr, []), tr.y), f(te, [])), "App's chance + last game + season median": use(logit_fit(f(tr, ["last", "med"]), tr.y), f(te, ["last", "med"]))}
    return dict(title="NBA props: chance the over hits", fit=f"{tr.date.min()} to {tr.date.max()}", test=f"{te.date.min()} to {te.date.max()}", rows=table(te, "date", "y", next(iter(C)), C), calib=calib(te.app, te.y, [0, .4, .45, .5, .55, .6, 1]))
def btc():
    import study_btc_long as B
    d = B.load().sort_values("t"); d = d[d.left >= 25]; mix = np.array([.2, .3, .25, .4]); ix = np.digitize(d.left, [90, 150, 480]); d["ix"] = ix; d["app"] = d.mid + mix[ix] * (d.our - d.mid); D = sorted(d.day.unique()); cut = D[len(D) * 2 // 3]; tr, te = d[d.day < cut], d[d.day >= cut]
    w = np.array([np.clip(((g.our - g.mid) * (g.yes - g.mid)).sum() / ((g.our - g.mid) ** 2).sum(), 0, 1) if len(g := tr[tr.ix == i]) > 100 else mix[i] for i in range(4)]); f = lambda x: lg(x.app).to_numpy()[:, None]
    C = {"Market moved toward our model (in use)": te.app, "The market alone": te.mid, "Our model alone": te.our, "Mix refit on earlier days (" + "/".join(f"{x:.0%}" for x in w) + ")": te.mid + w[te.ix] * (te.our - te.mid), "In use, recalibrated": use(logit_fit(f(tr), tr.yes), f(te))}
    return dict(title="Bitcoin: chance it finishes above the target", fit=f"{tr.day.min()} to {tr.day.max()}", test=f"{te.day.min()} to {te.day.max()}", rows=table(te, "day", "yes", next(iter(C)), C), calib=calib(te.app, te.yes, [0, .2, .35, .5, .65, .8, 1]))
def main():
    R = []
    for f in (props, btc):
        try: R.append(f())
        except Exception as e: print("skipped", f.__name__, repr(e)[:200]); R.append(dict(title=f.__name__, error=repr(e)[:160], rows=[]))
    sw = [r["name"] for q in R for r in q["rows"] if r["verdict"] == "better"]; J = dict(at=int(time.time()), models=R, switch=sw); json.dump(J, open("data/app/train.json", "w"), separators=(",", ":"), default=float); O = ["---\ndescription: Do retrained models beat the ones in use, on days they never saw? Rebuilt weekly.\n---\n# Training report\n", f"`python engine/train.py`, {time.strftime('%Y-%m-%d')}. Fit on the first two thirds of days, scored on the last third. Positive = better than what the app uses. A change needs its whole range above zero.\n"]
    for q in R:
        O.append(f"## {q['title']}\n\n" + (q.get("error") or f"Fit {q['fit']}, scored {q['test']}.") + "\n\n| version | checked | score (lower is better) | against the one in use | 95% range | verdict |\n|---|---:|---:|---:|---|---|"); O += [f"| {r['name']} | {r['n']:,} | {r['loss']:.4f} | {r['d']:+.2f} | {r['lo']:+.2f} to {r['hi']:+.2f} | {r['verdict']} |" for r in q["rows"]]
        if q.get("calib"): O.append("\nWhen the app said... it happened:\n\n| said | happened | checks |\n|---:|---:|---:|\n" + "\n".join(f"| {c['said']:.1%} | {c['hit']:.1%} | {c['n']:,} |" for c in q["calib"]) + "\n")
    O.append("**Result:** " + ("a retrained version did better: " + "; ".join(sw) if sw else "nothing retrained beat what the app uses, so nothing changed.") + "\n"); open("Record/Training Report.md", "w").write("\n".join(O)); print("\n".join(O))
if __name__ == "__main__": main()
