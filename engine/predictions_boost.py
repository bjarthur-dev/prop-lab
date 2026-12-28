"""DraftKings Predictions: price a two-sided contract (crypto, sports, anything) with or without a profit boost.

    python engine/predictions_boost.py --yes 62 --no 42 --boost 0.30 --max 25 --bank 0.21 [--fee 0.02] [--label "BTC 1h"] [--log]

Prices are the cents (= %) DK shows for the two sides. Fair = the two prices with DK's cut removed (they add to > 100).
There is NO independent model here: the only edge this can find is the boost. --fee = $ fee per contract, if the ticket
shows one (unknown as of 12/28/2026: read it off the ticket). Contracts pay $1.
Stake = half Kelly of the PREDICTIONS wallet (its own bankroll; never add the Sportsbook/Pick6 balance to it).
--log appends the quote to data/predictions/quotes.csv so we can learn how big DK's cut is by contract type.
"""
import argparse, csv, os
from datetime import datetime
from zoneinfo import ZoneInfo

def price(c, p, boost, fee):
    cost = c + fee; win = (1 - c) * (1 + boost) - fee     # per contract: risk cost, profit if right
    ev = (p * win - (1 - p) * cost) / cost; b = win / cost
    return ev, b, max(0.0, (p * b - (1 - p)) / b) if b > 0 else 0.0

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--yes", type=float, required=True); a.add_argument("--no", type=float, required=True)
    a.add_argument("--boost", type=float, default=0.0); a.add_argument("--max", type=float, default=25)
    a.add_argument("--bank", type=float, required=True); a.add_argument("--fee", type=float, default=0.0)
    a.add_argument("--label", default=""); a.add_argument("--log", action="store_true"); o = a.parse_args()
    y, n = o.yes / 100, o.no / 100; tot = y + n
    if not (0 < y < 1 and 0 < n < 1): raise SystemExit("prices must be between 0 and 100")
    if tot < 1: print("WARNING: the two prices add to under 100. One quote is probably stale; refresh before trusting this.")
    print(f"{o.label} | prices add to {100*tot:.0f} (DK cut {100*(tot-1):.0f} pts){' -> over 104: PASS unless the boosted EV below still clears +5%' if tot > 1.045 else ''}")
    for nm, c in (("YES/ABOVE", y), ("NO/BELOW", n)):
        p = c / tot; e0, _, _ = price(c, p, 0, o.fee); e, b, k = price(c, p, o.boost, o.fee); st = min(o.max, k / 2 * o.bank)
        print(f"  {nm:9} {100*c:.0f}c fair {p:.1%} | EV no boost {e0:+.1%} | EV with {o.boost:.0%} boost {e:+.1%} | half Kelly ${st:.2f}{'' if e >= 0.05 else '  PASS (<+5%)'}")
    if o.boost == 0: print("  No boost = no bet. We have no model that beats this price.")
    if o.log:
        f = "data/predictions/quotes.csv"; os.makedirs(os.path.dirname(f), exist_ok=True); new = not os.path.exists(f)
        with open(f, "a", newline="") as h:
            w = csv.writer(h, lineterminator="\n")
            if new: w.writerow(["logged_et", "label", "yes", "no", "sum", "boost", "fee"])
            w.writerow([datetime.now(ZoneInfo("America/New_York")).isoformat(timespec="minutes"), o.label, o.yes, o.no, round(100 * tot, 1), o.boost, o.fee])

if __name__ == "__main__": main()
