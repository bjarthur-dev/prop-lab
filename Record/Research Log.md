# Research Log — what we tested, how, and what survived

## Method (applies to every test)
1. Target = market miss: outcome − books' no-vig consensus. (The line already prices matchup/injuries/plan; we look only for where it is systematically wrong.)
2. Split by date into halves. A pattern survives only if both halves have the same sign.
3. Multiple-testing guard: measure the context effect BEYOND the base lean and require |z| ≥ 2.5 for NBA-size samples, or both halves within ~2 pts of each other and z ≥ 2.5 combined for NFL. Count how many cells were tested and how many would pass by luck.
4. Survivors enter Playbook rule 4 at HALF the measured size. Re-test monthly; drop if the sign flips.

## 2026-12-17
| test | cells | survivors | adopted |
|---|---|---|---|
| NFL base leans by stat (6,976 props) | 6 | rush att under, pass yds over, rush yds under (small lines), receptions under (lines ≥3.5) | yes (rule 4) |
| NBA base leans by market (18,740) | 5 | points under, small reb under; PRA faded | yes (rule 4) |
| DK-better-than-consensus singles (NBA) | 5 buckets | ≥2% edge: +15–27% ROI both halves, n=107 | tier C only |
| NFL context extra (spread/total/home/dome/form) | 63 | underdog RB rush yds −5.7 extra (z −2.6, halves −5.8/−5.5); underdog QB pass yds −12 (z −2.4, −14/−7.5); pick'em QB pass yds +10.8 (z 2.2, +7.8/+15.6) | underdog RB unders +0.04, underdog QB no over lean; pick'em QB not yet (n=106) |
| NBA context extra (spread/total/home/b2b/form/minutes) | 65 | none (0.8 expected by chance) | no |
| Own bet calibration (151) | 1 | predicted 31.0%, hit 28.5% | keep 3/4 Kelly |

## Queue (next experiments)
- NFL: opponent defense vs position (rolling allowed), carry/target share trend, wind ≥ 15 mph for pass yds, backup-RB promotion when starter out.
- NFL: zero-touch handling — rebuild calibration with team rosters so inactive (void) vs 0-touch (counts) is exact.
- NBA: line movement open→close as a predictor of the miss (Record/Line Movement.md had +0.67 continuation).
- NBA: teammate-out usage bumps (injury report) vs prop line.
- Pick6: log base vs paid multiplier on every win to model Extra Winnings by slate size and pick mix.
- Forward tracking: every logged bet stores spread, total, form gap, line move at placement (context columns) so our own results become test data.

## 2026-12-17 (round 3)
- Downloaded nflverse snap counts (GitHub) → exact void handling: a prop counts only if the player had ≥1 offensive snap. 6,898 of 6,976 lines kept; the zero-touch bias was small (78 lines).
- Clean base gaps confirm: pass yds over +4.5 (+4.6/+4.3), rush att under −7.0 (−6.1/−7.7), rush yds under −2.9, receptions/rec yds ≈ 0.
- Clean context (30 cells, ≈0.4 pass by chance; offense_pct excluded as look-ahead): underdog RB rush yds −6.1 extra (z −2.7) ✅; **WR/TE target share down ≥5 pts → rec yds over +11.5 extra (z 5.2, both halves)** ✅ = market overreacts to a 2-game dip; RB carry share up → rush yds over +6.5 (z 2.7, H2 only +0.9) ⚠️.
- Adopted in rule 4 at half size. Scripts: engine/nfl/calib_v2.py, engine/nfl/context2.py. Opponent-defense (rolling yards allowed) showed nothing (0 survivors).


## 2026-12-17 (round 4) NBA regular teammate (≥28 min) missing today
| market                         |   teammate_out |    n |   extra |     z |   H1 |   H2 |
|:-------------------------------|---------------:|-----:|--------:|------:|-----:|-----:|
| player_assists                 |              0 | 2181 |    -0.7 | -0.63 | -2.7 |  1.9 |
| player_assists                 |              1 |  552 |     2.7 |  1.26 |  5.6 |  0.5 |
| player_points                  |              0 | 3091 |    -1.1 | -1.23 | -2.7 |  0.9 |
| player_points                  |              1 |  832 |     4.1 |  2.38 |  5.1 |  3.4 |
| player_points_rebounds_assists |              0 | 1622 |    -1.7 | -1.36 | -4   | -0.3 |
| player_points_rebounds_assists |              1 |  523 |     5.2 |  2.39 |  7   |  4   |
| player_rebounds                |              0 | 2728 |    -0.3 | -0.31 | -1.3 |  1.1 |
| player_rebounds                |              1 |  729 |     1.1 |  0.61 |  2.8 | -0.3 |
| player_threes                  |              0 | 2120 |    -0.8 | -0.7  | -0.9 | -0.6 |
| player_threes                  |              1 |  569 |     2.8 |  1.35 |  6.7 | -0.2 |
Adopted: points/PRA over +0.02 when a >=28-min teammate is out; under lean skipped. Just under the z 2.5 bar, so small and tiebreaker-only.


## 2026-12-17 (round 5) NBA intraday move → miss at latest quote (13387 lines, same line early vs late, 4+ books, DK excluded)
| move (over prob, early→late)   |     n |   miss vs late |     z |   H1 |   H2 |
|:-------------------------------|------:|---------------:|------:|-----:|-----:|
| (-1.0, -0.04]                  |   331 |            0.1 |  0.03 | -0.9 |  1.5 |
| (-0.04, -0.015]                |  1388 |           -1.1 | -0.81 | -4.8 |  2.9 |
| (-0.015, 0.015]                | 10406 |           -1   | -2.13 | -0.9 | -1.3 |
| (0.015, 0.04]                  |   978 |            0.6 |  0.37 |  0.9 |  0.3 |
| (0.04, 1.0]                    |   284 |            2.5 |  0.86 |  4.7 | -0.5 |
Slope of miss on move: 0.289 (positive = moves keep going after our latest pull).

