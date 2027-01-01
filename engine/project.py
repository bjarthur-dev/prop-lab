"""Our own projections: what each player should finish with, worked out from box scores without looking at the prop price.
    python engine/project.py          -> data/app/proj.json (today's props) and engine/out/proj_hist.pkl (every past prop we priced, each projected only from earlier games)
Playing time and per-game output (recent and season, pulled toward players in the same role), what the opponent allows, the team's expected score from the spread and total, home or away, rest, and what missing teammates leave behind.
The weights are refit as the season goes, only on games before the ones they project. engine/lab.py decides whether any of this deserves a say in the app's chances."""
import glob, json, os, re, sys, time, unicodedata
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import gamma, nbinom
np.seterr(all="ignore")
K = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(n)).encode("ascii", "ignore").decode().lower()))
M = {"nba": dict(points=["pts"], rebounds=["reb"], assists=["ast"], threes=["fg3m"], points_rebounds_assists=["pts", "reb", "ast"]),
     "nfl": dict(pass_yds=["pyd"], rush_yds=["ryd"], reception_yds=["recyd"], receptions=["rec"], pass_tds=["ptd"], rush_attempts=["car"], pass_completions=["cmp"], pass_attempts=["att"], rush_reception_yds=["ryd", "recyd"]),
     "nhl": dict(shots_on_goal=["sog"], points=["goals", "a"], assists=["a"], blocked_shots=["blk"], total_saves=["sv"])}
MIN = dict(nba="min", nfl="snap", nhl="toi"); YDS = {"pass_yds", "rush_yds", "reception_yds", "rush_reception_yds"}
F = ["short", "long", "min", "opp", "score", "home", "b2b", "out"]
def load(sp):
    fr, gm, nt = [], {}, None
    for suf in ("_old", ""):
        f = f"data/app/stats_{sp}{suf}.json"
        if not os.path.exists(f): continue
        S = json.load(open(f)); L = {k: v for k, v in S["logs"].items()}; d = pd.DataFrame(L); G = S["games"]; T = S["full"]
        d["date"] = [G[g][0] for g in d.g]; d["key"] = [K(S["names"][p][0]) for p in d.p]; d["pos"] = [str(S["names"][p][2])[:1] if len(S["names"][p]) > 2 else "" for p in d.p]; d["team"] = [T[t] for t in d.t]; d["opp"] = [T[G[g][2] if h else G[g][1]] for g, h in zip(d.g, d.h)]
        def tt(g, h):
            x = G[g]
            return np.nan if x[5] is None or x[6] is None else x[6] / 2 - x[5] / 2 * (1 if h else -1)
        d["tt"] = [tt(g, h) for g, h in zip(d.g, d.h)]; fr.append(d)
    d = pd.concat(fr, ignore_index=True); d["mn"] = pd.to_numeric(d[MIN[sp]], errors="coerce").fillna(0); d = d[d.mn > 0] if sp != "nfl" else d[(d.mn > 0) | (d.get("att", 0) > 0) | (d.get("car", 0) > 0) | (d.get("tgt", 0) > 0)]
    return d.sort_values(["date", "key"]).drop_duplicates(["date", "key"]).reset_index(drop=True)
def ew(v, h):   # recency-weighted mean of everything before each game, and the weight behind it
    a = .5 ** (1 / h); o = np.full(len(v) + 1, np.nan); w = np.zeros(len(v) + 1); s = c = 0.
    for i, x in enumerate(v):
        if c > 0: o[i] = s / c
        w[i] = c; s = a * s + x; c = a * c + 1
    o[-1] = s / c if c else np.nan; w[-1] = c; return o, w
