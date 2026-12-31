"""Keeps DraftKings prices fresh all day (GitHub Actions, keeper.yml). GitHub's own timers run hours late, so this one long job watches the clock itself.
10:30 AM ET open pull (every sport), 1:30 PM board pull, and in between and until midnight a pregame pull every 20 to 60 minutes, spaced so the month's credits last.
    python engine/cloud/keeper.py [minutes to run]"""
import calendar, datetime as dt, json, os, subprocess, sys, time
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York"); end = time.time() + 60 * float(sys.argv[1] if len(sys.argv) > 1 else 330); P = "status/keeper.json"
def sh(c, **e): return subprocess.run(c, shell=True, env={**os.environ, **e}).returncode
def load(p, d):
    try: return json.load(open(p))
    except Exception: return d
def credits():
    A = [(v.get("last_ok", ""), v.get("credits_remaining")) for k, v in load("status/actions.json", {}).items() if k.startswith("odds") and isinstance(v, dict) and v.get("tier") == "paid" and v.get("credits_remaining")]
    return float(max(A)[1]) if A else 0
def ok_today(k, now): return str(load("status/actions.json", {}).get("odds_" + k, {}).get("last_ok", ""))[:10] == now.date().isoformat()
def last_pull():
    A = [v["last_ok"] for k, v in load("status/actions.json", {}).items() if k in ("odds_open", "odds_board", "odds_pregame", "odds_pick6") and v.get("last_ok")]
    return max(dt.datetime.fromisoformat(a).timestamp() for a in A) if A else 0
def games(now):   # games starting in the next 12 hours, from the last board
    n = time.time(); return sorted({r["t"] for r in load("data/app/board.json", {}).get("rows", []) if n < r["t"] < n + 43200 and r["s"] in ("nba", "nfl")})
def gap(now, st):   # minutes to leave between pregame pulls
    G = games(now); h = (G[0] - time.time()) / 3600 if G else 99
    base = 20 if h < 2 else 30 if h < 5 else 60
    days = calendar.monthrange(now.year, now.month)[1] - now.day + 1; left = credits(); allow = (left - 200 + st["spent"]) / days - st["spent"]   # credits reset on the 1st
    cost = max(20, st.get("cost", 60)); hours = max(.5, 23 - now.hour - now.minute / 60)
    if left < 400 or allow < cost: return 1e9
    return max(base, hours * 60 / (allow / cost))
while time.time() < end:
    now = dt.datetime.now(ET); subprocess.run("git pull -q --rebase origin main", shell=True); st = load(P, {})
    if st.get("day") != now.date().isoformat(): st = dict(day=now.date().isoformat(), spent=0, pulls=0, cost=st.get("cost", 60))
    m = now.hour * 60 + now.minute; tag = None
    if m >= 630 and not ok_today("open", now): tag = "open"
    elif m >= 810 and not ok_today("board", now) and not (m > 1080): tag = "board"
    elif 540 <= m < 1425 and games(now) and time.time() - last_pull() > 60 * gap(now, st): tag = "pregame"
    if tag:
        a = credits(); r = sh(f"python engine/cloud/odds_snapshot.py {tag}", WINDOW_MIN="720"); b = credits(); c = a - b if 0 <= a - b < 3000 else 0
        st.update(spent=st["spent"] + c, pulls=st["pulls"] + 1, last=f"{now:%H:%M}", tag=tag); st["cost"] = round(.5 * st["cost"] + .5 * c) if tag == "pregame" and c else st["cost"]
        sh("python engine/app_record.py; python engine/app_board.py && python engine/app_feed.py"); st["next_gap_min"] = round(min(gap(now, st), 9999)); json.dump(st, open(P, "w"))
        sh(".github/scripts/commit.sh data status", COMMIT_MSG=f"bot: prices ({tag})"); print(f"::notice::{now:%H:%M} {tag}: {c:.0f} credits, {b:.0f} left, exit {r}", flush=True)
        if r: time.sleep(600)
    if m >= 1430 or m < 480: break   # midnight to 8 AM: nothing to do
    time.sleep(120)
