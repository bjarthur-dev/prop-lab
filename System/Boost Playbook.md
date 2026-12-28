> **12/28:** current rules live in [[DraftKings/START HERE]]. "CURRENT RULES v2" below still applies where the hub is silent.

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

## CURRENT RULES (v2, consolidated 2026-12-16 — supersedes every earlier rule list in this file)

### A. When to bet
1. **Promo-first.** Exception (tier C, max 0.5 Kelly): unboosted DK single where DK's price is ≥ 2% better than the 6+-book consensus — NBA backtest +14–27% ROI in both halves, n=107, still small.
   **Default:** Bet only when a promo makes the math positive: profit boosts ≥ 25% on near-fair legs, Pick6 gimmes, Pick6 discounts / multipliers (rule 9), super boosts priced above the no-vig consensus, King of the Court / similar contests where the bet itself is near-fair. No unboosted singles (except the DK-outlier exception above), no unboosted Pick6 entries, no unboosted DK favorites (DK juices favorites hardest: UFC 335 favorites -3% to -7%).
2. **Fair price = no-vig consensus** at the exact line, Pinnacle x2, FanDuel x1.5, DraftKings excluded. Need ≥ 5 books at the exact line (count them — never quote alt lines) and book SD ≤ 0.035. Fewer than 5 books → no bet.
3. **Leg quality:** value = fair p × DK decimal ≥ 0.97 (Pick6: multiplier × p ≥ 0.50).
4. **Leans** (time-split tested 2026-12-17, see `Record/Research 2026-12-17.md`; half of the stable measured gap, added to the consensus fair p of the side named): NFL rush attempts under +0.04; rush yards under +0.03 if line < 50, else 0; receptions under +0.02 if line ≥ 3.5, else 0; receiving yards 0; **pass yards OVER +0.02**. NBA points under +0.02 if line ≥ 20, else +0.01; rebounds under +0.005 if line ≤ 6.5, 0 if 6.5–9.5, OVER +0.02 if ≥ 9.5; PRA under +0.01; assists/threes 0. A lean is a tiebreaker: a pick whose value only clears the bar because of the lean is tier C. Context (see `Record/NFL Context Residuals.md`): if the player's team is a 3.5+ point underdog, NFL **RB** rush yards/attempts unders get an extra +0.04 (not QBs: trailing QBs scramble more; fixed 2026-12-19) and the pass-yards over lean is removed. NBA teammate out (a teammate averaging ≥ 28 min is OUT today): skip the points/PRA under lean and add +0.02 to points/PRA OVERS (extra +4.1/+5.2, z 2.4, both halves; strongest right after late scratches — re-pull odds after injury news; only NEW absences count: the out player must have appeared in one of his team's last 3 games, long-term outs are already in the line). Usage (see `Record/NFL Calibration v2.md`, void-exact): WR/TE whose target share fell ≥ 5 pts (last 2 games vs prior 4) → receiving yards OVER +0.05 (extra +11.5, z 5.2, halves +6.8/+16.9); RB whose carry share rose ≥ 5 pts → rush yards OVER +0.02 (z 2.7, H2 weak). Re-test monthly; drop any lean whose sign flips between halves.
5. **Boost EV** = p·(1 + (1+boost)(D−1)) − 1, D = DK decimal price before boost. Minimum DK price for a parlay of fair hit chance P = 1 + (1/P − 1)/(1 + boost).
6. **Same-game pricing:** always read the real DK price in the app before placing. Observed cuts vs independent product: NBA SGPx (2 same-game + 1 other game) ~7–8%; same-game correlated NFL legs up to ~44% (Love U + Allen O + Moore O: +425 vs +760). Never assume the optimizer's estimate is the price.
7. **Injury status** from the official NBA injury report only. Re-pull odds within ~45 min of tip; lines drift (Paul George U5.5 reb went 57.9% → 46.7% between 9 AM and 2:49 PM on Dec 14).

