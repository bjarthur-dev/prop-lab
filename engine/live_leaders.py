"""Live "Game Leader" pricer (DK Most Points / Threes / Rebounds / Assists / PRA), any time during a game.

Inputs
  --now NOW.csv     current box: player,pts,fg3m,reb,ast  (every player who has played; from the live box score)
  --live LIVE.csv   live player props from `odds.yml` tag nbalive:<markets> (data/odds/nba/<date>/live_HHMM.csv);
                    the market's live over/unders already price pace, score, fouls and blowout minutes
  --pregame PRE.csv optional pregame snapshot, used only for players with no live line (scaled by --left)
  --dk DK.json      DK leader prices from the screenshot: {"pts": {"Luka Doncic": -180, ...}, "fg3m": {...}, ...}
  --left 0.47       share of a full game still to play (halftime ~0.47-0.5), only for players with no live line
  --boost 0.30      profit boost on the leader bet;  --bank 85.70  bankroll for half-Kelly
  --game Lakers     substring of the game name in the odds files

Output: dead-heat share, boosted EV, minimum price, half-Kelly stake per DK selection, best first.
Every run appends its predictions to data/live_leaders/preds.csv so results can be graded later (grade with --grade FINAL_BOX.csv).

Lessons built in (12/23 DEN@LAL): base-stat projections said Luka points 64%; the live market said 61% and the right bet was
Luka threes. Always price from live lines when the game is in progress. Blowouts cut stars' minutes: Luka played 24 min, Murray 39 pts.
"""
import argparse, json, os, sys, datetime as dt
import numpy as np, pandas as pd
from scipy import stats as S, optimize as O

MK = {"pts": "player_points", "fg3m": "player_threes", "reb": "player_rebounds", "ast": "player_assists"}
K = {"pts": 2.6, "fg3m": 1.0, "reb": 1.12, "ast": 1.05}          # variance/mean, fitted on 2026 box scores (engine/data)
W = {"pinnacle": 2, "fanduel": 1.5}

def nv(df):
    imp = lambda o: np.where(o > 0, 100 / (o + 100), -o / (-o + 100))
    if "side" in df.columns:
        df = df.pivot_table(index=["book", "game", "player", "market", "line"], columns="side", values="price", aggfunc="last").reset_index()
        df = df.rename(columns={"Over": "over", "Under": "under"})
    df = df.dropna(subset=["over", "under"]).copy()
    df["po"] = imp(df.over.astype(float)) / (imp(df.over.astype(float)) + imp(df.under.astype(float)))
    df["market"] = df.market.str.replace("_alternate", "")
    return df

def tail_over(line, cur, rem, k):
    need = np.floor(line) - cur            # P(final > line) = P(rest > floor(line) - cur)
    if need < 0: return 1.0
    if k <= 1.001: return 1 - S.poisson.cdf(need, rem)
    r = rem / (k - 1); return 1 - S.nbinom.cdf(need, r, 1 / k)

