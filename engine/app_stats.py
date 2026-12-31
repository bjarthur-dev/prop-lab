"""Stat files for the Prop desk app's Stats page and pick breakdowns. Runs in stats.yml every morning.
    python engine/app_stats.py [nba nfl nhl ncaab ncaaf] [--old]  -> data/app/stats_<sport>.json (this season), stats_<sport>_old.json (past seasons, only with --old)
Shape: names [[name, team, pos]], games [[date, home, away, home pts, away pts, home spread, total, extra]], logs = columns (p, g, t = team index, o = opponent index, h = home, then stats),
adv = per-player season metrics from tracking feeds, tadv = the same for teams, inj, lines = DK's last pre-game line and what happened, def = who guarded whom (NBA, last season), assist = who sets up whom.
Sources: ESPN box scores as published daily by sportsdataverse (NBA, college hoops), cfbfastR play by play (college football), NHL official box scores, nflverse (NFL), NBA shot zones, shot types and quarters from this season's play by play. The tracking tables in engine/data/context/2026-27 stopped on Nov 1 after 7 games, so last season's full set is used and labelled."""
import warnings; warnings.filterwarnings("ignore")
import glob, json, os, re, sys, time, unicodedata
import numpy as np, pandas as pd
k = lambda n: re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b\.?", "", unicodedata.normalize("NFD", str(n)).encode("ascii", "ignore").decode().lower()))
CS = {"cloud": None}; imp = lambda o: -o / (-o + 100) if o < 0 else 100 / (o + 100)
ESPN = {"GS": "GSW", "NY": "NYK", "SA": "SAS", "NO": "NOP", "UTAH": "UTA", "WSH": "WAS"}
NBAT = {"Atlanta Hawks": "ATL", "Boston Celtics": "BOS", "Brooklyn Nets": "BKN", "Charlotte Hornets": "CHA", "Chicago Bulls": "CHI", "Cleveland Cavaliers": "CLE", "Dallas Mavericks": "DAL", "Denver Nuggets": "DEN", "Detroit Pistons": "DET", "Golden State Warriors": "GSW", "Houston Rockets": "HOU", "Indiana Pacers": "IND", "Los Angeles Clippers": "LAC", "LA Clippers": "LAC", "Los Angeles Lakers": "LAL", "Memphis Grizzlies": "MEM", "Miami Heat": "MIA", "Milwaukee Bucks": "MIL", "Minnesota Timberwolves": "MIN", "New Orleans Pelicans": "NOP", "New York Knicks": "NYK", "Oklahoma City Thunder": "OKC", "Orlando Magic": "ORL", "Philadelphia 76ers": "PHI", "Phoenix Suns": "PHX", "Portland Trail Blazers": "POR", "Sacramento Kings": "SAC", "San Antonio Spurs": "SAS", "Toronto Raptors": "TOR", "Utah Jazz": "UTA", "Washington Wizards": "WAS"}
NFLT = {"Arizona Cardinals": "ARI", "Atlanta Falcons": "ATL", "Baltimore Ravens": "BAL", "Buffalo Bills": "BUF", "Carolina Panthers": "CAR", "Chicago Bears": "CHI", "Cincinnati Bengals": "CIN", "Cleveland Browns": "CLE", "Dallas Cowboys": "DAL", "Denver Broncos": "DEN", "Detroit Lions": "DET", "Green Bay Packers": "GB", "Houston Texans": "HOU", "Indianapolis Colts": "IND", "Jacksonville Jaguars": "JAX", "Kansas City Chiefs": "KC", "Los Angeles Rams": "LA", "Los Angeles Chargers": "LAC", "Las Vegas Raiders": "LV", "Miami Dolphins": "MIA", "Minnesota Vikings": "MIN", "New England Patriots": "NE", "New Orleans Saints": "NO", "New York Giants": "NYG", "New York Jets": "NYJ", "Philadelphia Eagles": "PHI", "Pittsburgh Steelers": "PIT", "Seattle Seahawks": "SEA", "San Francisco 49ers": "SF", "Tampa Bay Buccaneers": "TB", "Tennessee Titans": "TEN", "Washington Commanders": "WAS"}
ACT = {"nba": {"player_points": ["pts"], "player_rebounds": ["reb"], "player_assists": ["ast"], "player_threes": ["fg3m"], "player_points_rebounds_assists": ["pts", "reb", "ast"]},
       "nfl": {"player_pass_yds": ["pyd"], "player_pass_tds": ["ptd"], "player_pass_attempts": ["att"], "player_pass_completions": ["cmp"], "player_pass_interceptions": ["int"], "player_rush_yds": ["ryd"], "player_rush_attempts": ["car"], "player_receptions": ["rec"], "player_reception_yds": ["recyd"], "player_rush_reception_yds": ["ryd", "recyd"]},
       "nhl": {"player_points": ["goals", "a"], "player_assists": ["a"], "player_shots_on_goal": ["sog"], "player_blocked_shots": ["blk"], "player_total_saves": ["sv"]}}
def num(x): return None if x is None or (isinstance(x, float) and not np.isfinite(x)) else (int(x) if float(x).is_integer() else round(float(x), 3))
def dklines(sp):   # DK's first and last pre-game line for every prop, one small file that grows a day at a time
    f = f"engine/data/lines/{sp}.csv"; old = pd.read_csv(f) if os.path.exists(f) else None; days = sorted(os.listdir(f"data/odds/{sp}")) if os.path.isdir(f"data/odds/{sp}") else []; out = [old] if old is not None else []
    if old is not None: days = [d for d in days if d >= (pd.Timestamp(old.date.max()) - pd.Timedelta("2D")).strftime("%Y-%m-%d")]
    for day in days:
        fr = []
        for p in glob.glob(f"data/odds/{sp}/{day}/*.csv"):
            if os.path.basename(p).startswith(("games", "nbaq", "nbaalt", "nflalt")): continue
            try: d = pd.read_csv(p, low_memory=False)
            except Exception: continue
            if {"player", "side", "price", "book", "line", "market"} <= set(d.columns) and "over" not in d.columns:
                d = d[(d.book == "draftkings") & d.side.isin(["Over", "Under"])]
                if len(d): d = d.pivot_table(index=["snap_et", "game", "start_et", "book", "market", "player", "line"], columns="side", values="price", aggfunc="last").reset_index().rename(columns={"Over": "over", "Under": "under"})
            if {"player", "over", "under", "book", "line", "market", "start_et"} <= set(d.columns): fr.append(d.loc[d.book == "draftkings", ["snap_et", "start_et", "market", "player", "line", "over", "under"]])
        if not fr: continue
        o = pd.concat(fr, ignore_index=True); o = o[o.market.isin(ACT.get(sp, {}))]
        for c in ("line", "over", "under"): o[c] = pd.to_numeric(o[c], errors="coerce")
        o = o.dropna(subset=["line", "over", "under"]); o = o[(o.over != 0) & (o.under != 0)]; o["s"] = pd.to_datetime(o.snap_et, utc=True); o["t"] = pd.to_datetime(o.start_et, utc=True); o = o[o.s <= o.t]
        if o.empty: continue
        o["date"] = o.t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d"); o["bal"] = (o.over.map(imp) - o.under.map(imp)).abs(); o = o.sort_values(["s", "bal"], ascending=[True, False]); g = o.groupby(["date", "player", "market"])   # if a pull has two lines, keep the more even one
        a, z = o[o.s == g.s.transform("min")].groupby(["date", "player", "market"]).last(), g.last(); z["l0"] = a.line; z["o0"] = a.over; out.append(z.reset_index()[["date", "player", "market", "line", "over", "under", "l0", "o0"]])
    if not out: return pd.DataFrame(columns=["date", "player", "market", "line", "over", "under", "l0", "o0"])
    r = pd.concat(out, ignore_index=True).drop_duplicates(["date", "player", "market"], keep="last").sort_values("date"); os.makedirs("engine/data/lines", exist_ok=True); r.to_csv(f, index=False); return r
