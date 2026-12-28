---
description: How a betting day runs end to end (what is automatic, what the user sends, what Claude does). Read at the start of any new chat.
---
> **12/28:** current rules live in [[DraftKings/START HERE]]. The consistency rules and review panel below still apply.

# Daily workflow

## Automatic (no one has to do anything)
| Time (ET) | What | Output |
|---|---|---|
| 7:07 AM | results.yml: box scores, autosettle, CLV, calibration, balance | Record/CLV.md, Record/Calibration.md, Record/Balance.md |
| 8:17 AM | morning settlement task | Record/<date> Review.md |
| hourly 11 AM-4 PM | injuries.yml: official NBA injury report | data/injuries/nba/latest.csv |
| 2:52 PM | afternoon card task: odds, scans, daily board, card | Inbox/Claude/<date> board.md, Slates/<date> card.md |
| 5:40-11 PM | closes.yml: closing lines every 10 min + injury report | data/odds/*/<date>/close_*.csv, status/injury_alerts.md |
| 6:17 PM | late update task: news + steam veto | late update on the card |

## What the user sends (new chat each day)
One line: **`/prop-lab-promo-night bal 85.70`** (balance from the DK header) + screenshots of every promo you got (Details/terms screen, not just the banner) + the Pick6 board if it's a Pick6 night. Any sport, any promo. Then placed-slip screenshots as bets go in (or My Activity), and live screenshots for live boosts.

The skill then: settles anything open from box scores, re-anchors balance, reads every promo's terms, pulls the right odds for that sport, prices each promo, builds slips, runs promo_check, gives exact stakes + minimum prices, and logs what you place.

## What Claude does
Skill `prop-lab-promo-night`: re-anchor balance, read the board/card, transcribe Pick6 multipliers + refit, read promo terms, price, build (ring builder / promo_check), exact-price stakes, log placed bets.

## Live boosts (in-game)
Send the live market screenshots (e.g. Game Leaders) + the score. Claude pulls `nbalive:player_points,player_threes,player_rebounds,player_assists` and runs `engine/live_leaders.py` (live box + live lines + DK prices -> share, EV, min price, stake). Predictions log to data/live_leaders/preds.csv; grade with `--grade data/box/nba/<date>.csv`.

## Multi-leg settlement
autosettle.py grades singles only. Pick6 entries, parlays and SGP(x) are graded leg by leg from data/box (see the settle snippet in the skill) and written with a csv patch; Pick6 wins are booked at the listed multiplier until the user's DK screen confirms the exact payout.

## Consistency rules (so every chat gives the same card)
1. One driver chat places bets. Other chats are checks only; paste their output into the driver, never place from two chats.
2. Every card is stamped with the odds-file timestamp it used. The newest pull wins; re-pull if the card is >30 min old or a line on the screen differs.
3. Fixed models, no ad-hoc refits: NBA = engine/nba/price_slate.py; NFL Pick6 = engine/pick6_nfl_scan.py (its SD table); live = engine/live_leaders.py. Exact-line consensus beats a fitted line when >=5 books post the exact line.
4. Fixed stakes by bet type: boosted singles/parlays 0.75 Kelly ONLY if every leg has 6+ books and is >= 1.00 DK value before leans, else 0.5 Kelly (this overrides per-leg tier tags); SGP/SGPx 0.5 Kelly; Pick6 promo slips via engine/pick6_promo_nba.py: half Kelly in whole dollars ($1-3), skip if full Kelly < $1, total Pick6 <= 10% of bank, max 2 slips per game (panel 12/26); gimme ring min(10, floor(cash)) x $1; bonus bets maximize value p*(D-1) among +EV-at-DK legs, no overlap with open bets.
5. Mandatory news check before final: official injury report / inactives for every player in the card (NBA PDF via nba_injuries.py; NFL: team inactives ~90 min pre-kick), plus weather for outdoor NFL.
6. Order of placement: gimme rings and anything locking earliest first; then boosts by tip time.
7. Selection, exact: enumerate ALL legal combos; keep those within 3.0 EV points of the best; pick the highest hit probability; then fewest 5-book legs; then fewest legs overlapping open bets. Do not eyeball this: run engine/parlay_builder.py (boosted parlays) and paste its card.
8. Candidate legs = price_slate.py output (player props). Game lines are not candidates until a game-line pricer exists.
9. Test results 12/26 consistency-1226: A and C matched the builder exactly; B deviated (skipped the rule-7 band, used 0.75 Kelly on lean-dependent legs, mixed in game lines). Rules 4/7/8 above were tightened because of it.

## Review panel (added 12/26, user: "whatever provides the best and most accurate answers")
Tools do the math; agents only check it. Never let agents debate prices.
1. Build: `engine/pick6_promo_nba.py D --promos data/pick6_promos/D.csv --bank X` (Pick6 promo slips; transcribe the Promos tab into the CSV first: player,stat,line,side,mult,kind,regular_line) and `engine/parlay_builder.py SLATE --sgpx --boost B ...` (SGP/SGPx tokens) or the default cross-game mode. Save to `Tests/panel-D/card_v1.md`.
2. Launch 4 sub-agents IN PARALLEL, each independent, each writing a file: NEWS (injuries/lineups for every card player + every Q/D player in those games, cited), RULES (every slip vs System/Promo Rules.md, arithmetic), QUANT (re-price every leg from raw odds WITHOUT importing fair.py/builders; flag >3 pt gaps), SKEPTIC (correlation, line movement, multiplier-band risk, builder bugs, history).
3. Objections must cite evidence (file, line, number, URL). Fix the TOOL, not the card, re-pull odds/injuries, rebuild card v2.
4. Round 2: one agent checks the fixes for overcorrection and returns final constants. Max 2 rounds; then the fixed rules decide.
5. Before placing: user confirms promo lines and 1.0x partner multipliers on the app (screenshot). Lines that moved since the promo CSV -> update CSV, rebuild.
