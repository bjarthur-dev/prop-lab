"""Player game logs for hockey and college, for the app's Stats page. Runs in GitHub Actions (stats.yml); only fetches games it hasn't seen.
    python engine/cloud/sport_logs.py [nhl|nhl_last|college ...]
NHL: official api-web.nhle.com box scores. College: ESPN box scores, only for teams on the current board (DraftKings has few college props).
Writes engine/data/nhl/logs_<season>.csv, engine/data/cbb/logs_2026-27.csv, engine/data/cfb/logs_2026.csv, plus games_*.csv with final scores."""
import json, os, sys, time, datetime as dt, urllib.request
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
def get(u):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab results bot"}), timeout=30) as r: time.sleep(.15); return json.load(r)
        except Exception as e:
            if "404" in str(e): return {}
            time.sleep(2 * (i + 1)); err = e
    print("::warning::failed", u[-80:], repr(err)[:90]); return {}
def fl(x):
    try: return float(str(x).split("/")[0].split("-")[0] or 0)
    except ValueError: return 0.0
def mins(t):
    try: a, b = str(t).split(":"); return round(int(a) + int(b) / 60, 2)
    except ValueError: return 0.0
def save(f, new, key):
    if not new: print(f, "nothing new"); return
    d = pd.DataFrame(new)
    if os.path.exists(f): d = pd.concat([pd.read_csv(f, dtype={"gid": str}, low_memory=False), d.astype({"gid": str})], ignore_index=True)
    os.makedirs(os.path.dirname(f), exist_ok=True); d = d.drop_duplicates(key, keep="last").sort_values(["date", "gid"]); d.to_csv(f, index=False); print(f, len(d), "rows", d.date.min(), d.date.max())
def have(f): return set(pd.read_csv(f, usecols=["gid"], dtype=str).gid) if os.path.exists(f) else set()
def nhl(season="2026-27", a="2026-10-01", b=None):
    f, fg = f"engine/data/nhl/logs_{season}.csv", f"engine/data/nhl/games_{season}.csv"; seen = have(f); b = pd.Timestamp(b) if b else pd.Timestamp.now(tz="America/New_York").tz_localize(None).normalize()
    if seen: a = str((pd.read_csv(f, usecols=["date"]).date.max()))[:10]; a = str(pd.Timestamp(a) - pd.Timedelta("3D"))[:10]
    ids, d = {}, pd.Timestamp(a)
    while d <= b:
        for w in get(f"https://api-web.nhle.com/v1/schedule/{d:%Y-%m-%d}").get("gameWeek", []):
            for g in w["games"]:
                if g.get("gameType") == 2 and g.get("gameState") in ("OFF", "FINAL") and str(g["id"]) not in seen: ids[g["id"]] = w["date"]
        d += pd.Timedelta("7D")
    print("nhl", season, len(ids), "games to get"); rows, gs = [], []
    def one(i):
        x = get(f"https://api-web.nhle.com/v1/gamecenter/{i}/boxscore"); o = []
        if not x.get("playerByGameStats"): return o, None
        H, A = x["homeTeam"], x["awayTeam"]; nm = lambda t: f"{t.get('placeName', {}).get('default', '')} {t.get('commonName', {}).get('default', '')}".strip()
        for sd, t, op in (("homeTeam", H, A), ("awayTeam", A, H)):
            for grp in ("forwards", "defense", "goalies"):
                for p in x["playerByGameStats"][sd].get(grp, []):
                    m = mins(p.get("toi")); r = dict(gid=i, date=ids[i], pid=p["playerId"], name=p["name"]["default"], team=t["abbrev"], opp=op["abbrev"], home=int(sd == "homeTeam"), pos=p.get("position", ""), win=int(t["score"] > op["score"]), toi=m)
                    if m <= 0: continue
                    if grp == "goalies": r.update(sv=p.get("saves", 0), sa=p.get("shotsAgainst", 0), ga=p.get("goalsAgainst", 0), start=int(bool(p.get("starter"))))
                    else: r.update(g=p.get("goals", 0), a=p.get("assists", 0), sog=p.get("sog", 0), hit=p.get("hits", 0), blk=p.get("blockedShots", 0), ppg=p.get("powerPlayGoals", 0), pm=p.get("plusMinus", 0), pim=p.get("pim", 0), shifts=p.get("shifts", 0), fo=round(100 * (p.get("faceoffWinningPctg") or 0), 1))
                    o.append(r)
        return o, dict(gid=i, date=ids[i], home=H["abbrev"], away=A["abbrev"], hname=nm(H), aname=nm(A), hs=H["score"], as_=A["score"], hsog=H.get("sog"), asog=A.get("sog"), end=x.get("gameOutcome", {}).get("lastPeriodType", ""))
    with ThreadPoolExecutor(4) as ex:
        for o, g in ex.map(one, ids): rows += o; gs += [g] if g else []
    save(f, rows, ["gid", "pid"]); save(fg, gs, ["gid"])
    if season == "2026-27":   # full first names (box scores only give an initial)
        T = sorted({r for r in pd.read_csv(f, usecols=["team"]).team}); N = {}
        def ros(t):
            x = get(f"https://api-web.nhle.com/v1/roster/{t}/20262027"); return {str(p["id"]): f"{p['firstName']['default']} {p['lastName']['default']}" for k in ("forwards", "defensemen", "goalies") for p in x.get(k, [])}
        with ThreadPoolExecutor(4) as ex:
            for z in ex.map(ros, T): N.update(z)
        fn = "engine/data/nhl/names.json"; old = json.load(open(fn)) if os.path.exists(fn) else {}; old.update(N); miss = [p for p in pd.read_csv(f, usecols=["pid"], dtype=str).pid.unique() if p not in old]; print("names", len(old), "looking up", len(miss))
        for p in miss[:150]:
            x = get(f"https://api-web.nhle.com/v1/player/{p}/landing")
            if x.get("firstName"): old[p] = f"{x['firstName']['default']} {x['lastName']['default']}"
        json.dump(old, open(fn, "w"))