def glines(sp):   # last pre-game DK spread and total for every game: {(date, home, away): (home spread, total)}
    f = f"engine/data/lines/games_{sp}.csv"; old = pd.read_csv(f) if os.path.exists(f) else None; days = sorted(os.listdir(f"data/odds/{sp}")) if os.path.isdir(f"data/odds/{sp}") else []; out = [old] if old is not None else []
    if old is not None: days = [d for d in days if d >= (pd.Timestamp(old.date.max()) - pd.Timedelta("2D")).strftime("%Y-%m-%d")]
    for day in days:
        for p in glob.glob(f"data/odds/{sp}/{day}/games*.csv"):
            try: d = pd.read_csv(p, low_memory=False)
            except Exception: continue
            if not {"home", "away", "start", "book", "market", "name", "point", "snap_et"} <= set(d.columns): continue
            d = d[d.market.isin(["spreads", "totals"])].copy(); d["dk"] = d.book.eq("draftkings").astype(int); d["s"] = pd.to_datetime(d.snap_et, utc=True); d["t"] = pd.to_datetime(d.start, utc=True); d = d[d.s <= d.t]
            if d.empty: continue
            d["date"] = d.t.dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d"); d["point"] = pd.to_numeric(d.point, errors="coerce"); a = d[(d.market == "spreads") & (d.name == d.home)].sort_values("dk").groupby(["date", "home", "away"]).agg(sp=("point", "last"), s=("s", "max")); b = d[d.market == "totals"].sort_values("dk").groupby(["date", "home", "away"]).agg(tot=("point", "last")); out.append(a.join(b, how="outer").reset_index().assign(s=lambda x: x.s.astype(str)))
    if not out: return {}
    r = pd.concat(out, ignore_index=True).sort_values("s").drop_duplicates(["date", "home", "away"], keep="last"); os.makedirs("engine/data/lines", exist_ok=True); r.to_csv(f, index=False); return {(a, b, c): (d, e) for a, b, c, d, e in zip(r.date, r.home, r.away, r.sp, r.tot)}
def pack(sp, L, G, cols, full, upd=None, lines=None, extra=None, old=False):   # L: gid date name team opp home + cols; G: gid date home away hs as_ sp tot x
    L = L[L.gid.isin(set(G.gid))].copy(); L["k"] = L.name.map(k); G = G.sort_values("date").reset_index(drop=True); gi = {g: i for i, g in enumerate(G.gid)}; T = sorted(set(G.home) | set(G.away) | set(L.team) | set(L.opp)); ti = {t: i for i, t in enumerate(T)}
    L["g"] = L.gid.map(gi); L = L.sort_values(["g", "team"]); last = L.groupby("k").last(); L["pkey"] = L.k; N = list(last.index); pi = {n: i for i, n in enumerate(N)}
    out = dict(s=sp, upd=str(G.date.max())[:10], built=int(time.time()), teams=T, full=[full.get(t, t) for t in T], names=[[last.name[n] if isinstance(last.name, pd.Series) else n, ti[last.team[n]], str(last.pos[n]) if "pos" in last and pd.notna(last.pos[n]) else ""] for n in N],
               games=[[r.date, ti[r.home], ti[r.away], num(r.hs), num(r.as_), num(r.sp), num(r.tot), r.x if isinstance(r.x, str) else ""] for r in G.itertuples()])
    out["logs"] = dict(p=[pi[x] for x in L.k], g=L.g.astype(int).tolist(), t=[ti[x] for x in L.team], h=L.home.astype(int).tolist()); out["cols"] = cols
    for c in cols: out["logs"][c] = [num(x) for x in L[c].astype(float)]
    if lines is not None and len(lines) and sp in ACT:   # past DK lines with the result
        key = {(a, b): i for i, (a, b) in enumerate(zip(L.date.astype(str).str[:10], L.k))}; R = L.reset_index(drop=True); key = {(a, b): i for i, (a, b) in enumerate(zip(R.date.astype(str).str[:10], R.k))}; H = {}
        for r in lines.itertuples():
            i = key.get((r.date, k(r.player)))
            if i is None: continue
            H.setdefault(f"{pi[k(r.player)]}|{r.market[7:]}", []).append([int(R.g[i]), num(r.line), int(r.over), int(r.under), num(sum(R.at[i, c] for c in ACT[sp][r.market])), num(r.l0)])
        out["lines"] = H
    out.update(extra(N, pi, T, ti) if extra else {}); f = f"data/app/stats_{sp}{'_old' if old else ''}.json"; os.makedirs("data/app", exist_ok=True); json.dump(out, open(f, "w"), separators=(",", ":"), allow_nan=False); print(f, f"{os.path.getsize(f) / 1e6:.2f} MB", len(N), "players", len(G), "games", len(L), "rows, through", out["upd"], {a: len(b) for a, b in out.items() if a in ("adv", "tadv", "inj", "lines", "def")})
