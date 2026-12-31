"""How closely can public exchange prices match the index DraftKings settles on (CF Benchmarks BRTI)? Read-only, no keys.
Polls the same curl command the laptop app uses, and Kalshi's public 60-second BRTI average, for a few minutes -> data/predictions/index_check.txt
"""
import json, subprocess, sys, time
from statistics import mean, median
K = "https://api.elections.kalshi.com/trade-api/v2"
V = {"coinbase": "https://api.exchange.coinbase.com/products/BTC-USD/ticker", "kraken": "https://api.kraken.com/0/public/Ticker?pair=XBTUSD", "bitstamp": "https://www.bitstamp.net/api/v2/ticker/btcusd/",
     "gemini": "https://api.gemini.com/v1/pubticker/btcusd", "cryptocom": "https://api.crypto.com/exchange/v1/public/get-tickers?instrument_name=BTC_USD"}
def mid(n, d):
    if n == "kraken": r = list(d["result"].values())[0]; b, a = r["b"][0], r["a"][0]
    elif n == "cryptocom": r = d["result"]["data"][0]; b, a = r["b"], r["k"]
    else: b, a = d["bid"], d["ask"]
    return (float(b) + float(a)) / 2
def curl(us, *x): return subprocess.run(["curl", "-sS", "-m", "8", "-A", "prop-lab-sizing", *x, *us], capture_output=True, text=True)
L = []; say = lambda *a: (print(*a, flush=True), L.append(" ".join(map(str, a))))
now = int(time.time()); evs = []
for s in ("KXBTC15M", "KXBTCD"):
    ms = json.loads(curl([f"{K}/markets?status=open&limit=1000&series_ticker={s}&min_close_ts={now}&max_close_ts={now+7200}"]).stdout).get("markets") or []; evs += sorted({(m["close_time"], m["event_ticker"]) for m in ms})[:1]
say("events", evs)
for t, e in evs:
    r = curl([f"{K}/live_data/events/{e}"]); say(e, len(r.stdout), r.stdout[:500])
if sys.argv[1:] == ["dump"]:
    d = json.loads(curl([f"{K}/live_data/events/{evs[0][1]}"]).stdout)["live_data"]["details"]; open("data/predictions/index_series.json", "w").write(json.dumps({"keys": sorted(d), "s": [[q["t"], q["v"]] for q in d["timeseries"]]})); sys.exit()
ev = evs[0][1]; S = []; O = {}; lag = []; took = []
end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 240); last = 0
while time.time() < end:
    t0 = time.time(); r = curl(V.values(), "-w", "\n@@\n"); took.append(time.time() - t0); row = {}
    for n, x in zip(V, r.stdout.split("\n@@\n")):
        try: row[n] = mid(n, json.loads(x))
        except Exception as e:
            if len(S) < 2: say("bad", n, repr(e)[:80], x[:120])
    S.append(((t0 + time.time()) / 2, row))
    if time.time() - last > 10:
        last = time.time()
        try:
            p = json.loads(curl([f"{K}/live_data/events/{ev}"]).stdout); ts = p.get("details", p.get("live_data", {}).get("details", {}))["timeseries"]
            for q in ts: O[int(q["t"] / 1000)] = float(q["v"])
            lag.append(time.time() - ts[-1]["t"] / 1000)
        except Exception as e: say("live_data", repr(e)[:100])
    time.sleep(max(0, 2 - (time.time() - t0)))
say(f"{len(S)} polls, one poll takes {median(took):.2f}s; official newest point is {median(lag) if lag else -1:.1f}s old")
def avg(f, t):
    x = [f(r) for s, r in S if t - 60 < s <= t and f(r)]; return mean(x) if len(x) >= 20 else None
fs = {n: (lambda r, n=n: r.get(n)) for n in V}; fs["median of all"] = lambda r: median(r.values()) if len(r) >= 3 else None; fs["mean of all"] = lambda r: mean(r.values()) if len(r) >= 3 else None
fs["median no crypto.com"] = lambda r: median([v for k, v in r.items() if k != "cryptocom"]) if len(r) >= 4 else None
T = [t for t in O if S and t > S[0][0] + 61]
for n, f in fs.items():
    d = [(avg(f, t), O[t]) for t in sorted(T)]; d = [a - b for a, b in d if a]
    if d:
        m = mean(d); c = [abs(d[i] - d[i - 30]) for i in range(30, len(d))]
        say(f"{n:22s} vs official 60s average: bias {m:+.2f}, typical gap {median(map(abs, d)):.2f}, worst {max(map(abs, d)):.2f}; after re-zeroing on a 30s old official value: typical {median(c) if c else -1:.2f}, worst {max(c) if c else -1:.2f}")
say("range of official average during test", min(O[t] for t in T) if T else "", max(O[t] for t in T) if T else "")
open("data/predictions/index_check.txt", "w").write("\n".join(L) + "\n")
