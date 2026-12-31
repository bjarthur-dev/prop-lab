"""Live scores and Bitcoin market prices for the phone when the laptop is off (GitHub Actions, workflow phone.yml).
    python engine/cloud/app_live.py scores [YYYY-MM-DD] [--all]   -> data/app/live.json   (same shape the laptop app sends to feed/live)
    python engine/cloud/app_live.py btc                           -> data/app/btck.json   (Kalshi ladder, Polymarket 4-hour, options swing, spot)
Scores: NBA, NFL and college football from api-sports (keys in secrets, 100 requests a day per sport and key, 14 kept back for the morning box scores),
hockey from the official NHL site. Player stats are only pulled for games an open bet or tracked pick is in; --all pulls every started game (testing).
A player whose stat names aren't recognised is left out, never written as zero, because the app settles bets from these numbers."""
import datetime as dt, json, os, re, statistics as S, sys, time, unicodedata, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from live_track import api, STATE, RESERVE, KEYS, ET
UA = {"User-Agent": "prop-lab phone feed"}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20) as r: return json.load(r)
def plain(s): return unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower()
def nk(s): return re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", plain(s)))      # must match nk() in the app
def gk(s): return re.sub(r"[^a-z0-9@]", "", re.sub(r"\bst\b\.?", "state", plain(s).replace("los angeles clippers", "la clippers")))
def F(x):
    try: return float(str(x).split("-")[0].split("/")[0] or 0)
    except ValueError: return 0.0
def secs(c): m = re.match(r"(\d+):(\d+)", str(c or "")); return int(m[1]) * 60 + int(m[2]) if m else 0
def rem(per, clock, q, n):      # share of regulation left
    return max(0.0, clock / (q * n) if per > n else (q * n - (per - 1) * q - (q - clock)) / (q * n))

def wanted():
    """games and players in open bets and tracked picks, from the app's own copy"""
    G, P, words, full = set(), {}, "", {}
    try: docs = json.load(open("data/app/app_export.json"))["docs"]
    except Exception: docs = {}
    for c in ("bets", "track"):
        for b in docs.get(c, {}).values():
            if b.get("status") != "open": continue
            G |= {gk(z["g"]) for z in b.get("lg") or [] if z.get("g")}; full.update({gk(z["g"]): z["g"] for z in b.get("lg") or [] if z.get("g")})
            for l in b.get("legs") or []:
                m = re.match(r"(.*?)\s+(over|under|more|less)\s", str(l), re.I); words += " " + plain(l)
                if m: P[nk(m[1])] = m[1]
    try:
        D = json.load(open("data/app/board.json"))
        for r in D["rows"] + D.get("gl", []): full.setdefault(gk(r["g"]), r["g"])
        for r in D["rows"]:
            if nk(r["p"]) in P: G.add(gk(r["g"]))
    except Exception: pass
    FULL.update(full); return G, P, words
FULL = {}
def fix_teams(a, h):
    """college feeds say Auburn where DraftKings and the board say Auburn Tigers"""
    for k, v in FULL.items():
        x, y = k.split("@")
        if x.startswith(gk(a)) and y.startswith(gk(h)): return v.split("@")
    return a, h
def alias(P, who):
    """some feeds shorten a first name (A Bailey, Ron Holland). Take it only when one player fits and one first name starts the other, so Jalen never becomes Jaylin"""
    for k, raw in who.items():
        if k in P: continue
        w = raw.split(); f, last = nk(w[0]), nk(" ".join(w[1:]))
        c = [q for q in P if last and q.endswith(last) and q[:-len(last)] and (f.startswith(q[:-len(last)]) or q[:-len(last)].startswith(f))]
        if len(c) == 1: P[k] = dict(P[c[0]]); print("matched", c[0], "to", raw)

def team_hit(g, words): return any(len(w) > 3 and w in words for n in (g["an"], g["hn"]) for w in plain(n).split()[-1:] + plain(n).split()[:1])
def G0(i, s, t, st, txt, a, h, an, hn, as_, hs, r): return dict(id=str(i), s=s, t=int(t * 1000), d=dt.datetime.fromtimestamp(t, ET).date().isoformat(), st=st, txt=txt, a=a, h=h, an=an, hn=hn, **{"as": int(as_ or 0)}, hs=int(hs or 0), r=0 if st == "post" else 1 if st == "pre" else round(r, 4), wp=None)