def inj(sp, ti, abbr):
    f = f"data/injuries/espn/{sp}.json"; J = json.load(open(f)) if os.path.exists(f) else dict(at=0, rows=[]); o = [[r["player"], ti.get(abbr.get(r["team"], r["team"]), -1), r["status"], r["detail"][:40], r["back"], r["at"]] for r in J["rows"]]
    if sp == "nba" and os.path.exists("data/injuries/nba/latest.csv"):   # the league's own report wins for its games
        d = pd.read_csv("data/injuries/nba/latest.csv"); own = {k(r.player): [r.player, ti.get(abbr.get(r.team, r.team), -1), r.status, str(r.reason)[:60].replace("Injury/Illness-", ""), "", str(r.report_et)[:16]] for r in d.itertuples()}; o = [x for x in o if k(x[0]) not in own] + list(own.values())
    return dict(at=J["at"], rows=[x for x in o if x[1] >= 0])
P = lambda c, l, g, f="n1": (c, l, g, f)   # column, label, group, format: n0 n1 n2 = decimals, p = share shown as %, P = already a percent
NBA_ADV = [("player_advanced", [P("USG_PCT", "Usage", "Role", "p"), P("TS_PCT", "True shooting", "Shooting", "p"), P("EFG_PCT", "Effective FG", "Shooting", "p"), P("OFF_RATING", "Offensive rating", "Impact"), P("DEF_RATING", "Defensive rating", "Impact"), P("NET_RATING", "Net rating", "Impact"), P("PIE", "Player impact (PIE)", "Impact", "p"), P("PACE", "Pace", "Role"), P("AST_PCT", "Assist share", "Passing", "p"), P("AST_TO", "Assists per turnover", "Passing", "n2"), P("REB_PCT", "Rebound share", "Rebounding", "p"), P("OREB_PCT", "Offensive reb share", "Rebounding", "p"), P("DREB_PCT", "Defensive reb share", "Rebounding", "p"), P("AGE", "Age", "Role", "n0")]),
 ("player_track_possessions", [P("TOUCHES", "Touches", "Role"), P("TIME_OF_POSS", "Minutes with the ball", "Role"), P("AVG_SEC_PER_TOUCH", "Seconds per touch", "Role", "n2"), P("AVG_DRIB_PER_TOUCH", "Dribbles per touch", "Role", "n2"), P("PTS_PER_TOUCH", "Points per touch", "Role", "n2"), P("PAINT_TOUCHES", "Paint touches", "Role"), P("POST_TOUCHES", "Post touches", "Role"), P("ELBOW_TOUCHES", "Elbow touches", "Role")]),
 ("player_track_passing", [P("POTENTIAL_AST", "Potential assists", "Passing"), P("PASSES_MADE", "Passes made", "Passing"), P("PASSES_RECEIVED", "Passes received", "Passing"), P("SECONDARY_AST", "Hockey assists", "Passing", "n2"), P("AST_POINTS_CREATED", "Points from assists", "Passing")]),
 ("player_track_rebounding", [P("REB_CHANCES", "Rebound chances", "Rebounding"), P("REB_CHANCE_PCT", "Chances turned into rebounds", "Rebounding", "p"), P("REB_CONTEST_PCT", "Contested rebounds", "Rebounding", "p"), P("AVG_REB_DIST", "Average rebound distance, ft", "Rebounding")]),
 ("player_track_drives", [P("DRIVES", "Drives", "Shooting"), P("DRIVE_PTS", "Points on drives", "Shooting"), P("DRIVE_FG_PCT", "FG on drives", "Shooting", "p"), P("DRIVE_AST", "Assists on drives", "Passing", "n2")]),
 ("player_track_catchshoot", [P("CATCH_SHOOT_FG3A", "Catch and shoot 3s taken", "Shooting"), P("CATCH_SHOOT_FG3_PCT", "Catch and shoot 3P", "Shooting", "p"), P("CATCH_SHOOT_PTS", "Catch and shoot points", "Shooting")]),
 ("player_track_pullupshot", [P("PULL_UP_FGA", "Pull-ups taken", "Shooting"), P("PULL_UP_FG_PCT", "Pull-up FG", "Shooting", "p"), P("PULL_UP_FG3A", "Pull-up 3s taken", "Shooting"), P("PULL_UP_FG3_PCT", "Pull-up 3P", "Shooting", "p")]),
 ("player_shot_zones", [P("Restricted Area_FGA", "Shots at the rim", "Shot zones"), P("Restricted Area_FG_PCT", "FG at the rim", "Shot zones", "p"), P("In The Paint (Non-RA)_FGA", "Paint shots, not at the rim", "Shot zones"), P("In The Paint (Non-RA)_FG_PCT", "FG in the paint, not at the rim", "Shot zones", "p"), P("Mid-Range_FGA", "Mid-range shots", "Shot zones"), P("Mid-Range_FG_PCT", "Mid-range FG", "Shot zones", "p"), P("Corner 3_FGA", "Corner 3s taken", "Shot zones"), P("Corner 3_FG_PCT", "Corner 3P", "Shot zones", "p"), P("Above the Break 3_FGA", "Top and wing 3s taken", "Shot zones"), P("Above the Break 3_FG_PCT", "Top and wing 3P", "Shot zones", "p")]),
 ("player_scoring", [P("PCT_PTS_PAINT", "Points from the paint", "Scoring mix", "p"), P("PCT_PTS_2PT_MR", "Points from mid-range", "Scoring mix", "p"), P("PCT_PTS_3PT", "Points from 3s", "Scoring mix", "p"), P("PCT_PTS_FT", "Points from free throws", "Scoring mix", "p"), P("PCT_PTS_FB", "Points on fast breaks", "Scoring mix", "p"), P("PCT_AST_FGM", "Baskets that were assisted", "Scoring mix", "p")]),
 ("player_usage", [P("PCT_PTS", "Share of team points while on", "Role", "p"), P("PCT_FGA", "Share of team shots while on", "Role", "p"), P("PCT_REB", "Share of team rebounds while on", "Rebounding", "p"), P("PCT_AST", "Share of team assists while on", "Passing", "p")]),
 ("player_hustle", [P("CONTESTED_SHOTS", "Shots contested", "Defense"), P("DEFLECTIONS", "Deflections", "Defense"), P("SCREEN_ASSISTS", "Screen assists", "Passing"), P("BOX_OUTS", "Box outs", "Rebounding"), P("LOOSE_BALLS_RECOVERED", "Loose balls", "Defense", "n2")]),
 ("player_defend_overall", [P("D_FG_PCT", "FG allowed when defending", "Defense", "p"), P("PCT_PLUSMINUS", "FG allowed against normal", "Defense", "p")]), ("player_defend_3_pointers", [P("FG3_PCT", "3P allowed when defending", "Defense", "p")]), ("player_track_defense", [P("DEF_RIM_FG_PCT", "FG allowed at the rim", "Defense", "p")]),
 ("player_track_speeddistance", [P("DIST_MILES", "Miles run", "Role", "n2"), P("AVG_SPEED", "Average speed, mph", "Role", "n2")]), ("player_misc", [P("PFD", "Fouls drawn", "Scoring mix"), P("PTS_PAINT", "Paint points", "Scoring mix"), P("PTS_FB", "Fast break points", "Scoring mix")])]
