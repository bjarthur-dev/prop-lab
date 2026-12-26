"""Deterministic boosted-parlay builder: the same inputs always give the same card (consistency rules 3, 4, 7).

usage: python engine/parlay_builder.py SLATE.csv --boost 0.40 [--legs 3] [--leg-min -150] [--total-min 400]
                                       [--max-stake 5] [--bank 95.33] [--exclude "Name,Name"] [--top 5]
SLATE.csv = output of engine/nba/price_slate.py --csv (player props, DK price, adj_p, books, tier, teammate_out).
Cross-game standard parlays only (one leg per game). Game lines are not candidates until a game-line pricer exists.

Selection (Daily Workflow rule 7, exact): compute boosted EV for every legal combo; keep combos within 3.0 EV points
of the best; pick the highest hit probability; then fewest 5-book legs; then name order (stable tiebreak).
Sizing (rule 4, exact): boosted parlay = 0.75 Kelly if every leg has 6+ books AND every leg is >= 1.00 DK value
before leans; otherwise 0.5 Kelly. Capped at --max-stake.
"""
import argparse, itertools, numpy as np, pandas as pd

def dec(a): return 1 + (a / 100 if a > 0 else 100 / -a)
def amer(d): return round(100 * (d - 1)) if d >= 2 else round(-100 / (d - 1))

def main():
    a = argparse.ArgumentParser()
    a.add_argument("slate"); a.add_argument("--boost", type=float, required=True); a.add_argument("--legs", type=int, default=3)
    a.add_argument("--leg-min", type=float, default=-150); a.add_argument("--total-min", type=float, default=400)
    a.add_argument("--max-stake", type=float, default=10); a.add_argument("--bank", type=float, required=True)
    a.add_argument("--exclude", default=""); a.add_argument("--top", type=int, default=5); a.add_argument("--min-books", type=int, default=5)
    o = a.parse_args()
    R = pd.read_csv(o.slate).dropna(subset=["dk"])
    ex = {x.strip() for x in o.exclude.split(",") if x.strip()}
    R = R[(R.dk >= o.leg_min) & (R.books >= o.min_books) & ~R.player.isin(ex)].copy()
    R["D"] = R.dk.map(dec); R["raw_val"] = R.raw_p * R.D; R["val"] = R.adj_p * R.D
    # per game keep the 12 best legs by DK value so the search stays exact over everything that could matter
    G = R.sort_values(["val", "player"], ascending=[False, True]).groupby("game").head(12)
    games = sorted(G.game.unique()); best = []
    for gs in itertools.combinations(games, o.legs):
        pools = [G[G.game == g].itertuples(index=False) for g in gs]
        for legs in itertools.product(*[list(p) for p in pools]):
            D = np.prod([l.D for l in legs])
            if amer(D) < o.total_min: continue
            p = np.prod([l.adj_p for l in legs]); ev = p * (1 + (1 + o.boost) * (D - 1)) - 1
            best.append((ev, p, D, legs))
    if not best: print("no legal combo"); return
    best.sort(key=lambda t: -t[0]); top = best[0][0]
    band = [t for t in best if t[0] >= top - 0.03]
    band.sort(key=lambda t: (-t[1], sum(l.books < 6 for l in t[3]), " ".join(sorted(l.player for l in t[3]))))
    ev, p, D, legs = band[0]
    b = (1 + o.boost) * (D - 1); k = max(0, (b * p - (1 - p)) / b)
    strict = all(l.books >= 6 for l in legs) and all(l.raw_val >= 1.0 for l in legs)
    frac = 0.75 if strict else 0.5; stake = round(min(o.max_stake, k * frac * o.bank), 2)
    be = 1 + (1 / p - 1) / (1 + o.boost); take = 1 + (1.05 / p - 1) / (1 + o.boost)
    print("SLIP:")
    for i, l in enumerate(legs, 1):
        print(f"{i}. {l.player} | {l.stat} | {l.line} | {'over' if l.side=='MORE' else 'under'} | DK {int(l.dk):+d} | fair {l.adj_p:.3f} | books {l.books} | game {l.game}")
    print(f"EST_DK_TOTAL: {amer(D):+d}\nHIT_PROB: {p:.3f}\nEV_BOOSTED_AT_EST: {ev:+.1%}\nBREAK_EVEN_PRICE: {amer(be):+d}\nTAKE_AT_PRICE: {amer(take):+d}")
    print(f"STAKE_AT_EST: ${stake:.2f}\nKELLY_RULE_USED: {frac} Kelly ({'all legs 6+ books and >=1.00 value before leans' if strict else 'a leg has 5 books or is lean-dependent'}); full Kelly ${k*o.bank:.2f}")
    print(f"BAND: {len(band)} combos within 3.0 EV pts of best ({top:+.1%}); picked highest hit prob")
    print("RUNNERS_UP:")
    for ev2, p2, D2, l2 in band[1:o.top]:
        print(f"  {' + '.join(f'{l.player} {l.side} {l.line} {l.stat} ({int(l.dk):+d})' for l in l2)} | {amer(D2):+d} | hit {p2:.3f} | EV {ev2:+.1%}")

if __name__ == "__main__": main()
