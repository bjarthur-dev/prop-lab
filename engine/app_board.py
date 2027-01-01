"""Everything the Prop desk app shows, in one small file. Runs after every odds pull (odds.yml).
    python engine/app_board.py [--at ISO]  -> data/app/board.json
One row per DraftKings main-line prop in a game that hasn't started: DK's prices, every other book at that exact line, and the fair chance of the over.
fair = DK's own no-vig price moved toward the no-vig average of the OTHER books (Pinnacle x2, FanDuel x1.5) by the trust share (`tr`: more books and fewer moved lines = more trust), minus the over haircut from engine/fair.py. Needs 2+ other books, else null."""
import glob, json, os, re, sys, unicodedata
from statistics import NormalDist, median
import numpy as np, pandas as pd
ST = json.load(open("data/strength.json")); PTS = {"player_points", "player_points_rebounds_assists"}
def trust(n, ag, m):   # how far to believe the other books over DK. Fitted on 23,326 NBA props, engine/study_strength.py: who moved toward whom
    x = (1, n - 5, ag - .9, (m in PTS) - .4); a, b = max(sum(c * v for c, v in zip(ST["dk"], x)), .02), max(sum(c * v for c, v in zip(ST["oth"], x)), .015); return min(.97, max(.3, a / (a + b)))
W = {"pinnacle": 2.0, "fanduel": 1.5}; SKIP = {"pick6", "betr", "prizepicks", "underdog"}; HAIR = .015; OWN = .3   # DK's own no-vig price gets 30%: fitted on 22,420 graded NBA props 12/30 (0.76 others, 0.36 DK)
PHI = {"player_reception_yds": 26, "player_rush_yds": 23, "player_pass_yds": 20}; ND = NormalDist()   # variance / mean, engine/study_live_nfl.py
PHN = {k: v for k, v in json.load(open("data/dispersion.json"))["nba"].items()}   # NBA count stats: negative binomial
def sf(l, m, v):
    p = 1 / v; k = m * p / (1 - p); q = p ** k; c = q
    for i in range(int(l // 1)): q *= (i + k) / (i + 1) * (1 - p); c += q
    return max(0.0, 1 - c)
def nb_mean(l, p, v):
    a, b = .05, 90
    for _ in range(26):
        c = (a + b) / 2; a, b = (c, b) if sf(l, c, v) < p else (a, c)
    return (a + b) / 2
def nv(a, u):   # no-vig chance by the power method: it takes more of the cut off long shots, which plain division overrates
    p, q = imp(a), imp(u); lo, hi = .5, 3.
    for _ in range(40):
        k = (lo + hi) / 2; lo, hi = (k, hi) if p ** k + q ** k > 1 else (lo, k)
    return p ** ((lo + hi) / 2)
def teams():   # player -> team, so a Pick6 slip can be checked for players from 2 teams
    import re, unicodedata; k = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(n)).encode("ascii", "ignore").decode().lower())); T = {}
    for sp, f, p, t, o in (("nba", "engine/data/players_2026-27.csv", "PLAYER_NAME", "TEAM_ABBREVIATION", "GAME_DATE"), ("nfl", "engine/data/nfl/snap_counts_2026.csv", "player", "team", "week")):
        try: d = pd.read_csv(f, usecols=[p, t, o], low_memory=False).sort_values(o); T[sp] = dict(zip(d[p].map(k), d[t]))
        except Exception as e: print("teams", sp, repr(e)[:80])
    return lambda sp, n: T.get(sp, {}).get(k(n))
def moved(l, m, h):   # other books' lines moved to line l: (chance of the over, books) or None
    q = [(c, imp(a) / (imp(a) + imp(u))) for c, a, u in zip(h.line, h.over, h.under) if 1 <= imp(a) + imp(u) <= 1.15]
    if len(q) < 2: return None
    if m in PHI: mu = median(mean_at(c, p, PHI[m]) for c, p in q); return ND.cdf((mu - l) / (PHI[m] * mu) ** .5), len(q)
    if m in PHN: return sf(l, median(nb_mean(c, p, PHN[m]) for c, p in q), PHN[m]), len(q)
    return None
