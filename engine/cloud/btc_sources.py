"""Which free public sources could add a Bitcoin forecast? Read-only probe -> data/predictions/sources.txt"""
import json, urllib.request, time
L = []; say = lambda *a: (print(*a, flush=True), L.append(" ".join(map(str, a))))
def get(u):
    t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab"}), timeout=15).read(); say("\nOK", round(time.time() - t, 2), "s", len(r), "bytes", u); return json.loads(r)
    except Exception as e: say("\nNO", u, repr(e)[:120])
D = "https://www.deribit.com/api/v2/public/"; now = int(time.time())
x = get(D + f"get_volatility_index_data?currency=BTC&start_timestamp={(now-7200)*1000}&end_timestamp={now*1000}&resolution=3600"); x and say(str(x["result"]["data"][-2:]))
x = get(D + "get_book_summary_by_currency?currency=BTC&kind=option")
if x:
    r = x["result"]; ex = {}
    for q in r: ex.setdefault(q["instrument_name"].split("-")[1], []).append(q)
    say(len(r), "options", {k: len(v) for k, v in ex.items()}); k = sorted(ex, key=lambda e: time.mktime(time.strptime(e, "%d%b%y")))[0]; say(k, json.dumps(ex[k][:2])[:900])
for q in ("bitcoin up or down", "bitcoin above", "bitcoin hourly"):
    x = get("https://gamma-api.polymarket.com/public-search?limit_per_type=8&q=" + q.replace(" ", "%20"))
    for e in ((x or {}).get("events") or [])[:8]: say("  ", e.get("slug"), e.get("endDate"), [(m.get("question", "")[:60], m.get("outcomePrices")) for m in e.get("markets", [])[:2]])
h = now - now % 3600; get(f"https://gamma-api.polymarket.com/events?limit=20&closed=false&tag_slug=crypto&order=endDate&ascending=true&end_date_min={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}")
x = get(f"https://gamma-api.polymarket.com/events?limit=60&closed=false&tag_slug=bitcoin&order=endDate&ascending=true&end_date_min={time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(now))}")
for e in (x or [])[:30]: say("  ", e.get("slug"), e.get("endDate"), len(e.get("markets", [])), [(m.get("groupItemTitle") or m.get("question", "")[:50], m.get("outcomePrices"), m.get("bestBid"), m.get("bestAsk"), str(m.get("resolutionSource"))[:60]) for m in e.get("markets", [])[:3]])
x = get("https://fapi.binance.com/fapi/v1/premiumIndex?symbol=BTCUSDT"); x and say(x)
x = get("https://api.kraken.com/0/public/Depth?pair=XBTUSD&count=100"); x = get("https://api.elections.kalshi.com/trade-api/v2/series?category=Crypto")
for z in (x or {}).get("series", []):
    if "BTC" in z["ticker"] or "Bitcoin" in z["title"]: say("  ", z["ticker"], z["title"], z.get("frequency"))
open("data/predictions/sources.txt", "w").write("\n".join(L))
