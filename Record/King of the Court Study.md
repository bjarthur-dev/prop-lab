---
description: How to pick King of the Court - who leads, how many people back him, and why the favorite pays so little. Read before any King of the Court pick.
---
# King of the Court study

`python engine/study_koc.py`. Leader model fitted on 2025-26 and checked on 2026-27. Crowd model from 95 payouts DraftKings posted for 14 nights (data/promos/koc_payouts.csv; pot / payout = backers).

## Does our chance to lead come true? (this season, not used for fitting)

| we said | it happened | players |
|---:|---:|---:|
| 0.4% | 0.4% | 1,671 |
| 3.2% | 4.2% | 267 |
| 6.9% | 4.5% | 155 |
| 14.3% | 13.0% | 87 |
| 25.3% | 31.0% | 42 |
| 41.1% | 48.9% | 15 |

Score 2.364, against 2.385 for the app's old spread (lower is better).

## Which pick is worth the most?

Every night of both seasons treated as a $1 million contest. Bonus bets counted at 68 cents on the dollar in the last column, before the cost of the $5 bet.

| pick | nights | we said | led | usual share | average bonus per night (90% range) | in cash terms |
|---|---:|---:|---:|---:|---:|---:|
| The most likely leader | 209 | 27.0% | 26.8% | $49 | $12 ($10 to $14) | $8 |
| Second most likely | 209 | 14.5% | 23.4% | $108 | $21 ($16 to $26) | $15 |
| Best value, any chance | 209 | 11.2% | 12.0% | $149 | $15 ($9 to $23) | $10 |
| Best value, 3%+ chance | 209 | 11.3% | 12.0% | $146 | $15 ($9 to $23) | $10 |
| Best value, 5%+ chance | 209 | 11.8% | 13.4% | $141 | $14 ($9 to $19) | $10 |
| Best value, 8%+ chance | 209 | 14.7% | 20.1% | $117 | $19 ($14 to $24) | $13 |

The payouts here come from the crowd model, which is typically off by a factor of about 1.9 either way for one player. The hit rates are real.
