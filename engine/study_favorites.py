"""Where are we most accurate? Calibration of OUR fair price vs DK price buckets, NBA, from the raw odds archive.

    python engine/study_favorites.py [--out "Record/Favorites Study.md"]

For every date in data/odds/nba/: last pre-tip snapshot per (book, player, market, line).
  main lines : each DK side is one row; fair = weighted no-vig of the OTHER books posting that exact line two-way (>=2 books;
               pinnacle 2, fanduel 1.5). Same method as engine/fair.py exact-line pricing.
  alt lines  : DK alternate OVER (one-way ladders); fair = median of >=2 other books' alt over at that exact line / 1.07
               (fair.py ALT_VIG).
Graded with data/box/nba (players with min > 0 only; DNPs are voids). Buckets by DK American price.
Reports: n, DK implied (with vig), our fair, actual hit rate, hit - fair, ROI at DK price, and the same for
"value picks" (our fair beats DK implied by >= 2 pts) - the bets we would actually make.
"""
import argparse, glob, os, re, unicodedata
import numpy as np, pandas as pd

STAT = {"player_points": "pts", "player_rebounds": "reb", "player_assists": "ast", "player_threes": "fg3m"}
W = {"pinnacle": 2.0, "fanduel": 1.5}
BUCKETS = [(100, -110), (-110, -120), (-120, -135), (-135, -150), (-150, -175), (-175, -200), (-200, -250), (-250, -300), (-300, -400), (-400, -600)]

def norm(n): return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", str(n)).encode("ascii", "ignore").decode().lower())
def ik(n):
    w = [x for x in str(n).replace(".", " ").split() if x.lower() not in ("jr", "sr", "ii", "iii", "iv")]
    return (w[0][0] + norm(w[-1])).lower() if len(w) >= 2 else norm(n)
def imp(o): o = np.asarray(o, float); return np.where(o > 0, 100 / (o + 100), -o / (-o + 100))
def dec(o): o = np.asarray(o, float); return np.where(o > 0, 1 + o / 100, 1 + 100 / -o)

def day(date):
    fs = [f for f in glob.glob(f"data/odds/nba/{date}/*.csv") if not os.path.basename(f).startswith("games")]
    if not fs or not os.path.exists(f"data/box/nba/{date}.csv"): return None
    o = pd.concat([pd.read_csv(f, low_memory=False, usecols=lambda c: c in {"snap_et", "start_et", "book", "market", "player", "line", "over", "under"}) for f in fs])
    o = o[o.snap_et < o.start_et]
    o = o.sort_values("snap_et").drop_duplicates(["book", "player", "market", "line"], keep="last")
    o["base"] = o.market.str.replace("_alternate", "", regex=False); o = o[o.base.isin(STAT)]
    bx = pd.concat([pd.read_csv(f) for f in glob.glob(f"data/box/nba/{date}*.csv") if not f.endswith("_gaps.csv")])
    bx["min"] = pd.to_numeric(bx["min"], errors="coerce"); bx = bx[bx["min"] > 0].drop_duplicates("player", keep="last")
    bx["k"] = bx.player.map(ik); bx = bx.drop_duplicates("k", keep=False).set_index("k")
    o["k"] = o.player.map(ik); o = o[o.k.isin(bx.index)]
    o["actual"] = [bx.at[k, STAT[m]] for k, m in zip(o.k, o.base)]
    rows = []
    main = o[~o.market.str.endswith("_alternate") & o.over.notna() & o.under.notna()].copy()
    main["fo"] = imp(main.over) / (imp(main.over) + imp(main.under)); main["w"] = main.book.map(W).fillna(1.0)
    oth = main[~main.book.isin(["draftkings", "pick6"])]
    g = oth.groupby(["player", "base", "line"]).apply(lambda x: pd.Series({"fair_o": np.average(x.fo, weights=x.w), "nb": len(x)}), include_groups=False)
    g = g[g.nb >= 2]
    dk = main[main.book == "draftkings"].merge(g, left_on=["player", "base", "line"], right_index=True)
    for side, px, fair, hit in (("over", dk.over, dk.fair_o, dk.actual > dk.line), ("under", dk.under, 1 - dk.fair_o, dk.actual < dk.line)):
        rows.append(pd.DataFrame(dict(date=date, kind="main", player=dk.player, market=dk.base, line=dk.line, side=side, price=px.values, fair=fair.values, nb=dk.nb, hit=hit.astype(int).values)))
    alt = o[o.market.str.endswith("_alternate") & o.over.notna()].copy(); alt["io"] = imp(alt.over)
    ao = alt[~alt.book.isin(["draftkings", "pick6"])].groupby(["player", "base", "line"]).io.agg(["median", "count"])
    ao = ao[ao["count"] >= 2]
    ad = alt[alt.book == "draftkings"].merge(ao, left_on=["player", "base", "line"], right_index=True)
    rows.append(pd.DataFrame(dict(date=date, kind="alt", player=ad.player, market=ad.base, line=ad.line, side="over", price=ad.over.values,
                                  fair=(ad["median"] / 1.07).clip(upper=0.99).values, nb=ad["count"], hit=(ad.actual > ad.line).astype(int).values)))
    return pd.concat(rows)