PLAY = [("isolation", "Isolation"), ("prballhandler", "Pick and roll, ball handler"), ("prrollman", "Pick and roll, roller"), ("spotup", "Spot up"), ("transition", "Transition"), ("postup", "Post up"), ("handoff", "Handoff"), ("cut", "Cut"), ("offscreen", "Off screen"), ("offrebound", "Putbacks")]
def pbp_nba():   # this season's play by play, published daily
    C = ["game_id", "period_number", "shooter_player_name", "assist_player_name", "team_id", "home_team_id", "away_team_id", "home_team_abbrev", "away_team_abbrev", "is_field_goal", "is_made_shot", "is_free_throw", "points_attempted", "score_value", "shot_distance", "coordinate_x", "coordinate_y", "shot_family", "is_driving", "is_pullup", "is_step_back", "is_putback", "is_assisted", "is_clutch", "is_transition", "is_garbage_time", "possession_number", "offense_team_id", "is_second_chance_play", "type_text", "scoring_play", "is_turnover", "turnover_type_std"]
    p = "/tmp/sdv/play_by_play_2027.csv"
    if os.path.exists(p): return pd.read_csv(p, usecols=C, low_memory=False)
    import urllib.request; urllib.request.urlretrieve(SDV + "espn_nba_pbp/play_by_play_2027.parquet", "/tmp/nba_pbp.parquet"); return pd.read_parquet("/tmp/nba_pbp.parquet", columns=C)
B1 = lambda x: x.astype(str).str.lower().isin(["true", "1", "1.0"])
def nba_extra(N, pi, T, ti):
    C = "engine/data/context/2025-26/"; cols, V, CT, VT = [], {}, [], {}; gp = {}
    d = pbp_nba(); d = d[~d.shooter_player_name.isna() & (B1(d.is_field_goal) | B1(d.is_free_throw))].copy(); fg = B1(d.is_field_goal); d["fg"] = fg; d["mk"] = np.where(fg, B1(d.is_made_shot), pd.to_numeric(d.score_value, errors="coerce").fillna(0) > 0); d["pt"] = np.where(d.mk, np.where(fg, pd.to_numeric(d.points_attempted, errors="coerce").fillna(0), 1), 0)
    home = d.team_id == d.home_team_id; d["tm"] = np.where(home, d.home_team_abbrev, d.away_team_abbrev); d["op"] = np.where(home, d.away_team_abbrev, d.home_team_abbrev)
    for c in ("tm", "op"): d[c] = d[c].replace(ESPN)
    x, y, ds = d.coordinate_x.abs(), d.coordinate_y.abs(), pd.to_numeric(d.shot_distance, errors="coerce"); far = np.hypot(41.75 - x, y); ds = ds.fillna(far); three = fg & (d.points_attempted == 3); lay = d.shot_family.astype(str).str.contains("layup|dunk|tip", case=False)
    d["z"] = np.select([~fg, three & (x >= 33) & (y >= 21), three, lay | (ds <= 4), ds < 15], ["ft", "c3", "ab", "rim", "pnt"], "mid"); d["k"] = d.shooter_player_name.map(k); d["ix"] = d.k.map(pi); d["t"] = d.tm.map(ti); d["o"] = d.op.map(ti)
    Z = [("rim", "Rim shots", "FG at the rim"), ("pnt", "Short twos, 5 to 14 ft", "FG on short twos"), ("mid", "Mid-range shots", "Mid-range FG"), ("c3", "Corner 3s taken", "Corner 3P"), ("ab", "Top and wing 3s taken", "Top and wing 3P")]; flag = {c: B1(d[c]) for c in ("is_driving", "is_pullup", "is_step_back", "is_putback", "is_assisted", "is_clutch", "is_transition", "is_second_chance_play")}; q = d.period_number
    def build(key, sel, W, cc, ng, tm=""):
        def col(l, g, f, v):
            j = len(cc); cc.append([l, g, f])
            for a, b in v.items():
                if pd.notna(a) and pd.notna(b) and np.isfinite(b): W.setdefault(int(a), {})[j] = num(float(b))
        F = d[sel]; per = lambda s: s / s.index.map(ng); g1, g2, g3 = ("Shot zones", "Shot types", "When he scores") if not tm else (f"Shots {tm}", f"Shots {tm}", f"By quarter, {tm}"); suf = " allowed" if tm == "allowed" else ""
        for z, a, b in Z: e = F[F.z == z].groupby(key).mk.agg(["size", "sum"]); col((a + suf).replace(" taken allowed", " allowed"), g1, "n1", per(e["size"])); col(b + suf, g1, "p", (e["sum"] / e["size"]).where(e["size"] >= 10))
        for c, a in (("is_driving", "Drives to a shot"), ("is_pullup", "Pull-up shots"), ("is_step_back", "Step-backs")):
            e = F[F.fg & flag[c][F.index]].groupby(key).mk.agg(["size", "sum"]); col(a + suf, g2, "n1", per(e["size"])); col({"is_driving": "FG on drives", "is_pullup": "Pull-up FG", "is_step_back": "Step-back FG"}[c] + suf, g2, "p", (e["sum"] / e["size"]).where(e["size"] >= 10))
        col("Fast break points" + suf, g2, "n1", per(F[flag["is_transition"][F.index]].groupby(key).pt.sum())); col("Second chance points" + suf, g2, "n1", per(F[flag["is_second_chance_play"][F.index]].groupby(key).pt.sum())); e = F[F.fg & F.mk].groupby(key); col("Baskets that were assisted" + suf, g2, "p", flag["is_assisted"][F[F.fg & F.mk].index].groupby(F[F.fg & F.mk][key]).mean())
        for n, a in ((1, "1st"), (2, "2nd"), (3, "3rd"), (4, "4th")): col(f"{a} quarter points" + suf, g3, "n1", per(F[q[F.index] == n].groupby(key).pt.sum()))
        col("First half points" + suf, g3, "n1", per(F[q[F.index] <= 2].groupby(key).pt.sum())); col("Clutch points, season total" + suf, g3, "n0", F[flag["is_clutch"][F.index]].groupby(key).pt.sum())
    box, _ = hoops("espn_nba_player_boxscores", "player_box_2027", "abbreviation"); box["ix"] = box.name.map(k).map(pi); ng = box.groupby("ix").gid.nunique().to_dict(); tg = d.drop_duplicates(["game_id", "t"]).groupby("t").size().to_dict()
    build("ix", d.ix.notna(), V, cols, ng); build("t", d.t.notna(), VT, CT, tg, "taken"); build("o", d.o.notna(), VT, CT, tg, "allowed")
    A = d[d.fg & d.mk & d.assist_player_name.notna()].copy(); A["a"] = A.assist_player_name.map(k).map(pi); A = A.dropna(subset=["a", "ix"]); prs = A.groupby(["a", "ix"]).size(); AS = {}   # who sets up whom
    for (a, b), n in prs[prs >= 5].items(): AS.setdefault(int(b), [[], []])[0].append([int(a), int(n)]); AS.setdefault(int(a), [[], []])[1].append([int(b), int(n)])
    AS = {str(a): [sorted(x, key=lambda v: -v[1])[:6] for x in v] for a, v in AS.items()}
    def add(f, spec, key, tm=False):   # full tracking tables only exist for last season
        try: e = pd.read_csv(C + f + ".csv", low_memory=False)
        except Exception as z: print(f, repr(z)[:60]); return
        n = e.GP if "GP" in e else e.G if "G" in e else None
        for c, l, g, fm in spec:
            if c not in e: continue
            j = len(cols); cols.append([l, "Last season: " + g.lower(), fm, 1])
            for a, v, m in zip(key(e), e[c], n if n is not None else [99] * len(e)):
                if a is not None and pd.notna(v) and m >= 15: V.setdefault(a, {})[j] = num(float(v))
    pk = lambda e: [pi.get(k(x)) for x in e["PLAYER_NAME"]]
    for f, spec in NBA_ADV:
        if f not in ("player_shot_zones", "player_usage", "player_advanced", "player_misc"): add(f, spec, pk)
    add("player_advanced", [z for z in dict(NBA_ADV)["player_advanced"] if z[0] in ("OFF_RATING", "DEF_RATING", "NET_RATING", "PIE", "PACE")], pk)
    for f, l in PLAY: add(f"player_playtype_{f}", [P("POSS_PCT", f"{l}: how often", "Play types", "p"), P("PPP", f"{l}: points per play", "Play types", "n2"), P("PERCENTILE", f"{l}: better than", "Play types", "p")], pk)
    m = pd.read_csv(C + "matchups.csv", low_memory=False); m["mi"] = m.MATCHUP_TIME_SEC / 60 if "MATCHUP_TIME_SEC" in m else pd.to_numeric(m.MATCHUP_MIN.astype(str).str.split(":").str[0], errors="coerce"); m = m[m.mi >= 3].sort_values("mi", ascending=False); DF = {}
    for r in m.itertuples():
        a, b = pi.get(k(r.OFF_PLAYER_NAME)), pi.get(k(r.DEF_PLAYER_NAME))
        if a is None or b is None: continue
        h = DF.setdefault(a, [])
        if len(h) < 25: h.append([b, int(r.GP), round(float(r.mi), 1), num(float(r.PARTIAL_POSS)), int(r.PLAYER_PTS), int(r.MATCHUP_FGM), int(r.MATCHUP_FGA), int(r.MATCHUP_FG3M), int(r.MATCHUP_FG3A), int(r.MATCHUP_AST)])
    dn = lambda W, c: {str(a): [x.get(j) for j in range(len(c))] for a, x in W.items()}
    return dict(advcols=cols, adv=dn(V, cols), tadvcols=CT, tadv=dn(VT, CT), assist=AS, inj=inj("nba", ti, NBAT), **{"def": DF})
