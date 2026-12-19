# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1432, ncaaf 166, nfl 40)
1300 games with 2+ snapshots. Brier (lower = more accurate): open 0.1596, close 0.1576 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 251 | 48.0% | 49.5% | 55.0% | +7.0 | 2.6 |
| 2-4 pts | 233 | 51.5% | 54.4% | 56.2% | +4.7 | 3.0 |
| 4-8 pts | 172 | 48.5% | 54.0% | 52.3% | +3.8 | 3.6 |
| 8-100 pts | 43 | 49.7% | 61.6% | 65.1% | +15.4 | 7.2 |

## NBA player props (over side, same line at open and close)
294 props with 2+ snapshots. Brier (lower = more accurate): open 0.2437, close 0.2453 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 71 | 49.9% | 51.3% | 52.1% | +2.2 | 5.9 |
| 2-4 pts | 75 | 49.7% | 52.5% | 50.7% | +1.0 | 5.7 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
18068 player-stat-days with an open and a close snapshot (median gap 6.4 h).
Average miss: open mean 3.09, close mean 3.07 (close more accurate).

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

### Forward test (from Nov 15, 11595 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 40 | 0.33 | +0.60 ± 0.28 | 182% |
| ast | 0.25-0.75 | 237 | 0.38 | +0.49 ± 0.15 | 129% |
| ast | 0.75-1.5 | 25 | 0.92 | +0.71 ± 0.64 | 77% |
| pra | 0.25-0.75 | 504 | 0.46 | +0.30 ± 0.36 | 66% |
| pra | 0.75-1.5 | 189 | 0.99 | +1.02 ± 0.55 | 103% |
| pra | 1.5-99 | 62 | 2.34 | +3.31 ± 0.98 | 141% |
| pts | 0.25-0.75 | 648 | 0.47 | +0.06 ± 0.25 | 13% |
| pts | 0.75-1.5 | 314 | 1.00 | +0.86 ± 0.40 | 87% |
| pts | 1.5-99 | 76 | 2.11 | +2.37 ± 0.73 | 112% |
| reb | 0.25-0.75 | 334 | 0.38 | +0.26 ± 0.15 | 68% |
| reb | 0.75-1.5 | 29 | 0.95 | +0.57 ± 0.62 | 59% |
| ALL | 0.25-0.75 | 1763 | 0.43 | +0.24 ± 0.14 | 55% |
| ALL | 0.75-1.5 | 557 | 0.99 | +0.89 ± 0.29 | 90% |
| ALL | 1.5-99 | 142 | 2.20 | +2.78 ± 0.58 | 126% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.