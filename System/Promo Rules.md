---
description: Every promo rule we have learned (often the hard way). Read before building any promo slip; engine/promo_check.py enforces these.
---
# Promo rules

Run `python engine/promo_check.py slips.json` on every promo slate before sending it. It rejects slips that break these.

## Always
- Read the promo's own **Details / Terms** screen, not the banner. Screenshot it into the chat.
- One promo per bet/entry unless the terms say they stack.
- Cashing out cancels a boost and forfeits promo rewards (bet-and-get tokens, Climb the Threes, King of the Court).

## DK profit boosts
- Token goes on before placing. Cash or DK Dollars only (**DK Dollars do work with boosts and No Sweat**). Cash out = token gone; whole bet voided = token returned.
- **SGP** = all legs one game. **SGPx** = 2+ games AND at least one same-game pair. Three singles from three games is a *regular parlay* and does NOT take an SGP(x) boost (12/19, again on the 12/22 auto-card).
- Respect min legs, min total odds (+100 / +200 / +400) and max stake.
- **NFL rush attempts can't go in an SGP/SGPx** (12/19).
- A boost on a regular cross-game parlay beats an SGP boost of the same size (no same-game price cut).

- **NBA 25% SGP(X) boost (ID W5WKRZ, 12/26 terms):** one token, 12/26/2026 NBA SGP or SGPx only, 3+ legs, total odds +100 or longer, max $10, profit only, select token before placing, expires at the end of the last 12/26 game.

- **NBA 25% SGP(X), daily repeats:** 1PWXQ7 (12/27) and 65VE35 (12/28). Same terms as W5WKRZ: one token, 3+ legs, total +100 or longer, max $10, that day's NBA only.
- **NBA 30% SGP(X) (ID YW4E88, 12/29):** one token, 3+ legs, total +100 or longer, max $10, profit only, 12/29 NBA only, select token before placing.
- **Miami FL @ Utah 20% (ID N5X09W):** one token, Single or SGP on the 12/30 7:30 PM ET game, total -200 or longer, max $10. Rule 6 (funding source) was cut off in the screenshot.
- **NFL 30% parlay (ID 65K8K1, 12/27):** Parlay / SGP / SGPx, 4+ legs, total +300 or longer, max $10, that day's NFL only.

- **NBA 30% SGP(X) (ID YW4E88, 12/29):** one token, 12/29 NBA SGP/SGPx only, 3+ legs, total +100 or longer, max $10, ends after the last 12/29 game.
- **Miami FL @ Utah 20% (ID N5X09W):** one token, 12/30 7:30 PM ET game only, single or SGP, total -200 or longer, max $10. Usable any time before the game ends.

- **NBA bet $10, get 40% boost (ID QRXOXZ, 12/30):** qualifier = $10 on an NBA parlay/SGP/SGPx, 2+ legs, +400 or longer, token selected first, placed AND settled by 12/30 11:59 PM ET. Reward = one 40% boost for an NBA parlay/SGP/SGPx, 2+ legs, +400 or longer, max $10, also gone at 12/30 11:59 PM ET. Cash or DK Dollars only.
- **50% NBA SGP(x) (12/30):** 3+ legs, +100 or longer, max $10, 12/30 games only.
- **TNF Week 17 No Sweat (ID 3V49PZ):** BAL@CIN 12/31 single or SGP, -200 or longer, cash or DK Dollars, loss back as a bonus bet up to $10, bonus lasts 7 days.
- **King of the Court 12/29 (GNXPR4):** Flagg led with 60; $47 bonus bet; singles, parlays, SGP, SGPx, all sports, no minimum odds shown, expires about 1/5, one toggle (looks like one bet for the whole amount).

## Live and time-window boosts (DK)
- **NBA Live Game Leader 30% (12/23 terms):** live "Game Leaders" markets only (Most Points / Threes / Rebounds / Assists / PRA), **singles only**, odds **-200 or longer**, max $10 wager, profit boost. Ties settle by **dead heat** (split payout). Price with `engine/live_leaders.py` using **live** lines (`nbalive:` tag), never pregame stats alone. Best timing: halftime.
- **NBA After Dark 20% (12/23 terms):** singles / parlays / SGP / SGPx on games tipping **after 8 PM ET**, every leg -200 or longer, max $10, prematch or live.
- Live-boost lesson (12/23 DEN@LAL): halftime base-stat model said Luka most points 64%; the live market said 61% and Luka threes +115 was the better bet. Denver won by 22, Luka played 24 min, Murray swept all four leader markets. Blowout = stars sit; the live lines price that.

