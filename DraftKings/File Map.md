# File map

Every note and tool in the vault, by section. Built by `engine/sections.py` every morning. Nothing here was moved or deleted.

## Sportsbook

| file | what it is |
|---|---|
| `Record/Combo Correlations.md` | Combo Correlations (NBA, 2025-26 + 2026-27) |
| `Record/Favorites Study.md` | Favorites study (NBA props, DK prices vs our fair) |
| `Record/No Boost Study.md` | Tested whether Bitcoin contracts or DraftKings props can make money with no boost. Read before placing anything unboosted. |
| `Record/Promo Ledger.md` | Promo Ledger |
| `Record/Shadow/Price Edge Report.md` | Price-edge method: every qualifying leg, graded |
| `System/Boost Playbook.md` | Boost Playbook (from 159 real bets, Oct 26 – Nov 27, 2026) |
| `engine/alt_scan.py` | Alt-ladder scan: price every DraftKings alternate rung (points/rebounds/assists/threes) from the sharp main line + |
| `engine/cbb_alt.py` | College basketball: price every DraftKings moneyline / alt spread / alt total against the other books. |
| `engine/combo.py` | NBA same-game combos: true joint chance of 2+ legs vs DK's SGP price, using real correlations. |
| `engine/edge_grade.py` | Grade the PRICE-EDGE method on every qualifying leg the scans found, not only the ones placed. |
| `engine/edge_scan.py` | Price-edge scan: DraftKings prices that beat the sharp books' fair odds (no model needed). |
| `engine/game_grade.py` | Grade GAME LINES (spreads, totals, moneylines) for college basketball, NFL and college football against final scores. |
| `engine/game_scan.py` | Game-line edge scan (spreads, totals, moneylines) for any sport with bulk games files. |
| `engine/ledger.py` | One reader for Record/bets.csv, so no report can silently skip real bets again (12/28: 'placed' rows were invisible). |
| `engine/live_leaders.py` | Live "Game Leader" pricer (DK Most Points / Threes / Rebounds / Assists / PRA), any time during a game. |
| `engine/live_leaders_all.py` | Every game leader's real chance and the lowest DraftKings price worth taking with a 30% boost, from live lines. Needs /tmp/now.csv (player,pts,fg3m,re |
| `engine/nba/price_slate.py` | Price an NBA slate with Playbook v2 rules. Usage: |
| `engine/nfl/moonshot.py` | DraftKings Football Moonshot backtest on real play-by-play (nflverse 2026 pbp). |
| `engine/nfl/moonshot_sim.py` | Simulate DraftKings Football Moonshot on nflverse play-by-play. |
| `engine/nfl/price_slate_nfl.py` | NFL slate CSV in the price_slate format, so engine/parlay_builder.py works for NFL boosts. |
| `engine/nfl/rec_combo.py` | Receptions x receiving-yards combos (e.g. UNDER receptions + OVER yards): true joint chance vs DK's SGP price. |
| `engine/nfl/slate.py` | Price every game in an NFL nflx file with Playbook leans + context (multi-game version of tonight.py). |
| `engine/nfl/tonight.py` | Price an NFL nflx odds file with Playbook leans + context. Usage: python engine/nfl/tonight.py FILE HOME_FAV_PTS |
| `engine/parlay_builder.py` | Deterministic boosted-parlay builder: the same inputs always give the same card (consistency rules 3, 4, 7). |
| `engine/promo_ledger.py` | Promo ledger: boosted/promo bets vs plain bets, expected profit (stake x EV) vs actual, predicted vs actual hit rate. |
| `engine/study_favorites.py` | Where are we most accurate? Calibration of OUR fair price vs DK price buckets, NBA, from the raw odds archive. |
| `engine/study_favorites_btc.py` | Stress test of the one no-boost Bitcoin rule that survived: buy the side priced 80 to 90% with 1 to 4.5 hours left. Real asking prices, every month, n |
| `engine/study_noboost.py` | Can anything make money with no boost? Bitcoin contracts at DraftKings' and Kalshi's real costs, and DraftKings props taken the moment they look mispr |
| `engine/teammate_corr.py` | How NBA stats move together across players in the same game (teammates and opponents). |

