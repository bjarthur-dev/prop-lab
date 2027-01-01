"""Stress test of the one no-boost Bitcoin rule that survived: buy the side priced 80 to 90% with 1 to 4.5 hours left. Real asking prices, every month, nearby ranges, one trade a day, and Ethereum.
    python engine/study_favorites_btc.py"""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_noboost as N
H = "data/predictions/hist"; fee = lambda m: np.ceil(700 * m * (1 - m)) / 1e4
def sides(k):
    k = k.copy(); k["left"] = (k.close - k.t) / 60; k = k[(k.bid > 0) & (k.ask < 1) & (k.ask > k.bid)]; m = (k.ask + k.bid) / 2
    S = pd.concat([k.assign(a=k.ask, w=k.yes, s="Above", mid=m), k.assign(a=1 - k.bid, w=1 - k.yes, s="Below", mid=1 - m)], ignore_index=True); S["day"] = pd.to_datetime(S.t, unit="s").dt.date; S["sp"] = S.ask - S.bid
    S["kr"] = np.where(S.w == 1, 1 / (S.a + fee(S.a)) - 1, -1)
    for c in (3, 4, 6): S[f"d{c}"] = np.where(S.w == 1, 1 / (S.mid + c / 200 + .02) - 1, -1)
    return S
def show(n, x):
    f = lambda c: "%+5.1f (%+.1f to %+.1f)" % tuple(100 * v for v in N.rng(x[c], x.day)); print(f"{n:30s} n={len(x):6d} days={x.day.nunique():3d} won={x.w.mean():.3f} mid={x.mid.mean():.3f} | Kalshi {f('kr')} | DK103 {f('d3')} | DK104 {f('d4')} | DK106 {f('d6')}", flush=True)
if __name__ == "__main__":
    S = sides(pd.read_csv(f"{H}/deep_kalshi.csv.gz")); D = sorted(S.day.unique()); cut = D[int(len(D) * .6)]; Q = S[S.left.between(55, 270) & (S.sp <= .06)]; print("usual spread", Q.groupby(pd.cut(Q.mid, [.5, .6, .7, .8, .9, .97]), observed=True).sp.mean().round(3).to_dict())
    for lo, hi in ((.5, .6), (.6, .7), (.7, .8), (.75, .85), (.8, .9), (.82, .92), (.85, .95), (.9, .97)): show(f"1-4.5h {lo}-{hi}", Q[Q.mid.between(lo, hi)])
    B = Q[Q.mid.between(.8, .9)]
    for s in ("Above", "Below"): show("80-90 " + s, B[B.s == s])
    for m, x in B.groupby(pd.to_datetime(B.t, unit="s").dt.strftime("%m")): show("80-90 month " + m, x)
    show("early days", B[B.day < cut]); show("later days", B[B.day >= cut])
    for a, b in ((55, 95), (95, 155), (155, 215), (215, 275)): show(f"80-90, {a}-{b} min left", B[B.left.between(a, b)])
    W = S[(S.sp <= .06) & S.mid.between(.8, .9)]
    for a, b in ((270, 480), (480, 720), (720, 1201)): show(f"80-90, {a}-{b} min left", W[W.left.between(a, b)])
    show("one a day, earliest", B.sort_values("left", ascending=False).drop_duplicates("day")); show("one a day, latest", B.sort_values("left").drop_duplicates("day"))
    for c in ("KXBTCD", "KXETHD"):
        m = pd.read_csv(f"{H}/{c}_markets.csv.gz"); q = pd.read_csv(f"{H}/{c}_quotes.csv.gz").merge(m[["ticker", "close", "yes"]], on="ticker"); E = sides(q); E = E[E.sp <= .06]; print(c, "minutes left", E.left.min(), E.left.max())
        for lo, hi in ((.55, .7), (.7, .8), (.8, .9), (.9, .97)): show(f"{c} 30-60 min {lo}-{hi}", E[E.left.between(30, 60) & E.mid.between(lo, hi)])