def table(d, title):
    out = [f"\n### {title}\n", "| DK price | n | DK implied | our fair | actual hit | hit vs fair | ROI at DK price | 95% ± |", "|---|---|---|---|---|---|---|---|"]
    for hi, lo in BUCKETS:
        x = d[(d.price <= hi) & (d.price > lo)] if hi != 100 else d[(d.price >= -110) & (d.price <= 120) & (d.price > -110) | (d.price == 100) | ((d.price > 100) & (d.price <= 120))]
        if hi == 100: x = d[(d.price > -110) & (d.price <= 120)]
        if len(x) < 40: continue
        h = x.hit.mean(); se = 1.96 * np.sqrt(h * (1 - h) / len(x))
        out.append(f"| {hi:+d} to {lo:+d} | {len(x):,} | {imp(x.price).mean():.3f} | {x.fair.mean():.3f} | **{h:.3f}** | {100*(h-x.fair.mean()):+.1f} pts | {100*(x.hit*dec(x.price)-1).mean():+.1f}% | {100*se:.1f} |")
    return "\n".join(out)

def main():
    a = argparse.ArgumentParser(); a.add_argument("--out", default="Record/Favorites Study.md"); o = a.parse_args()
    dates = sorted(os.path.basename(p) for p in glob.glob("data/odds/nba/2026-*"))
    D = []
    for dt in dates:
        try:
            r = day(dt)
            if r is not None and len(r): D.append(r)
        except Exception as e: print(dt, "skip:", e)
    D = pd.concat(D); D.to_csv("data/shadow/favorites_study.csv", index=False)
    D["edge"] = D.fair - imp(D.price)
    md = [f"# Favorites study (NBA props, DK prices vs our fair)\n", f"{len(D):,} graded DK prop sides, {D.date.nunique()} dates ({D.date.min()} to {D.date.max()}). Built by engine/study_favorites.py.",
          "hit vs fair = are we accurate (0 = perfectly calibrated). ROI = what betting every one at DK's price returned."]
    md.append(table(D, "All DK sides (main + alt), by DK price"))
    md.append(table(D[D.kind == "main"], "Main lines only"))
    md.append(table(D[D.kind == "alt"], "Alt ladder overs only"))
    md.append(table(D[D.edge >= 0.02], "VALUE PICKS ONLY: our fair beats DK's implied by 2+ pts (the bets we would make)"))
    for s in ["over", "under"]: md.append(table(D[(D.kind == "main") & (D.side == s)], f"Main lines, {s.upper()} only"))
    for m in STAT: md.append(table(D[D.market == m], f"{STAT[m]} only"))
    open(o.out, "w").write("\n".join(md) + "\n"); print("\n".join(md))

if __name__ == "__main__": main()
