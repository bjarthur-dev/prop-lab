---
name: Slip Accuracy Study
description: What makes a slip accurate, tested on 30,750 graded picks (12/31/2026). Read before adding any new "signal" to the app.
---
# Slip Accuracy Study (12/31/2026)
30,750 graded picks (NBA 22,789, NHL 4,108, NFL 3,853). Fair chance = no-vig price of the other books.

- **Recent form adds nothing.** Last 10, season hit rate and minutes trend did not improve the chance on later dates in any sport. When a player's own history was 20+ points below the price (1,144 picks): price said 48%, history said 22%, he hit 48%. When 20+ above (836): price 48%, history 74%, hit 48%.
- **The chances are honest.** Promised -8.2% got -8.0%, promised -4.9% got -4.7%, promised -3.0% got -3.2%.
- **Overs were marked down too far.** The 1.5-point markdown was fitted on NBA props as a whole. NBA threes (+1.8, CI 0.6 to 2.9) and assists (+1.6, CI 0.2 to 3.0) hit more than the app said. The legs it liked best were 99% unders, and the group promised 0 to +2% returned -6.2% (CI -11.8 to -0.9). After the fix that group returned +1.7% (CI -4.7 to +9.4).
- The fix (`engine/fit_over.py`, pulled toward zero with 3,000 picks) changed log loss on later dates by -0.00009, CI -0.00038 to +0.00022. So it is a correction of a lean, not proof of a better forecast. The football and hockey parts rest on small samples.
- NBA top 3 a day: promised about +3%, got +13 to +18%, CI touches zero on 132 picks. Not proven.

What the app does with this: fair price is the only ranking signal, slips are searched widely and ranked by growth for the real bankroll, injured or doubtful players and old prices are left out, and grades come from price only.
