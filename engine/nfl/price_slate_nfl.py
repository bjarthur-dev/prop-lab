"""NFL slate CSV in the price_slate format, so engine/parlay_builder.py works for NFL boosts.

    python engine/nfl/price_slate_nfl.py 2026-12-27 --after 12:55 --csv /tmp/nfl.csv

Every DK two-sided main-line player prop is priced on both sides with engine/fair.py leg_prob (exact-line weighted
no-vig consensus excluding DK; else NB fit + alt ladder). adj_p = raw_p (no NFL leans). books = non-DK books posting
that exact line two-way. Team is unknown in odds files, so SGP mode is not supported here (use default cross-game).
"""
import argparse, sys
import pandas as pd
sys.path.insert(0, "engine")
import fair

ST = {"player_receptions": "rec", "player_reception_yds": "rec_yds", "player_rush_yds": "rush_yds",
      "player_rush_attempts": "rush_att", "player_pass_yds": "pass_yds", "player_pass_completions": "pass_cmp",
      "player_pass_attempts": "pass_att", "player_pass_tds": "pass_tds"}

def am(x): return x
def main():
    a = argparse.ArgumentParser(); a.add_argument("date"); a.add_argument("--after", default="00:00"); a.add_argument("--csv", required=True)
    o = a.parse_args()
    odds = fair.load("nfl", o.date)
    odds = odds[odds.start_et.str[11:16] > o.after]
    dk = odds[(odds.book == "draftkings") & odds.market.isin(ST) & odds.over.notna() & odds.under.notna()]
    dk = dk.sort_values("snap_et").drop_duplicates(["player", "market"], keep="last")
    rows = []
    for r in dk.itertuples():
        nb = odds[(odds.player == r.player) & (odds.market == r.market) & (odds.line == r.line) & odds.over.notna() & odds.under.notna()
                  & ~odds.book.isin(["draftkings", "pick6"])].drop_duplicates("book", keep="last")
        for side, price in (("over", r.over), ("under", r.under)):
            q = fair.leg_prob(odds, "nfl", r.player, r.market, side, float(r.line))
            if "p" not in q: continue
            rows.append(dict(game=r.game, player=r.player, team=None, stat=ST[r.market], line=r.line, side="MORE" if side == "over" else "LESS",
                             books=len(nb), raw_p=round(q["p"], 4), adj_p=round(q["p"], 4), dk=int(price),
                             dk_value=round(q["p"] * (1 + (price / 100 if price > 0 else 100 / -price)), 4), tier="", teammate_out=False))
    S = pd.DataFrame(rows).sort_values("dk_value", ascending=False); S.to_csv(o.csv, index=False)
    print(f"{len(S)} sides priced from {dk.snap_et.max()}; top DK values:"); print(S.head(15)[["game", "player", "stat", "line", "side", "books", "raw_p", "dk", "dk_value"]].to_string(index=False))

if __name__ == "__main__": main()