## Open tokens
- **Bells & Boosts 50% profit boost (ID JGX572, claimed 12/24):** one token, any **12/25/2026 NFL or NBA** Single / Parlay / SGP / SGPx. **Total** odds -200 or longer, max $10 wager, boost on profit only, select token in the betslip BEFORE placing, expires after the last 12/25 NFL/NBA game. Price on 12/25 morning (fresh injuries): boost EV = p*(1+1.5*(D-1)) - 1. Candidates: single props/alts at +100..+300 with fair edge (6+ books), or a 2-3 leg SGP(x) of fair legs; half Kelly for SGP(x), cap $10.

- **Swishmas NBA 50% parlay boost (ID GNR7P2, seen 12/24):** one token, **12/25/2026 NBA** Parlay / SGP / SGPx only (no singles). Parlays need **3+ legs**; **total odds +300 or longer**; max $10; profit boost; limited claims (15.2k left at 17:26). Best use: a 3-leg cross-game parlay of our +EV legs (no SGP correlation cut), total about +300..+450. Fair 3-leg at +350 with normal vig ~ +20% boosted; with edge legs +30%+.
- **Paul v Doumbe Method of Victory 30% (ID 0K0205, 12/24 only):** MoV single only, max $10, expires at end of the fight.

- **NBA 25% SGP(X) boost (ID W5WKRZ, 12/26 terms):** one token, 12/26/2026 NBA SGP/SGPx only, 3+ legs, total +100 or longer, max $10, profit only, select token BEFORE placing, expires after the last 12/26 game.

## Bet-and-get
- The qualifier is a separate bet: usually $10 minimum, **no boost allowed on it**, its own leg/odds rules, sometimes must settle by a deadline. The reward token arrives when the qualifier is placed (12/20).
- Price the package (forced -EV qualifier + token) jointly; skip it when the package's log-growth is negative.

## King contests (prize pools; checked 12/31 against DraftKings Network, DK Support posts and trackers)
**King of the Court (NBA)**
- Usually every Tuesday of the regular season (none on 12/8). Opt in, one token per contest day. $5 minimum; betting more doesn't raise the share. Cash or DK Dollars, no bonus bets, no boost with it.
- Pregame single player prop or same-player parlay, every leg -200 or longer. Headers on our 12/29 terms: Points, Threes, Rebounds, Assists, Combos, Defense, Game Leaders.
- The player must lead everyone that day in points + rebounds + assists. **The bet can lose and still pay.** Pool $1M (opener $5M; $2M late last season), split evenly among his backers.
- **Tie rule since 12/1/2026:** the pool is split between the tied players first, then among each one's backers.
- Paid as one bonus bet, next day in practice, terms say up to 72 business hours. Lasts 7 days. Cashed out or voided bets don't count.
- **How to pick** (Record/King of the Court Study.md): chance to lead x (pool / backers). The favorite pays least: about $12 a night in bonus bets over 209 nights, against $19 to $21 for the next best names. It's worth a $5 bet every time it runs.

**King of the End Zone (NFL):** single on First TD, Anytime TD or 2+ TDs, $5 minimum, pregame. Player must score the day's or game's longest touchdown; passers don't count, defenses can. $2M to $5M. None in weeks 9-15; it ran on Wild Card and Divisional Saturdays last January, so look for it.
**King of the Crease (NHL):** goalie with the most saves. $250K to $500K. One week's terms said $10 minimum singles. Ties share the pool.
**Ice Breaker (NHL):** First Goalscorer single, $5 minimum. Either the first goal of one game or the quickest goal of the 7 PM slate. $250K to $500K.

