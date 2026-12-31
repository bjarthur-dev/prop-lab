"""Everything the Prop desk app shows, in one small file. Runs after every odds pull (odds.yml).
    python engine/app_board.py [--at ISO]  -> data/app/board.json
One row per DraftKings main-line prop in a game that hasn't started: DK's prices, every other book at that exact line, and the fair chance of the over.
fair = no-vig average of the OTHER books (Pinnacle x2, FanDuel x1.5), blended 70/30 with DK's own no-vig price, minus the over haircut from engine/fair.py. Needs 2+ other books, else null."""
import glob, json, os, sys
from statistics import NormalDist, median
import numpy as np, pandas as pd
W = {"pinnacle": 2.0, "fanduel": 1.5}; SKIP = {"pick6", "betr", "prizepicks", "underdog"}; HAIR = .015; OWN = .3   # DK's own no-vig price gets 30%: fitted on 22,420 graded NBA props 12/30 (0.76 others, 0.36 DK)
PHI = {"player_reception_yds": 26, "player_rush_yds": 23, "player_pass_yds": 20}; ND = NormalDist()   # variance / mean, engine/study_live_nfl.py
def mean_at(l, p, phi):   # full-game mean that makes P(over l) = p
    m = max(l, 1.0)
    for _ in range(30): m = max(.5, l + ND.inv_cdf(min(.97, max(.03, p))) * (phi * m) ** .5)
    return m
imp = lambda o: -o / (-o + 100) if o < 0 else 100 / (o + 100)
def main():
    now = pd.Timestamp(sys.argv[sys.argv.index("--at") + 1]) if "--at" in sys.argv else pd.Timestamp.now(tz="UTC"); now = now.tz_convert("UTC"); rows = []; seen = {}; lv = []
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
        o = o[(o.t > now - pd.Timedelta("10h")) & (o.s <= now) & (now - o.s < pd.Timedelta("36h")) & ~o.book.isin(SKIP)]
        L = o[(o.s > o.t) & (now - o.s < pd.Timedelta("4h"))]; o = o[o.s <= o.t]   # L = live prices of games in progress
        for (g, m), x in L.groupby(["game", "market"]):
            x = x[x.s == x.s.max()].drop_duplicates(["player", "book", "line"])
            for (p, l), y in x.groupby(["player", "line"]):
                dk = y[y.book == "draftkings"]
                if dk.empty: continue
                q = [(imp(a) / (imp(a) + imp(u)), W.get(b, 1)) for b, a, u in zip(y.book, y.over, y.under) if b not in ("draftkings", "pinnacle") and 1 <= imp(a) + imp(u) <= 1.2]
                lv.append(dict(s=sp, p=p, m=m, l=float(l), o=int(dk.over.iloc[0]), u=int(dk.under.iloc[0]), at=int(y.s.iloc[0].timestamp()), f=round(float(np.average([a for a, _ in q], weights=[b for _, b in q])), 4) if len(q) >= 2 else None, n=len(q)))
        for (g, m), x in o.groupby(["game", "market"]):
            x = x[x.s == x.s.max()].drop_duplicates(["player", "book", "line"])
            for (p, l), y in x.groupby(["player", "line"]):
                dk = y[y.book == "draftkings"]
                if dk.empty: continue
                z = y[y.book != "draftkings"]; q = [(b, a, u, imp(a) / (imp(a) + imp(u))) for b, a, u in zip(z.book, z.over, z.under) if 1 <= imp(a) + imp(u) <= 1.15]
                w = [W.get(b, 1) for b, *_ in q]; a, u = float(dk.over.iloc[0]), float(dk.under.iloc[0]); own = imp(a) / (imp(a) + imp(u))
                f = (1 - OWN) * float(np.average([r[3] for r in q], weights=w)) + OWN * own - HAIR if len(q) >= 2 else None
                e = None
                if f is None:   # books hang different yardage lines: move each one to DK's line. A rough chance for the Live page only, never for value
                    e = own - HAIR / 2; h = z[z.player == p] if m not in PHI else x[(x.player == p) & (x.book != "draftkings")]
                    if m in PHI and len(h) >= 2: mu = median(mean_at(c, imp(a1) / (imp(a1) + imp(u1)), PHI[m]) for c, a1, u1 in zip(h.line, h.over, h.under)); e = .7 * ND.cdf((mu - l) / (PHI[m] * mu) ** .5) + .3 * own
                rows.append(dict(s=sp, g=g, t=int(y.t.iloc[0].timestamp()), at=int(y.s.iloc[0].timestamp()), p=p, m=m, l=float(l), o=int(dk.over.iloc[0]), u=int(dk.under.iloc[0]), f=None if f is None else round(f, 4), n=len(q), **({} if e is None else dict(e=round(float(e), 4))), b=[[b, int(a), int(u)] for b, a, u, _ in q] if y.t.iloc[0] > now else []))
                if y.t.iloc[0] > now: seen[sp] = max(seen.get(sp, 0), rows[-1]["at"])
    os.makedirs("data/app", exist_ok=True); json.dump(dict(built=int(now.timestamp()), pulled=seen, rows=rows, live=lv), open("data/app/board.json", "w"), separators=(",", ":")); print(len(rows), "props", seen, sum(r["f"] is not None for r in rows), "with a fair price")
if __name__ == "__main__": main()