def mean_at(l, p, phi):   # full-game mean that makes P(over l) = p
    m = max(l, 1.0)
    for _ in range(30): m = max(.5, l + ND.inv_cdf(min(.97, max(.03, p))) * (phi * m) ** .5)
    return m
def over(mu, l, ph, m):   # chance a projection clears a line: the same curves as engine/project.py, without scipy (this also runs on the quick pull)
    if m in ("player_pass_yds", "player_rush_yds", "player_reception_yds", "player_rush_reception_yds"): k = mu / ph; return 1 - ND.cdf(((l / mu) ** (1 / 3) - 1 + 1 / (9 * k)) * 3 * k ** .5)   # gamma, Wilson and Hilferty
    v = max(ph, 1.01); up = sf(l, mu, v); return up / max(.05, 1 - (sf(l - 1, mu, v) - up if l % 1 == 0 else 0))
pkey = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(n)).encode("ascii", "ignore").decode().lower()))   # same as K in engine/project.py
def lab_use(rows, now):
    P = json.load(open("data/app/proj.json")); L = json.load(open("data/live_model.json")) if os.path.exists("data/live_model.json") else {}; lg = lambda p: float(np.log(min(.99, max(.01, p)) / (1 - min(.99, max(.01, p)))))
    if now - P["at"] > 72000: P = dict(rows={})
    for r in rows:
        z = P["rows"].get("|".join([r["s"], pkey(r["p"]), r["m"]])); d = 0.
        if z: q = min(.98, max(.02, over(z[0], r["l"], z[8], r["m"]))); r["pj"] = [z[0], round(q, 3)]
        w = (L.get(r["s"]) or {}).get("w"); f = r.get("f")
        if not w or f is None: continue
        if z: d = max(-1.5, min(1.5, lg(q) - lg(f)))
        elif any(k.split("@")[0] in ("proj", "out", "opp", "score") for k in w): continue   # no projection, no change
        x = dict(one=1., slope=lg(f), proj=d, books=(r["n"] - 5) / 5, out=z[3] if z else 0., opp=z[4] if z else 0., score=z[5] if z else 0., far=lg(f) * abs(lg(f)), low=float(r["l"] <= 1.5)); y = lg(f) + sum(b * x[k.split("@")[0]] for k, b in w.items() if "@" not in k or r["m"] == "player_" + k.split("@")[1]); r["f"] = round(min(.98, max(.02, 1 / (1 + float(np.exp(-y))))), 4)
