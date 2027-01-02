"""This season's play-by-play with the real clock time of every play, so saved live odds can be matched to the score they were posted at (GitHub Actions, train-live.yml).
    python engine/cloud/live_wall.py   -> data/live_bt/wall_<sport>.csv.gz   (game, home, away, start day, unix time, seconds left, scores, ball, yards to goal)"""
import io, sys, urllib.request, numpy as np, pandas as pd, pyarrow.parquet as pq
B = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"; S = dict(nba=B + "espn_nba_pbp/play_by_play_2027.parquet", mbb=B + "espn_mens_college_basketball_pbp/play_by_play_2027.parquet", cfb=B + "cfbfastR_cfb_pbp/play_by_play_2026.parquet", nfl="https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_2026.parquet")
num = lambda d, *n: next((pd.to_numeric(d[c], errors="coerce") for c in n if c in d), pd.Series(np.nan, d.index)); txt = lambda d, *n: next((d[c].astype(str) for c in n if c in d), pd.Series("", d.index))
for sp, u in S.items():
    try:
        f = pq.ParquetFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "prop-lab"}), timeout=300).read())); C = f.schema_arrow.names
        d = f.read(columns=[c for c in C if c in {"game_id", "home_team_name", "home_team_mascot", "away_team_name", "away_team_mascot", "home_team", "away_team", "home", "away", "wallclock", "time_of_day", "end_game_seconds_remaining", "game_seconds_remaining", "TimeSecsRem", "adj_TimeSecsRem", "start.adj_TimeSecsRem", "period", "period_number", "qtr", "home_score", "away_score", "total_home_score", "total_away_score", "pos_team", "posteam", "pos_team_score", "def_pos_team_score", "yards_to_goal", "yardline_100", "game_date", "home_team_location", "away_team_location", "homeScore", "awayScore"}]).to_pandas(); d = d[d.game_id.notna()].reset_index(drop=True)
        t = pd.to_datetime(d["wallclock"] if "wallclock" in d else d["time_of_day"], utc=True, errors="coerce"); h, a = txt(d, "home_team_name", "home_team", "home"), txt(d, "away_team_name", "away_team", "away")
        if "home_team_mascot" in d: h = h + " " + d.home_team_mascot.astype(str); a = a + " " + d.away_team_mascot.astype(str)
        pos = txt(d, "pos_team", "posteam"); home = txt(d, "home", "home_team"); hb = pos == home
        hs, as_ = (num(d, "homeScore", "home_score", "total_home_score"), num(d, "awayScore", "away_score", "total_away_score"))
        if sp == "cfb" and "homeScore" not in d: p, q = num(d, "pos_team_score"), num(d, "def_pos_team_score"); hs, as_ = p.where(hb, q), q.where(hb, p)
        sec, per = num(d, "end_game_seconds_remaining", "game_seconds_remaining", "adj_TimeSecsRem", "start.adj_TimeSecsRem", "TimeSecsRem"), num(d, "period_number", "qtr", "period")
        if sp == "cfb" and "adj_TimeSecsRem" not in d: sec = sec + np.where(per <= 2, 1800, 0)
        x = pd.DataFrame(dict(g=d.game_id.astype(str), h=h, a=a, t=(t - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta("1s"), sec=sec, per=per, hs=hs, **{"as": as_}, ball=np.where(hb, 1, np.where(pos.isin(["", "nan", "None"]), 0, -1)) if sp in ("cfb", "nfl") else 0, yl=num(d, "yards_to_goal", "yardline_100"))).dropna(subset=["t", "sec", "hs"])
        x.to_csv(f"data/live_bt/wall_{sp}.csv.gz", index=False); print(sp, "wall", x.g.nunique(), "games", len(x), "rows, last", t.max(), [c for c in C if "wall" in c or "time" in c.lower()][:12], flush=True)
    except Exception as e: print("::warning::wall", sp, type(e).__name__, str(e)[:250], flush=True)
