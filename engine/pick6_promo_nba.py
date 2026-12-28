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
SHRINK = 0.005   # round-2 backtest (22 dates): winner-curse allowance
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
    a.add_argument("--shrink", type=float, default=0.005); a.add_argument("--margin", type=float, default=MARGIN)
    a.add_argument("--qrule", default="direct", choices=["team", "direct", "none"]); a.add_argument("--qthresh", type=float, default=0.02)
    a.add_argument("--max-per-game", type=int, default=MAX_PER_GAME); a.add_argument("--show-q", action="store_true")
    a.add_argument("--show-pool", type=int, default=0)
    a.add_argument("--multi", action="store_true", help="diversified card: several 3-pick slips per promo, tiered by EV (user 12/26)")
    a.add_argument("--tiers", default="0.12:5,0.04:3,0.02:1", help="EV:slips tiers for --multi; '0:3' = even spread, 3 slips per promo with EV>=0")
    a.add_argument("--max-promo-game", type=int, default=6, help="--multi: max slips whose PROMO picks share one game")
    a.add_argument("--min-slip-ev", type=float, default=0.02); a.add_argument("--shadow", default="", help="write the multi card to this CSV (shadow tracking, not bets)")
    a.add_argument("--promo-partners", action="store_true", help="allow a promo player's REGULAR line as a partner in another promo's slip")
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
    # ---- teammate-Questionable rule (round-2 panel). qrule: team (round-1: drop every partner on the team),
    #      direct (drop only a partner whose own stat moves >= QTHRESH in P(side) when the Q player's status flips), none
    import re as _re
    def ik(n):   # initial + surname, suffix-safe ("C. Murray-Boyles" == "Collin Murray-Boyles")
        w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
        return (w[0][0] + fair.norm(w[-1])).lower() if len(w) >= 2 else fair.norm(n)
    bx = pd.concat(pd.read_csv(f) for f in glob.glob("data/box/nba/*.csv") if _re.search(r"\d{4}-\d{2}-\d{2}(_fill)?\.csv$", f))
    bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx["ik"] = bx.player.map(ik)
    bx = bx.sort_values("date").drop_duplicates(["date", "ik", "team"], keep="first")
    QY = []; QFULL = set()   # (Q player ik, team, set of dates he played)
    try:
        for n in I[I.status.isin(["Questionable", "Doubtful"])].player:
            yb = bx[(bx.ik == ik(n)) & (bx["min"] > 0)]
            if len(yb) and yb.tail(10)["min"].mean() >= 20: QY.append((n, yb.team.iloc[-1], set(yb.date)))
        QFULL = set(I[I.player.isin([n for n, _, _ in QY])].team)
    except NameError: pass
    FULL = {"ATL": "Atlanta Hawks", "BKN": "Brooklyn Nets", "BOS": "Boston Celtics", "CHA": "Charlotte Hornets", "CHI": "Chicago Bulls", "CLE": "Cleveland Cavaliers", "DAL": "Dallas Mavericks", "DEN": "Denver Nuggets", "DET": "Detroit Pistons", "GSW": "Golden State Warriors", "HOU": "Houston Rockets", "IND": "Indiana Pacers", "LAC": "Los Angeles Clippers", "LAL": "Los Angeles Lakers", "MEM": "Memphis Grizzlies", "MIA": "Miami Heat", "MIL": "Milwaukee Bucks", "MIN": "Minnesota Timberwolves", "NOP": "New Orleans Pelicans", "NYK": "New York Knicks", "OKC": "Oklahoma City Thunder", "ORL": "Orlando Magic", "PHI": "Philadelphia 76ers", "PHX": "Phoenix Suns", "POR": "Portland Trail Blazers", "SAC": "Sacramento Kings", "SAS": "San Antonio Spurs", "TOR": "Toronto Raptors", "UTA": "Utah Jazz", "WAS": "Washington Wizards"}
    tl = bx.groupby(["ik", "team"]).date.max().reset_index().sort_values("date")
    def xteam_of(player, game):   # team = the box team of this initial+surname key that is playing in this game (collision-safe)
        c = tl[(tl.ik == ik(player)) & tl.team.map(lambda t: FULL.get(t, "?") in str(game))]
        return c.team.iloc[-1] if len(c) else None
    COL = {"points": "pts", "rebounds": "reb", "assists": "ast", "threes": "fg3m"}
    qlog = []
    def q_blocked(player, stat, game):
        """True if this partner's stat is exposed to a Q/D teammate (deterministic)."""
        if o.qrule == "none" or not QY: return False
        t = xteam_of(player, game)
        hits = [(n, tm, pl) for n, tm, pl in QY if tm == t]
        if t is None:   # not in box scores: cannot place him on a team -> block if his game holds a Q team
            return any(f in str(game) for f in QFULL)
        if not hits: return False
        if o.qrule == "team": return True
        x = bx[(bx.ik == ik(player)) & (bx.team == t) & (bx["min"] > 0)]
        for n, tm, pl in hits:
            w = x[x.date.isin(pl)][COL[stat]]; wo = x[~x.date.isin(pl)][COL[stat]]
            if len(wo) < 3 or len(w) < 3: qlog.append(f"{player} {stat}: {n} split n={len(w)}/{len(wo)} too small -> BLOCK"); return True
            sd = x[COL[stat]].std(ddof=1) or 1.0
            dp = 0.40 * (wo.mean() - w.mean()) * (len(wo) / (len(wo) + 5)) / sd
            if abs(dp) >= o.qthresh: qlog.append(f"{player} {stat}: {n} out moves mean {w.mean():.1f}->{wo.mean():.1f} (n {len(w)}/{len(wo)}), dP {dp:+.3f} -> BLOCK"); return True
            qlog.append(f"{player} {stat}: {n} out moves mean {w.mean():.1f}->{wo.mean():.1f} (n {len(w)}/{len(wo)}), dP {dp:+.3f} -> ok")
        return False
    if QY: print(f"TEAMMATE-Q RULE ({o.qrule}, thresh {o.qthresh}): Q/D 20+ min players {[(n, t) for n, t, _ in QY]}")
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
        if predict(po - o.margin, B) != predict(po + o.margin, B): continue   # too close to a multiplier band edge
        for side, p, m in (("MORE", q["p"], mo), ("LESS", 1 - po, le)):
            if m != 1.0: continue
            p = p - o.shrink                                                    # best-of-250 selection bias + drift to tip
            if q_blocked(r.player, st, r.game): continue
            parts.append(dict(player=r.player, stat=st, line=float(r.line), side=side, p=round(p, 4), game=r.game, how=q["how"]))
    Pt = pd.DataFrame(parts).sort_values(["p", "player"], ascending=[False, True])
    Pt = Pt.drop_duplicates("player")            # one prop per player: keep his best side/stat
    promo_keys = {fair.norm(n) for n in pd.read_csv(o.promos).player}
    if not o.promo_partners:
        Pt = Pt[~Pt.player.map(fair.norm).isin(promo_keys)]   # promo players never used as regular partners (rules panel 12/26)
    if o.show_pool:
        print(f"PARTNER POOL top {o.show_pool} (p after shrink {o.shrink}):")
        for r in Pt.head(o.show_pool).itertuples(): print(f"  {r.p:.3f} {r.player} {r.side} {r.line} {r.stat} | {r.game} | {r.how}")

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

    if o.multi:
        # Tiers (user 12/26): slips per promo by its best 3-pick EV: >=12% -> 5, >=4% -> 3, >=2% -> 1, else 0.
        # Every slip: promo + 2 partners, 3 different games, EV >= +2%, $1. A partner appears in at most 2 slips;
        # promos processed strongest first; combos ranked by EV minus 0.4 pt per prior use of each partner (spread).
        TIERS = [(float(x.split(":")[0]), int(x.split(":")[1])) for x in o.tiers.split(",")]
        PL = list(Pt.itertuples(index=False)); use = {}; card = []; pg = {}
        def combos(pr):
            c = [x for x in PL if x.game != pr["game"] and fair.norm(x.player) != fair.norm(pr["player"])]
            out = []
            for a_, b_ in itertools.combinations(c, 2):
                if a_.game == b_.game: continue
                q = pr["p"] * a_.p * b_.p; out.append((q * 6 * pr["mult"] - 1, q, a_, b_))
            return sorted(out, key=lambda t: (-t[0], t[2].player, t[3].player))
        ranked = sorted(Pm.to_dict("records"), key=lambda r: -(combos(r)[0][0] if combos(r) else -1))
        live = {fair.norm(r["player"]) for r in ranked if combos(r) and combos(r)[0][0] >= TIERS[-1][0]}
        PL = [x for x in PL if fair.norm(x.player) not in live]   # a promo we bet is never also a partner (no self-hedging)
        for pr in ranked:
            cs = combos(pr)
            if not cs: continue
            n = next((k for th, k in TIERS if cs[0][0] >= th), 0); got = 0
            while got < n:
                cs.sort(key=lambda t: (-(t[0] + 0.005 * ("MORE" in (t[2].side, t[3].side)) - 0.004 * (use.get(t[2].player, 0) + use.get(t[3].player, 0))), t[2].player, t[3].player))
                if pg.get(pr["game"], 0) >= o.max_promo_game: break      # 12/26: 10 of 15 slips needed one low-scoring game
                pick = next((t for t in cs if use.get(t[2].player, 0) < 2 and use.get(t[3].player, 0) < 2 and t[0] >= o.min_slip_ev), None)
                if not pick: break
                pg[pr["game"]] = pg.get(pr["game"], 0) + 1
                cs.remove(pick); use[pick[2].player] = use.get(pick[2].player, 0) + 1; use[pick[3].player] = use.get(pick[3].player, 0) + 1
                card.append((pr, pick)); got += 1
        ev_tot = sum(t[0] for _, t in card)
        if o.shadow:
            rows = [dict(date=o.date, variant=o.tiers, slip=i, promo=pr["player"], promo_side=pr["side"], promo_line=pr["line"], promo_stat=pr["stat"], mult=pr["mult"], p_promo=pr["p"],
                         l2=a_.player, l2_side=a_.side, l2_line=a_.line, l2_stat=a_.stat, p2=a_.p, l3=b_.player, l3_side=b_.side, l3_line=b_.line, l3_stat=b_.stat, p3=b_.p,
                         payout=6 * pr["mult"], hit_prob=q, ev=ev) for i, (pr, (ev, q, a_, b_)) in enumerate(card, 1)]
            import os as _os; hdr = not _os.path.exists(o.shadow)
            pd.DataFrame(rows).to_csv(o.shadow, mode="a", header=hdr, index=False)
        print(f"\nMULTI CARD ({len(card)} slips x $1, expected profit ${ev_tot:.2f}):")
        for i, (pr, (ev, q, a_, b_)) in enumerate(card, 1):
            tip = min(odds[odds.game.isin([pr['game'], a_.game, b_.game])].start_et.str[11:16])
            print(f"{i}. {pr['player']} {pr['side']} {pr['line']} [{pr['kind']} x{pr['mult']}] ({pr['p']:.3f}) + {a_.player} {a_.side} {a_.line} {a_.stat} ({a_.p:.3f}) + {b_.player} {b_.side} {b_.line} {b_.stat} ({b_.p:.3f}) | pays {6*pr['mult']:.1f}x | hit {q:.1%} | EV {ev:+.1%} | lock {tip}")
        return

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
        if gcount.get(pr["game"], 0) >= o.max_per_game: continue
        full = {g for g, c in gcount.items() if c >= o.max_per_game}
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
    if o.show_q: print("TEAMMATE-Q LOG:"); [print("  " + l) for l in dict.fromkeys(qlog)]
    print("CHECK BEFORE PLACING: each partner shows 1.0x on the app (if 0.8x/0.9x, tell the driver chat to re-run with --exclude).")

if __name__ == "__main__": main()
