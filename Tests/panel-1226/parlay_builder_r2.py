"""Deterministic boosted-parlay builder: the same inputs always give the same card (consistency rules 3, 4, 7).

usage: python engine/parlay_builder.py SLATE.csv --boost 0.40 [--legs 3] [--leg-min -150] [--total-min 400]
                                       [--max-stake 5] [--bank 95.33] [--exclude "Name,Name"] [--top 5]
SLATE.csv = output of engine/nba/price_slate.py --csv (player props, DK price, adj_p, books, tier, teammate_out).
Default: cross-game standard parlays (one leg per game). --sgpx: SGP/SGPx mode (W5WKRZ-type tokens): at least one game
carries 2 legs (opposing teams only, different players, never a second leg on the same player), est DK price =
product of DK legs x 0.92 per extra same-game leg (measured DK SGP cut), stake 0.5 Kelly (rule 4). Hit prob = product
(opposing-team legs ~ independent; flagged on the card). Game lines are not candidates until a game-line pricer exists.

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
    a.add_argument("--sgpx", action="store_true"); a.add_argument("--qrule", default="direct", choices=["team", "direct", "none"]); a.add_argument("--qthresh", type=float, default=0.02); a.add_argument("--sgp-cut", type=float, default=0.92)
    o = a.parse_args()
    R = pd.read_csv(o.slate).dropna(subset=["dk"])
    ex = {x.strip() for x in o.exclude.split(",") if x.strip()}
    try:   # official report: Out / Doubtful / Questionable players are never legs (rule 5)
        I = pd.read_csv("data/injuries/nba/latest.csv"); ex |= set(I[I.status.isin(["Out", "Doubtful", "Questionable"])].player)
        print(f"INJURY REPORT: {I.report_et.iloc[0]} (Out/Doubtful/Questionable excluded)")
        if o.sgpx and o.qrule == "team":   # round-1 rule: no legs on a team with ANY Questionable/Doubtful player
            ab = {"Charlotte Hornets": "CHA", "Utah Jazz": "UTA", "Toronto Raptors": "TOR", "Phoenix Suns": "PHX", "Dallas Mavericks": "DAL"}
            qt = {ab.get(t, t) for t in I[I.status.isin(["Questionable", "Doubtful"])].team}
            R = R[~R.team.isin(qt)]; print(f"SGPx: no legs on teams with a Questionable/Doubtful player: {sorted(qt)}")
        elif o.sgpx and o.qrule == "direct":   # round-2 rule: drop only legs whose own stat a 20+ min Q/D teammate moves >= qthresh
            import glob as _g, re as _re, sys as _s; _s.path.insert(0, "engine"); import fair as _f
            def ik(n):
                w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
                return (w[0][0] + _f.norm(w[-1])).lower() if len(w) >= 2 else _f.norm(n)
            bx = pd.concat(pd.read_csv(f) for f in _g.glob("data/box/nba/*.csv") if _re.search(r"\d{4}-\d{2}-\d{2}(_fill)?\.csv$", f))
            bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx["ik"] = bx.player.map(ik)
            bx = bx.sort_values("date").drop_duplicates(["date", "ik", "team"], keep="first")
            QY = []
            for n in I[I.status.isin(["Questionable", "Doubtful"])].player:
                yb = bx[(bx.ik == ik(n)) & (bx["min"] > 0)]
                if len(yb) and yb.tail(10)["min"].mean() >= 20: QY.append((n, yb.team.iloc[-1], set(yb.date)))
            QFULL = set(I[I.player.isin([n for n, _, _ in QY])].team); FULL = {"ATL": "Atlanta Hawks", "BKN": "Brooklyn Nets", "BOS": "Boston Celtics", "CHA": "Charlotte Hornets", "CHI": "Chicago Bulls", "CLE": "Cleveland Cavaliers", "DAL": "Dallas Mavericks", "DEN": "Denver Nuggets", "DET": "Detroit Pistons", "GSW": "Golden State Warriors", "HOU": "Houston Rockets", "IND": "Indiana Pacers", "LAC": "Los Angeles Clippers", "LAL": "Los Angeles Lakers", "MEM": "Memphis Grizzlies", "MIA": "Miami Heat", "MIL": "Milwaukee Bucks", "MIN": "Minnesota Timberwolves", "NOP": "New Orleans Pelicans", "NYK": "New York Knicks", "OKC": "Oklahoma City Thunder", "ORL": "Orlando Magic", "PHI": "Philadelphia 76ers", "PHX": "Phoenix Suns", "POR": "Portland Trail Blazers", "SAC": "Sacramento Kings", "SAS": "San Antonio Spurs", "TOR": "Toronto Raptors", "UTA": "Utah Jazz", "WAS": "Washington Wizards"}
            tl = bx.groupby(["ik", "team"]).date.max().reset_index().sort_values("date")
            def xteam_of(player, game):
                c = tl[(tl.ik == ik(player)) & tl.team.map(lambda t: FULL.get(t, "?") in str(game))]
                return c.team.iloc[-1] if len(c) else None
            COL = {"points": "pts", "rebounds": "reb", "assists": "ast", "threes": "fg3m"}
            def blocked(r):
                t = xteam_of(r.player, r.game)
                if t is None: return any(f in str(r.game) for f in QFULL)
                for n, tm, pl in QY:
                    if tm != t: continue
                    if r.stat not in COL: return True
                    x = bx[(bx.ik == ik(r.player)) & (bx.team == t) & (bx["min"] > 0)]
                    w = x[x.date.isin(pl)][COL[r.stat]]; wo = x[~x.date.isin(pl)][COL[r.stat]]
                    if len(w) < 3 or len(wo) < 3: return True
                    sd = x[COL[r.stat]].std(ddof=1) or 1.0
                    if abs(0.40 * (wo.mean() - w.mean()) * len(wo) / (len(wo) + 5) / sd) >= o.qthresh: return True
                return False
            m = R.apply(blocked, axis=1); print(f"SGPx: direct teammate-Q rule (thresh {o.qthresh}) on {[(n, t) for n, t, _ in QY]}: {int(m.sum())} legs dropped")
            R = R[~m]
    except Exception: print("INJURY REPORT: not found, check by hand")
    R = R[(R.dk >= o.leg_min) & (R.books >= o.min_books) & ~R.player.isin(ex)].copy()
    if o.sgpx: R["adj_p"] = R.raw_p   # SGPx selects on raw no-lean prices (skeptic panel 12/26: leans double-counted)
    R["D"] = R.dk.map(dec); R["raw_val"] = R.raw_p * R.D; R["val"] = R.adj_p * R.D
    # per game keep the 12 best legs by DK value so the search stays exact over everything that could matter
    G = R.sort_values(["val", "player"], ascending=[False, True]).groupby("game").head(12)
    games = sorted(G.game.unique()); best = []
    def combos():
        if not o.sgpx:
            for gs in itertools.combinations(games, o.legs):
                yield from itertools.product(*[list(G[G.game == g].itertuples(index=False)) for g in gs])
            return
        # SGPx: one game with an opposing-team pair (top 8 per team side), remaining legs from other games, one each
        for g in games:
            x = G[(G.game == g) & G.team.notna()]; teams = sorted(x.team.unique())
            if len(teams) < 2: continue
            pairs = list(itertools.product(list(x[x.team == teams[0]].head(8).itertuples(index=False)), list(x[x.team == teams[1]].head(8).itertuples(index=False))))
            others = [h for h in games if h != g]
            for gs in itertools.combinations(others, o.legs - 2):
                for rest in itertools.product(*[list(G[G.game == h].itertuples(index=False)) for h in gs]):
                    for pr in pairs: yield tuple(pr) + tuple(rest)
    for legs in combos():
            if len({l.player for l in legs}) < len(legs): continue
            same = len(legs) - len({l.game for l in legs})
            D = 1 + (np.prod([l.D for l in legs]) * (o.sgp_cut ** same) - 1) if o.sgpx else np.prod([l.D for l in legs])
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
    frac = 0.5 if o.sgpx else (0.75 if strict else 0.5); stake = round(min(o.max_stake, k * frac * o.bank), 2)
    pr = np.prod([l.raw_p for l in legs]); pc = min(p, pr)   # take-at uses the more conservative of lean-adjusted / raw (quant panel 12/26)
    be = 1 + (1 / pc - 1) / (1 + o.boost); take = 1 + (1.05 / pc - 1) / (1 + o.boost)
    print(f"HIT_PROB_RAW_NO_LEANS: {pr:.3f} (break-even and take-at below use {pc:.3f})")
    if o.sgpx: print("NOTE: same-game pair = opposing teams; hit prob assumes independence")
    print("SLIP:")
    for i, l in enumerate(legs, 1):
        print(f"{i}. {l.player} | {l.stat} | {l.line} | {'over' if l.side=='MORE' else 'under'} | DK {int(l.dk):+d} | fair {l.adj_p:.3f} | books {l.books} | game {l.game}")
    print(f"EST_DK_TOTAL: {amer(D):+d}\nHIT_PROB: {p:.3f}\nEV_BOOSTED_AT_EST: {ev:+.1%}\nBREAK_EVEN_PRICE: {amer(be):+d}\nTAKE_AT_PRICE: {amer(take):+d}")
    print(f"STAKE_AT_EST: ${stake:.2f}\nKELLY_RULE_USED: {frac} Kelly ({'SGP/SGPx rule' if o.sgpx else 'all legs 6+ books and >=1.00 value before leans' if strict else 'a leg has 5 books or is lean-dependent'}); full Kelly ${k*o.bank:.2f}")
    print(f"BAND: {len(band)} combos within 3.0 EV pts of best ({top:+.1%}); picked highest hit prob")
    print("RUNNERS_UP:")
    for ev2, p2, D2, l2 in band[1:o.top]:
        print(f"  {' + '.join(f'{l.player} {l.side} {l.line} {l.stat} ({int(l.dk):+d})' for l in l2)} | {amer(D2):+d} | hit {p2:.3f} | EV {ev2:+.1%}")

if __name__ == "__main__": main()
