# Our Bitcoin model

Built by `engine/study_btc_model.py`, 12/31/2026. It doesn't predict up or down (tested, no edge). It predicts how far Bitcoin can move, from five windows of recent swings, the hour of the week and a heavy-tailed curve, and turns that into the chance of closing above a target.

- **Honest ranges:** its 24-hour 95% range held 93% of the time; the old 1-hour-swing method 81%.
- **Level with the market on hourly contracts** (error 0.2393 against 0.2394 at 45 minutes, 0.2163 against 0.2164 at 30). Slightly worse at 15 minutes and under.
- So the app uses 80% Kalshi and 20% ours when Kalshi has the target, and ours alone when it doesn't. Polymarket (settles on Binance) and Deribit options are shown but not counted until the app's own scoreboard has graded them.

| looks ahead | weights on 15m/1h/4h/24h/7d | tail | inside its 50% range | 80% | 95% | simple 1h swing: 50% | 80% | 95% |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 15 min (11595 checks) | 17% / 25% / 26% / 17% / 16% | 5.3 | 56% | 84% | 96% | 56% | 81% | 92% |
| 60 min (2898 checks) | 19% / 20% / 20% / 22% / 20% | 4.1 | 53% | 82% | 95% | 55% | 80% | 91% |
| 240 min (724 checks) | 11% / 3% / 28% / 18% / 39% | 3.8 | 51% | 81% | 94% | 53% | 76% | 86% |
| 1440 min (120 checks) | 4% / 4% / 4% / 22% / 66% | 4.7 | 56% | 81% | 93% | 48% | 69% | 81% |

## Against real contracts it never saw

| contract | checks | days | market error | our model | old swing model | half and half | best share of our model | range |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| KXBTC15M 10 min left | 3,593 | 38 | 0.1926 | 0.1936 | 0.1948 | 0.1927 | +20% | -9% to +49% |
| KXBTC15M 5 min left | 3,110 | 38 | 0.1478 | 0.1495 | 0.1512 | 0.1481 | +12% | -10% to +34% |
| KXBTCD 45 min left | 888 | 38 | 0.2394 | 0.2393 | 0.2388 | 0.2391 | +56% | -41% to +165% |
| KXBTCD 30 min left | 888 | 38 | 0.2164 | 0.2163 | 0.2176 | 0.2160 | +54% | -15% to +122% |
| KXBTCD 15 min left | 855 | 38 | 0.1869 | 0.1902 | 0.1935 | 0.1881 | -38% | -83% to +11% |
