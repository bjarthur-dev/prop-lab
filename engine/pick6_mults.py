"""Pick6 multiplier model: learn how Pick6 maps fair P(MORE) to its multiplier pair, then price every side.

    python engine/pick6_mults.py fit                      # rebuild training set + bands from data/pick6_mults/*.csv
    python engine/pick6_mults.py scan ODDS_CSV [--min 0.53]   # predicted multipliers + value for every two-sided prop

Training rows: screenshots transcribed to data/pick6_mults/<date>_<HHMM>.csv (player,game,stat,line,more_mult,less_mult),
joined to the nearest earlier pregame/close snapshot that day (no-vig consensus, DK excluded, Pinnacle x2, FanDuel x1.5).
Bands = cut points between consecutive multiplier pairs ordered by fair P(MORE) (midpoint of neighbouring medians).
Value of a side = fair p x multiplier. A regular 3-pick at 6x needs ~0.55 per pick; with one promo pick ~0.50.
Use only two-sided cards: "More only" cards are a separate, stingier product.
"""
import glob, json, os, re, sys
import numpy as np, pandas as pd

W = {"pinnacle": 2.0, "fanduel": 1.5}
MK = {"points": "player_points", "rebounds": "player_rebounds", "assists": "player_assists", "threes": "player_threes", "pra": "player_points_rebounds_assists", "reception_yds": "player_reception_yds", "rush_yds": "player_rush_yds", "pass_yds": "player_pass_yds", "receptions": "player_receptions"}
BANDS = "engine/data/pick6_bands.json"
DEFAULT = [(0.39, "1.3/0.7"), (0.41, "1.2/0.8"), (0.44, "1.1/0.8"), (0.485, "1.0/0.9"), (0.52, "1.0/1.0"), (0.555, "0.9/1.0"), (0.567, "0.8/1.1"), (1.01, "0.8/1.2")]

def key(s): return re.sub(r"[^a-z]", "", str(s).lower().replace("jr.", ""))
def imp(o):
    o = np.asarray(o, float)
    with np.errstate(divide="ignore", invalid="ignore"): return np.where(o > 0, 100 / (o + 100), -o / (-o + 100))

def book_rows(path):
    d = pd.read_csv(path); d = d[(d.book != "pick6") & (d.book != "draftkings")].dropna(subset=["over", "under"])
    d["m"] = d.market.str.replace("_alternate", ""); d["pk"] = d.player.map(key)
    d["po"] = imp(d.over) / (imp(d.over) + imp(d.under)); return d

def fair(x):
    if len(x) < 3: return np.nan, len(x)
    w = x.book.map(lambda b: W.get(b, 1.0)); return float((x.po * w).sum() / w.sum()), len(x)

