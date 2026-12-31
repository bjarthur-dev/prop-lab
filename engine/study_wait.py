"""Wait or place now? Plays out simple rules on every past NBA day, one boost token a day.
    python engine/study_wait.py -> appends to Record/Oddball and Timing Study.md + data/app/timing.json
Each day's pulls in order. A slip = the best K legs on the board (4+ books, our app's blended price). Every rule is graded the same two ways: blended price at the LAST pull (minus the shrink a fresh pick needs), and what really happened over the top 6 legs."""
import json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, "engine"); import study_oddball as O
C = "/tmp/sides.pkl"
def main():
    if os.path.exists(C): s = pd.read_pickle(C)
    else: s = O.sides(O.build()); s.to_pickle(C)
    key = ["date", "k", "market"]; s["h"] = s.mins / 60; s["pp"] = .7 * s.q + .3 * s.qdk - np.where(s.side == "over", .015, 0); s["v"] = s.pp * s.D - 1
    s = s[(s.nx >= 4) & (s.pp >= .4)]; fin = s.sort_values("snap_et").drop_duplicates(key + ["line", "side"], keep="last")[key + ["line", "side", "pp", "snap_et"]].rename(columns={"pp": "pl", "snap_et": "sl"}); s = s.merge(fin, on=key + ["line", "side"]); s["g"] = pd.to_datetime(s.snap_et, utc=True).dt.floor("20min")
    D = {}
    for (dt, g), q in s.groupby(["date", "g"]):
        q = q.sort_values("v", ascending=False).drop_duplicates("k")
        if len(q) < 12: continue
        r = dict(h=float(q.h.median()), hmin=float(q.h.min()))
        for K in (1, 3):
            t = q.head(K); same = t.sl == t.snap_et; pl = np.where(same, t.pp - .012, t.pl); r[f"v{K}"] = float(np.prod(1 + t.v) - 1); r[f"c{K}"] = float(np.prod(pl * t.D) - 1)
        t = q.head(6); r["real"] = float((t.win * t.D - 1).mean()); r["b30"] = float(np.where(t.win == 1, 1.3 * (t.D - 1), -1).mean()); D.setdefault(dt, []).append(r)
    D = {k: sorted(v, key=lambda r: -r["h"]) for k, v in D.items() if len(v) >= 2}; T = [f"\n## Wait or place now: rules played out over {len(D)} days with 2+ pulls\n"]
    for K in (1, 3):
        rows = []
        def run(nm, pick):
            z = [pick(v) for v in D.values()]; a = np.array([r[f"c{K}"] for r in z]); b = np.array([r["real"] for r in z]); rows.append(dict(rule=nm, looked=f"{100*np.mean([r[f'v{K}'] for r in z]):+.1f}%", true_value=f"{100*a.mean():+.1f}%", se=f"{100*a.std()/len(a)**.5:.1f}", hours_before=round(np.mean([r["h"] for r in z]), 1), top6_real=f"{100*b.mean():+.0f}%"))
        run("always the first pull", lambda v: v[0]); run("always the last pull", lambda v: v[-1])
        for th in ((-.02, -.01, -.005, 0, .005, .01) if K == 1 else (-.06, -.045, -.03, -.02, -.01, 0)): run(f"first pull worth {100*th:+.1f}% or more, else the last", lambda v, th=th: next((r for r in v if r[f"v{K}"] >= th), v[-1]))
        run("perfect hindsight (not possible)", lambda v: max(v, key=lambda r: r[f"c{K}"])); T.append(f"\n### Best {K}-leg slip\n\n" + pd.DataFrame(rows).to_markdown(index=False) + "\n")
    e = s[(s.v >= -.02)].sort_values("snap_et").drop_duplicates(key + ["side"], keep="first"); l = s.sort_values("snap_et").drop_duplicates(key + ["side"], keep="last")[key + ["side", "line", "D", "h"]].rename(columns={"line": "l2", "D": "D2", "h": "h2"}); e = e.merge(l, on=key + ["side"]); e = e[e.h - e.h2 >= 1.5]; R = []
    for a, b in ((-.02, -.01), (-.01, 0), (0, .01), (.01, .5)): q = e[(e.v > a) & (e.v <= b)]; z = q[q.line == q.l2]; R.append(dict(leg_worth=f"{100*a:+.0f} to {100*b:+.0f}%", n=len(q), line_changed=f"{100*(q.line!=q.l2).mean():.0f}%", price_worse=f"{100*(z.D2<z.D).mean():.0f}%", price_better=f"{100*(z.D2>z.D).mean():.0f}%", value_lost=f"{100*(z.pp*(z.D2-z.D)).mean():+.1f}%"))
    T.append("\n### What happens to one good leg if you wait 1.5+ hours\n\n" + pd.DataFrame(R).to_markdown(index=False) + "\n"); A = [r for v in D.values() for r in v]
    json.dump({f"v{K}": {n: [round(float(np.quantile([r[f"v{K}"] for r in A if a <= r["h"] < b], x)), 4) for x in (.25, .5, .75, .9)] for n, a, b in (("0", 0, 2), ("2", 2, 5), ("5", 5, 8), ("8", 8, 30))} for K in (1, 3)}, open("data/app/timing.json", "w")); txt = "".join(T); f = "Record/Oddball and Timing Study.md"; o = open(f).read().split("\n## Wait or place now: rules")[0]; open(f, "w").write(o + txt); print(txt); print(open("data/app/timing.json").read())
if __name__ == "__main__": main()
