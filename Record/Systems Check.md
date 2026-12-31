---
description: Daily automatic test of the whole system: bets, stats, prices, feeds, database, models.
---
# Systems check

`python engine/system_check.py`, 2026-12-31 15:58 ET. **14 of 14 passed.**

| area | test | result | detail |
|---|---|---|---|
| Bets | Every bet has its own number | pass | 1,135 bets, 0 numbers used twice |
| Bets | Past results match the box scores | pass | 614 checked and right, 0 wrong, 1 differ because DraftKings refunded them, 50 can't be fully checked from stored stats |
| Bets | Money adds up on each settled bet | pass | 278 real settled bets, 0 where the profit doesn't fit the result |
| Bets | Nothing left unsettled | pass | 6 open real bets, 0 from before yesterday |
| Stats | Player points add up to the final score | pass | 2,882 games checked, 16 don't add up |
| Stats | No box score line counted twice | pass | 0 repeats |
| Prices | Prop board makes sense | pass | 1,073 props on the board, 979 with a fair chance, 0 impossible values |
| Feeds | Prices and stats are fresh | pass | 8 of 8 up to date |
| Feeds | Cloud jobs are passing | pass | 99 jobs reporting, 0 failing |
| Database | Nothing left out | pass | 4,284 files, 0 not stored |
| Database | Row counts match the originals | pass | All counts match and the file is healthy |
| Models | Promo rules calculator passes its own tests | pass | promo_check selftest: all rules OK |
| Models | Fair chances come true | pass | 8,804 NBA props checks, 14,815 Bitcoin checks, 0 ranges clearly off |
| Models | Current models beat retrained ones | pass | Tested 0 days ago; 0 retrained versions did better |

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
