"""Independent quant audit of card_v1.md (12/26/2026 NBA). Does NOT import fair.py / pick6_promo_nba.py / parlay_builder.py.

Method:
 1. exact line two-way at 2+ consensus books -> multiplicative no-vig per book, weighted mean (pinnacle 2, fanduel 1.5, else 1)
 2. otherwise: (a) normal model through each consensus book's two-way main line, sd = stdev of the stat over the player's
    last 40 games with >=20 min, median mu, P(X>line); (b) alt ladder at exact line: median non-DK alt over implied / 1.07.
    Report both and their average.
 Consensus books exclude draftkings and pick6.
Run: python Tests/panel-1226/audit.py   (writes audit_out.json next to this file)
"""
import glob, json, math, os, re, statistics as st, unicodedata
import numpy as np, pandas as pd
from scipy.stats import norm as N

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OD = os.path.join(ROOT, "data/odds/nba/2026-12-26")
HERE = os.path.dirname(os.path.abspath(__file__))
EXCL = {"draftkings", "pick6"}
W = {"pinnacle": 2.0, "fanduel": 1.5}
ALT_VIG = 1.07
STATCOL = {"points": "pts", "rebounds": "reb", "assists": "ast", "threes": "fg3m"}


def nm(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower())


def imp(o):
    o = float(o)
    return 100 / (o + 100) if o > 0 else -o / (-o + 100)


def dec(o):
    o = float(o)
    return 1 + o / 100 if o > 0 else 1 + 100 / -o


# ---------- odds: newest snapshot per book/market/player among main-market files
mains = [pd.read_csv(os.path.join(OD, f)) for f in ("pregame_1340.csv", "pick6_1343.csv")]
M = pd.concat(mains, ignore_index=True)
M["_t"] = pd.to_datetime(M.snap_et, utc=True)
M = M[M._t == M.groupby(["book", "market", "player"])._t.transform("max")].drop(columns="_t")
M = M.drop_duplicates(["book", "market", "player", "line"], keep="last")
M["k"] = M.player.map(nm)
P40 = pd.read_csv(os.path.join(OD, "pregame_1340.csv")); P40["k"] = P40.player.map(nm)
P43 = pd.read_csv(os.path.join(OD, "pick6_1343.csv")); P43["k"] = P43.player.map(nm)
A = pd.read_csv(os.path.join(OD, "nbaalt_1341.csv")); A["k"] = A.player.map(nm)

# ---------- box scores (main + _fill, dedup)
bf = [f for f in glob.glob(os.path.join(ROOT, "data/box/nba/*.csv")) if not f.endswith("_gaps.csv")]
B = pd.concat([pd.read_csv(f) for f in bf], ignore_index=True)
B["k"] = B.player.map(nm)
B = B.drop_duplicates(["date", "k"]).sort_values("date")


def box_key(player):
    k = nm(player)
    if (B.k == k).any():
        return k
    parts = re.sub(r"[^A-Za-z' -]", "", player).split()
    alt = nm(parts[0][0] + " ".join(parts[1:]))  # "Danny Wolf" -> "dwolf" matches "D. Wolf"
    return alt if (B.k == alt).any() else None


def stat_sd(player, stat):
    k = box_key(player)
    if not k:
        return None, 0
    g = B[(B.k == k) & (B["min"] >= 20)].tail(40)
    if len(g) < 5:
        return None, len(g)
    return float(g[STATCOL[stat]].std(ddof=1)), len(g)


def consensus_exact(df, player, stat, line):
    t = df[(df.k == nm(player)) & (df.market == f"player_{stat}") & (df.line == line) & ~df.book.isin(EXCL)
           & df.over.notna() & df.under.notna()]
    rows = []
    for r in t.itertuples():
        io, iu = imp(r.over), imp(r.under)
        rows.append((r.book, io / (io + iu), W.get(r.book, 1.0), io, iu))
    return rows


def wmean(rows):
    return sum(p * w for _, p, w, *_ in rows) / sum(w for _, p, w, *_ in rows)