imp = lambda o: -o / (-o + 100) if o < 0 else 100 / (o + 100)
def main():
    now = pd.Timestamp(sys.argv[sys.argv.index("--at") + 1]) if "--at" in sys.argv else pd.Timestamp.now(tz="UTC"); now = now.tz_convert("UTC"); rows = []; seen = {}; lv = []; p6 = []; TM = teams()
    for sp in sorted(os.listdir("data/odds")):
        fr = []
        for day in [x for x in sorted(os.listdir(f"data/odds/{sp}")) if x <= (now + pd.Timedelta("48h")).strftime("%Y-%m-%d")][-4:]:
            for f in glob.glob(f"data/odds/{sp}/{day}/*.csv"):
                if os.path.basename(f).startswith("games"): continue
                try: d = pd.read_csv(f, low_memory=False)
                except Exception: continue
                if {"player", "side", "price", "book", "line", "market"} <= set(d.columns) and "over" not in d.columns:   # one row per side (nflx, nfllive, nbalive files)
                    d = d[d.side.isin(["Over", "Under"])]
                    if len(d): d = d.pivot_table(index=["snap_et", "game", "start_et", "book", "market", "player", "line"], columns="side", values="price", aggfunc="last").reset_index().rename(columns={"Over": "over", "Under": "under"})
                if {"player", "over", "under", "book", "line", "market"} <= set(d.columns): fr.append(d)
        if not fr: continue
        o = pd.concat(fr, ignore_index=True); o = o[~o.market.astype(str).str.contains("alternate")]
        for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
        o = o.dropna(subset=["player", "line", "over", "under"]); o = o[(o.over != 0) & (o.under != 0)]
        o["t"] = pd.to_datetime(o.start_et, utc=True); o["s"] = pd.to_datetime(o.snap_et, utc=True)
        o = o[(o.t > now - pd.Timedelta("10h")) & (o.s <= now) & (now - o.s < pd.Timedelta("36h"))]; k6 = o[(o.book == "pick6") & (o.t > now)]; o = o[~o.book.isin(SKIP)]
        for (p, m), x in k6.groupby(["player", "market"]):   # Pick6 regular lines with both sides offered
            x = x[x.s == x.s.max()].iloc[-1]; h = o[(o.player == p) & (o.market == m) & (o.s <= o.t)]; h = h[h.s == h.s.max()].drop_duplicates(["book", "line"]) if len(h) else h; q = h[h.line == x.line]
            ex = [(imp(a) / (imp(a) + imp(u)), W.get(b, 1)) for b, a, u in zip(q.book, q.over, q.under) if b != "draftkings" and 1 <= imp(a) + imp(u) <= 1.15]
            if len(ex) >= 2: f6, n6 = float(np.average([a for a, _ in ex], weights=[b for _, b in ex])), len(ex)
            else:
                z2 = moved(x.line, m, h[h.book != "draftkings"].drop_duplicates("book"))
                if not z2: continue
                f6, n6 = z2[0], 0
            p6.append(dict(s=sp, g=x.game, t=int(x.t.timestamp()), at=int(x.s.timestamp()), p=p, m=m, l=float(x.line), f=round(f6 - .008, 4), n=n6, tm=TM(sp, p)))
        L = o[(o.s > o.t) & (now - o.s < pd.Timedelta("4h"))]; o = o[o.s <= o.t]   # L = live prices of games in progress
        for (g, m), x in L.groupby(["game", "market"]):
            x = x[x.s == x.s.max()].drop_duplicates(["player", "book", "line"])
            for (p, l), y in x.groupby(["player", "line"]):
                dk = y[y.book == "draftkings"]
                if dk.empty: continue
                q = [(imp(a) / (imp(a) + imp(u)), W.get(b, 1)) for b, a, u in zip(y.book, y.over, y.under) if b not in ("draftkings", "pinnacle") and 1 <= imp(a) + imp(u) <= 1.2]
                lv.append(dict(s=sp, p=p, m=m, l=float(l), o=int(dk.over.iloc[0]), u=int(dk.under.iloc[0]), at=int(y.s.iloc[0].timestamp()), f=round(float(np.average([a for a, _ in q], weights=[b for _, b in q])), 4) if len(q) >= 2 else None, n=len(q)))
        for (g, m), x in o.groupby(["game", "market"]):
            MV = {}   # how DK's line and price moved over the last day and a half
            for (pp, sn), q0 in x[(x.book == "draftkings") & (x.t > now)].sort_values("s").groupby(["player", "s"], sort=True):
                r0 = min(q0.itertuples(), key=lambda r: abs(imp(r.over) - imp(r.under))); v0 = [int(sn.timestamp()), float(r0.line), int(r0.over), int(r0.under)]; h0 = MV.setdefault(pp, [])
                if not h0 or h0[-1][1:] != v0[1:]: h0.append(v0)
            x = x[x.s == x.s.max()].drop_duplicates(["player", "book", "line"])
            for (p, l), y in x.groupby(["player", "line"]):
                dk = y[y.book == "draftkings"]
                if dk.empty: continue
                z = y[y.book != "draftkings"]; q = [(b, a, u, imp(a) / (imp(a) + imp(u))) for b, a, u in zip(z.book, z.over, z.under) if 1 <= imp(a) + imp(u) <= 1.15]
                w = [W.get(b, 1) for b, *_ in q]; a, u = float(dk.over.iloc[0]), float(dk.under.iloc[0]); own = imp(a) / (imp(a) + imp(u))
                oth = x[(x.player == p) & (x.book != "draftkings")]; tr = trust(len(q), len(q) / max(oth.book.nunique(), 1), m) if len(q) >= 2 else .3
                f = own + tr * (float(np.average([r[3] for r in q], weights=w)) - own) - HAIR if len(q) >= 2 else None
                e = None; na = 0
                if f is None and y.t.iloc[0] > now - pd.Timedelta("10h"):   # nobody else has DK's exact line: move theirs to it (tested 12/30, Record/Oddball and Timing Study.md)
                    h = x[(x.player == p) & (x.book != "draftkings")].drop_duplicates("book"); z2 = moved(l, m, h); e = own - HAIR / 2
                    if z2: na = z2[1]; e = (1 - OWN) * z2[0] + OWN * own - HAIR
                rows.append(dict(s=sp, g=g, t=int(y.t.iloc[0].timestamp()), at=int(y.s.iloc[0].timestamp()), p=p, m=m, l=float(l), o=int(dk.over.iloc[0]), u=int(dk.under.iloc[0]), f=None if f is None else round(f, 4), n=len(q), tr=round(tr, 2), **({} if y.t.iloc[0] <= now or not TM(sp, p) else dict(tm=TM(sp, p))), **({} if e is None else dict(e=round(float(e), 4), na=na)), **(dict(mv=MV[p][-8:]) if len(MV.get(p, [])) > 1 else {}), b=[[b, int(a), int(u)] for b, a, u, _ in q] if y.t.iloc[0] > now else [], **(dict(x=ox) if y.t.iloc[0] > now and (ox := [[z.book, float(z.line), int(z.over), int(z.under)] for z in oth.drop_duplicates('book').itertuples() if z.line != l and z.book not in {b for b, *_ in q}]) else {})))
                if y.t.iloc[0] > now: seen[sp] = max(seen.get(sp, 0), rows[-1]["at"])
    G = {"nba": "nba", "nfl": "nfl", "ncaaf": "ncaaf", "ncaab": "ncaab", "nhl": "nhl"}; gl = []
    for sp in G:   # sides, totals, moneylines
        base = f"data/odds/{sp}"; fr = []
        if not os.path.isdir(base): continue
        for day in [x for x in sorted(os.listdir(base)) if x <= (now + pd.Timedelta("48h")).strftime("%Y-%m-%d")][-3:]:
            for f in sorted(glob.glob(f"{base}/{day}/games_*.csv"))[-6:]:
                try: d = pd.read_csv(f, low_memory=False)
                except Exception: continue
                if {"home", "away", "start", "book", "market", "name", "price", "snap_et"} <= set(d.columns): fr.append(d[["snap_et", "home", "away", "start", "book", "market", "name", "point", "price"]])
        if not fr: continue
        o = pd.concat(fr, ignore_index=True); o["t"] = pd.to_datetime(o.start, utc=True); o["s"] = pd.to_datetime(o.snap_et, utc=True); o["price"] = pd.to_numeric(o.price, errors="coerce"); o["point"] = pd.to_numeric(o.point, errors="coerce")
        o = o[(o.t > now) & (o.t < now + pd.Timedelta("80h")) & (o.s <= now) & (now - o.s < pd.Timedelta("30h")) & o.market.isin(["h2h", "spreads", "totals"]) & o.price.notna() & (o.price != 0) & ~o.book.isin(SKIP)]
        for (hm, aw, mk), x in o.groupby(["home", "away", "market"]):
            x = x[x.s == x.s.max()]; A = "Over" if mk == "totals" else aw; B = "Under" if mk == "totals" else hm; pr = []
            for b, y in x.groupby("book"):
                a, u = y[y.name == A], y[y.name == B]
                if len(a) and len(u): pr.append((b, None if mk == "h2h" else float(a.point.iloc[0]), float(a.price.iloc[0]), float(u.price.iloc[0])))
            dk = next((q for q in pr if q[0] == "draftkings"), None)
            if not dk: continue
            q = [z for z in pr if z[0] != "draftkings" and z[1] == dk[1] and 1 <= imp(z[2]) + imp(z[3]) <= 1.12]; own = nv(dk[2], dk[3]); tr = trust(len(q), len(q) / max(len(pr) - 1, 1), mk) if len(q) >= 2 else .3
            f = own + tr * (float(np.average([nv(z[2], z[3]) for z in q], weights=[W.get(z[0], 1) for z in q])) - own) if len(q) >= 2 else None
            gl.append(dict(s=sp, g=f"{aw}@{hm}", t=int(x.t.iloc[0].timestamp()), at=int(x.s.iloc[0].timestamp()), m=mk, l=dk[1], a=A, z=B, o=int(dk[2]), u=int(dk[3]), f=None if f is None else round(f, 4), n=len(q), tr=round(tr, 2), b=[[z[0], int(z[2]), int(z[3])] for z in q], x=[[z[0], z[1], int(z[2]), int(z[3])] for z in pr if z[0] != 'draftkings' and z not in q]))
    inj = None
    try:   # official NBA injury report: who is in doubt, and whose props a doubtful teammate would change
        import injury_flags; inj, flag = injury_flags.flags()
        for r in [*rows, *p6]:
            if r["s"] == "nba" and r["t"] > now.timestamp() and (z := flag(r["p"], r["m"], r["g"])): r["iq"] = z
    except Exception as e: print("injury flags skipped:", repr(e)[:150])
    try:
        inf = None; import injury_flags; inf, flag = injury_flags.nfl_flags()
        for r in [*rows, *p6]:
            if r["s"] == "nfl" and r["t"] > now.timestamp() and (z := flag(r["p"], r["m"], r["g"], r.get("tm"))): r["iq"] = z
    except Exception as e: print("nfl injury flags skipped:", repr(e)[:150])
    try:   # overs were marked down a little too far (engine/fit_over.py)
        fx = json.load(open("data/over_fix.json"))["fix"]
        for r in rows:
            a = fx.get(f"{r['s']}|{r['m']}", fx.get(f"{r['s']}|*", 0))
            for c in ("f", "e"):
                if r.get(c) is not None: r[c] = round(min(.98, max(.02, r[c] + a)), 4)
    except Exception as e: print("over fix skipped:", repr(e)[:100])
    lab = None
    try:   # our own projection next to each prop (engine/project.py), and any change that passed the lab (engine/lab.py)
        lab_use(rows, now.timestamp())
        J = json.load(open("data/app/lab.json")); lab = dict(at=J["at"], trial=J["trial"], live=J["live"], mk=[dict(title=m["title"], n=m["n"], live=m["live"], rows=[{k: r[k] for k in ("name", "gain", "lo", "hi", "stage")} for r in m["rows"]]) for m in J["markets"]], pat=dict(tried=J["patterns"]["tried"], rows=J["patterns"]["rows"][:12]), acc=J["acc"], recent=J.get("recent", []))
    except Exception as e: print("lab skipped:", repr(e)[:150])
    os.makedirs("data/app", exist_ok=True); json.dump(dict(built=int(now.timestamp()), lab=lab, inj=inj, inf=inf, pulled=seen, rows=rows, live=lv, p6=p6, gl=gl), open("data/app/board.json", "w"), separators=(",", ":")); print(len(gl), "game lines", len(p6), "Pick6 lines", len(rows), "props", seen, sum(r["f"] is not None for r in rows), "with a fair price")
if __name__ == "__main__": main()
