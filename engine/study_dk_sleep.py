"""Where is DraftKings asleep, and do our strict rules throw good props away? NBA main-line props, every DK side we ever snapshotted.
    python engine/study_dk_sleep.py  -> Record/DK Sleeping Study.md + data/dk_sleep.json (weights the app reads)
fair = no-vig price of the OTHER books at DK's exact line, same snapshot (Pinnacle x2, FanDuel x1.5, DK and Pick6 excluded).
One row per player-market-side-day at the first pre-game snapshot of the day (early) and the last one (late). Ranges are day-clustered bootstraps."""
import glob, os, re, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, "engine")
from market_backtest import STAT, norm, imp, dec
W = {"pinnacle": 2.0, "fanduel": 1.5}
def load():
    fr = []
    for f in glob.glob("data/odds/nba/*/*.csv"):
        b = os.path.basename(f)
        if b.startswith("games") or "alt" in b or " " in b: continue
        try: d = pd.read_csv(f, low_memory=False)
        except Exception: continue
        if not {"player", "over", "under", "book"} <= set(d.columns): continue
        d["date"] = f.split("/")[-2]; fr.append(d[["date", "snap_et", "start_et", "game", "book", "market", "player", "line", "over", "under"]])
    o = pd.concat(fr, ignore_index=True); o = o[o.market.isin(STAT)]
    for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
    o = o.dropna(subset=["line", "over", "under"]); s = pd.to_datetime(o.snap_et, utc=True); g = pd.to_datetime(o.start_et, utc=True)
    o["mins"] = (g - s).dt.total_seconds() / 60; o = o[(o.mins > 0) & (g.dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d") == o.date)]
    o = o[~o.book.isin(["pick6", "betr", "prizepicks", "underdog"])].drop_duplicates(["date", "snap_et", "player", "market", "book", "line"])
    io, iu = imp(o.over), imp(o.under); o["p"] = io / (io + iu); o["vig"] = io + iu; return o[o.vig.between(1.0, 1.15)]
def build():
    o = load(); o["w"] = o.book.map(W).fillna(1.0); key = ["date", "snap_et", "player", "market", "line"]; x = o[o.book != "draftkings"]
    g = x.assign(wp=x.w * x.p, wo=x.w).groupby(key).agg(wp=("wp", "sum"), wo=("wo", "sum"), nb=("book", "nunique"), pin=("book", lambda s: "pinnacle" in set(s)), fd=("book", lambda s: "fanduel" in set(s)), sd=("p", "std")).reset_index(); g["fo"] = g.wp / g.wo
    d = o[o.book == "draftkings"].merge(g, on=key); d = d.sort_values("snap_et"); k = ["date", "player", "market"]
    e = d.drop_duplicates(k, keep="first"); l = d.drop_duplicates(k + ["line"], keep="last")[k + ["line", "fo", "mins", "over", "under"]].rename(columns={"fo": "cfo", "mins": "cmins", "over": "cover", "under": "cunder"})
    e = e.merge(l, on=k + ["line"], how="left"); box = pd.read_csv("engine/data/players_2026-27.csv", low_memory=False); box = box[pd.to_numeric(box.MIN, errors="coerce").fillna(0) > 0].copy()
    box["PRA"] = box.PTS + box.REB + box.AST; box["PR"] = box.PTS + box.REB; box["PA"] = box.PTS + box.AST; box["RA"] = box.REB + box.AST; box["k"] = box.PLAYER_NAME.map(norm); box["date"] = box.GAME_DATE.astype(str).str[:10]; e["k"] = e.player.map(norm)
    m = e.merge(box[["k", "date", *set(STAT.values())]].drop_duplicates(["k", "date"]), on=["k", "date"]); m["actual"] = [r[STAT[r["market"]]] for r in m.to_dict("records")]; m = m[m.actual != m.line]; S = []
    for side in ("over", "under"):
        t = m.copy(); t["side"] = side; t["D"] = dec(t[side]); t["f"] = t.fo if side == "over" else 1 - t.fo; t["cf"] = t.cfo if side == "over" else 1 - t.cfo; t["win"] = ((t.actual > t.line) == (side == "over")).astype(int); t["cD"] = dec(t["c" + side]); S.append(t)
    s = pd.concat(S, ignore_index=True); s["ev"] = s.f * s.D - 1; s["roi"] = s.win * s.D - 1; s["moved"] = np.where(s.mins - s.cmins >= 60, s.cf * s.D - 1, np.nan); s["b30"] = np.where(s.win == 1, 1.3 * (s.D - 1), -1); return s
rng = np.random.default_rng(7)
def ci(t, c, B=1500):
    g = t.groupby("date")[c].agg(["sum", "count"]).to_numpy()
    if len(g) < 5: return "n/a"
    i = rng.integers(0, len(g), (B, len(g))); r = g[i, 0].sum(1) / np.maximum(g[i, 1].sum(1), 1); return f"{100*np.quantile(r,.05):+.0f} to {100*np.quantile(r,.95):+.0f}"
def row(nm, t):
    h = sorted(t.date.unique()); a = t[t.date < SPLIT].roi.mean(); b = t[t.date >= SPLIT].roi.mean(); mv = t.moved.dropna()
    return dict(group=nm, n=len(t), per_day=round(len(t) / DAYS, 1), fair=round(100 * t.f.mean(), 1), hit=round(100 * t.win.mean(), 1), said=f"{100*t.ev.mean():+.1f}%", close=f"{100*mv.mean():+.1f}% ({len(mv)})" if len(mv) else "", real=f"{100*t.roi.mean():+.1f}%", range90=ci(t, "roi"), first=f"{100*a:+.0f}%", second=f"{100*b:+.0f}%", boost30=f"{100*t.b30.mean():+.1f}%")
if __name__ == "__main__":
    s = build(); s.to_pickle("/tmp/s.pkl"); ds = sorted(s.date.unique()); DAYS = len(ds); SPLIT = ds[DAYS // 2]; T = []; q = s[s.nb >= 2]; tb = lambda name, L: T.append(f"\n### {name}\n\n" + pd.DataFrame([row(a, b) for a, b in L if len(b) >= 25]).to_markdown(index=False) + "\n")
    E = [(-1, -.06), (-.06, -.04), (-.04, -.02), (-.02, 0), (0, .02), (.02, .04), (.04, .5)]
    tb("By how good DK's price looks against the other books (first look of the day)", [(f"{100*a:+.0f}% to {100*b:+.0f}%", q[(q.ev > a) & (q.ev <= b)]) for a, b in E]); g = q[q.ev > 0]; n = q[q.ev > -.02]
    tb("DK at or above fair, by market", [(m[7:], g[g.market == m]) for m in STAT]); tb("DK at or above fair, by side", [(x, g[g.side == x]) for x in ("over", "under")]); tb("DK at or above fair, by hours before tip", [("over 8h", g[g.mins > 480]), ("4-8h", g[(g.mins > 240) & (g.mins <= 480)]), ("under 4h", g[g.mins <= 240])]); tb("DK at or above fair, by fair chance", [(f"{int(100*a)}-{int(100*b)}%", g[(g.f > a) & (g.f <= b)]) for a, b in ((.2, .4), (.4, .45), (.45, .5), (.5, .55), (.55, .75))])
    tb("What each strict rule keeps and throws away (DK at or above fair)", [x for nm, k in (("Pinnacle has the line", g.pin), ("4+ other books", g.nb >= 4), ("fair chance 50%+", g.f >= .5), ("price edge 2%+", g.ev >= .02), ("books agree (spread under 2 pts)", g.sd.fillna(9) < .02)) for x in ((nm + ": kept", g[k]), (nm + ": thrown away", g[~k]))])
    tb("Near-fair legs (-2% or better), same rules", [x for nm, k in (("Pinnacle has the line", n.pin), ("4+ other books", n.nb >= 4), ("fair chance 50%+", n.f >= .5)) for x in ((nm + ": kept", n[k]), (nm + ": thrown away", n[~k]))])
    b = q.assign(be=q.f * (1 + 1.3 * (q.D - 1)) - 1); top = lambda t, c, k=3: t.sort_values(c, ascending=False).groupby("date").head(k); tb("Best 3 legs a day for a 30% boost, by picking rule", [("any price, best boosted value", top(b, "be")), ("fair 45%+, best value", top(b[b.f >= .45], "be")), ("fair 50%+, best value", top(b[b.f >= .5], "be")), ("strict: Pinnacle, 4+ books, fair 50%+", top(b[(b.f >= .5) & b.pin & (b.nb >= 4)], "be")), ("strict but any chance", top(b[b.pin & (b.nb >= 4)], "be")), ("most likely to hit", top(b, "f")), ("3 at random", b.sample(frac=1, random_state=1).groupby("date").head(3))])
    out = f"# Where DraftKings is asleep\n\nNBA main-line props, {ds[0]} to {ds[-1]}, {DAYS} days, {len(q):,} DK sides. Built by `engine/study_dk_sleep.py`.\n\nsaid = edge at first look; close = the same bet valued at the last fair price before tip (count); real = actual return with no boost; range90 = 90% range; first / second = each half of the season; boost30 = actual return with a 30% profit boost.\n" + "".join(T); open("Record/DK Sleeping Study.md", "w").write(out); print(out)
