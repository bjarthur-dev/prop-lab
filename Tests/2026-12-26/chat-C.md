TEST_ID: consistency-1226
CHAT: C
ODDS_FILE: data/odds/nba/2026-12-26/pregame_0203.csv (0203)
INJURY_REPORT: 2026-12-26 02:00 ET official report (0200.csv) + Naz Reid OUT (user-confirmed; not on the report)
LEGAL_LEG_COUNT: 191 (DK sides at -150 or longer, Out players removed; 198 with Naz Reid's 7)
SLIP:
1. Nickeil Alexander-Walker | points | 22.5 | under | DK -109 | fair 0.528 | books 7 | game CHA@ATL
2. Cooper Flagg | points | 29.5 | under | DK -105 | fair 0.522 | books 7 | game PHX@DAL
3. Donovan Clingan | points | 10.5 | under | DK -113 | fair 0.529 | books 7 | game POR@WAS
EST_DK_TOTAL: +606
HIT_PROB: 0.146
EV_BOOSTED_AT_EST: +38.1%
BREAK_EVEN_PRICE: +419
TAKE_AT_PRICE: +443
STAKE_AT_EST: $3.21
KELLY_RULE_USED: Tier B, 0.75 Kelly on $95.33. Boosted cross-game parlay (Daily Workflow consistency rule 4), 40% boost, every leg 6+ books, SD <= 0.035, no adverse move since the 0150 pull. EV without leans is still +25.4%, so not tier D. Strict reading of rule 12 tier C (legs under 1.00 value before leans) would give $2.14.
RUNNER_UP: Ryan Kalkbrenner over 8.5 points +111 (0.486, 5 books) / Flagg under 29.5 points -105 / Clingan under 10.5 points -113, about +677, hit 0.134, EV +40.3%
RULES_CHECK: NBA 12/26 only PASS; standard parlay, not SGP/SGPx PASS; 3+ legs PASS (3); all different games PASS; every leg -150 or longer PASS (-109/-105/-113); total +400 or longer PASS (+606 est); max $5 PASS ($3.21); token selected before placing: USER TO DO; promo_check.py PASS
WHY_THIS_SLIP: The runner-up has the highest raw EV, but it is within 3% of this slip, and consistency rule 7 treats those as equal and picks the higher hit rate (0.146 vs 0.134); this slip also has 6+ books on every leg and no Questionable players. Naz Reid OUT removed his props and put Charlotte in the teammate-out lean, which is what lifts Kalkbrenner's over; the engine misses that because box scores list him as "R. Kalkbrenner", so it was matched by hand. All CHA@ATL prices predate the Reid news, so re-pull before placing.
