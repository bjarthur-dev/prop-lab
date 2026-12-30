# Does the opening price help?

16,116 settled contracts, 2026-11-21 to 2026-12-28. Built by `engine/study_opening.py`.

## After a big move since the open

| type | time left | move since open | checks | price now | happened | gap | 90% range |
|---|---|---|---:|---:|---:|---:|---|
| 15-min | 10 min | up 10+ | 2,255 | 72.1% | 72.8% | +0.7 | -1.2 to +2.8 |
| 15-min | 10 min | down 10+ | 2,220 | 27.0% | 25.9% | -1.0 | -2.8 to +0.8 |
| 15-min | 10 min | little change | 1,297 | 49.8% | 51.3% | +1.5 | -1.1 to +4.1 |
| 15-min | 5 min | up 10+ | 2,061 | 78.5% | 78.4% | -0.1 | -1.8 to +1.6 |
| 15-min | 5 min | down 10+ | 2,165 | 20.8% | 20.3% | -0.5 | -2.0 to +0.9 |
| 15-min | 5 min | little change | 518 | 48.9% | 53.5% | +4.6 | +1.2 to +8.1 |
| hourly | 45 min | up 10+ | 2,033 | 72.2% | 72.3% | +0.1 | -2.8 to +2.7 |
| hourly | 45 min | down 10+ | 1,857 | 27.9% | 27.0% | -0.9 | -3.8 to +2.0 |
| hourly | 45 min | little change | 2,102 | 49.2% | 47.2% | -1.9 | -4.4 to +0.6 |
| hourly | 30 min | up 10+ | 2,178 | 75.3% | 74.5% | -0.7 | -4.2 to +2.3 |
| hourly | 30 min | down 10+ | 2,168 | 24.7% | 23.0% | -1.7 | -4.3 to +0.9 |
| hourly | 30 min | little change | 1,039 | 49.6% | 46.5% | -3.1 | -5.7 to -0.7 |
| hourly | 15 min | up 10+ | 1,613 | 77.0% | 76.7% | -0.3 | -2.9 to +2.2 |
| hourly | 15 min | down 10+ | 1,607 | 22.1% | 20.0% | -2.1 | -4.5 to +0.3 |
| hourly | 15 min | little change | 534 | 48.8% | 45.7% | -3.1 | -7.3 to +1.3 |

Best mix to forecast the result: weight on the price NOW 1.03, weight on the OPENING price -0.00 (90% range -0.06 to +0.06). Zero means the open adds nothing.

## Buying at the open or later (side priced 45-55c, 40% boost, no view on direction)

| type | when | trades | return | 90% range |
|---|---|---:|---:|---|
| 15-min | 14 min left | 5,712 | +9.6% | +9% to +10% |
| 15-min | 12 min left | 3,674 | +9.7% | +9% to +10% |
| 15-min | 10 min left | 2,696 | +9.4% | +9% to +10% |
| 15-min | 7 min left | 1,782 | +9.8% | +9% to +10% |
| 15-min | 5 min left | 1,094 | +9.6% | +9% to +10% |
| 15-min | 3 min left | 776 | +9.0% | +8% to +10% |
| hourly | 58 min left | 2,916 | +9.7% | +9% to +10% |
| hourly | 50 min left | 2,262 | +9.6% | +9% to +10% |
| hourly | 40 min left | 1,786 | +9.4% | +9% to +10% |
| hourly | 30 min left | 1,432 | +9.9% | +9% to +10% |
| hourly | 20 min left | 986 | +9.2% | +9% to +10% |
| hourly | 10 min left | 694 | +9.1% | +8% to +10% |

Typical one-minute move of a near-50/50 hourly contract: 50 min left 4.3 pts, 30 min left 4.9 pts, 15 min left 6.9 pts, 6 min left 11.2 pts.