### B. Pick6
8. **Gimme nights — FIXED STRUCTURE (user decision 2026-12-16):** 10 entries × $1, 3-pick = gimme + 2 picks, **20 different picks, each used once** (disjoint pairs; Dec 15 sim: +$5.83 EV, 3% chance of losing all $10, vs +$6.07 / 8% for 10 picks used twice). Picks: only 1x or 0.9x multipliers, multiplier × fair p ≥ 0.50, ranked by that value; never 0.8x (≈0.46) and never ≥ 1.1x (the gimme is the entry's one promo pick). The two picks in an entry come from different games; one prop per player; no prop on the gimme player. Single sport per entry, ≥ 2 teams. Verify each pick's multiplier in the app (DK-price tiers are only an estimate: Fiala/Hischier showed 0.9x/0.8x when DK price implied 1x/0.9x). If cash < $10: entries = floor(cash) (gimme entries are exempt from the night cap; everything else that night is sized on what is left).
9. **Non-gimme Pick6:** discounts only on 3-pick (2-pick only if the discounted pick ≥ 65%); multipliers 1.3x only if fair ≥ 48%, 1.2x only if ≥ 50%, 1.1x never. Break-even per pick: 3-pick 6x 55.0%, 4-pick 10x 56.2%, 4-pick with 30% winnings boost 53%. Enter only if full Kelly ≥ $1 (whole dollars).
9b. **One-sided Pick6 lines are traps** (`Record/Pick6 Line Study.md`, NBA, 1,839 lines): when Pick6 offers only MORE, MORE hit 44.9% (n 681; halves 42.8/48.4); when it offers only LESS, LESS hit 44.1% (n 204; halves 42.6/46.7). Never use a one-sided regular pick (promo/discount picks are separate). When the Pick6 line is 0.5–1.5 above the books' main line, LESS hit 59.6% (n 198; halves 66.7/50.6) — price the exact Pick6 line from alternates, never the main line.
10. **Extra Winnings** (pool share above base): seen only on NFL single-game, LESS-heavy entries (#136 5.4x → 9.28x; #137 2.8x → 6.45x); none on NBA multi-game or gimme nights so far. Treat as upside, never as the reason to enter. Log base multiplier AND total paid on every win (#774 Dec 15: base 5.4x, actual pending).
11. **Record to date (63 real Pick6 entries through 2026-12-15):** 14 wins, $156 staked, **+$18.21**. Unboosted Pick6 (Oct–Nov) lost -$66; gimme/discount entries have carried it since.

### C. Sizing (every stake to the cent via `python engine/stake.py --bank CASH --p P --odds DK_PRICE --boost X --tier T`)
12. **Tiers** (all conditions must hold for a tier; otherwise drop to the next):

| Tier | Kelly | Conditions |
|---|---|---|
| **A** | 1.0 (cap) | ALL of: profit boost ≥ 50%; every leg ≥ 7 books at the exact line with SD ≤ 0.02; every leg value ≥ 1.00 (DK at or above consensus); market type NBA points/rebounds/assists/threes (our deepest-tested markets); line not moved against us between the last two pulls; computed EV ≥ +30%. |
| **B** | **0.75 (default)** | Boost 25–49%, or a 50% boost failing any tier-A test; every leg ≥ 6 books, SD ≤ 0.035; no adverse line move. |
| **C** | 0.5 | Any leg with exactly 5 books; any adverse line move since the previous pull; edge from the under-lean alone (value < 1.00 before lean); any sport/market with < 50 settled bets in our log (as of 2026-12-15 settled real bets: NBA 98, NFL 40 — everything else under 15: NHL, college, MMA/UFC, WNBA). |

13. **Hard limits:** never above 1.0 Kelly; round down to the cent; skip if below DK's minimum (lowest accepted so far $0.15). Bets sharing a player or game on the same night share one Kelly budget (size as a group, then split). **Night cap:** cash staked on non-gimme bets ≤ 50% of the cash balance at the start of the night. Bonus bets and DK Dollars are outside the cap and outside Kelly.
14. **Bonus bets** (stake not returned): use on +200 to +400 (≈62–76% expected cash conversion after vig; a -200 favorite converts only ≈32%); split across several bets if the terms allow. **DK Dollars** (stake returned as cash on a win, 1x playthrough, cannot be combined with promos, used automatically before cash): place boosted bets with cash BEFORE DK Dollars land or confirm the boost still shows; burn DK Dollars on near-even, near-fair single lines.
15. **Review trigger:** after 100 settled cash bets dated 2026-12-16 or later, compute realized ROI ÷ predicted EV (`ev_pct`) and average CLV (`close_odds`). Ratio ≥ 1.0 and CLV ≥ 0 → tier B becomes 0.875 (and ≥ 1.0 again over the next 100 → 1.0). Ratio 0.5–1.0 → no change. Ratio < 0.5 or CLV < 0 → tier B drops to 0.5 until the next review.

### D. Process
16. Score the process by CLV and leg hit rate, not single nights. Settle only from official box scores. Log every bet with fair p, books, price, stake, tier.
18. **Tools (use these, not hand math):** `python engine/nba/price_slate.py ODDS --pick6 PICK6 --out "names"` (NBA, enforces rules 2/4/9b), `python engine/nfl/tonight.py NFLX_FILE HOME_FAV_PTS` (NFL with spread + usage context), `python engine/stake.py ... --tier T` (sizing), rule-4 leans live in `engine/leans.py` (tested).
17. Every recommendation states: legs, books, fair %, DK price, minimum price, EV, tier, stake to the cent, place-by time.

Full method doc: https://claude.ai/artifact/7rVxCQAw8tNy3LHkLnhXPB

---
## ARCHIVE (history only — the rules below are superseded by v2 above)
## Dec 12 review (added Dec 13)
- Night: 11 bets, $14.77 staked, **+$6.37** (balance $12.63 -> $19.00 confirmed in app). Without the all-in Oliveira ML (-$3.77, -EV, no boost) it was +$10.14. Entry #731 was refunded (Tyson void), not lost.
- Pick6 Brunson-gimme entries: 3/9 hit (expected ~2.4), $10 in -> $18 back (+80%; pre-game EV +62%). Real legs went 10-7 (59%) vs ~52.5% expected; Tyson DNP voided one leg.
- Texas ML 30% boost: W (+$1.14) after trailing late.
- Structure check: nine independent $1 3-pick entries beat the alternatives. One big entry = same EV but 72% bust risk; 4-pick 10x with gimme = +47% EV vs +64%.
- Errors: (1) quoted 7-8 books for Burries/Podziemski when only 2-3 priced the exact line; (2) whole balance on an unboosted -166 favorite.


### Superseded rule lists
#### Rules
1. **Only bet when a boost/promo turns a fair-priced bet +EV.** No unboosted singles, no unboosted Pick6.
2. Legs must be priced at or near consensus (val >= 0.97, 5+ books for props, 6+ for lines).
3. Same-game legs: DK cuts ~10-16% off the price. Always read the real SGP price in the app before placing; compute EV from it.
4. Injury status from the official NBA injury report only.
5. **Sizing (small bankroll):** stake = min(boost max, ~half-Kelly, 30% of balance). Never more than ~50% of the balance out on one night. Long shots (< 20% hit) get the smallest stakes.
6. Boost math: EV = p * (1 + (1+b)(D-1)) - 1. For a 30% boost to pay +100, the base price must be -130 or longer (so "favored + plus money" caps out ~53-55% hit).

#### Standing rules going forward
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

#### Rule 12 — Stake sizing policy (set 2026-12-16, user request: grow a bit faster, every stake to the penny)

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


### 12b. Kelly fraction add-ons (2026-12-19)
- **Tier D = 0.25 Kelly**: the edge exists only after our leans (market-only EV ≤ 0), OR the price depends on DK same-game correlation we cannot see (NFL SGPs of same-team volume legs). Small enough that if the leans are worthless the cost is tiny (sim: ~1/4 the drag of 3/4 Kelly).
- **Boost-only market edge → tier B (0.75) in any sport**: when no lean/model is used (fair = 6+-book no-vig consensus, SD ≤ 0.02, spread/ML consistent), the <50-settled-bets tier C rule does not apply — that rule is about model calibration, and there is no model here.
- **Stake to the exact displayed price**: compute Kelly at the price DK shows (not the minimum price); use the per-price ladder posted with each slip; round down to the cent.
- **1.3x LESS promo picks on stars (Pick6)**: under review after 0-for-4 on 12/18 (Sengun/Harper/Brunson/Ball all went over). Until the history check is done, max 2 entries per such promo.
- **DK SGP eligibility**: NFL player rush ATTEMPTS cannot go in an SGP/SGPx (seen 2026-12-19). Build NFL SGPs from rush/rec yards, receptions, pass yards, TDs, sides/totals only.