## 2026-12-17 (round 6) Pick6 lines vs books (NBA, 1,839 lines with outcomes)
- One-sided lines lose for the side offered: MORE-only → MORE 44.9% (both halves); LESS-only → LESS 44.1% (both halves). Pick6 appears to remove the side that would favor players. Adopted as rule 9b: skip one-sided regular picks.
- Pick6 line above the books' line by 0.5–1.5 → LESS 59.6% (halves 66.7/50.6). Already handled by pricing the exact line; rule 9b makes it explicit.
- Round 5 (intraday line moves): no continuation after the latest pre-tip quote (13,387 lines, z < 1 in every bucket). The late consensus is efficient; movement matters only for timing (bet before a move, not after).

- 2026-12-18: teammate-out lean now applies only to NEW absences (player appeared in one of his team's last 3 box scores). Long-term outs (e.g. Edwards, ~4 GP; Fox) are already in the market line. Caught by user.

## 2026-12-23: pipeline upgrades
- **Close snapshots were missing 12/21-12/23** (GitHub skipped the evening cron slots), so most bets had no CLV. New `closes.yml`: one evening job loops every 10 min, snapshotting games 0-25 min before tip, plus the official NBA injury report.
- **CLV on every ticket**: `engine/clv_tickets.py` grades singles, parlays, SGP/SGPx and Pick6 leg by leg (no-vig consensus at bet time vs last pre-tip snapshot). First pass 12/17-12/23: 51/72 tickets graded; Pick6 bets +3.0% mean CLV (71% beat close); DK multi-leg -4.7% (Curry-out move on #911 = -16%). Runs nightly in results.yml -> Record/CLV.md.
- **Official injury report**: `engine/cloud/nba_injuries.py` (NBA PDF every 15 min) -> data/injuries/nba/latest.csv; price_slate.py adds Out/Doubtful automatically and lists Questionables; status/injury_alerts.md flags open bet legs.
- **Promo checker**: `engine/promo_check.py` + `System/Promo Rules.md` encode the rules misread this month (SGPx needs a same-game pair, bet-and-get qualifier unboosted, gimme ring structure, KotC). Self-test runs in tests.yml.
- **Calibration**: `engine/calibration.py` -> Record/Calibration.md. DK unboosted 2/13 vs 5.0 expected (z -1.9, near flag); Pick6 9/47 vs 10.9 (z -0.7); boosted on target.

## 2026-12-23: how Pick6 sets multipliers (67 sides from 20 screenshots, data/pick6_mults/)
Fair P(MORE) at the exact Pick6 line (7-book no-vig) vs the multiplier pair shown (MORE/LESS):
| pair | n | fair P(MORE) range |
|---|---|---|
| 1.2 / 0.8 | 2 | 0.39 |
| 1.1 / 0.8 | 7 | 0.415-0.46 |
| 1.0 / 0.9 | 15 | 0.436-0.487 |
| 1.0 / 1.0 | 22 | 0.467-0.540 |
| 0.9 / 1.0 | 5 | 0.507-0.552 |
| 0.8 / 1.1 | 4 | 0.558-0.570 |
Working bands: <.41 -> 1.2/0.8; .41-.44 -> 1.1/0.8; .44-.485 -> 1.0/0.9; .485-.52 -> 1/1; .52-.555 -> 0.9/1.0; >.555 -> 0.8/1.1.
- Every boosted side's value (mult x p) lands at .45-.49: the multipliers remove the edge. The best regular Pick6 picks are 1x sides at the top of the 1/1 band (fair .52-.54) before the next step kicks in, and stale lines.
- Points and PRA lines were almost always 1/1 (set at the median); multipliers show up on rebounds/assists/threes, where half-point lines on low counts leave the two sides uneven.
- 14 blind predictions logged in data/pick6_mults/2026-12-23_predictions.csv for the user to check against the app.
- **Blind test (21:03):** 10 two-sided cards scored: 6 exact, 4 one step more extreme, 0 wrong direction. The tails go further than the first bands: fair P(MORE) <= ~.39 can be **1.3/0.7** (D. Murray, Z. Williams, Jokic 3PM; Braun at .380 stayed 1.2/0.8), and ~.57 can be **0.8/1.2** (Nembhard 3PM; C. Johnson .570 was 0.8/1.1). Overlap of +-1-2 pts = Pick6's own model differs slightly from the consensus.
- **One-sided "More only" cards** are a separate product priced stingier than the two-sided card for the same prop (Strus 4.5 reb: More-only 1x vs two-sided More 1.1x). Only use two-sided cards.
- Best side seen: **Nembhard LESS 1.5 3PM at 1.2x** (fair .432 x 1.2 = value .52); Jokic MORE 1.5 3PM 1.3x = .50. Still under the ~.55 per pick a 3-pick at 6x needs.
- **pick6_mults.py fit** (ordered step fit, 64 rows): cuts P(MORE) .373 | .402 | .461 | .474 | .545 | .552 -> 1.3/0.7, 1.2/0.8, 1.1/0.8, 1.0/0.9, 1/1, 0.9/1.0, 0.8/1.1; 70% exact, 97% within one step. Refit as screenshot batches are added.
- **pick6_ring.py**: gimme ring builder (same logic as 12/23 by hand) + promo_check; tonight's rebuild = 2.69 expected hits, passes checks.
