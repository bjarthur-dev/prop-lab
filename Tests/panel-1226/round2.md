# 12/26 panel ROUND 2: were the round-1 fixes too strict?

Built 14:07 ET from odds 13:58, Pick6 13:57, injuries 13:45. No bets placed. engine/ is untouched. All work is in Tests/panel-1226/:
- `pick6_promo_nba_r2.py`: a copy of engine/pick6_promo_nba.py with `--shrink --margin --qrule {team,direct,none} --qthresh --show-q --show-pool` added, plus a collision-safe team lookup.
- `parlay_builder_r2.py`: a copy of engine/parlay_builder.py with the same `--qrule` option.
- `r2_partner_backtest.py` (output in `.csv`, `r2_top15.csv`): checks how partner picks actually hit.
- `r2_q_impact.py` (output in `.csv`): teammate with/without splits for each Q player.
- `r2_card_run.txt`: full output of the final Pick6 run.

## Verdict on each round-1 fix

| Fix | Verdict | Why |
|---|---|---|
| Partners only from the newest Pick6 snapshot | AGREE | Pulled lines (Miller ast) must not come back. |
| MARGIN = 0.01 off the multiplier band edge | AGREE | It is the constraint that actually binds. A LESS partner now needs p_more >= 0.484, which caps raw LESS p at 0.516. That cap, not SHRINK, is the main reason partners are weak. |
| SHRINK = 0.015 on every partner | **DISAGREE: use 0.005** | The backtest below shows no 1.5-pt optimism. |
| Drop every partner on a team with a Q/D 20+ min regular | **DISAGREE in principle; same card today** | Replace with the direct rule below. The current code also has a name-collision bug (see Q1). |
| SGPx: drop every team with *any* Q/D player | **DISAGREE** | DAL is dropped because of Tobi Lawal: Doubtful, 5.8 min, missed 15 straight games. Use the same direct rule. The SGPx pick does not change. |
| Never stake above full Kelly | AGREE | |
| MAX_PER_GAME = 2 | AGREE | |
| SGPx selected on raw (no-lean) prices; take-at uses min(adj, raw) | AGREE | |
| Promo players never used as partners | AGREE | |

## Q1: teammate-Questionable rule

Box splits from `r2_q_impact.csv`, season data. dP = 0.40 x (mean without - mean with) x n_wo/(n_wo+5) / sd. That is the change in P(side) when the Q player's status flips, shrunk for small samples.

| Q player (min, games missed in a row) | Teammate stat on Pick6 | with -> without (n) | dP |
|---|---|---|---|
| Grayson Allen CHA (29.9, 0) | B. Miller pts | 18.4 -> 25.5 (20/4) | +0.131 |
| | Naz Reid pts | 16.5 -> 19.2 (22/4) | +0.070 |
| | B. Miller reb (SGPx) | 4.8 -> 4.0 (20/4) | -0.045 |
| Markkanen UTA (31.9, 0) | K. George ast | 7.8 -> 6.2 (12/15) | -0.125 |
| | K. George pts | 18.6 -> 21.5 | +0.106 |
| | Sensabaugh pts | 11.7 -> 13.6 | +0.069 |
| Nurkic UTA (21.4, 0) | Sensabaugh pts | 14.8 -> 11.3 | -0.120 |
| | K. George pts | 20.3 -> 20.1 | -0.004 |
| Gillespie PHX (27.5, **5**) | Booker pts | 24.1 -> 35.0 (23/5) | +0.266 |
| | Goodwin 3s | 1.7 -> 2.0 | +0.042 |
| | Dejounte Murray pts | 10.3 -> 10.4 (3/5) | +0.003 |
| Poeltl TOR (28.4, **3**) | Murray-Boyles reb | 5.0 -> 7.0 (16/5) | +0.122 |
| | Barrett ast | 4.6 -> 3.6 | -0.136 |
| | Barrett pts | 19.2 -> 18.4 | -0.028 |
| Battle TOR (23.9, 1) | Barrett pts | 19.1 -> 18.3 (15/3) | -0.020 |
| Lawal DAL (5.8, **15**) | (not a 20+ min regular; status quo is "out") | | |