def nba(day, need, every):
    B, G, P = "https://v2.nba.api-sports.io", [], {}
    d0 = dt.date.fromisoformat(day)
    for g in [x for d in (d0, d0 + dt.timedelta(1)) for x in api(B, "games", date=d.isoformat())]:
        t = dt.datetime.fromisoformat(g["date"]["start"].replace("Z", "+00:00")).timestamp()
        if dt.datetime.fromtimestamp(t, ET).date() != d0: continue
        s = g.get("status") or {}; long = str(s.get("long", "")).lower(); st = "post" if long == "finished" else "in" if "play" in long or s.get("halftime") else "pre"
        per = int((g.get("periods") or {}).get("current") or 0); clk = secs(s.get("clock")) or (0 if ":" in str(s.get("clock") or "") else int(F(s.get("clock"))))
        a, h = g["teams"]["visitors"], g["teams"]["home"]; half = bool(s.get("halftime"))
        if st == "in" and not clk and not half: clk = 0
        x = G0(g["id"], "nba", t, st, "Final" if st == "post" else "Halftime" if half else f"{s.get('clock') or '0:00'} - Q{per}" if st == "in" else "", a["code"], h["code"], a["name"], h["name"], g["scores"]["visitors"].get("points"), g["scores"]["home"].get("points"), .5 if half else rem(max(per, 1), clk, 720, 4))
        G.append(x)
        if st == "pre" or not (every or gk(f"{x['an']}@{x['hn']}") in need): continue
        if STATE["rem"].get(B, 99) <= RESERVE and STATE["key"] + 1 >= len(KEYS): print("NBA requests low, skipping", x["a"], x["h"]); continue
        for p in api(B, "players/statistics", game=g["id"]):
            m = F(str(p.get("min") or 0).split(":")[0])
            if not m or p.get("points") is None: continue
            P[nk(f"{p['player'].get('firstname') or ''} {p['player'].get('lastname') or ''}")] = dict(g=x["id"], t=(p.get("team") or {}).get("name", ""), min=m, pts=F(p["points"]), reb=F(p.get("totReb")), ast=F(p.get("assists")), fg3m=F(p.get("tpm")))
    return G, P

def ncaaf_nfl(day, sp, need, words, every):
    B, G, P = "https://v1.american-football.api-sports.io", [], {}; d0 = dt.date.fromisoformat(day); seen = set()
    for g in [x for d in (d0, d0 + dt.timedelta(1)) for x in api(B, "games", date=d.isoformat(), league=1 if sp == "nfl" else 2)]:
        m = g["game"]; t = float(m["date"]["timestamp"]); sh = str((m.get("status") or {}).get("short") or "").upper(); tm = (m.get("status") or {}).get("timer")
        if dt.datetime.fromtimestamp(t, ET).date() != d0 or m["id"] in seen: continue
        seen.add(m["id"]); st = "post" if sh in ("FT", "AOT") else "in" if sh in ("Q1", "Q2", "Q3", "Q4", "OT", "HT") else "pre"
        a, h = g["teams"]["away"], g["teams"]["home"]; an, hn = fix_teams(a["name"], h["name"]) if sp == "ncaaf" else (a["name"], h["name"]); per = {"Q1": 1, "Q2": 2, "HT": 2, "Q3": 3, "Q4": 4, "OT": 5}.get(sh, 1)
        x = G0(m["id"], sp, t, st, "Final" if st == "post" else "Halftime" if sh == "HT" else f"{tm or '0:00'} - {sh}" if st == "in" else "", a.get("code") or a["name"].split()[-1][:3].upper(), h.get("code") or h["name"].split()[-1][:3].upper(), an, hn, g["scores"]["away"].get("total"), g["scores"]["home"].get("total"), .5 if sh == "HT" else rem(per, secs(tm), 900, 4))
        hit = gk(f"{x['an']}@{x['hn']}") in need
        if sp == "ncaaf" and not hit and not team_hit(x, words) and not every: continue
        if sp == "ncaaf": x["use"] = 1
        G.append(x)
        if st == "pre" or not (every or hit): continue
        for T in api(B, "games/statistics/players", id=m["id"]):
            for grp in T.get("groups", []):
                nm = str(grp.get("name", "")).lower()
                for p in grp.get("players", []):
                    v = {re.sub(r"[^a-z]", "", str(s.get("name", "")).lower()): s.get("value") for s in p.get("statistics", [])}; o = {}
                    pick = lambda *K: next((v[k] for k in K if k in v), None)
                    if nm == "passing": c = str(pick("compatt", "completionsattempts", "ca") or ""); o = dict(passy=pick("yards"), ptd=pick("passingtouchdowns", "passingtouchdown", "touchdowns"), pint=pick("interceptions"), **(dict(zip(("pcm", "pat"), re.split(r"[/-]", c))) if re.match(r"\d+[/-]\d+", c) else {}))
                    elif nm == "rushing": o = dict(car=pick("totalrushes", "carries", "attempts"), rushy=pick("yards"))
                    elif nm == "receiving": o = dict(rec=pick("totalreceptions", "receptions"), recy=pick("yards"))
                    else: continue
                    if any(q is None for q in o.values()) or (nm == "passing" and "pcm" not in o): print("unknown stat names", nm, sorted(v)); continue
                    P.setdefault(nk(p["player"]["name"]), dict(g=x["id"], t=(T.get("team") or {}).get("name", ""))).update({k: F(q) for k, q in o.items()})
    return G, P

