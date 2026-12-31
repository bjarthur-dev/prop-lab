"""One-second test of the laptop app's Bitcoin feed. One curl per exchange stays open and asks once a second (--rate, URL ending in #[1-900]); Kalshi's official 60-second BRTI average is the answer key.
    python engine/cloud/stream_check.py [seconds]  -> data/predictions/stream.json (raw), prints speed per source. Also saves sample candles and trades, and the chart library, for building the app."""
import json, subprocess, sys, threading, time, urllib.request
K = "https://api.elections.kalshi.com/trade-api/v2"; CB = "https://api.exchange.coinbase.com/products/BTC-USD/"; N = int(sys.argv[1]) if len(sys.argv) > 1 else 420
V = {"coinbase": CB + "ticker", "kraken": "https://api.kraken.com/0/public/Ticker?pair=XBTUSD", "bitstamp": "https://www.bitstamp.net/api/v2/ticker/btcusd/", "gemini": "https://api.gemini.com/v1/pubticker/btcusd",
     "cryptocom": "https://api.crypto.com/exchange/v1/public/get-tickers?instrument_name=BTC_USD", "cbbook": CB + "book?level=1", "gembook": "https://api.gemini.com/v1/book/btcusd?limit_bids=1&limit_asks=1", "stbook": "https://www.bitstamp.net/api/v2/order_book/btcusd/?group=1"}
def mid(n, d):
    if n == "kraken": r = list(d["result"].values())[0]; b, a = r["b"][0], r["a"][0]
    elif n == "cryptocom": r = d["result"]["data"][0]; b, a = r["b"], r["k"]
    elif n in ("cbbook", "stbook"): b, a = d["bids"][0][0], d["asks"][0][0]
    elif n == "gembook": b, a = d["bids"][0]["price"], d["asks"][0]["price"]
    else: b, a = d["bid"], d["ask"]
    return (float(b) + float(a)) / 2
S = {n: [] for n in V}; E = {n: [] for n in V}; O = {}; LAG = []; print(subprocess.run(["curl", "--version"], capture_output=True, text=True).stdout[:400])
def run(n):
    p = subprocess.Popen(["curl", "-sS", "-N", "-m", "8", "--rate", "1/s", "-A", "prop-lab-sizing", "-w", "\n@@%{time_total} %{http_code}\n", V[n] + f"#[1-{N}]"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True); buf = ""
    for l in p.stdout:
        if not l.startswith("@@"): buf += l; continue
        try: S[n].append([time.time(), mid(n, json.loads(buf)), float(l[2:].split()[0])])
        except Exception as e: E[n].append((l.strip(), buf[:80]))
        buf = ""
    E[n].append(("end", p.stderr.read()[:200]))
get = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab"}), timeout=15))
def event():
    now = int(time.time()); ms = get(f"{K}/markets?status=open&limit=1000&series_ticker=KXBTC15M&min_close_ts={now+5}&max_close_ts={now+7200}")["markets"]; return sorted({(m["close_time"], m["event_ticker"]) for m in ms})[0][1]
ev = event(); evt = time.time()
T = [threading.Thread(target=run, args=(n,), daemon=True) for n in V]; [t.start() for t in T]; end = time.time() + N
while time.time() < end:
    try:
        if time.time() - evt > 60: ev = event(); evt = time.time()
        t0 = time.time(); ts = get(f"{K}/live_data/events/{ev}")["live_data"]["details"]["timeseries"]; seen = time.time()
        for q in ts[-120:]: O.setdefault(int(q["t"]), [float(q["v"]), seen])
        LAG.append([seen, ts[-1]["t"] / 1000, seen - t0])
    except Exception as e: print("kalshi", repr(e)[:90])
    time.sleep(2)
for n in V: x = S[n]; g = [b[0] - a[0] for a, b in zip(x, x[1:])]; print(n, len(x), "answers; gap between them", round(sum(g) / max(len(g), 1), 2), "worst", round(max(g or [0]), 2), "each took", round(sorted(z[2] for z in x)[len(x) // 2], 3) if x else None, E[n][:2])
json.dump(dict(S=S, O=sorted([k, *v] for k, v in O.items()), lag=LAG), open("data/predictions/stream.json", "w"))
json.dump({k: get(CB + u) for k, u in dict(c60="candles?granularity=60", c300="candles?granularity=300", c3600="candles?granularity=3600", c86400="candles?granularity=86400", trades="trades?limit=200", ticker="ticker").items()}, open("data/predictions/cb_sample.json", "w"))
open("data/app/lw.js", "wb").write(urllib.request.urlopen("https://cdn.jsdelivr.net/npm/lightweight-charts@4.2.3/dist/lightweight-charts.standalone.production.js", timeout=30).read())
