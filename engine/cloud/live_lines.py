"""In-game prices for the app's Live value page (GitHub Actions, workflow phone.yml with what=lines).
DraftKings' moneyline, spread and total for every game in progress, what the other books and Kalshi say about the same bet, and nothing from our own model (the app adds that from the live score).
    python engine/cloud/live_lines.py   -> data/app/lines_doc.json, one line per price in data/live_bt/log/<date>.csv
Cost: 3 credits per sport per look. It only looks at sports with a game on, stops under 1,500 credits, and stops after DAY credits a day."""
import csv, datetime as dt, glob, json, math, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
from statistics import NormalDist, median
from zoneinfo import ZoneInfo
ET = ZoneInfo("America/New_York"); N = NormalDist(); DAY = 450
KEYS = list(dict.fromkeys(k for k in (os.environ.get("ODDS_API_KEY_1"), os.environ.get("ODDS_API_KEY_2"), os.environ.get("ODDS_API_KEY")) if k))
SP = dict(nba=("basketball_nba", "KXNBAGAME", 200), ncaab=("basketball_ncaab", "KXNCAAMBGAME", 170), nfl=("americanfootball_nfl", "KXNFLGAME", 260), ncaaf=("americanfootball_ncaaf", "KXNCAAFGAME", 280), nhl=("icehockey_nhl", "KXNHLGAME", 200))
W = dict(pinnacle=3, fanduel=1.5, betonlineag=1.5, kalshi=3); SD = dict(nba=12, ncaab=11, nfl=13, ncaaf=15, nhl=2.4)
BOOKS = "fanduel,draftkings,betmgm,williamhill_us,espnbet,fanatics,betrivers,pinnacle,betonlineag"
gk = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"\bst\b\.?", "state", unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().replace("los angeles clippers", "la clippers")))
load = lambda p, d: json.load(open(p)) if os.path.exists(p) else d
ts = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
dec = lambda o: 1 + o / 100 if o > 0 else 1 + 100 / abs(o)
def web(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab phone feed"}), timeout=20) as r: return json.load(r), r.headers
def odds(sport):
    for k in KEYS:
        try: return web(f"https://api.the-odds-api.com/v4/sports/{sport}/odds?" + urllib.parse.urlencode(dict(apiKey=k, markets="h2h,spreads,totals", bookmakers=BOOKS, oddsFormat="american")))
        except urllib.error.HTTPError as e:
            if e.code not in (401, 429): raise RuntimeError(f"odds api {e.code}") from None
    raise RuntimeError("every key is out of credits")
def nov(a, b):      # power method: takes more of the cut out of longshots
    lo, hi = .5, 3.
    for _ in range(40):
        m = (lo + hi) / 2
        if a ** -m + b ** -m > 1: lo = m
        else: hi = m
    return a ** -hi
z = lambda p: N.inv_cdf(min(.997, max(.003, p)))
def today(now):     # games that should be on now, from the pregame files: {sport: {event: [start, home spread]}}
    G = {}
    for sp in SP:
        g = {}
        for d in {(now - dt.timedelta(hours=h)).date().isoformat() for h in (0, 5)}:
            for f in sorted(glob.glob(f"data/odds/{sp}/{d}/games_*.csv"))[-60:]:
                S = {}
                for r in csv.DictReader(open(f)):
                    t = ts(r["start"]); e = g.setdefault(r["event_id"], [t, None]); e[0] = max(e[0], t)
                    if r["market"] == "spreads" and r["name"] == r["home"] and ts(r["snap_et"]) < t: S.setdefault(r["event_id"], []).append(float(r["point"]))
                for k, v in S.items(): g[k][1] = median(v)
        G[sp] = g
    return G
def kalshi(series):
    O = {}; c = ""
    for _ in range(3):
        d, _h = web(f"https://api.elections.kalshi.com/trade-api/v2/markets?status=open&limit=1000&series_ticker={series}" + (f"&cursor={c}" if c else ""))
        for m in d.get("markets") or []:
            try: b, a = float(m.get("yes_bid_dollars") or 0), float(m.get("yes_ask_dollars") or 0)
            except ValueError: continue
            if 0 < b < a < 1 and a - b <= .05: O.setdefault(m["event_ticker"], []).append((gk(m.get("yes_sub_title") or ""), round((a + b) / 2, 4)))
        c = d.get("cursor")
        if not c: break
    return [v for v in O.values() if len(v) == 2]
def main():
    now = dt.datetime.now(ET); n = time.time(); st = load("status/actions.json", {}); me = st.get("odds_live", {}); day = now.date().isoformat(); spent = me.get("spent", 0) if me.get("day") == day else 0
    G = today(now); on = [sp for sp in SP if any(0 < n - t < SP[sp][2] * 60 for t, _ in G[sp].values())]; rem = [float(v["credits_remaining"]) for k, v in sorted(st.items(), key=lambda q: str(q[1].get("last_ok", "") if isinstance(q[1], dict) else "")) if k.startswith("odds") and isinstance(v, dict) and v.get("tier") == "paid" and v.get("credits_remaining")]
    why = "" if on else "No games are on right now."; left = rem[-1] if rem else 9999
    if on and left < 1500: why = "Price credits are too low this month."; on = []
    if on and spent >= DAY: why = "Today's live price credits are used up. They reset at midnight."; on = []
    out, log, kl = [], [], {}
    for sp in on:
        try: E, h = odds(SP[sp][0])
        except Exception as e: print("::warning::", sp, e); why = str(e); continue
        left = float(h.get("x-requests-remaining") or left); spent += float(h.get("x-requests-last") or 3)
        try: kl[sp] = kalshi(SP[sp][1])
        except Exception as e: kl[sp] = []; print("kalshi", sp, repr(e)[:140])
        print(sp, len(E), "events", len(kl[sp]), "kalshi games", kl[sp][:2])
        for e in E:
            t = ts(e["commence_time"])
            if not 60 < n - t < SP[sp][2] * 60: continue
            P = {}
            for bk in e.get("bookmakers", []):
                for m in bk.get("markets", []):
                    o = {q["name"]: q for q in m.get("outcomes", [])}; A, B = (o.get("Over"), o.get("Under")) if m["key"] == "totals" else (o.get(e["home_team"]), o.get(e["away_team"]))
                    if not A or not B or min(abs(A["price"]), abs(B["price"])) < 100: continue
                    a, b = dec(A["price"]), dec(B["price"])
                    if not -.02 < 1 / a + 1 / b - 1 < .2: continue
                    P.setdefault(m["key"], []).append(dict(b=bk["key"], L=float(A.get("point") or 0), a=A["price"], c=B["price"], p=nov(a, b), u=ts(m.get("last_update") or bk["last_update"])))
            ha, aw = gk(e["home_team"]), gk(e["away_team"]); k = next((v for v in kl[sp] if any(x and ha.startswith(x) for x, _ in v) and any(x and aw.startswith(x) for x, _ in v)), None); kp = None
            if k: kh = next(p for x, p in k if ha.startswith(x)); ka = next(p for x, p in k if aw.startswith(x)); kp = kh / (kh + ka)
            g = dict(id=e["id"], s=sp, h=e["home_team"], a=e["away_team"], t=int(t * 1000), sp=(G[sp].get(e["id"]) or [0, None])[1], k=round(kp, 4) if kp else None, m=[])
            for mk, R in P.items():
                D = next((r for r in R if r["b"] == "draftkings"), None)
                if not D: continue
                O = [r for r in R if r["b"] != "draftkings" and r["u"] > D["u"] - 150]; same = [r for r in O if r["L"] == D["L"]]; q = None; how = "same"
                if mk == "h2h" and kp: same.append(dict(b="kalshi", L=0, a=None, c=None, p=kp, u=n))
                if len(same) >= 3: w = [W.get(r["b"], 1) for r in same]; q = N.cdf(sum(z(r["p"]) * v for r, v in zip(same, w)) / sum(w)); use = same
                elif mk != "h2h":       # another line: slide it, using how the books move between lines
                    use = O if mk == "totals" else O + [dict(r, L=0, h=1) for r in P.get("h2h", []) if r["b"] != "draftkings"]
                    if len({r["b"] for r in use}) >= 4:
                        w = [W.get(r["b"], 1) * (.3 if r.get("h") else 1) for r in use]; s = sum(w); lm = sum(r["L"] * v for r, v in zip(use, w)) / s; zm = sum(z(r["p"]) * v for r, v in zip(use, w)) / s; vx = sum((r["L"] - lm) ** 2 * v for r, v in zip(use, w)) / s; sg = -1 if mk == "totals" else 1
                        sl = sum((r["L"] - lm) * (z(r["p"]) - zm) * v for r, v in zip(use, w)) / s / vx if vx > 1 else 0
                        if sl * sg <= 0: sl = sg / SD[sp] * 1.5
                        sl = sg * min(max(abs(sl), 1 / SD[sp] / 1.3), .5)
                        if abs(D["L"] - lm) <= 3.5: q = N.cdf(zm + sl * (D["L"] - lm)); how = "near"
                g["m"].append(dict(m=mk, L=D["L"], a=D["a"], b=D["c"], d=round(D["p"], 4), q=round(q, 4) if q else None, n=len({r["b"] for r in use}) if q else 0, how=how if q else "", u=int(D["u"] * 1000), bk=[[r["b"], r["L"], r["a"], r["c"]] for r in O]))
                log.append([int(n), sp, e["id"], e["home_team"], e["away_team"], mk, D["L"], D["a"], D["c"], round(D["p"], 4), round(q, 4) if q else "", how if q else "", g["k"] or "", g["sp"] if g["sp"] is not None else "", int(D["u"])])
            if g["m"]: out.append(g)
    J = dict(at=int(time.time() * 1000), g=out, why=why, left=int(left), spent=int(spent)); json.dump(dict(at=J["at"], json=json.dumps(J, separators=(",", ":"))), open("data/app/lines_doc.json", "w"))
    if on: st["odds_live"] = dict(last_ok=now.isoformat(timespec="seconds"), tier="paid", credits_remaining=str(int(left)), day=day, spent=int(spent)); json.dump(st, open("status/actions.json", "w"), indent=1)
    if log:
        os.makedirs("data/live_bt/log", exist_ok=True); f = f"data/live_bt/log/{day}.csv"; new = not os.path.exists(f)
        with open(f, "a", newline="") as fh: w = csv.writer(fh, lineterminator="\n"); new and w.writerow("at,s,event,home,away,m,L,a,b,dk,books,how,kalshi,pre_spread,dk_at".split(",")); w.writerows(log)
    open("/tmp/nap", "w").write("50" if on and out else "0"); print("games on", len(out), "prices", len(log), "credits left", left, "spent on live today", spent, why)
main()
