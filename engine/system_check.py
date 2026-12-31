"""Does everything work as it should? Runs daily after the database is built (database.yml).
    python engine/system_check.py  -> "Record/Systems Check.md" + data/app/check.json. Changes no bets. Exits 0: problems are listed."""
import glob, json, os, sqlite3, subprocess, sys, time; sys.path.insert(0, "engine")
import pandas as pd
DB = "engine/out/prop_lab.db"; R = []; TODAY = pd.Timestamp.now(tz="America/New_York").tz_localize(None); c = sqlite3.connect(DB); q = lambda s: pd.read_sql(s, c)
def check(area, name):
    def w(f):
        try: ok, msg, ex = (*f(), [])[:3]
        except Exception as e: ok, msg, ex = False, f"the check itself failed: {e!r}"[:200], []
        R.append(dict(area=area, name=name, ok=None if ok is None else bool(ok), msg=msg, ex=[str(x)[:220] for x in ex][:12])); return f
    return w
def commit_age(p): t = os.popen(f'git log -1 --format=%ct -- "{p}"').read().strip(); return (time.time() - int(t)) / 3600 if t else 1e6
@check("Bets", "Every bet has its own number")
def _(): d = q("select id, count(*) n from bets group by id having n > 1"); return d.empty, f"{len(q('select 1 from bets')):,} bets, {len(d)} numbers used twice", d.id.tolist()
@check("Bets", "Past results match the box scores")
def _():
    import regrade; ok, part, bad, _ = regrade.run(DB); N = q("select row, notes from bets").set_index("row").notes.astype(str); known = [b for b in bad if "refund" in N[b["row"]].lower()]; bad = [b for b in bad if b not in known]
    return not bad, f"{ok} checked and right, {len(bad)} wrong, {len(known)} differ because DraftKings refunded them, {part} can't be fully checked from stored stats", [f"#{b['id']} {b['date']}: logged {b['logged']}, box says {b['box']} ({b['legs']})" for b in bad]
@check("Bets", "Money adds up on each settled bet")
def _():
    b = q("select id, date, type, outcome, stake_n s, profit_n p, notes from bets where real = 1 and profit_n is not null and type not like '%leg' and result not like '%(%'"); cash = b.type.astype(str).str.contains("bonus|free|no_sweat|hedge|moonshot", case=False) | b.notes.astype(str).str.contains("cash ?out|cashed|no.?sweat|bonus|betr bucks", case=False)
    bad = b[((b.outcome == "loss") & ((b.p + b.s).abs() > .011) & ~cash) | ((b.outcome == "win") & (b.p <= 0)) | ((b.outcome == "push") & (b.p.abs() > .011) & ~cash)]; return bad.empty, f"{len(b)} real settled bets, {len(bad)} where the profit doesn't fit the result", [f"#{r.id} {r.date} {r.type} {r.outcome}: stake {r.s}, profit {r.p}" for r in bad.itertuples()]
@check("Bets", "Nothing left unsettled")
def _(): d = q("select id, date, selection from bets where real = 1 and (result is null or result = '')"); o = d[pd.to_datetime(d.date) < TODAY.normalize() - pd.Timedelta(days=1)]; return o.empty, f"{len(d)} open real bets, {len(o)} from before yesterday", [f"#{r.id} {r.date} {r.selection}" for r in o.itertuples()]
@check("Stats", "Player points add up to the final score")
def _():
    out, n = [], 0
    for sp in ("nba", "ncaab"):
        d = q(f"select g.date, g.home, g.away, g.home_pts, g.away_pts, sum(case when b.team = g.home then b.pts end) h, sum(case when b.team = g.away then b.pts end) a from games g join box_{sp} b on b.game = g.game where g.sport = '{sp}' and g.game not like '%old%' and g.home_pts > 0 group by g.game"); d = d[d.h.notna() & d.a.notna()]; bad = d[(d.h != d.home_pts) | (d.a != d.away_pts)]; n += len(d); out += [(sp, r.date, f"{r.away}@{r.home} {r.away_pts:.0f}-{r.home_pts:.0f}, players {r.a:.0f}-{r.h:.0f}") for r in bad.itertuples()]
    return len(out) <= n * .01, f"{n:,} games checked, {len(out)} don't add up", out
