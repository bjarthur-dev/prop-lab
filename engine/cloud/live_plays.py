"""Play-by-play of finished NBA games from ESPN's public JSON (no key), reduced to stat events, to test live prop chances.
    python engine/cloud/live_plays.py 2026-11-20 2026-12-29   -> data/live_bt/plays.csv.gz (date, game, pid, name, sec elapsed, pts, reb, ast, fg3m) + games.csv + probe.txt
"""
import csv, gzip, json, sys, time, urllib.request, datetime as dt, os
from concurrent.futures import ThreadPoolExecutor
B = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
def get(u):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab research"}), timeout=30) as r: return json.load(r)
        except Exception as e: err = e; time.sleep(1.5 * (i + 1))
    print("gave up", u, err); return None
def clock(s): m = s.split(":"); return float(m[0]) * 60 + float(m[1]) if len(m) == 2 else float(m[0] or 0)
def fixture():
    # small real samples so the app's parser can be tested offline
    o = {}
    for sp, day in (("basketball/nba", ""), ("football/nfl", "?dates=20261227"), ("football/nfl", ""), ("football/college-football", "")):
        R = f"https://site.api.espn.com/apis/site/v2/sports/{sp}"; b = get(f"{R}/scoreboard{day}"); ids = [e["id"] for e in b["events"] if e["status"]["type"]["state"] != "pre"]
        ev = [dict(id=e["id"], date=e["date"], status=e["status"], competitions=[dict(competitors=[dict(homeAway=c["homeAway"], score=c.get("score"), team={k: c["team"].get(k) for k in ("displayName", "abbreviation")}) for c in e["competitions"][0]["competitors"]], situation=e["competitions"][0].get("situation"))]) for e in b["events"]]
        o[sp + day] = dict(events=ev, size=len(json.dumps(b)))
        if ids and "college" not in sp: x = get(f"{R}/summary?event={ids[0]}"); o[sp + day]["summary"] = dict(boxscore=dict(players=x["boxscore"].get("players")), wp=(x.get("winprobability") or [])[-2:]); o[sp + day]["sumsize"] = len(json.dumps(x))
    json.dump(o, open("data/live_bt/fixture.json", "w")); print({k: (v["size"], v.get("sumsize")) for k, v in o.items()})
def main():
    if sys.argv[1] == "fixture": return fixture()
    a, b = (dt.date.fromisoformat(x) for x in sys.argv[1:3]); ev = []; P = []; G = []; probe = []
    while a <= b:
        d = get(f"{B}/scoreboard?dates={a:%Y%m%d}") or {}
        for e in d.get("events", []):
            if e["status"]["type"]["completed"]: ev.append((a.isoformat(), e["id"], e["shortName"]))
        a += dt.timedelta(1)
    print(len(ev), "games")
    def one(x):
        day, gid, nm = x; s = get(f"{B}/summary?event={gid}")
        if not s: return [], None, None
        ath = {}; tot = {}
        for t in s.get("boxscore", {}).get("players", []):
            st = t["statistics"][0]
            for p in st["athletes"]:
                ath[p["athlete"]["id"]] = p["athlete"]["displayName"]
                if p.get("stats"): tot[p["athlete"]["id"]] = dict(zip(st.get("names") or st.get("keys"), p["stats"]))
        out = []; sc = []
        for q in s.get("plays", []):
            per = q["period"]["number"]; c = clock(q["clock"]["displayValue"]); el = (per - 1) * 720 + 720 - c if per <= 4 else 2880 + (per - 5) * 300 + 300 - c
            w = [z["athlete"]["id"] for z in q.get("participants", []) if "athlete" in z]; ty = q["type"]["text"]; tx = q.get("text", "")
            if q.get("homeScore") is not None: sc.append((el, q["awayScore"], q["homeScore"]))
            if not w: continue
            if q.get("scoringPlay"):
                v = q.get("scoreValue") or 0; out.append((w[0], el, v, 0, 0, int(v == 3)))
                if len(w) > 1 and "assist" in tx: out.append((w[1], el, 0, 0, 1, 0))
            elif "Rebound" in ty: out.append((w[0], el, 0, 1, 0, 0))
        bad = 0; keys = list(next(iter(tot.values()), {}).keys())
        for i, t in tot.items():
            m = [sum(r[k] for r in out if r[0] == i) for k in (2, 3, 4, 5)]
            try: bad += [int(t["PTS"]), int(t["REB"]), int(t["AST"]), int(t["3PT"].split("-")[0])] != m
            except Exception: bad = -1; break
        q4 = [(round(e), x, y) for e, x, y in sc]; step = {}; [step.__setitem__(int(e // 120), (x, y)) for e, x, y in q4]
        return [(day, gid, i, ath.get(i, "?"), round(e), *z) for i, e, *z in out], (day, gid, nm, len(tot), bad, json.dumps(step)), keys
    with ThreadPoolExecutor(6) as ex:
        for r, g, k in ex.map(one, ev):
            P += r
            if g: G.append(g); probe.append(str(k)) if len(probe) < 2 else None
    d = get(f"{B}/summary?event={ev[-1][1]}"); st = d["header"]["competitions"][0]; probe += [json.dumps(st)[:1500], json.dumps(d["boxscore"]["players"][0]["statistics"][0]["athletes"][0])[:900], json.dumps(d["plays"][30])[:900]]
    x = get(f"{B}/scoreboard"); probe.append(json.dumps(x["events"][0])[:3500])
    for sp in ("football/nfl", "football/college-football", "basketball/mens-college-basketball", "hockey/nhl"):
        z = get(f"https://site.api.espn.com/apis/site/v2/sports/{sp}/scoreboard"); probe.append(f"{sp} {len((z or {}).get('events', []))} " + json.dumps(((z or {}).get("events") or [{}])[0].get("status")))
    os.makedirs("data/live_bt", exist_ok=True)
    with gzip.open("data/live_bt/plays.csv.gz", "wt", newline="") as f: w = csv.writer(f); w.writerow("date game pid name sec pts reb ast fg3m".split()); w.writerows(P)
    with open("data/live_bt/games.csv", "w", newline="") as f: w = csv.writer(f); w.writerow("date game name players bad score".split()); w.writerows(G)
    open("data/live_bt/probe.txt", "w").write("\n\n".join(probe)); print(len(P), "events")
if __name__ == "__main__": main()
