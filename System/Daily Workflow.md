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
`promo night, bal 54.17` + promo Details screenshots + Pick6 board screenshots. Then placed-slip screenshots as bets go in.

## What Claude does
Skill `prop-lab-promo-night`: re-anchor balance, read the board/card, transcribe Pick6 multipliers + refit, read promo terms, price, build (ring builder / promo_check), exact-price stakes, log placed bets.