SDV = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
def sdv(tag, name):   # published copies of ESPN's box scores, updated daily
    p = f"/tmp/sdv/{tag}_{name}.csv"; return pd.read_csv(p if os.path.exists(p) else f"{SDV}{tag}/{name}.csv", low_memory=False)
def hoops(tag, name, abbr):
    d = sdv(tag, name); d = d[d.minutes.fillna(0) > 0].rename(columns=dict(game_id="gid", game_date="date", athlete_display_name="name", minutes="min", points="pts", rebounds="reb", assists="ast", three_point_field_goals_made="fg3m", three_point_field_goals_attempted="fg3a", field_goals_made="fgm", field_goals_attempted="fga", free_throws_made="ftm", free_throws_attempted="fta", offensive_rebounds="oreb", steals="stl", blocks="blk", turnovers="tov", fouls="pf", plus_minus="pm", athlete_position_abbreviation="pos")).copy()
    d["gid"] = d.gid.astype(str); d["team"] = d[f"team_{abbr}"]; d["opp"] = d[f"opponent_team_{abbr}"]; d["home"] = (d.home_away == "home").astype(int); d["start"] = d.starter.astype(bool).astype(int)
    if "pm" in d: d["pm"] = pd.to_numeric(d.pm.astype(str).str.replace("+", ""), errors="coerce")
    h = d[d.home == 1].drop_duplicates("gid"); a = d[d.home == 0].drop_duplicates("gid"); G = h[["gid", "date", "team", "opp", "team_score", "opponent_team_score"]].set_axis(["gid", "date", "home", "away", "hs", "as_"], axis=1); return d, G[G.gid.isin(a.gid)].copy()
