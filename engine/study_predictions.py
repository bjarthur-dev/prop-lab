"""Can anything beat crypto prediction prices? Backtest on settled Kalshi contracts (same 60-second settlement as DraftKings).

    python engine/study_predictions.py      -> "Record/Predictions Study.md"

Rules fixed 12/28 BEFORE looking at results:
  * One observation per contract at a fixed time left (15-min: 10 and 5 min; hourly: 45, 30 and 15 min, strike nearest 50%).
  * What we would pay on DraftKings = Kalshi mid + 2c (half of DK's usual 4-point cut) + 2c fee. Never the mid itself.
  * Every idea is scored on the first half of the days (look) and the second half (check). An idea needs profit in BOTH and a
    90% range above zero in the check half, resampling whole days. One lucky half is not an edge.
  * Ideas: buy favorites, buy long shots, follow the last 5 minutes, fade the last 5 minutes, always up, always down,
    and our own volatility model whenever it disagrees with the price by 5+ points.
"""
import math, os
import numpy as np, pandas as pd
H = "data/predictions/hist"; CUT, FEE = 0.02, 0.02
SQ2 = math.sqrt(2)
Phi = np.vectorize(lambda z: 0.5 * (1 + math.erf(z / SQ2)))

def load(series, asset, lefts):
    m = pd.read_csv(f"{H}/{series}_markets.csv.gz"); q = pd.read_csv(f"{H}/{series}_quotes.csv.gz").merge(m[["ticker", "day", "close", "strike", "yes"]], on="ticker")
    q["left"] = (q.close - q.t) // 60; q = q[q.left.isin(lefts) & q.bid.notna() & q.ask.notna()]
    q = q[(q.ask > q.bid) & (q.ask - q.bid <= 0.06)].copy(); q["mid"] = (q.bid + q.ask) / 2
    if series.endswith("D"): q = q.assign(d=(q.mid - .5).abs()).sort_values("d").drop_duplicates(["close", "left"])
    s = pd.read_csv(f"{H}/spot_{asset}.csv.gz").sort_values("t"); s["T"] = s.t + 60       # candle close is known at T
    lr = np.log(s.close).diff(); s["v"] = (lr ** 2).ewm(halflife=120).mean(); s["mom"] = np.log(s.close).diff(5)
    q = q.merge(s[["T", "close", "v", "mom"]].rename(columns={"T": "t", "close": "spot"}), on="t")
    sec = q.left * 60; q["model"] = Phi(np.log(q.spot / q.strike) / np.sqrt(q.v * (sec - 40) / 60)); q["series"] = series; q["asset"] = asset
    return q[(q.mid > 0.02) & (q.mid < 0.98)]

def roi(x, side, boost=0.0):
    """side: +1 buy yes, -1 buy no. Returns profit per $1 risked at DK-like cost."""
    c = np.where(side > 0, x.mid, 1 - x.mid) + CUT; cost = c + FEE; win = np.where(side > 0, x.yes, 1 - x.yes)
    ok = cost < 0.99; return pd.Series(np.where(win == 1, ((1 - c - FEE) * (1 + boost)) / cost, -1.0), x.index)[ok]

def rng(r, day, n=4000):
    g = pd.DataFrame(dict(r=r, d=day.loc[r.index])).groupby("d").r.agg(["sum", "size"]).values
    if len(g) < 6: return np.nan, np.nan
    i = np.random.default_rng(0).integers(0, len(g), (n, len(g))); a = g[i].sum(1); return tuple(np.percentile(a[:, 0] / a[:, 1], [5, 95]))

