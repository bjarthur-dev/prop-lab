---
description: DraftKings Predictions (crypto and other event contracts) rules and tools. Separate wallet.
---
# Predictions playbook

**Separate wallet from Sportsbook and Pick6.** $0.21 on 12/28/2026. Size only from this wallet and never move the main balance here to chase.

## What we know
- **No track record with us, and no model that beats these prices.** The only edge we can find is a boost.
- DK's two prices add to more than 100; the extra is its cut. 12/28: Bitcoin 1-hour 62/42 (4 points), 1-minute 84/17 (1 point).
- Checked 12/28: the 1-hour and 5-minute Bitcoin prices agree on how much Bitcoin moves. The 1-minute price looks off, but only if it settles on the last tick. If it settles on an average over the final minute it's right. Settlement rule not confirmed: read it on the contract.
- Not known yet: whether there is a per-contract fee, and the minimum deposit. Read both off the app.

## Using a boost
1. `python engine/predictions_boost.py --yes 62 --no 42 --boost 0.30 --max 25 --bank WALLET --fee FEE --label "BTC 1h" --log`
2. Pass if the boosted EV is under +5%.
3. Longer odds get more from a boost; 30 to 45% is the best mix of value and hit rate. We have no view on direction.
4. Use contracts with 15+ minutes left. Shorter ones move while you enter them.
5. Send the ticket screenshot before confirming: price, fee, boost on.

## No boost
No trade. Every unboosted side loses DK's cut on average, and 1-minute contracts let that repeat all day.

## Logging
Trades go in `Record/predictions.csv`, wallet balances in `Record/predictions_anchors.csv`, prices in `data/predictions/quotes.csv`.

## Open promos (seen 12/28)
- 30% Crypto Profit Boost (78Y00V): one crypto single, $25 max, ends 12/28 11:59 PM ET.
- 12 Days of Crypto Sweepstakes (5X6JWE): $5+ crypto trade a day for an entry, through 1/1/2027 11:59 PM ET. The terms say no purchase is necessary; use the free entry in the Official Rules.