def price(player, stat, line, side):
    """returns dict with p (prob of side), method, details"""
    out = {"player": player, "stat": stat, "line": line, "side": side}
    rows = consensus_exact(M, player, stat, line)
    if len(rows) >= 2:
        po = wmean(rows)
        ps = [p for _, p, *_ in rows]
        sd_x = float(np.std(ps, ddof=1))
        neff = sum(w for *_, w, _, _ in [(r[0], r[1], r[2], 0, 0) for r in rows]) ** 2 / sum(r[2] ** 2 for r in rows)
        # alternative de-vig: power method (sensitivity)
        def powdv(io, iu):
            lo, hi = 0.5, 2.0
            for _ in range(60):
                k = (lo + hi) / 2
                if io ** k + iu ** k > 1: lo = k
                else: hi = k
            return io ** k
        po_pow = sum(powdv(r[3], r[4]) * r[2] for r in rows) / sum(r[2] for r in rows)
        out.update(method="exact", n=len(rows), p_over=po, cross_book_sd=sd_x,
                   se=sd_x / math.sqrt(neff), p_over_power=po_pow,
                   books={b: round(p, 4) for b, p, *_ in rows})
    else:
        # (a) normal model
        sd, ng = stat_sd(player, stat)
        mains_ = M[(M.k == nm(player)) & (M.market == f"player_{stat}") & ~M.book.isin(EXCL)
                   & M.over.notna() & M.under.notna()]
        mus = []
        for r in mains_.itertuples():
            io, iu = imp(r.over), imp(r.under); po = io / (io + iu)
            if sd: mus.append(r.line - sd * N.ppf(1 - po))
        pa = None
        if mus and sd:
            mu = float(np.median(mus)); pa = float(1 - N.cdf((line - mu) / sd))
        # (b) alt ladder
        al = A[(A.k == nm(player)) & (A.market == f"player_{stat}_alternate") & (A.line == line) & ~A.book.isin(EXCL)
               & A.over.notna()]
        alts = [imp(o) for o in al.over]
        pb = float(np.median(alts) / ALT_VIG) if alts else None
        vals = [v for v in (pa, pb) if v is not None]
        po = float(np.mean(vals)) if vals else None
        out.update(method="model", n=len(mains_), sd=sd, n_games=ng, mu=(float(np.median(mus)) if mus else None),
                   mus=[round(m, 2) for m in mus], p_over_normal=pa, p_over_alt=pb, n_alt=len(alts),
                   alt_books=list(al.book), p_over=po)
    out["p"] = out["p_over"] if side == "MORE" else (1 - out["p_over"] if out["p_over"] is not None else None)
    return out


# ---------- the card
SLIPS = [
    (2, 3.9, 0.298, 0.161, [("Norman Powell", "points", 22.5, "LESS", 0.568), ("Danny Wolf", "rebounds", 5.5, "LESS", 0.524)]),
    (1, 6.0, 0.185, 0.113, [("Julius Randle", "points", 18.5, "MORE", 0.676), ("Ausar Thompson", "points", 12.5, "LESS", 0.524),
                            ("Miles Bridges", "points", 16.5, "LESS", 0.523)]),
    (1, 7.8, 0.141, 0.096, [("Daniss Jenkins", "points", 15.5, "LESS", 0.517), ("Day'Ron Sharpe", "points", 9.5, "LESS", 0.522),
                            ("Brandon Miller", "assists", 3.5, "LESS", 0.521)]),
    (1, 7.8, 0.140, 0.094, [("Trey Murphy III", "points", 16.5, "MORE", 0.516), ("Keaton Wagler", "points", 15.5, "LESS", 0.521),
                            ("Collin Murray-Boyles", "rebounds", 6.5, "LESS", 0.521)]),
    (1, 7.8, 0.137, 0.072, [("R.J. Barrett", "points", 19.5, "LESS", 0.509), ("Zach Edey", "rebounds", 7.5, "LESS", 0.520),
                            ("Isaiah Joe", "points", 15.5, "LESS", 0.519)]),
    (1, 7.8, 0.135, 0.053, [("Desmond Bane", "points", 19.5, "MORE", 0.503), ("Zaccharie Risacher", "points", 12.5, "LESS", 0.518),
                            ("Kevin Huerter", "points", 9.5, "LESS", 0.518)]),
]
PROMO_LIST = [("Julius Randle", "points", 18.5, "MORE", .676), ("Devin Booker", "points", 25.5, "MORE", .653),
              ("Cedric Coward", "points", 16.5, "MORE", .640), ("Pascal Siakam", "points", 19.5, "MORE", .635),
              ("Nickeil Alexander-Walker", "points", 19.5, "MORE", .613), ("Brandon Miller", "points", 19.5, "MORE", .604),
              ("Norman Powell", "points", 22.5, "LESS", .568), ("Daniss Jenkins", "points", 15.5, "LESS", .517),
              ("Trey Murphy III", "points", 16.5, "MORE", .516), ("R.J. Barrett", "points", 19.5, "LESS", .509),
              ("Desmond Bane", "points", 19.5, "MORE", .503), ("Daniel Gafford", "points", 12.5, "MORE", .501),
              ("Brandon Ingram", "points", 18.5, "MORE", .500), ("Keyonte George", "points", 19.5, "LESS", .494)]