E = "https://site.api.espn.com/apis/site/v2/sports/"
def college(sp, lg, out, season, cap=1400):
    B = json.load(open("data/app/board.json")); want = {t for r in B["gl"] + B["rows"] if r["s"] == sp for t in r["g"].split("@")}; f, fg = f"engine/data/{out}/logs_{season}.csv", f"engine/data/{out}/games_{season}.csv"; seen = have(fg)
    grp = "groups=50&" if sp == "ncaab" else "groups=80&"; days = [pd.Timestamp.now(tz="America/New_York") + pd.Timedelta(days=i) for i in (0, 1, 2, 3)]; ids = {}; key = lambda n: "".join(c for c in n.lower().replace("state", "st") if c.isalnum())
    W = {key(t) for t in want}
    for d in days:
        for e in get(f"{E}{lg}/scoreboard?{grp}limit=400&dates={d:%Y%m%d}").get("events", []):
            for c in e["competitions"][0]["competitors"]:
                if key(c["team"]["displayName"]) in W: ids[c["team"]["id"]] = c["team"]["displayName"]
    print(sp, len(want), "teams on the board,", len(ids), "found"); ev = {}
    def sched(i): return get(f"{E}{lg}/teams/{i}/schedule").get("events", [])
    with ThreadPoolExecutor(4) as ex:
        for S in ex.map(sched, ids):
            for e in S:
                if e["competitions"][0]["status"]["type"].get("completed") and str(e["id"]) not in seen: ev[str(e["id"])] = e
    todo = list(ev)[:cap]; print(len(ev), "games to get"); rows, gs = [], []
    def one(i):
        x = get(f"{E}{lg}/summary?event={i}"); o = {}; C = x.get("header", {}).get("competitions", [{}])[0].get("competitors", [])
        if len(C) != 2 or not x.get("boxscore", {}).get("players"): return [], None
        date = ev[i]["date"][:10]; t0 = pd.Timestamp(ev[i]["date"]).tz_convert("America/New_York"); date = f"{t0:%Y-%m-%d}"; H = next(c for c in C if c["homeAway"] == "home"); A = next(c for c in C if c["homeAway"] == "away"); N = lambda c: c["team"].get("displayName") or c["team"].get("nickname", "")
        side = {str(H["team"]["id"]): (H, A, 1), str(A["team"]["id"]): (A, H, 0)}
        for t in x["boxscore"]["players"]:
            c, op, hm = side.get(str(t["team"]["id"]), (None, None, None))
            if not c: continue
            for z in t.get("statistics", []):
                for p in z.get("athletes", []):
                    if not p.get("stats"): continue
                    v = dict(zip(z.get("keys", []), p["stats"])); r = o.setdefault(p["athlete"]["id"], dict(gid=i, date=date, pid=p["athlete"]["id"], name=p["athlete"]["displayName"], team=N(c), opp=N(op), home=hm, win=int(fl(c.get("score")) > fl(op.get("score")))))
                    if sp == "ncaab":
                        if fl(v.get("minutes")) <= 0: o.pop(p["athlete"]["id"]); continue
                        s2 = lambda k: str(v.get(k, "0-0")).split("-"); fg, t3, ft = s2("fieldGoalsMade-fieldGoalsAttempted"), s2("threePointFieldGoalsMade-threePointFieldGoalsAttempted"), s2("freeThrowsMade-freeThrowsAttempted")
                        r.update(min=fl(v["minutes"]), pts=fl(v.get("points")), reb=fl(v.get("rebounds")), ast=fl(v.get("assists")), stl=fl(v.get("steals")), blk=fl(v.get("blocks")), tov=fl(v.get("turnovers")), pf=fl(v.get("fouls")), oreb=fl(v.get("offensiveRebounds")), fgm=fl(fg[0]), fga=fl(fg[-1]), fg3m=fl(t3[0]), fg3a=fl(t3[-1]), ftm=fl(ft[0]), fta=fl(ft[-1]), start=int(bool(p.get("starter"))), pos=p["athlete"].get("position", {}).get("abbreviation", ""))
                    elif z["name"] == "passing": q = str(v.get("completions/passingAttempts", "0/0")).split("/"); r.update(cmp=fl(q[0]), att=fl(q[-1]), pyd=fl(v.get("passingYards")), ptd=fl(v.get("passingTouchdowns")), int=fl(v.get("interceptions")))
                    elif z["name"] == "rushing": r.update(car=fl(v.get("rushingAttempts")), ryd=fl(v.get("rushingYards")), rtd=fl(v.get("rushingTouchdowns")), rlong=fl(v.get("longRushing")))
                    elif z["name"] == "receiving": r.update(rec=fl(v.get("receptions")), recyd=fl(v.get("receivingYards")), rectd=fl(v.get("receivingTouchdowns")), reclong=fl(v.get("longReception")))
                    elif z["name"] == "defensive": r.update(tkl=fl(v.get("totalTackles")), sk=fl(v.get("sacks")))
        return [r for r in o.values() if len(r) > 8], dict(gid=i, date=date, home=N(H), away=N(A), hs=fl(H.get("score")), as_=fl(A.get("score")))
    with ThreadPoolExecutor(4) as ex:
        for o, g in ex.map(one, todo): rows += o; gs += [g] if g else []
    save(f, rows, ["gid", "pid"]); save(fg, gs, ["gid"])
