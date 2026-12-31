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
NFLU = "https://github.com/nflverse/nflverse-data/releases/download/injuries/injuries_2026.csv"
def nfl_flags(url=NFLU, stats="data/app/stats_nfl.json"):
    """The league's weekly report through nflverse. A team with any game status has its final report in, so its other players are fine. Before that, a missed practice counts as a doubt."""
    import io, json, time, urllib.request
    d = pd.read_csv(io.BytesIO(urllib.request.urlopen(url, timeout=15).read()), low_memory=False); d = d[d.week == d.week.max()]; S = json.load(open(stats)); full = dict(zip(S["teams"], S["full"])); L = S["logs"]; snap = {}
    for p, v in zip(L["p"], L["snap"]): snap.setdefault(nk(S["names"][p][0]), []).append(v or 0)
    final = set(d[d.report_status.notna()].team); own, Q = {}, []
    for r in d.itertuples():
        st = r.report_status if isinstance(r.report_status, str) else ("missed practice" if r.team not in final and "Did Not" in str(r.practice_status) and "rest" not in str(r.practice_primary_injury).lower() else None)
        if not st: continue
        k = nk(r.full_name); own[(k, tk(full.get(r.team, r.team)))] = st
        if st != "Out" and r.position in ("QB", "RB", "WR", "TE") and sum(snap.get(k, [0])[-5:]) / max(len(snap.get(k, [0])[-5:]), 1) >= 40: Q.append((r.full_name, k, tk(full.get(r.team, r.team)), r.position))
    HIT = dict(QB=("pass", "rec", "rush"), WR=("pass", "rec"), TE=("pass", "rec"), RB=("rush",))
    def flag(player, market, game, tm=None):
        k = nk(player); T = [tk(t) for t in str(game).split("@")]; mine = tk(full.get(tm, tm)) if tm else None
        for t in T:
            if (k, t) in own: return ["p", own[(k, t)]]
        for name, qk, qt, pos in Q:
            if qt in T and (mine is None or mine == qt) and any(w in market for w in HIT[pos]): return ["q", name]
        return None
    return dict(at=int(time.time()), week=int(d.week.max()), q=[[n, p] for n, _, _, p in Q]), flag
if __name__ == "__main__":
    import collections, json
    info, f = flags(); print(info); D = json.load(open("data/app/board.json")); C = collections.Counter()
    for r in D["rows"]:
        if r["s"] == "nba":
            z = f(r["p"], r["m"], r["g"]); C[str(z)] += 1
            if z and "Knicks" in r["g"]: print(r["p"], r["m"], z)
    print(C)