@check("Stats", "No box score line counted twice")
def _():
    n = {s: int(q(f"select count(*) n from (select 1 from box_{s} group by game, player, team having count(*) > 1)").n[0]) for s in ("nba", "nfl", "nhl", "ncaab", "ncaaf")}; return sum(n.values()) == 0, f"{sum(n.values())} repeats", [f"{a}: {b}" for a, b in n.items() if b]
@check("Prices", "Prop board makes sense")
def _():
    J = json.load(open("data/app/board.json")); rows = J.get("rows") or J.get("props") or []; f = [r.get("f") if r.get("f") is not None else r.get("fair") for r in rows]; f = [x for x in f if x is not None]; bad = [x for x in f if not .02 < x < .98]; return bool(rows) and not bad, f"{len(rows):,} props on the board, {len(f):,} with a fair chance, {len(bad)} impossible values"
@check("Feeds", "Prices and stats are fresh")
def _():
    L = [("prop board", "data/app/board.json", 20), ("NBA box scores", "engine/data/players_2026-27.csv", 40), ("NHL stats", "data/app/stats_nhl.json", 40), ("NBA stat file", "data/app/stats_nba.json", 40), ("NFL stat file", "data/app/stats_nfl.json", 40), ("college hoops stat file", "data/app/stats_ncaab.json", 40), ("Bitcoin data", "data/predictions", 48), ("bet log", "Record/bets.csv", 40)]; A = [(n, commit_age(p), m) for n, p, m in L]; late = [f"{n}: {a:.0f} hours old (limit {m})" for n, a, m in A if a > m]; return not late, f"{len(A) - len(late)} of {len(A)} up to date", late
@check("Feeds", "Cloud jobs are passing")
def _():
    S = json.load(open("status/actions.json")); late = []
    for n, v in S.items():
        if isinstance(v, dict) and v.get("last_error") and str(v.get("last_error_at", "")) > str(v.get("last_ok", "")): late.append(f"{n}: {v['last_error']}")
    return not late, f"{len(S)} jobs reporting, {len(late)} failing", late
@check("Database", "Nothing left out")
def _(): d = q("select path from files where table_name = '' and path not like '%fixture%'"); return d.empty, f"{len(q('select 1 from files')):,} files, {len(d)} not stored", d.path.tolist()
@check("Database", "Row counts match the originals")
def _():
    out = [f"{t}: {a} stored, {b} in the file" for t, f in (("bets", "Record/bets.csv"), ("clv", "Record/CLV.csv"), ("model_nba", "data/shadow/nba_graded.csv"), ("model_nfl", "data/shadow/nfl_graded.csv"), ("game_lines", "data/shadow/game_lines_graded.csv"), ("mechanism", "Record/mechanism_tracker.csv")) if (a := int(q(f"select count(*) n from {t}").n[0])) != (b := len(pd.read_csv(f, low_memory=False)))]; k = c.execute("pragma integrity_check").fetchone()[0]; return not out and k == "ok", "All counts match and the file is healthy" if not out and k == "ok" else f"{len(out)} tables differ", out
@check("Models", "Promo rules calculator passes its own tests")
def _(): p = subprocess.run([sys.executable, "engine/promo_check.py", "--selftest"], capture_output=True, text=True); return p.returncode == 0, (p.stdout.strip().splitlines() or ["no output"])[-1][:140], p.stderr.splitlines()[-2:]
@check("Models", "Fair chances come true")
def _():
    J = json.load(open("data/app/train.json")); out, bad = [], []
    for m in J["models"]:
        for z in m.get("calib", []):
            se = (z["said"] * (1 - z["said"]) / z["n"]) ** .5 * (1 if "NBA" in m["title"] else 6)   # Bitcoin checks on one day all share one price path, so far fewer are independent
            if abs(z["said"] - z["hit"]) > max(.03, 3 * se): bad.append(f"{m['title']}: said {z['said']:.0%}, happened {z['hit']:.0%} ({z['n']:,})")
        out.append(f"{sum(z['n'] for z in m.get('calib', [])):,} {m['title'].split(':')[0]} checks")
    return not bad, ", ".join(out) + f", {len(bad)} ranges clearly off", bad
