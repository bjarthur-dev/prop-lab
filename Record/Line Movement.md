# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1589, ncaaf 171, nfl 54)
1449 games with 2+ snapshots. Brier (lower = more accurate): open 0.1608, close 0.1593 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 291 | 47.6% | 49.1% | 54.0% | +6.3 | 2.4 |
| 2-4 pts | 256 | 51.2% | 54.0% | 55.5% | +4.3 | 2.8 |
| 4-8 pts | 190 | 48.6% | 54.1% | 51.1% | +2.4 | 3.4 |
| 8-100 pts | 46 | 50.2% | 62.1% | 65.2% | +15.0 | 7.0 |

## NBA player props (over side, same line at open and close)
322 props with 2+ snapshots. Brier (lower = more accurate): open 0.2437, close 0.2456 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 79 | 50.2% | 51.6% | 54.4% | +4.3 | 5.6 |
| 2-4 pts | 79 | 49.8% | 52.6% | 49.4% | -0.4 | 5.6 |
| 4-8 pts | 35 | 46.8% | 52.1% | 42.9% | -3.9 | 8.4 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
19509 player-stat-days with an open and a close snapshot (median gap 6.5 h).
Average miss: open mean 3.09, close mean 3.08 (close more accurate).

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

### Forward test (from Nov 15, 13036 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 47 | 0.34 | +0.49 ± 0.28 | 145% |
| ast | 0.25-0.75 | 275 | 0.38 | +0.48 ± 0.14 | 127% |
| ast | 0.75-1.5 | 31 | 0.93 | +1.00 ± 0.56 | 108% |
| pra | 0.25-0.75 | 563 | 0.46 | +0.35 ± 0.34 | 75% |
| pra | 0.75-1.5 | 211 | 0.99 | +0.79 ± 0.53 | 79% |
| pra | 1.5-99 | 75 | 2.35 | +2.71 ± 0.92 | 115% |
| pts | 0.25-0.75 | 728 | 0.46 | +0.04 ± 0.24 | 8% |
| pts | 0.75-1.5 | 351 | 0.99 | +0.82 ± 0.36 | 83% |
| pts | 1.5-99 | 98 | 2.12 | +2.05 ± 0.66 | 96% |
| reb | 0.25-0.75 | 391 | 0.38 | +0.21 ± 0.14 | 55% |
| reb | 0.75-1.5 | 36 | 0.96 | +0.52 ± 0.51 | 54% |
| ALL | 0.25-0.75 | 2004 | 0.43 | +0.23 ± 0.13 | 53% |
| ALL | 0.75-1.5 | 629 | 0.99 | +0.80 ± 0.27 | 81% |
| ALL | 1.5-99 | 178 | 2.21 | +2.31 ± 0.53 | 105% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.