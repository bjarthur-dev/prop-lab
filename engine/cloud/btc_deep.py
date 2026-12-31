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
if __name__ == "__main__": globals()[sys.argv[1]]()
