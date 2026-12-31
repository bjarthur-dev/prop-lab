"""Do the lab's gates work? Plants a real edge, then breaks it. python engine/lab_selftest.py"""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, lab
def world(days, edge, flip=None, seed=1, n=250):
    r = np.random.default_rng(seed); D = pd.date_range("2026-01-01", periods=days).strftime("%Y-%m-%d"); f = r.uniform(.35, .65, (days, n)); x = r.normal(0, .5, (days, n)); e = np.array([edge if flip is None or i < flip else -edge for i in range(days)])[:, None]
    y = (r.random((days, n)) < lab.sg(lab.lg(f) + e * x)).astype(float); return pd.DataFrame(dict(day=np.repeat(D, n), f=f.ravel(), dpj=x.ravel(), y=y.ravel(), mk="points", off=lab.lg(f).ravel()))
def run(full, days):
    S, L, o = {}, {}, []
    for k in days: d = full[full.day.isin(sorted(full.day.unique())[:k])].reset_index(drop=True); lab.print = lambda *a, **b: None; lab.grade("t", "t", d, {"x": (["proj"], 400.)}, d.f.values, S, L, f"day{k}"); o.append((k, S["t"]["x"]["stage"], "t" in L))
    return o
def main():
    a = run(world(110, .5), range(40, 111, 5)); b = run(world(110, 0, seed=3), range(40, 111, 5)); c = run(world(140, .5, flip=80), range(40, 141, 5)); ok = [any(s == "live" for _, s, _ in a), not any(l for _, _, l in b), any(s == "live" for _, s, _ in c) and c[-1][1] != "live" and not c[-1][2]]
    print("a real edge gets in:", ok[0], "| nothing gets in without one:", ok[1], "| a broken one is switched off:", ok[2]); return all(ok)
if __name__ == "__main__": sys.exit(0 if main() else 1)
