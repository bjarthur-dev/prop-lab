# Skeptic / correlation review of card_v1 (12/26 NBA)

Reviewer: skeptic panel seat. Data used: pregame_1228 / pregame_1340, pick6_1230 / pick6_1343, games_pregame_1228 / 1340,
slate1340.csv, data/pick6_mults/training.csv, engine/data/pick6_bands.json, data/injuries/nba/latest.csv (13:30),
data/box/nba/*.csv, Record/bets.csv, System/Lessons.md. No bets placed. Scratch outputs: slate1340_rawp.csv (slate with adj_p = raw_p).

## Ranked objections

### 1. MUST-FIX: every Pick6 partner sits on the 1.0/1.0 band edge, so 0.9x is a real risk
- Bands (engine/data/pick6_bands.json): LESS goes 0.9x when p_more < 0.474. The builder (pick6_promo_nba.py L70-76) keeps the highest-p
  LESS sides that are still predicted 1.0. In practice that means the sides just above the cut.
- p_more on the training definition (no DK, exact line, 13:40), with margin above the 0.474 cut: Thompson 0.473 (**below**), Wolf 0.474 (+0.000),
  Murray-Boyles 0.475, Bridges 0.477, Sharpe 0.477, Wagler 0.479, Edey 0.479, Joe 0.479, Miller ast 0.480, Risacher 0.481, Huerter 0.481.
  All 11 are within 0.7 pts of the cut.
- A DK-only classifier fitted on the same 61 rows puts its cut at 0.478. On that model Miller ast (DK 0.476) and Wagler (0.476) fall below, and Bridges (0.480) is on the edge.
- Training data: 64 rows from a single date (12/23); the fit is exact on 72% of rows. In the [0.474, 0.485) bucket, 3 of 7 rows had LESS < 1.0 (all threes; 0 of 4 non-threes).
  Every row in [0.46, 0.474) was 1.0/0.9 (5 of 5). The cut is a midpoint, so a side sitting right on it is about a coin flip.
- Impact of one partner at 0.9x: slip 1 +16.1% -> +4.5%, slip 2 +11.2% -> 0.0%, slip 3 -> -1.3%, slip 4 -> -1.7%, slip 5 -> -3.6%, slip 6 -> -5.3%.
- Fix: (a) In the builder, require p_more >= cut + 0.010 for a LESS partner, or compute EV with an expected multiplier. (b) Compute the band input
  with the training definition (DK excluded, exact line, >= 3 books), not fair.py's p. fair.py includes DK and uses a fit/ladder when there is no exact line (definition mismatch at L70-71).
  (c) Make the in-app multiplier check a hard gate: screenshot every partner and replace any 0.9x pick. Do not place first and check later.

### 2. MUST-FIX: Brandon Miller LESS 3.5 ast (slip 3) is no longer on the Pick6 board
- Miller assists is in pick6_1230 but missing from pick6_1343 and pregame_1340 (only Miller points 21.5 remains).
- Cause: fair.load (fair.py L62-68) keeps each book's last row per player-market. It only drops a row when that row is 90+ min older than the newest quote from *any* book.
  The 12:30 Pick6 row is 73 min old, so it survives. fair.load currently keeps **22 pulled Pick6 lines** from 12:30, including Oubre pts 13.5, Trae Young, Dyson Daniels, Zion reb and Quickley.
- The docstring (L14) says "Pick6 standard lines in the latest pick6 snapshot"; the code does not do that.
- Fix: in pick6_promo_nba.py L63, add `P6 = P6[P6.snap_et == P6.snap_et.max()]` (book == pick6), then rebuild slip 3. A pulled line can also mean news, so do not hand-add Miller back.

### 3. MUST-FIX: the partner edges (0.518-0.524) are within noise and inflated by best-of selection
- L75-76 keep each player's single best prop and side out of about 8 candidates, then search all combos of the top 15. That is a winner's-curse setup.
- Lessons 11-17: "Pick6 1x picks at ~52% (consensus) drifted to ~48-49% by tip ... treat <54% Pick6 edges as noise."
- With each partner shrunk 1.5 pts: slip 1 +12.8%, slip 2 +4.9%, slip 3 +3.5%, slip 4 +3.0%, slip 5 +1.0%, slip 6 -0.7%.
  With partners at 0.50: slips 3-6 land between -1.9% and +0.8%. Their EV rests almost entirely on the 2-pt partner edge.
- Fix: shrink regular-partner p by 0.015 (or require >= 0.53) before the EV and the min-EV test. On this card that cuts slips 5 and 6 and leaves 3 and 4 marginal.

### 4. MUST-FIX: the SGPx EV is inflated by leans (+19.0% claimed; about +12% at raw market p)
- Oubre U12.5 pts: raw 0.492 -> adj 0.502 from the generic points under lean (+0.01, leans.py). Raw DK value is 0.989, which is below 1.00 (slate tier C).
- Vucevic O10.5 pts: raw 0.508 -> adj 0.528 from the teammate_out lean. The trigger is Goga Bitadze (28-34 min, last played 12/19). ORL has already played 12/21 and 12/23 without him,
  and Vucevic's minutes jumped to 25-33, so the 10.5 line already prices the absence. The lean counts it twice.
  The rule "played in one of team's last 3 games" (price_slate.py) is too loose.
- Raw p: 0.492 x 0.504 x 0.508 = 0.126 (13:40 all-book consensus 0.124), not 0.134.
  At +632 that is EV +12.1% (+10.3% on the consensus). Break-even is **+555**, not +519; TAKE (+5%) is **+587** (+598 on the consensus), not +549.
- Re-run with adj_p = raw_p (slate1340_rawp.csv): the builder picks Flemings O11.5 + B. Miller O4.5 reb + Vucevic (+534, EV +11.1%), and 136 combos fall in the 3-pt band.
  The pick within the band is close to noise.
- Fix: for SGPx selection and thresholds use raw_p (leans have no SGPx-specific validation). Count teammate_out only when the absence is new today (the player appeared in the team's last game).
  **Take only if DK's pre-boost quote is >= +590.**

### 5. MUST-FIX: Murray-Boyles LESS 6.5 reb (slip 4) with Jakob Poeltl (TOR C) Questionable
- Box scores: CMB averages 7.0 reb without Poeltl (n=5, 60% over 6.5) and 5.0 with him (n=16, 31% over). If Poeltl sits, this LESS falls to roughly 45% or less.
- Slip 4 locks at 18:10 (NOP@BKN). TOR@ORL tips at 19:10, so Poeltl's status probably comes after lock.
- The builder excludes Q players but not the teammates whose role swings on them.
- Fix: replace CMB. Add a rule: no partner whose same-position or starting teammate is Q on the 13:30 report.
  Barrett LESS 19.5 (slip 5) has a mild version of the same exposure.

### 6. MINOR (but sets the SGPx take rule): correlation and DK pricing in IND@UTA
- The game has the slate's highest total, 232.5 (233.5 at 12:28), and a 2.5 spread (IND fav), so blowout risk is low.
- Oubre U pts and George U ast are both unders in the same game, so pace correlation is positive. With rho about 0.05-0.10 the pair's joint is 1.05-1.10x the product.
  DK's SGP engine prices that, so expect a quote **below +632** (my estimate +580-600; 0.92 was never measured on correlated same-direction pairs).
  Our true hit chance also rises by about the same factor, so it is roughly a wash. The decision belongs to DK's actual quote against the raw-p take (+587/+590).
- DK is the outlier against us on all 3 legs (DK no-vig on our side vs consensus): Oubre 0.470 vs 0.490, George ast 0.468 vs 0.501, Vucevic 0.476 vs 0.505.
  DK moved George ast -121/-109 -> -132/+100 by itself while the others stayed flat. Pinnacle is with us on George (U 0.515) and Vucevic (O 0.519) and near even on Oubre (U 0.494).
- History: SGPx joint at close was below the logged joint in 7 of 8 graded slips (#771, #793, #880, #881, #894, #898, #911 down; #934 up), about -3.5% relative. Legs picked for DK value lose about 0.5 pt each by tip.
- Markkanen Q: George assists average 7.8 with Lauri (58% over 7.5, n=12) and 6.2 without (27%, n=15). Markkanen OUT helps our U7.5.
  Markkanen IN is roughly what the price already assumes. This swing is in our favor, so no fix is needed. Nurkic (Q) is a 6-ast passer, so his status is a mild wild card.

### 7. MINOR: DET@CHI concentration across the Pick6 card
- 5 of 6 slips have a points-LESS leg in DET@CHI: Powell (1), A. Thompson (2), Jenkins (3), Joe (5), Huerter (6).
- The total moved 223.5 -> 225.5 between 12:28 and 13:40. One high-scoring game can sink five slips. Kelly sizes each slip as if it were independent.
- Fix: cap each game at 2 slips across the card in the builder.

### 8. MINOR: line movement 12:28 -> 13:40 (consensus at the exact line, our side)
| leg | 12:28 | 13:40 | move | DK 13:40 (our side) |
|---|---|---|---|---|
| Powell U22.5 | 0.530 | 0.577 | +4.7 (Pin -131 -> -161; only 1 book at 22.5) | n/a |
| Wolf U5.5 reb | .519 | .524 | +0.5 | .506 |
| Randle O18.5 | fit | fit | mains moved 21.5 -> 22.5 at 4 books (good) | n/a |
| A. Thompson U12.5 | .521 | .524 | +0.3 | .504 |
| Bridges U16.5 | .522 | .523 | +0.1 | .520 |
| **Jenkins U15.5** | .523 | .517 | **-0.6** (FD .532 -> .526, ESPN .52 -> .51, BetOnline .523 -> .51, BetRivers .515 -> .509; Pinnacle .530 unchanged, possibly stale) | .495 |
| Sharpe U9.5 | .520 | .522 | +0.2 | .515 |
| B. Miller U3.5 ast | .520 | .521 | +0.1 (but off the Pick6 board, see #2) | .524 |
| Murphy O16.5 | .531 | .531 | 0 (3 books; 6 at 17.5) | n/a |
| **Wagler U15.5** | .527 | .521 | **-0.6** | .524 |
| CMB U6.5 reb | .521 | .521 | 0 | .500 |
| Barrett U19.5 | .509 | .509 | 0 | .506 |
| Edey U7.5 reb | .510 | .520 | +1.0 | .514 |
| Joe U15.5 | .516 | .519 | +0.3 | .502 |
| Bane O19.5 | .517 | .518 | +0.1 | .504 |
| Risacher U12.5 | .518 | .518 | 0 | .513 |
| Huerter U9.5 | .517 | .518 | +0.1 | .510 |
| Oubre U12.5 | .490 | .490 | 0 | .470 |
| George U7.5 ast | .498 | .501 | +0.3 | .468 |
| Vucevic O10.5 | .506 | .505 | -0.1 | .476 |
- Against us: Jenkins and Wagler (-0.6 each). Without Pinnacle's possibly stale quote, Jenkins is about 0.513, which puts slip 3 near +8% before the other fixes.
- Powell: Pick6's own regular line moved 21.5 -> 20.5 (DK, Fanatics and WH also at 20.5). The promo CSV says regular_line 22.5, which does not match the snapshots.
  **Confirm the boost line still reads 22.5 in the app**; at 20.5 the LESS is about 50%. The market moving down is good for us at 22.5.
- DK sits below the consensus on our side for most partners (Thompson -2.0, CMB -2.1, Joe -1.7, Bane -1.4, Jenkins -2.2). Pick6 is DK's product, and per the 11-17 lesson the 1x partner edges shrink by tip.

### 9. MINOR: the $1 minimum stake overbets Kelly
- stake_for (L40): `max(1, min(cap, s))`. Slip 5 half-Kelly is $0.50 (full $1.00) and slip 6 is $0.37 (full $0.74), so slip 6 is staked **above full Kelly**.
- Log-growth at $1 for slip 6 is +0.0002 on the model p, and negative after the #3 shrink.
- Fix: skip a slip when half-Kelly < $0.75, or require EV >= 8% before the $1 floor applies.

### 10. MINOR: greedy promo order wastes the discount promos
- Boost coin flips (Bane 0.503, Barrett 0.509, Murphy 0.516) take partners first because of the 1.3x.
- Discount promos Booker 0.653, Coward 0.640, Siakam 0.635 and NAW 0.613 end up with NO SLIP. Booker plus two 0.52 partners at 6x is about +6%, which beats slip 6 (+5.3%) and is far more robust to partner shrink.
- Fix: replace the greedy pass (L112-121) with an assignment that maximizes total growth over promos x partner pairs.

### 11. MINOR: other builder checks
- OVER_HAIRCUT (pick6 L70-72): LESS = 1 - (p_over + 0.015) = raw no-vig under, and MORE = no-vig - 0.015. This matches fair.py ("unders get no credit"), so it is not a bug.
  It does tilt partner choice toward LESS by design. Research note (SickFade) supports the direction.
- No check that a partner isn't a promo player in another slip (an opposite-side exposure is possible). Not triggered today: Miller's promo had no slip.
- parlay_builder SGPx: pairs come only from rows with a team. Box abbreviations (D. Wolf, K. Wagler, C. Murray-Boyles) give NaN team, so those players can never be in the pair.
  Same-team correlated pairs are forbidden, although Lessons L30 names them as the SGP spot where DK's correlation can be wrong. The top-8/top-12 truncation is fine.
- The 0.92 SGP cut is a single constant for every pair type (L57). Log DK's actual quote against the estimate on every SGPx to calibrate it by correlation sign.

### 12. MINOR: historical calibration (Record/bets.csv)
- All settled Pick6 entries: n=97, 22 wins vs 25.4 expected (z -0.8, about 13% relative optimism, not significant). Real-money promo/gimme entries: n=23, 6 vs 6.1 (calibrated).
- SGPx/SGP real-money entries: n=15, 2 wins vs 2.0 expected. Profit comes from the boosts (+$24.4 on $12).
- Outcome samples are too small to prove overconfidence. The stronger signal is CLV: SGPx joints closed lower in 7 of 8, and Pick6 1x picks drifted 52 -> 48-49 (Lessons 11-17).
  Taken together that is about 0.5-1.5 pts of per-leg optimism on DK-value legs and 1x partners. Supports #3 and #4.

### 13. No issue: blowouts and back-to-backs
- No team is on a back-to-back: the 12/25 teams were BOS, DEN, GSW, LAL, MIA, MIN, NYK, OKC, PHI and SAS, and there were no 12/24 games.
- Spreads are all <= 5.5 except MEM@LAC 9. Wagler (LAC) U and Edey (MEM) U reb benefit slightly if starters sit. CHA@ATL is 5.5 (Miller). Nothing to change.

## Suggested card after fixes
- Slip 1 (Powell LESS 22.5 + Wolf): keep, but confirm Powell is still at 22.5 and Wolf shows 1.0x. Wolf is exactly on the cut; swap him for a partner with margin if possible.
- Slip 2 (Randle): keep only if Thompson shows 1.0x (he is below the cut on the training definition). Otherwise use the next partner.
- Slip 3: rebuild (Miller is off the board; Jenkins moved against).
- Slip 4: replace CMB (Poeltl Q).
- Slips 5 and 6: drop. They are at or below +1% after the shrink, negative with any 0.9x, and slip 6 is above full Kelly. Use the freed partners and $ on a discount-promo slip (Booker or Coward).
- SGPx: place only if DK's pre-boost quote is >= +590 (raw p). If it is lower, re-run parlay_builder on raw_p and take the best combo that clears its own raw-p TAKE.
