"""What the app's Database page shows, cut from engine/out/prop_lab.db. Run after db_build.py and system_check.py.
    python engine/app_library.py [--all]   -> data/app/lib.json (checks, counts, training) + lib_bets.json daily; --all also lib_props.json and lib_notes.json (big, weekly)"""
import json, os, re, sqlite3, sys, time
import pandas as pd
c = sqlite3.connect("engine/out/prop_lab.db"); q = lambda s: pd.read_sql(s, c); AT = int(time.time())
def out(n, d): p = f"data/app/{n}.json"; json.dump(d, open(p, "w"), separators=(",", ":"), allow_nan=False); print(p, f"{os.path.getsize(p) / 1e6:.2f} MB")
N = lambda x, d=2: None if x is None or pd.isna(x) else round(float(x), d); T = lambda x: "" if x is None or pd.isna(x) else str(x)
J = lambda n: json.load(open(f"data/app/{n}.json")); D = J("db_info"); D.pop("missing", None)
b = q("select * from bets order by date desc, row desc"); leg = b.type.astype(str).str.contains(r"leg$|mock", regex=True)
MN = {"rec_yds": "receiving yards", "rush_yds": "rushing yards", "pass_yds": "passing yards", "h2h": "moneyline", "threes": "threes"}
def text(r):
    s = T(r.selection)
    return f"{T(r.player)} {s} {T(r.line)} {MN.get(T(r.market), T(r.market)).replace("_", " ")}".strip() if s.lower() in ("over", "under", "more", "less", "yes", "no") else s if len(s) > 18 else f"{T(r.player)} {s}".strip()
ST = dict(zip(b.decision, b.decision)); how = lambda r: "Leg" if leg[r.Index] else "Real" if r.real else "Practice" if str(r.decision).lower() in ("paper", "mock", "shadow") else "Passed"
out("lib_bets", dict(built=AT, rows=[[int(r.id), r.date, T(r.sport), T(r.section), T(r.kind), how(r), text(r)[:300], T(r.odds) or (f"{T(r.payout_mult)}x" if T(r.payout_mult) else ""), N(r.stake_n), T(r.outcome), N(r.profit_n), N(r.model_prob_n, 4), T(r.notes)[:1100]] for r in b.itertuples()]))
hist = q("select count(*) n, count(actual) g, min(date) a, max(date) z from props").iloc[0]
out("lib", dict(built=AT, info=D, check=J("check"), train=J("train"), p6=json.load(open("engine/data/pick6_bands.json"))["cuts"], props=dict(n=int(hist.n), graded=int(hist.g), a=hist.a, z=hist.z)))
if "--all" in sys.argv:
    p = q("select sport, date, player, market, line, over, under, l0, o0, actual from props where actual is not null order by date desc"); U = {k: sorted(p[k].unique()) for k in ("player", "market", "date")}; ix = {k: {v: i for i, v in enumerate(u)} for k, u in U.items()}; SP = ["nba", "nfl", "nhl"]; f = lambda s, d=1: [None if pd.isna(x) else round(float(x), d) for x in s]; i0 = lambda s: [None if pd.isna(x) else int(x) for x in s]
    out("lib_props", dict(built=AT, players=U["player"], markets=[m.replace("player_", "") for m in U["market"]], dates=U["date"], s=[SP.index(x) for x in p.sport], p=[ix["player"][x] for x in p.player], m=[ix["market"][x] for x in p.market], d=[ix["date"][x] for x in p.date], l=f(p.line), l0=f(p.l0), o=i0(p.over), u=i0(p.under), y=f(p.actual)))
    n = q("select path, title, date, body from notes"); n = n[~n.path.str.contains(r"^(?:data/|\.github|Record/Systems Check|Record/Training)", regex=True)]; out("lib_notes", dict(built=AT, rows=[[r.path[:-3], r.title, r.date, re.sub(r"^---\n.*?\n---\n", "", r.body, flags=re.S)[:60000]] for r in n.itertuples()]))
