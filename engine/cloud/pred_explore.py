"""One-off look at what public prediction-market data is available (read-only, no keys). Writes data/predictions/explore.txt."""
import json, time, urllib.request, urllib.parse
K = "https://api.elections.kalshi.com/trade-api/v2"
def get(u, **q):
    if q: u += "?" + urllib.parse.urlencode(q)
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"Accept": "application/json", "User-Agent": "prop-lab research"}), timeout=25) as r: return json.load(r)
        except Exception as e:
            err = f"{type(e).__name__} {e}"
            if "429" in err: time.sleep(3 * (i + 1)); continue
            return {"error": err}
    return {"error": err}
out = []
def p(*a): out.append(" ".join(str(x) for x in a)); print(out[-1][:600])
p("status", get(K + "/exchange/status"))
for cat in ["Crypto", "Financials", "Entertainment", "Politics", "Economics"]:
    s = get(K + "/series", category=cat); l = s.get("series") or []
    p("==", cat, len(l), s.get("error", ""))
    for x in l:
        t = f"{x.get('ticker')} | {x.get('title')} | {x.get('frequency')} | fee {x.get('fee_type')} {x.get('fee_multiplier')}"
        if cat == "Crypto" and any(k in t.lower() for k in ("btc", "bitcoin", "eth")) or any(k in t.lower() for k in ("s&p", "gold", "oscar", "best picture")): p("  ", t)
for st in ["KXBTCD", "KXBTC15M", "KXETHD", "KXINXU", "KXINXD", "KXOSCARPIC"]:
    for status in ["open", "settled"]:
        m = get(K + "/markets", series_ticker=st, status=status, limit=3); p("--", st, status, m.get("error", ""), json.dumps((m.get("markets") or [])[:1])[:1800])
p("cutoff", get(K + "/historical/cutoff"))
c = get("https://api.exchange.coinbase.com/products/BTC-USD/candles", granularity=60); p("coinbase", str(c)[:300])
g = get("https://gamma-api.polymarket.com/public-search", q="best picture 2027"); p("poly", json.dumps(g)[:1500])
open("data/predictions/explore.txt", "w").write("\n".join(out))