def build(sp, m, today=None):
    """One row per player-game with only earlier information. today = list of (date, key, team, opp, home, tt, out keys) to project."""
    d = load(sp); cs = M[sp][m]; d["y"] = d[cs].astype(float).sum(axis=1); hs, hl = (6, 30) if sp != "nfl" else (3, 14)
    if today: d = pd.concat([d.assign(live=0), pd.DataFrame([dict(date=a, key=b, team=c, opp=e, h=h, tt=t, y=np.nan, mn=np.nan, live=1) for a, b, c, e, h, t in today])], ignore_index=True).sort_values(["date", "live"]).reset_index(drop=True)
    else: d["live"] = 0
    n = len(d); A = {k: np.full(n, np.nan) for k in ("ys", "yl", "ms", "ml", "w")}; ps = np.empty(n, object); rest = np.full(n, 9.)
    for _, ix in d.groupby("key").indices.items():
        ok = d.live.values[ix] == 0; r = ix[ok]; y = d.y.values[r]; q = d.mn.values[r]; a, _ = ew(y, hs); b, w = ew(y, hl); e, _ = ew(q, hs / 2 + 1); f, _ = ew(q, hl)
        for z, u in ((a, "ys"), (b, "yl"), (e, "ms"), (f, "ml"), (w, "w")): A[u][r] = z[:-1]; A[u][ix[~ok]] = z[-1]
        dt = pd.to_datetime(d.date.values[ix]).values; rest[ix[1:]] = np.diff(dt).astype("timedelta64[D]").astype(float); p = [x for x in d.pos.values[ix] if isinstance(x, str) and x]; ps[ix] = p[-1] if p else ""
    for u, v in A.items(): d[u] = v
    d["pos"] = ps; d["b2b"] = (rest == 1).astype(float)
    # pull small samples toward players with similar playing time
    d["bin"] = pd.cut(d.ml, [-1, 10, 18, 26, 32, 200] if sp != "nfl" else [-1, 20, 40, 60, 80, 200]).cat.codes; tier = d[d.live == 0].groupby(["pos", "bin"]).y.mean(); pri = np.array([tier.get((p, b), np.nan) for p, b in zip(d.pos, d.bin)]); pri = np.where(np.isnan(pri), np.nanmean(d.y), pri); k = 5 if sp != "nfl" else 3
    d["L"] = (d.w * d.yl.fillna(0) + k * pri) / (d.w + k); d["S"] = np.where(d.ys.isna(), d.L, (d.ys * 4 + d.L * 2) / 6)
    # what the opponent has been giving up, against the average team
    g = d[d.live == 0].groupby(["date", "opp"]).y.sum().reset_index().sort_values("date"); O = {}; lg = g.y.ewm(halflife=400).mean().shift().values; g["lg"] = lg
    for t, x in g.groupby("opp"): a, w = ew(x.y.values, 14); O[t] = (x.date.values, a, w, np.r_[x.lg.values, x.lg.values[-1]])
    def op(t, dt):
        if t not in O: return 0.
        D, a, w, l = O[t]; i = np.searchsorted(D, dt); return 0. if i == 0 or not l[i] > 0 else float(np.log(((a[i] * w[i] + l[i] * 10) / (w[i] + 10)) / l[i])) if np.isfinite(a[i]) else 0.
    d["o"] = [op(t, x) for t, x in zip(d.opp, d.date)]
    # expected team score against that team's usual one
    t = d[d.tt.notna()].drop_duplicates(["date", "team"]).sort_values("date"); d["sc"] = 0.
    if len(t) > 50:
        t = t.assign(av=t.groupby("team").tt.transform(lambda x: x.shift().ewm(halflife=10).mean())); av = {(a, b): c for a, b, c in zip(t.date, t.team, t.av)}; d["sc"] = np.nan_to_num(np.log(d.tt.values / np.array([av.get((a, b), np.nan) for a, b in zip(d.date, d.team)])))
    # what is left behind by regulars who played lately but not today
    d["out"] = 0.; roll = {}
    if sp != "nfl" or True:
        for (dt, tm), ix in d.groupby(["date", "team"], sort=True).indices.items():
            R = roll.setdefault(tm, {}); here = set(d.key.values[ix]); live = d.live.values[ix].any(); gone = {k: v for k, v in R.items() if k not in here and v[1] >= 1 and (pd.Timestamp(dt) - v[0]).days <= 21}
            if live: gone = {k: v for k, v in R.items() if k in OUT.get((sp, tm), ())}
            tot = sum(v[2] for v in R.values() if (pd.Timestamp(dt) - v[0]).days <= 21) or 1; d.loc[d.index[ix], "out"] = min(.6, sum(v[2] for v in gone.values()) / tot)
            if not live:
                for i in ix: R[d.key.values[i]] = (pd.Timestamp(dt), 1, float(np.nan_to_num(d.L.values[i])))
    e = .15 if m not in YDS else 1.
    X = np.column_stack([np.ones(n), np.log(d.S + e), np.log(d.L + e), np.nan_to_num(np.log((d.ms + 1) / (d.ml + 1))), d.o, d.sc, d.h.astype(float), d.b2b, d.out]); return d, np.nan_to_num(X)
