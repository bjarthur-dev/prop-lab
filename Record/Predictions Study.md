# Predictions study (crypto)

10,439 settled contracts, 18,500 price checks, 2026-11-21 to 2026-12-28. Built by `engine/study_predictions.py`; rules were fixed before running.

## Is the market price right?

| price | checks | market says | actually happened | gap |
|---|---:|---:|---:|---:|
| 2-10% | 1,282 | 5.7% | 5.1% | -0.6 |
| 10-20% | 1,499 | 15.0% | 15.7% | +0.7 |
| 20-30% | 1,666 | 25.2% | 22.0% | -3.2 |
| 30-40% | 2,148 | 35.1% | 35.3% | +0.1 |
| 40-50% | 2,754 | 45.0% | 43.8% | -1.2 |
| 50-60% | 2,797 | 54.8% | 54.8% | +0.1 |
| 60-70% | 2,095 | 64.7% | 65.7% | +1.0 |
| 70-80% | 1,590 | 74.9% | 75.1% | +0.2 |
| 80-90% | 1,400 | 85.1% | 84.4% | -0.6 |
| 90-98% | 1,269 | 94.3% | 95.9% | +1.6 |

Forecast error (Brier, lower is better): market 0.1834, our volatility model 0.1871, 50/50 blend 0.1844.

## Ideas without a boost, at DraftKings-like cost

| idea | group | bets | first half | second half | second-half 90% range | verdict |
|---|---|---:|---:|---:|---|---|
| buy the favorite (70%+) | 15-min | 6,710 | -5.9% | -1.8% | -3% to -0% | no |
| buy the favorite (70%+) | hourly | 911 | -3.3% | -2.0% | -8% to +3% | no |
| buy the long shot (30% or less) | 15-min | 7,714 | -24.0% | -35.7% | -42% to -29% | no |
| buy the long shot (30% or less) | hourly | 1,006 | -26.5% | -37.6% | -51% to -22% | no |
| follow the last 5 minutes | 15-min | 12,415 | -7.4% | -5.9% | -8% to -4% | no |
| follow the last 5 minutes | hourly | 5,158 | -11.1% | -9.5% | -13% to -6% | no |
| fade the last 5 minutes | 15-min | 13,086 | -16.4% | -23.3% | -27% to -19% | no |
| fade the last 5 minutes | hourly | 5,187 | -7.7% | -11.5% | -15% to -8% | no |
| always up | 15-min | 12,784 | -11.9% | -13.4% | -18% to -9% | no |
| always up | hourly | 5,173 | -15.6% | -11.0% | -17% to -5% | no |
| always down | 15-min | 12,760 | -12.1% | -16.3% | -21% to -11% | no |
| always down | hourly | 5,184 | -3.2% | -10.1% | -16% to -4% | no |
| our model disagrees by 5+ | 15-min | 5,287 | -19.1% | -25.0% | -30% to -20% | no |
| our model disagrees by 5+ | hourly | 1,357 | -16.1% | -18.5% | -29% to -8% | no |
| our model disagrees by 10+ | 15-min | 1,323 | -20.8% | -24.2% | -36% to -12% | no |
| our model disagrees by 10+ | hourly | 266 | -31.3% | -21.8% | -40% to -3% | no |

**Ideas that pass: none.**

## With a profit boost (both sides of every contract, so no view on direction)

| side priced | group | bets | 25% boost | 30% boost | 50% boost | 30% boost range |
|---|---|---:|---:|---:|---:|---|
| 5-20c | 15-min | 4,098 | -20.3% | -17.5% | -6.1% | -27% to -9% |
| 5-20c | hourly | 384 | -37.0% | -34.8% | -25.8% | -63% to -1% |
| 20-30c | 15-min | 2,656 | -5.4% | -2.4% | +9.6% | -10% to +6% |
| 20-30c | hourly | 425 | -5.9% | -3.0% | +8.8% | -18% to +12% |
| 25-45c | 15-min | 5,588 | +0.3% | +3.1% | +14.2% | -2% to +7% |
| 25-45c | hourly | 2,532 | -0.5% | +2.1% | +12.8% | -4% to +9% |
| 45-55c | 15-min | 2,678 | +3.4% | +5.7% | +14.9% | +3% to +9% |
| 45-55c | hourly | 3,012 | +4.4% | +6.7% | +16.0% | +4% to +9% |
| 55-75c | 15-min | 5,613 | +2.9% | +4.5% | +11.1% | +2% to +7% |
| 55-75c | hourly | 3,531 | +4.1% | +5.9% | +13.0% | +3% to +9% |
| 75-95c | 15-min | 5,312 | -0.4% | +0.3% | +3.2% | -1% to +2% |
| 75-95c | hourly | 644 | +1.4% | +2.2% | +5.4% | -2% to +6% |

Checks at 10 and 5 minutes on one contract overlap, and all of it is one five-week stretch of the market.