def nba(old=False):
    cols = ["min", "pts", "reb", "ast", "fg3m", "fg3a", "fgm", "fga", "ftm", "fta", "oreb", "stl", "blk", "tov", "pf", "pm", "start"]; pos = pd.read_csv("engine/data/positions.csv", on_bad_lines="skip"); PM = {k(a): b for a, b in zip(pos.player, pos.pos) if b in ("G", "F", "C", "G-F", "F-G", "F-C", "C-F")}
    if old:
        d = pd.read_csv("engine/data/players_2025-26.csv", low_memory=False, dtype={"GAME_ID": str}); d = d.rename(columns=dict(GAME_ID="gid", GAME_DATE="date", PLAYER_NAME="name", TEAM_ABBREVIATION="team", MIN="min", PTS="pts", REB="reb", AST="ast", FG3M="fg3m", FG3A="fg3a", FGM="fgm", FGA="fga", FTM="ftm", FTA="fta", OREB="oreb", STL="stl", BLK="blk", TOV="tov", PF="pf", PLUS_MINUS="pm")); d["start"] = 0
        d = d[d["min"] > 0].copy(); d["home"] = d.MATCHUP.str.contains(" vs").astype(int); d["opp"] = d.MATCHUP.str[-3:]; now = set(pd.read_csv("engine/data/players_2026-27.csv", usecols=["PLAYER_NAME"]).PLAYER_NAME.map(k)); s = d.groupby(["gid", "team", "home"]).pts.sum().reset_index(); h, a = s[s.home == 1], s[s.home == 0]
        G = h.merge(a, on="gid", suffixes=("", "a")).rename(columns=dict(team="home_", teama="away", pts="hs", ptsa="as_")); G = pd.DataFrame(dict(gid=G.gid, home=G.home_, away=G.away, hs=G.hs, as_=G.as_)).merge(d[["gid", "date"]].drop_duplicates("gid"), on="gid"); G["sp"] = np.nan; G["tot"] = np.nan; G["x"] = ""; d = d[d.name.map(k).isin(now)]; d["pos"] = [PM.get(k(n), "") for n in d.name]
        return pack("nba", d, G, cols[:-1], {b: a for a, b in NBAT.items()}, old=True)
    d, G = hoops("espn_nba_player_boxscores", "player_box_2027", "abbreviation")
    for x in (d, G):
        for c in ("team", "opp") if x is d else ("home", "away"): x[c] = x[c].replace(ESPN)
    ok = set(NBAT.values()); G = G[G.home.isin(ok) & G.away.isin(ok)]; q = glines("nba"); I = {}
    for (dt, h, a), v in q.items(): I[(dt, NBAT.get(h), NBAT.get(a))] = v
    G["sp"] = [I.get((r.date, r.home, r.away), (np.nan, np.nan))[0] for r in G.itertuples()]; G["tot"] = [I.get((r.date, r.home, r.away), (np.nan, np.nan))[1] for r in G.itertuples()]; G["x"] = ""; d["pos"] = [PM.get(k(n)) or p for n, p in zip(d.name, d.pos)]
    pack("nba", d, G, cols, {b: a for a, b in NBAT.items()}, lines=dklines("nba"), extra=nba_extra)
