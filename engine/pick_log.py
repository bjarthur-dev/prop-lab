"""The pick log: every DraftKings prop we have ever priced, from the first look to the last one before the game, with the other books, our fair chance, the rating and what happened.
    python engine/pick_log.py            -> data/picks/<sport>_<date>.csv.gz for new or changed days (last 3 always), data/app/track_doc.json (price paths for tracked and placed picks)
    python engine/pick_log.py --all      rebuild every day
Same math as engine/app_board.py: DK's no-vig price moved toward the other books at the same line by trust(), minus the over haircut. Rating = score() in the app. One row per player and stat; `path` holds every look: [time, line, over, under, fair over, trust, books].
Columns o_ = opening look, c_ = closing look (the last one at or before the start), h_ = the highest rating it ever had. sd = side it favored then. No fair chance means fewer than 2 other books had DK's line."""
import glob, gzip, json, os, re, sys, time, unicodedata
import numpy as np, pandas as pd; np.seterr(divide="ignore", invalid="ignore")
sys.path.insert(0, os.path.dirname(__file__))
import app_board as AB
W, SKIP, HAIR, ST, PTS = AB.W, AB.SKIP, AB.HAIR, AB.ST, AB.PTS; SPORTS = ["nba", "nfl", "nhl", "ncaaf", "ncaab"]
k = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(n)).encode("ascii", "ignore").decode().lower()))
imp = lambda o: np.where(o < 0, -o / (-o + 100), 100 / (o + 100)); dec = lambda o: np.where(o < 0, 1 + 100 / np.abs(o), 1 + o / 100)
def score(v, t, p):
    s = np.floor(100 * np.clip((v + .08) / .1, 0, 1) * np.clip((t - .3) / .6, 0, 1) * np.where((p < .3) | (p > .75), .6, 1) + .5); return np.where(np.isnan(v), 0, s)
def raw(sp, day):
    fr = []
    for f in sorted(glob.glob(f"data/odds/{sp}/{day}/*.csv")):
        if os.path.basename(f).startswith("games"): continue
        try: d = pd.read_csv(f, low_memory=False)
        except Exception: continue
        if {"player", "side", "price", "book", "line", "market"} <= set(d.columns) and "over" not in d.columns:
            d = d[d.side.isin(["Over", "Under"])]
            if len(d): d = d.pivot_table(index=["snap_et", "game", "start_et", "book", "market", "player", "line"], columns="side", values="price", aggfunc="last").reset_index().rename(columns={"Over": "over", "Under": "under"})
        if {"player", "over", "under", "book", "line", "market"} <= set(d.columns): fr.append(d[["snap_et", "game", "start_et", "book", "market", "player", "line", "over", "under"]])
    if not fr: return None
    o = pd.concat(fr, ignore_index=True); o = o[~o.market.astype(str).str.contains("alternate") & ~o.book.isin(SKIP)]
    for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
    o = o.dropna(subset=["player", "line", "over", "under"]); o = o[(o.over != 0) & (o.under != 0)]
    o["t"] = pd.to_datetime(o.start_et, utc=True, format="ISO8601").astype("int64") // 10**9 if str(pd.to_datetime(o.start_et, utc=True, format="ISO8601").dtype).startswith("datetime64[ns") else pd.to_datetime(o.start_et, utc=True, format="ISO8601").map(lambda x: int(x.timestamp()))
    o["s"] = pd.to_datetime(o.snap_et, utc=True, format="ISO8601").map(lambda x: int(x.timestamp())); return o[o.s <= o.t]
