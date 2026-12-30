"""Does the OPENING price help once you know the CURRENT price? (12/30) -> "Record/Predictions Opening Test.md"
Rules set before running: 15-min and hourly Kalshi contracts, first quote = open, then checks later. 90% ranges resample whole days.
 1. Is the open itself fair?  2. If price rose/fell 10+ points since the open, does it keep going, come back, or neither?
 3. Buy at open vs later at the same 45-55c price, with DK-like cost and a 40% boost."""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_predictions as S
def rows(se):
    m = pd.read_csv(f"{S.H}/{se}_markets.csv.gz"); q = pd.read_csv(f"{S.H}/{se}_quotes.csv.gz").merge(m[["ticker", "day", "close", "yes"]], on="ticker"); q = q[q.bid.notna() & q.ask.notna() & (q.ask > q.bid) & (q.ask - q.bid <= .06)].copy()
    q["mid"] = (q.bid + q.ask) / 2; q["left"] = (q.close - q.t) // 60; o = q.sort_values("t").drop_duplicates("ticker"); q = q.merge(o[["ticker", "mid", "left"]].rename(columns={"mid": "open", "left": "oleft"}), on="ticker"); q["grp"] = "15-min" if se.endswith("15M") else "hourly"; return q
D = pd.concat([rows(s) for s in ("KXBTC15M", "KXETH15M", "KXBTCD", "KXETHD")], ignore_index=True); D = D[((D.grp == "15-min") & (D.oleft >= 13)) | ((D.grp == "hourly") & (D.oleft >= 55))]
def band(v, day): return S.rng(pd.Series(np.asarray(v, float)), pd.Series(np.asarray(day)))
L = ["# Does the opening price help?", "", f"{D.ticker.nunique():,} settled contracts, {D.day.min()} to {D.day.max()}. Built by `engine/study_opening.py`.", "", "## After a big move since the open", "", "| type | time left | move since open | checks | price now | happened | gap | 90% range |", "|---|---|---|---:|---:|---:|---:|---|"]
for g, lf in (("15-min", 10), ("15-min", 5), ("hourly", 45), ("hourly", 30), ("hourly", 15)):
    x = D[(D.grp == g) & (D.left == lf) & D.mid.between(.05, .95)]; mv = x.mid - x.open
    for nm, k, sg in (("up 10+", mv >= .10, 1), ("down 10+", mv <= -.10, 1), ("little change", mv.abs() < .05, 1)):
        y = x[k]; e = y.yes - y.mid; lo, hi = band(e, y.day); L.append(f"| {g} | {lf} min | {nm} | {len(y):,} | {y.mid.mean():.1%} | {y.yes.mean():.1%} | {100*e.mean():+.1f} | {100*lo:+.1f} to {100*hi:+.1f} |")
x = D[D.left.isin([10, 30]) & D.mid.between(.05, .95)]; A = np.column_stack([np.ones(len(x)), x.mid, x.open]); b = np.linalg.lstsq(A, x.yes, rcond=None)[0]
dy = x.day.values; u = np.unique(dy); rg = np.random.default_rng(0); ix = {d: np.where(dy == d)[0] for d in u}; B = []
for _ in range(400): i = np.concatenate([ix[d] for d in rg.choice(u, len(u))]); B.append(np.linalg.lstsq(A[i], x.yes.values[i], rcond=None)[0][2])
L += ["", f"Best mix to forecast the result: weight on the price NOW {b[1]:.2f}, weight on the OPENING price {b[2]:+.2f} (90% range {np.percentile(B,5):+.2f} to {np.percentile(B,95):+.2f}). Zero means the open adds nothing.", "", "## Buying at the open or later (side priced 45-55c, 40% boost, no view on direction)", "", "| type | when | trades | return | 90% range |", "|---|---|---:|---:|---|"]
for g, ls in (("15-min", (14, 12, 10, 7, 5, 3)), ("hourly", (58, 50, 40, 30, 20, 10))):
    for lf in ls:
        y = D[(D.grp == g) & (D.left == lf) & D.mid.between(.43, .57)].reset_index(drop=True); r = pd.concat([S.roi(y, np.full(len(y), z), .4) for z in (1, -1)]); dd = pd.concat([y.day, y.day]).reset_index(drop=True); lo, hi = S.rng(r.reset_index(drop=True), dd); L.append(f"| {g} | {lf} min left | {len(r):,} | {r.mean():+.1%} | {lo:+.0%} to {hi:+.0%} |")
z = D[(D.grp == "hourly") & D.left.between(5, 58)].sort_values(["ticker", "t"]); z["d1"] = z.groupby("ticker").mid.diff().abs(); L += ["", "Typical one-minute move of a near-50/50 hourly contract: " + ", ".join(f"{a} min left {100*z[(z.left==a)&z.mid.between(.35,.65)].d1.mean():.1f} pts" for a in (50, 30, 15, 6)) + "."]
open("Record/Predictions Opening Test.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