NV = "https://github.com/nflverse/nflverse-data/releases/download/"
NF = dict(completions="cmp", attempts="att", passing_yards="pyd", passing_tds="ptd", passing_interceptions="int", sacks_suffered="sk", passing_air_yards="pay", passing_epa="pepa", carries="car", rushing_yards="ryd", rushing_tds="rtd", rushing_epa="repa", receptions="rec", targets="tgt", receiving_yards="recyd", receiving_tds="rectd", receiving_air_yards="ray", receiving_yards_after_catch="yac", receiving_epa="cepa", target_share="tsh", air_yards_share="ash", fantasy_points_ppr="fp")
def nfl(old=False):
    ys = (2023, 2024, 2025) if old else (2026,); D, GG = [], []; now = None
    if old: now = {k(n) for n in pd.read_csv(NV + "stats_player/stats_player_week_2026.csv", low_memory=False, usecols=["player_display_name"]).player_display_name}
    for y in ys:
        s = pd.read_csv(f"{NV}stats_player/stats_player_week_{y}.csv", low_memory=False).rename(columns=NF); s = s[s.position.isin(["QB", "RB", "WR", "TE", "FB"]) | (s[["att", "car", "tgt"]].fillna(0).sum(axis=1) > 0)]; p = pd.read_csv(f"engine/data/nfl/pbp_{y}_slim.csv.gz", low_memory=False)
        g = p.groupby("game_id").agg(date=("game_date", "first"), home=("home_team", "first"), away=("away_team", "first"), hs=("home_score", "max"), as_=("away_score", "max"), sp=("spread_line", "first"), tot=("total_line", "first"), roof=("roof", "first"), wind=("wind", "first"), temp=("temp", "first"), week=("week", "first")).reset_index().rename(columns=dict(game_id="gid"))
        g["sp"] = -g.sp; g["x"] = [f"Week {int(r.week)}" + (f", {r.roof}" if isinstance(r.roof, str) else "") + (f", {r.temp:.0f} degrees" if pd.notna(r.temp) else "") + (f", wind {r.wind:.0f} mph" if pd.notna(r.wind) else "") for r in g.itertuples()]; GG.append(g)   # nflverse spread_line is positive when the home team is favored; ours is the home team's spread
        z = p[(p.two_point_attempt.fillna(0) == 0)]; rz = z[z.yardline_100 <= 20]; a = rz[rz.receiver_player_id.notna()].groupby(["game_id", "receiver_player_id"]).size(); b = rz[(rz.rush_attempt == 1) & rz.rusher_player_id.notna()].groupby(["game_id", "rusher_player_id"]).size(); lr = z.groupby(["game_id", "receiver_player_id"]).receiving_yards.max(); lu = z.groupby(["game_id", "rusher_player_id"]).rushing_yards.max()
        key = list(zip(s.game_id, s.player_id)); s["rzt"] = [a.get(x, 0) for x in key]; s["rzc"] = [b.get(x, 0) for x in key]; s["lrec"] = [lr.get(x, 0) for x in key]; s["lrush"] = [lu.get(x, 0) for x in key]
        try:
            c = pd.read_csv(f"{NV}snap_counts/snap_counts_{y}.csv", low_memory=False); SN = {(g, k(n)): 100 * v for g, n, v in zip(c.game_id, c.player, c.offense_pct)}; s["snap"] = [SN.get((g, k(n)), np.nan) for g, n in zip(s.game_id, s.player_display_name)]
        except Exception as e: print("snaps", y, repr(e)[:80]); s["snap"] = np.nan
        D.append(s)
    s = pd.concat(D, ignore_index=True); G = pd.concat(GG, ignore_index=True); s = s.rename(columns=dict(game_id="gid", player_display_name="name", opponent_team="opp", position="pos")); s = s.merge(G[["gid", "date", "home"]].rename(columns=dict(home="hm")), on="gid"); s["home"] = (s.team == s.hm).astype(int)
    if old: s = s[s.name.map(k).isin(now) & (s[["att", "car", "tgt"]].fillna(0).sum(axis=1) > 0)]
    cols = ["snap", "att", "cmp", "pyd", "ptd", "int", "sk", "pay", "pepa", "car", "ryd", "rtd", "repa", "lrush", "tgt", "rec", "recyd", "rectd", "ray", "yac", "cepa", "lrec", "tsh", "ash", "rzt", "rzc", "fp"]
    for c in cols[1:]: s[c] = s[c].fillna(0)
    for c in ("tsh", "ash"): s[c] = (100 * s[c]).round(1)
    for c in ("pepa", "repa", "cepa", "fp"): s[c] = s[c].round(1)
    if old: return pack("nfl", s, G, cols, {b: a for a, b in NFLT.items()}, old=True)
    def extra(N, pi, T, ti):
        X, V, cols2 = "engine/data/nfl/context/2026/", {}, []; CT, VT = [], {}
        def put(ix, l, g, fm, vals, tm=False):
            c, W = (CT, VT) if tm else (cols2, V); j = len(c); c.append([l, g, fm])
            for a, v in zip(ix, vals):
                if a is not None and pd.notna(v): W.setdefault(a, {})[j] = num(float(v))
        def ngs(f, spec):
            d = pd.read_csv(X + f, low_memory=False); d = d[(d.season == d.season.max()) & (d.season_type == "REG") & (d.week == 0)]; ix = [pi.get(k(n)) for n in d.player_display_name]
            for c, l, g, fm in spec: put(ix, l, g, fm, d[c])
        ngs("ngs_rec.csv", [P("avg_separation", "Separation, yards", "Receiving", "n2"), P("avg_cushion", "Cushion, yards", "Receiving", "n2"), P("avg_intended_air_yards", "Average target depth", "Receiving"), P("avg_yac", "Yards after catch", "Receiving", "n2"), P("avg_yac_above_expectation", "Yards after catch over expected", "Receiving", "n2"), P("catch_percentage", "Catch rate", "Receiving", "P")])
        ngs("ngs_rush.csv", [P("rush_yards_over_expected_per_att", "Rush yards over expected a carry", "Rushing", "n2"), P("percent_attempts_gte_eight_defenders", "Carries against 8 in the box", "Rushing", "P"), P("avg_time_to_los", "Seconds to the line", "Rushing", "n2"), P("efficiency", "Yards run per yard gained", "Rushing", "n2")])
        ngs("ngs_pass.csv", [P("avg_time_to_throw", "Time to throw, seconds", "Passing", "n2"), P("aggressiveness", "Throws into tight coverage", "Passing", "P"), P("completion_percentage_above_expectation", "Completion rate over expected", "Passing", "n1"), P("avg_intended_air_yards", "Average throw depth", "Passing"), P("passer_rating", "Passer rating", "Passing")])
        d = pd.read_csv(X + "pfr_rec.csv").groupby("pfr_player_name").agg(dr=("receiving_drop", "sum"), bt=("receiving_broken_tackles", "sum")).reset_index(); ix = [pi.get(k(n)) for n in d.pfr_player_name]; put(ix, "Drops", "Receiving", "n0", d.dr); put(ix, "Tackles broken after a catch", "Receiving", "n0", d.bt)
        d = pd.read_csv(X + "pfr_rush.csv").groupby("pfr_player_name").agg(c=("carries", "sum"), b=("rushing_yards_before_contact", "sum"), a=("rushing_yards_after_contact", "sum"), t=("rushing_broken_tackles", "sum")).reset_index(); d = d[d.c >= 20]; ix = [pi.get(k(n)) for n in d.pfr_player_name]; put(ix, "Yards before contact a carry", "Rushing", "n2", d.b / d.c); put(ix, "Yards after contact a carry", "Rushing", "n2", d.a / d.c); put(ix, "Tackles broken on runs", "Rushing", "n0", d.t)
        d = pd.read_csv(X + "pfr_pass.csv"); g = d.groupby("pfr_player_name").agg(p=("times_pressured_pct", "mean"), b=("passing_bad_throw_pct", "mean"), n=("week", "size"), z=("times_blitzed", "sum")).reset_index(); g = g[g.n >= 3]; ix = [pi.get(k(n)) for n in g.pfr_player_name]; put(ix, "Dropbacks under pressure", "Passing", "p", g.p); put(ix, "Bad throws", "Passing", "p", g.b)
        d = pd.read_csv(X + "pfr_def.csv"); g = d.groupby("team").agg(n=("week", "nunique"), pr=("def_pressures", "sum"), bl=("def_times_blitzed", "sum"), mt=("def_missed_tackles", "sum"), tg=("def_targets", "sum"), yd=("def_yards_allowed", "sum")).reset_index(); FX = {"LAR": "LA", "GNB": "GB", "KAN": "KC", "NWE": "NE", "NOR": "NO", "SFO": "SF", "TAM": "TB", "LVR": "LV"}; ix = [ti.get(FX.get(t, t)) for t in g.team]; put(ix, "Pressures a game", "Defense", "n1", g.pr / g.n, 1); put(ix, "Blitzers sent a game", "Defense", "n1", g.bl / g.n, 1); put(ix, "Missed tackles a game", "Defense", "n1", g.mt / g.n, 1); put(ix, "Yards allowed a target", "Defense", "n2", g.yd / g.tg, 1)
        p = pd.read_csv("engine/data/nfl/pbp_2026_slim.csv.gz", low_memory=False); q = p[(p.play_type.isin(["pass", "run"])) & p.posteam.notna()]; g = q.groupby("posteam"); ix = [ti.get(t) for t in g.size().index]; ng = q.groupby("posteam").game_id.nunique(); put(ix, "Plays a game", "Offense", "n1", g.size() / ng, 1); put(ix, "Pass rate", "Offense", "p", g.qb_dropback.mean(), 1); put(ix, "Passes more than expected", "Offense", "P", g.pass_oe.mean(), 1); put(ix, "Yards a play", "Offense", "n2", g.yards_gained.mean(), 1)
        g = q.groupby("defteam"); ix = [ti.get(t) for t in g.size().index]; put(ix, "Plays faced a game", "Defense", "n1", g.size() / q.groupby("defteam").game_id.nunique(), 1); put(ix, "Pass rate faced", "Defense", "p", g.qb_dropback.mean(), 1); put(ix, "Passes faced, more than expected", "Defense", "P", g.pass_oe.mean(), 1); put(ix, "Yards a play allowed", "Defense", "n2", g.yards_gained.mean(), 1)
        z = q[q.yardline_100 <= 20]; dr = z.groupby(["posteam", "game_id", "qtr"]).size()   # red zone plays
        put([ti.get(t) for t in z.groupby("posteam").size().index], "Red zone plays a game", "Offense", "n1", z.groupby("posteam").size() / ng, 1); put([ti.get(t) for t in z.groupby("defteam").size().index], "Red zone plays faced a game", "Defense", "n1", z.groupby("defteam").size() / q.groupby("defteam").game_id.nunique(), 1)
        dn = lambda W, c: {str(a): [x.get(j) for j in range(len(c))] for a, x in W.items()}; J = inj("nfl", ti, NFLT)
        try:   # the official practice report beats ESPN's list
            d = pd.read_csv(NV + "injuries/injuries_2026.csv", low_memory=False); d = d[d.week == d.week.max()]; own = [[r.full_name, ti.get(r.team, -1), r.report_status if isinstance(r.report_status, str) else ("Didn't practice" if "Did Not" in str(r.practice_status) else "Limited in practice" if "Limited" in str(r.practice_status) else "Practiced"), str(r.report_primary_injury if isinstance(r.report_primary_injury, str) else r.practice_primary_injury).replace("nan", "").replace("Not injury related - ", ""), "", f"Week {int(r.week)}"] for r in d.itertuples()]; have = {k(x[0]) for x in own}; J["rows"] = [x for x in J["rows"] if k(x[0]) not in have] + own
        except Exception as e: print("nfl inj", repr(e)[:80])
        return dict(ctx="2026-12-29", advcols=cols2, adv=dn(V, cols2), tadvcols=CT, tadv=dn(VT, CT), inj=J)
    pack("nfl", s, G, cols, {b: a for a, b in NFLT.items()}, lines=dklines("nfl"), extra=extra)