## Pick6

| file | what it is |
|---|---|
| `Record/Pick6 Line Study.md` | Pick6 line study (NBA, 1839 Pick6 lines with outcomes, 2026-10-26–2026-12-12) |
| `System/Pick6 Plan.md` | Pick6 Plan — $30 → $60 |
| `engine/pick6_line_study.py` | Pick6 vs sportsbooks: when Pick6's line differs from the books' line (or offers only one side), how do MORE/LESS hit? |
| `engine/pick6_mults.py` | Pick6 multiplier model: learn how Pick6 maps fair P(MORE) to its multiplier pair, then price every side. |
| `engine/pick6_nfl_scan.py` | Price every Pick6 line in an NFL (or any yardage-type) slate at its EXACT Pick6 line. |
| `engine/pick6_promo_nba.py` | Deterministic Pick6 promo-slip builder (NBA). Same inputs -> same card, in every chat. |
| `engine/pick6_ring.py` | Build a Pick6 gimme ring (user rule 12/16) from a priced slate, validated by promo_check before it is shown. |
| `engine/pick6_scan.py` | Pick6 scan: price every DraftKings Pick6 standard (x1) line against the sharp sportsbook market. |
| `engine/pick6_true.py` | True over/under chance of every Pick6 line, from sportsbooks only. python engine/pick6_true.py NBA_pick6.csv NFL_nflx.csv [--csv OUT] |

## Predictions

| file | what it is |
|---|---|
| `Record/Predictions AI Test.md` | Can a trained model predict crypto? |
| `Record/Predictions Horizons.md` | Boosted crypto by time frame and coin |
| `Record/Predictions Opening Test.md` | Does the opening price help? |
| `Record/Predictions Price Zones.md` | Price zones with a 40% boost |
| `Record/Predictions Study.md` | Predictions study (crypto) |
| `Record/predictions.csv` |  |
| `Record/predictions_anchors.csv` |  |
| `engine/predictions_boost.py` | DraftKings Predictions: price a two-sided contract (crypto, sports, anything) with or without a profit boost. |
| `engine/study_predictions.py` | Can anything beat crypto prediction prices? Backtest on settled Kalshi contracts (same 60-second settlement as DraftKings). |

## Shared

