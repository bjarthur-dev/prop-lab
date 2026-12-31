"""Probe public feeds the app might use -> data/predictions/sources.txt. Now: ESPN box scores for hockey and college."""
import json, urllib.request, time
def get(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab"}), timeout=20).read())
E = "https://site.api.espn.com/apis/site/v2/sports/"; out = {}
for sp, d in (("hockey/nhl", "20261230"), ("hockey/nhl", "20261229"), ("basketball/mens-college-basketball", "20261230"), ("football/college-football", "20261230")):
    if sp in out: continue
    try:
        ev = get(f"{E}{sp}/scoreboard?dates={d}")["events"]; fin = [e for e in ev if e["status"]["type"]["state"] == "post"]
        if not fin: print(sp, d, "none final"); continue
        z = get(f"{E}{sp}/summary?event={fin[0]['id']}"); out[sp] = dict(events=fin[:2], summary=dict(boxscore=z.get("boxscore"), header=None)); print(sp, len(ev), len(json.dumps(z.get("boxscore"))))
    except Exception as e: print(sp, repr(e)[:200])
json.dump(out, open("data/live_bt/fixture2.json", "w"))
