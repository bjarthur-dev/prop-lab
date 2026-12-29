---
description: DraftKings Predictions (crypto and other event contracts) rules and tools. Separate wallet.
---
# Predictions playbook

**Separate wallet from Sportsbook and Pick6.** $0.21 on 12/28/2026. Size only from this wallet and never move the main balance here to chase.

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
- **Boosts work only in the middle.** A 30% boost on the side priced 45 to 75c made about +4% to +7%. Under 45c it was about +2 to +3% at best, and under 30c it lost.

## The one bet: a 30%+ boost on the side priced 45c to 75c
1. `python engine/predictions_boost.py --yes A --no B --boost 0.30 --max 25 --bank WALLET --label "BTC 1h" --log` (fee included).
2. The two prices must add to 104 or less. 25% boosts are only about +3 to +4%: pass unless they add to 102 or less.
3. Check against Kalshi: run the `predictions` workflow, job `compare`, args `--asset BTC --close 2026-12-28T18:00 --target 48624.55` (add `--at` for a past minute). Skip if DK's price is 4+ points worse than Kalshi's fair.
   The tool must also show +5% or better. With a 30% boost that usually means the 45 to 60c side.
4. 15+ minutes left. Direction doesn't matter; if both sides fit, take the one Kalshi says is cheaper.
5. Send the ticket before confirming.

A 50% boost is worth about +11% to +16% in that range. Small samples of five weeks; recheck monthly.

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
