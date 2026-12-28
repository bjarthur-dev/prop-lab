---
tags: [system, bankroll, plan]
updated: 2026-10-26
source: "Deep research 2026-10-26 (promos, alt lines, SGPs, Pick6, Kelly) — see chat report"
---
> **12/28:** current rules live in [[DraftKings/START HERE]]. This page is history.


# Bankroll Growth Plan ($30, DraftKings + Pick6)

Goal: grow as fast as the math allows without likely going broke. Realistic month: median ~$38–45 from $30; doubling needs luck, not a method.

## Matchup layer (added 2026-10-27, user's standard)
For EVERY candidate leg run `python engine/nba/matchup.py D --save "Player" ...` (needs today's odds file) next to `engine/opportunity.py`, and write the leg's reason from it: role/usage, shot diet vs this defense's zones, play types vs this defense, pace, rebound pool / assist conversion, defenders. A leg where context and market agree AND the price is good is the best leg. A leg where they disagree by ≥ 8 pts needs a stated reason (minutes change, absence, scheme) or it is dropped. See [[Matchup Engine]].

## Evidence check 2026-10-28 (engine/edge_grade.py, every qualifying leg graded, not just placed ones)
- **Main-line price edges** (DK beats the Pinnacle/FD fair by >= 2% and the consensus): 8 legs, 3-5, but **CLV +3.8%, positive on 7 of 8**. The market moves toward these, so this is the method with real evidence. **The day's cash goes here first.**
- **Alt-ladder rungs** (fitted from the main line, DK cheaper than the other books): **42 legs, -28% ROI vs +9% expected (about 3 SE below)**. The fitted EV is overstated, and on 10-27 Pick6's flat -137 was counted as an "other book" (fixed). **Paper only** until 100 more graded rungs show ROI >= 0.
- Pick6 promo entries built on the fly (Tatum/Harper 10-27): not on the card, lost. **Only bet what the card lists.**
- Blowout/rest unders on stars (H3): 7-5 on 12 so far, high variance (Tatum 40 in OT). Never the only reason for a leg.

## Ranked methods (best first)
1. **No-sweat tokens / profit boosts.** Each $5 token is worth ~$2.20–2.75 in expected cash when placed on a single at **+200 to +400** that is fair or better vs other books (EV = S·[(p·D − 1) + (1 − p)·0.70]). Four tokens ≈ **+$9–11**. One token per independent event; never two on correlated outcomes. Check each token's eligible market and max refund first.
2. **Bonus-bet refunds:** use within 7 days, **unhedged**, on fair-or-better singles at **+300 to +500** (~70–75% conversion). Bonus stake isn't returned on a win.
3. **Price-edge singles** (`engine/edge_scan.py`): DK beats the sharp books' fair odds by ≥ 2% and the all-book consensus by ≥ 0. $1 each (cap $1.50), max 3/day, open exposure ≤ 25% of bankroll.
4. **Pick6 2–3 pick entries** only when every leg's sharp-implied chance at the Pick6 line is ≥ 59–60% (≥ 0.58/m for a leg with multiplier m). Discounted 0.5–0.8x legs almost never qualify.
5. **Alt-line rungs** only with ≥ 8–10% modeled EV from a per-player distribution fitted to the sharp main line; $0.25–0.50.
6. **2-leg parlays of qualifying legs** in different games, $1, or to meet a boost's leg requirement. Never unboosted same-game parlays; never 4+ legs.

## Avoid
Discounted Pick6 H+R+RBI stacks, unboosted SGPs, 4+ leg parlays, hedging bonus bets, chasing losses, betting above ~2x Kelly.

## Daily automation
- Afternoon card runs `edge_scan.py`: **price-edge legs**, a best 2-leg slip, and **no-sweat token candidates** (+150..+450, fair or better, with token EV).
- MLB days: an on-demand `mlbprops` odds snapshot (~6 credits per game) adds batter RBI / runs / TB / HR / H+R+RBI markets for token hunting.
- Late update re-checks prices before first pitch/tip.

## Track (proof it works)
CLV vs the closing sharp price on every bet (primary), realized vs expected ROI by method, token/bonus conversion, drawdown, any DraftKings limit or promo change (winning scan bettors can get limited).

## The daily slip method (user, 2026-11-01)
What has worked live so far: combine the data (price edges, matchup context, role changes from injuries) into
1. **Safe slips:** singles or short boosted parlays (<= 3x) on the strongest legs; these pay for the day.
2. **One boosted long shot:** the day's biggest promo boost (e.g. 50% NBA SGPx) on 4-5 legs that each have sharp support.
The safe slips cover the long shot's stake; the long shot is the profit engine. Record/Live Report.md tracks both tiers (safe / mid / long shot / hedge, boosted vs not) after tool costs.
Live management: no cash-outs on boosted tickets (cash-out drops the boost); hedge the last weak leg live when a loss would hurt (costs ~ the book's margin, far less than a cash-out).
Honest check: as of 11-01, one long shot carries the record (without it: -$20.86 over 13 bets). Judge the method after 30+ days, not 2.
