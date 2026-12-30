"""Which price zone is best with a 40% boost, at totals of 102 vs 104, by coin? -> "Record/Predictions Price Zones.md" (12/30)"""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_predictions as S
P = []
for a in ("BTC", "ETH"):
    for se, lf in ((f"KX{a}15M", [10, 5]), (f"KX{a}D", [45, 30, 15])):
        m = pd.read_csv(f"{S.H}/{se}_markets.csv.gz"); q = pd.read_csv(f"{S.H}/{se}_quotes.csv.gz").merge(m[["ticker", "day", "close", "yes"]], on="ticker"); q["left"] = (q.close - q.t) // 60; q = q[q.left.isin(lf) & (q.ask > q.bid) & (q.ask - q.bid <= .06)]; P.append(pd.DataFrame(dict(coin=a, day=q.day, mid=(q.bid + q.ask) / 2, yes=q.yes)))
z = pd.read_csv(f"{S.H}/alt15.csv.gz"); z = z[(z.ask > z.bid) & (z.ask - z.bid <= .06)]; P.append(pd.DataFrame(dict(coin=z.coin, day=pd.to_datetime(z.close, unit="s").dt.strftime("%Y-%m-%d"), mid=(z.bid + z.ask) / 2, yes=z.yes)))
D = pd.concat(P, ignore_index=True); D = pd.concat([D.assign(f=D.mid, w=D.yes), D.assign(f=1 - D.mid, w=1 - D.yes)], ignore_index=True)
def go(x, tot, b=.4):   # buyer pays fair share of the total + 2c fee
    c = x.f * tot; return pd.Series(np.where(x.w == 1, (1 - c - .02) * (1 + b) / (c + .02), -1.0), x.index)
def line(x, tot): r = go(x, tot).reset_index(drop=True); lo, hi = S.rng(r, x.day.reset_index(drop=True)); return f"{r.mean():+.1%} ({lo:+.0%} to {hi:+.0%})"
days = sorted(D.day.unique()); h = days[len(days) // 2]; Z = [(.12, .18), (.18, .23), (.23, .30), (.30, .40), (.40, .45), (.45, .51), (.51, .60)]
L = ["# Price zones with a 40% boost", "", f"{len(D)//2:,} price checks, {days[0]} to {days[-1]}, 2c fee, all contracts (not only the strike nearest 50). Built by `engine/study_price_zone.py`.", "", "| side priced | checks | fair | won | total 102 | total 104 | first half (104) | second half (104) |", "|---|---:|---:|---:|---|---|---:|---:|"]
B = D[D.coin.isin(["BTC", "ETH"])]
for a, b in Z:
    x = B[(B.f * 1.03 >= a) & (B.f * 1.03 < b)]; L.append(f"| {a:.0%}-{b:.0%} | {len(x):,} | {x.f.mean():.1%} | {x.w.mean():.1%} | {line(x,1.02)} | {line(x,1.04)} | {go(x[x.day<h],1.04).mean():+.1%} | {go(x[x.day>=h],1.04).mean():+.1%} |")
L += ["", "| coin | checks 45-51% | total 102 | total 104 | total 110 | 18-23% at 104 |", "|---|---:|---|---|---:|---|"]
for c in ("BTC", "ETH", "SOL", "XRP", "DOGE"):
    x = D[(D.coin == c) & (D.f * 1.03).between(.45, .51)]; y = D[(D.coin == c) & (D.f * 1.03).between(.18, .23)]; L.append(f"| {c} | {len(x):,} | {line(x,1.02)} | {line(x,1.04)} | {go(x,1.10).mean():+.1%} | {line(y,1.04)} |")
open("Record/Predictions Price Zones.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
