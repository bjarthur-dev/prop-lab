"""Play-by-play of past seasons -> small training samples for the live win chance model (GitHub Actions, workflow train-live.yml).
One row = one moment of one finished game: share of regulation left, home margin, points so far, pregame spread and total, who has the ball, and how it ended.
    python engine/cloud/live_samples.py nba mbb cfb nfl   -> data/live_bt/samples_<sport>.csv.gz
Source: the public sportsdataverse and nflverse releases (past games only)."""
import sys, io, urllib.request, numpy as np, pandas as pd
B = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
SRC = dict(nba=[B + f"espn_nba_pbp/play_by_play_{y}.parquet" for y in range(2021, 2027)],
           mbb=[B + f"espn_mens_college_basketball_pbp/play_by_play_{y}.parquet" for y in range(2023, 2027)],
           cfb=[B + f"cfbfastR_cfb_pbp/play_by_play_{y}.parquet" for y in range(2021, 2026)],
           nfl=[f"https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_{y}.parquet" for y in range(2016, 2026)])
T = dict(nba=2880, mbb=2400, cfb=3600, nfl=3600); N = dict(nba=40, mbb=14, cfb=45, nfl=60)
def pick(d, *names):
    for n in names:
        if n in d: return pd.to_numeric(d[n], errors="coerce")
    return pd.Series(np.nan, d.index)
def one(sp, url, rng):
    import pyarrow.parquet as pq
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "prop-lab"}), timeout=300).read(); f = pq.ParquetFile(io.BytesIO(raw)); cols = f.schema_arrow.names
    if "--cols" in sys.argv: print(sp, cols)
    want = [c for c in cols if c in {"game_id", "period", "period_number", "qtr", "home_score", "away_score", "total_home_score", "total_away_score", "end_game_seconds_remaining", "start_game_seconds_remaining", "game_seconds_remaining", "home_team_spread", "home_favorite", "game_spread", "game_spread_available", "spread_line", "total_line", "over_under", "overUnder", "spread", "formatted_spread", "TimeSecsRem", "start.adj_TimeSecsRem", "adj_TimeSecsRem", "home", "away", "pos_team", "offense_play", "posteam", "home_team", "away_team", "yardline_100", "yards_to_goal", "down", "distance", "ydstogo", "pos_team_score", "def_pos_team_score", "offense_score", "defense_score", "game_date", "home_team_id", "drive_number", "sequence_number", "id_play", "play_id", "provider", "season", "homeTeamSpread", "start.pos_team.id", "homeTeamId", "homeScore", "awayScore", "start.yardsToEndzone", "start.down", "start.distance"}]
    d = f.read(columns=want).to_pandas(); d = d[d.game_id.notna()].reset_index(drop=True)
    if sp in ("cfb",):
        pos = d["pos_team"] if "pos_team" in d else d.get("offense_play"); home = d["home"] if "home" in d else d.get("home_team")
        hb = (pos.astype(str) == home.astype(str)) if pos is not None and home is not None else pd.Series(False, d.index)
        ps, ds = pick(d, "pos_team_score", "offense_score"), pick(d, "def_pos_team_score", "defense_score")
        hs, as_ = (pick(d, "homeScore"), pick(d, "awayScore")) if "homeScore" in d else (ps.where(hb, ds), ds.where(hb, ps))
        sec = pick(d, "start.adj_TimeSecsRem", "adj_TimeSecsRem", "TimeSecsRem"); per = pick(d, "period")
        if "adj_TimeSecsRem" not in d and "start.adj_TimeSecsRem" not in d: sec = sec + np.where(per <= 2, 1800, 0)
        sprd, tot = pick(d, "homeTeamSpread", "spread"), pick(d, "overUnder", "over_under"); ball = np.where(pos.isna(), 0, np.where(hb, 1, -1)); yl, dn, tg = pick(d, "yards_to_goal", "start.yardsToEndzone"), pick(d, "down", "start.down"), pick(d, "distance", "start.distance")
    elif sp == "nfl":
        hs, as_, sec, per = pick(d, "total_home_score"), pick(d, "total_away_score"), pick(d, "game_seconds_remaining"), pick(d, "qtr")
        sprd, tot = -pick(d, "spread_line"), pick(d, "total_line"); ball = np.where(d.posteam.isna(), 0, np.where(d.posteam == d.home_team, 1, -1)); yl, dn, tg = pick(d, "yardline_100"), pick(d, "down"), pick(d, "ydstogo")
    else:
        hs, as_, sec, per = pick(d, "home_score"), pick(d, "away_score"), pick(d, "end_game_seconds_remaining", "start_game_seconds_remaining"), pick(d, "period_number", "period")
        sprd, tot = pick(d, "home_team_spread"), pick(d, "over_under")
        if "game_spread_available" in d: sprd = sprd.where(d.game_spread_available.astype(str).str.lower() == "true")
        ball = np.zeros(len(d)); yl = dn = tg = pd.Series(np.nan, d.index)
    x = pd.DataFrame(dict(g=d.game_id.astype(str), per=per, sec=sec, hs=hs, as_=as_, sp=sprd, tot=tot, ball=ball, yl=yl, dn=dn, tg=tg)).dropna(subset=["hs", "as_"])
    fin = x.groupby("g").agg(fh=("hs", "max"), fa=("as_", "max"), mp=("per", "max"), mn=("sec", "min")); reg = 2 if sp == "mbb" else 4
    x = x[(x.per <= reg) & x.sec.between(1, T[sp])].join(fin, on="g"); x = x[(x.mp >= reg) & (x.mn < 120) & (x.fh != x.fa)]
    x = x.groupby("g", group_keys=False).sample(frac=1, random_state=int(rng.integers(1 << 30))).groupby("g").head(N[sp])
    x["sec"] = x.sec.astype(int); x["y"] = int(url.split("_")[-1][:4]); print(sp, x.y.iloc[0] if len(x) else url, len(fin), "games,", len(x), "rows, spread known", round(x.sp.notna().mean(), 3), "total known", round(x.tot.notna().mean(), 3), flush=True)
    return x.drop(columns=["mp", "mn"])
for sp in [a for a in sys.argv[1:] if not a.startswith("-")]:
    rng = np.random.default_rng(7); A = []
    for u in SRC[sp]:
        try: A.append(one(sp, u, rng))
        except Exception as e: print("::warning::", sp, u.split("/")[-1], type(e).__name__, str(e)[:200], flush=True)
    if A:
        r = pd.concat(A).rename(columns=dict(as_="as")); r["g"] = pd.factorize(r.y.astype(str) + r.g)[0]; r.round(1).to_csv(f"data/live_bt/samples_{sp}.csv.gz", index=False); print(sp, "saved", len(r), flush=True)