@check("Models", "Current models beat retrained ones")
def _(): J = json.load(open("data/app/train.json")); d = (time.time() - J["at"]) / 86400; return not J["switch"] and d < 10 and not any(m.get("error") for m in J["models"]), f"Tested {d:.0f} days ago; {len(J['switch'])} retrained versions did better", J["switch"] + [m["error"] for m in J["models"] if m.get("error")]
@check("Saving", "What you save in the app is backed up")
def _(): E = json.load(open("data/app/app_export.json")); h = (time.time() - E["at"]) / 3600; return h < 20, f"Last copied {h:.0f} hours ago: " + ", ".join(f"{len(v)} {n}" for k, n in (("bets", "bets"), ("track", "tracked picks"), ("promos", "promos")) for v in [E["docs"].get(k, {})])
@check("Saving", "No history has gone missing")
def _():   # row counts against the copy from a week ago: records only grow
    sha = os.popen("git rev-list -1 --before='7 days ago' HEAD").read().strip(); bad, n = [], 0
    for f in ("Record/bets.csv", "Record/predictions.csv", "Record/promo_legs.csv", "engine/data/players_2026-27.csv"):
        a = subprocess.run(["git", "show", f"{sha}:{f}"], capture_output=True).stdout.count(b"\n"); b = open(f, "rb").read().count(b"\n"); n += 1
        if b < a: bad.append(f"{f}: {a} lines a week ago, {b} now")
    p = int(os.popen(f"git ls-tree -r --name-only {sha} data/picks | wc -l").read() or 0); q = len(glob.glob("data/picks/*.csv.gz")); bad += [f"pick days: {p} a week ago, {q} now"] if q < p else []; return not bad, f"{n} record files and {q} days of picks checked against last week, {len(bad)} shrank", bad
@check("Models", "New ideas can only get in by winning")
def _(): p = subprocess.run([sys.executable, "-W", "ignore", "engine/lab_selftest.py"], capture_output=True, text=True); return p.returncode == 0, p.stdout.strip()[-160:] or "no output", p.stderr.splitlines()[-2:]
@check("Models", "The lab ran, and what's switched on is safe")
def _():
    J = json.load(open("data/app/lab.json")); L = json.load(open("data/live_model.json")); S = json.load(open("data/lab_state.json")); d = (time.time() - J["at"]) / 86400; bad = [k for k, v in L.items() if S.get(k, {}).get(v["name"], {}).get("stage") != "live"]
    F = json.load(open("data/over_fix.json"))["fix"]; big = [k for k, v in F.items() if abs(v) > .0151]; return d < 2 and not bad and not big, f"Ran {d:.0f} days ago, {sum(len(m['rows']) for m in J['markets'])} ideas tested, {len(L)} switched on", bad + big
def main():
    bad = [r for r in R if r["ok"] is False]; json.dump(dict(at=int(time.time()), checks=R), open("data/app/check.json", "w"), separators=(",", ":"), default=str)
    O = ["---\ndescription: Daily automatic test of the whole system: bets, stats, prices, feeds, database, models.\n---\n# Systems check\n", f"`python engine/system_check.py`, {TODAY:%Y-%m-%d %H:%M} ET. **{len(R) - len(bad)} of {len(R)} passed.**\n", "| area | test | result | detail |\n|---|---|---|---|", *[f"| {r['area']} | {r['name']} | {'pass' if r['ok'] else '**PROBLEM**'} | {r['msg'].replace('|', '/')} |" for r in R], ""]
    for r in R:
        if r["ex"]: O.append(f"## {r['name']}\n\n" + "\n".join(f"- {x}" for x in r["ex"]) + "\n")
    open("Record/Systems Check.md", "w").write("\n".join(O)); print("\n".join(O))
if __name__ == "__main__": main()