def fit():
    rows = []
    for f in sorted(glob.glob("data/pick6_mults/*_[0-9][0-9][0-9][0-9].csv")):
        date, hhmm = os.path.basename(f)[:10], os.path.basename(f)[11:15]
        cards = pd.read_csv(f); cards["sport"] = cards.get("sport", "nba"); cards = cards.dropna(subset=["more_mult", "less_mult"]); D = {}
        if "promo" in cards: cards = cards[~cards.promo.astype(str).str.lower().isin(["true", "1"])]   # promo cards don't follow the normal scale
        for sp in cards.sport.unique():
            snaps = sorted(s for s in glob.glob(f"data/odds/{sp}/{date}/*.csv") if re.search(r"/(pregame|close|board)_\d{4}\.csv$", s)); before = [s for s in snaps if s[-8:-4] <= hhmm] or snaps
            if before: D[sp] = pd.concat([book_rows(s) for s in before[-3:]]).sort_values("snap_et").drop_duplicates(["pk", "m", "line", "book"], keep="last")
        for r in cards.itertuples():
            if r.sport not in D: continue
            d = D[r.sport]
            x = d[(d.pk == key(r.player)) & (d.m == MK.get(r.stat, "")) & np.isclose(d.line, r.line)]
            p, n = fair(x)
            rows.append(dict(date=date, sport=r.sport, player=r.player, stat=r.stat, line=r.line, more=r.more_mult, less=r.less_mult, p_more=p, books=n))
    T = pd.DataFrame(rows).dropna(subset=["p_more"]).drop_duplicates(["date", "player", "stat", "line"], keep="last")
    T["pair"] = T.more.map(lambda v: f"{v:.1f}") + "/" + T.less.map(lambda v: f"{v:.1f}")
    T.to_csv("data/pick6_mults/training.csv", index=False)
    ORDER = ["1.3/0.7", "1.2/0.8", "1.1/0.8", "1.0/0.9", "1.0/1.0", "0.9/1.0", "0.8/1.1", "0.8/1.2"]   # MORE generosity, high -> low
    S = T[T.pair.isin(ORDER)].sort_values("p_more").reset_index(drop=True); lab = S.pair.map(ORDER.index).values; n, k = len(S), len(ORDER)
    # monotone step fit: labels non-decreasing in p; DP maximises exact matches
    best = np.full((n + 1, k), -1e9); best[0, :] = 0; back = np.zeros((n + 1, k), int)
    for i in range(1, n + 1):
        for c in range(k):
            j = int(np.argmax(best[i - 1, : c + 1])); best[i, c] = best[i - 1, j] + (lab[i - 1] == c); back[i, c] = j
    c = int(np.argmax(best[n])); cls = [0] * n
    for i in range(n, 0, -1): cls[i - 1] = c; c = back[i, c]
    cuts = []
    for c in range(k - 1):
        lo = [S.p_more[i] for i in range(n) if cls[i] <= c]; hi = [S.p_more[i] for i in range(n) if cls[i] > c]
        if lo and hi and max(lo) < min(hi): cuts.append((round((max(lo) + min(hi)) / 2, 3), ORDER[c]))
        elif hi and not lo: continue
        elif lo and hi: cuts.append((round(min(hi), 3), ORDER[c]))
    cuts.append((1.01, ORDER[max(cls)]))
    days = sorted(T.date.unique()); test = T[T.date == days[-1]] if len(days) > 1 else T.iloc[:0]; old = bands()   # the numbers in use, scored on the newest day
    if len(test): print(f"newest day {days[-1]}: numbers in use had {(test.p_more.map(lambda v: predict(v, old)) == test.pair).mean():.0%} of {len(test)} cards exactly right")
    json.dump(dict(cuts=cuts, n=len(T), fit_exact=float(best[n].max() / n)), open(BANDS, "w"), indent=1)
    pred = T.p_more.map(lambda v: predict(v, cuts)); exact = (pred == T.pair).mean()
    steps = (T.pair.map(lambda v: ORDER.index(v) if v in ORDER else 4) - pred.map(lambda v: ORDER.index(v))).abs()
    print(f"training rows {len(T)}; exact {exact:.0%}; within one step {(steps <= 1).mean():.0%}"); print("cuts:", cuts)
    print(T.groupby("pair").p_more.agg(["count", "median", "min", "max"]).round(3).to_string())
    return T

def bands():
    try: return [tuple(c) for c in json.load(open(BANDS))["cuts"]]
    except Exception: return DEFAULT

def predict(p, B=None):
    for cut, pair in (B or bands()):
        if p < cut: return pair
    return "1.0/1.0"

def scan(path, minv=0.53):
    d = book_rows(path); B = bands(); out = []
    inv = {v: k for k, v in MK.items()}
    for (pl, g, m), x in d[d.m.isin(MK.values())].groupby(["player", "game", "m"]):
        cnt = x.groupby("line").book.nunique(); ln = cnt.idxmax()
        p, n = fair(x[x.line == ln])
        if n < 5 or np.isnan(p): continue
        mo, le = map(float, predict(p, B).split("/"))
        for side, ps, mult in (("MORE", p, mo), ("LESS", 1 - p, le)):
            out.append(dict(game=g, player=pl, stat=inv[m], line=ln, side=side, books=n, fair=round(ps, 3), pred_mult=mult, value=round(ps * mult, 3)))
    R = pd.DataFrame(out).sort_values("value", ascending=False)
    print(f"bands: {B}\n"); print(R[R.value >= minv].head(40).to_string(index=False) if (R.value >= minv).any() else f"no side with predicted value >= {minv}")
    print("\nTop 10 overall:"); print(R.head(10).to_string(index=False))
    return R

if __name__ == "__main__":
    if sys.argv[1] == "fit": fit()
    elif sys.argv[1] == "scan":
        mv = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 0.53
        scan(sys.argv[2], mv)
