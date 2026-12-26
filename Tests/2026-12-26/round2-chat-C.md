TEST_ID: consistency-1226-r2
CHAT: C
ODDS_FILE: data/odds/nba/2026-12-26/pregame_0213.csv (0213 ET)
INJURY_REPORT: 2026-12-26 02:00 AM ET official NBA report (data/injuries/nba/latest.csv)
EXCLUDED: Naz Reid (CHA), ruled OUT per confirmed news update, passed with --out, sets teammate_out for CHA (he is not on the 02:00 report); 64 official Out/Doubtful players auto-removed by price_slate.py; all 18 Questionable: Anthony Davis, Kyshawn George, Grayson Allen, Rafael Castro, Lauri Markkanen, Jusuf Nurkic, Bennedict Mathurin, Karlo Matkovic, Jamison Battle, Jakob Poeltl, Jase Richardson, Noa Essengue, Patrick Williams, Caleb Wilson, Collin Gillespie, Tarik Biberovic, Tobi Lawal, Naji Marshall
BUILDER_COMMAND: python engine/parlay_builder.py /tmp/slate.csv --boost 0.40 --legs 3 --leg-min -150 --total-min 400 --max-stake 5 --bank 95.33 --exclude "Anthony Davis,Kyshawn George,Grayson Allen,Rafael Castro,Lauri Markkanen,Jusuf Nurkic,Bennedict Mathurin,Karlo Matkovic,Jamison Battle,Jakob Poeltl,Jase Richardson,Noa Essengue,Patrick Williams,Caleb Wilson,Collin Gillespie,Tarik Biberovic,Tobi Lawal,Naji Marshall"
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
KELLY_RULE_USED: 0.5 Kelly, because not every leg is >= 1.00 DK value before leans (all legs have 6+ books); full Kelly $4.51
RUNNER_UP: Nickeil Alexander-Walker under 22.5 points (-109) + Cooper Flagg under 29.5 points (-105) + Donovan Clingan under 10.5 points (-113) | +606 | hit 0.145 | EV +37.4%
RULES_CHECK: standard parlay, not SGP/SGPx: pass; min 3 legs: pass (3); all legs from different games: pass; every leg -150 or longer: pass (shortest -127); total +400 or longer: pass (+569 est); max wager $5: pass ($2.25); 12/26/2026 NBA games only: pass; one token, select before placing: user action, not checkable here
WHY_THIS_SLIP: It is the parlay_builder.py card used as-is: 10 combos were within 3.0 EV points of the best (+40.4%), and this one has the highest hit probability. The fair values include the saved leans; on raw consensus (0.508, 0.502, 0.557) the hit probability is 0.142 and boosted EV is +27.4%. The odds snapshot still listed Naz Reid props, so the CHA@ATL lines may not reflect his absence and should be re-pulled before any real bet.
