---
description: DraftKings Predictions (crypto and other event contracts) rules and tools. Separate wallet.
---
# Predictions playbook

**Separate wallet from Sportsbook and Pick6.** See `Record/predictions_anchors.csv`. User decision 12/28: size from the total bankroll (half Kelly, about 3%), counting this wallet as part of it. Never refill to chase a loss.

## What we know (researched 12/28)
- **Fee: about 2 cents per contract from 20c to 96c, 1 cent or less outside that,** charged on top of the price shown and not listed on the ticket (published schedule plus a reviewer's test trade: 81% shown, 83c charged). Holding to the end costs nothing more; selling early pays the fee again plus the spread.
- **Bitcoin contracts settle on the average of the final 60 seconds,** not the last tick (DKeX filing 12/2026; CME contracts the same). A last-second spike barely counts.
- **The prices are consistent.** With that averaging included, the 1-hour (62/42) and 1-minute (84/17) prices seen 12/28 both assume 29.5% yearly volatility. No mispricing.
- **The average buyer loses.** On Kalshi, 72 million trades: people who accept the quoted price lost about 1.1% per trade, 1.3% in crypto, before our extra 2c. Contracts under 20c do worse than their price, so long shots are overpriced.
- DK gives a quote you accept, so we are always on the losing side of that split unless a boost pays for it.
- Indiana: no sports contracts as of 11/2026. Crypto shows in the user's app.

## Tested 12/28 on real results ([[Predictions Study]])
10,439 settled Kalshi Bitcoin and Ethereum contracts, 38 days, same 60-second settlement as DraftKings, priced at what DK would charge. Rules were written before the results.
- **Market prices were accurate:** things priced 50 to 60% happened 54.8% of the time against 54.8% expected.
- **0 of 16 no-boost tests made money.** Favorites came closest (-2%). Long shots lost 36 to 38%, following the last 5 minutes 6 to 10%, our own volatility model 19 to 25%.
- **Boosts work only in the middle.** A 30% boost on the side priced 45 to 75c made about +4% to +7%. From 25 to 45c it averaged only +2 to +3%, but the 40 to 45c part made +7 to +9% (split afterwards, so less certain). Under 30c it lost.

## The one bet: a 30%+ boost, prices adding to 104 or less, side priced 40c to 55c
Updated 12/28 evening after splitting results by coin, time frame, time left and hour ([[Predictions Horizons]]).
**The boost is the whole edge, and DK's cut is the only thing that changes it.** Coin, time frame, time left and hour of day made no reliable difference (about +5% to +7% each with a 30% boost and a normal cut).

| Boost | Prices may add to | Side to take | Worth |
|---|---|---|---|
| 50% | 106 or less | 40-60c | +10% to +20% |
| 30% | 103 (104 if the side is 40-54c) | 40-55c, up to 57c at 103 | +5% to +9% |
| 25% | 102 or less | 40-50c | +6% to +7% |
| under 25%, or none | - | - | pass |

1. Only Bitcoin and Ethereum in practice. DK's cut on 12/28: BTC 3-4, ETH 4-5, Bitcoin Cash 15-17, Polkadot 24, Cronos 24-25. SOL, XRP and DOGE tested fine at a 3-5 cut, but check DK's cut first.
2. Any time frame from 15 minutes to daily with 10+ minutes left. Never 1 Min or 5 Min: prices move faster than you can confirm. Choose by lowest cut, not by time frame. 4-hour has a small sample (68 contracts); daily has 187.
3. Each market has up to 15 targets: swipe to the one nearest the live price, where both sides are close to 50.
4. `python engine/predictions_boost.py --yes A --no B --boost 0.30 --max 25 --bank WALLET --label "BTC 1h" --log` must show +5% or better (2c fee included).
5. Compare with Kalshi: `predictions` workflow, job `board` (all coins, next 30 hours) or `compare`. Skip if DK is 4+ points worse. If both sides fit, take the one Kalshi says is cheaper; otherwise it doesn't matter.
6. Send the ticket before confirming. Confirmed on a real ticket 12/28 (11 at 44c, bought $5.06, pays $12.78): fee is 2c per contract and included in Bought; the boost multiplies profit after the fee; the slip accepted a contract that closes after the boost expires; DK sells whole contracts.

A single trade is still about a coin flip; the edge is an average over many boosts.

## Can we predict the direction? Tested 12/30, no ([[Predictions AI Test]])
- Trained on 3 years of BTC and ETH charts: right about 52% on days it never saw. Break-even without a boost is about 54%.
- On 5,575 real near-50/50 contracts the model's side made +9.6% with a 40% boost; picking either side made +9.2%. No measurable gain: the price already includes what the chart shows.
- Its most confident 20% did better (+14.0% vs +8.8%), but the range includes zero. Re-test with `engine/study_ai_side.py` after about 2 more months of contracts. Do not use it to pick sides until the gain's 90% range is above zero.
- **Opening price adds nothing** ([[Predictions Opening Test]], 16,116 contracts): best mix puts 1.03 on the price now and 0.00 on the open. After a 10+ point move it neither keeps going nor comes back. Boosted return is about the same at any time left.
- **Side check on a screenshot:** run the `board` job, then `python engine/crypto_side.py --spot --target --left --yes --no --boost`. It compares DK with Kalshi's current swing size. Below a 3.5-point gap (5 with under 45 minutes left) it is noise: take the cheaper side at 45-50. A bigger gap is a tie-breaker only: 485 past cases averaged about +3 points but were uneven (from +10 to -5 by group). Log the lean with every trade.
- **Price zones with a 40% boost** ([[Predictions Price Zones]], 47,001 checks): 18-23c made +16% at a total of 104 (positive in both halves), 45-51c made +10%, 23-30c only +6%. Going from 104 to 102 adds about 2 points everywhere. After sizing, 45-51c is still worth more (about 64c on $6.20 against 47c on $2.80) and wins 47% instead of 20%. An 18-22c side is allowed at a 40%+ boost, total 104 or less, 30+ minutes left, stake about 1.7% of bankroll.
- **Dollar sizing** (DK takes a dollar amount and rounds down to whole contracts; bankroll about $170): price in cents divided by 14 (25% boost), 10 (30%), 7 (40%), 5 (50%). Example: 45c with a 40% boost = about $6.40. Redo the divisors if the bankroll changes by a quarter.
- **Bitcoin app (v3, 12/30):** https://claude.ai/artifact/Xbdfa2Y2tMiQAidcyNuz7C (source `DraftKings/Predictions/chart/index.html`). Installed on the laptop it reads Coinbase, Kraken, Bitstamp, Gemini and Kalshi live through curl (desktop full-access permission) for 1m/5m/15m/1h/4h/24h; elsewhere it is a manual sizing page. It cannot read DraftKings prices and never trades. 1m/5m/15m are watch only. Publishing a new version updates the installed app the next time it opens.
- **DraftKings' "Live Price" is the trailing 60-second average of the CF Benchmarks index (BRTI), not the current price.** Checked 12/30 against Kalshi's public official average: 9:07 PM screenshot $50,729.30 matched to the penny, 9:22 PM $50,887.28 within pennies (the current index was about $17 lower). The two differed by $14 typically and up to $115 in that hour. The app rebuilds it from the median of four exchanges, corrected to the official value: typical gap $0.31, worst $2.03 in a calm five-minute test (`engine/cloud/index_check.py`, workflow job `index`). This is not an edge by itself; DK's percentages can already use the current price.
- Moving-price method: total 101-103 go (104 okay), buy the cheaper side at 45-50, about 15 contracts, back out if the slip moves 2+ points.

## Trade match (reward paid win or lose)
Different from a boost: the reward doesn't depend on winning, so buy the LEAST risky contract. Tested cost without the match (`engine/study_match.py`): 45-55c -6.8%, 65-75c -2.4%, 90-93c -1.9%, 93-96c -2.7%. Use a side priced 88-93c, prices adding to 104 or less, one single trade for the whole amount (only the first counts). Never the exact opposite side of a contract we already hold.

## Oscars, S&P, gold
- Oscars: compare with Kalshi and Polymarket (workflow job `events`). On 12/28 nothing was cheap on DK: The Odyssey 59 vs 54, You Can See Everything 44 vs 36, John Malkovich 67 vs 57. DK's "Yes" on favorites runs 5 to 10 points high.
- S&P and gold: DK uses futures prices at set hours and we have no matching free source. No bets.

## Automatic
Every Monday the workflow adds the past week of contracts, then re-run `engine/study_predictions.py`.

## Logging
Trades go in `Record/predictions.csv`, wallet balances in `Record/predictions_anchors.csv`, prices in `data/predictions/quotes.csv`.

## Open promos (seen 12/28)
- 30% Crypto Profit Boost (78Y00V): one crypto single, $25 max, ends 12/28 11:59 PM ET.
- 12 Days of Crypto Sweepstakes (5X6JWE): $5+ crypto trade a day for an entry, through 1/1/2027 11:59 PM ET. The terms say no purchase is necessary; use the free entry in the Official Rules.
