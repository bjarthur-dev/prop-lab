---
description: DraftKings Pick6 rules, tools and what the record says. Current rules; wins over older files.
---
# Pick6 playbook

## What pays, from our own record
- **Best return per dollar of the three sections,** but not proven: the 90% range since December still touches zero. Live numbers: [[DraftKings/Pick6/Record]].
- **Two nights made all of it:** 11/5 (+$63.67) and 12/26 (+$65.20). Everything else combined is slightly negative. On 12/26, seven entries needed Norman Powell under 22.5 and he scored 21. On 12/18 a similar night went 0 for 12.
- **Entries with no promo pick:** don't. The best regular pick is about 51% and a 3-pick needs 55% each. They are +$13.96 all time only because of one football night (12/17, +$17.74).

## By promo type
| Promo | How to use it | Tool |
|---|---|---|
| Gimme | Gimme + 2 picks from different games, $1 each, up to 10 entries, each pick used once. Enter these FIRST | `engine/pick6_ring.py` |
| Tag (discounted line, MORE only) / lightning (1.3x, either side) | NBA: many $1 slips, more on the strongest promo | `engine/pick6_promo_nba.py DATE --promos data/pick6_promos/DATE.csv --bank BAL --multi --promo-partners` |
| Same, NFL | Price each line exactly, multipliers read off the board | `engine/pick6_nfl_scan.py` |
| Winnings boost | 4 to 8 picks only; read its terms | `engine/pick6_mults.py scan` |

Before the NBA tool: copy the Promos tab into `data/pick6_promos/DATE.csv` (player,stat,line,side,mult,kind,regular_line).

## How the NBA card is built
1. Promo pick and partners priced from the sportsbooks at the exact line. Partners take a 0.5 point haircut.
2. Partners must be two-sided, predicted 1x with a point to spare, and not hurt by a questionable teammate.
3. Slips per promo by its best EV: 12%+ gets 5, 4%+ gets 3, 2%+ gets 1, under that none. $1 each.
4. All 3 players from different games. A partner in at most 2 slips. At most 6 slips may have promo picks from the same game (added 12/28: on 12/26, ten of 15 did).
5. 3-picks beat 2-picks slightly and 4+ picks lose at every size tested.
6. Total around 10% of the balance. 12/26 ran 18%, which worked but was too much.

## Limits
- One promo pick per entry, 2+ teams, one prop per player, one sport.
- **Seen 12/26:** after five 3-pick entries on Powell ($6), the app allowed only 2-picks with him. Exact rule unknown; screenshot the message next time. Put the best partners in the first slips.
- Every partner must show 1x in the app. At 0.9x, swap it.

## Spread test (practice cards, 12/26)
| Version | Slips | Expected | Actual |
|---|---:|---:|---:|
| A. Tiered (what we use) | 16 | +$1.13 | +$38.60 |
| B. Powell-heavy | 18 | +$1.74 | +$34.80 |
| C. Even spread | 27 | +$0.44 | +$18.00 |

One night, so it proves nothing yet. Add all three every promo night with `--tiers ... --shadow data/shadow/pick6_variants.csv` (A `0.12:5,0.04:3,0.02:1`, B `0.12:10,0.04:2,0.02:1`, C `0:3 --min-slip-ev -0.05`).

## The set builder (in the app since 1/1/2027)
The app plans every open tag and lightning promo as one set. It scores all 2 and 3 pick slips, allows for how much they share a player, and builds three sets: Win more often, Balanced, Bigger wins. Same rules as above: 2%+ slips only, 5 slips at most per promo player, a partner in 2 at most, partners from different games, about 10% of the balance.
- **2 or 3 picks:** nearly the same average profit, because partners are about 50% and a third one doubles the payout. 3-picks only add swing.
- **Payouts confirmed with a 1.3x promo pick:** 2-pick 3.9x (12/26), 3-pick 7.8x (12/29).
- **Hedging the main player:** slips on a second promo player lower the chance of losing it all, but they're usually worth only 2 to 3%, so they add little profit.
