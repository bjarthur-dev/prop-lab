"""Hockey player game logs for the app's Stats page. Runs in GitHub Actions (stats.yml); only fetches games it hasn't seen.
    python engine/cloud/sport_logs.py [nhl|nhl_last]
Source: official api-web.nhle.com box scores. College and NBA come from published data sets instead (ESPN refuses GitHub's servers; we don't get around that).
Writes engine/data/nhl/logs_<season>.csv, games_<season>.csv and names.json."""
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
for j in (sys.argv[1:] or ["nhl"]):
    try:
        if j == "nhl": nhl()
        elif j == "nhl_last": nhl("2025-26", "2025-10-07", "2026-04-19")
    except Exception as e: print("::warning::", j, repr(e)[:300])