OUT = {}
def fit(X, y, w):   # Poisson-style regression with a light pull toward "just use the averages"
    c = np.r_[0, .5, .5, .5, .5, .5, 0, 0, .3]; yb = max(np.average(y, weights=w), .05)
    def f(b): e = np.exp(np.clip(X @ b, -6, 7)); r = w / w.sum(); return (r * (e - y * (X @ b))).sum() / yb + .002 * ((b - c) ** 2).sum(), X.T @ (r * (e - y)) / yb + .004 * (b - c)
    return minimize(f, c, jac=True, method="L-BFGS-B").x
def over(mu, l, ph, yds):   # chance of going over the line; a whole-number line leaves out exact ties
    mu = np.maximum(mu, .03)
    if yds: s2 = ph * mu; k = mu * mu / s2; return gamma.sf(l, k, scale=s2 / mu)
    p = 1 / np.maximum(ph, 1.01); k = mu * p / (1 - p); up, tie = nbinom.sf(np.floor(l), k, p), np.where(np.asarray(l) % 1 == 0, nbinom.pmf(np.floor(l), k, p), 0)
    return up / np.maximum(1 - tie, .05)
def project(sp, m, want=None, today=None, step=14):
    """Fill a projection for every row dated `want` or later, refitting every `step` days on earlier games only."""
    d, X = build(sp, m, today); y = d.y.values; D = pd.to_datetime(d.date); mu = np.full(len(d), np.nan); ph = np.full(len(d), np.nan); good = (d.w > 2).values & (d.ml > (12 if sp == "nba" else 0)).values & (d.live == 0).values; last = None
    a = pd.Timestamp(want); z = D.max()
    while a <= z:
        b = a + pd.Timedelta(days=step); tr = good & (D < a).values; te = ((D >= a) & (D < b)).values
        if te.any() and tr.sum() > 300:
            w = .5 ** ((a - D[tr]).dt.days.values / 200); last = fit(X[tr], y[tr], w); e = np.exp(np.clip(X[tr] @ last, -6, 7)); big = e > np.quantile(e, .5); ph[te] = np.clip(np.average((y[tr][big] - e[big]) ** 2 / e[big], weights=w[big]), 1, 60); mu[te] = np.exp(np.clip(X[te] @ last, -6, 7))
        a = b
    d["mu"], d["ph"] = mu, ph; return d, last
def history():
    P = pd.concat([pd.read_csv(f) for f in glob.glob("data/picks/*.csv.gz")], ignore_index=True); P = P[(P.played == 1) & P.actual.notna()].copy(); P["key"] = P.player.map(K); P["mk"] = P.market.str.replace("player_", "", regex=False); out = []; W = {}
    for (sp, m), x in P.groupby(["sport", "mk"]):
        if m not in M.get(sp, {}) or len(x) < 150: continue
        d, w = project(sp, m, x.date.min()); j = x.merge(d[["date", "key", "mu", "ph", "out", "o", "sc", "b2b", "ms", "ml", "h", "S", "L"]], on=["date", "key"], how="inner"); j = j[j.mu.notna()]; j["pj"] = over(j.mu.values, j.c_line.values, j.ph.values, m in YDS) if len(j) else []
        out.append(j); W[f"{sp}|{m}"] = None if w is None else {k: round(float(v), 3) for k, v in zip(["base"] + F, w)}; print(sp, m, len(x), "->", len(j), W[f"{sp}|{m}"], flush=True)
    H = pd.concat(out, ignore_index=True); H.to_pickle("engine/out/proj_hist.pkl"); json.dump(W, open("data/proj_weights.json", "w"), indent=0); return H
