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
- **SGP** = all legs one game. **SGPx** = 2+ games AND at least one same-game pair. Three singles from three games is a *regular parlay* and does NOT take an SGP(x) boost (12/19, again on the 12/22 auto-card).
- Respect min legs, min total odds (+100 / +200 / +400) and max stake.
- **NFL rush attempts can't go in an SGP/SGPx** (12/19).
- A boost on a regular cross-game parlay beats an SGP boost of the same size (no same-game price cut).

## Bet-and-get
- The qualifier is a separate bet: usually $10 minimum, **no boost allowed on it**, its own leg/odds rules, sometimes must settle by a deadline. The reward token arrives when the qualifier is placed (12/20).
- Price the package (forced -EV qualifier + token) jointly; skip it when the package's log-growth is negative.

## King of the Court
- NBA single player prop or same-player parlay, every leg -200 or longer, $5 minimum. The bet does not need to win; the share pays if that player leads the night in P+R+A. Shares are split by how many bettors picked the winner (popular winners pay ~$30-90, unpopular ones hundreds).

## Pick6
- Entries need 2+ teams, one prop per player, at most one promo pick.
- 3-pick promo entries capped at $10 total (12/18).
- **Gimme nights (user rule 12/16):** every entry = gimme + exactly 2 picks, $1 each, entries = min(10, floor(cash)); the two picks from different games; no other prop on the gimme player; picks 1x or 0.9x only (never 0.8x or >= 1.1x) with mult x p >= 0.50; each pick used once across the ring; no other promo (e.g. a 30% winnings boost) on a gimme entry; single sport (corrected 12/23).
- **Pick6 30% winnings boost (ID YWJR81-type, 12/23 terms):** NBA entry, **4- to 8-pick entries only** (no 2/3-pick), max $25 entry, max $150 reward, 1 redemption per token, boost calculated on the **base payout**. Goes on a separate non-gimme entry. Break-even: the 4-pick's all-1x base payout B must satisfy q x 1.3B >= 1 (q = product of fair p x mult); with picks at ~0.53 that needs B >= ~10x. Check the base payout the app shows before entering.

## Tools
- `python engine/pick6_ring.py SLATE.csv --gimme "Name" --cash X` builds the gimme ring (value = shrunk p x predicted multiplier, 2/game cap, optimal pairing) and runs promo_check on it.
- `python engine/pick6_mults.py scan ODDS.csv` predicts every Pick6 multiplier from the books and ranks sides by value; `fit` retrains from data/pick6_mults/*.csv (add every screenshot batch there: player,game,stat,line,more_mult,less_mult).
