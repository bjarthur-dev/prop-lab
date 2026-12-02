# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 912, ncaaf 155, nfl 22)
837 games with 2+ snapshots. Brier (lower = more accurate): open 0.1590, close 0.1564 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 153 | 47.2% | 48.7% | 51.0% | +3.8 | 3.3 |
| 2-4 pts | 151 | 52.9% | 55.7% | 58.3% | +5.4 | 3.6 |
| 4-8 pts | 103 | 48.2% | 53.6% | 55.3% | +7.2 | 4.6 |
| 8-100 pts | 38 | 49.7% | 62.0% | 63.2% | +13.4 | 7.7 |

## NBA player props (over side, same line at open and close)
219 props with 2+ snapshots. Brier (lower = more accurate): open 0.2437, close 0.2464 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 53 | 50.8% | 52.2% | 54.7% | +4.0 | 6.8 |
| 2-4 pts | 52 | 50.5% | 53.3% | 50.0% | -0.5 | 6.9 |
| 4-8 pts | 25 | 47.4% | 52.5% | 44.0% | -3.4 | 9.9 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
12735 player-stat-days with an open and a close snapshot (median gap 5.2 h).
Average miss: open mean 3.05, close mean 3.04 (close more accurate).

### Found on (Oct 24 - Nov 14)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 23 | 0.32 | -0.20 ± 0.31 | -60% |
| ast | 0.25-0.75 | 130 | 0.41 | +0.54 ± 0.20 | 134% |
| pra | 0.25-0.75 | 174 | 0.48 | +0.33 ± 0.63 | 69% |
| pra | 0.75-1.5 | 89 | 1.03 | +2.72 ± 0.89 | 265% |
| pra | 1.5-99 | 50 | 2.48 | +0.95 ± 1.19 | 38% |
| pts | 0.25-0.75 | 412 | 0.46 | +0.89 ± 0.32 | 194% |
| pts | 0.75-1.5 | 138 | 1.02 | +0.63 ± 0.53 | 62% |
| pts | 1.5-99 | 58 | 2.21 | +2.07 ± 0.93 | 93% |
| reb | 0.25-0.75 | 177 | 0.39 | +0.68 ± 0.19 | 176% |
| reb | 0.75-1.5 | 17 | 1.03 | -0.23 ± 0.59 | -22% |
| ALL | 0.25-0.75 | 916 | 0.44 | +0.67 ± 0.19 | 152% |
| ALL | 0.75-1.5 | 251 | 1.02 | +1.36 ± 0.44 | 133% |
| ALL | 1.5-99 | 111 | 2.32 | +1.47 ± 0.73 | 63% |

### Forward test (from Nov 15, 6262 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 22 | 0.31 | +0.38 ± 0.37 | 122% |
| ast | 0.25-0.75 | 119 | 0.38 | +0.54 ± 0.22 | 143% |
| pra | 0.25-0.75 | 234 | 0.45 | +0.02 ± 0.52 | 6% |
| pra | 0.75-1.5 | 73 | 0.99 | +0.02 ± 0.90 | 2% |
| pra | 1.5-99 | 26 | 2.33 | +1.54 ± 1.44 | 66% |
| pts | 0.25-0.75 | 335 | 0.46 | +0.14 ± 0.36 | 31% |
| pts | 0.75-1.5 | 162 | 0.98 | +0.40 ± 0.51 | 41% |
| pts | 1.5-99 | 40 | 2.12 | +2.06 ± 0.81 | 97% |
| reb | 0.25-0.75 | 160 | 0.39 | +0.30 ± 0.22 | 76% |
| reb | 0.75-1.5 | 15 | 0.97 | +0.09 ± 0.65 | 9% |
| ALL | 0.25-0.75 | 870 | 0.43 | +0.20 ± 0.20 | 47% |
| ALL | 0.75-1.5 | 262 | 0.98 | +0.31 ± 0.41 | 32% |
| ALL | 1.5-99 | 68 | 2.19 | +1.85 ± 0.72 | 84% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.