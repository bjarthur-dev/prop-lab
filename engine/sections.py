"""Keeps the DraftKings/ hub current. Runs every morning in results.yml and after any logging.

    python engine/sections.py
Writes DraftKings/<Sportsbook|Pick6|Predictions>/Record.md (real money only, from the logs) and DraftKings/File Map.md
(every note, tool and dataset in the vault, tagged by section, so nothing gets lost when a chat ends).
Never moves, renames or deletes a file.
"""
import ast, glob, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger

HUB = "DraftKings"; NEW = "2026-12-10"      # current rules (small stakes, boost-only) start about here

def ci(x, n=5000):
    """90% range for ROI, resampling whole DAYS (slips on one night share legs, so they are not independent)."""
    g = x.groupby("date")[["stake", "profit"]].sum().values
    if len(g) < 5 or (g[:, 0] > 0).sum() < 5: return "too few days"
    r = np.random.default_rng(0); i = r.integers(0, len(g), (n, len(g))); s = g[i].sum(1); q = np.percentile(s[:, 1] / s[:, 0], [5, 95])
    return f"{q[0]:+.0%} to {q[1]:+.0%}"

def table(x, col, title):
    L = [f"## {title}", "", "| | bets | won | staked | profit | ROI | profit without best win | ROI 90% range (by day) |", "|---|---:|---:|---:|---:|---:|---:|---|"]
    rows = sorted(x.groupby(col), key=lambda t: -t[1].profit.sum()) if col != "month" else list(x.groupby(col))
    for k, g in rows + ([("**Total**", x)] if col != "month" else []):
        L.append(f"| {k} | {len(g)} | {int((g.profit > 0).sum())} | ${g.stake.sum():.2f} | ${g.profit.sum():+.2f} | {f'{g.profit.sum()/g.stake.sum():+.0%}' if g.stake.sum() else 'n/a'} | ${g.profit.sum()-max(g.profit.max(),0):+.2f} | {ci(g)} |")
    return L + [""]

def record(b, sec):
    x = b[b.section == sec].copy(); x["month"] = x.date.astype(str).str[:7]; now = x[x.date >= NEW]
    L = [f"# {sec} record (real money)", "", f"Built by `engine/sections.py` from Record/bets.csv. {len(x)} settled bets through {x.date.max()}. Do not edit by hand.", ""]
    L += table(now, "kind", f"Current rules ({NEW} on)") if len(now) else []
    L += table(x, "kind", "All time") + table(x, "month", "By month")
    c = now[now.model_prob.notna() & now.result.isin(["win", "loss"])]
    if len(c): L += ["## Do our stated chances hold up? (current rules)", "", f"- {len(c)} bets with a stated chance: expected {c.model_prob.sum():.1f} wins, got {(c.profit > 0).sum()}.",
                     "- Slips that share a player win or lose together, so one good or bad night moves this a lot.", ""]
    op = ledger.load_real(settled=False); op = op[(op.section == sec) & op.result.isna()]
    L += ["## Open now", ""] + ([f"- #{r.id} {r.date} {r.type}: ${r.stake:.2f} at {r.odds} | {r.selection}" for r in op.itertuples()] or ["- none"])
    open(f"{HUB}/{sec}/Record.md", "w").write("\n".join(L) + "\n")

def predictions():
    P = "Record/predictions.csv"; L = ["# Predictions record (separate wallet)", "", "Built by `engine/sections.py` from Record/predictions.csv.", ""]
    d = pd.read_csv(P) if os.path.exists(P) else pd.DataFrame()
    if len(d):
        d["profit"] = pd.to_numeric(d.profit, errors="coerce"); s = d[d.profit.notna()]
        L += [f"- Trades logged: {len(d)}, settled {len(s)}, staked ${s.stake.sum():.2f}, profit ${s.profit.sum():+.2f}."]
    else: L += ["- No trades logged with us yet, so there is no track record here. Anything DK shows from before is not in our data."]
    a = pd.read_csv("Record/predictions_anchors.csv"); L += [f"- Last confirmed wallet: ${a.balance.iloc[-1]:.2f} ({a.at_et.iloc[-1]})."]
    if os.path.exists("data/predictions/quotes.csv"):
        q = pd.read_csv("data/predictions/quotes.csv"); L += [f"- Quotes saved: {len(q)}, average DK cut {q['sum'].mean()-100:.1f} points."]
    open(f"{HUB}/Predictions/Record.md", "w").write("\n".join(L) + "\n")