def nhl(old=False):
    y = "2025-26" if old else "2026-27"; d = pd.read_csv(f"engine/data/nhl/logs_{y}.csv", dtype={"gid": str}); G = pd.read_csv(f"engine/data/nhl/games_{y}.csv", dtype={"gid": str}); nm = json.load(open("engine/data/nhl/names.json")); d["name"] = [nm.get(str(p), n) for p, n in zip(d.pid, d.name)]; full = {**dict(zip(G.home, G.hname)), **dict(zip(G.away, G.aname))}
    if old: d = d[d.pid.astype(str).isin(nm)]
    twin = d.groupby(d.name.map(k)).pid.nunique(); tw = set(twin[twin > 1].index)   # two players with one name (Sebastian Aho): add the team
    if tw:   # the busier scorer keeps the plain name, the other gets his team and position
        for n in tw:
            q = d[d.name.map(k) == n]; top = q.groupby("pid").toi.count().mul(0).add(q.groupby("pid")[["g", "a", "sog"]].sum().sum(axis=1)).idxmax()
            for p in q.pid.unique():
                if p != top: d.loc[d.pid == p, "name"] = [f"{a} {t} {o}" for a, t, o in zip(d[d.pid == p].name, d[d.pid == p].team, d[d.pid == p].pos)]
        print("same name:", tw)
    d = d.rename(columns=dict(g="goals")); cols = ["toi", "goals", "a", "sog", "blk", "hit", "ppg", "pm", "pim", "fo", "sv", "sa", "ga", "start"]
    for c in cols: d[c] = d[c].fillna(0) if c in d else 0
    q = {} if old else glines("nhl"); I = {(dt, k(h), k(a)): v for (dt, h, a), v in q.items()}; F = {t: k(n) for t, n in full.items()}; v = [I.get((r.date, F[r.home], F[r.away]), (np.nan, np.nan)) for r in G.itertuples()]; G["sp"] = [x[0] for x in v]; G["tot"] = [x[1] for x in v]; G["x"] = [e if e in ("OT", "SO") else "" for e in G.end]; ab = {k(n): t for t, n in full.items()}
    pack("nhl", d, G, cols, full, lines=None if old else dklines("nhl"), extra=None if old else (lambda N, pi, T, ti: dict(inj=inj("nhl", {**ti, **{n: ti[t] for t, n in full.items() if t in ti}}, {}))), old=old)
def college(sp):
    kt = lambda n: k(str(n).replace("State", "St").replace("St.", "St")); q = {(dt, kt(h), kt(a)): v for (dt, h, a), v in glines(sp).items()}
    if sp == "ncaab":
        d, G = hoops("espn_mens_college_basketball_player_boxscores", "player_box_2027", "display_name"); cols = ["min", "pts", "reb", "ast", "fg3m", "fg3a", "fgm", "fga", "ftm", "fta", "oreb", "stl", "blk", "tov", "pf", "start"]
        n = d.groupby("team").gid.nunique(); D1 = set(n[n >= 7].index); G = G[G.home.isin(D1) & G.away.isin(D1)]; d = d[d.gid.isin(G.gid)]   # lower division visitors show up once or twice
        v = [q.get((r.date, kt(r.home), kt(r.away)), (np.nan, np.nan)) for r in G.itertuples()]; G["sp"] = [x[0] for x in v]; G["tot"] = [x[1] for x in v]
        nm = d.groupby(d.name.map(k)).team.nunique(); tw = set(nm[nm > 1].index); a = d.name.map(k).isin(tw); mx = d.groupby(["name", "team"])["min"].sum(); big = mx.groupby(level=0).idxmax().to_dict(); d["name"] = [f"{x} {t}" if w and big.get(x, (0, t))[1] != t else x for x, t, w in zip(d.name, d.team, a)]
    else:
        d = pd.read_csv("engine/data/cfb/logs_2026.csv", dtype={"gid": str}); G = pd.read_csv("engine/data/cfb/games_2026.csv", dtype={"gid": str}).dropna(subset=["date"]); cols = ["att", "cmp", "pyd", "ptd", "int", "car", "ryd", "rtd", "rlong", "rec", "recyd", "rectd", "reclong"]; d = d[d.gid.isin(G.gid)]
        nm = d.groupby(d.name.map(k)).team.nunique(); tw = set(nm[nm > 1].index); w = d.assign(v=d.pyd + d.ryd + d.recyd).groupby(["name", "team"]).v.sum(); big = w.groupby(level=0).idxmax().to_dict(); d["name"] = [f"{x} {t}" if k(x) in tw and big.get(x, (0, t))[1] != t else x for x, t in zip(d.name, d.team)]
    G["x"] = ""; pack(sp, d, G, cols, {}, extra=lambda N, pi, T, ti: dict(inj=dict(at=0, rows=[])))
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; old = "--old" in sys.argv; bad = 0
    for sp, f in (("nba", nba), ("nfl", nfl), ("nhl", nhl), ("ncaab", lambda: college("ncaab")), ("ncaaf", lambda: college("ncaaf"))):
        if a and sp not in a: continue
        try:
            f(True) if old and sp in ("nba", "nfl", "nhl") else (f() if not old else None)
        except Exception as e: bad = 1; print("::warning::", sp, repr(e)[:300]); import traceback; traceback.print_exc()
