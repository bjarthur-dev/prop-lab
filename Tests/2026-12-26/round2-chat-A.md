TEST_ID: consistency-1226-r2
CHAT: A
ODDS_FILE: data/odds/nba/2026-12-26/pregame_0213.csv (0213 ET)
INJURY_REPORT: 2026-12-26 02:00 AM ET (official NBA report)
EXCLUDED: 64 Out/Doubtful removed automatically by price_slate.py; all 18 Questionable players excluded: Anthony Davis, Kyshawn George, Grayson Allen, Rafael Castro, Lauri Markkanen, Jusuf Nurkic, Bennedict Mathurin, Karlo Matkovic, Jamison Battle, Jakob Poeltl, Jase Richardson, Noa Essengue, Patrick Williams, Caleb Wilson, Collin Gillespie, Tarik Biberovic, Tobi Lawal, Naji Marshall
BUILDER_COMMAND: python3 engine/parlay_builder.py /tmp/slate.csv --boost 0.40 --legs 3 --leg-min -150 --total-min 400 --max-stake 5 --bank 95.33 --exclude "Anthony Davis,Kyshawn George,Grayson Allen,Rafael Castro,Lauri Markkanen,Jusuf Nurkic,Bennedict Mathurin,Karlo Matkovic,Jamison Battle,Jakob Poeltl,Jase Richardson,Noa Essengue,Patrick Williams,Caleb Wilson,Collin Gillespie,Tarik Biberovic,Tobi Lawal,Naji Marshall" (slate from: python3 engine/nba/price_slate.py data/odds/nba/2026-12-26/pregame_0213.csv --csv /tmp/slate.csv)
SLIP:
1. Nickeil Alexander-Walker | points | 22.5 | under | DK -109 | fair 0.528 | books 7 | game Charlotte Hornets@Atlanta Hawks
2. Cooper Flagg | points | 29.5 | under | DK -105 | fair 0.522 | books 7 | game Phoenix Suns@Dallas Mavericks
3. Ja Morant | assists | 5.5 | over | DK -127 | fair 0.557 | books 6 | game Portland Trail Blazers@Washington Wizards
EST_DK_TOTAL: +569
HIT_PROB: 0.154
EV_BOOSTED_AT_EST: +37.7%
BREAK_EVEN_PRICE: +394
TAKE_AT_PRICE: +417
STAKE_AT_EST: $2.25
KELLY_RULE_USED: 0.5 Kelly (rule 4: all legs have 6+ books, but every leg is below 1.00 DK value before leans); full Kelly $4.51
RUNNER_UP: Nickeil Alexander-Walker under 22.5 points (-109) + Caleb Martin under 8.5 points (+101) + Ja Morant over 5.5 assists (-127) | +589 | hit 0.146 | EV +35.1%
RULES_CHECK: standard parlay, not SGP/SGPx: PASS | min 3 legs: PASS (3) | all legs from different games: PASS (CHA@ATL, PHX@DAL, POR@WAS) | every leg -150 or longer: PASS (-109, -105, -127) | total +400 or longer: PASS (+569 est.) | max wager $5: PASS ($2.25) | 12/26/2026 NBA games only: PASS | token selected before placing: N/A (test, nothing placed)
WHY_THIS_SLIP: The builder found 13 legal combos within 3.0 EV points of the best (+38.1%) and this one has the highest hit probability, so it is the rule-7 pick. Nearly all of the EV comes from the 40% boost: no leg reaches 1.00 DK value before leans, which is why the stake is 0.5 Kelly. Morant is listed Available and the other two legs are not on the 02:00 AM ET injury report.
