---
description: Tested whether our Bitcoin model beats the market from 30 minutes to 20 hours out, and which side to take with a boost. Read before trusting a model gap.
---
# Bitcoin on the longer timelines

Built by `engine/study_btc_long.py`.

38,741 price checks on 665 contracts-days, 2026-04-06 to 2026-12-31.

## Who is closer?

| market | time left | checks | days | market's error | our error | best share of ours | range |
|---|---|---:|---:|---:|---:|---:|---|
| Kalshi | 1 hour | 536 | 265 | 0.1084 | 0.1079 | +69% | -5% to +136% |
| Kalshi | 2 hours | 787 | 268 | 0.1134 | 0.1138 | +40% | -14% to +92% |
| Kalshi | 3 to 4 hours | 2,220 | 268 | 0.1081 | 0.1083 | +43% | -6% to +94% |
| Kalshi | 5 to 8 hours | 6,748 | 268 | 0.1145 | 0.1147 | +39% | +3% to +73% |
| Kalshi | 9 to 20 hours | 26,772 | 268 | 0.1305 | 0.1302 | +59% | +19% to +97% |
| Polymarket 4 hour | 30 min | 213 | 65 | 0.1337 | 0.1332 | +65% | -40% to +173% |
| Polymarket 4 hour | 1 hour | 297 | 68 | 0.1385 | 0.1376 | +79% | -18% to +174% |
| Polymarket 4 hour | 2 hours | 375 | 68 | 0.1706 | 0.1707 | +47% | -66% to +159% |
| Polymarket 4 hour | 3 to 4 hours | 793 | 68 | 0.2192 | 0.2201 | +12% | -80% to +107% |
| both | all, 1 to 8 hours | 11,756 | 270 | 0.1224 | 0.1226 | +41% | +14% to +68% |

## When they disagree

The side our model likes more than the market does.

| gap | time left | checks | days | market said | we said | it won | who was closer |
|---|---|---:|---:|---:|---:|---:|---|
| 2 to 4 points | 30 min to 2 hours | 672 | 231 | 56.6% | 59.5% | 57.1% | the market |
| 2 to 4 points | 3 to 8 hours | 2,782 | 269 | 54.3% | 57.2% | 55.9% | our model |
| 2 to 4 points | 9 to 20 hours | 7,973 | 268 | 63.9% | 66.8% | 65.5% | our model |
| 4 to 7 points | 30 min to 2 hours | 382 | 172 | 51.1% | 56.3% | 53.7% | the market |
| 4 to 7 points | 3 to 8 hours | 1,493 | 236 | 49.4% | 54.5% | 51.0% | the market |
| 4 to 7 points | 9 to 20 hours | 4,503 | 247 | 61.1% | 66.3% | 62.6% | the market |
| 7+ points | 30 min to 2 hours | 142 | 86 | 51.7% | 61.1% | 59.2% | our model |
| 7+ points | 3 to 8 hours | 414 | 104 | 45.9% | 55.4% | 49.0% | the market |
| 7+ points | 9 to 20 hours | 1,402 | 135 | 58.3% | 67.1% | 66.0% | our model |

## With a 30% boost, which side?

Cost = market price plus half of DraftKings' cut plus the 2 cent fee. Prices add to 103. Checks 1 to 20 hours out.

| how you pick the side | bets | won | return | 90% range |
|---|---:|---:|---:|---|
| the side our model likes, any gap | 23,679 | 55.4% | +3.7% | -0.0% to +7.6% |
| the side the market makes best with the boost | 23,679 | 30.1% | -6.8% | -12.4% to -1.4% |
| the opposite of our model | 23,679 | 44.6% | -5.2% | -9.3% to -1.0% |
| always the favorite | 23,679 | 74.2% | +6.2% | +4.3% to +8.1% |
| always the underdog | 23,679 | 25.8% | -7.7% | -14.2% to -1.2% |
| always up | 23,679 | 48.8% | -4.6% | -11.9% to +2.8% |
| always down | 23,679 | 51.2% | +3.1% | -4.8% to +11.2% |

## By the price you pay, 30% boost

| price of your side | bets | return | 90% range |
|---|---:|---:|---|
| 18% to 25% | 5,183 | -17.5% | -27.1% to -8.0% |
| 25% to 35% | 5,684 | -7.3% | -14.4% to -0.2% |
| 35% to 45% | 5,259 | +0.4% | -3.9% to +4.7% |
| 45% to 55% | 5,074 | +5.8% | +4.0% to +7.7% |
| 55% to 65% | 5,106 | +7.5% | +4.9% to +10.1% |
| 65% to 75% | 5,359 | +8.5% | +5.7% to +11.2% |
| 75% to 90% | 11,606 | +4.6% | +2.5% to +6.7% |

## The app's rule, by period, 30% boost

Best estimate = 70% market and 30% our model. Take the better side if it costs 45 to 85% and is worth 5% or more.

| period | bets | won | it said | it got | 90% range |
|---|---:|---:|---:|---:|---|
| all | 6,658 | 59.1% | +6.9% | +11.3% | +7.1% to +15.2% |
| April to June | 2,112 | 63.1% | +6.7% | +16.3% | +9.9% to +22.7% |
| July to September | 1,838 | 55.2% | +6.8% | +4.3% | -2.7% to +11.3% |
| October to December | 2,708 | 58.8% | +7.1% | +12.2% | +5.0% to +19.4% |
| 1 to 4.5 hours left | 1,080 | 53.2% | +7.1% | +2.3% | -3.1% to +7.8% |
| 5 to 20 hours left | 5,578 | 60.3% | +6.9% | +13.0% | +8.2% to +17.7% |

Favorites at 55 to 78%, by month: Dec +10%, Nov +6%, Oct +4%, Sep +12%, Aug +2%, Jul +5%, Jun +10%, May +13%, Apr +8%. With no boost they returned -1.3%.

## Is our stated chance right on its own?

| we said | checks | it happened | market said |
|---|---:|---:|---:|
| 14% | 4,727 | 10% | 15% |
| 25% | 2,971 | 21% | 26% |
| 35% | 2,559 | 32% | 36% |
| 45% | 2,437 | 43% | 46% |
| 55% | 2,374 | 54% | 56% |
| 65% | 2,477 | 66% | 65% |
| 75% | 2,977 | 79% | 75% |
| 85% | 4,582 | 87% | 85% |
