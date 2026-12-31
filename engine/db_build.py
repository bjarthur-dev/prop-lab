"""One database for everything Prop-Lab has ever stored: engine/out/prop_lab.db (SQLite). Rebuilt from the vault every day by database.yml and kept as a GitHub release file, so the vault stays the source of truth.
    python engine/db_build.py [--odds]     --odds also writes every raw odds snapshot to engine/out/odds_<sport>.parquet (needs pyarrow)
    python engine/db_build.py --ask "select ..."      run a question on it
Tables: bets, bet_legs, predictions, balance, clv, promos, promo_picks, pick6_cards, tracked, app_docs | props (every DraftKings line, first and last, with the result), scans, model_nba, model_nfl, matchup_model, game_lines, mechanism | raw_* (complete season files, every player) | games, box_nba, box_nfl, box_nhl, box_ncaaf, box_ncaab (NBA last season here = players still active; raw_players_2025_26 has all) | btc_contracts, btc_poly, btc_candles | notes (every document, searchable: notes match 'words'), studies, files (every data file and where it went), meta."""
import glob, json, os, re, sqlite3, sys, time; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
import ledger
from app_stats import k as norm
OUT = "engine/out/prop_lab.db"; T0 = time.time(); USED = {}
def rd(f, **a):
    try: d = pd.read_csv(f, low_memory=False, **a)
    except pd.errors.EmptyDataError: return pd.DataFrame()
    return d
def american(x):
    m = re.search(r"([+-]\d{3,5})", str(x)); return float(m[1]) if m else np.nan
def put(c, name, d, src=()):
    d = d.copy(); d.columns = [re.sub(r"\W+", "_", str(x)).strip("_").lower() or "x" for x in d.columns]; d = d.loc[:, ~d.columns.duplicated()]
    d.to_sql(name, c, index=False, if_exists="replace", chunksize=20000)
    for s in src: USED[s] = (name, USED.get(s, (0, 0))[1])
    return len(d)
def many(pat, extra=None, skip=None):
    fr, src = [], []
    for f in sorted(glob.glob(pat, recursive=True)):
        if skip and re.search(skip, f): continue
        d = rd(f)
        if d.empty: USED[f] = ("empty file", 0); continue
        if extra: d = extra(f, d)
        fr.append(d); src.append(f); USED[f] = ("", len(d))
    return (pd.concat(fr, ignore_index=True) if fr else pd.DataFrame()), src
def bets():
    b = rd("Record/bets.csv"); b.insert(0, "row", range(1, len(b) + 1)); r = str; b["real"] = ledger.is_real(b.decision).astype(int); b["section"] = b.apply(ledger.section, axis=1); b["kind"] = b.apply(ledger.kind, axis=1)
    z = b.result.astype(str).str.strip().str.replace(r"\(.*\)$", "", regex=True); b["outcome"] = np.where(b.result.isna(), np.where(b.real == 1, "open", "no result"), z.str.upper().map(ledger.RES).fillna(z.str.lower())); b["american"] = b.odds.map(american)
    for c in ("stake", "profit", "model_prob", "ev_pct", "payout_mult", "line"): b[c + "_n"] = pd.to_numeric(b[c], errors="coerce")
    b["dup_id"] = b.id.duplicated(keep=False).astype(int); b["date"] = b.date.astype(str).str[:10]; return b
LEG = re.compile(r"(?P<pl>[A-Z][\w.'’\- ]+?)\s+(?P<sd>MORE|LESS|OVER|UNDER|O|U)\s?(?P<ln>\d+(?:\.\d+)?)(?:\s*(?:-|or)\s*\d+(?:\.\d+)?)?\s*(?P<st>[A-Za-z+0-9_]+(?: (?:yds|yards|TDs?|attempts))?)", re.I)
def legs(b):
    o = []
    for r in b.itertuples():
        t = str(r.selection)
        if r.type and "single" in str(r.type) and pd.notna(r.line_n) and t.lower().split()[0:1] and t.lower().split()[0] in ("over", "under"): o.append((r.row, r.date, 0, r.player, t.lower().split()[0], r.line_n, r.market)); continue
        for i, x in enumerate(re.split(r"\s*(?:\+|;|,(?=\s*[A-Z]))\s*", t)):
            m = LEG.search(x)
            if m: o.append((r.row, r.date, i, m["pl"].strip(), "over" if m["sd"][0].upper() in "MO" else "under", float(m["ln"]), m["st"].lower()))
    return pd.DataFrame(o, columns=["bet_row", "date", "leg", "player", "side", "line", "stat"])