def looks(o):   # one row per look at DK's main line, with the others at that line
    o = o.drop_duplicates(["s", "game", "market", "player", "book", "line"]); io, iu = imp(o.over.values), imp(o.under.values); o = o.assign(q=io / (io + iu), h=io + iu)
    d = o[o.book == "draftkings"].copy(); d["far"] = (d.q - .5).abs(); d = d.sort_values("far").drop_duplicates(["s", "game", "market", "player"]).drop(columns=["far", "book"])
    x = o[(o.book != "draftkings")]; K = ["s", "game", "market", "player"]; nb = x.groupby(K).book.nunique().rename("nb"); z = x[(x.h >= 1) & (x.h <= 1.15)].copy(); z["w"] = z.book.map(W).fillna(1.0); z["wq"] = z.w * z.q
    a = z.groupby(K + ["line"]).agg(n=("q", "size"), w=("w", "sum"), wq=("wq", "sum")).reset_index(); d = d.merge(a, on=K + ["line"], how="left").merge(nb, on=K, how="left"); d["n"] = d.n.fillna(0)
    ag = d.n / d.nb.clip(lower=1); pt = d.market.isin(PTS).astype(float); X = [1, d.n - 5, ag - .9, pt - .4]
    A = np.maximum(sum(c * v for c, v in zip(ST["dk"], X)), .02); B = np.maximum(sum(c * v for c, v in zip(ST["oth"], X)), .015); tr = np.clip(A / (A + B), .3, .97); d["tr"] = np.where(d.n >= 2, tr, .3)
    d["f"] = np.where(d.n >= 2, d.q + d.tr * (d.wq / d.w - d.q) - HAIR, np.nan); f = d.f.values
    vo, vu = f * dec(d.over.values) - 1, (1 - f) * dec(d.under.values) - 1; d["ro"], d["ru"] = score(vo, d.tr.values, f), score(vu, d.tr.values, 1 - f); return d.sort_values("s"), x
COL = {"nba": dict(points=["pts"], rebounds=["reb"], assists=["ast"], threes=["fg3m"], points_rebounds_assists=["pts", "reb", "ast"]),
       "nfl": dict(pass_yds=["pyd"], rush_yds=["ryd"], reception_yds=["recyd"], receptions=["rec"], pass_tds=["ptd"], rush_attempts=["car"], pass_completions=["cmp"], pass_attempts=["att"], pass_interceptions=["int"], rush_reception_yds=["ryd", "recyd"]),
       "nhl": dict(shots_on_goal=["sog"], points=["goals", "a"], assists=["a"], blocked_shots=["blk"], total_saves=["sv"])}
COL["ncaab"], COL["ncaaf"] = COL["nba"], COL["nfl"]; RES = {}
def results(sp):
    if sp in RES: return RES[sp]
    R = {}
    try: S = json.load(open(f"data/app/stats_{sp}.json"))
    except Exception: S = None
    if S:
        L = S["logs"]; C = COL[sp]
        for i in range(len(L["p"])):
            key = (S["games"][L["g"][i]][0], k(S["names"][L["p"][i]][0]))
            for m, cs in C.items():
                if all(c in L for c in cs): v = [L[c][i] for c in cs]; R[key + ("player_" + m,)] = sum(x or 0 for x in v)
    RES[sp] = (R, {d for d, _, _ in R}); return RES[sp]
