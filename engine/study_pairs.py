"""Same-game pairs: which two props from one game hit together more (or less) than their chances multiplied? -> prints tables, data/pairs.json
Uses /tmp/m.pkl from study_strength.py. lift = how often both hit / what multiplying our fair chances says. NBA only."""
import json, itertools, numpy as np, pandas as pd
m = pd.read_pickle("/tmp/m.pkl"); b = pd.read_csv("engine/data/players_2026-27.csv", low_memory=False); tm = next(c for c in ("TEAM_ABBREVIATION", "TEAM", "TEAM_NAME") if c in b); import sys; sys.path.insert(0, "engine"); from study_dk_sleep import norm
b["k"] = b.PLAYER_NAME.map(norm); b["date"] = b.GAME_DATE.astype(str).str[:10]; m = m.merge(b[["k", "date", tm]].drop_duplicates(["k", "date"]).rename(columns={tm: "team"}), on=["k", "date"]); m["po"] = (m.own + .85 * m.gap - .015).clip(.05, .95)
S = {"player_points": "pts", "player_rebounds": "reb", "player_assists": "ast", "player_threes": "3pt", "player_points_rebounds_assists": "pra"}; m["s"] = m.market.map(S); R = []
for (d, g), x in m.groupby(["date", "game"]):
    a = x[["k", "team", "s", "y", "po"]].to_numpy()
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            p, q = (a[i], a[j]) if a[i][2] <= a[j][2] else (a[j], a[i])
            rel = "same player" if p[0] == q[0] else "teammates" if p[1] == q[1] else "opponents"; R.append((d, rel, p[2] + "+" + q[2], p[3], q[3], p[4], q[4]))
r = pd.DataFrame(R, columns="d rel mk y1 y2 p1 p2".split()); r["c"] = (r.y1 - r.p1).astype(float) * (r.y2 - r.p2).astype(float); r["v"] = np.sqrt((r.p1 * (1 - r.p1) * r.p2 * (1 - r.p2)).astype(float)); print(len(r), "pairs")
rng = np.random.default_rng(1)
def rho(t):
    g = t.groupby("d")[["c", "v"]].sum().to_numpy(); i = rng.integers(0, len(g), (800, len(g))); q = g[i, 0].sum(1) / g[i, 1].sum(1); return g[:, 0].sum() / g[:, 1].sum(), np.quantile(q, .05), np.quantile(q, .95)
J = {}
print("| relationship | pairs | correlation | range | two unders at 50% each hit together |\n|---|---:|---:|---|---:|")
for rel in ("opponents", "teammates", "same player"):
    t = r[r.rel == rel]; a = rho(t); print(f"| {rel}, any stats | {len(t):,} | {a[0]:+.3f} | {a[1]:+.3f} to {a[2]:+.3f} | {.25+.25*a[0]:.1%} |"); J[rel] = {"all": round(a[0], 3)}
    for mk, u in t.groupby("mk"):
        if len(u) < 1500: continue
        a = rho(u); 
        if a[1] > 0 or a[2] < 0: print(f"| {rel}, {mk} | {len(u):,} | {a[0]:+.3f} | {a[1]:+.3f} to {a[2]:+.3f} | {.25+.25*a[0]:.1%} |"); J[rel][mk] = round(a[0], 3)
json.dump(J, open("data/pairs.json", "w"))
