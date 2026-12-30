"""Public prediction-market data (read-only, no keys, never trades). Runs in GitHub Actions (predictions.yml).

    python engine/cloud/pred_data.py history [--days 38]   settled Kalshi crypto contracts with minute-by-minute quotes
                                                           + Coinbase spot -> data/predictions/hist/*.csv.gz (adds new days only)
    python engine/cloud/pred_data.py compare               for each DK quote in data/predictions/quotes.csv, the matching
                                                           Kalshi quote at that minute -> data/predictions/compare.csv
Kalshi's crypto contracts settle on the average of the last 60 seconds of the CF Benchmarks index, same as DKeX.
"""
from concurrent.futures import ThreadPoolExecutor
import argparse, csv, gzip, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
import pandas as pd
K = "https://api.elections.kalshi.com/trade-api/v2"; CB = "https://api.exchange.coinbase.com"; H = "data/predictions/hist"
def get(u, **q):
    if q: u += "?" + urllib.parse.urlencode(q)
    for i in range(7):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"Accept": "application/json", "User-Agent": "prop-lab research"}), timeout=30) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504): time.sleep(1.5 * (i + 1)); continue
            raise RuntimeError(f"{e.code} {e.read()[:200]} {u[:160]}")
        except Exception: time.sleep(1.5 * (i + 1))
    raise RuntimeError("gave up: " + u[:160])
ts = lambda s: int(datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp())
def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def settled(series, a, b):
    cur, out = "", []
    while True:
        q = dict(series_ticker=series, status="settled", limit=1000, min_close_ts=a, max_close_ts=b)
        if cur: q["cursor"] = cur
        d = get(K + "/markets", **q); out += d.get("markets") or []; cur = d.get("cursor")
        if not cur: return out
        time.sleep(0.1)

