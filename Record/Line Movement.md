# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1353, ncaaf 163, nfl 50)
1255 games with 2+ snapshots. Brier (lower = more accurate): open 0.1616, close 0.1598 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 243 | 48.1% | 49.6% | 55.6% | +7.4 | 2.7 |
| 2-4 pts | 224 | 51.4% | 54.3% | 54.9% | +3.5 | 3.0 |
| 4-8 pts | 167 | 48.3% | 53.8% | 51.5% | +3.2 | 3.6 |
| 8-100 pts | 44 | 49.5% | 61.2% | 63.6% | +14.2 | 7.2 |

## NBA player props (over side, same line at open and close)
284 props with 2+ snapshots. Brier (lower = more accurate): open 0.2426, close 0.2447 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 69 | 50.1% | 51.5% | 50.7% | +0.6 | 6.0 |
| 2-4 pts | 71 | 49.9% | 52.6% | 47.9% | -2.0 | 5.9 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
16435 player-stat-days with an open and a close snapshot (median gap 6.4 h).
Average miss: open mean 3.08, close mean 3.07 (close more accurate).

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

### Forward test (from Nov 15, 9962 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 35 | 0.32 | +0.67 ± 0.32 | 212% |
| ast | 0.25-0.75 | 204 | 0.38 | +0.56 ± 0.16 | 148% |
| ast | 0.75-1.5 | 22 | 0.92 | +0.22 ± 0.52 | 24% |
| pra | 0.25-0.75 | 418 | 0.46 | +0.18 ± 0.40 | 40% |
| pra | 0.75-1.5 | 157 | 0.99 | +0.96 ± 0.61 | 97% |
| pra | 1.5-99 | 49 | 2.35 | +3.66 ± 1.13 | 156% |
| pts | 0.25-0.75 | 553 | 0.46 | -0.04 ± 0.27 | -9% |
| pts | 0.75-1.5 | 277 | 0.99 | +0.80 ± 0.43 | 81% |
| pts | 1.5-99 | 62 | 2.12 | +2.59 ± 0.82 | 122% |
| reb | 0.25-0.75 | 290 | 0.37 | +0.31 ± 0.16 | 82% |
| reb | 0.75-1.5 | 24 | 0.94 | +0.25 ± 0.70 | 27% |
| ALL | 0.25-0.75 | 1500 | 0.43 | +0.19 ± 0.15 | 43% |
| ALL | 0.75-1.5 | 480 | 0.98 | +0.80 ± 0.32 | 81% |
| ALL | 1.5-99 | 115 | 2.21 | +3.03 ± 0.65 | 137% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.