def fit_rest(rows, cur, k):
    pts = [(ln, np.average(y.po, weights=y.book.map(lambda b: W.get(b, 1))), y.book.nunique()) for ln, y in rows.groupby("line")]
    err = lambda rem: sum(n * (tail_over(ln, cur, rem, k) - p) ** 2 for ln, p, n in pts)
    return O.minimize_scalar(err, bounds=(0.02, 60), method="bounded").x

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--now"); a.add_argument("--live"); a.add_argument("--pregame"); a.add_argument("--dk")
    a.add_argument("--left", type=float, default=0.47); a.add_argument("--boost", type=float, default=0.30)
    a.add_argument("--bank", type=float, default=50.0); a.add_argument("--game", default=""); a.add_argument("--n", type=int, default=200000)
    a.add_argument("--grade")
    o = a.parse_args()
    if o.grade: return grade(o.grade)
    now = pd.read_csv(o.now).fillna(0)
    live = nv(pd.read_csv(o.live)) if o.live else pd.DataFrame(columns=["book", "game", "player", "market", "line", "po"])
    live = live[(live.book != "draftkings") & live.game.str.contains(o.game)]
    pre = nv(pd.read_csv(o.pregame)) if o.pregame else None
    if pre is not None: pre = pre[(pre.book != "draftkings") & pre.game.str.contains(o.game)]
    dk = json.load(open(o.dk)); rng = np.random.default_rng(7); sims = {}; src = {}
    for s, mk in MK.items():
        sims[s] = {}
        for _, r in now.iterrows():
            pl, cur, k = r.player, float(r[s]), K[s]
            x = live[(live.player == pl) & (live.market == mk)]
            if len(x): rem = fit_rest(x, cur, k); src[(pl, s)] = "live"
            elif pre is not None and len(pre[(pre.player == pl) & (pre.market == mk)]):
                rem = fit_rest(pre[(pre.player == pl) & (pre.market == mk)], 0, k) * o.left; src[(pl, s)] = "pregame x left"
            else: rem = max(cur, 0.5) * o.left / max(1 - o.left, 0.05); src[(pl, s)] = "pace"
            lam = rng.gamma(rem / (k - 1), k - 1, o.n) if k > 1.001 else np.full(o.n, rem)
            sims[s][pl] = cur + rng.poisson(lam)
    sims["pra"] = {p: sims["pts"][p] + sims["reb"][p] + sims["ast"][p] for p in now.player}
    rows = []
    for s, picks in dk.items():
        pls = list(sims[s]); M = np.stack([sims[s][p] for p in pls], 1); top = M == M.max(1, keepdims=True)
        share = dict(zip(pls, (top / top.sum(1, keepdims=True)).mean(0)))
        for pl, odds in picks.items():
            if pl not in share: print(f"!! {pl} not in --now box"); continue
            D = 1 + (100 / -odds if odds < 0 else odds / 100); b = (1 + o.boost) * (D - 1); sh = share[pl]
            ev = sh * (1 + b) - 1; dmin = 1 + (1 / sh - 1) / (1 + o.boost) if sh > 0 else 99
            amin = round(-100 / (dmin - 1)) if dmin < 2 else round(100 * (dmin - 1))
            kelly = max(0, (b * sh - (1 - sh)) / b) / 2
            ok = odds >= -200
            rows.append(dict(market=s, player=pl, dk=odds, share=round(sh, 3), ev_boosted=round(ev, 3), min_price=amin,
                             half_kelly=round(min(10, kelly * o.bank), 2), eligible=ok, src=src.get((pl, s if s != "pra" else "pts"), "")))
    R = pd.DataFrame(rows).sort_values(["eligible", "ev_boosted"], ascending=False)
    print(R.to_string(index=False))
    os.makedirs("data/live_leaders", exist_ok=True); R.assign(ts=dt.datetime.now().isoformat(timespec="minutes"), game=o.game).to_csv(
        "data/live_leaders/preds.csv", mode="a", index=False, header=not os.path.exists("data/live_leaders/preds.csv"))
    print("\nRule: pick the eligible row with the best EV x stake (log-growth), not the highest EV alone; skip markets where many players are within 1-2.")

def grade(path):
    P = pd.read_csv("data/live_leaders/preds.csv"); F = pd.read_csv(path); out = []
    for (g, ts, s), x in P.groupby(["game", "ts", "market"]):
        gm = F[F.player.isin(x.player)].game.mode() if "game" in F else []   # box files use DEN@LAL codes: match by players
        f = F[F.game == gm.iloc[0]] if len(gm) else F
        col = (f.pts + f.reb + f.ast) if s == "pra" else f[s]
        mx = col.max(); leaders = set(f.player[col == mx])
        for _, r in x.iterrows(): out.append(dict(r, won=(1 / len(leaders)) if r.player in leaders else 0.0))
    G = pd.DataFrame(out); print(G[["game", "ts", "market", "player", "share", "won"]].to_string(index=False))
    print(f"\npredicted {G.share.sum():.2f} vs actual {G.won.sum():.2f} over {len(G)} rows")

if __name__ == "__main__": main()