SAMPLE = []
def candles(series, tick, a, b):
    d = get(f"{K}/series/{series}/markets/{tick}/candlesticks", start_ts=a, end_ts=b, period_interval=1); c = d.get("candlesticks") or []
    if c and not SAMPLE: SAMPLE.append(c[len(c) // 2]); print("sample candle", json.dumps(SAMPLE[0])[:700])
    g = lambda x, k: num((x.get(k) or {}).get("close_dollars", (x.get(k) or {}).get("close")))
    return [(int(x["end_period_ts"]), g(x, "yes_bid"), g(x, "yes_ask"), num(x.get("volume_fp", x.get("volume")))) for x in c]

def bulk(ms, mins):
    """Candles for many markets at once, grouped by close time. {ticker: rows}; missing tickers fall back to one-by-one."""
    out, by = {}, {}
    for m in ms: by.setdefault(ts(m["close_time"]), []).append(m["ticker"])
    def one(it):
        c, t = it
        try: return get(K + "/markets/candlesticks", market_tickers=",".join(t), start_ts=c - mins * 60, end_ts=c, period_interval=1)
        except RuntimeError as e: return {"err": str(e)}
    g = lambda x, k: num((x.get(k) or {}).get("close_dollars", (x.get(k) or {}).get("close")))
    with ThreadPoolExecutor(6) as ex:
        for d in ex.map(one, by.items()):
            if "err" in d and not SAMPLE: SAMPLE.append(1); print("bulk failed:", d["err"][:300])
            for m in d.get("markets") or []:
                out[m.get("market_ticker") or m.get("ticker")] = [(int(x["end_period_ts"]), g(x, "yes_bid"), g(x, "yes_ask"), num(x.get("volume_fp", x.get("volume")))) for x in m.get("candlesticks") or []]
    return out

def spot(prod, a, b):
    rows, t = {}, a
    while t < b:
        for r in get(f"{CB}/products/{prod}/candles", granularity=60, start=datetime.fromtimestamp(t, timezone.utc).isoformat(), end=datetime.fromtimestamp(min(t + 299 * 60, b), timezone.utc).isoformat()): rows[r[0]] = r[1:]
        t += 300 * 60; time.sleep(0.12)
    return pd.DataFrame([(k, *v) for k, v in sorted(rows.items())], columns=["t", "low", "high", "open", "close", "vol"])

def history(days):
    os.makedirs(H, exist_ok=True); now = int(time.time()); cutoff = ts(get(K + "/historical/cutoff")["market_settled_ts"])
    start = max(cutoff + 86400, now - days * 86400) // 86400 * 86400; end = now // 86400 * 86400
    S = {}
    for p in ("BTC-USD", "ETH-USD"):
        f = f"{H}/spot_{p[:3]}.csv.gz"; old = pd.read_csv(f) if os.path.exists(f) else pd.DataFrame(columns=["t"])
        need = start - 86400                                # back-fill older minutes too, not only newer ones
        parts = [old] + ([spot(p, need, int(old.t.min()) if len(old) else end)] if not len(old) or old.t.min() > need + 600 else []) + ([spot(p, int(old.t.max()) + 60, end)] if len(old) and old.t.max() + 60 < end else [])
        S[p[:3]] = pd.concat([x for x in parts if len(x)]).drop_duplicates("t").sort_values("t"); S[p[:3]].to_csv(f, index=False); print(p, len(S[p[:3]]))
    for series, asset, mins, near in (("KXBTC15M", "BTC", 15, 0), ("KXETH15M", "ETH", 15, 0), ("KXBTC5M", "BTC", 5, 0), ("KXBTCD", "BTC", 60, 5), ("KXETHD", "ETH", 60, 5)):
        fm, fq = f"{H}/{series}_markets.csv.gz", f"{H}/{series}_quotes.csv.gz"
        om = pd.read_csv(fm) if os.path.exists(fm) else pd.DataFrame(); oq = pd.read_csv(fq) if os.path.exists(fq) else pd.DataFrame(); done = set(om.day) if len(om) else set()
        px = S[asset].set_index("t").close; M, Q, bad = [], [], 0
        for d in range(start, end, 86400):
            day = datetime.fromtimestamp(d, timezone.utc).strftime("%Y-%m-%d")
            if day in done: continue
            ms = [m for m in settled(series, d, d + 86399) if m.get("result") in ("yes", "no") and num(m.get("floor_strike"))]
            if near:                                       # hourly ladders: keep the strikes closest to spot one hour before close (no peeking at the result)
                by = {}
                for m in ms: by.setdefault(m["close_time"], []).append(m)
                ms = []
                for c, L in by.items():
                    s0 = px.get(ts(c) - 3600)
                    if s0: ms += sorted(L, key=lambda m: abs(num(m["floor_strike"]) - s0))[:near]
            B = bulk(ms, mins) if near else {}
            def one(m):
                c = ts(m["close_time"])
                if B.get(m["ticker"]): return m, c, B[m["ticker"]]
                try: return m, c, candles(series, m["ticker"], c - mins * 60, c)
                except RuntimeError as e: return m, c, str(e)
            with ThreadPoolExecutor(6) as ex:
                for m, c, q in ex.map(one, ms):
                    if isinstance(q, str):
                        bad += 1
                        if bad < 4: print("skip", q)
                        continue
                    M.append((day, m["ticker"], c, num(m["floor_strike"]), int(m["result"] == "yes"), num(m.get("expiration_value")), num(m.get("volume_fp"))))
                    Q += [(m["ticker"], t, b, a, v) for t, b, a, v in q]
            print(series, day, len(ms), flush=True)
            if len(M) > 300 or d + 86400 >= end:
                om = pd.concat([om, pd.DataFrame(M, columns=["day", "ticker", "close", "strike", "yes", "final", "volume"])]); oq = pd.concat([oq, pd.DataFrame(Q, columns=["ticker", "t", "bid", "ask", "vol"])])
                om.to_csv(fm, index=False); oq.to_csv(fq, index=False); M, Q = [], []
        if M:
            om = pd.concat([om, pd.DataFrame(M, columns=["day", "ticker", "close", "strike", "yes", "final", "volume"])]); oq = pd.concat([oq, pd.DataFrame(Q, columns=["ticker", "t", "bid", "ask", "vol"])]); om.to_csv(fm, index=False); oq.to_csv(fq, index=False)
        print("==", series, "markets", len(om), "quotes", len(oq), "skipped", bad, flush=True)

def compare(o):
    """What Kalshi said for the same coin, close time and target, at the minute of the DK screenshot. Reads the ladder and interpolates."""
    from statistics import NormalDist
    from zoneinfo import ZoneInfo
    N = NormalDist(); et = lambda x: int(datetime.fromisoformat(x).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())
    c = et(o.close); at = et(o.at) if o.at else int(time.time()); at = min(at, int(time.time())) // 60 * 60
    ev = f"KX{o.asset}D-" + datetime.fromtimestamp(c, ZoneInfo("America/New_York")).strftime("%y%b%d%H").upper()
    ms = [m for m in get(K + "/markets", event_ticker=ev, limit=1000).get("markets") or [] if num(m.get("floor_strike"))]
    ms = sorted(sorted(ms, key=lambda m: abs(num(m["floor_strike"]) - o.target))[:4], key=lambda m: num(m["floor_strike"])); L = [f"{o.asset} above {o.target} at {o.close} ET, as of {o.at or 'now'} ({ev}, {len(ms)} strikes)"]; pts = []
    for m in ms:
        q = [x for x in candles(f"KX{o.asset}D", m["ticker"], at - 300, at + 60) if x[1] is not None and x[2] is not None]
        if q: x = min(q, key=lambda x: abs(x[0] - at)); k = num(m["floor_strike"]); pts.append((k, (x[1] + x[2]) / 2)); L.append(f"  Kalshi {k:.0f}: {100*x[1]:.0f}/{100*x[2]:.0f}")
    lo = [p for p in pts if p[0] <= o.target]; hi = [p for p in pts if p[0] > o.target]
    if lo and hi and all(0.01 < p[1] < 0.99 for p in (lo[-1], hi[0])):
        (a, pa), (b, pb) = lo[-1], hi[0]; z = N.inv_cdf(pa) + (o.target - a) / (b - a) * (N.inv_cdf(pb) - N.inv_cdf(pa)); L.append(f"  KALSHI FAIR ABOVE = {N.cdf(z):.1%}")
    else: L.append("  no Kalshi strikes on both sides of the target: cannot compare")
    t = "\n".join(L); print(t); open("data/predictions/compare.txt", "a").write(t + "\n")

def events(words):
    """Slow markets (Oscars etc.): Kalshi and Polymarket prices side by side -> data/predictions/events.txt"""
    L = [f"as of {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC"]
    for st in ("KXOSCARPIC", "KXOSCARACTO"):
        for m in sorted(get(K + "/markets", series_ticker=st, status="open", limit=200).get("markets") or [], key=lambda m: -(num(m.get("yes_ask_dollars")) or 0) if num(m.get("yes_bid_dollars")) else 0)[:9]:
            L.append(f"Kalshi {st} | {m.get('yes_sub_title')} | bid {m.get('yes_bid_dollars')} ask {m.get('yes_ask_dollars')} | volume {m.get('volume_fp')}")
    for w in ("oscars 2027 best picture winner", "oscars 2027 best actor winner"):
        for e in (get("https://gamma-api.polymarket.com/public-search", q=w).get("events") or [])[:2]:
            if e.get("closed"): continue
            for m in sorted(e.get("markets") or [], key=lambda m: -(num(m.get("bestBid")) or 0))[:7]: L.append(f"Poly {e.get('title')} | {m.get('groupItemTitle')} | bid {m.get('bestBid')} ask {m.get('bestAsk')} | volume {str(m.get('volume'))[:9]}")
    t = "\n".join(L); print(t); open("data/predictions/events.txt", "w").write(t)

COINS = {"BTC": "KXBTCD", "ETH": "KXETHD", "SOL": "KXSOLD", "XRP": "KXXRPD", "DOGE": "KXDOGED"}
def board(o):
    """Every open Kalshi crypto contract priced 30-70 that closes within 30 hours -> data/predictions/board.txt"""
    now = int(time.time()); L = [f"as of {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC"]
    for c, base in COINS.items():
        try: s0 = float(get(f"{CB}/products/{c}-USD/ticker")["price"]); L.append(f"{c} spot {s0}")
        except RuntimeError as e: L.append(f"{c} spot failed {str(e)[:80]}")
        for se in (base, f"KX{c}15M"):
            try: ms, cur = [], ""
            except Exception: continue
            while True:
                q = dict(series_ticker=se, status="open", limit=1000, max_close_ts=now + 30 * 3600, min_close_ts=now)
                if cur: q["cursor"] = cur
                try: d = get(K + "/markets", **q)
                except RuntimeError as e: L.append(f"{se} {str(e)[:80]}"); break
                ms += d.get("markets") or []; cur = d.get("cursor")
                if not cur: break
            L.append(f"{se}: {len(ms)} open")
            for m in sorted(ms, key=lambda m: (m["close_time"], num(m.get("floor_strike")) or 0)):
                b, a = num(m.get("yes_bid_dollars")), num(m.get("yes_ask_dollars"))
                if b and a and .03 <= (a + b) / 2 <= .97: L.append(f"  {m['close_time']} above {m.get('floor_strike')}: {100*b:.0f}/{100*a:.0f} vol {m.get('volume_fp')}")
    t = "\n".join(L); print(t); open("data/predictions/board.txt", "w").write(t + "\n")

def horizons(days):
    """Longer contracts and other coins. For each settled event: the 3 strikes nearest spot at 4h and 20h before close (no peeking), quoted then.
    Plus 15-minute SOL/XRP/DOGE at 10 minutes left. -> hist/horizons.csv.gz, hist/alt15.csv.gz"""
    now = int(time.time()); cutoff = ts(get(K + "/historical/cutoff")["market_settled_ts"]); start = max(cutoff + 86400, now - days * 86400) // 86400 * 86400; end = now // 86400 * 86400; R, R15 = [], []
    for c, se in COINS.items():
        px = spot(f"{c}-USD", start - 2 * 86400, end).set_index("t").close; n0 = len(R)
        for d in range(start, end, 86400):
            try: ms = [m for m in settled(se, d, d + 86399) if m.get("result") in ("yes", "no") and num(m.get("floor_strike")) and m.get("strike_type", "greater").startswith("greater")]
            except RuntimeError as e: print(se, str(e)[:120]); break
            by = {}
            for m in ms: by.setdefault(ts(m["close_time"]), []).append(m)
            jobs = []
            for cl, X in by.items():
                for left in (60, 120, 240, 1200):
                    t = cl - left * 60; s0 = px.get(t - 60); Y = [m for m in X if ts(m["open_time"]) <= t - 300]
                    if s0 and Y: jobs.append((cl, left, t, sorted(Y, key=lambda m: abs(num(m["floor_strike"]) - s0))[:3], s0))
            def one(j):
                cl, left, t, Y, s0 = j
                try: dd = get(K + "/markets/candlesticks", market_tickers=",".join(m["ticker"] for m in Y), start_ts=t - 1800, end_ts=t, period_interval=1)
                except RuntimeError: return []
                g = lambda x, k: num((x.get(k) or {}).get("close_dollars", (x.get(k) or {}).get("close"))); mm = {m["ticker"]: m for m in Y}; out = []
                for z in dd.get("markets") or []:
                    tk = z.get("market_ticker") or z.get("ticker"); q = [(int(x["end_period_ts"]), g(x, "yes_bid"), g(x, "yes_ask")) for x in z.get("candlesticks") or []]; q = [x for x in q if x[1] is not None and x[2] is not None]
                    if q and tk in mm: x = q[-1]; out.append((c, cl, left, tk, num(mm[tk]["floor_strike"]), s0, x[1], x[2], x[0], int(mm[tk]["result"] == "yes")))
                return out
            with ThreadPoolExecutor(6) as ex:
                for r in ex.map(one, jobs): R += r
        print(c, "horizon rows", len(R) - n0, flush=True)
        pd.DataFrame(R, columns=["coin", "close", "left", "ticker", "strike", "spot", "bid", "ask", "qt", "yes"]).to_csv(f"{H}/horizons.csv.gz", index=False)
        if c in ("BTC", "ETH"): continue
        s15 = f"KX{c}15M"
        for d in range(max(start, end - 21 * 86400), end, 86400):
            try: ms = [m for m in settled(s15, d, d + 86399) if m.get("result") in ("yes", "no")]
            except RuntimeError as e: print(s15, str(e)[:120]); break
            def two(m):
                cl = ts(m["close_time"])
                try: q = [x for x in candles(s15, m["ticker"], cl - 780, cl - 600) if x[1] is not None and x[2] is not None]
                except RuntimeError: return None
                return (c, cl, 10, m["ticker"], num(m.get("floor_strike")), None, q[-1][1], q[-1][2], q[-1][0], int(m["result"] == "yes")) if q else None
            with ThreadPoolExecutor(6) as ex: R15 += [r for r in ex.map(two, ms) if r]
        print(c, "15m rows", len(R15), flush=True)
        pd.DataFrame(R15, columns=["coin", "close", "left", "ticker", "strike", "spot", "bid", "ask", "qt", "yes"]).to_csv(f"{H}/alt15.csv.gz", index=False)

def longspot(o):
    """Three years of 5-minute BTC and ETH candles from Coinbase -> hist/long_BTC.csv.gz, hist/long_ETH.csv.gz (t, open, high, low, close, vol)"""
    end = int(time.time()) // 300 * 300; start = end - 3 * 365 * 86400; iso = lambda t: datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for c in ("BTC", "ETH"):
        def one(a):
            try: return get(f"{CB}/products/{c}-USD/candles", granularity=300, start=iso(a), end=iso(min(a + 299 * 300, end)))
            except RuntimeError as e: print(c, a, str(e)[:80]); return []
        with ThreadPoolExecutor(4) as ex: R = [r for x in ex.map(one, range(start, end, 300 * 300)) for r in (x or [])]
        d = pd.DataFrame(R, columns=["t", "low", "high", "open", "close", "vol"]).drop_duplicates("t").sort_values("t"); d["vol"] = d.vol.round(2)
        d.to_csv(f"{H}/long_{c}.csv.gz", index=False); print(c, len(d), flush=True)

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("job", choices=["history", "compare", "events", "board", "horizons", "longspot"]); a.add_argument("--days", type=int, default=38)
    a.add_argument("--asset", default="BTC"); a.add_argument("--close"); a.add_argument("--target", type=float); a.add_argument("--at"); o = a.parse_args()
    history(o.days) if o.job == "history" else board(o) if o.job == "board" else horizons(o.days) if o.job == "horizons" else longspot(o) if o.job == "longspot" else events(None) if o.job == "events" else compare(o)
