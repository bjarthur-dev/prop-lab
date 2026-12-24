"""Price every Pick6 line in an NFL (or any yardage-type) slate at its EXACT Pick6 line.

usage: python engine/pick6_nfl_scan.py PICK6.csv BOOKS.csv [--promo "C.J. Stroud,player_pass_yds,197.5,MORE,1.0" ...]
  PICK6.csv : odds.yml tag `pick6` (window >= hours to kickoff) -> data/odds/nfl/<date>/pick6_HHMM.csv (book == pick6 rows)
  BOOKS.csv : odds.yml tag `nflx:<markets>` or `nflweek:<markets>` -> the books' ladders (DK excluded from fair)
  --promo   : promo/discount/1.3x picks from the Promos tab: player,market,line,side,multiplier
Fair = normal fit to the no-vig ladder (Pinnacle 2, FanDuel 1.5), SD per market below. Regular-pick multipliers are NOT
predicted for NFL (the multiplier model is NBA-trained): read them off the board and use value = fair x multiplier.
"""
import sys, numpy as np, pandas as pd
from scipy import stats as S

SD = {"player_pass_yds": 55, "player_reception_yds": 24, "player_rush_yds": 22, "player_receptions": 1.9,
      "player_pass_tds": 0.9, "player_rush_reception_yds": 28, "player_pass_completions": 4.5, "player_pass_attempts": 6}
W = {"pinnacle": 2, "fanduel": 1.5}

def ladder(path):
    B = pd.read_csv(path); B = B[B.book != "draftkings"]
    if "side" in B.columns:
        B = B.pivot_table(index=["book", "player", "market", "line"], columns="side", values="price", aggfunc="last").reset_index()
        B = B.rename(columns={"Over": "over", "Under": "under"})
    B = B.dropna(subset=["over", "under"]).copy()
    imp = lambda o: np.where(o > 0, 100 / (o + 100), -o / (-o + 100))
    B["po"] = imp(B.over.astype(float)) / (imp(B.over.astype(float)) + imp(B.under.astype(float)))
    return B

def fair(B, player, market, line):
    x = B[(B.player == player) & (B.market == market)]
    if x.empty or market not in SD: return None, 0, None
    sd = SD[market]; mus, wts = [], []
    for ln, y in x.groupby("line"):
        p = np.clip(np.average(y.po, weights=y.book.map(lambda b: W.get(b, 1))), .02, .98)
        mus.append(ln + S.norm.ppf(p) * sd); wts.append(y.book.nunique())
    mu = np.average(mus, weights=wts); return 1 - S.norm.cdf(line, mu, sd), x.book.nunique(), mu

def main():
    P6 = pd.read_csv(sys.argv[1]); P6 = P6[P6.book == "pick6"]; B = ladder(sys.argv[2]); out = []
    for _, r in P6.iterrows():
        po, n, mu = fair(B, r.player, r.market, r.line)
        if po is None: continue
        out.append(dict(kind="regular", player=r.player, stat=r.market.replace("player_", ""), line=r.line, books=n,
                        median=round(mu, 1), MORE=round(po, 3), LESS=round(1 - po, 3)))
    args = sys.argv[3:]
    for i, a in enumerate(args):
        if a == "--promo":
            pl, mk, ln, side, mult = args[i + 1].split(","); po, n, mu = fair(B, pl, mk, float(ln))
            if po is None: print("no ladder for", pl, mk); continue
            ps = po if side.upper() == "MORE" else 1 - po
            out.append(dict(kind=f"PROMO {side} x{mult}", player=pl, stat=mk.replace("player_", ""), line=float(ln), books=n,
                            median=round(mu, 1), MORE=round(po, 3), LESS=round(1 - po, 3), value=round(ps * float(mult), 3)))
    R = pd.DataFrame(out); R["best"] = R[["MORE", "LESS"]].max(axis=1)
    R["value"] = R.get("value", pd.Series(index=R.index, dtype=float)).fillna(R.best)
    print(R.sort_values("value", ascending=False).to_string(index=False))
    print("\nEntry EV = base payout x product(value). Break-even per pick: 2-pick 3x .577, 3-pick 6x .550, 4-pick 10x .562."
          "\nOne promo pick per entry; 2+ teams per entry. Same-team stacks (QB yds + his WR yds MORE) are positively correlated: good.")

if __name__ == "__main__": main()