def nhl(day, need, words, every):
    G, P = [], {}
    for g in get(f"https://api-web.nhle.com/v1/score/{day}").get("games", []):
        t = dt.datetime.fromisoformat(g["startTimeUTC"].replace("Z", "+00:00")).timestamp(); gs = g.get("gameState"); st = "post" if gs in ("OFF", "FINAL") else "in" if gs in ("LIVE", "CRIT") else "pre"
        b = get(f"https://api-web.nhle.com/v1/gamecenter/{g['id']}/boxscore"); a, h = b["awayTeam"], b["homeTeam"]
        full = lambda T: f"{T.get('placeName', {}).get('default', '')} {T.get('commonName', {}).get('default', '')}".replace("Utah Utah", "Utah").strip()
        per = (b.get("periodDescriptor") or {}).get("number") or 1; ck = b.get("clock") or {}; it = ck.get("inIntermission")
        x = G0(g["id"], "nhl", t, st, "Final" if st == "post" else f"End of period {per}" if it else f"{ck.get('timeRemaining', '')} - P{per}" if st == "in" else "", a["abbrev"], h["abbrev"], full(a), full(h), a.get("score"), h.get("score"), rem(per, 0 if it else ck.get("secondsRemaining") or 0, 1200, 3))
        hit = gk(f"{x['an']}@{x['hn']}") in need
        if not hit and not team_hit(x, words) and not every: continue
        x["use"] = 1; G.append(x)
        if st == "pre" or not (every or hit): continue
        for side, T in (("awayTeam", a), ("homeTeam", h)):
            r = get(f"https://api-web.nhle.com/v1/roster/{T['abbrev']}/current"); N = {p["id"]: f"{p['firstName']['default']} {p['lastName']['default']}" for k in ("forwards", "defensemen", "goalies") for p in r.get(k, [])}
            tb = (b.get("playerByGameStats") or {}).get(side) or {}
            for p in tb.get("forwards", []) + tb.get("defense", []) + tb.get("goalies", []):
                if p["playerId"] not in N or str(p.get("toi") or "00:00") == "00:00": continue
                P[nk(N[p["playerId"]])] = dict(g=x["id"], t=full(T), **(dict(sv=F(p["saves"])) if "saves" in p else dict(pts=F(p.get("goals")) + F(p.get("assists")), ast=F(p.get("assists")), sog=F(p.get("sog")), blk=F(p.get("blockedShots")))))
    return G, P

def scores(day, every):
    need, who, words = wanted(); G, P, bad = [], {}, []
    for nm, f in (("nba", lambda: nba(day, need, every)), ("nfl", lambda: ncaaf_nfl(day, "nfl", need, words, every)), ("ncaaf", lambda: ncaaf_nfl(day, "ncaaf", need, words, every)), ("nhl", lambda: nhl(day, need, words, every))):
        try: g, p = f(); G += g; P.update(p); print(nm, len(g), "games", len(p), "players", {x["st"] for x in g})
        except Exception as e: bad.append(nm); print(f"::warning::{nm}: {e!r}")
    alias(P, who)
    if not every: P = {k: v for k, v in P.items() if k in who}
    J = dict(at=int(time.time() * 1000), src="cloud", g=G, p=P, o={}, bad=bad); json.dump(J, open("data/app/live.json", "w"), separators=(",", ":"))
    json.dump(dict(at=J["at"], json=json.dumps(J, separators=(",", ":"))), open("data/app/live_doc.json", "w"))
    print(len(G), "games", len(P), "players; requests left", STATE["rem"])
    # when to look again: nothing on = stop (0). Otherwise as often as today's requests allow, 2 to 6 minutes
    now = time.time() * 1000; mine = [g for g in G if gk(f"{g['an']}@{g['hn']}") in need or (g.get("use") and team_hit(g, words)) or team_hit(g, words)]; on = [g for g in mine if g["st"] == "in" or (g["st"] == "pre" and g["t"] - now < 30 * 6e4)]
    lim = [v for v in STATE["rem"].values() if v is not None]; room = max(0, min(lim) - RESERVE) if lim else 999; per = max(2, 1 + len([g for g in on if g["s"] != "nhl"])) ; nap = min(360, max(120, 150 * 60 / max(1, room / per)))
    open("/tmp/nap", "w").write(str(int(nap) if on and room > per else 0)); print("open-bet games:", [f"{g['a']}@{g['h']} {g['st']}" for g in mine], "next look in", int(nap) if on else 0)