def live():
    B = json.load(open("data/app/board.json")); now = time.time(); T = {}; rows = {}
    for g in B["gl"]:
        x = T.setdefault((g["s"], g["g"]), {}); x[g["m"]] = g["l"]
    for r in (B.get("inj") or {}).get("q", []): pass
    try:
        S = json.load(open("data/app/stats_nba.json")); 
        for n, t, st, *_ in S["inj"]["rows"]:
            if st in ("Out", "Doubtful"): OUT.setdefault(("nba", S["full"][t]), set()).add(K(n))
    except Exception as e: print("out list skipped", repr(e)[:80])
    for sp in M:
        try: S = json.load(open(f"data/app/stats_{sp}.json"))
        except Exception: continue
        tm = {}; L = S["logs"]
        for p, t in zip(L["p"], L["t"]): tm[K(S["names"][p][0])] = S["full"][t]
        # every player who has appeared in the last three weeks, in every game of the next 36 hours (the whole week for the NFL), so a prop that gets posted later already has its projection
        up = {(r["g"], r["t"]) for r in B["gl"] + B["rows"] if r["s"] == sp and now < r["t"] < now + (36 if sp != "nfl" else 150) * 3600}; lastd = {}; nm = {K(x[0]): x[0] for x in S["names"]}
        for p, g in zip(L["p"], L["g"]): k = K(S["names"][p][0]); lastd[k] = max(lastd.get(k, ""), S["games"][g][0])
        cut = time.strftime("%Y-%m-%d", time.gmtime(now - 21 * 86400)); who = {}
        for k, t in tm.items():
            if lastd.get(k, "") >= cut and k not in OUT.get((sp, t), ()): who.setdefault(t, []).append(k)
        for m in M[sp]:
            td = []; ln = {(r["g"], K(r["p"])): r["l"] for r in B["rows"] if r["s"] == sp and r["m"] == "player_" + m}
            for gm, gt in sorted(up):
                a, h = gm.split("@"); x = T.get((sp, gm), {}); sd = x.get("spreads"); to = x.get("totals")
                for t in (a, h):
                    hm = int(t == h); q = np.nan if sd is None or to is None else to / 2 - (-sd if hm else sd) / 2
                    td += [(time.strftime("%Y-%m-%d", time.gmtime(gt - 5 * 3600)), k, t, a if hm else h, hm, q) for k in who.get(t, [])]
            if not td: continue
            d, _ = project(sp, m, min(x[0] for x in td), sorted(set(td), key=str)); d = d[(d.live == 1) & d.mu.notna() & (d.w > 2)].sort_values("date").drop_duplicates("key")
            for z in d.itertuples():
                if z.mu < .05: continue
                l = ln.get((f"{z.opp}@{z.team}" if z.h else f"{z.team}@{z.opp}", z.key)); rows["|".join([sp, z.key, "player_" + m])] = [round(float(z.mu), 2), None if l is None else round(float(over(np.array([z.mu]), np.array([l]), z.ph, m in YDS)[0]), 3), l, round(float(z.out), 2), round(float(z.o), 3), round(float(z.sc), 3), round(float(z.L), 2), round(float(z.S), 2), round(float(z.ph), 2)]
    json.dump(dict(at=int(now), cols=["mean", "over", "line", "out", "opp", "score", "season", "recent", "ph"], rows=rows), open("data/app/proj.json", "w"), separators=(",", ":")); print("projected", len(rows), "props today")
if __name__ == "__main__":
    if "--live" not in sys.argv: history()
    live()