def main():
    D = pd.concat([load("KXBTC15M", "BTC", [10, 5]), load("KXETH15M", "ETH", [10, 5]), load("KXBTCD", "BTC", [45, 30, 15]), load("KXETHD", "ETH", [45, 30, 15])], ignore_index=True)
    D["grp"] = np.where(D.series.str.endswith("15M"), "15-min", "hourly"); days = sorted(D.day.unique()); half = days[len(days) // 2]
    L = ["# Predictions study (crypto)", "", f"{D.ticker.nunique():,} settled contracts, {len(D):,} price checks, {days[0]} to {days[-1]}. Built by `engine/study_predictions.py`; rules were fixed before running.", "",
         "## Is the market price right?", "", "| price | checks | market says | actually happened | gap |", "|---|---:|---:|---:|---:|"]
    for a, b in [(0.02, .1), (.1, .2), (.2, .3), (.3, .4), (.4, .5), (.5, .6), (.6, .7), (.7, .8), (.8, .9), (.9, .98)]:
        x = D[(D.mid >= a) & (D.mid < b)]
        if len(x): L.append(f"| {100*a:.0f}-{100*b:.0f}% | {len(x):,} | {x.mid.mean():.1%} | {x.yes.mean():.1%} | {100*(x.yes.mean()-x.mid.mean()):+.1f} |")
    br = lambda p: ((p - D.yes) ** 2).mean()
    L += ["", f"Forecast error (Brier, lower is better): market {br(D.mid):.4f}, our volatility model {br(D.model.clip(.01,.99)):.4f}, 50/50 blend {br((D.mid+D.model.clip(.01,.99))/2):.4f}.", "",
          "## Ideas without a boost, at DraftKings-like cost", "", "| idea | group | bets | first half | second half | second-half 90% range | verdict |", "|---|---|---:|---:|---:|---|---|"]
    I = {"buy the favorite (70%+)": lambda x: np.where(x.mid >= .7, 1, np.where(x.mid <= .3, -1, 0)), "buy the long shot (30% or less)": lambda x: np.where(x.mid <= .3, 1, np.where(x.mid >= .7, -1, 0)),
         "follow the last 5 minutes": lambda x: np.sign(x.mom), "fade the last 5 minutes": lambda x: -np.sign(x.mom), "always up": lambda x: np.ones(len(x)), "always down": lambda x: -np.ones(len(x)),
         "our model disagrees by 5+": lambda x: np.where(x.model - x.mid >= .05, 1, np.where(x.mid - x.model >= .05, -1, 0)), "our model disagrees by 10+": lambda x: np.where(x.model - x.mid >= .10, 1, np.where(x.mid - x.model >= .10, -1, 0))}
    win = []
    for nm, f in I.items():
        for g in ("15-min", "hourly"):
            x = D[D.grp == g]; s = pd.Series(f(x), x.index); x = x[s != 0]; r = roi(x, s[s != 0])
            a, b = r[x.day.loc[r.index] < half], r[x.day.loc[r.index] >= half]; lo, hi = rng(b, x.day); good = a.mean() > 0 and b.mean() > 0 and lo > 0
            if good: win.append(nm + " " + g)
            L.append(f"| {nm} | {g} | {len(r):,} | {a.mean():+.1%} | {b.mean():+.1%} | {lo:+.0%} to {hi:+.0%} | {'**passes**' if good else 'no'} |")
    L += ["", f"**Ideas that pass: {', '.join(win) or 'none'}.**", "", "## With a profit boost (both sides of every contract, so no view on direction)", "", "| side priced | group | bets | 25% boost | 30% boost | 50% boost | 30% boost range |", "|---|---|---:|---:|---:|---:|---|"]
    for a, b in [(.05, .2), (.2, .3), (.25, .45), (.45, .55), (.55, .75), (.75, .95)]:
        for g in ("15-min", "hourly"):
            R = {k: [] for k in (.25, .3, .5)}
            for sd in (1, -1):
                x = D[D.grp == g]; c = np.where(sd > 0, x.mid, 1 - x.mid) + CUT; x = x[(c >= a) & (c < b)]
                for k in R: R[k].append(roi(x, np.full(len(x), sd), k))
            R = {k: pd.concat(v) for k, v in R.items()}; lo, hi = rng(R[.3].reset_index(drop=True), D.day.loc[R[.3].index].reset_index(drop=True))
            L.append(f"| {100*a:.0f}-{100*b:.0f}c | {g} | {len(R[.3]):,} | {R[.25].mean():+.1%} | {R[.3].mean():+.1%} | {R[.5].mean():+.1%} | {lo:+.0%} to {hi:+.0%} |")
    L += ["", "Checks at 10 and 5 minutes on one contract overlap, and all of it is one five-week stretch of the market."]
    open("Record/Predictions Study.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
if __name__ == "__main__": main()