def american(o): return int(o)
CACHE = {}
def folder(sp, d):
    if (sp, d) not in CACHE:
        o = raw(sp, d) if os.path.isdir(f"data/odds/{sp}/{d}") else None
        if o is not None: o = o.assign(day=pd.to_datetime(o.t, unit="s", utc=True).dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d"))
        CACHE[(sp, d)] = o
    return CACHE[(sp, d)]
def day(sp, d):   # every look at games played on d. NFL prices are pulled days ahead and sit in the folder of the day they were pulled
    F = [folder(sp, (pd.Timestamp(d) - pd.Timedelta(days=i)).strftime("%Y-%m-%d")) for i in range(7, -2, -1)]; F = [o[o.day == d] for o in F if o is not None]; F = [o for o in F if len(o)]
    if not F: return None
    o = pd.concat(F, ignore_index=True)
    L, _ = looks(o); R, have = results(sp); rows = []
    for (g, m, p), x in L.groupby(["game", "market", "player"], sort=False):
        a, c = x.iloc[0], x.iloc[-1]; r = np.maximum(x.ro.values, x.ru.values); j = int(r.argmax()); h = x.iloc[j]; path = []
        for y in x.itertuples():
            v = [int(y.s), float(y.line), int(y.over), int(y.under), None if np.isnan(y.f) else round(float(y.f), 4), round(float(y.tr), 2), int(y.n)]
            if not path or v[1:] != path[-1][1:] or y.s == c.s: path.append(v)
        dt = pd.Timestamp(int(a.t), unit="s", tz="America/New_York").date().isoformat(); q = dict(date=dt, sport=sp, game=g, start=int(a.t), player=p, market=m, looks=len(x))
        for nm, y in (("o", a), ("c", c), ("h", h)):
            q |= {nm + "_at": int(y.s), nm + "_line": y.line, nm + "_over": int(y.over), nm + "_under": int(y.under), nm + "_f": None if np.isnan(y.f) else round(float(y.f), 4), nm + "_n": int(y.n), nm + "_tr": round(float(y.tr), 2), nm + "_ro": int(y.ro), nm + "_ru": int(y.ru)}
        q["actual"] = R.get((dt, k(p), m)); q["played"] = int(dt in have); q["path"] = json.dumps(path, separators=(",", ":")); rows.append(q)
    return pd.DataFrame(rows)
def save(sp, d, x):
    os.makedirs("data/picks", exist_ok=True); f = f"data/picks/{sp}_{d}.csv.gz"; b = x.to_csv(index=False).encode(); z = gzip.compress(b, 9, mtime=0)
    if not os.path.exists(f) or gzip.decompress(open(f, "rb").read()) != b: open(f, "wb").write(z); return 1
    return 0
def books(sp, g, m, p, when, o):   # every book's line and price at one look
    x = o[(o.game == g) & (o.market == m) & (o.player == p)]; x = x[x.s <= when]
    if x.empty: return []
    x = x[x.s == x.s.max()].drop_duplicates(["book", "line"]); return [[b, float(l), int(a), int(u)] for b, l, a, u in zip(x.book, x.line, x.over, x.under)]
LAB = {"points": "player_points", "rebounds": "player_rebounds", "assists": "player_assists", "threes": "player_threes", "pts+reb+ast": "player_points_rebounds_assists", "passing yards": "player_pass_yds", "rushing yards": "player_rush_yds", "receiving yards": "player_reception_yds", "receptions": "player_receptions", "passing tds": "player_pass_tds",
       "carries": "player_rush_attempts", "completions": "player_pass_completions", "pass attempts": "player_pass_attempts", "interceptions": "player_pass_interceptions", "rush+rec yards": "player_rush_reception_yds", "shots on goal": "player_shots_on_goal"}
def track():   # full price paths and books for everything tracked or placed in the app
    try: E = json.load(open("data/app/app_export.json"))["docs"]
    except Exception: return
    want = {}; now = time.time()
    for c in ("track", "bets"):
        for did, b in (E.get(c) or {}).items():
            at = (b.get("pAt") or 0) / 1000
            for i, l in enumerate(b.get("legs") or []):
                m = re.match(r"(.*?)\s+(over|under|more|less)\s+([\d.]+)\s+(?:or [\d.]+ )?([a-z+ ]+)", str(l), re.I)
                if m and LAB.get(m[4].strip().lower()): want[(k(m[1]), LAB[m[4].strip().lower()], round(at))] = (did, i)
    old = {}
    try: old = json.loads(json.load(open("data/app/track_doc.json"))["json"])["p"]
    except Exception: pass
    P = {}
    for sp in SPORTS:
        if not os.path.isdir(f"data/odds/{sp}"): continue
        days = sorted(os.listdir(f"data/odds/{sp}"))[-12:]; o = [x for x in (raw(sp, d) for d in days) if x is not None and len(x)]
        if not o or not want: continue
        o = pd.concat(o, ignore_index=True); o["k"] = o.player.map(k); o = o[o.k.isin({w[0] for w in want}) & o.market.isin({w[1] for w in want})]
        if o.empty: continue
        L, _ = looks(o); R, have = results(sp)
        for (pk, m, at), (did, i) in want.items():
            x = L[(L.k == pk) & (L.market == m) & (L.t > at - 3600)]
            if x.empty: continue
            t0 = x.t.min(); x = x[x.t < t0 + 43200]; t0 = x.t.iloc[-1]; g, p = x.game.iloc[0], x.player.iloc[0]; path = [[int(y.s), float(y.line), int(y.over), int(y.under), None if np.isnan(y.f) else round(float(y.f), 4), round(float(y.tr), 2), int(y.n)] for y in x.itertuples()]
            path = [v for j, v in enumerate(path) if j in (0, len(path) - 1) or v[1:] != path[j - 1][1:]]; path = path[:1] + path[1:][-29:]; dt = pd.Timestamp(int(t0), unit="s", tz="America/New_York").date().isoformat()
            P[f"{did}|{i}"] = dict(s=sp, g=g, t=int(t0), p=p, m=m, path=path, bo=books(sp, g, m, p, x.s.iloc[0], o), bt=books(sp, g, m, p, max(at, x.s.iloc[0]), o), bc=books(sp, g, m, p, x.s.iloc[-1], o), x=R.get((dt, pk, m)))
    for key, v in old.items():   # keep finished ones whose raw prices have aged out
        if key not in P and key.split("|")[0] in {**(E.get("track") or {}), **(E.get("bets") or {})}: P[key] = v
    j = json.dumps(dict(at=int(now), p=P), separators=(",", ":")); json.dump(dict(at=int(now * 1000), json=j), open("data/app/track_doc.json", "w")); print("track", len(P), "of", len(want), "legs", len(j), "bytes")
PC = ["d", "s", "g", "p", "m", "sd", "t", "oa", "ol", "oo", "op", "or", "on", "hr", "ca", "cl", "co", "cp", "cr", "cn", "lk", "x", "pl"]
def compact(D, path=0):   # t = start in minutes since 1970, oa and ca = minutes before the start. One side per prop: the one we rated higher. Small arrays so a phone can hold every pick ever logged
    N = {c: {} for c in "dsgpm"}; ix = lambda c, v: N[c].setdefault(v, len(N[c])); o = []; H = []
    f3 = lambda v: None if v is None or v != v else round(float(v), 3); num = lambda v: None if v is None or v != v else (int(v) if float(v).is_integer() else float(v))
    M = {}
    for q, r in enumerate(D.itertuples()):
        a, b = max(r.o_ro, r.h_ro, r.c_ro), max(r.o_ru, r.h_ru, r.c_ru); F = r.c_f if r.c_f == r.c_f else r.o_f
        # the side is picked by the first look only, so results by first rating aren't flattered by what we learned later
        first = r.o_ro > r.o_ru if r.o_ro != r.o_ru else a > b if a != b else F == F and F * dec(r.c_over) > (1 - F) * dec(r.c_under); sides = [first] + ([not first] if (b if first else a) >= 50 else [])
        for over in sides:
            P = (lambda f: f) if over else (lambda f: 1 - f); M[(q, 0 if over else 1)] = len(o); M.setdefault(q, len(o))
            o.append([ix("d", r.date), ix("s", r.sport), ix("g", r.game), ix("p", r.player), ix("m", r.market), 0 if over else 1, int(r.start) // 60, int(r.start - r.o_at) // 60, num(r.o_line), int(r.o_over if over else r.o_under), f3(P(r.o_f)), int(r.o_ro if over else r.o_ru), int(r.o_n), int(a if over else b),
                      int(r.start - r.c_at) // 60, num(r.c_line), int(r.c_over if over else r.c_under), f3(P(r.c_f)), int(r.c_ro if over else r.c_ru), int(r.c_n), int(r.looks), num(r.actual), int(r.played)])
            if path: H.append(json.loads(r.path) if max(a, b) >= 50 and r.looks > 1 else 0)
    compact.where = M
    return dict(at=int(time.time()), cols=PC, **{c: list(N[c]) for c in "dsgpm"}, rows=o, **(dict(path=H) if path else {}))
def mk(t, sp):   # a bet slip's words for a stat -> market
    t = str(t).lower().replace("_", " ")
    for pat, m in ((r"pra|pts ?\+ ?reb ?\+ ?ast|p\+r\+a", "points_rebounds_assists"), (r"\+|pr\b|pa\b|ra\b", ""), (r"pass.*(td|touch)", "pass_tds"), (r"pass.*att", "pass_attempts"), (r"compl", "pass_completions"), (r"\bint", "pass_interceptions"), (r"td|touch|score", ""), (r"pass", "pass_yds"), (r"recept|catch|^rec$", "receptions"), (r"rec", "reception_yds"), (r"rush.*att|carr", "rush_attempts"), (r"rush", "rush_yds"), (r"3|three|fg3m", "threes"), (r"reb", "rebounds"), (r"ast|assist", "assists"), (r"sog|shots", "shots_on_goal"), (r"pts|point", "points")):
        if re.search(pat, t): return "player_" + m if m else ""
    return ""
def placed(D):   # every leg of every real bet, joined to its row in the log
    import db_build
    b = db_build.bets(); b = b[b.real == 1]; L = db_build.legs(b); B = b.set_index("row"); I = {}
    for i, r in enumerate(zip(D.date, D.player, D.market)): I.setdefault((r[0], k(r[1]), r[2]), i)
    o = []; miss = 0
    for r in L.itertuples():
        m = mk(r.stat, ""); hit = None
        for dd in (0, 1, 2, 3, 4):
            hit = I.get(((pd.Timestamp(r.date) + pd.Timedelta(days=dd)).strftime("%Y-%m-%d"), k(r.player), m)) if m else None
            if hit is not None: break
        if hit is None: miss += 1; continue
        x = B.loc[r.bet_row]; o.append([hit, str(x.id), float(r.line), 0 if str(r.side).lower().startswith(("o", "m")) else 1, None if pd.isna(x.stake_n) else float(x.stake_n), str(x.outcome), str(x.section)])
    print("placed legs", len(o), "joined,", miss, "not a logged prop"); return o
def app():   # every pick for the app: the whole history as a file, the last few days with price paths as a live document
    import base64
    F = sorted(glob.glob("data/picks/*.csv.gz")); D = pd.concat([pd.read_csv(f) for f in F], ignore_index=True); J = compact(D); J["bets"] = [[compact.where.get((b[0], b[3]), compact.where[b[0]]), *b[1:]] for b in placed(D)]; json.dump(J, open("data/app/picks.json", "w"), separators=(",", ":"))
    today = pd.Timestamp.now(tz="America/New_York").date()
    for n, lim in ((3, 0), (2, 0), (1, 0), (1, 1)):
        x = D[D.date >= (today - pd.Timedelta(days=n)).isoformat()]; z = base64.b64encode(gzip.compress(json.dumps(compact(x, 0 if lim else 1), separators=(",", ":")).encode(), 9)).decode()
        if len(z) < 235000: break
    json.dump(dict(at=int(time.time() * 1000), gz=z), open("data/app/picks_doc.json", "w")); print("app", len(J["rows"]), "picks", os.path.getsize("data/app/picks.json"), "bytes, live part", len(x), "picks", len(z), "bytes")
if __name__ == "__main__":
    T0 = time.time(); n = c = 0
    if "--track" not in sys.argv:
        for sp in SPORTS:
            if not os.path.isdir(f"data/odds/{sp}"): continue
            D = sorted(x for x in os.listdir(f"data/odds/{sp}") if re.match(r"20\d\d-", x)); D = pd.date_range(D[0], pd.Timestamp(D[-1]) + pd.Timedelta(days=4)).strftime("%Y-%m-%d").tolist(); D = D if "--all" in sys.argv else D[-8:]
            for d in D:
                x = day(sp, d)
                if x is not None and len(x): n += len(x); c += save(sp, d, x)
            print(sp, len(D), "days", n, "rows so far", round(time.time() - T0), "s", flush=True)
    app(); track()
