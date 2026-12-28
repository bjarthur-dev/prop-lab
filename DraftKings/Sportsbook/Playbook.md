---
description: DraftKings Sportsbook rules, tools and what the record says. Current rules; wins over older files.
---
# Sportsbook playbook

## What pays, from our own record
- **Boosted bets are the only sportsbook bets with a case.** Unboosted ones went 2 for 13 since December against 5 expected.
- **It is not proven yet.** Take out the best few wins and the sportsbook is about flat or down. Live numbers: [[DraftKings/Sportsbook/Record]].
- Backtest: 178,434 book prices over 60 dates. Betting DK props blind loses about 4.5% (unders) to 8% (overs).

## By promo type
| Promo | How to use it | Tool |
|---|---|---|
| Parlay boost | Cross-game legs, one per game. Better than an SGP boost of the same size (no same-game price cut) | `engine/parlay_builder.py SLATE.csv --boost B --legs N --total-min X --max-stake S --bank BAL` |
| SGP / SGPx boost | 2+ games with one same-game pair of opposing players | same, plus `--sgpx` |
| Single boost | Fair-priced leg near even money or longer | `engine/fair.py`, `engine/stake.py` |
| Live boost (Game Leaders) | At halftime, from live lines | `engine/live_leaders.py` |
| Super boost | Only if the boosted price beats the no-vig consensus | `engine/fair.py` |
| Bonus bet | +200 to +400 near fair | value = p x (D-1) |
| Bet & get, King of the Court | Price qualifier and reward together | [[Promo Rules]] |

Slate files: NBA `engine/nba/price_slate.py ODDS.csv --csv OUT.csv`; NFL `engine/nfl/price_slate_nfl.py DATE --csv OUT.csv`.

## How a leg gets priced
1. Fair chance = the other books' prices with their cut removed (Pinnacle x2, FanDuel x1.5, DK left out), at the exact line, 5+ books.
2. Boosted EV = p x (1 + (1 + boost) x (D - 1)) - 1.
3. The builder checks every legal combination, keeps those within 3 points of the best EV, then takes the one most likely to hit. SGPx uses raw prices, no leans.
4. Give the lowest acceptable price (+5% EV). Below it, pass.
5. DK's real SGPx price is what counts. The builder's estimate uses a 0.92 cut; log the real one each time (12/26 est +570, real +573; 12/28 est +601, real +626).

## Stakes
Half Kelly for SGP/SGPx. 0.75 Kelly for boosted singles and parlays when every leg has 6+ books and DK is at or better than fair; otherwise half. Exact cents, rounded down. A $10 max is a cap, not a target.

## Not bets (tracked on paper only)
- **Favorites -135 to -200 priced within 1 point of fair.** Looked good in the study (283 picks), but it was found by slicing the data many ways. It needs a fresh sample. First three flagged 12/27: Dosunmu won, Carter Bryant lost, Anunoby didn't play.
- Unboosted singles, alt-ladder overs near even money, anything past -200 (hits as often as priced, still loses to DK's cut).
