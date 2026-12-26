TEST_ID: consistency-1226
CHAT: B
ODDS_FILE: data/odds/nba/2026-12-26/pregame_0201.csv (0201 ET; game lines from games_pregame_0201.csv)
INJURY_REPORT: 2026-12-26 02:00 AM ET (official NBA report)
LEGAL_LEG_COUNT: 239 (198 player-prop sides + 41 game-line sides at -150 or longer; 183 of them could be priced at 5+ books)
SLIP:
1. Cooper Flagg | points | 29.5 | under | DK -105 | fair 0.522 | books 7 | game Phoenix Suns@Dallas Mavericks
2. Nickeil Alexander-Walker | points | 22.5 | under | DK -109 | fair 0.528 | books 7 | game Charlotte Hornets@Atlanta Hawks
3. Donovan Clingan | points | 10.5 | under | DK -113 | fair 0.529 | books 7 | game Portland Trail Blazers@Washington Wizards
EST_DK_TOTAL: +606
HIT_PROB: 0.146
EV_BOOSTED_AT_EST: +38.1%
BREAK_EVEN_PRICE: +419
TAKE_AT_PRICE: +444
STAKE_AT_EST: $3.21
KELLY_RULE_USED: Tier B, 0.75 Kelly on $95.33 (full Kelly $4.28). 40% boost, cross-game parlay, every leg 6+ books with SD <= 0.035, no adverse move vs the 0150/0151 pulls. EV is still +25.4% with leans removed, so the edge is not lean-alone. Conflict to note: price_slate.py tags legs 1 and 2 tier C (value < 1.00 before lean); reading the rule that way gives 0.5 Kelly = $2.14.
RUNNER_UP: Flagg U29.5 pts (-105) + Alexander-Walker U22.5 pts (-109) + Scoot Henderson O1.5 threes (-111), est +612, hit 0.144, EV +38.1% (+27.8% with leans removed)
RULES_CHECK: NBA 12/26 games only PASS; standard parlay, not SGP/SGPx PASS; min 3 legs PASS (3); all legs different games PASS; every leg -150 or longer PASS (shortest -113); total +400 or longer PASS (est +606); max wager $5 PASS ($3.21); select token before placing: manual step; promo_check.py parlay_boost OK
WHY_THIS_SLIP: Highest-EV 3-leg combo of all priced legal legs. A 4-leg version adding Clippers ML showed +38.5%, but that is inside the 3% tie band and hits only 3.8% of the time, so the higher hit rate wins; the runner-up is also a tie and loses on hit rate. No leg is on the injury report (Questionable players were excluded because a void would leave 2 legs), and the 7 books per leg are 6 sportsbooks plus the Pick6 line, as price_slate.py counts them.