## Pick6
- **Voids (official rules, 12/31):** a result exactly on the line is void, and so is a player who never plays (NFL: at least one snap). The slip drops to the smaller size and pays that base payout. All but one pick void = entry refunded (that is why #731 came back). **Pardon:** a MORE pick is void if the player leaves in the first half and never returns (NFL not kickers or defenders, NBA, WNBA). LESS gets no pardon.
- Entries need 2+ teams, one prop per player, at most one promo pick. **Promo picks = everything on the Promos tab**: tag icon = discounted line (e.g. Stroud 215.5 -> 197.5, MORE only), lightning icon = 1.3x multiplier pick (both sides). One per entry.
- Contest Fill Rate screen = how much room is left per pick level (Standard vs Promo contests). Does not change payouts or odds; ignore unless a contest nears 100% before kickoff.
- 3-pick promo entries capped at $10 total (12/18).
- 12/26: after five 3-pick entries on one promo player ($6), the app allowed only 2-picks with him. Exact limit unknown; screenshot the message.
- **Gimme nights (user rule 12/16):** every entry = gimme + exactly 2 picks, $1 each, entries = min(10, floor(cash)); the two picks from different games; no other prop on the gimme player; picks 1x or 0.9x only (never 0.8x or >= 1.1x) with mult x p >= 0.50; each pick used once across the ring; no other promo (e.g. a 30% winnings boost) on a gimme entry; single sport (corrected 12/23).
- **Pick6 30% winnings boost (ID YWJR81-type, 12/23 terms):** NBA entry, **4- to 8-pick entries only** (no 2/3-pick), max $25 entry, max $150 reward, 1 redemption per token, boost calculated on the **base payout**. Goes on a separate non-gimme entry. Break-even: the 4-pick's all-1x base payout B must satisfy q x 1.3B >= 1 (q = product of fair p x mult); with picks at ~0.53 that needs B >= ~10x. Check the base payout the app shows before entering.

## Tools
- `python engine/pick6_ring.py SLATE.csv --gimme "Name" --cash X` builds the gimme ring (value = shrunk p x predicted multiplier, 2/game cap, optimal pairing) and runs promo_check on it.
- `python engine/pick6_mults.py scan ODDS.csv` predicts every Pick6 multiplier from the books and ranks sides by value; `fit` retrains from data/pick6_mults/*.csv (add every screenshot batch there: player,game,stat,line,more_mult,less_mult).

## Predictions (separate wallet)
- 30% Crypto Profit Boost (78Y00V, 12/28): any crypto single, no combos, $25 max, ends 11:59 PM ET.
- **25% Crypto Trade Match (PW6KJ8, 12/29):** 25% of the FIRST crypto single after opt-in, paid in Predictions Dollars win or lose, max $10 on a $40 trade, one per customer, ends 11:59 PM ET. Paid $10 instantly on a $44.65 trade at 96c (12/29), so no low price cap. Not known: whether selling early takes it back.
- **40% Crypto Profit Boost (8W2Q5O, 12/30):** one crypto single, max $25, no combos, ends 11:59 PM ET. Whether Predictions Dollars work with it is not known.
- **Predictions Dollars** (draftkings.com/predictions-terms, earlier promo): single-use, can't be withdrawn, expire in a year, but the full payout of a trade made with them goes to cash. Worth about 95c per $1.
- 12 Days of Crypto Sweepstakes (5X6JWE, 12/21/2026 9 AM to 1/1/2027 11:59 PM ET): $5+ crypto trade per day = one entry, max 12; no purchase necessary, see Official Rules.

## Crypto Spend and Get (Predictions, seen 12/31, ID W5J7JJ)
- Opt in, spend at least $50 in crypto trades by 11:59 PM ET, get $5 in Predictions Dollars. The bar reads "$0 / $50 TRADED", so it adds up across trades.
- Best use: about $10 at a time on sides priced 88 to 95% where the two prices add to 104 or less, on different closing times. Costs about $1.25 on average for about $4.75 of value.
- Not stated on the screenshot: whether Predictions Dollars, boosted trades or selling early count. Check the bar after the first trade.

## Bonus bets: the guaranteed way (12/31)
- Bonus bet on an underdog moneyline at DraftKings (+200 to +350), cash on the favorite at a **different** legal sportsbook. Keeps about 60 to 66 cents per bonus dollar, whoever wins. Cash needed: bonus x (DK decimal - 1) / favorite decimal.
- Never both sides at DraftKings. Its promo terms have said betting both sides of a market voids the promotion, and "abuse" is its own call.
- With the user's ~$173, growth math rates a sure ~$30 about the same as the best gamble (average ~$38, wins ~23 to 28%). Ask which he wants.
