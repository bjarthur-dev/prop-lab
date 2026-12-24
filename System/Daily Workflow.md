---
description: How a betting day runs end to end (what is automatic, what the user sends, what Claude does). Read at the start of any new chat.
---
# Daily workflow

## Automatic (no one has to do anything)
| Time (ET) | What | Output |
|---|---|---|
| 7:07 AM | results.yml: box scores, autosettle, CLV, calibration, balance | Record/CLV.md, Record/Calibration.md, Record/Balance.md |
| 8:17 AM | morning settlement task | Record/<date> Review.md |
| hourly 11 AM-4 PM | injuries.yml: official NBA injury report | data/injuries/nba/latest.csv |
| 2:52 PM | afternoon card task: odds, scans, daily board, card | Inbox/Claude/<date> board.md, Slates/<date> card.md |
| 5:40-11 PM | closes.yml: closing lines every 10 min + injury report | data/odds/*/<date>/close_*.csv, status/injury_alerts.md |
| 6:17 PM | late update task: news + steam veto | late update on the card |

## What the user sends (new chat each day)
One line: **`/prop-lab-promo-night bal 85.70`** (balance from the DK header) + screenshots of every promo you got (Details/terms screen, not just the banner) + the Pick6 board if it's a Pick6 night. Any sport, any promo. Then placed-slip screenshots as bets go in (or My Activity), and live screenshots for live boosts.

The skill then: settles anything open from box scores, re-anchors balance, reads every promo's terms, pulls the right odds for that sport, prices each promo, builds slips, runs promo_check, gives exact stakes + minimum prices, and logs what you place.

## What Claude does
Skill `prop-lab-promo-night`: re-anchor balance, read the board/card, transcribe Pick6 multipliers + refit, read promo terms, price, build (ring builder / promo_check), exact-price stakes, log placed bets.

## Live boosts (in-game)
Send the live market screenshots (e.g. Game Leaders) + the score. Claude pulls `nbalive:player_points,player_threes,player_rebounds,player_assists` and runs `engine/live_leaders.py` (live box + live lines + DK prices -> share, EV, min price, stake). Predictions log to data/live_leaders/preds.csv; grade with `--grade data/box/nba/<date>.csv`.

## Multi-leg settlement
autosettle.py grades singles only. Pick6 entries, parlays and SGP(x) are graded leg by leg from data/box (see the settle snippet in the skill) and written with a csv patch; Pick6 wins are booked at the listed multiplier until the user's DK screen confirms the exact payout.
