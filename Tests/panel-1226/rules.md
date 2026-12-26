# 12/26 panel: RULES review of card_v1.md

Sources: System/Promo Rules.md (Pick6 section and W5WKRZ, which is listed twice with the same terms), System/Daily Workflow.md (consistency rules), data/pick6_promos/2026-12-26.csv, Tests/panel-1226/slate1340.csv (to look up games and teams).
Implied bank from the card's Kelly numbers is about $95.5 (every slip's half-Kelly $ divided by its Kelly fraction gives $94-97; the SGPx gives $95.8). That fits "cap $9 = 10% of bank".

## Verdicts

| # | Slip | Verdict | Rule that decides it |
|---|---|---|---|
| P1 | Powell LESS 22.5 [boost] + Wolf LESS 5.5 reb, $2, 3.9x | LEGAL (stake: see sizing) | One promo pick; lightning = "1.3x multiplier pick (both sides)", so LESS is allowed; 2 games (DET@CHI, NOP@BKN), so 2+ teams |
| P2 | Randle MORE 18.5 [discount] + A. Thompson LESS 12.5 pts + Bridges LESS 16.5 pts, $1, 6.0x | LEGAL | Tag icon = "discounted line ... MORE only": side is MORE. Normal payout, so 6.0x is right. 3 games |
| P3 | Jenkins LESS 15.5 [boost] + Sharpe LESS 9.5 pts + **Brandon Miller LESS 3.5 ast**, $1, 7.8x | **UNKNOWN** (Miller partner) | The rules say "Promo picks = everything on the Promos tab ... One per entry". Miller's promo is the *points 19.5 discount*. His assists 3.5 is a regular line, so read literally it is not a promo pick and the entry still has only one. But no rule says whether a promo player's *regular* props can sit next to a different promo. Safe choice: swap Miller out for the next partner at 1.0x from a 4th game (or another game that isn't DET@CHI or NOP@BKN). If he stays, he is legal only if the app adds him at 1.0x as a regular pick and doesn't call him a promo or a conflict. Also: **locks 15:40 ET**, the earliest slip. Under Daily Workflow rule 6 it has to be placed first |
| P4 | Murphy MORE 16.5 [boost] + Wagler LESS 15.5 + Murray-Boyles LESS 6.5 reb, $1, 7.8x | LEGAL | One promo pick, boost side is free, 3 games |
| P5 | Barrett LESS 19.5 [boost] + Edey LESS 7.5 reb + I. Joe LESS 15.5, $1, 7.8x | LEGAL | Same as above. (Barrett's team is blank in slate1340; legal anyway because every leg is from a different game) |
| P6 | Bane MORE 19.5 [boost] + Risacher LESS 12.5 + Huerter LESS 9.5, $1, 7.8x | LEGAL (stake: see sizing) | Same as above. Note: Bane has teammate_out=True in the slate. That isn't a rules issue, but rule 5 requires a news check |
| S1 | SGPx Oubre U12.5 pts + K. George U7.5 ast (IND@UTA) + Vucevic O10.5 pts (TOR@ORL), $1.14 | LEGAL | W5WKRZ: "12/26/2026 NBA SGP/SGPx only, 3+ legs, total +100 or longer, max $10". It is 2 games with a same-game pair, so it's a real SGPx (not a regular parlay, per the 12/19 lesson). It has 3 legs, est +632 is at least +100, and $1.14 is under $10. Props only (rule 8). The token must be selected in the betslip BEFORE placing |

Checks that apply to all slips:
- **One promo pick per entry:** P1-P6 each hold exactly one. PASS.
- **One prop per player:** no player appears twice. PASS.
- **Promo player reused:** each promo player is used once. The only promo player who also shows up as a partner is Miller (P3, see above). Keyonte George is a Pick6 boost player and also a leg in the SGPx. That is a different product and promo, so there is no rule conflict.
- **2+ teams:** every Pick6 slip has each leg from a different game, so this passes no matter what. Caution: the team column in slate1340 looks unreliable (Barrett is blank, and several players are tagged with the home team). promo_check.py checks this rule with `team`, so if a slip ever takes two legs from one game, check the teams by hand.
- **3-pick promo cap $10 total (12/18):** 3-pick stakes add up to $5 (P2-P6), and every single entry is $1. PASS under either reading (per entry or across all entries).
- **Payouts:** 2-pick 3x x 1.3 = 3.9x; 3-pick 6x (discount, normal pay); 3-pick 6x x 1.3 = 7.8x. All correct, **as long as** every partner shows 1.0x in the app. The card already flags this.
- **Lock time:** the rules files say nothing about when a Pick6 entry locks. UNKNOWN from the text. Safe assumption: place each entry before its earliest game (the card's "lock" column). Order of placement: P3 (15:40), then P1/P2/P4 (18:10), then P5/P6 (19:10). The SGPx (IND@UTA, TOR@ORL) goes in before its first tip.
- **Freshness (rule 2) and news (rule 5):** the card is stamped odds 13:43 and injuries 13:30. Rule 2 requires a re-pull if the card is more than 30 minutes old or a line on screen differs. Rule 5 requires checking the injury report for every listed player before final. The hourly injury pull lands about 14:00/15:00, so re-check before P3 locks at 15:40.

## Arithmetic check (recomputed from the card's own probabilities)

| Slip | Hit (card / recomputed) | EV (card / recomputed) | Full Kelly at $95.5 bank | Half Kelly | Stake |
|---|---|---|---|---|---|
| P1 | 29.8 / 29.76 | +16.1 / +16.08 | $5.29 | $2.64 | $2 |
| P2 | 18.5 / 18.53 | +11.3 / +11.16 | $2.13 | $1.07 | $1 |
| P3 | 14.1 / 14.06 | +9.6 / +9.67 | $1.36 | $0.67 | $1 |
| P4 | 14.0 / 14.01 | +9.4 / +9.25 | $1.30 | $0.66 | $1 |
| P5 | 13.7 / 13.74 | +7.2 / +7.15 | $1.00 | $0.50 | $1 |
| P6 | 13.5 / 13.50 | +5.3 / +5.27 | $0.74 | $0.37 | $1 |

The differences are 0.15 points or less. That is consistent with the card using unrounded p's, so there are **no arithmetic errors**. Kelly is f = EV/(M-1).

SGPx W5WKRZ (EV = p*(1+1.25*(D-1)) - 1):
- Hit = 0.502 x 0.504 x 0.528 = 0.1336. Card says 0.134. OK.
- EV at +632 (D 7.32) = 0.1336 x 8.90 - 1 = **+18.9%**. Card says +19.0% (rounding). OK.
- Break-even: D-1 = (1/p - 1)/1.25 = **+519**. OK.
- Take-at +549 = the price where EV = +5%: (1.05/p - 1)/1.25 = +549. OK. (The card should say that +549 means "+5% EV".)
- Kelly: b = 1.25 x 6.32 = 7.90, f = (p*b - q)/b = 2.39%, so full Kelly is $2.29 and half Kelly is **$1.14** at a $95.75 bank. OK.
- Note: the legs at their own prices multiply to +696 as a plain parlay. The card's +632 is an estimate that already includes a same-game cut. Use DK's actual quote: bet only if it is at least **+549**, and recompute the stake at that price. The card notes "hit prob assumes independence" for an under/under pair in the same game. That is a modeling caveat, not a rules problem.
- Runners-up recompute to 18.75 / 16.4 / 16.6 (card: 18.9 / 16.1 / 16.2). Same rounding size as above. Picking the highest hit inside the rule-7 band is correct.

## Sizing vs Daily Workflow rule 4

- SGPx: rule 4 says "SGP/SGPx 0.5 Kelly". The card uses 0.5 Kelly ($1.14). **COMPLIANT.**
- Pick6: rule 4 says **"Pick6 slips $1 at ~1/6 hit rate"**, which is a flat $1. The new builder instead uses half Kelly rounded to whole dollars between $1 and $3, with a 10%-of-bank cap ($9). **This conflicts with the written rule** in two places:
  1. P1 is staked **$2**, but the written rule gives $1. (You could argue P1 is outside the rule: it is a 2-pick at 29.8% hit, not "~1/6". The rule doesn't carve that out, though.)
  2. P3-P6: the $1 floor makes the stake **bigger** than half Kelly (1.5x to 2.7x). P5 is at full Kelly and **P6 is at 1.35x full Kelly** ($1 vs $0.74). The builder's label "half Kelly" is wrong for those four slips. P6 also has the thinnest edge (+5.3%) and sits right on the +5% cutoff.
- **Which governs:** the written Daily Workflow rule 4. It is the fixed "consistency rule so every chat gives the same card". Rule 3 bans ad-hoc changes, and the builder's sizing isn't written anywhere in System/. Under the written rule, the card becomes 6 x $1 = **$6** (P1 drops to $1). If the user wants the builder's sizing, rule 4 needs to be edited first (for example: "Pick6 promo slips: 0.5 Kelly, whole dollars $1-3, total <= 10% of bank, skip a slip whose half Kelly is under $0.50"). Under that wording, P6 at $0.37 would be dropped, and promo_check / the builder would then match the docs.
