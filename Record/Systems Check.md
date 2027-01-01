---
description: Daily automatic test of the whole system: bets, stats, prices, feeds, database, models.
---
# Systems check

`python engine/system_check.py`, 2027-01-01 00:41 ET. **17 of 18 passed.**

| area | test | result | detail |
|---|---|---|---|
| Bets | Every bet has its own number | pass | 1,135 bets, 0 numbers used twice |
| Bets | Past results match the box scores | pass | 614 checked and right, 0 wrong, 1 differ because DraftKings refunded them, 50 can't be fully checked from stored stats |
| Bets | Money adds up on each settled bet | pass | 278 real settled bets, 0 where the profit doesn't fit the result |
| Bets | Nothing left unsettled | pass | 6 open real bets, 0 from before yesterday |
| Stats | Player points add up to the final score | pass | 2,882 games checked, 16 don't add up |
| Stats | No box score line counted twice | pass | 0 repeats |
| Prices | Prop board makes sense | pass | 977 props on the board, 870 with a fair chance, 0 impossible values |
| Feeds | Prices and stats are fresh | pass | 8 of 8 up to date |
| Feeds | Cloud jobs are passing | pass | 100 jobs reporting, 0 failing |
| Database | Nothing left out | pass | 4,412 files, 0 not stored |
| Database | Row counts match the originals | **PROBLEM** | 3 tables differ |
| Models | Promo rules calculator passes its own tests | pass | promo_check selftest: all rules OK |
| Models | Fair chances come true | pass | 8,804 NBA props checks, 14,815 Bitcoin checks, 0 ranges clearly off |
| Models | Current models beat retrained ones | pass | Tested 1 days ago; 0 retrained versions did better |
| Saving | What you save in the app is backed up | pass | Last copied 3 hours ago: 10 bets, 38 tracked picks, 10 promos |
| Saving | No history has gone missing | pass | 4 record files and 116 days of picks checked against last week, 0 shrank |
| Models | New ideas can only get in by winning | pass | a real edge gets in: True / nothing gets in without one: True / a broken one is switched off: True |
| Models | The lab ran, and what's switched on is safe | pass | Ran 0 days ago, 32 ideas tested, 0 switched on |

## Player points add up to the final score

- ('ncaab', '2026-11-29', 'Dartmouth Big Green@App State Mountaineers 84-85, players 84-83')
- ('ncaab', '2026-11-04', 'Virginia Lynchburg Dragons@Morgan State Bears 58-95, players 58-93')
- ('ncaab', '2026-12-04', 'Merrimack Warriors@Siena Saints 75-78, players 72-78')
- ('ncaab', '2026-12-12', 'East Tennessee State Buccaneers@Jacksonville State Gamecocks 72-75, players 72-73')
- ('ncaab', '2026-12-13', 'Western Carolina Catamounts@Virginia Cavaliers 54-92, players 53-92')
- ('ncaab', '2026-12-20', 'New Haven Chargers@Boston College Eagles 46-82, players 46-80')
- ('ncaab', '2026-12-29', 'Yale Bulldogs@San Francisco Dons 61-77, players 61-74')
- ('ncaab', '2026-11-02', 'Chattanooga Mocs@Louisville Cardinals 70-84, players 67-84')
- ('ncaab', '2026-11-14', 'Lafayette Leopards@St. Bonaventure Bonnies 58-81, players 58-79')
- ('ncaab', '2026-11-14', 'Wofford Terriers@Queens University Royals 92-97, players 90-97')
- ('ncaab', '2026-11-18', 'UL Monroe Warhawks@LSU Tigers 67-79, players 67-68')
- ('ncaab', '2026-11-18', 'Kansas Jayhawks@West Virginia Mountaineers 86-82, players 84-82')

## Row counts match the originals

- bets: 1135 stored, 1139 in the file
- clv: 429 stored, 449 in the file
- game_lines: 11712 stored, 11958 in the file
