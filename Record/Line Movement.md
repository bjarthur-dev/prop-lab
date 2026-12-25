# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1634, ncaaf 178, nfl 47)
1465 games with 2+ snapshots. Brier (lower = more accurate): open 0.1581, close 0.1563 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 287 | 47.2% | 48.6% | 54.4% | +7.2 | 2.5 |
| 2-4 pts | 257 | 51.2% | 54.0% | 56.4% | +5.2 | 2.8 |
| 4-8 pts | 190 | 48.8% | 54.3% | 51.6% | +2.8 | 3.4 |
| 8-100 pts | 45 | 50.2% | 62.0% | 66.7% | +16.4 | 7.1 |

## NBA player props (over side, same line at open and close)
346 props with 2+ snapshots. Brier (lower = more accurate): open 0.2432, close 0.2450 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 83 | 50.3% | 51.7% | 54.2% | +3.9 | 5.5 |
| 2-4 pts | 88 | 49.5% | 52.3% | 48.9% | -0.6 | 5.3 |
| 4-8 pts | 35 | 46.8% | 52.1% | 42.9% | -3.9 | 8.4 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
20335 player-stat-days with an open and a close snapshot (median gap 6.4 h).
Average miss: open mean 3.10, close mean 3.09 (close more accurate).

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

### Forward test (from Nov 15, 13862 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 48 | 0.34 | +0.50 ± 0.27 | 150% |
| ast | 0.25-0.75 | 287 | 0.38 | +0.46 ± 0.14 | 121% |
| ast | 0.75-1.5 | 32 | 0.92 | +1.03 ± 0.54 | 111% |
| pra | 0.25-0.75 | 589 | 0.46 | +0.32 ± 0.33 | 71% |
| pra | 0.75-1.5 | 221 | 0.99 | +0.73 ± 0.52 | 74% |
| pra | 1.5-99 | 79 | 2.32 | +2.60 ± 0.89 | 112% |
| pts | 0.25-0.75 | 774 | 0.46 | -0.04 ± 0.23 | -8% |
| pts | 0.75-1.5 | 367 | 1.00 | +0.73 ± 0.36 | 73% |
| pts | 1.5-99 | 104 | 2.10 | +2.09 ± 0.63 | 99% |
| reb | 0.25-0.75 | 409 | 0.38 | +0.19 ± 0.14 | 49% |
| reb | 0.75-1.5 | 41 | 0.95 | +0.57 ± 0.46 | 60% |
| ALL | 0.25-0.75 | 2107 | 0.43 | +0.19 ± 0.13 | 43% |
| ALL | 0.75-1.5 | 661 | 0.99 | +0.73 ± 0.27 | 74% |
| ALL | 1.5-99 | 188 | 2.19 | +2.29 ± 0.51 | 105% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.