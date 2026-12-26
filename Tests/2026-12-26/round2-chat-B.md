TEST_ID: consistency-1226-r2
CHAT: B
ODDS_FILE: data/odds/nba/2026-12-26/pregame_0213.csv (0213)
INJURY_REPORT: 2026-12-26 02:00 ET (official NBA report, data/injuries/nba/latest.csv)
EXCLUDED: 18 Questionable: Anthony Davis, Kyshawn George, Grayson Allen, Rafael Castro, Lauri Markkanen, Jusuf Nurkic, Bennedict Mathurin, Karlo Matkovic, Jamison Battle, Jakob Poeltl, Jase Richardson, Noa Essengue, Patrick Williams, Caleb Wilson, Collin Gillespie, Tarik Biberovic, Tobi Lawal, Naji Marshall. The 64 Out players have no priced props, so none needed excluding.
BUILDER_COMMAND: python engine/parlay_builder.py /tmp/slate_B.csv --boost 0.40 --legs 3 --leg-min -150 --total-min 400 --max-stake 5 --bank 95.33 --exclude "Anthony Davis,Kyshawn George,Grayson Allen,Rafael Castro,Lauri Markkanen,Jusuf Nurkic,Bennedict Mathurin,Karlo Matkovic,Jamison Battle,Jakob Poeltl,Jase Richardson,Noa Essengue,Patrick Williams,Caleb Wilson,Collin Gillespie,Tarik Biberovic,Tobi Lawal,Naji Marshall" --top 5 (slate from: python engine/nba/price_slate.py data/odds/nba/2026-12-26/pregame_0213.csv --csv /tmp/slate_B.csv)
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
KELLY_RULE_USED: 0.5 Kelly; every leg has 6+ books, but all three are below 1.00 DK value before leans (0.974, 0.980, 0.996), so rule 4's 0.75 does not apply. Full Kelly $4.51.
RUNNER_UP: Nickeil Alexander-Walker under 22.5 points (-109) + Caleb Martin under 8.5 points (+101) + Ja Morant over 5.5 assists (-127) | +589 | hit 0.146 | EV +35.1%
RULES_CHECK: standard parlay, not SGP/SGPx: pass; 3+ legs: pass (3); all legs from different games: pass; every leg -150 or longer: pass (shortest -127); total +400 or longer: pass (+569); max wager $5: pass ($2.25); 12/26/2026 NBA games only: pass; one token, select before placing: manual step at placement
WHY_THIS_SLIP: Builder card used as-is. 13 legal combos were within 3.0 EV points of the best (+38.1%), and rule 7 picks the one with the highest hit probability, 0.154. The edge comes from the 40% boost plus the model's leans on the two unders, not from DK mispricing: no leg beats DK's price on raw consensus.
