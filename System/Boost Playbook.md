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

## Dec 12 review (added Dec 13)
- Night: 11 bets, $14.77 staked, **+$6.37** (balance $12.63 -> $19.00 confirmed in app). Without the all-in Oliveira ML (-$3.77, -EV, no boost) it was +$10.14. Entry #731 was refunded (Tyson void), not lost.
- Pick6 Brunson-gimme entries: 3/9 hit (expected ~2.4), $10 in -> $18 back (+80%; pre-game EV +62%). Real legs went 10-7 (59%) vs ~52.5% expected; Tyson DNP voided one leg.
- Texas ML 30% boost: W (+$1.14) after trailing late.
- Structure check: nine independent $1 3-pick entries beat the alternatives. One big entry = same EV but 72% bust risk; 4-pick 10x with gimme = +47% EV vs +64%.
- Errors: (1) quoted 7-8 books for Burries/Podziemski when only 2-3 priced the exact line; (2) whole balance on an unboosted -166 favorite.

## Standing rules going forward
1. Bet only when a promo makes the math positive: Pick6 discounts/gimmes, profit boosts >= 25% on near-fair prices, super boosts priced above the no-vig consensus.
2. Pick6 multiplier follows DK's price: a DK outlier that is cheaper than the market keeps a ~53% pick at full 1x. Use it.
3. DK juices favorites hardest (UFC 335: every DK favorite -3% to -7%); without a boost, skip DK favorites.
4. Sizing: 1-3% of bankroll on ordinary +EV, up to half-Kelly on big promo edges, never the whole balance, night cap 50% unless the bets are independent +EV promo entries.
5. Count books at the exact line (>= 5) before quoting a fair %.
6. Score the process with CLV and leg hit-rate, not single-night results.
7. **Penny sizing (from Dec 13):** stake = half-Kelly to the cent via `python engine/stake.py --bank B --p P --odds DK_PRICE --boost X` (Pick6: `--mult 6`). Half-Kelly because our fair % carries ~1-2 pt error per leg; over-betting costs more growth than under-betting. Longshot boosts (~11-15% hit) need hundreds of repeats to be reliably ahead; Pick6 gimmes need ~25-45.
8. **Pick6 gimme structure (Dec 14 sims, engine/sims/):** one entry per good pick (1x, >=52% after under lean, 5+ books at exact line), each pick in exactly two entries (A+B, B+C ... back to A); 4 picks -> all 6 pairs; if entries x $1 > 60% of bankroll -> disjoint pairs. Stake ~5% of bankroll per entry, whole dollars, min $1, max promo cap. Growth 10-24%/night vs ~4% for a single entry.
9. **Discounts:** 3-pick; 2-pick only if discounted pick >= 65%. **Multipliers:** 1.3x only if fair >= 48%, 1.2x only if >= 50%, 1.1x never.
10. **Under lean (127k NBA lines, 6k NFL):** overs run below price: NBA PRA -3.0, points -1.3 (lines 15-25: -2.8), rebounds -1.1; NFL rush att -7.8, rush yds -4.0, rec -2.5, rec yds -1.8. Subtract before comparing to break-even.
Full method doc: https://claude.ai/artifact/7rVxCQAw8tNy3LHkLnhXPB
11. **Pick6 Extra Winnings (Dec 14):** Pick6 is peer-to-peer; base multiplier is the floor, pool share above it is paid as Extra Winnings. Our 11 real-money Pick6 wins: 2 paid extra, both Nov 5 TNF single-game LESS-heavy entries (#136 3-pick 5.4x base -> 9.28x paid; #137 2-pick 2.8x -> 6.45x), +$37.67 extra total; 0 extra on NBA multi-game and gimme nights. Log base_mult AND total paid on every Pick6 win. Target: NFL single-game slates with LESS picks on rush attempts / rush yards (under lean survives Pick6 voids: rush att -7.5, rush yds -2.7 matched-only).

## Rule 12 — Stake sizing policy (set 2026-12-16, user request: grow a bit faster, every stake to the penny)

Kelly fraction is applied to the full Kelly stake computed by `engine/stake.py` from the no-vig fair p. Use `--tier`.

| Tier | Kelly | When (ALL conditions must hold) |
|---|---|---|
| **A** | 1.0 (hard cap) | Edge comes from the promo itself, not our p estimate: Pick6 gimme entries; profit boost ≥ 50% where every leg has ≥ 6 books at the exact line and book SD ≤ 0.02 |
| **B** | 0.75 (default) | Normal boosted bet: 25–40% boost, or 50% boost not meeting tier A; every leg ≥ 5 books at the exact line, SD ≤ 0.035, line not moving against us since the last pull |
| **C** | 0.5 | Any leg with only 4–5 books, line moved against us since last pull, edge relies on the under-lean only (no price edge), sports/markets with < 50 settled bets in our log (currently NHL, MMA, CBB props) |

Hard rules:
- Never above 1.0 Kelly. No "feel" overrides.
- Night cap: total cash out ≤ 50% of cash balance (≤ 60% on a gimme night). Bonus bets and DK Dollars do not count toward the cap and are not sized by Kelly (use them in full on plus-money / near-even lines respectively).
- Round DOWN to the cent. If the stake is below DK's minimum, skip. Pick6 is whole dollars: enter only if 1.0 Kelly ≥ $1, except gimme entries.
- Same-night correlated bets (same player/game across slips) share one Kelly budget: size the group, then split.

Review trigger (decides moving the default up or down):
- After 100 settled cash bets logged from 2026-12-16 on, compute realized ROI ÷ predicted EV (from `ev_pct`) and average CLV.
- Ratio ≥ 1.0 and CLV ≥ 0 → default B becomes 0.875; ≥ 1.0 again over the next 100 → 1.0.
- Ratio 0.5–1.0 → stay at 0.75.
- Ratio < 0.5 or CLV < 0 → default drops to 0.5 until the next review.
