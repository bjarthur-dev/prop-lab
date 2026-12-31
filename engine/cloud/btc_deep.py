"""Longer Bitcoin contracts, in depth, to test our model where it is used alone (1 to 20 hours out).
    python engine/cloud/btc_deep.py probe|kalshi|poly
kalshi: every strike of the longer daily contracts, quoted every 30 minutes, as far back as the public history goes -> hist/deep_kalshi.csv.gz
poly: Polymarket's 4-hour (and 1-hour) up or down markets with their price path -> hist/deep_poly.csv.gz"""
import json, sys, time; sys.path.insert(0, "engine/cloud")
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from pred_data import get, num, ts, K, H
G, C = "https://gamma-api.polymarket.com", "https://clob.polymarket.com"
def j(x): return json.loads(x) if isinstance(x, str) else x
def probe():
    now = int(time.time()); t = lambda f, *a, **k: (lambda r: print(json.dumps(r)[:900] if not isinstance(r, str) else r, "\n", flush=True))(tr(f, *a, **k))
    def tr(f, *a, **k):
        try: return f(*a, **k)
        except Exception as e: return "ERR " + repr(e)[:300]
    print("cutoff"); t(get, K + "/historical/cutoff"); print("hist markets"); t(get, K + "/historical/markets", series_ticker="KXBTCD", limit=2)
    r = tr(get, K + "/historical/markets", series_ticker="KXBTCD", limit=2); m = (r.get("markets") or [None])[0] if isinstance(r, dict) else None
    if m: print("hist candles", m["ticker"]); c = ts(m["close_time"]); t(get, f"{K}/historical/markets/{m['ticker']}/candlesticks", start_ts=c - 6 * 3600, end_ts=c, period_interval=60)
    for s in ("KXBTCD", "KXBTC", "KXBTCMAXD", "KXBTC4H", "KXBTCH4", "KXBTC1H", "KXBTCUPDOWN"): print("series", s); t(get, K + "/series/" + s)
    b = now // 14400 * 14400
    for off in (0, 3600, -3600): print("poly 4h", b + off); t(get, G + "/events", slug=f"btc-updown-4h-{b + off}")
    r = tr(get, G + "/events", slug=f"btc-updown-4h-{b + 3600}")
    r = tr(get, G + "/events", series_slug="btc-up-or-down-4h", closed="true", limit=2, order="endDate", ascending="false"); print("poly series"); t(lambda: r)
    if isinstance(r, list) and r:
        mk = r[0]["markets"][0]; print("history", mk["slug"]); t(get, C + "/prices-history", market=j(mk["clobTokenIds"])[0], startTs=ts(r[0]["endDate"]) - 14400, endTs=ts(r[0]["endDate"]), fidelity=5)
ET = "America/New_York"
def kalshi(days=270):
    now = pd.Timestamp.now(tz=ET).normalize(); cut = ts(get(K + "/historical/cutoff")["market_settled_ts"]); D = [now - pd.Timedelta(days=i) for i in range(1, days)]; R = []
    def ev(d):
        d = pd.Timestamp(d.date(), tz=ET); e = f"KXBTCD-{d:%y%b%d}".upper() + "17"; c = int((d + pd.Timedelta("17h")).timestamp()); old = c < cut; out = []; cur = ""
        while True:
            q = dict(event_ticker=e, limit=1000); q.update(cursor=cur) if cur else None
            try: r = get(K + ("/historical/markets" if old else "/markets"), **q)
            except RuntimeError as x: return [("err", str(x)[:90])]
            for m in r.get("markets") or []:
                k0, x = num(m.get("floor_strike")), num(m.get("expiration_value"))
                if k0 and x and m.get("result") in ("yes", "no") and abs(k0 / x - 1) < .1 and round(k0 + .01) % 500 == 0: out.append((e, c, old, m["ticker"], k0, m["result"], ts(m["open_time"])))
            cur = r.get("cursor")
            if not cur or not r.get("markets"): break
        return out
    with ThreadPoolExecutor(5) as ex: M = [m for o in ex.map(ev, D) for m in o]
    er = [m for m in M if m[0] == "err"]; M = [m for m in M if m[0] != "err"]; print(len(M), "markets", len({m[0] for m in M}), "days; errors", len(er), er[:2], flush=True)
    g = lambda x, k: num((x.get(k) or {}).get("close_dollars", (x.get(k) or {}).get("close")))
    def cn(m):
        e, c, old, tk, k0, res, op = m; u = f"{K}/historical/markets/{tk}/candlesticks" if old else f"{K}/series/KXBTCD/markets/{tk}/candlesticks"
        try: r = get(u, start_ts=max(op, c - 86400), end_ts=c, period_interval=60)
        except RuntimeError as x: return []
        return [(tk, c, int(x["end_period_ts"]), k0, g(x, "yes_bid"), g(x, "yes_ask"), num(x.get("volume_fp", x.get("volume"))), int(res == "yes")) for x in r.get("candlesticks") or []]
    with ThreadPoolExecutor(7) as ex:
        for i, o in enumerate(ex.map(cn, M)):
            R += o
            if i % 1000 == 0: print(i, len(R), flush=True)
    d = pd.DataFrame(R, columns=["ticker", "close", "t", "strike", "bid", "ask", "vol", "yes"]).dropna(); d.to_csv(f"{H}/deep_kalshi.csv.gz", index=False); print(len(d), d.close.nunique(), pd.to_datetime(d.close.min(), unit="s"))
def poly(days=300):
    now = int(time.time()); day = pd.Timestamp.now(tz=ET).normalize(); S = sorted({int((pd.Timestamp((day - pd.Timedelta(days=i)).date(), tz=ET) + pd.Timedelta(hours=h)).timestamp()) for i in range(days) for h in range(0, 24, 4)}); S = [x for x in S if x + 14400 < now - 1800]; bad = []
    def one(a):
        try:
            E = get(G + "/events", slug=f"btc-updown-4h-{a}")
            if not E: return []
            m = E[0]["markets"][0]; o, p, tk = j(m["outcomes"]), j(m["outcomePrices"]), j(m["clobTokenIds"]); u = o.index("Up"); r = float(p[u])
            if r not in (0., 1.): return []
            h = get("https://data-api.polymarket.com/v2/prices-history", token_id=tk[u], start=a - 1800, end=a + 14400, bucketSeconds=300)
            if not bad: bad.append(1); print("sample", json.dumps(h)[:500], flush=True)
            h = h.get("history", h.get("data", [])) if isinstance(h, dict) else h
            return [(a, int(float(x.get("t", x.get("timestamp", x.get("ts"))))), float(x.get("p", x.get("price", x.get("close")))), int(r), float(m.get("volumeNum") or m.get("volume") or 0)) for x in h]
        except Exception as x: bad.append(repr(x)[:300]); return []
    R = []
    with ThreadPoolExecutor(5) as ex:
        for i, o in enumerate(ex.map(one, S[::-1])):
            R += o
            if i % 300 == 0: print(i, len(R), bad[1:3], flush=True)
    d = pd.DataFrame(R, columns=["start", "t", "p", "up", "vol"]); d.to_csv(f"{H}/deep_poly.csv.gz", index=False); print(len(d), d.start.nunique(), "windows", pd.to_datetime(d.start.min(), unit="s") if len(d) else "")
if __name__ == "__main__": [globals()[a]() for a in sys.argv[1:]]