TAGS = [("Pick6", ["pick6", "gimme"]), ("Predictions", ["predictions"]),
        ("Sportsbook", ["boost", "parlay", "sgp", "price_slate", "combo", "corr", "live_leaders", "moonshot", "game_scan", "game_grade", "alt_scan", "edge", "favorites", "cbb", "rec_combo", "tonight", "nfl/slate"])]
def tag(p):
    l = p.lower()
    for t, ks in TAGS:
        if any(k in l for k in ks): return t
    return "Shared"
def about(p):
    try:
        if p.endswith(".py"): return ((ast.get_docstring(ast.parse(open(p).read())) or "").strip().split("\n") or [""])[0]
        t = open(p, errors="ignore").read(6000).split("\n")
        for l in t:
            if l.startswith("description:"): return l[12:].strip()
        return next((l.lstrip("# ").strip() for l in t if l.startswith("#")), "")
    except Exception: return ""
def filemap():
    pats = ["Home.md", "System/*.md", "Record/*.md", "Record/*.csv", "Record/Shadow/*.md", "Record/Tracker/*.md", "Markets/*.md", "engine/*.py", "engine/*/*.py", "Tests/*/*.md"]
    fs = sorted({f for p in pats for f in glob.glob(p) if "/tests/" not in f}); dated = [f for f in fs if os.path.basename(f)[:3] == "202"]
    fs = [f for f in fs if f not in dated]
    L = ["# File map", "", "Every note and tool in the vault, by section. Built by `engine/sections.py` every morning. Nothing here was moved or deleted.", ""]
    for s in ["Sportsbook", "Pick6", "Predictions", "Shared"]:
        L += [f"## {s}", "", "| file | what it is |", "|---|---|"] + [f"| `{f}` | {about(f).replace('|', '/')[:150]} |" for f in fs if tag(f) == s] + [""]
    L += ["## Dated notes and data (kept in full)", "", "| where | files |", "|---|---:|"]
    for n, p in [("Slates/ (every card, promo night and price sheet)", "Slates/*"), ("Record/ daily reviews", "Record/202*Review.md"), ("Inbox/Claude/ (daily boards, scout notes)", "Inbox/Claude/*"),
                 ("Tests/ (chat consistency tests, review panel)", "Tests/*/*"), ("data/odds/ (every odds snapshot)", "data/odds/*/*/*"), ("data/box/ (official box scores)", "data/box/*/*"),
                 ("data/shadow/ (graded study data)", "data/shadow/**/*"), ("data/injuries/ (official reports)", "data/injuries/**/*"), ("data/pick6_mults/ + data/pick6_promos/ (Pick6 boards)", "data/pick6_[mp]*/*"), ("data/predictions/ (quotes)", "data/predictions/*")]:
        L.append(f"| {n} | {len([f for f in glob.glob(p, recursive=True) if os.path.isfile(f)]):,} |")
    open(f"{HUB}/File Map.md", "w").write("\n".join(L) + "\n"); return len(fs)

if __name__ == "__main__":
    b = ledger.load_real()
    for s in ["Sportsbook", "Pick6"]: os.makedirs(f"{HUB}/{s}", exist_ok=True); record(b, s)
    os.makedirs(f"{HUB}/Predictions", exist_ok=True); predictions(); n = filemap(); print(f"sections updated; {n} files mapped")
