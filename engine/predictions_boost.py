"""DraftKings Predictions: price a two-sided contract (crypto, sports, anything) with or without a profit boost.

    python engine/predictions_boost.py --yes 62 --no 42 --boost 0.30 --max 25 --bank 0.21 [--fee 0.02] [--label "BTC 1h"] [--log]

Prices are the cents (= %) DK shows for the two sides. Fair = the two prices with DK's cut removed (they add to > 100).
There is NO independent model here: the only edge this can find is the boost. --fee = $ fee per contract, if the ticket
shows one. Left out, the published schedule is used: 2c per contract from 20c to 96c, 1c outside that. Contracts pay $1.
Bitcoin check (optional): --spot 48642.78 --target 48624.55 --secs 902 prints the yearly volatility the price assumes,
allowing for settlement on the average of the final 60 seconds. Contracts seen at the same moment should agree; one that
is far off is usually a stale quote or a settlement detail, not free money.
Stake = half Kelly of the PREDICTIONS wallet (its own bankroll; never add the Sportsbook/Pick6 balance to it).
--log appends the quote to data/predictions/quotes.csv so we can learn how big DK's cut is by contract type.
"""
import argparse, csv, math, os
from statistics import NormalDist
from datetime import datetime
from zoneinfo import ZoneInfo

def price(c, p, boost, fee):
    cost = c + fee; win = (1 - c - fee) * (1 + boost)     # DK boosts profit AFTER the fee (real ticket 12/28: 11 at 44c, $5.06 pays $12.78)
    ev = (p * win - (1 - p) * cost) / cost; b = win / cost
    return ev, b, max(0.0, (p * b - (1 - p)) / b) if b > 0 else 0.0

def std_fee(c): return 0.02 if 0.20 <= c <= 0.96 else 0.01

def implied_vol(p_above, spot, target, secs):
    """Yearly vol implied by P(final-60s average > target). None when price is too close to 50% or on the wrong side."""
    z = NormalDist().inv_cdf(p_above); d = math.log(spot / target)
    if abs(z) < 0.03 or z * d <= 0: return None
    eff = secs - 40 if secs >= 60 else secs ** 3 / (3 * 60 ** 2)      # averaging removes most of the last minute's movement
    return (d / z) / math.sqrt(eff / 31557600)

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--yes", type=float, required=True); a.add_argument("--no", type=float, required=True)
    a.add_argument("--boost", type=float, default=0.0); a.add_argument("--max", type=float, default=25)
    a.add_argument("--bank", type=float, required=True); a.add_argument("--fee", type=float, default=None)
    a.add_argument("--spot", type=float); a.add_argument("--target", type=float); a.add_argument("--secs", type=float)
    a.add_argument("--label", default=""); a.add_argument("--log", action="store_true"); o = a.parse_args()
    y, n = o.yes / 100, o.no / 100; tot = y + n
    if not (0 < y < 1 and 0 < n < 1): raise SystemExit("prices must be between 0 and 100")
    if tot < 1: print("WARNING: the two prices add to under 100. One quote is probably stale; refresh before trusting this.")
    print(f"{o.label} | prices add to {100*tot:.0f} (DK cut {100*(tot-1):.0f} pts){' -> over 104: PASS unless the boosted EV below still clears +5%' if tot > 1.045 else ''}")
    for nm, c in (("YES/ABOVE", y), ("NO/BELOW", n)):
        fee = std_fee(c) if o.fee is None else o.fee
        p = c / tot; e0, _, _ = price(c, p, 0, fee); e, b, k = price(c, p, o.boost, fee); st = min(o.max, k / 2 * o.bank)
        print(f"  {nm:9} {100*c:.0f}c +{100*fee:.1f}c fee, fair {p:.1%} | EV no boost {e0:+.1%} | EV with {o.boost:.0%} boost {e:+.1%} | half Kelly ${st:.2f}{'' if e >= 0.05 else '  PASS (<+5%)'}{'  PASS: under 40c was too thin or losing in the 38-day test, even boosted' if o.boost and c < 0.40 else ''}{'  <- PLAYABLE (tested range)' if e >= 0.05 and o.boost >= 0.30 and 0.40 <= c <= 0.75 else ''}")
    if o.spot and o.target and o.secs:
        v = implied_vol(y / tot, o.spot, o.target, o.secs); print(f"  Price assumes Bitcoin volatility of {v:.1%} a year" if v else "  Volatility check not possible this close to the target")
    if o.boost == 0: print("  No boost = no bet. We have no model that beats this price.")
    if o.log:
        f = "data/predictions/quotes.csv"; os.makedirs(os.path.dirname(f), exist_ok=True); new = not os.path.exists(f)
        with open(f, "a", newline="") as h:
            w = csv.writer(h, lineterminator="\n")
            if new: w.writerow(["logged_et", "label", "yes", "no", "sum", "boost", "fee"])
            w.writerow([datetime.now(ZoneInfo("America/New_York")).isoformat(timespec="minutes"), o.label, o.yes, o.no, round(100 * tot, 1), o.boost, "" if o.fee is None else o.fee])

if __name__ == "__main__": main()
