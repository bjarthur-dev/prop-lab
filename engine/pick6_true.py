"""True over/under chance of every Pick6 line, from sportsbooks only. python engine/pick6_true.py NBA_pick6.csv NFL_nflx.csv [--csv OUT]
exact = books posting that exact line (vig removed in proportion, Pinnacle x2, FanDuel x1.5, DraftKings and Pick6 left out).
If under 3 books have the exact line, the books' nearby lines are shifted with a normal curve (method = shifted)."""
import sys, numpy as np, pandas as pd
from scipy.stats import norm
W = {"pinnacle": 2, "fanduel": 1.5}; imp = lambda o: 100 / (o + 100) if o > 0 else -o / (100 - o)
def sd(m, l):
    m = m.replace("player_", "")
    T = dict(pass_yds=62, reception_yds=.42 * l + 9, rush_yds=.36 * l + 8, receptions=.95 * np.sqrt(l), pass_completions=5, pass_attempts=6.5, rush_attempts=.27 * l + 1.5, pass_tds=1.1, rush_reception_yds=.38 * l + 8, points=1.45 * np.sqrt(l) + .3, rebounds=1.05 * np.sqrt(l) + .3, assists=np.sqrt(l) + .3, threes=np.sqrt(l))
    return T.get(m, np.sqrt(l) + .5)
def load(f):
    d = pd.read_csv(f)
    if "side" in d: d = d.pivot_table(index=["game", "book", "player", "market", "line"], columns="side", values="price", aggfunc="last").reset_index().rename(columns={"Over": "over", "Under": "under"})
    d["lg"] = "NFL" if "nfl" in f else "NBA"; return d[["lg", "game", "book", "player", "market", "line", "over", "under"]]
def main():
    a = sys.argv[1:]; out = a[a.index("--csv") + 1] if "--csv" in a else None; D = pd.concat([load(f) for f in a if f.endswith(".csv") and f != out])
    P = D[D.book == "pick6"].drop_duplicates(["player", "market", "line"]); B = D[~D.book.isin(["pick6", "draftkings"])].dropna(subset=["over", "under"]).copy()
    B["o"] = [imp(x) / (imp(x) + imp(y)) for x, y in zip(B.over, B.under)]; B["w"] = B.book.map(W).fillna(1); R = []
    for _, r in P.iterrows():
        x = B[(B.player == r.player) & (B.market == r.market)]
        if x.empty: continue
        e = x[x.line == r.line]; ex = len(e) >= 3; y = e if ex else x
        s = [sd(r.market, l) for l in y.line]; p = y.o.values if ex else norm.cdf(norm.ppf(y.o.values) + (y.line.values - r.line) / np.array(s))
        o = np.average(p, weights=y.w); dk = D[(D.book == "draftkings") & (D.player == r.player) & (D.market == r.market)]
        R.append(dict(lg=r.lg, player=r.player, stat=r.market.replace("player_", ""), line=r.line, over=round(100 * o, 1), under=round(100 - 100 * o, 1), books=y.book.nunique(), method="exact" if ex else "shifted", low=round(100 * p.min(), 1), high=round(100 * p.max(), 1), book_lines="/".join(f"{v:g}" for v in sorted(x.line.unique())), game=r.game))
    R = pd.DataFrame(R); R["best"] = R[["over", "under"]].max(axis=1); R["side"] = np.where(R.over >= R.under, "MORE", "LESS"); R = R.sort_values("best", ascending=False)
    if out: R.to_csv(out, index=False)
    print(len(P), "Pick6 lines,", len(R), "priced"); print(R.head(22).drop(columns="game").to_string(index=False)); return R
if __name__ == "__main__":
    R = main(); S = [("Joe Burrow", "pass_yds"), ("Ja'Marr Chase", "reception_yds"), ("Jacoby Brissett", "pass_yds"), ("Tee Higgins", "reception_yds"), ("Ja'Kobi Lane", "reception_yds"), ("Mark Andrews", "reception_yds")]
    print(R[[(p, s) in S for p, s in zip(R.player, R.stat)]].drop(columns="game").to_string(index=False))
