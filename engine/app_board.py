"""Everything the Prop desk app shows, in one small file. Runs after every odds pull (odds.yml).
    python engine/app_board.py [--at ISO]  -> data/app/board.json
One row per DraftKings main-line prop in a game that hasn't started: DK's prices, every other book at that exact line, and the fair chance of the over.
fair = no-vig average of the OTHER books (Pinnacle x2, FanDuel x1.5), blended 70/30 with DK's own no-vig price, minus the over haircut from engine/fair.py. Needs 2+ other books, else null."""
import glob, json, os, sys
import numpy as np, pandas as pd
W = {"pinnacle": 2.0, "fanduel": 1.5}; SKIP = {"pick6", "betr", "prizepicks", "underdog"}; HAIR = .015; OWN = .3   # DK's own no-vig price gets 30%: fitted on 22,420 graded NBA props 12/30 (0.76 others, 0.36 DK)
imp = lambda o: -o / (-o + 100) if o < 0 else 100 / (o + 100)
def main():
    now = pd.Timestamp(sys.argv[sys.argv.index("--at") + 1]) if "--at" in sys.argv else pd.Timestamp.now(tz="UTC"); now = now.tz_convert("UTC"); rows = []; seen = {}
    for sp in sorted(os.listdir("data/odds")):
        fr = []
        for day in sorted(os.listdir(f"data/odds/{sp}"))[-3:]:
            for f in glob.glob(f"data/odds/{sp}/{day}/*.csv"):
                if os.path.basename(f).startswith("games"): continue
                try: d = pd.read_csv(f, low_memory=False)
                except Exception: continue
                if {"player", "over", "under", "book", "line", "market"} <= set(d.columns): fr.append(d)
        if not fr: continue
        o = pd.concat(fr, ignore_index=True); o = o[~o.market.astype(str).str.contains("alternate")]
        for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
        o = o.dropna(subset=["player", "line", "over", "under"]); o["t"] = pd.to_datetime(o.start_et, utc=True); o["s"] = pd.to_datetime(o.snap_et, utc=True)
        o = o[(o.t > now) & (o.s <= now) & (now - o.s < pd.Timedelta("30h")) & ~o.book.isin(SKIP)]
        for (g, m), x in o.groupby(["game", "market"]):
            x = x[x.s == x.s.max()].drop_duplicates(["player", "book", "line"])
            for (p, l), y in x.groupby(["player", "line"]):
                dk = y[y.book == "draftkings"]
                if dk.empty: continue
                z = y[y.book != "draftkings"]; q = [(b, a, u, imp(a) / (imp(a) + imp(u))) for b, a, u in zip(z.book, z.over, z.under) if 1 <= imp(a) + imp(u) <= 1.15]
                w = [W.get(b, 1) for b, *_ in q]; a, u = float(dk.over.iloc[0]), float(dk.under.iloc[0]); own = imp(a) / (imp(a) + imp(u))
                f = (1 - OWN) * float(np.average([r[3] for r in q], weights=w)) + OWN * own - HAIR if len(q) >= 2 else None
                rows.append(dict(s=sp, g=g, t=int(y.t.iloc[0].timestamp()), at=int(y.s.iloc[0].timestamp()), p=p, m=m, l=float(l), o=int(dk.over.iloc[0]), u=int(dk.under.iloc[0]), f=None if f is None else round(f, 4), n=len(q), b=[[b, int(a), int(u)] for b, a, u, _ in q]))
                seen[sp] = max(seen.get(sp, 0), rows[-1]["at"])
    os.makedirs("data/app", exist_ok=True); json.dump(dict(built=int(now.timestamp()), pulled=seen, rows=rows), open("data/app/board.json", "w"), separators=(",", ":")); print(len(rows), "props", seen, sum(r["f"] is not None for r in rows), "with a fair price")
if __name__ == "__main__": main()
