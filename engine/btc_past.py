"""How often Bitcoin really closed above a target, three years of candles, grouped by what our model would have said. For the app's "past" check.
    python engine/btc_past.py -> data/predictions/btc_past.json  {minutes left: [[we said, it happened, checks], ...]}, plus moves = share of windows that ended up"""
import json, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_btc_model as M
from scipy.stats import t as T
J = json.load(open("data/predictions/btc_model.json")); X = M.base("BTC"); s = np.array(J["season"]); O = {}; U = {}
for left in (30, 60, 120, 180, 240, 480, 1200):
    h = 15 if left <= 30 else 60 if left <= 150 else 240 if left <= 600 else 1440; P = J["h"][str(h)]["P"]; n = left // 5; z = X.assign(y=X.lp.shift(-n) - X.lp)[(X["T"] % 1800 == 0)].dropna(); nu = 2.2 + np.exp(P[6]); sc = np.sqrt(M.var(P, z, s, h) * n * (nu - 2) / nu); u = (z.y / sc).to_numpy(); R = []
    for p in np.arange(.05, .96, .05): k = -T.ppf(p, nu); R.append([round(float(p), 2), round(float((u > k).mean()), 4), len(u)])
    O[left] = R; U[left] = round(float((z.y > 0).mean()), 4); late = z["T"].to_numpy() >= pd.Timestamp("2026-09-01", tz="UTC").timestamp(); print(left, len(u), "up", U[left], [(a, b) for a, b, _ in R][::3], "since Sept", round(float((u[late] > -T.ppf(.75, nu)).mean()), 3), late.sum())
json.dump(dict(a=str(pd.to_datetime(X["T"].min(), unit="s").date()), z=str(pd.to_datetime(X["T"].max(), unit="s").date()), p=O, up=U), open("data/predictions/btc_past.json", "w"), separators=(",", ":"))
