"""Round-2 panel: how do the engine's Pick6 partner picks actually hit? (no bets; read-only on data/)
For every date with a pick6 snapshot: freeze the odds at the last pick6 snapshot <= 15:00 ET (else the first one),
price every Pick6 standard line the way pick6_promo_nba.py does (fair.leg_prob, haircut on MORE), grade on box scores."""
import glob, os, re, sys, math
import numpy as np, pandas as pd
sys.path.insert(0, "engine")
import fair
from pick6_mults import predict, bands
MK2 = {"player_points": ("pts", "pts"), "player_rebounds": ("reb", "reb"), "player_assists": ("ast", "ast"), "player_threes": ("3pm", "fg3m")}
B = bands()
def ik(n):
    w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
    return (w[0][0] + fair.norm(w[-1])).lower() if len(w) >= 2 else fair.norm(n)
def load_upto(date, T):
    fr = []
    for f in glob.glob(f"data/odds/nba/{date}/*.csv"):
        b = os.path.basename(f)
        if b.startswith("games") or b.startswith("live"): continue
        d = pd.read_csv(f, low_memory=False)
        if "player" not in d.columns: continue
        fr.append(d)
    o = pd.concat(fr, ignore_index=True)
    o["_t"] = pd.to_datetime(o.snap_et, utc=True)
    o = o[o._t <= T].sort_values("snap_et")
    last_b = o.groupby(["book", "market", "player"])._t.transform("max"); o = o[o._t == last_b]
    newest = o.groupby(["market", "player"])._t.transform("max")
    o = o[(newest - o._t) <= pd.Timedelta(minutes=90)]
    o = o.drop_duplicates(["book", "market", "player", "line"], keep="last"); o["k"] = o.player.map(fair.norm)
    return o
rows = []
for d in sorted(glob.glob("data/odds/nba/*/")):
    date = d.rstrip("/").split("/")[-1]
    p6f = sorted(glob.glob(f"{d}pick6_*.csv"))
    if not p6f: continue
    bxf = [f for f in glob.glob(f"data/box/nba/{date}*.csv") if not f.endswith("_gaps.csv")]
    if not bxf: continue
    bx = pd.concat(pd.read_csv(f) for f in bxf); bx["ik"] = bx.player.map(ik)
    bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx = bx.drop_duplicates(["ik", "team"], keep="first")
    snaps = [f for f in p6f if f[-8:-4] <= "1500"] or p6f[:1]
    f = snaps[-1]; s = pd.read_csv(f)
    T = pd.to_datetime(s.snap_et, utc=True).max()
    o = load_upto(date, T)
    P6 = o[(o.book == "pick6") & o.market.isin(MK2)]
    P6 = P6[pd.to_datetime(P6.snap_et, utc=True) == pd.to_datetime(P6.snap_et, utc=True).max()]
    P6 = P6[pd.to_datetime(P6.start_et, utc=True) > T]
    for r in P6.itertuples():
        st, col = MK2[r.market]
        q = fair.leg_prob(o, "nba", r.player, st, "over", float(r.line))
        if "p" not in q or "exact" not in q["how"]: continue
        po = q["p"] + fair.OVER_HAIRCUT
        m = bx[bx.ik == ik(r.player)]
        if m.empty or not (m["min"].iloc[0] > 0): continue
        act = float(m[col].iloc[0])
        if act == r.line: continue
        mo, le = map(float, predict(po, B).split("/"))
        edge = predict(po - 0.01, B) != predict(po + 0.01, B)
        nb = int(re.search(r"(\d+) books", q["how"]).group(1))
        rows.append(dict(date=date, T=str(T)[11:16], player=r.player, mk=st, line=r.line, game=r.game, po=po, books=nb,
                         p_more=q["p"], p_less=1 - po, more_hit=int(act > r.line), m_more=mo, m_less=le, edge=edge))
R = pd.DataFrame(rows); R.to_csv("Tests/panel-1226/r2_partner_backtest.csv", index=False)
print("dates", R.date.nunique(), "graded lines", len(R))
# long form: each side as a candidate partner
S = pd.concat([R.assign(side="LESS", p=R.p_less, hit=1 - R.more_hit, mult=R.m_less),
               R.assign(side="MORE", p=R.p_more, hit=R.more_hit, mult=R.m_more)])
S["bin"] = pd.cut(S.p, [0, .48, .5, .51, .52, .53, .54, .56, 1])
print("\nAll sides, engine p (MORE haircut 1.5, LESS raw no-vig) vs hit:")
g = S.groupby(["side", "bin"], observed=True).agg(n=("hit", "size"), p=("p", "mean"), hit=("hit", "mean")); g["gap"] = g.hit - g.p
print(g.round(3).to_string())
def sel(S, k):
    out = []
    for date, x in S[(S.mult == 1.0) & ~S.edge].groupby("date"):
        x = x.sort_values("p", ascending=False).drop_duplicates("player").head(k); out.append(x)
    return pd.concat(out)
for k in (5, 10, 15):
    X = sel(S, k); n = len(X); h = X.hit.mean(); p = X.p.mean(); se = math.sqrt(h * (1 - h) / n)
    print(f"\nTOP-{k}/day partner pool (1.0x predicted, off band edge): n={n} p={p:.3f} hit={h:.3f} gap={h-p:+.3f} (SE {se:.3f})  LESS share {(X.side=='LESS').mean():.2f}")
    for sd, y in X.groupby("side"): print(f"   {sd}: n={len(y)} p={y.p.mean():.3f} hit={y.hit.mean():.3f} gap={y.hit.mean()-y.p.mean():+.3f}")
X = sel(S, 15); X.to_csv("Tests/panel-1226/r2_top15.csv", index=False)
print("\nTOP-15 by date:"); print(X.groupby("date").agg(n=("hit", "size"), p=("p", "mean"), hit=("hit", "mean")).round(3).to_string())