def nba(a="2026-10-20"):   # full shooting lines and starters; the free box score feed leaves them out
    f, fg = "engine/data/nba_box/logs_2026-27.csv", "engine/data/nba_box/games_2026-27.csv"; seen = have(fg); b = pd.Timestamp.now(tz="America/New_York").tz_localize(None).normalize(); lg = "basketball/nba"
    if seen: a = str(pd.Timestamp(pd.read_csv(fg, usecols=["date"]).date.max()) - pd.Timedelta("3D"))[:10]
    ids = {}
    for d in pd.date_range(a, b):
        for e in get(f"{E}{lg}/scoreboard?dates={d:%Y%m%d}").get("events", []):
            if e["status"]["type"].get("completed") and str(e["id"]) not in seen and e.get("season", {}).get("type") in (2, None): ids[str(e["id"])] = f"{d:%Y-%m-%d}"
    print("nba", len(ids), "games to get"); rows, gs = [], []
    def one(i):
        x = get(f"{E}{lg}/summary?event={i}"); C = x.get("header", {}).get("competitions", [{}])[0].get("competitors", []); o = []
        if len(C) != 2 or not x.get("boxscore", {}).get("players"): return [], None
        H = next(c for c in C if c["homeAway"] == "home"); A = next(c for c in C if c["homeAway"] == "away"); side = {str(H["team"]["id"]): (H, A, 1), str(A["team"]["id"]): (A, H, 0)}
        for t in x["boxscore"]["players"]:
            c, op, hm = side[str(t["team"]["id"])]
            for z in t["statistics"]:
                for p in z["athletes"]:
                    if not p.get("stats"): continue
                    v = dict(zip(z["keys"], p["stats"])); s2 = lambda k: str(v.get(k, "0-0")).split("-")
                    if fl(v.get("minutes")) <= 0: continue
                    q, t3, ft = s2("fieldGoalsMade-fieldGoalsAttempted"), s2("threePointFieldGoalsMade-threePointFieldGoalsAttempted"), s2("freeThrowsMade-freeThrowsAttempted")
                    o.append(dict(gid=i, date=ids[i], pid=p["athlete"]["id"], name=p["athlete"]["displayName"], pos=p["athlete"].get("position", {}).get("abbreviation", ""), team=c["team"]["abbreviation"], opp=op["team"]["abbreviation"], home=hm, start=int(bool(p.get("starter"))), min=fl(v["minutes"]), pts=fl(v["points"]), reb=fl(v["rebounds"]), ast=fl(v["assists"]), stl=fl(v["steals"]), blk=fl(v["blocks"]), tov=fl(v["turnovers"]), pf=fl(v["fouls"]), oreb=fl(v["offensiveRebounds"]), fgm=fl(q[0]), fga=fl(q[-1]), fg3m=fl(t3[0]), fg3a=fl(t3[-1]), ftm=fl(ft[0]), fta=fl(ft[-1]), pm=float(str(v.get("plusMinus") or 0).replace("+", "") or 0)))
        ln = lambda c: [fl(z.get("displayValue")) for z in c.get("linescores", [])]
        return o, dict(gid=i, date=ids[i], home=H["team"]["abbreviation"], away=A["team"]["abbreviation"], hs=fl(H["score"]), as_=fl(A["score"]), hq=" ".join(f"{z:.0f}" for z in ln(H)), aq=" ".join(f"{z:.0f}" for z in ln(A)))
    with ThreadPoolExecutor(4) as ex:
        for o, g in ex.map(one, ids): rows += o; gs += [g] if g else []
    save(f, rows, ["gid", "pid"]); save(fg, gs, ["gid"])
