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

def compare(): print("compare: built after the backtest")
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("job", choices=["history", "compare"]); a.add_argument("--days", type=int, default=38); o = a.parse_args()
    history(o.days) if o.job == "history" else compare()
