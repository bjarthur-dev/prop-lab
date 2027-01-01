# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1729, ncaaf 189, nfl 55)
1551 games with 2+ snapshots. Brier (lower = more accurate): open 0.1579, close 0.1561 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 301 | 47.2% | 48.6% | 54.2% | +7.0 | 2.4 |
| 2-4 pts | 281 | 50.8% | 53.7% | 57.3% | +6.5 | 2.7 |
| 4-8 pts | 197 | 49.1% | 54.6% | 51.3% | +2.1 | 3.3 |
| 8-100 pts | 47 | 50.2% | 62.0% | 66.0% | +15.7 | 6.9 |

## NBA player props (over side, same line at open and close)
364 props with 2+ snapshots. Brier (lower = more accurate): open 0.2432, close 0.2449 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 86 | 50.4% | 51.7% | 53.5% | +3.1 | 5.4 |
| 2-4 pts | 92 | 49.6% | 52.3% | 51.1% | +1.5 | 5.2 |
| 4-8 pts | 43 | 47.4% | 52.8% | 44.2% | -3.2 | 7.6 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
23007 player-stat-days with an open and a close snapshot (median gap 6.4 h).
Average miss: open mean 3.11, close mean 3.09 (close more accurate).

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

### Forward test (from Nov 15, 16534 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 56 | 0.34 | +0.49 ± 0.24 | 141% |
| ast | 0.25-0.75 | 338 | 0.38 | +0.49 ± 0.13 | 128% |
| ast | 0.75-1.5 | 37 | 0.93 | +0.96 ± 0.48 | 102% |
| pra | 0.25-0.75 | 683 | 0.45 | +0.33 ± 0.31 | 74% |
| pra | 0.75-1.5 | 257 | 1.00 | +0.82 ± 0.49 | 82% |
| pra | 1.5-99 | 106 | 2.35 | +2.31 ± 0.76 | 98% |
| pts | 0.25-0.75 | 892 | 0.46 | +0.09 ± 0.21 | 19% |
| pts | 0.75-1.5 | 432 | 1.00 | +0.78 ± 0.32 | 78% |
| pts | 1.5-99 | 135 | 2.14 | +2.29 ± 0.56 | 107% |
| reb | 0.25-0.75 | 484 | 0.38 | +0.24 ± 0.13 | 62% |
| reb | 0.75-1.5 | 51 | 0.97 | +0.72 ± 0.40 | 74% |
| ALL | 0.25-0.75 | 2453 | 0.43 | +0.25 ± 0.12 | 58% |
| ALL | 0.75-1.5 | 778 | 1.00 | +0.80 ± 0.24 | 80% |
| ALL | 1.5-99 | 247 | 2.23 | +2.29 ± 0.45 | 103% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.