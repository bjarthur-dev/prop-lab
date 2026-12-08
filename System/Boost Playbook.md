# Boost Playbook (from 159 real bets, Oct 26 – Nov 27, 2026)

## What the record shows
| Group | Bets | Staked | Profit | Hit |
|---|---|---|---|---|
| Boosted (any) | 60 | $252 | **+$177** | 33% |
| Unboosted (any) | 99 | $742 | **-$12** | 25% |
| Unboosted Pick6 | 31 | $104 | -$66 | 10% |
| Stakes >= $20 | 7 | — | +$43 | 43% (lucky; variance) |

- Model calibration is fine (20% bucket hit 21%, 58% bucket hit 64%) — the model prices like the market. **No edge without a boost.**
- Paper bets (179) ~ break-even (+$5): confirms the above.

## Rules
1. **Only bet when a boost/promo turns a fair-priced bet +EV.** No unboosted singles, no unboosted Pick6.
2. Legs must be priced at or near consensus (val >= 0.97, 5+ books for props, 6+ for lines).
3. Same-game legs: DK cuts ~10-16% off the price. Always read the real SGP price in the app before placing; compute EV from it.
4. Injury status from the official NBA injury report only.
5. **Sizing (small bankroll):** stake = min(boost max, ~half-Kelly, 30% of balance). Never more than ~50% of the balance out on one night. Long shots (< 20% hit) get the smallest stakes.
6. Boost math: EV = p * (1 + (1+b)(D-1)) - 1. For a 30% boost to pay +100, the base price must be -130 or longer (so "favored + plus money" caps out ~53-55% hit).
