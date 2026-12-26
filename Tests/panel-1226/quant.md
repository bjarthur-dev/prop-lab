# Quant audit, card_v1 (12/26 NBA): independent re-price

Script: `Tests/panel-1226/audit.py` (it does not import fair.py, pick6_promo_nba.py or parlay_builder.py). Full output goes to `audit_out.json`.
Inputs: main markets come from each book's newest snapshot (pregame_1340 and pick6_1343, so effectively 13:43 for every book). Alts come from nbaalt_1341. Box scores are `data/box/nba/*.csv` plus `_fill`, deduped. DraftKings and Pick6 are left out of every consensus.
De-vig: multiplicative, weighted (Pinnacle 2, FanDuel 1.5, all other books 1). I also ran a power de-vig as a check. It moves partner LESS legs by only about +0.2 to +0.3 pt.

## Legs

| slip | leg | card p | my p | diff | flag | input behind the diff |
|---|---|---|---|---|---|---|
| 1 | Powell LESS 22.5 pts (boost) | 0.568 | 0.568 | +0.000 | **LINE** | normal model 0.432 over (mu 21.0, box sd 8.53 over 17 g) and alt 0.433 over (3 books) give the same number. **But the Pick6 standard board shows Powell at 20.5 (13:40/13:43; it was 21.5 at 12:30). The promo file says regular_line 22.5.** |
| 1 | Danny Wolf LESS 5.5 reb | 0.524 | 0.526 | +0.002 | | exact, 7 books |
| 2 | Randle MORE 18.5 pts (discount) | 0.676 | 0.723 | **+0.047** | **>3pt** | sd. With box sd 5.74 (27 g) the normal model gives 0.740 over and the alt ladder gives 0.707, so the average is 0.723. The card uses NB with var/mean 3.3, an implied sd of about 8.6. My script with sd 8.56 plus a 1.5 pt over haircut gives 0.672, which reproduces the card. The alt ladder's own implied sd is about 6.8, so the truth is probably about 0.69 to 0.70. |
| 2 | Ausar Thompson LESS 12.5 pts | 0.524 | 0.527 | +0.003 | | exact, 8 books |
| 2 | Miles Bridges LESS 16.5 pts | 0.523 | 0.523 | +0.000 | | exact, 7 books |
| 3 | Daniss Jenkins LESS 15.5 pts (boost) | 0.517 | 0.520 | +0.003 | | exact, 7 books |
| 3 | Day'Ron Sharpe LESS 9.5 pts | 0.522 | 0.523 | +0.001 | | exact, 8 books |
| 3 | Brandon Miller LESS 3.5 ast | 0.521 | 0.520 | -0.001 | **AVAIL** | **This line is not on the Pick6 standard board at 13:40 or 13:43. It was last seen at 12:30, and now it only shows up in the Pick6 alt ladder, which may pay a non-1.0x multiplier. The engine probably kept the 12:30 row: it was 73 min old, inside the 90-min stale guard.** |
| 4 | Trey Murphy III MORE 16.5 pts (boost) | 0.516 | 0.531 | +0.015 | **LINE** | The diff is fair.py's 1.5 pt over haircut, not a pricing disagreement. Only 3 books post 16.5. **The Pick6 standard line is 17.5 in all three snapshots, while the promo file says 16.5.** |
| 4 | Keaton Wagler LESS 15.5 pts | 0.521 | 0.521 | +0.000 | | exact, 6 books |
| 4 | Collin Murray-Boyles LESS 6.5 reb | 0.521 | 0.525 | +0.004 | | exact, 5 books |
| 5 | R.J. Barrett LESS 19.5 pts (boost) | 0.509 | 0.510 | +0.001 | | exact, 8 books |
| 5 | Zach Edey LESS 7.5 reb | 0.520 | 0.521 | +0.001 | | exact, 8 books |
| 5 | Isaiah Joe LESS 15.5 pts | 0.519 | 0.521 | +0.002 | | exact, 6 books |
| 6 | Desmond Bane MORE 19.5 pts (boost) | 0.503 | 0.519 | +0.016 | | the 1.5 pt over haircut |
| 6 | Zaccharie Risacher LESS 12.5 pts | 0.518 | 0.519 | +0.001 | | exact, 6 books |
| 6 | Kevin Huerter LESS 9.5 pts | 0.518 | 0.519 | +0.001 | | exact, 8 books |

No slip has two legs from the same game.

Promo legs that did not make a slip (my p vs card p): Booker 0.679 vs 0.653 (+2.6), Coward 0.652 vs 0.640 (+1.2), Siakam 0.676 vs 0.635 (**+4.1**), NAW 0.655 vs 0.613 (**+4.2**), B. Miller pts 0.616 vs 0.604 (+1.2), Gafford 0.518 vs 0.501, Ingram 0.515 vs 0.500 (2 books only), K. George LESS 0.494 vs 0.494.
Every gap of 3 pt or more has the same cause: box sd vs NB sd. With an NB-style sd, every card number reproduces to within 0.4 pt. The leftover +1.5 pt on exact MORE legs is the over haircut, which this audit's method does not apply.

