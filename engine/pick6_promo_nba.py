"""Deterministic Pick6 promo-slip builder (NBA). Same inputs -> same card, in every chat.

    python engine/pick6_promo_nba.py 2026-12-26 --promos data/pick6_promos/2026-12-26.csv --bank 95.33 \
        [--after 15:00] [--exclude "Name,Name"] [--open "Name,Name"]

promos CSV columns: player,stat,line,side,mult,kind,regular_line   (kind = discount | boost; side MORE | LESS | BOTH)
  discount (tag icon)   = MORE only, normal payout
  boost (lightning icon)= either side, entry payout x mult (1.3)

Fixed method (no chat may substitute its own):
  * Every pick, promo or regular, is priced by engine/fair.py leg_prob: exact-line weighted no-vig consensus when 2+
    books post the line, else negative-binomial fit through each book's main line (dispersion.json) blended 50/50 with
    the alt ladder; overs lose the 1.5-pt OVER_HAIRCUT. This is the backtested pricer (Record/Market Backtest.md).
  * Regular partners = Pick6 standard lines in the latest pick6 snapshot, either side, priced the same way. Predicted
    Pick6 multiplier from engine/pick6_mults.py bands; only partners predicted 1.0x on the chosen side are used (verify).
  * Players listed Out/Doubtful/Questionable on the official report are excluded; games already started are excluded.
  * Entry = promo pick + 1 or 2 partners, every pick from a different game. Payout 2-pick 3x, 3-pick 6x, times boost mult.
  * Per promo: enumerate every legal 2-pick and 3-pick over the top 15 partners. Keep entries with EV >= +5%.
    Choose by expected log growth at the stake actually placed (half Kelly, whole dollars, $1 min, $3 max per slip),
    ties -> higher hit prob -> name order. Partners are never reused across slips (diversification); promos are
    processed in order of their best EV, so the strongest promo gets first choice of partners.
  * Total Pick6 exposure capped at 10% of bank; lowest-growth slips are cut first.
"""
import argparse, glob, math, os, sys, itertools
import numpy as np, pandas as pd
sys.path.insert(0, "engine")
import fair
from pick6_mults import predict, bands

STAT = {"points": "pts", "rebounds": "reb", "assists": "ast", "threes": "3pm"}
MK2STAT = {"player_points": "points", "player_rebounds": "rebounds", "player_assists": "assists", "player_threes": "threes"}
BASE = {2: 3.0, 3: 6.0}
MARGIN = 0.01    # partner must sit 1 pt inside its predicted 1.0x band
SHRINK = 0.015   # partner p shrink (Lessons 11-17: ~52% partners drift to 48-49% by tip)
MAX_PER_GAME = 2 # at most 2 slips touching the same game

def growth(p, D, s, B):
    return p * math.log(1 + s * (D - 1) / B) + (1 - p) * math.log(1 - s / B)

def stake_for(p, D, B, cap):
    b = D - 1; k = (b * p - (1 - p)) / b
    h = k / 2 * B                        # half Kelly in dollars
    if k * B < 1: return k, 0             # rule 4: never stake above full Kelly ($1 minimum slip)
    return k, max(1, min(cap, math.floor(h + 0.5)))   # whole dollars, $1..cap

