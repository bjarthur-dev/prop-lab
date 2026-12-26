"""Round-2 panel: how much does each Questionable/Doubtful player's absence move each teammate's Pick6 stat?
Season box scores (data/box/nba). For teammate X and Q player Y: X's stat in team games Y played vs games Y missed.
dp = shift in P(side) if the less-likely scenario happens = 0.40 * delta / sd (normal approx at the line)."""
import glob, sys, math
import numpy as np, pandas as pd
sys.path.insert(0, "engine"); import fair
def ik(n):
    w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
    return (w[0][0] + fair.norm(w[-1])).lower() if len(w) >= 2 else fair.norm(n)
fs = [f for f in glob.glob("data/box/nba/*.csv") if not f.endswith("_gaps.csv")]
bx = pd.concat(pd.read_csv(f) for f in sorted(fs)); bx["ik"] = bx.player.map(ik)
bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx = bx.drop_duplicates(["date", "ik", "team"], keep="first")
bx = bx[bx.date >= "2026-10-20"]
I = pd.read_csv("data/injuries/nba/latest.csv"); Q = I[I.status.isin(["Questionable", "Doubtful"])]
P6 = pd.read_csv(sorted(glob.glob("data/odds/nba/2026-12-26/pick6_*.csv"))[-1]); P6 = P6[P6.book == "pick6"]
COL = {"player_points": "pts", "player_rebounds": "reb", "player_assists": "ast", "player_threes": "fg3m"}
out = []
for y in Q.itertuples():
    yb = bx[bx.ik == ik(y.player)]
    if yb.empty: print("no box:", y.player); continue
    team = yb.team.iloc[-1]; tg = sorted(bx[bx.team == team].date.unique())
    played = set(yb[yb["min"] > 0].date); last_team = tg[-1]
    ymin = yb[yb["min"] > 0].tail(10)["min"].mean()
    streak = 0
    for d in reversed(tg):
        if d in played: break
        streak += 1
    print(f"{y.player} ({team}, {y.status}): avg {ymin:.1f} min last 10 apps, played {len(played)}/{len(tg)} team games, missed last {streak}")
    tm = bx[bx.team == team]
    for r in P6.itertuples():
        if r.market not in COL: continue
        x = tm[(tm.ik == ik(r.player)) & (tm["min"] > 0)]
        if len(x) < 5: continue
        c = COL[r.market]
        w = x[x.date.isin(played)][c]; wo = x[~x.date.isin(played)][c]
        if len(wo) == 0: out.append(dict(Q=y.player, team=team, missed=streak, X=r.player, stat=c, line=r.line, n_with=len(w), n_wo=0)); continue
        sd = x[c].std(ddof=1) or 1
        d = wo.mean() - w.mean(); k = len(wo) / (len(wo) + 5)   # shrink small samples toward 0
        out.append(dict(Q=y.player, team=team, missed=streak, X=r.player, stat=c, line=r.line, n_with=len(w), n_wo=len(wo),
                        with_=round(w.mean(), 2), without=round(wo.mean(), 2), over_w=round((w > r.line).mean(), 2), over_wo=round((wo > r.line).mean(), 2),
                        delta=round(d, 2), sd=round(sd, 2), dp_raw=round(0.40 * d / sd, 3), dp_shrunk=round(0.40 * d * k / sd, 3)))
D = pd.DataFrame(out); D.to_csv("Tests/panel-1226/r2_q_impact.csv", index=False)
pd.set_option("display.width", 250)
print(D.sort_values(["team", "Q", "dp_shrunk"], key=lambda s: s.abs() if s.name == "dp_shrunk" else s, ascending=[True, True, False]).to_string(index=False))
