"""Penny-level stake sizing.  python engine/stake.py --bank 18.75 --p 0.1507 --odds 525 --boost 0.30
p      = fair hit chance (no-vig consensus)
odds   = DK American price BEFORE the boost (or Pick6 payout multiple with --mult)
boost  = profit boost (0.30 = 30%)
Prints EV, full/3-4/half/quarter Kelly to the penny, and how many repeats it takes to be ahead."""
import argparse, math
from statistics import NormalDist
a = argparse.ArgumentParser()
a.add_argument('--bank', type=float, required=True); a.add_argument('--p', type=float, required=True)
a.add_argument('--odds', type=float); a.add_argument('--mult', type=float, help='total payout multiple (Pick6 6x = 6)')
a.add_argument('--boost', type=float, default=0.0); a.add_argument('--max', type=float, default=None)
a.add_argument('--tier', default='B', choices=['A','B','C'], help='A=1.0 Kelly (promo-structural edge), B=0.75 (default), C=0.5 (thin/uncertain edge); see System/Boost Playbook.md rule 12')
x = a.parse_args()
if x.mult: b = x.mult - 1
else: b = (x.odds/100 if x.odds > 0 else 100/-x.odds) * (1 + x.boost)   # net profit per $1 after boost
p, q = x.p, 1 - x.p
ev = p*b - q
kelly = max(0.0, ev / b)
sd = math.sqrt(p*b*b + q - ev*ev)
print(f"net odds after boost: +{b*100:.0f}   EV per $1: {ev*100:+.1f}%   per-bet SD: {sd:.2f}")
# default raised to 3/4 Kelly on 2026-12-16 at the user's request (~94% of max growth vs 75% at half); never above full
for name, f in (('full Kelly (cap)', 1), ('3/4 Kelly (default)', .75), ('half Kelly', .5), ('quarter Kelly', .25)):
    s = kelly*f*x.bank
    if x.max: s = min(s, x.max)
    print(f"{name:22s} {kelly*f*100:5.2f}% of bank = ${math.floor(s*100)/100:.2f}")
F = {'A': 1.0, 'B': .75, 'C': .5}[x.tier]
st = kelly*F*x.bank
if x.max: st = min(st, x.max)
print(f"==> STAKE (tier {x.tier}, {F:g} Kelly): ${math.floor(st*100)/100:.2f}")
if ev > 0:
    z = ev/sd
    for conf in (.75, .90, .95):
        n = (NormalDist().inv_cdf(conf)/z)**2
        print(f"repeats to be ahead with {int(conf*100)}% confidence: ~{math.ceil(n)}")
else:
    print("negative EV: stake $0.00")
