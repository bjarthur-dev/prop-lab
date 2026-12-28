"""Leg-level closing-line value for every logged bet (singles, parlays, SGP/SGPx, Pick6).

    python engine/clv_tickets.py [YYYY-MM-DD ...]    # default: every date in Record/bets.csv

For each leg it finds the book snapshots for that player/stat/line, takes the no-vig consensus
(DraftKings excluded; Pinnacle x2, FanDuel x1.5) at bet time and at the last snapshot before tip,
and grades the ticket:  clv = prod(p_close) / prod(p_bet) - 1   (positive = market moved our way).
Writes Record/CLV.csv and Record/CLV.md. Fills close_odds/close_line on singles when empty.
"""
import glob, os, re, sys
import numpy as np, pandas as pd

W = {"pinnacle": 2.0, "fanduel": 1.5}
STAT = {"pts": "player_points", "points": "player_points", "reb": "player_rebounds", "rebounds": "player_rebounds",
        "ast": "player_assists", "assists": "player_assists", "3pm": "player_threes", "threes": "player_threes", "3s": "player_threes",
        "pra": "player_points_rebounds_assists", "rec yds": "player_reception_yds", "receiving yds": "player_reception_yds",
        "pass yds": "player_pass_yds", "rush yds": "player_rush_yds", "rec": "player_receptions", "receptions": "player_receptions"}
SIDE = {"o": "over", "over": "over", "more": "over", "u": "under", "under": "under", "less": "under"}
LEG = re.compile(r"(?P<player>[A-Z][\w\.'\-]*(?: [A-Z][\w\.'\-]*)*?) (?P<side>O|U|MORE|LESS|Over|Under) ?(?P<line>\d+(?:\.\d)?) "
                 r"(?P<stat>rec yds|receiving yds|pass yds|rush yds|pts|points|reb|rebounds|ast|assists|3PM|threes|3s|PRA|receptions|rec)\b", re.I)
SPORT_DIR = {"NBA": "nba", "NFL": "nfl"}

def imp(o):
    o = np.asarray(o, float)
    with np.errstate(divide="ignore", invalid="ignore"): return np.where(o > 0, 100 / (o + 100), -o / (-o + 100))

def norm(s): return re.sub(r"[^a-z]", "", str(s).lower().replace("jr.", "").replace(" iii", "").replace(" ii", ""))

def legs_of(sel):
    out = []
    for part in re.split(r" \+ ", str(sel)):
        m = LEG.search(part)
        if m: out.append(dict(player=m["player"].strip(), side=SIDE[m["side"].lower()], line=float(m["line"]), market=STAT[m["stat"].lower()]))
    return out

_cache = {}
def snaps(sport, date):
    k = (sport, date)
    if k in _cache: return _cache[k]
    fs = [f for f in glob.glob(f"data/odds/{SPORT_DIR.get(sport, sport.lower())}/{date}/*.csv") if not os.path.basename(f).startswith("games")]
    parts = []
    for f in fs:
        try: d = pd.read_csv(f)
        except Exception: continue
        if "player" not in d.columns: continue
        if "side" in d.columns and "price" in d.columns:   # long format (NFL nflx / nflweek)
            d = d.pivot_table(index=["snap_et", "game", "start_et", "book", "market", "player", "line"], columns="side", values="price", aggfunc="first").reset_index()
            d.columns = [str(c).lower() for c in d.columns]
        if not {"over", "under"} <= set(d.columns): continue
        parts.append(d[["snap_et", "game", "start_et", "book", "market", "player", "line", "over", "under"]])
    df = pd.concat(parts, ignore_index=True).dropna(subset=["over", "under"]) if parts else pd.DataFrame()
    if len(df):
        df = df[df.book != "pick6"].copy()
        df["snap"] = pd.to_datetime(df.snap_et, utc=True); df["start"] = pd.to_datetime(df.start_et, utc=True)
        df = df[df.snap < df.start]
        df["po"] = imp(df.over) / (imp(df.over) + imp(df.under)); df["pk"] = df.player.map(norm)
    _cache[k] = df; return df

def fair(x):
    o = x[x.book != "draftkings"]
    if len(o) < 3: return None
    w = o.book.map(lambda b: W.get(b, 1.0)); return float((o.po * w).sum() / w.sum()), len(o)

ALIAS = {"sga": "Shai Gilgeous-Alexander", "zion": "Zion Williamson", "kd": "Kevin Durant", "ad": "Anthony Davis", "lebron": "LeBron James",
         "jjj": "Jaren Jackson Jr", "kat": "Karl-Anthony Towns", "cp3": "Chris Paul"}

def lastname(n):
    t = [w for w in re.split(r"[ .]", str(n).replace("Jr.", "").replace(" III", "").replace(" II", "")) if w]
    return norm(t[-1]) if t else ""