| file | what it is |
|---|---|
| `Home.md` | Prop Lab — Home |
| `Markets/Market Intel.md` | Market Intel |
| `Record/Audit.md` | Audit (real money) |
| `Record/Balance.md` | Balance |
| `Record/Bankroll.md` | Bankroll (live pilot, Rules §9) |
| `Record/Best Range Study.md` | Which range is best? |
| `Record/Bet Log.md` | Bet Log |
| `Record/Bitcoin Long Timeline Study.md` | Tested whether our Bitcoin model beats the market from 30 minutes to 20 hours out, and which side to take with a boost. Read before trusting a model g |
| `Record/Bitcoin Model Study.md` | Our Bitcoin model |
| `Record/CLV.csv` |  |
| `Record/CLV.md` | Closing-line value |
| `Record/Calibration.md` | Calibration (settled real-money bets) |
| `Record/DK Sleeping Study.md` | Where DraftKings is asleep |
| `Record/Hypotheses.md` | Hypotheses: every idea, graded daily |
| `Record/Ideas Today.md` | Lines matching the lead ideas, 2026-11-09 |
| `Record/King of the Court Study.md` | How to pick King of the Court - who leads, how many people back him, and why the favorite pays so little. Read before any King of the Court pick. |
| `Record/Lab Report.md` | Every idea for better chances, how it does on days it never saw, and which ones are switched on. Rebuilt daily. |
| `Record/Line Calibration.md` | Line Calibration |
| `Record/Line Movement.md` | Line Movement |
| `Record/Live Chance Test NFL.md` | Live chance test (NFL props) |
| `Record/Live Chance Test.md` | Live chance test (NBA props) |
| `Record/Live Report.md` | Live results by method (real money) |
| `Record/Live Value Test.md` | Live value test |
| `Record/Live.md` | Live slips, 2026-11-15 |
| `Record/Market Backtest.md` | Market backtest (NBA props) |
| `Record/NBA Context Residuals.md` | NBA context residuals (market miss = over hit − books' over price, pts) |
| `Record/NFL Calibration v2.md` | NFL Calibration v2 (void-exact via snap counts) |
| `Record/NFL Context Residuals.md` | NFL context residuals (market miss = over hit − books' over price, in pts) |
| `Record/NFL Prop Calibration.md` | NFL Prop Calibration |
| `Record/Oddball and Timing Study.md` | Oddball and timing study |
| `Record/Pick Log Report.md` | Pick log report |
| `Record/Pick Strength Study.md` | What makes a DraftKings pick strong? |
| `Record/Promos.md` | Promos |
| `Record/Report Card 2027-01-01.md` | Report card, 1/1/2027 |
| `Record/Research 2026-12-17.md` | Research 2026-12-17 — which edges are real (time-split tests) |
| `Record/Research Log.md` | Research Log — what we tested, how, and what survived |
| `Record/Review Template.md` | Review — {{slate}} |
| `Record/Shadow/Game Lines Report.md` | Game lines (college basketball, NFL, college football), graded |
| `Record/Shadow/Shadow Report.md` | Shadow grading: every priced prop vs result and market |
| `Record/Shadow/Steam Report.md` | Steam method (sharp move >= 2 pts), graded |
| `Record/Slip Accuracy Study.md` | What makes a slip accurate, tested on 30,750 graded picks (12/31/2026). Read before adding any new "signal" to the app. |
| `Record/Stat Factors Study.md` | Tested whether form, streaks, matchup, rest and head to head beat the price (they mostly don't). Read before leaning on a stat trend. |
| `Record/Stat Sheet.md` | Our stat sheet (real money, since 2026-10-26) |
| `Record/System Health.md` | System health (2027-01-01 13:49 ET) |
| `Record/Systems Check.md` | Daily automatic test of the whole system: bets, stats, prices, feeds, database, models. |
| `Record/Timing Study.md` | When to place a promo slip and when to wait, from replaying 65 NBA and 30 NFL days price by price (12/31/2026). Read before changing the app's Place n |
| `Record/Training Report.md` | Do retrained models beat the ones in use, on days they never saw? Rebuilt weekly. |
| `Record/balance_anchors.csv` |  |
| `Record/bets.csv` |  |
| `Record/expenses.csv` |  |
| `Record/mechanism_tracker.csv` |  |
| `Record/promo_legs.csv` |  |
| `System/Afternoon Card Task.md` | Afternoon Card Task: the daily bet card |
| `System/App Sync.md` | How the Prop desk app and this vault stay in step. Read at the start of every promo chat and by the morning settlement. |
| `System/Bankroll Growth Plan.md` | Bankroll Growth Plan ($30, DraftKings + Pick6) |
| `System/Cloud Pipeline.md` | Cloud Pipeline: what runs with the laptop off |
| `System/Daily Workflow.md` | How a betting day runs end to end (what is automatic, what the user sends, what Claude does). Read at the start of any new chat. |
| `System/January Plan.md` | January plan (starts Sun 1/3/2027 10 AM ET, ends 1/31) |
| `System/Laptop Refresh Task.md` | Laptop NBA refresh: keep NBA data current without thinking about it |
| `System/Lessons.md` | Lessons from the data (study of 2026-11-02, covers 10-24 → 11-01) |
| `System/Live Feed Task.md` | Live feed task (prompt for "Prop desk live feed", trig_015VboDcqgTUiin4QoBMQQXX) |
| `System/Live Value.md` | Live value (built 1/1/2027) |
| `System/MLB Module.md` | MLB Module |
| `System/Master Prompt - NBA.md` | OKC vs DEN — Game-Prep Research File (Oct 22, 2026, tip 10:30 PM ET, ESPN) |
| `System/Master Prompt - NFL.md` | MASTER PROMPT — TNF: Patriots (4-2) at Bears (4-2), Week 7 |
| `System/Matchup Engine.md` | Matchup Engine v1: the "why" layer |
| `System/Math Engine.md` | prop-engine — the Section 11 probability engine |
| `System/Mechanism Tracker.md` | Mechanism Tracker v2 — how we test prop theories with zero money |
| `System/Morning Settlement Task.md` | Morning Settlement Task |
| `System/NBA Engine.md` | NBA Engine v1 |
| `System/NFL Engine.md` | NFL Engine v1.1 |
| `System/NFL Matchup.md` | NFL matchup layer v1 |
| `System/Perplexity Prompt.md` | Perplexity Prompt — the Scout |
| `System/Promo Rules.md` | Every promo rule we have learned (often the hard way). Read before building any promo slip; engine/promo_check.py enforces these. |
| `System/Research - Advanced NBA mechanisms.md` | Rebuild NBA props around volume, opportunity and minutes |
| `System/Research - Advanced NFL and MLB mechanisms.md` | Project volume first, then price the tails |
| `System/Research - Upgrade Report.md` | Rebuild Prop-Lab around enforcement, not more doctrine |
| `System/Researcher Prompt.md` | Researcher Prompt (reusable, any slate) |
| `System/Roles & Automation.md` | Roles & Automation — who does what |
| `System/Rules.md` | Betting Rules v2 (2026-11-16) |
| `System/Slate Playbook.md` | Slate Playbook — how the day changes the plan |
| `System/The Guide.md` | Beating the Books on Player Props: A Complete Research & Modeling Guide (NBA / MLB / NFL) |
| `System/Upgrade Roadmap.md` | Upgrade Roadmap |
| `Tests/2026-12-26/GRADE.md` | consistency-1226 grade (02:10 ET) |
| `Tests/2026-12-26/chat-A.md` |  |
| `Tests/2026-12-26/chat-B.md` |  |
| `Tests/2026-12-26/chat-C.md` |  |
| `Tests/2026-12-26/round2-chat-A.md` |  |
| `Tests/2026-12-26/round2-chat-B.md` |  |
| `Tests/2026-12-26/round2-chat-C.md` |  |
| `Tests/panel-1226/card_v1.md` | 12/26 card v1 (built 13:52 ET, odds 13:43, alts 13:41, pick6 13:42, injuries 13:30) |
| `Tests/panel-1226/card_v2.md` | 12/26 card v2 (odds 13:58, injuries 13:45) after round-1 panel fixes |
| `Tests/panel-1226/news.md` | NEWS review: 12/26 card v1 (checked about 13:45-14:05 ET) |
| `Tests/panel-1226/quant.md` | Quant audit, card_v1 (12/26 NBA): independent re-price |
| `Tests/panel-1226/round2.md` | 12/26 panel ROUND 2: were the round-1 fixes too strict? |
| `Tests/panel-1226/rules.md` | 12/26 panel: RULES review of card_v1.md |
| `Tests/panel-1226/skeptic.md` | Skeptic / correlation review of card_v1 (12/26 NBA) |
| `engine/app_board.py` | Everything the Prop desk app shows, in one small file. Runs after every odds pull (odds.yml). |
| `engine/app_card.py` | Today's written card for the app's Home page.  python engine/app_card.py -> data/app/card.json (today's or yesterday's Slates/*card*.md, newest day on |
| `engine/app_export.py` | Copy what the user saved in the Prop desk app into the vault, so it reaches the database and the training. |
| `engine/app_feed.py` | The newest prices, compressed to fit the app's database, so the phone updates without reloading.  python engine/app_feed.py -> data/app/board_doc.json |
| `engine/app_library.py` | What the app's Database page shows, cut from engine/out/prop_lab.db. Run after db_build.py and system_check.py. |
| `engine/app_record.py` | Results the Prop desk home page shows, from the real bet log.  python engine/app_record.py -> data/app/record.json |
| `engine/app_stats.py` | Stat files for the Prop desk app's Stats page and pick breakdowns. Runs in stats.yml every morning. |
| `engine/art/crew.py` |  |
| `engine/art/sdf.py` | A small clay renderer: shapes as distance fields, ray marched straight on, lit with a key, fill, rim and contact shade. Units are the app's 100 x 140  |
| `engine/audit.py` | Honest scoreboard of the real money. Writes Record/Audit.md (runs every morning in results.yml). |
| `engine/balance.py` | Running DK + Pick6 balance from the bet log, anchored to the last balance the user confirmed. |
| `engine/btc_past.py` | How often Bitcoin really closed above a target, three years of candles, grouped by what our model would have said. For the app's "past" check. |
| `engine/build_desk.py` | Joins the two sources into the one app the user opens: DraftKings/desk/index.html (main) + DraftKings/Predictions/chart/index.html (Bitcoin page). |
| `engine/calibration.py` | Predicted vs actual hit rate for settled real-money bets -> Record/Calibration.md. |
| `engine/cloud/app_live.py` | Live scores and Bitcoin market prices for the phone when the laptop is off (GitHub Actions, workflow phone.yml). |
| `engine/cloud/autosettle.py` | Fill actual/hit in Record/mechanism_tracker.csv from data/results (official box scores pulled by results.py). |
| `engine/cloud/btc_deep.py` | Longer Bitcoin contracts, in depth, to test our model where it is used alone (1 to 20 hours out). |
| `engine/cloud/btc_sources.py` | Probe public feeds the app might use -> data/predictions/sources.txt. Now: ESPN box scores for hockey and college. |
| `engine/cloud/cfb_logs.py` | College football player game logs from the published cfbfastR play by play (GitHub releases, about 120 MB, so only every few days). |
| `engine/cloud/index_check.py` | How closely can public exchange prices match the index DraftKings settles on (CF Benchmarks BRTI)? Read-only, no keys. |
| `engine/cloud/keeper.py` | Keeps DraftKings prices fresh all day (GitHub Actions, keeper.yml). GitHub's own timers run hours late, so this one long job watches the clock itself. |
| `engine/cloud/live_lines.py` | In-game prices for the app's Live value page (GitHub Actions, workflow phone.yml with what=lines). |
| `engine/cloud/live_plays.py` | Play-by-play of finished NBA games from ESPN's public JSON (no key), reduced to stat events, to test live prop chances. |
| `engine/cloud/live_samples.py` | Play-by-play of past seasons -> small training samples for the live win chance model (GitHub Actions, workflow train-live.yml). |
| `engine/cloud/live_track.py` | Live slip tracker (GitHub Actions, every ~15 min on game nights). Reads Record/slips/<date>.json, pulls live box |
| `engine/cloud/live_wall.py` | This season's play-by-play with the real clock time of every play, so saved live odds can be matched to the score they were posted at (GitHub Actions, |
| `engine/cloud/nba_box.py` | Cloud NBA box scores from API-NBA (api-sports.io, free plan: 100 requests/day). Replaces the laptop nba_api refresh. |
| `engine/cloud/nba_injuries.py` | Official NBA injury report -> data/injuries/nba/<date>/<HHMM>.csv + alerts for open bet legs. |
| `engine/cloud/nhl_box.py` | NHL box scores from the official NHL web API (api-web.nhle.com). Prints skater/goalie lines; changes nothing. |
| `engine/cloud/odds_snapshot.py` | Prop-odds snapshots from The Odds API (the-odds-api.com; NOT theoddsapi.com). Runs in GitHub Actions. |
| `engine/cloud/pred_data.py` | Public prediction-market data (read-only, no keys, never trades). Runs in GitHub Actions (predictions.yml). |
| `engine/cloud/pred_explore.py` | One-off look at what public prediction-market data is available (read-only, no keys). Writes data/predictions/explore.txt. |
| `engine/cloud/results.py` | Cloud results puller (runs in GitHub Actions; laptop not needed). |
| `engine/cloud/sport_logs.py` | Hockey player game logs for the app's Stats page. Runs in GitHub Actions (stats.yml); only fetches games it hasn't seen. |
| `engine/cloud/stream_check.py` | One-second test of the laptop app's Bitcoin feed. One curl per exchange stays open and asks once a second (--rate, URL ending in #[1-900]); Kalshi's o |
| `engine/clv_study.py` |  |
| `engine/clv_tickets.py` | Leg-level closing-line value for every logged bet (singles, parlays, SGP/SGPx, Pick6). |
| `engine/consensus_scan.py` | The only pick-based edge the backtest supports: one book priced 6%+ away from every other book at the SAME line. |
| `engine/crypto_side.py` | Which side of a DraftKings Bitcoin/Ethereum contract is priced better RIGHT NOW? Uses only numbers on the screenshot plus Kalshi's latest ladder. |
| `engine/daily_board.py` | Daily pre-slate board -> Inbox/Claude/<date> board.md (read this first in a new chat). |
| `engine/db_build.py` | One database for everything Prop-Lab has ever stored: engine/out/prop_lab.db (SQLite). Rebuilt from the vault every day by database.yml and kept as a  |
| `engine/fair.py` | One pricer for every slip (sportsbook parlay, Pick6, Betr). Replaces the ad-hoc Poisson scripts. |
| `engine/feed_wait.py` | Helper for the "Prop desk live feed" task: waits for new feed files from GitHub and says what to write to the app. |
| `engine/fit_over.py` | How far the app's chance for an over is off, by sport and market, from every graded pick in data/picks (pulled toward zero, so small samples barely mo |
| `engine/health.py` | System health check: is every data feed fresh, and will the free odds credits last the month? |
| `engine/hypotheses.py` | Every betting idea, graded the same way against every NBA prop line we have, every morning. |
| `engine/injury_flags.py` | Injury flags for the app's NBA props, from the official report (data/injuries/nba/latest.csv). |
| `engine/k_model_v0.py` |  |
| `engine/lab.py` | The lab: tries new ways to set every chance the app shows, and only lets one in when it beats the current way on days it never saw. Runs every morning |
| `engine/lab_selftest.py` | Do the lab's gates work? Plants a real edge, then breaks it. python engine/lab_selftest.py |
| `engine/leans.py` | Playbook v2 rule 4 as code. adjust(p_over, sport, stat, line, ctx) -> lean-adjusted p_over. |
| `engine/line_calibration.py` | Are the books' prices right? Joins every saved game-line snapshot (latest before kickoff) to final scores. |
| `engine/line_movement.py` | Line movement: does the side a line moves toward win more than the opening price said? |
| `engine/live_report.py` | Real-money results by method, after tool costs, plus the next-upgrade gate. |
| `engine/market_backtest.py` | Backtest the price-based strategy on every NBA prop we have snapshotted (not only the ones we bet). |
| `engine/mlb/k_model_v1.py` | MLB strikeout + outs model v1: plate-appearance-by-plate-appearance simulation with a pitch-count hook. |
| `engine/movers.py` | Today's NBA prop movers: implied mean (consensus, no-vig, normal approx) at the first vs latest snapshot. |
| `engine/nba/append_box.py` | Fill gaps in the NBA game logs from box scores Claude reads on the web (cloud, laptop off). |
| `engine/nba/backtest.py` | Walk-forward backtest on real logs (run on your PC after fetch.py):  python engine/nba/backtest.py |
| `engine/nba/common.py` |  |
| `engine/nba/config.py` | NBA engine v1 — every tunable in one place. Values marked (H) are heuristics to refit from the record. |
| `engine/nba/fetch.py` | Pull NBA player + team game logs for last and current season (run on your PC; needs: pip install nba_api pandas). |
| `engine/nba/fetch_context.py` | Matchup-context data from stats.nba.com (runs on the LAPTOP: stats.nba.com blocks cloud runners). |
| `engine/nba/matchup.py` | NBA matchup breakdown: the WHY behind a stat, then a context projection, then (last) the line. |
| `engine/nba/model.py` | NBA projection engine v1: minutes -> shrunk per-minute rates -> market-anchored team scaling -> joint simulation. |
| `engine/nba/price.py` | Price a props board against the projections and apply System/Rules.md (pass rule, blend, caps). |
| `engine/nba/run_slate.py` | Run the NBA engine for one date. From the vault root: |
| `engine/nba/scout_to_csv.py` | Turn the Scout's Job B (slate) and Job C (board) markdown files into CSVs the engine reads. |
| `engine/nba_context_residuals.py` | NBA context residual study. Market miss = over_hit - books' no-vig over price (data/market_bt.csv), |
| `engine/nba_move_study.py` | NBA: does intraday line movement (earliest vs latest pre-tip consensus at the SAME line) predict the market miss |
| `engine/nba_teammate_out.py` | NBA: when a regular teammate (avg >= 28 min over prior 5 games) is missing from today's box score, does the market |
| `engine/nfl/backtest.py` | Walk-forward NFL player-prop backtest (engine v1). Run from vault root: python engine/nfl/backtest.py [--sims 4000] |
| `engine/nfl/build_shares.py` | Build engine/out/DATE/nfl_shares.csv for a slate from nflverse pbp (v1.1 fitted weights). |
| `engine/nfl/calib_v2.py` | NFL prop calibration v2 — exact void handling via nflverse snap counts. |
| `engine/nfl/calibrate.py` | Fit NFL engine v1 team-level constants from nflverse pbp (regular season). Run from vault root: |
| `engine/nfl/config.py` | NFL engine v1 tunables. (H) = heuristic to refit on 2023-25 nflverse data; [S] = sourced (see Research - Advanced NFL and MLB mechanisms). |
| `engine/nfl/context2.py` | NFL context round 2: opponent defense vs stat, usage-share trend, wind. Strict test: effect beyond the stat's base miss, |
| `engine/nfl/context_residuals.py` | Context residual study: does game context explain where NFL prop prices miss? |
| `engine/nfl/fetch_context.py` | NFL matchup-context data from nflverse (works in the cloud; GitHub releases). Run after fetch_nfl.py. |
| `engine/nfl/fetch_nfl.py` | Download nflverse play-by-play (2023-2026) and save slim copies the engine/backtest needs. |
| `engine/nfl/matchup.py` | NFL matchup breakdown: the WHY behind a receiving / rushing line, line last. |
| `engine/nfl/model.py` | NFL engine v1: line -> plays -> script-aware pass rate -> dropbacks/rushes -> player shares -> simulated tails. |
| `engine/nfl/prop_calibration.py` | NFL prop calibration: are the books' no-vig prices right for NFL player props? |
| `engine/nfl/run_nfl.py` | Run NFL engine v1 for a date. From the vault root: |
| `engine/nfl/shares.py` | Player shares from nflverse pbp (shared by backtest.py and build_shares.py). Defaults fitted in the v1.1 backtest: |
| `engine/opportunity.py` | Opportunity report: WHY a stat should happen, per leg, for every sport. Stats come from opportunity: |
| `engine/pick_log.py` | The pick log: every DraftKings prop we have ever priced, from the first look to the last one before the game, with the other books, our fair chance, t |
| `engine/price_v0.py` |  |
| `engine/project.py` | Our own projections: what each player should finish with, worked out from box scores without looking at the prop price. |
| `engine/promo_check.py` | Promo-rule checker: validate slips against a promo's rules BEFORE sending them to the user. |
| `engine/prop_movement.py` | NBA prop line movement using implied means, so line changes count too. |
| `engine/regrade.py` | Check every settled bet in the database against the box scores we hold, leg by leg. Changes nothing. |
| `engine/sections.py` | Keeps the DraftKings/ hub current. Runs every morning in results.yml and after any logging. |
| `engine/settle_legs.py` | Settle multi-leg tickets (Pick6 entries, parlays, SGP/SGPx) leg by leg from official box scores. |
| `engine/shadow.py` | Shadow grading: score EVERY priced prop (not just bets) against the result and the market. |
| `engine/sims/p6more.py` |  |
| `engine/sims/p6robust.py` |  |
| `engine/sims/p6sim.py` |  |
| `engine/stake.py` | Penny-level stake sizing.  python engine/stake.py --bank 18.75 --p 0.1507 --odds 525 --boost 0.30 |
| `engine/stat_sheet.py` | Our own stat sheet: every real-money bet since the system started (2026-10-26), by venue, sport, type, boost and month, |
| `engine/steam_scan.py` | Steam scan: which side did the sharp books (Pinnacle/FanDuel devig) move toward between the day's first and latest snapshot, |
| `engine/study_ai_predict.py` | Can a trained model call Bitcoin better than a coin flip, or better than the market price? -> "Record/Predictions AI Test.md" |
| `engine/study_ai_side.py` |  |
| `engine/study_btc_long.py` | When our Bitcoin model and the market disagree on the longer timelines (30 minutes to 20 hours), who is right? And with a boost, which side should you |
| `engine/study_btc_model.py` | Our own Bitcoin chance model against the market. Is it good enough to fill in where Kalshi has no matching target, and does it add anything where it d |
| `engine/study_cut.py` | DraftKings' cut (how far the two sides' chances add past 100%) by sport and market, from every logged pick and game line. |
| `engine/study_dk_sleep.py` | Where is DraftKings asleep, and do our strict rules throw good props away? NBA main-line props, every DK side we ever snapshotted. |
| `engine/study_factors.py` | Do the stats people look at (form, streaks, matchup, rest, head to head) tell us anything the price doesn't already know? |
| `engine/study_horizons.py` | Do boosted crypto contracts hold up on longer time frames (2h, 4h, 20h) and on SOL/XRP/DOGE? -> "Record/Predictions Horizons.md" |
| `engine/study_koc.py` | King of the Court: who leads a night in points + rebounds + assists, how many people back him, and which pick is worth the most? |
| `engine/study_live_chance.py` | Live chance of an NBA prop: pregame fair price + what the player has so far + time left + score margin. Fit on the first half of the season, checked o |
| `engine/study_live_nfl.py` | Same live-chance test for NFL props (yards, catches, carries). Weeks split in half: fit early, test late. |
| `engine/study_live_value.py` | Does DraftKings' live price miss by enough to bet? Runs the whole test and sets the blend the app uses. |
| `engine/study_match.py` | Which contract is best for a trade match (reward paid win or lose)? Cost without the match by price, on settled Kalshi contracts at DraftKings-like co |
| `engine/study_oddball.py` | When DraftKings is the odd one out, who is right? And when is it worth waiting? NBA main props. |
| `engine/study_opening.py` | Does the OPENING price help once you know the CURRENT price? (12/30) -> "Record/Predictions Opening Test.md" |
| `engine/study_pairs.py` | Same-game pairs: which two props from one game hit together more (or less) than their chances multiplied? -> prints tables, data/pairs.json |
| `engine/study_picks.py` | What the pick log teaches: does the rating hold up, what happens to a price after we rate it, and do moves tell us anything new?  python engine/study_ |
| `engine/study_price_zone.py` | Which price zone is best with a 40% boost, at totals of 102 vs 104, by coin? -> "Record/Predictions Price Zones.md" (12/30) |
| `engine/study_ranges.py` | Which narrow range is best? Every 3-point band of the rating, fair chance and value, and odds bands, at the first look.  python engine/study_ranges.py |
| `engine/study_strength.py` | What makes a DraftKings pick strong? Does it matter how many books disagree with DK, and whether they agree with each other? |
| `engine/study_timing.py` | Place now or wait: replays every logged day price by price. python engine/study_timing.py  -> prints the tables in Record/Timing Study.md. The curve a |
| `engine/study_wait.py` | Wait or place now? Plays out simple rules on every past NBA day, one boost token a day. |
| `engine/system_check.py` | Does everything work as it should? Runs daily after the database is built (database.yml). |
| `engine/tracker.py` | Grade the zero-stake mechanism tracker.  python engine/tracker.py |
| `engine/train.py` | Retrain the numbers the app runs on and keep the new ones only if they win on days they never saw. |
| `engine/train_live.py` | Trains the live win chance model (home win, spread and total) from data/live_bt/samples_*.csv.gz and grades it on seasons it never saw. |

## Dated notes and data (kept in full)

| where | files |
|---|---:|
| Slates/ (every card, promo night and price sheet) | 105 |
| Record/ daily reviews | 71 |
| Inbox/Claude/ (daily boards, scout notes) | 85 |
| Tests/ (chat consistency tests, review panel) | 28 |
| data/odds/ (every odds snapshot) | 2,970 |
| data/box/ (official box scores) | 140 |
| data/shadow/ (graded study data) | 154 |
| data/injuries/ (official reports) | 671 |
| data/pick6_mults/ + data/pick6_promos/ (Pick6 boards) | 7 |
| data/predictions/ (quotes) | 12 |