def btc():
    K = "https://api.elections.kalshi.com/trade-api/v2/markets?status=open&limit=1000&series_ticker="; n = int(time.time()); out = []; PX = []
    for u, f in (("https://api.exchange.coinbase.com/products/BTC-USD/ticker", lambda d: (F(d["bid"]) + F(d["ask"])) / 2), ("https://api.kraken.com/0/public/Ticker?pair=XBTUSD", lambda d: F(list(d["result"].values())[0]["c"][0])), ("https://www.bitstamp.net/api/v2/ticker/btcusd/", lambda d: F(d["last"])), ("https://api.gemini.com/v1/pubticker/btcusd", lambda d: F(d["last"]))):
        try: PX.append(f(get(u)))
        except Exception as e: print(u, repr(e)[:80])
    for se in ("KXBTC15M", "KXBTCD"):
        c = ""
        for _ in range(4):
            try: d = get(f"{K}{se}&min_close_ts={n}&max_close_ts={n + 108000}" + (f"&cursor={c}" if c else ""))
            except Exception as e: print(se, repr(e)[:120]); break
            for m in d.get("markets") or []:
                b, a, k = F(m.get("yes_bid_dollars")), F(m.get("yes_ask_dollars")), F(m.get("floor_strike"))
                if 0 < b < a < 1 and a - b <= .06 and k > 0: out.append(dict(se=se, b=b, a=a, p=round((a + b) / 2, 4), k=k, t=int(dt.datetime.fromisoformat(m["close_time"].replace("Z", "+00:00")).timestamp() * 1000), v=F(m.get("volume_24h_fp")), oi=F(m.get("open_interest_fp"))))
            c = d.get("cursor")
            if not c: break
    J = dict(at=int(time.time() * 1000), px=round(S.median(PX), 2) if PX else 0, kal=out, p4=None, iv=None)
    # Polymarket's 4-hour blocks start at 0, 4, 8, 12, 16, 20 Eastern
    now = dt.datetime.now(ET); st = now.replace(hour=now.hour // 4 * 4, minute=0, second=0, microsecond=0).timestamp()
    try:
        X = get(f"https://gamma-api.polymarket.com/events?slug=btc-updown-4h-{int(st)}")
        if X and X[0].get("markets"):
            m = X[0]["markets"][0]; o = json.loads(m["outcomes"]) if isinstance(m["outcomes"], str) else m["outcomes"]; b, a = F(m.get("bestBid")), F(m.get("bestAsk"))
            C = get(f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60&start={int(st)}&end={int(st) + 60}"); k0 = next((c[3] for c in C if c[0] == int(st)), 0)
            if 0 < b < a and a - b <= .08 and k0: J["p4"] = dict(t=int((st + 14400) * 1000), p=(a + b) / 2 if o[0] == "Up" else 1 - (a + b) / 2, k0=k0)
    except Exception as e: print("polymarket", repr(e)[:120])
    try:
        x = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7); x = x.replace(hour=8, minute=0) + dt.timedelta(days=x.hour >= 8)
        J["iv"] = F(get(f"https://www.deribit.com/api/v2/public/ticker?instrument_name=BTC-{x.day}{x:%b}{x:%y}-{round(J['px'] / 1000) * 1000}-C".upper().replace("HTTPS://WWW.DERIBIT.COM/API/V2/PUBLIC/TICKER?INSTRUMENT_NAME=", "https://www.deribit.com/api/v2/public/ticker?instrument_name="))["result"]["mark_iv"]) / 100 or None
    except Exception as e: print("deribit", repr(e)[:120])
    json.dump(dict(at=J["at"], json=json.dumps(J, separators=(",", ":"))), open("data/app/btck_doc.json", "w")); open("/tmp/nap", "w").write("60"); print(J["px"], len(out), "Kalshi prices", J["p4"], J["iv"])

if __name__ == "__main__":
    A = sys.argv[1:]
    if A[0] == "btc": btc()
    else: scores(next((a for a in A[1:] if a[0] == "2"), (dt.datetime.now(ET) - dt.timedelta(hours=6)).date().isoformat()), "--all" in A)
