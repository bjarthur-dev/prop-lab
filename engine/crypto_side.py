"""Which side of a DraftKings Bitcoin/Ethereum contract is priced better RIGHT NOW? Uses only numbers on the screenshot plus Kalshi's latest ladder.

    python engine/crypto_side.py --coin BTC --spot 48415.10 --target 48400 --left 2:14:50 --yes 53 --no 49 --boost 0.40
    python engine/crypto_side.py --validate       # how close is the method to real prices?

Swing size (sigma per square-root hour) is read from Kalshi strikes on data/predictions/board.txt, then applied to DK's own live price, target and clock.
The first --validate run (12/30) sets NOISE: a gap smaller than that is not a real lean.
"""
import argparse, re, sys
sys.path.insert(0, "engine")
import numpy as np, pandas as pd
from scipy.stats import norm
from predictions_boost import price
NOISE = lambda h: 3.5 if h >= .75 else 5.0   # points; 90% of checks were within 3.2 at 50 min left, 4.3-5.8 at 20-30 min
def sigma(coin, board="data/predictions/board.txt"):
    T = open(board).read(); now = pd.Timestamp(re.search(r"as of (.+) UTC", T).group(1), tz="UTC"); spot = float(re.search(rf"^{coin} spot ([\d.]+)", T, re.M).group(1)); sec = T.split(f"KX{coin}D:")[1].split("\nKX")[0]; S = []
    for t, k, b, a in re.findall(r"(\S+Z) above ([\d.]+): (\d+)/(\d+)", sec):
        h = (pd.Timestamp(t) - now).total_seconds() / 3600; m = (int(a) + int(b)) / 200; z = norm.ppf(m); x = np.log(spot / float(k))
        if h > .75 and .1 <= m <= .9 and abs(z) > .35 and x / z > 0: S.append(x / z / np.sqrt(h))
    return (float(np.median(S)) if S else None), spot, now, len(S)
def fair(spot, target, hrs, s): return float(norm.cdf(np.log(spot / target) / (s * np.sqrt(max(hrs - 40 / 3600, 1e-4)))))
def validate():
    import study_predictions as S
    for a in ("BTC", "ETH"):
        m = pd.read_csv(f"{S.H}/KX{a}D_markets.csv.gz"); q = pd.read_csv(f"{S.H}/KX{a}D_quotes.csv.gz").merge(m[["ticker", "close", "strike", "yes"]], on="ticker"); q = q[(q.ask > q.bid) & (q.ask - q.bid <= .03)].copy(); q["mid"] = (q.bid + q.ask) / 2; q["left"] = (q.close - q.t) // 60
        s = pd.read_csv(f"{S.H}/spot_{a}.csv.gz"); s["t"] = s.t + 60; q = q.merge(s[["t", "close"]].rename(columns={"close": "spot"}), on="t")
        for lf in (50, 30, 20):
            x = q[q.left == lf].copy(); x["z"] = norm.ppf(x.mid.clip(.02, .98)); x["r"] = np.log(x.spot / x.strike) / x.z; w = x[x.mid.between(.1, .9) & (x.z.abs() > .35) & (x.r > 0)].groupby("close").r.median().rename("sg"); y = x[x.mid.between(.35, .65)].merge(w, on="close"); y = y[y.z.abs() < .35]
            f = norm.cdf(np.log(y.spot / y.strike) / y.sg); g = 100 * (f - y.mid); k = g.abs() >= 4; r = np.where(f > y.mid, y.yes - y.mid, y.mid - y.yes); print(f"{a} {lf} min left: {len(y)} checks, typical gap to the real price {g.abs().median():.1f} pts, 90% within {g.abs().quantile(.9):.1f}; when the gap is 4+ pts ({k.sum()}), the side we'd favor did {100*r[k].mean():+.1f} pts better than its price")
def main():
    p = argparse.ArgumentParser(); p.add_argument("--validate", action="store_true"); p.add_argument("--coin", default="BTC"); p.add_argument("--left"); p.add_argument("--sigma", type=float)
    for a in ("spot", "target", "yes", "no", "boost"): p.add_argument("--" + a, type=float, default=0.0)
    o = p.parse_args()
    if o.validate: return validate()
    s, bs, now, n = sigma(o.coin); s = o.sigma or s; age = (pd.Timestamp.now(tz="UTC") - now).total_seconds() / 60
    h = sum(float(x) * k for x, k in zip(reversed(o.left.split(":")), (1 / 3600, 1 / 60, 1))); f = fair(o.spot, o.target, h, s); dk = o.yes / (o.yes + o.no); print(f"swing {100*s:.2f}% per root-hour from {n} Kalshi strikes, {age:.0f} min old | fair Above {f:.1%}, DK's own middle {dk:.1%}, lean {100*(f-dk):+.1f} pts")
    for nm, c, q in (("Above", o.yes / 100, f), ("Below", o.no / 100, 1 - f)): r = price(c, q, o.boost, .02); print(f"  {nm} {100*c:.0f}: EV {r[0]:+.1%} using our fair, {price(c, c / ((o.yes + o.no) / 100), o.boost, .02)[0]:+.1%} using DK's middle")
    print("  VERDICT:", f"{'Above' if f > dk else 'Below'} is favored" if abs(f - dk) * 100 >= NOISE(h) else "no real lean; take the cheaper side at 45-50")
if __name__ == "__main__": main()
