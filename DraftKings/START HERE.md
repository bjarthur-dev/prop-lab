---
description: Front door for every DraftKings promo screenshot. Read first in any new chat; routes to Sportsbook, Pick6 or Predictions.
---

**Read `System/January Plan.md` first (through 1/31/2027). Its limits come before every sizing rule here.**

# DraftKings: start here

Set up 12/28/2026. Everything older is still in the vault: see [[File Map]]. Restore point from just before this setup: commit `2f7f5cf0f07450719000db3e684af74a35a71fea`.

## What the user sends
`/prop-lab-promo-night bal 161.63` plus screenshots of the promos (the Details/terms screen, not only the banner). The balance can come from the DK header in any screenshot instead. For Predictions, also say `pred 0.21` (that wallet is separate).

**One new chat per day.** Keep that day's follow-ups (prices, placed slips, live questions) in the same chat, then start fresh tomorrow. Long chats lose old details; these files don't.

## The app (built 12/30)
**Prop desk** https://claude.ai/artifact/FHCenPgC4MV2SYoB2JTLzw holds the user's open bets, balances, bonus bets, slip builder, every DK prop, the live Bitcoin page and an assistant. **Sync it first in every chat: [[App Sync]].**
- A message starting "Check this ... slip" was copied from the app: re-price those exact legs with a fresh pull.
- The app's slip builder is a first look. The card still comes from the steps below, with fresh odds, injuries and the promo's own terms.
- The older Bitcoin-only app still works alone, but it doesn't share the bankroll.

## Which section
| Screenshot shows | Section | Playbook |
|---|---|---|
| Profit boost, SGP/SGPx, parlay, single, live boost, bonus bet, bet & get, King of the Court | Sportsbook | [[DraftKings/Sportsbook/Playbook]] |
| Pick6 board, Promos tab (tag or lightning icon), gimme, winnings boost | Pick6 | [[DraftKings/Pick6/Playbook]] |
| Predictions tab: crypto, politics, sports contracts, Above/Below or Yes/No with % prices | Predictions | [[DraftKings/Predictions/Playbook]] |

## Every time, in this order
1. `git pull`, then sync the app ([[App Sync]]). Read this page, the section playbook and `System/Promo Rules.md`.
2. Settle anything open from official box scores. Re-anchor the balance with `engine/balance.py --anchor`. Sportsbook and Pick6 share one balance; Predictions has its own.
3. Read the promo's terms. New terms go into `System/Promo Rules.md` before pricing.
4. Pull fresh odds and the injury report. Nothing older than 30 minutes goes on a card.
5. Run the section's tool. The tool's answer is the card; no hand-made models.
6. Reply: place or pass, exact legs, exact stake, the worst price to accept, when it locks.
7. When the user shows a placed slip, log it right away with `decision = bet`, then run `engine/balance.py` and `engine/sections.py`.
8. Pushed to GitHub or it didn't happen. Anything learned goes in `System/Lessons.md`, so no chat is the only copy.

## Rules that hold in every section
- **No promo, no bet.** The price of a normal DK bet is worse than fair almost everywhere we have looked.
- **Never put most of a wallet on one bet,** however likely it looks. State the chance of losing it.
- **"Pass" is a normal answer.** A boost is not a reason to bet if the boosted price is still short.
- **No raising stakes after losses.** Tested 12/27: players are not "due", and the simulated chase went bust 36% of the time.
- **One chat places bets.** Others only check.

## Which rules win when files disagree
This hub, then `System/Promo Rules.md`, then `System/Boost Playbook.md` (section "CURRENT RULES v2"), then `System/Lessons.md`. `System/Rules.md`, `System/Pick6 Plan.md` and `System/Bankroll Growth Plan.md` are history: keep for the reasoning, don't take numbers from them.

## Scoreboards
[[DraftKings/Sportsbook/Record]] · [[DraftKings/Pick6/Record]] · [[DraftKings/Predictions/Record]] · [[Audit]] · [[Calibration]] · [[CLV]]
