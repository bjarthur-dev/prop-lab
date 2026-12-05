# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1047, ncaaf 155, nfl 23)
960 games with 2+ snapshots. Brier (lower = more accurate): open 0.1627, close 0.1608 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 177 | 47.0% | 48.5% | 52.5% | +5.5 | 3.1 |
| 2-4 pts | 177 | 51.7% | 54.6% | 55.4% | +3.6 | 3.4 |
| 4-8 pts | 120 | 47.3% | 52.7% | 51.7% | +4.4 | 4.3 |
| 8-100 pts | 38 | 49.7% | 62.0% | 63.2% | +13.4 | 7.7 |

## NBA player props (over side, same line at open and close)
223 props with 2+ snapshots. Brier (lower = more accurate): open 0.2434, close 0.2459 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 53 | 50.8% | 52.2% | 54.7% | +4.0 | 6.8 |
| 2-4 pts | 53 | 50.5% | 53.3% | 49.1% | -1.4 | 6.8 |
| 4-8 pts | 26 | 47.5% | 52.7% | 46.2% | -1.4 | 9.8 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
13574 player-stat-days with an open and a close snapshot (median gap 5.2 h).
Average miss: open mean 3.07, close mean 3.06 (close more accurate).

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

### Forward test (from Nov 15, 7101 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 24 | 0.31 | +0.30 ± 0.35 | 95% |
| ast | 0.25-0.75 | 137 | 0.38 | +0.52 ± 0.20 | 139% |
| pra | 0.25-0.75 | 272 | 0.45 | +0.05 ± 0.47 | 11% |
| pra | 0.75-1.5 | 85 | 0.98 | +0.44 ± 0.83 | 45% |
| pra | 1.5-99 | 29 | 2.29 | +2.05 ± 1.51 | 90% |
| pts | 0.25-0.75 | 388 | 0.46 | +0.15 ± 0.33 | 33% |
| pts | 0.75-1.5 | 179 | 0.99 | +0.66 ± 0.49 | 67% |
| pts | 1.5-99 | 42 | 2.11 | +2.75 ± 0.91 | 130% |
| reb | 0.25-0.75 | 190 | 0.38 | +0.44 ± 0.21 | 116% |
| reb | 0.75-1.5 | 16 | 0.96 | +0.32 ± 0.65 | 34% |
| ALL | 0.25-0.75 | 1011 | 0.43 | +0.23 ± 0.18 | 54% |
| ALL | 0.75-1.5 | 293 | 0.98 | +0.59 ± 0.39 | 61% |
| ALL | 1.5-99 | 73 | 2.18 | +2.45 ± 0.79 | 112% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.