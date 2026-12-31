"""Injury flags for the app's NBA props, from the official report (data/injuries/nba/latest.csv).
flags() -> (info, flag) where flag(player, market, game) is None, ["p", status] when the player himself is Out/Doubtful/Questionable,
or ["q", teammate] when a 20+ minute teammate is Questionable/Doubtful and his absence moves this stat (the parlay builder's tested "direct" rule, threshold 0.02)."""
import datetime as dt, re, unicodedata
import pandas as pd
COL = {"player_points": "PTS", "player_rebounds": "REB", "player_assists": "AST", "player_threes": "FG3M"}
def nk(s): return re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().replace(".", "")))
def tk(s): return str(s).split()[-1].lower()   # nickname: the report, the box scores and the odds spell cities differently
def flags(path="data/injuries/nba/latest.csv", logs="engine/data/players_2026-27.csv", thresh=.02, max_age_h=14):
    I = pd.read_csv(path); at = dt.datetime.fromisoformat(I.report_et.iloc[0])
    if (dt.datetime.now(at.tzinfo) - at).total_seconds() > max_age_h * 3600: raise ValueError("injury report is old")
    I["k"] = I.player.map(nk); I["tk"] = I.team.map(tk); own = {k: s for k, s in zip(I.k, I.status) if s in ("Out", "Doubtful", "Questionable")}
    L = pd.read_csv(logs, usecols=["PLAYER_NAME", "TEAM_NAME", "GAME_ID", "GAME_DATE", "MIN", *COL.values()]); L["k"] = L.PLAYER_NAME.map(nk); L["tk"] = L.TEAM_NAME.map(tk); L = L[pd.to_numeric(L.MIN, errors="coerce") > 0].sort_values("GAME_DATE")
    by = dict(list(L.groupby("k"))); Q = []
    for r in I[I.status.isin(["Questionable", "Doubtful"])].itertuples():
        x = by.get(r.k)
        if x is not None and x.MIN.tail(10).mean() >= 20: Q.append((r.player, r.k, r.tk, set(x[x.tk == r.tk].GAME_ID), r.status))
    seen = {}
    def flag(player, market, game):
        k = nk(player); key = (k, market, game)
        if key in seen: return seen[key]
        out = None
        if k in own: out = ["p", own[k]]
        else:
            teams = {tk(t) for t in str(game).split("@")}; x = by.get(k); t = x.tk.iloc[-1] if x is not None else None
            for name, qk, qt, played, st in Q:
                if qt not in teams or (t in teams and t != qt): continue
                if t != qt: out = ["q", name]; break   # new to the team or unknown: can't rule it out
                y = x[x.tk == t]; w, wo = y[y.GAME_ID.isin(played)], y[~y.GAME_ID.isin(played)]
                c = COL.get(market)
                if not c or len(w) < 3 or len(wo) < 3: out = ["q", name]; break
                sd = y[c].std(ddof=1) or 1.0
                if abs(.4 * (wo[c].mean() - w[c].mean()) * len(wo) / (len(wo) + 5) / sd) >= thresh: out = ["q", name]; break
        seen[key] = out; return out
    return dict(at=int(at.timestamp()), q=[[n, st] for n, _, _, _, st in Q]), flag
if __name__ == "__main__":
    import collections, json
    info, f = flags(); print(info); D = json.load(open("data/app/board.json")); C = collections.Counter()
    for r in D["rows"]:
        if r["s"] == "nba":
            z = f(r["p"], r["m"], r["g"]); C[str(z)] += 1
            if z and "Knicks" in r["g"]: print(r["p"], r["m"], z)
    print(C)