def notes(c):
    c.execute("drop table if exists notes"); c.execute("create virtual table notes using fts5(path, title, date, body, tokenize='porter unicode61')"); n = 0
    for f in sorted(glob.glob("**/*.md", recursive=True)):
        if f.startswith((".git", "node_modules")): continue
        t = open(f, encoding="utf-8", errors="replace").read(); d = re.search(r"20\d\d-\d\d-\d\d", f); h = re.search(r"^#\s+(.+)$", t, re.M)
        c.execute("insert into notes values (?,?,?,?)", (f, h[1].strip() if h else os.path.basename(f)[:-3], d[0] if d else "", t)); USED[f] = ("notes", 1); n += 1
    return n
def main():
    os.makedirs("engine/out", exist_ok=True); tmp = OUT + ".tmp"
    if os.path.exists(tmp): os.remove(tmp)
    c = sqlite3.connect(tmp); c.execute("pragma journal_mode=off"); N = {}
    b = bets(); N["bets"] = put(c, "bets", b, ["Record/bets.csv"]); USED["Record/bets.csv"] = ("bets", len(b)); L = legs(b); N["bet_legs"] = put(c, "bet_legs", L)
    for t, f in (("predictions", "Record/predictions.csv"), ("clv", "Record/CLV.csv"), ("mechanism", "Record/mechanism_tracker.csv"), ("expenses", "Record/expenses.csv"), ("promo_picks", "Record/promo_legs.csv"), ("model_nba", "data/shadow/nba_graded.csv"), ("model_nfl", "data/shadow/nfl_graded.csv"), ("matchup_model", "data/shadow/matchup_graded.csv"), ("game_lines", "data/shadow/game_lines_graded.csv"), ("price_edges_graded", "data/shadow/edges_graded.csv"), ("favorites_study", "data/shadow/favorites_study.csv"), ("pick6_variants", "data/shadow/pick6_variants.csv"), ("btc_contracts", "data/predictions/hist/deep_kalshi.csv.gz"), ("btc_poly", "data/predictions/hist/deep_poly.csv.gz"), ("btc_short_contracts", "data/predictions/hist/horizons.csv.gz"), ("btc_quotes_seen", "data/predictions/quotes.csv"), ("moonshots", "data/moonshot_bt.csv"), ("moonshot_rounds", "data/moonshot_rounds.csv"), ("nba_positions", "engine/data/positions.csv")):
        if os.path.exists(f):
            d = rd(f) if "positions" not in f else pd.read_csv(f, on_bad_lines="skip"); N[t] = put(c, t, d, [f]); USED[f] = (t, len(d))
    A = pd.concat([rd("Record/balance_anchors.csv").assign(section="sportsbook"), rd("Record/predictions_anchors.csv").assign(section="predictions")]); N["balance"] = put(c, "balance", A); USED["Record/balance_anchors.csv"] = USED["Record/predictions_anchors.csv"] = ("balance", 0)
    for t, pat, ex, sk in (("pick6_cards", "data/pick6_mults/*.csv", lambda f, d: d.assign(file=os.path.basename(f)), None), ("promo_lines", "data/pick6_promos/*.csv", lambda f, d: d.assign(file=os.path.basename(f)), None), ("scans", "data/edges/*.csv", lambda f, d: d.assign(date=os.path.basename(f)[:10], scan=re.sub(r"^[\d-]+_?|\.csv$", "", os.path.basename(f)) or "price"), None), ("injuries_nba", "data/injuries/nba/**/*.csv", lambda f, d: d.assign(file=f[19:]), None), ("results_mlb", "data/results/mlb/*.csv", None, None), ("cloud_box_nba", "data/box/nba/*.csv", lambda f, d: d.assign(file=os.path.basename(f)), "_gaps"), ("movers", "data/movers/*.csv", None, None), ("live_leaders", "data/live_leaders/*.csv", None, None), ("scores", "data/scores/*/*.csv", lambda f, d: d.assign(sport=f.split("/")[2]), None)):
        d, s = many(pat, ex, sk)
        if len(d): N[t] = put(c, t, d, s)
    P = []
    for sp in ("nba", "nfl", "nhl"):   # every DraftKings prop line with what happened
        f = f"engine/data/lines/{sp}.csv"; S = json.load(open(f"data/app/stats_{sp}.json")); d = rd(f); USED[f] = ("props", len(d)); nm = [n[0] for n in S["names"]]; R = {}
        for key, v in S.get("lines", {}).items():
            i, m = key.split("|", 1)
            for g, l, o, u, y, l0 in v: R[(S["games"][g][0], norm(nm[int(i)]), "player_" + m)] = y
        d["sport"] = sp; d["actual"] = [R.get((r.date, norm(r.player), r.market)) for r in d.itertuples()]; P.append(d)
    p = pd.concat(P, ignore_index=True); p["over_hit"] = np.where(p.actual.isna() | (p.actual == p.line), np.nan, (p.actual > p.line).astype(float)); N["props"] = put(c, "props", p)
    d, sr = many("data/picks/*.csv.gz")   # first and last look at every prop, with our fair chance, rating and all looks in between
    if len(d): N["picks"] = put(c, "picks", d, sr)
    G = []
    for sp in ("nba", "nfl", "nhl", "ncaab", "ncaaf"):   # every game and box score line, past seasons too
        for old in ("", "_old"):
            f = f"data/app/stats_{sp}{old}.json"
            if not os.path.exists(f): continue
            S = json.load(open(f)); g = pd.DataFrame(S["games"], columns=["date", "home", "away", "home_pts", "away_pts", "home_spread", "total", "info"]); T = S["teams"]; g["home"] = [T[i] for i in g.home]; g["away"] = [T[i] for i in g.away]; g.insert(0, "sport", sp); g.insert(1, "game", [f"{sp}{old}{i}" for i in range(len(g))]); G.append(g)
            l = pd.DataFrame({x: v for x, v in S["logs"].items()}); l["player"] = [S["names"][i][0] for i in l.p]; l["team"] = [T[i] for i in l.t]; l["date"] = [S["games"][i][0] for i in l.g]; l["opp"] = [T[S["games"][i][2] if S["games"][i][1] == t else S["games"][i][1]] for i, t in zip(l.g, l.t)]; l["game"] = [f"{sp}{old}{i}" for i in l.g]; l = l.drop(columns=["p", "g", "t"]).rename(columns={"h": "home"}); l = l[["game", "date", "player", "team", "opp", "home", *[x for x in l if x not in ("game", "date", "player", "team", "opp", "home")]]]
            l.columns = [x if x != "int" else "intercept" for x in l.columns]; l.to_sql(f"box_{sp}", c, index=False, if_exists="append", chunksize=20000); N[f"box_{sp}"] = N.get(f"box_{sp}", 0) + len(l); USED[f] = (f"games, box_{sp}", len(l) + len(g))
    N["games"] = put(c, "games", pd.concat(G, ignore_index=True))
    for a in ("BTC",):
        f = f"data/predictions/hist/long_{a}.csv.gz"
        if os.path.exists(f): d = rd(f); N["btc_candles"] = put(c, "btc_candles", d, [f]); USED[f] = ("btc_candles", len(d))
    for f in sorted(glob.glob("data/predictions/hist/*.csv.gz") + ["data/live_bt/plays.csv.gz"]):
        if f not in USED and os.path.exists(f): d = rd(f); t = re.sub(r"\W+", "_", os.path.basename(f)[:-7]).lower(); N[t] = put(c, t, d, [f]); USED[f] = (t, len(d))
    for f in sorted(glob.glob("engine/data/**/*.csv*", recursive=True)):   # complete raw season files: every player, not only the ones the app shows
        if f in USED: continue
        d = pd.read_csv(f, low_memory=False, on_bad_lines="skip")
        if len(d.columns): t = "raw_" + re.sub(r"\W+", "_", re.sub(r"^engine/data/|\.csv(\.gz)?$", "", f)).lower(); N[t] = put(c, t, d, [f]); USED[f] = (t, len(d))
    app = "data/app/app_export.json"
    if os.path.exists(app):   # what the Prop desk app holds: tracked picks, promos, wallets, typed Bitcoin prices
        J = json.load(open(app)); R = [(co, i, x.get("status", ""), json.dumps(x)) for co, D in J["docs"].items() for i, x in D.items()]; N["app_docs"] = put(c, "app_docs", pd.DataFrame(R, columns=["collection", "id", "status", "json"])); tk = [dict(id=i, kind=x["kind"], legs=" + ".join(x["legs"]), sport=x["lg"][0]["s"], starts=x["lg"][0]["t"], odds=x["od"], boost=x.get("bt", 0), chance=x["p"], rating=x["sc"], close_chance=x.get("cp"), close_odds=x.get("co"), status=x["status"], tracked_at=x["pAt"]) for i, x in J["docs"].get("track", {}).items()]; N["tracked"] = put(c, "tracked", pd.DataFrame(tk)); USED[app] = ("app_docs, tracked", len(R))
    S = [(os.path.basename(f), json.dumps(json.load(open(f)))) for f in sorted(glob.glob("data/*.json") + glob.glob("data/predictions/btc_*.json") + glob.glob("data/live_bt/model*.json") + glob.glob("engine/data/*.json"))]; N["studies"] = put(c, "studies", pd.DataFrame(S, columns=["name", "json"])); N["notes"] = notes(c)
    for f in sorted(glob.glob("data/predictions/hist/*.csv.gz") + ["data/live_bt/plays.csv.gz"]):
        if f not in USED and os.path.exists(f): d = rd(f); t = re.sub(r"\W+", "_", os.path.basename(f)[:-7]).lower(); N[t] = put(c, t, d, [f]); USED[f] = (t, len(d))
    for f in sorted(glob.glob("engine/data/**/*.csv*", recursive=True)):   # complete raw season files: every player, not only the ones the app shows
        if f in USED: continue
        d = pd.read_csv(f, low_memory=False, on_bad_lines="skip")
        if len(d.columns): t = "raw_" + re.sub(r"\W+", "_", re.sub(r"^engine/data/|\.csv(\.gz)?$", "", f)).lower(); N[t] = put(c, t, d, [f]); USED[f] = (t, len(d))
    app = "data/app/app_export.json"
    if os.path.exists(app):   # what the Prop desk app holds: tracked picks, promos, wallets, typed Bitcoin prices
        J = json.load(open(app)); R = [(co, i, x.get("status", ""), json.dumps(x)) for co, D in J["docs"].items() for i, x in D.items()]; N["app_docs"] = put(c, "app_docs", pd.DataFrame(R, columns=["collection", "id", "status", "json"])); tk = [dict(id=i, kind=x["kind"], legs=" + ".join(x["legs"]), sport=x["lg"][0]["s"], starts=x["lg"][0]["t"], odds=x["od"], boost=x.get("bt", 0), chance=x["p"], rating=x["sc"], close_chance=x.get("cp"), close_odds=x.get("co"), status=x["status"], tracked_at=x["pAt"]) for i, x in J["docs"].get("track", {}).items()]; N["tracked"] = put(c, "tracked", pd.DataFrame(tk)); USED[app] = ("app_docs, tracked", len(R))
    S = [(os.path.basename(f), json.dumps(json.load(open(f)))) for f in sorted(glob.glob("data/*.json") + glob.glob("data/predictions/btc_*.json") + glob.glob("data/live_bt/model*.json") + glob.glob("engine/data/*.json"))]; N["studies"] = put(c, "studies", pd.DataFrame(S, columns=["name", "json"])); N["notes"] = notes(c)
    # anything left over still goes in: tables as rows of JSON, everything else as text
    X = []; ALL = [f for f in glob.glob("Record/**/*.*", recursive=True) + glob.glob("data/**/*.*", recursive=True) + glob.glob("status/*.*") + glob.glob("engine/data/**/*.*", recursive=True) if os.path.isfile(f) and f not in USED and not f.startswith(("data/odds/", "data/app/", "data/live_bt/fixture"))]
    for f in sorted(ALL):
        if f.endswith((".gz", ".db", ".png", ".jpg", ".parquet")) or os.path.getsize(f) > 3e6: continue
        if f.endswith(".csv"):
            d = rd(f); X += [(f, i, r) for i, r in enumerate(d.astype(str).to_json(orient="records", lines=True).splitlines())] if len(d) else [(f, 0, "")]; USED[f] = ("other_rows", len(d))
        else: X.append((f, 0, open(f, encoding="utf-8", errors="replace").read())); USED[f] = ("other_rows", 1)
    N["other_rows"] = put(c, "other_rows", pd.DataFrame(X, columns=["path", "n", "content"]))
    F = []   # the inventory: every data file, and which table holds it
    for f in sorted(glob.glob("Record/**/*.*", recursive=True) + glob.glob("data/**/*.*", recursive=True) + glob.glob("engine/data/**/*.*", recursive=True)):
        if not os.path.isfile(f) or f.startswith("data/app/feed"): continue
        t = USED.get(f, ("", 0)); w = t[0] or ("odds archive" if f.startswith("data/odds/") else "studies" if f.endswith(".json") and os.path.basename(f) in {x for x, _ in S} else "app file" if f.startswith("data/app") else "")
        F.append((f, os.path.getsize(f), w, t[1]))
    F = pd.DataFrame(F, columns=["path", "bytes", "table_name", "rows"]); N["files"] = put(c, "files", F)
    for t, col in (("bets", "date"), ("bet_legs", "player"), ("props", "player"), ("props", "date"), ("games", "date"), ("scans", "player"), *[(f"box_{s}", "player") for s in ("nba", "nfl", "nhl", "ncaab", "ncaaf")]): c.execute(f"create index if not exists ix_{t}_{col} on {t}({col})")
    N["meta"] = 0; put(c, "meta", pd.DataFrame([("built", time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())), *[(f"rows_{a}", n) for a, n in N.items()]], columns=["key", "value"]).astype(str)); c.commit(); c.execute("vacuum"); c.close(); os.replace(tmp, OUT)
    miss = F[F.table_name == ""]; J = dict(built=int(time.time()), tables=N, rows=int(sum(N.values())), mb=round(os.path.getsize(OUT) / 1e6, 1), files=len(F), odds_files=int((F.table_name == "odds archive").sum()), odds_mb=round(float(F[F.table_name == "odds archive"].bytes.sum()) / 1e6), missing=miss.path.tolist()[:60]); json.dump(J, open("data/app/db_info.json", "w"), separators=(",", ":"))
    print(f"{J['rows']:,} rows, {J['mb']} MB, {len(F)} files, {len(miss)} not loaded, {time.time() - T0:.0f}s"); print({a: n for a, n in N.items()}); print("not loaded:", miss.path.tolist()[:25])
def odds():
    for sp in sorted(os.listdir("data/odds")):
        fr = []
        for f in glob.glob(f"data/odds/{sp}/*/*.csv"):
            d = rd(f)
            if d.empty: continue
            for x in d.columns: d[x] = d[x].astype("string")
            d["file"] = f[len("data/odds/"):]; fr.append(d)
        if fr: d = pd.concat(fr, ignore_index=True); p = f"engine/out/odds_{sp}.parquet"; d.to_parquet(p, compression="zstd", index=False); print(sp, len(d), "rows", round(os.path.getsize(p) / 1e6, 1), "MB", flush=True)
if __name__ == "__main__":
    if "--ask" in sys.argv: print(pd.read_sql(sys.argv[sys.argv.index("--ask") + 1], sqlite3.connect(OUT)).to_string(index=False, max_colwidth=120)); sys.exit()
    main(); "--odds" in sys.argv and odds()
