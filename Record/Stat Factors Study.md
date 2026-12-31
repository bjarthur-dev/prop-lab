---
description: Tested whether form, streaks, matchup, rest and head to head beat the price (they mostly don't). Read before leaning on a stat trend.
---
# Stat factors study

`python engine/study_factors.py`, 17,249 NBA props over 49 days (2026-11-07 to 2026-12-29), DK's first price of the day. Each factor uses only earlier games. High = top fifth, low = bottom fifth. Price chance = the other books' no-vig chance of the over.

| Factor | Props | High: over hit vs price said | Low: over hit vs price said | Extra signal, points (95% range) | Betting that side at DK, no boost |
|---|---|---|---|---|---|
| Last 5 average against the line | 6,899 | 50.9% vs 51.5% | 46.8% vs 47.2% | -0.1 (-2.3 to +1.8) | -6.5% (-8.3% to -4.5%) |
| Hit rate over the last 10 | 9,461 | 50.5% vs 51.3% | 46.8% vs 47.1% | -0.5 (-2.7 to +1.8) | -6.9% (-8.7% to -5.0%) |
| Hit rate this season | 7,153 | 51.4% vs 52.2% | 45.6% vs 46.5% | +0.1 (-2.3 to +2.7) | -6.2% (-8.3% to -4.0%) |
| Last game against the line | 6,898 | 50.4% vs 50.3% | 45.1% vs 48.2% | +3.2 (+0.3 to +6.0) | -3.1% (-5.8% to -0.4%) |
| Hot or cold: last 5 against his season | 6,900 | 48.4% vs 49.1% | 48.7% vs 49.2% | -0.2 (-2.4 to +2.0) | -6.4% (-8.4% to -4.3%) |
| Won or lost 3 straight | 4,285 | 50.4% vs 51.0% | 47.7% vs 47.6% | -0.7 (-3.5 to +2.0) | -6.8% (-9.4% to -4.0%) |
| What the opponent allows | 6,903 | 48.6% vs 49.2% | 49.3% vs 49.2% | -0.7 (-3.0 to +1.7) | -6.9% (-9.2% to -4.6%) |
| Hit rate against this team | 4,024 | 50.8% vs 50.8% | 47.0% vs 48.2% | +1.3 (-2.2 to +4.6) | -4.7% (-8.0% to -1.6%) |
| Minutes going up | 6,903 | 47.9% vs 49.4% | 48.5% vs 49.2% | -0.7 (-3.8 to +2.6) | -7.0% (-10.0% to -3.9%) |
| Season average against the line | 6,898 | 53.3% vs 53.1% | 45.5% vs 46.6% | +1.3 (-0.9 to +3.5) | -5.2% (-7.1% to -3.2%) |
| Season median against the line | 6,899 | 53.5% vs 52.2% | 45.7% vs 46.9% | +2.5 (+0.5 to +4.6) | -3.8% (-5.7% to -1.7%) |
| Home game | 17,249 | 48.5% vs 49.3% | 49.1% vs 49.3% | -0.6 (-2.4 to +1.2) | -8.2% (-10.4% to -5.9%) |
| Second night of a back to back | 17,249 | 49.1% vs 49.3% | 48.8% vs 49.3% | +0.4 (-2.1 to +2.8) | -7.2% (-11.6% to -2.9%) |
| 3 or more days of rest | 17,249 | 48.1% vs 49.3% | 49.1% vs 49.3% | -1.0 (-2.9 to +1.1) | -8.8% (-11.8% to -5.7%) |

**Extra signal** is how much more the over beat its price in the high group than in the low group. If the range includes 0, the price already knew.
