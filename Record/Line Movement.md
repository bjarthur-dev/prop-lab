# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1234, ncaaf 162, nfl 37)
1132 games with 2+ snapshots. Brier (lower = more accurate): open 0.1610, close 0.1591 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 214 | 47.0% | 48.5% | 53.3% | +6.3 | 2.9 |
| 2-4 pts | 204 | 51.3% | 54.2% | 55.4% | +4.0 | 3.2 |
| 4-8 pts | 146 | 48.2% | 53.6% | 51.4% | +3.2 | 3.9 |
| 8-100 pts | 42 | 49.5% | 61.4% | 64.3% | +14.8 | 7.3 |

## NBA player props (over side, same line at open and close)
248 props with 2+ snapshots. Brier (lower = more accurate): open 0.2426, close 0.2452 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 59 | 50.4% | 51.8% | 49.2% | -1.2 | 6.5 |
| 2-4 pts | 61 | 50.2% | 53.0% | 44.3% | -6.0 | 6.4 |
| 4-8 pts | 30 | 47.1% | 52.4% | 50.0% | +2.9 | 9.1 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
15118 player-stat-days with an open and a close snapshot (median gap 5.9 h).
Average miss: open mean 3.06, close mean 3.05 (close more accurate).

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

### Forward test (from Nov 15, 8645 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 30 | 0.32 | +0.49 ± 0.31 | 153% |
| ast | 0.25-0.75 | 165 | 0.38 | +0.52 ± 0.18 | 136% |
| ast | 0.75-1.5 | 17 | 0.92 | +0.29 ± 0.61 | 32% |
| pra | 0.25-0.75 | 342 | 0.45 | -0.04 ± 0.42 | -9% |
| pra | 0.75-1.5 | 121 | 0.99 | +0.74 ± 0.67 | 75% |
| pra | 1.5-99 | 37 | 2.34 | +2.35 ± 1.20 | 100% |
| pts | 0.25-0.75 | 470 | 0.46 | +0.00 ± 0.30 | 1% |
| pts | 0.75-1.5 | 219 | 0.99 | +0.96 ± 0.47 | 97% |
| pts | 1.5-99 | 51 | 2.12 | +2.53 ± 0.81 | 120% |
| reb | 0.25-0.75 | 231 | 0.37 | +0.34 ± 0.19 | 90% |
| reb | 0.75-1.5 | 20 | 0.93 | +0.27 ± 0.74 | 29% |
| ALL | 0.25-0.75 | 1238 | 0.43 | +0.13 ± 0.17 | 31% |
| ALL | 0.75-1.5 | 377 | 0.98 | +0.82 ± 0.35 | 84% |
| ALL | 1.5-99 | 91 | 2.20 | +2.43 ± 0.66 | 110% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.