def grade_leg(df, leg, t_bet):
    name = ALIAS.get(norm(leg["player"]), leg["player"])
    y = df[(df.market == leg["market"]) & (np.isclose(df.line.astype(float), leg["line"]))]
    x = y[y.pk == norm(name)]
    if not len(x):   # abbreviated names ("Strus", "D.Mitchell"): unique last-name match (+ first initial when given)
        ln = lastname(name); ini = name[0].lower() if re.match(r"^[A-Z]\.", name) else None
        cand = y[y.player.map(lastname) == ln]
        if ini: cand = cand[cand.player.str[0].str.lower() == ini]
        if cand.player.nunique() == 1: x = cand
    if not len(x): return None
    ss = sorted(x.snap.unique())
    before = [s for s in ss if s <= t_bet] or ss[:1]
    a = fair(x[x.snap == before[-1]]); b = fair(x[x.snap == ss[-1]])
    if a is None or b is None: return None
    pa = a[0] if leg["side"] == "over" else 1 - a[0]; pb = b[0] if leg["side"] == "over" else 1 - b[0]
    dk = x[(x.snap == ss[-1]) & (x.book == "draftkings")]
    dk_close = (dk.iloc[0].over if leg["side"] == "over" else dk.iloc[0].under) if len(dk) else np.nan
    mins = (x.start.iloc[0] - ss[-1]).total_seconds() / 60
    return dict(p_bet=pa, p_close=pb, n_close=b[1], mins_before=mins, dk_close=dk_close, line=leg["line"])

def main():
    full = pd.read_csv("Record/bets.csv"); b = full
    dates = sys.argv[1:] or sorted(b.date.dropna().astype(str).unique())
    b = b[(b.date.astype(str).isin(dates)) & (b.decision.isin(["bet", "placed", "paper"])) & (b.sport.isin(list(SPORT_DIR)))]
    rows, fills = [], {}
    for r in b.itertuples():
        legs = legs_of(r.selection)
        mk = str(r.market) if str(r.market).startswith("player_") else STAT.get(str(r.market).lower(), "")
        if not legs and mk and pd.notna(r.line):   # plain single / parlay-leg rows: player, market, line columns
            side = "under" if re.search(r"\b(U|Under|LESS|under)\b", str(r.selection)) else "over"
            try: legs = [dict(player=r.player, side=side, line=float(r.line), market=mk)]
            except ValueError: legs = []
        if not legs: continue
        t_bet = pd.to_datetime(r.odds_ts if pd.notna(r.odds_ts) else r.logged_at, utc=True)
        df = snaps(r.sport, str(r.date))
        g = [grade_leg(df, l, t_bet) if len(df) else None for l in legs]
        ok = [x for x in g if x]
        rec = dict(row=r.Index, id=r.id, date=r.date, sport=r.sport, decision=r.decision, type=r.type, legs=len(legs), legs_graded=len(ok),
                   book=r.book, stake=r.stake, result=r.result)
        if len(ok) == len(legs):
            pb, pc = np.prod([x["p_bet"] for x in ok]), np.prod([x["p_close"] for x in ok])
            rec.update(p_bet=round(pb, 4), p_close=round(pc, 4), clv_pct=round(100 * (pc / pb - 1), 2),
                       min_mins_before_tip=round(min(x["mins_before"] for x in ok), 0))
            if len(legs) == 1 and pd.isna(r.close_odds) and pd.notna(ok[0]["dk_close"]) and "pick6" not in str(r.book).lower():
                fills[r.Index] = (ok[0]["dk_close"], ok[0]["line"])
        rows.append(rec)
    out = pd.DataFrame(rows)
    if os.path.exists("Record/CLV.csv"):
        old = pd.read_csv("Record/CLV.csv"); out = pd.concat([old[~old.row.isin(out.row)], out]).sort_values("row")
    out.to_csv("Record/CLV.csv", index=False)
    if fills:   # patch only the empty close cells, byte-for-byte elsewhere (pandas would reformat the whole file)
        import csv, io
        raw = list(csv.reader(io.StringIO(open("Record/bets.csv", newline="").read())))
        ci, li = raw[0].index("close_odds"), raw[0].index("close_line")
        for i, (co, cl) in fills.items():
            row = raw[i + 1]
            if not row[ci]: row[ci] = str(int(co)) if float(co).is_integer() else str(co)
            if not row[li]: row[li] = f"{cl:g}"
        with open("Record/bets.csv", "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows(raw)
    g = out.dropna(subset=["clv_pct"]) if "clv_pct" in out else out.iloc[0:0]
    with open("Record/CLV.md", "w") as f:
        f.write("# Closing-line value\n\nTicket CLV = product of closing no-vig leg probabilities / product at bet time - 1. "
                "Positive = the market moved toward us. Built by `engine/clv_tickets.py`.\n\n")
        f.write(f"Graded tickets: {len(g)} of {len(out)} with parseable legs.\n\n")
        if len(g):
            g = g.assign(kind=np.where(g.book.astype(str).str.contains("Pick6", case=False), "Pick6",
                         np.where(g.legs > 1, "DK multi-leg", "DK single")))
            s = g.groupby(["kind", "decision"]).agg(n=("id", "size"), mean_clv=("clv_pct", "mean"), beat_close=("clv_pct", lambda v: (v > 0).mean()),
                                                  median_mins_before_tip=("min_mins_before_tip", "median")).round(2)
            f.write(s.to_markdown() + "\n\n## Last 20\n\n" + g.tail(20)[["id", "date", "type", "legs", "p_bet", "p_close", "clv_pct", "min_mins_before_tip"]].to_markdown(index=False) + "\n")
    print(f"CLV: {len(g)} graded / {len(out)} tickets; mean {g.clv_pct.mean() if len(g) else float('nan'):+.2f}%")

if __name__ == "__main__": main()