## Slips

| slip | pays | card hit | my hit | card EV | my EV (±1 SE) | my EV with 1.5 pt over haircut |
|---|---|---|---|---|---|---|
| 1 | 3.9x | 0.298 | 0.299 | +16.1% | +16.4% ±5.5 | +16.4% |
| 2 | 6.0x | 0.185 | 0.199 | +11.3% | +19.5% ±6.5 | +19.5% (at Randle 0.70 it is about +15%) |
| 3 | 7.8x | 0.141 | 0.141 | +9.6% | +10.3% ±5.7 | +10.3% |
| 4 | 7.8x | 0.140 | 0.145 | +9.4% | +13.5% ±6.1 | +10.2% |
| 5 | 7.8x | 0.137 | 0.138 | +7.2% | +7.8% ±5.6 | +7.8% |
| 6 | 7.8x | 0.135 | 0.140 | +5.3% | +9.1% ±5.6 | +5.9% |

The half-Kelly stakes check out (slip 1: EV 0.161 / 2.9 x $95.33 / 2 = $2.64).

Line scenarios, if the app shows the current standard line rather than the promo-file line:
- Slip 1 with Powell LESS 20.5: p 0.481, EV **-1.4%**. With LESS 21.5: p 0.515, EV +5.7%.
- Slip 4 with Murphy MORE 17.5: p 0.485, EV **+3.6%**, which is below the +5% floor.
- Slip 3: if Miller 3.5 ast is no longer a standard line, replace that leg or drop the slip.

## 25% SGPx W5WKRZ

- DK prices are current: they are identical in pregame_1340 and pick6_1343. Oubre U12.5 +101, George ast U7.5 +100, Vucevic O10.5 -102.
- Est total = 2.01 x 2.00 x 1.98 x 0.92 = 7.32, or **+632**, which matches the card.
- Fair: Oubre U 0.492 (card 0.502), George U 0.504 (card 0.504), Vucevic O 0.509 (card 0.528). The card numbers are slate1340 `adj_p`, not `raw_p`. Vucevic has teammate_out=True, which adds 2.0 pt. Oubre LESS adds 1.0 pt (tier C adjustment). My numbers match `raw_p`.
- Hit: **0.126 (card 0.134)**. Boosted decimal 1 + 6.32 x 1.25 = 8.905. EV boosted **+12.4% ±5.9 (card +19.0%)**. Unboosted EV is -7.6%.
- Break-even is **+554 (card +519)**. The card's TAKE_AT_PRICE of +549 sits below my break-even: at +549, EV is about -0.8% without the teammate-out bump. Use take-at of about +580 or higher unless you trust the +2 pt Vucevic bump.
- Oubre (IND) and George (UTA) are opposing teams in the same game. Under/under there is mildly positively correlated through pace, so the independence assumption slightly understates the hit rate. DK will also price that correlation, so the real number is only known once the slip is built.

## Are the ~0.52 LESS partners real edges or noise?

- The cross-book SE on each partner is only 0.2 to 0.9 pt (cross-book sd 0.4 to 2.0 pt over 5 to 8 books). That understates the real error, because books copy each other. The SE I would attach is **about ±1.5 pt per leg**, mostly the consensus calibration error from market_backtest (1 to 2 pt), plus about 0.3 pt from the choice of de-vig method. For model-priced promo legs (Randle, Powell) use ±2 to 2.6 pt.
- So 0.52 is about 1.3 SE above 0.50. The lean toward LESS is real: unders are the juiced side across 6 to 8 books, and that matches the known over bias. But it is small. Picking the top LESS values out of about 250 Pick6 lines also adds a winner's curse of roughly 0.5 pt.
- **None of the partners is +EV on its own.** Break-even per leg is 0.577 at 2-pick 3x and 0.550 at 3-pick 6x. Partners are the cheapest filler, and the EV comes entirely from the promo leg (the 1.3x boost or the discount line). Every slip's EV SE (±5.5 to 6.5 pt) is about as large as the edge on slips 3, 5 and 6, so those slips are only about 1 to 1.5 SE positive. Slips 1, 2 and 4 are about 2 to 3 SE positive, provided the promo lines are confirmed on the app.

## Action items before placing
1. Confirm on the app that the **Powell LESS 22.5** promo is still at 22.5. The standard board shows 20.5, and at 20.5 slip 1 is -EV.
2. Confirm that the **Murphy MORE 16.5** promo line is 16.5. The standard board shows 17.5, and at 17.5 slip 4 falls under the 5% floor.
3. Confirm that **Brandon Miller 3.5 ast** is a 1.0x standard pick. It is missing from the 13:40 and 13:43 Pick6 boards.
4. SGPx: raise take-at to about +580, or accept that +549 only works if the Vucevic teammate-out bump is right.