def main():
    a = argparse.ArgumentParser()
    a.add_argument("date"); a.add_argument("--promos", required=True); a.add_argument("--bank", type=float, required=True)
    a.add_argument("--after", default=""); a.add_argument("--exclude", default=""); a.add_argument("--open", default="")
    a.add_argument("--max-slip", type=int, default=3); a.add_argument("--cap-pct", type=float, default=0.10)
    a.add_argument("--min-ev", type=float, default=0.05)
    o = a.parse_args()
    odds = fair.load("nba", o.date)
    now = o.after or pd.Timestamp.now(tz="America/New_York").strftime("%H:%M")
    odds = odds[odds.start_et.str[11:16] > now]
    excl = {s.strip() for s in (o.exclude + "," + o.open).split(",") if s.strip()}
    inj = set()
    try:
        I = pd.read_csv("data/injuries/nba/latest.csv")
        if str(I.report_et.iloc[0])[:10] == o.date:
            inj = set(I[I.status.isin(["Out", "Doubtful", "Questionable"])].player)
    except Exception: pass
    bad = {fair.norm(n) for n in excl | inj}
    qteam = set()
    try:
        import re as _re
        bx = pd.concat(pd.read_csv(f) for f in glob.glob("data/box/nba/*.csv") if _re.search(r"\d{4}-\d{2}-\d{2}\.csv$", f))
        bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx = bx.sort_values("date")
        last = bx.groupby("player").tail(10).groupby("player").agg(team=("team", "last"), m=("min", "mean"))
        qs = I[I.status.isin(["Questionable", "Doubtful"])].player if 'I' in dir() else []
        bk = {fair.norm(n): n for n in last.index}
        qt = {last.team[bk[fair.norm(n)]] for n in qs if fair.norm(n) in bk and last.m[bk[fair.norm(n)]] >= 20}
        qteam = {n for n in last.index if last.team[n] in qt}
        def ik(n):   # initial + surname, suffix-safe ("C. Murray-Boyles" == "Collin Murray-Boyles")
            w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
            return (w[0][0] + fair.norm(w[-1])).lower() if len(w) >= 2 else fair.norm(n)
        qk = {ik(n) for n in qteam}
        def _q(name): return ik(name) in qk
        qteam = {n for n in odds.player.unique() if _q(n)}
        if qt: print(f"PARTNERS EXCLUDED: teams with a Questionable/Doubtful 20+ min regular: {sorted(qt)}")
    except Exception as e: print("teammate-Q check failed:", e)
    snap = odds.snap_et.max()

    # ---- regular partners from the newest pick6 snapshot
    P6 = odds[(odds.book == "pick6") & odds.market.isin(MK2STAT)]
    P6 = P6[P6.snap_et == P6.snap_et.max()]      # lines pulled from Pick6 drop out (skeptic panel 12/26)
    P6 = P6[~P6.k.isin(bad)].drop_duplicates(["player", "market"], keep="last")
    B = bands(); parts = []
    for r in P6.itertuples():
        st = MK2STAT[r.market]
        q = fair.leg_prob(odds, "nba", r.player, STAT[st], "over", float(r.line))
        if "p" not in q: continue
        po = q["p"] + fair.OVER_HAIRCUT          # undo haircut to get the two-way fair, then apply per side
        mo, le = map(float, predict(po, B).split("/"))
        if predict(po - MARGIN, B) != predict(po + MARGIN, B): continue   # too close to a multiplier band edge
        for side, p, m in (("MORE", q["p"], mo), ("LESS", 1 - po, le)):
            if m != 1.0: continue
            p = p - SHRINK                                                    # best-of-250 selection bias + drift to tip
            if (r.player in qteam) : continue
            parts.append(dict(player=r.player, stat=st, line=float(r.line), side=side, p=round(p, 4), game=r.game, how=q["how"]))
    Pt = pd.DataFrame(parts).sort_values(["p", "player"], ascending=[False, True])
    Pt = Pt.drop_duplicates("player")            # one prop per player: keep his best side/stat
    promo_keys = {fair.norm(n) for n in pd.read_csv(o.promos).player}
    Pt = Pt[~Pt.player.map(fair.norm).isin(promo_keys)]   # promo players never used as regular partners (rules panel 12/26)

    # ---- promo picks
    PR = pd.read_csv(o.promos); promos = []
    for r in PR.itertuples():
        if fair.norm(r.player) in bad: continue
        sides = ["MORE"] if r.kind == "discount" else (["MORE", "LESS"] if r.side == "BOTH" else [r.side])
        for sd in sides:
            q = fair.leg_prob(odds, "nba", r.player, STAT[r.stat], "over" if sd == "MORE" else "under", float(r.line))
            if "p" not in q: continue
            promos.append(dict(player=r.player, stat=r.stat, line=float(r.line), side=sd, mult=float(r.mult), kind=r.kind,
                               p=round(q["p"], 4), game=q["game"], how=q["how"]))
    Pm = pd.DataFrame(promos)
    if Pm.empty: print("no promo pick priced (games started or players out)"); return
    Pm = Pm.sort_values(["player", "p"], ascending=[True, False]).drop_duplicates("player")   # best side per boost player

    print(f"ODDS SNAPSHOT: {snap} | games after {now} ET | excluded (injury/open/manual): {sorted(excl | inj & set(odds.player))}")
    print("PROMO PICKS (fair, fair.py):")
    for r in Pm.sort_values("p", ascending=False).itertuples():
        print(f"  {r.player} {r.side} {r.line} {r.stat} x{r.mult} [{r.kind}] fair {r.p:.3f} | {r.how}")

    def best_entry(pr, pool):
        pool = pool[(pool.game != pr["game"]) & (pool.player != pr["player"])].head(15)
        cands = []
        for n in (1, 2):
            for combo in itertools.combinations(pool.itertuples(index=False), n):
                if len({c.game for c in combo}) < n: continue
                p = pr["p"] * np.prod([c.p for c in combo]); D = BASE[n + 1] * pr["mult"]; ev = p * D - 1
                if ev < o.min_ev: continue
                k, s = stake_for(p, D, o.bank, o.max_slip)
                if s <= 0: continue
                cands.append((growth(p, D, s, o.bank), p, D, ev, k, s, combo))
        if not cands: return None
        cands.sort(key=lambda t: (-round(t[0], 6), -t[1], " ".join(c.player for c in t[6])))
        return cands[0]

    order = []
    for pr in Pm.to_dict("records"):
        e = best_entry(pr, Pt)
        if e: order.append((e[0], pr))
    order.sort(key=lambda t: (-t[0], t[1]["player"]))
    used = set(); slips = []; gcount = {}
    for _, pr in order:
        if gcount.get(pr["game"], 0) >= MAX_PER_GAME: continue
        full = {g for g, c in gcount.items() if c >= MAX_PER_GAME}
        e = best_entry(pr, Pt[~Pt.player.isin(used) & ~Pt.game.isin(full)])
        if not e: continue
        used |= {c.player for c in e[6]}; slips.append((pr, e))
        for g in [pr["game"]] + [c.game for c in e[6]]: gcount[g] = gcount.get(g, 0) + 1
    cap = math.floor(o.cap_pct * o.bank)
    slips.sort(key=lambda t: -t[1][0])
    tot = 0; final = []
    for pr, e in slips:
        s = e[5]
        if tot + s > cap: s = cap - tot
        if s >= 1: final.append((pr, e, s)); tot += s
    print(f"\nCARD ({len(final)} slips, ${tot} total, cap ${cap} = {o.cap_pct:.0%} of bank):")
    for i, (pr, e, s) in enumerate(final, 1):
        g, p, D, ev, k, _, combo = e
        tip = min(odds[odds.game.isin([pr['game']] + [c.game for c in combo])].start_et.str[11:16])
        legs = [f"{pr['player']} {pr['side']} {pr['line']} {pr['stat']} [PROMO {pr['kind']} x{pr['mult']}] ({pr['p']:.3f})"]
        legs += [f"{c.player} {c.side} {c.line} {c.stat} ({c.p:.3f})" for c in combo]
        print(f"{i}. ${s} | {len(combo)+1}-pick pays {D:.1f}x | hit {p:.1%} | EV {ev:+.1%} | half Kelly ${k/2*o.bank:.2f} | lock {tip} ET")
        for l in legs: print(f"     - {l}")
    skipped = [r["player"] for r in Pm.to_dict("records") if r["player"] not in {f[0]['player'] for f in final}]
    print(f"\nNO SLIP (EV < {o.min_ev:+.0%} or no stake): {', '.join(skipped) or 'none'}")
    print("CHECK BEFORE PLACING: each partner shows 1.0x on the app (if 0.8x/0.9x, tell the driver chat to re-run with --exclude).")

if __name__ == "__main__": main()
