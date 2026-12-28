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

## The only bet: a boost that beats the fee
1. `python engine/predictions_boost.py --yes 62 --no 42 --boost 0.30 --max 25 --bank WALLET --label "BTC 1h" --spot S --target T --secs LEFT --log` (fee is included automatically).
2. Take the side priced **25c to 45c**. Under 20c the math looks better but those contracts underperform.
3. Pass under +5% EV. With a 30% boost that means the two prices adding to about 104 or less.
4. 15+ minutes left. No view on direction; it doesn't matter which side.
5. Send the ticket before confirming: cost, payout, boost on. Fair chance x boosted payout must be at least 1.05 x cost.

| 30% boost, after fee | 25c | 30c | 40c | 50c | 60c | 70c |
|---|---|---|---|---|---|---|
| prices add to 102 | +11% | +11% | +10% | +8% | +6% | +4% |
| prices add to 104 | +9% | +9% | +8% | +6% | +4% | +2% |

## No boost
No trade. At 42c you need to be right 44% of the time on something the market calls 40%.

## What could prove an edge without a boost
Compare DK's price with Kalshi and Polymarket on the same contract at the same second, the way we compare DK props with other books. Needs a data collector (proposed 12/28, waiting on the user's OK). Rule: paper only until 200+ graded contracts beat the price after fees.

## Logging
Trades go in `Record/predictions.csv`, wallet balances in `Record/predictions_anchors.csv`, prices in `data/predictions/quotes.csv`.

## Open promos (seen 12/28)
- 30% Crypto Profit Boost (78Y00V): one crypto single, $25 max, ends 12/28 11:59 PM ET.
- 12 Days of Crypto Sweepstakes (5X6JWE): $5+ crypto trade a day for an entry, through 1/1/2027 11:59 PM ET. The terms say no purchase is necessary; use the free entry in the Official Rules.