SGPX = [("Kelly Oubre Jr.", "points", 12.5, "under", 101, 0.502), ("Keyonte George", "assists", 7.5, "under", 100, 0.504),
        ("Nikola Vucevic", "points", 10.5, "over", -102, 0.528)]


def pick6_line_check(player, stat, line):
    t = M[(M.book == "pick6") & (M.k == nm(player)) & (M.market == f"player_{stat}")]
    return list(t.line)


res = {"slips": [], "promo": [], "sgpx": {}}
for stake, pay, hit_c, ev_c, legs in SLIPS:
    L = []
    for pl, s, ln, sd_, cp in legs:
        r = price(pl, s, ln, sd_); r["card_p"] = cp; r["pick6_lines"] = pick6_line_check(pl, s, ln)
        L.append(r)
    hit = float(np.prod([r["p"] for r in L]))
    res["slips"].append({"stake": stake, "payout": pay, "card_hit": hit_c, "card_ev": ev_c, "hit": hit,
                         "ev": hit * pay - 1, "legs": L,
                         "kelly_full": max(0.0, (hit * pay - 1) / (pay - 1))})
for pl, s, ln, sd_, cp in PROMO_LIST:
    r = price(pl, s, ln, sd_); r["card_p"] = cp; res["promo"].append(r)

# SGPx
sg = []
for pl, s, ln, side, dkc, cfair in SGPX:
    r = price(pl, s, ln, "MORE" if side == "over" else "LESS"); r["card_fair"] = cfair
    for tag, df in (("1340", P40), ("1343", P43)):
        t = df[(df.book == "draftkings") & (df.k == nm(pl)) & (df.market == f"player_{s}")]
        r[f"dk_{tag}"] = [(float(x.line), x.over, x.under) for x in t.itertuples()]
    r["dk_card"] = dkc
    sg.append(r)
decs = [dec(x[4]) for x in SGPX]
est = float(np.prod(decs)) * 0.92
hit = float(np.prod([r["p"] for r in sg]))
boosted = 1 + (est - 1) * 1.25
be_dec = 1 + (1 / hit - 1) / 1.25
res["sgpx"] = {"legs": sg, "decs": decs, "est_dec": est, "est_amer": (est - 1) * 100, "hit": hit, "boosted_dec": boosted,
               "ev_boosted": hit * boosted - 1, "be_dec": be_dec, "be_amer": (be_dec - 1) * 100,
               "ev_unboosted": hit * est - 1}
json.dump(res, open(os.path.join(HERE, "audit_out.json"), "w"), indent=1, default=float)

# ---------- print
def f(x, d=3): return "NA" if x is None else f"{x:.{d}f}"
print("leg | method | card p | my p | diff | flag | detail")
for i, sl in enumerate(res["slips"], 1):
    for r in sl["legs"]:
        diff = r["p"] - r["card_p"]
        det = (f"exact n={r['n']} se={r['se']:.3f} xbook_sd={r['cross_book_sd']:.3f} pow={1-r['p_over_power'] if r['side']=='LESS' else r['p_over_power']:.3f}"
               if r["method"] == "exact" else
               f"normal {f(r['p_over_normal'])} (mu {f(r['mu'],1)} sd {f(r['sd'],2)} g={r['n_games']} mus={r['mus']}) alt {f(r['p_over_alt'])} n={r['n_alt']} (p_over)")
        print(f"S{i} {r['player']} {r['side']} {r['line']} {r['stat']} | {r['method']} | {r['card_p']:.3f} | {f(r['p'])} | {diff:+.3f} | "
              f"{'FLAG' if abs(diff) > 0.03 else ''} | {det} | p6 {r['pick6_lines']}")
    print(f"  slip {i}: hit card {sl['card_hit']:.3f} mine {sl['hit']:.3f} | EV card {sl['card_ev']:+.3f} mine {sl['ev']:+.3f} | fullK {sl['kelly_full']:.3f}")
print("\nPROMO LIST")
for r in res["promo"]:
    extra = (f"normal {f(r.get('p_over_normal'))} alt {f(r.get('p_over_alt'))} n_alt={r.get('n_alt')} mu {f(r.get('mu'),1)} sd {f(r.get('sd'),2)}"
             if r["method"] == "model" else f"exact n={r['n']} se={r['se']:.3f}")
    print(f"{r['player']} {r['side']} {r['line']} | card {r['card_p']:.3f} mine {f(r['p'])} diff {r['p']-r['card_p']:+.3f} | {extra}")