def inj():   # ESPN's league injury lists
    os.makedirs("data/injuries/espn", exist_ok=True)
    for sp, lg in (("nba", "basketball/nba"), ("nfl", "football/nfl"), ("nhl", "hockey/nhl"), ("ncaaf", "football/college-football"), ("ncaab", "basketball/mens-college-basketball")):
        o = [dict(team=t.get("displayName", ""), player=i["athlete"]["displayName"], pos=i["athlete"].get("position", {}).get("abbreviation", ""), status=i.get("status", ""), detail=" ".join(str((i.get("details") or {}).get(k) or "") for k in ("type", "detail")).strip(), back=(i.get("details") or {}).get("returnDate", ""), note=(i.get("shortComment") or "")[:160], at=i.get("date", "")[:10]) for t in get(f"{E}{lg}/injuries").get("injuries", []) for i in t.get("injuries", []) if i.get("athlete")]
        print("injuries", sp, len(o)); json.dump(dict(at=int(time.time()), rows=o), open(f"data/injuries/espn/{sp}.json", "w"), separators=(",", ":"))
for j in (sys.argv[1:] or ["nba", "nhl", "college", "inj"]):
    try:
        if j == "nhl": nhl()
        elif j == "nba": nba()
        elif j == "inj": inj()
        elif j == "nhl_last": nhl("2025-26", "2025-10-07", "2026-04-19")
        elif j == "college": college("ncaaf", "football/college-football", "cfb", "2026"); college("ncaab", "basketball/mens-college-basketball", "cbb", "2026-27")
    except Exception as e: print("::warning::", j, repr(e)[:300]); import traceback; traceback.print_exc()
