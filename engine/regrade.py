"""Check every settled bet in the database against the box scores we hold, leg by leg. Changes nothing.
    python engine/regrade.py   -> prints totals and each disagreement; system_check.py runs it daily"""
import re, sqlite3, sys; sys.path.insert(0, "engine")
import pandas as pd
from app_stats import k
S = {"pts": "pts", "points": "pts", "reb": "reb", "rebounds": "reb", "ast": "ast", "assists": "ast", "threes": "fg3m", "3pm": "fg3m", "3s": "fg3m", "pra": "pts reb ast", "pr": "pts reb", "pa": "pts ast", "ra": "reb ast", "sb": "stl blk", "blk": "blk", "stl": "stl"}
F = {"rec": "rec", "receptions": "rec", "rec_yds": "recyd", "rec yds": "recyd", "receiving yards": "recyd", "receiving yds": "recyd", "rush_yds": "ryd", "rush yds": "ryd", "rushing yards": "ryd", "pass_yds": "pyd", "pass yds": "pyd", "passing yards": "pyd", "pass attempts": "att", "carries": "car", "rush attempts": "car"}
def run(db="engine/out/prop_lab.db"):
    c = sqlite3.connect(db); L = pd.read_sql("select l.*, b.id, b.sport, b.type, b.decision, b.outcome, b.real, b.stake_n, b.selection from bet_legs l join bets b on b.row = l.bet_row", c); B = {}
    for sp, m in (("nba", S), ("nfl", F)):
        for r in pd.read_sql(f"select * from box_{sp}", c).to_dict("records"): B[(sp, r["date"], k(r["player"]))] = r
    def leg(r):
        for sp, m in (("nba", S), ("nfl", F)):
            st = m.get(str(r.stat).lower().strip()); g = B.get((sp, r.date, k(re.sub(r"^.*?:\s*", "", r.player))))
            if st and g: y = sum(g[i] or 0 for i in st.split()); return "push" if y == r.line else "win" if (y > r.line) == (r.side == "over") else "loss", y
        return None, None
    L[["got", "actual"]] = [leg(r) for r in L.itertuples()]; ok, bad, part = 0, [], 0
    for row, x in L.groupby("bet_row"):
        r = x.iloc[0]
        if r.outcome not in ("win", "loss", "push"): continue
        n = max(len(x), len([z for z in re.split(r"\s*(?:\+|;|,(?=\s*[A-Z]))\s*", str(r.selection)) if re.search(r"\d", z)]))
        if (x.got == "loss").any(): o = "loss"
        elif x.got.notna().all() and len(x) >= n and (x.got == "win").all(): o = "win"
        elif len(x) == 1 and x.got.iloc[0] == "push": o = "push"
        else: part += 1; continue
        if o == r.outcome: ok += 1
        else: bad.append(dict(row=int(row), id=int(r.id), date=r.date, real=int(r.real), stake=float(r.stake_n or 0), type=r.type, logged=r.outcome, box=o, legs="; ".join(f"{a} {b} {c0} {d}: {e}" for a, b, c0, d, e in zip(x.player, x.side, x.line, x.stat, x.actual)), sel=str(r.selection)[:160]))
    return ok, part, bad, L
if __name__ == "__main__":
    ok, part, bad, _ = run(); print(ok, "agree,", part, "can't be checked in full,", len(bad), "disagree")
    for b in bad: print(b)