Findings:
- Directly affected teammates move by 3 to 27 pts of probability. A partner's whole edge is about 1 to 2 pts. So for players whose own stat depends on the Q player, exclusion is right.
- Plenty of teammates barely move: Dejounte Murray pts, K. George pts vs Nurkic, Barrett pts vs Battle. Excluding the whole team is therefore too broad in principle.
- **It makes no difference today.** Under the direct rule the Pick6 card and the SGPx are identical to the team-rule versions. The only player the direct rule frees is Dejounte Murray pts, and he doesn't make a slip.
- **Bug in the round-1 code** (engine/pick6_promo_nba.py L64-79): it matches box-score names to odds names by initial+surname, across all teams. So "jgreen" (Josh Green, UTA) also blocks Javonte Green (DET), and "dpeterson" (UTA) blocks Drew Peterson (CHI). There are 28 such cross-team keys in the box data. The r2 copy fixes this by picking the box team that is actually playing in the leg's game.

**Recommended rule (deterministic):**
1. A Q/D player Y counts only if he averaged 20+ min over his last 10 appearances.
2. For each candidate leg X on Y's team, with X's stat s: compute dP as above from season box scores.
   - If n_with < 3 or n_without < 3, BLOCK.
   - If |dP| >= 0.02, BLOCK (either sign, because the market's price is a mix of both outcomes).
   - Otherwise allow.
3. If X can't be found in the box scores and his game includes Y's team, BLOCK.
4. Opponents of a Q player are not blocked (the splits can't be measured).
5. The same rule applies to Pick6 partners and SGPx legs.
6. Promo legs are not auto-blocked, but print a flag. Today's flags: Booker MORE (if Gillespie returns, adverse), Miller MORE (if Allen sits, favorable), K. George boost (Markkanen).

## Q2: SHRINK

Evidence (`r2_partner_backtest.py`): 22 Pick6 dates (10/26-12/25). Odds were frozen at the last Pick6 snapshot at or before 15:00, every standard line was priced the way the engine does it, and results were graded from box scores.

| Group | n | engine p | hit | gap |
|---|---|---|---|---|
| All 1.0x sides, off band edge | 2,808 | 0.492 | 0.500 | +0.8 |
| 1.0x, p in [0.51, 0.53) (today's partner range) | 293 | 0.513 | 0.529 | +1.6 (SE 2.9) |
| Top-15 per day (the builder's pool) | 326 | 0.511 | 0.525 | +1.3 (SE 2.8) |
| Top-10 per day | 220 | 0.513 | 0.518 | +0.5 (SE 3.4) |
| Ranks 1-3 per day (winner's curse check) | 66 | 0.516 | 0.470 | -4.6 (SE 6.1) |

- **Market backtest:** book unders hit about 1 pt above their no-vig price. On Pick6's own lines, fair over is 0.500 and overs hit 0.487.
- **bets.csv:** across all Pick6 entries, 22 wins vs 25.4 expected (z = -0.8). Real-money promo/gimme entries: 6 wins vs 6.1 expected (calibrated).
- **Lesson 11-17** ("52% drifts to 48-49%") rests on 3 legs.
- **Conclusion:** the pooled data says engine partner p is unbiased to about 1 pt conservative. The only negative cell is the top-3 ranks, at under 1 SE. A 0.5-pt winner's-curse allowance (the quant's estimate) is what the data supports. **SHRINK = 0.005.** The 0.015 setting is about 1 SE more pessimistic than the pool's measured result.
- **Is "no discount promo can make +5%" honest?** Mostly yes, but the reason is MARGIN, not SHRINK. With partners capped at a raw 0.516:
  - Booker at 0.656 x 0.516^2 x 6 gives +4.8% even at SHRINK 0. Coward, Siakam and NAW are lower still.
  - Only Randle clears: +7.7% at SHRINK 0, +5.6% at 0.005, under 5% at 0.0075 and above.
  - Caveat: the backtest uses today's fitted bands for past multipliers (the real past multipliers weren't logged).

## Q3: card under the recommended constants
`python3 Tests/panel-1226/pick6_promo_nba_r2.py 2026-12-26 --promos data/pick6_promos/2026-12-26.csv --bank 95.33 --after 14:00`
Constants: SHRINK 0.005, MARGIN 0.01, MAX_PER_GAME 2, qrule direct, qthresh 0.02, min EV +5%, full-Kelly floor.
```
CARD (2 slips, $3 total, cap $9 = 10% of bank):
1. $2 | 2-pick pays 3.9x | hit 29.3% | EV +14.5% | half Kelly $2.38 | lock 20:10 ET
     - Norman Powell LESS 22.5 points [PROMO boost x1.3] (0.576)
     - Jerami Grant LESS 11.5 points (0.509)
2. $1 | 3-pick pays 6.0x | hit 17.6% | EV +5.6% | half Kelly $0.54 | lock 17:10 ET
     - Julius Randle MORE 18.5 points [PROMO discount x1.0] (0.676)
     - Kevin Huerter LESS 9.5 points (0.511)
     - Ivica Zubac LESS 13.5 points (0.509)
```
Shrink sensitivity (same code):

| SHRINK | Slip 1 EV | Slip 2 |
|---|---|---|
| 0 | +15.6%, $3 | +7.7% |
| 0.005 | +14.5% | +5.6% |
| 0.0075 | +13.9% | dropped |
| 0.01 | +13.3% | dropped |
| 0.015 | +12.2% | dropped |

Slip 1 is robust. Slip 2 is marginal: about 1 SE positive, full Kelly $1.08, so the $1 stake is within the floor rule. The quant's estimate of Randle's fair (alt ladder 0.707, true probably 0.69-0.70) would put it at +7.7% to +9.2%. The engine's 0.676 is the fixed method.

Notes on the card:
- Powell LESS (CHI) and Huerter LESS (DET) are both points unders in DET@CHI, a mild positive correlation. That is within MAX_PER_GAME 2.
- Zubac (IND) is in IND@UTA, opposite Q players Nurkic and Markkanen. Opponents are not covered by the rule. If Nurkic sits, that leans slightly against Zubac LESS. Slip 2 locks at 17:10, likely before the Jazz announce their decisions.
- Stake rule conflict from the rules panel is still open: Daily Workflow rule 4 says flat $1, and slip 1 is staked $2. The user decides.

## Q4: SGPx (25% W5WKRZ)
The direct rule (`parlay_builder_r2.py --qrule direct`) gives the same pick as v2: Wagler O14.5 pts + Cam Spencer O6.5 ast (MEM@LAC) + Kingston Flemings O11.5 (ATL). Est +516, hit 0.145, EV +8.3%, take-at +498, $0.61. The band now holds 150 combos.
- **Band:** the top combos are equivalent. The pick beats runner-up 1 (Wagler + Spencer + **Vucevic** O10.5, +525, EV +9.5%) by 0.0006 in hit probability.
- **Haircut for known drift:** SGPx joints closed lower in 7 of 8 graded slips, about -3.5% relative (skeptic #6). That makes the hit 0.140, EV at +516 about **+4.3%**, break-even +492, and **+5% take-at +520**.
- **Dollar value:** about +$0.03 to +$0.05 expected at $0.61. The edge rests on a guessed 0.92 SGP cut.
- **Lock:** the Flemings leg tips 15:40, so the slip must be in by then, with Allen's status probably still open. Allen sitting is mildly favorable to an ATL over, so this isn't a big risk. The runner-up with Vucevic would lock at 19:10 and pick up Poeltl news (Poeltl out helps Vucevic).
- **Overlap with Pick6:** Spencer O ast (MEM) and Pick6 partner Grant LESS pts (MEM) are mildly negatively correlated, a small hedge, not a stack. They are different products, so no rule conflict. No other overlap.
- **Recommendation: SKIP unless DK's actual pre-boost quote is >= +520.** If it is, place $0.61 before 15:40. Optional rule change for the user to approve (not applied): in rule 7, compare hit probability at 3 decimals and break ties by the later earliest tip. That would pick the Vucevic combo (+525, EV +9.5%, locks 19:10, take-at with the drift haircut about +520).

## Q5: Powell line
Engine p for Powell LESS: 0.576 at 22.5, 0.513 at 21.5, 0.494 at 20.5.

| Powell line | Slip 1 EV with Grant (0.509) | Result |
|---|---|---|
| 22.5 | +14.5% | keep |
| 21.5 | +1.9% | no slip |
| 20.5 | -1.9% | no slip |

Slip 1 is **conditional on a screenshot showing the boost line at 22.5**. Pick6's regular line is 20.5, and the promo CSV's regular_line of 22.5 doesn't match the snapshots. If the screenshot doesn't confirm 22.5, re-run with `--exclude "Norman Powell"`, which gives one slip: $1 Randle MORE 18.5 + Huerter LESS 9.5 + Grant LESS 11.5, 6.0x, EV +5.6%, lock 18:10.

## Before placing (in order)
1. SGPx: get DK's quote by 15:30. Place $0.61 only if it is at least +520; otherwise skip.
2. Slip 2 (17:10 lock): confirm Randle's discount line is 18.5 and that Huerter and Zubac show 1.0x.
3. Slip 1 (20:10 lock): screenshot Powell at 22.5 and Grant at 1.0x. If the line isn't 22.5, use the fallback above.
4. Re-run if the injury report changes after 13:45.
