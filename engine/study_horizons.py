"""Do boosted crypto contracts hold up on longer time frames (2h, 4h, 20h) and on SOL/XRP/DOGE? -> "Record/Predictions Horizons.md"

Cost = Kalshi mid + half of DK's cut + 2c fee. The cut is a setting because it differs by coin (3-5 pts BTC/ETH, 15-25 pts small coins on 12/28).
Both sides of each contract are scored, so there is no view on direction. Ranges resample whole days.
"""
import os
import numpy as np, pandas as pd
H = "data/predictions/hist"; FEE = 0.02
def roi(x, cut, boost, lo=.45, hi=.60):
    R = []
    for sd in (1, -1):
        c = np.where(sd > 0, x.mid, 1 - x.mid) + cut / 2; w = np.where(sd > 0, x.yes, 1 - x.yes); ok = (c >= lo) & (c < hi)
        R.append(pd.DataFrame(dict(day=x.day[ok], r=np.where(w == 1, ((1 - c - FEE) * (1 + boost)) / (c + FEE), -1.0)[ok])))
    return pd.concat(R)
def rng(d, n=3000):
    g = d.groupby("day").r.agg(["sum", "size"]).values
    if len(g) < 6: return "too few days"
    a = g[np.random.default_rng(0).integers(0, len(g), (n, len(g)))].sum(1); return "{:+.0%} to {:+.0%}".format(*np.percentile(a[:, 0] / a[:, 1], [5, 95]))
def main():
    P = [pd.read_csv(f"{H}/{f}.csv.gz") for f in ("horizons", "alt15") if os.path.exists(f"{H}/{f}.csv.gz")]; D = pd.concat(P, ignore_index=True)
    D["mid"] = (D.bid + D.ask) / 2; D["sp"] = D.ask - D.bid; D["day"] = pd.to_datetime(D.close, unit="s").dt.date
    D = D[(D.sp > 0) & (D.sp <= .06) & D.mid.between(.05, .95)]
    L = ["# Boosted crypto by time frame and coin", "", f"{len(D):,} price checks, {D.day.min()} to {D.day.max()}. 30% boost, side priced 45-60c. Built by `engine/study_horizons.py`.", "",
         "| coin | time left | checks | days | market says (mid 40-60) | happened | 30% boost, prices add to 103 | range | adds to 105 | adds to 115 |", "|---|---|---:|---:|---:|---:|---:|---|---:|---:|"]
    for grp in ("coin", None):
        for (c, l), x in (D.groupby(["coin", "left"]) if grp else [(("BTC+ETH", l), y) for l, y in D[D.coin.isin(["BTC", "ETH"])].groupby("left")]):
            m = x[x.mid.between(.4, .6)]; r = roi(x, .03, .3)
            if len(r) < 20: continue
            L.append(f"| {c} | {l} min | {len(r):,} | {r.day.nunique()} | {m.mid.mean():.1%} | {m.yes.mean():.1%} | {r.r.mean():+.1%} | {rng(r)} | {roi(x,.05,.3).r.mean():+.1%} | {roi(x,.15,.3).r.mean():+.1%} |")
    open("Record/Predictions Horizons.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
if __name__ == "__main__": main()