s = res["sgpx"]
print("\nSGPX")
for r in s["legs"]:
    print(r["player"], r["stat"], r["line"], r["side"], "card fair", r["card_fair"], "mine", f(r["p"]), r["method"], r.get("n"),
          "| DK card", r["dk_card"], "| DK1340", r["dk_1340"], "| DK1343", r["dk_1343"])
print(f"est dec {s['est_dec']:.3f} (+{s['est_amer']:.0f}) hit {s['hit']:.4f} boosted dec {s['boosted_dec']:.3f} "
      f"EV boosted {s['ev_boosted']:+.3f} unboosted {s['ev_unboosted']:+.3f} BE +{s['be_amer']:.0f}")

# ---------- uncertainty (delta method) + scenarios
CAL = 0.015  # consensus calibration error per leg (fair.py docstring / market_backtest: ~1-2 pts)
def leg_se(r):
    if r["method"] == "exact":
        return math.sqrt(r["se"] ** 2 + CAL ** 2)
    spread = abs((r["p_over_normal"] or r["p_over"]) - (r["p_over_alt"] or r["p_over"])) / 2
    return math.sqrt(spread ** 2 + 0.02 ** 2)
print("\nUNCERTAINTY")
for i, sl in enumerate(res["slips"], 1):
    rel = math.sqrt(sum((leg_se(r) / r["p"]) ** 2 for r in sl["legs"]))
    sl["ev_se"] = (sl["ev"] + 1) * rel
    print(f"slip {i}: EV {sl['ev']:+.3f} +/- {sl['ev_se']:.3f} (1 SE); leg SEs {[round(leg_se(r),3) for r in sl['legs']]}; "
          f"breakeven slip hit {1/sl['payout']:.3f}")
s["ev_se"] = s["boosted_dec"] * s["hit"] * math.sqrt(sum((leg_se(r) / r["p"]) ** 2 for r in s["legs"]))
print(f"SGPx EV {s['ev_boosted']:+.3f} +/- {s['ev_se']:.3f}")

print("\nSENSITIVITY: model legs with NB-style sd = sqrt(3.3*mu) instead of box sd")
for r in res["promo"]:
    if r["method"] == "model" and r["mu"]:
        sd2 = math.sqrt(3.3 * r["mu"]); pn = 1 - N.cdf((r["line"] - r["mu"]) / sd2)
        avg = (pn + r["p_over_alt"]) / 2
        print(f"{r['player']} {r['line']}: normal(sd {sd2:.2f}) over {pn:.3f}; avg w/ alt over {avg:.3f}; "
              f"minus 1.5pt over haircut {avg-0.015:.3f}  (card side p {r['card_p']:.3f})")

print("\nSCENARIOS: Pick6 standard lines differ from promo-file lines")
sc = {}
for pl, st_, ln, sd_ in [("Norman Powell", "points", 20.5, "LESS"), ("Norman Powell", "points", 21.5, "LESS"),
                         ("Trey Murphy III", "points", 17.5, "MORE")]:
    r = price(pl, st_, ln, sd_); sc[(pl, ln)] = r["p"]
    print(f"{pl} {sd_} {ln}: p {r['p']:.3f} ({r['method']}, n={r['n']})")
s1 = res["slips"][0]; s4 = res["slips"][3]
for ln in (20.5, 21.5):
    h = sc[("Norman Powell", ln)] * s1["legs"][1]["p"]; print(f"slip1 if Powell LESS {ln}: hit {h:.3f} EV {h*3.9-1:+.3f}")
h = sc[("Trey Murphy III", 17.5)] * s4["legs"][1]["p"] * s4["legs"][2]["p"]; print(f"slip4 if Murphy MORE 17.5: hit {h:.3f} EV {h*7.8-1:+.3f}")
# slip 3 without Brandon Miller assists (not in latest pick6 board): best case replacement at 0.52 changes nothing; flag only
over_hc = [(r["player"], r["p"] - r["card_p"]) for sl in res["slips"] for r in sl["legs"] if r["side"] == "MORE"]
print("MORE-leg diffs (card applies 1.5pt over haircut):", [(a, round(b, 3)) for a, b in over_hc])
for i, sl in enumerate(res["slips"], 1):
    adj = np.prod([r["p"] - (0.015 if r["side"] == "MORE" and r["method"] == "exact" else 0) for r in sl["legs"]])
    print(f"slip {i} EV with 1.5pt over haircut on exact MORE legs: {adj*sl['payout']-1:+.3f}")
json.dump(res, open(os.path.join(HERE, "audit_out.json"), "w"), indent=1, default=float)
