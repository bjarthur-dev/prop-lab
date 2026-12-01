# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 878, ncaaf 155, nfl 17)
804 games with 2+ snapshots. Brier (lower = more accurate): open 0.1589, close 0.1560 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 152 | 47.2% | 48.7% | 50.7% | +3.5 | 3.3 |
| 2-4 pts | 144 | 52.8% | 55.6% | 59.7% | +7.0 | 3.7 |
| 4-8 pts | 100 | 48.1% | 53.5% | 57.0% | +8.9 | 4.7 |
| 8-100 pts | 36 | 50.4% | 62.3% | 63.9% | +13.5 | 7.9 |

## NBA player props (over side, same line at open and close)
215 props with 2+ snapshots. Brier (lower = more accurate): open 0.2435, close 0.2464 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 52 | 50.7% | 52.2% | 53.8% | +3.1 | 6.9 |
| 2-4 pts | 51 | 50.5% | 53.3% | 49.0% | -1.5 | 7.0 |
| 4-8 pts | 25 | 47.4% | 52.5% | 44.0% | -3.4 | 9.9 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
12076 player-stat-days with an open and a close snapshot (median gap 5.2 h).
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

### Forward test (from Nov 15, 5603 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 19 | 0.31 | +0.32 ± 0.30 | 101% |
| ast | 0.25-0.75 | 108 | 0.38 | +0.68 ± 0.23 | 179% |
| pra | 0.25-0.75 | 219 | 0.45 | -0.13 ± 0.54 | -30% |
| pra | 0.75-1.5 | 70 | 0.98 | +0.05 ± 0.94 | 5% |
| pra | 1.5-99 | 25 | 2.33 | +1.43 ± 1.49 | 61% |
| pts | 0.25-0.75 | 287 | 0.46 | +0.05 ± 0.40 | 11% |
| pts | 0.75-1.5 | 142 | 0.97 | +0.06 ± 0.55 | 6% |
| pts | 1.5-99 | 35 | 2.10 | +2.10 ± 0.92 | 100% |
| reb | 0.25-0.75 | 143 | 0.39 | +0.23 ± 0.23 | 59% |
| ALL | 0.25-0.75 | 776 | 0.43 | +0.13 ± 0.22 | 29% |
| ALL | 0.75-1.5 | 235 | 0.97 | +0.11 ± 0.43 | 12% |
| ALL | 1.5-99 | 62 | 2.19 | +1.82 ± 0.79 | 83% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.