# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1624, ncaaf 179, nfl 51)
1460 games with 2+ snapshots. Brier (lower = more accurate): open 0.1586, close 0.1568 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 286 | 47.2% | 48.6% | 54.2% | +7.0 | 2.5 |
| 2-4 pts | 258 | 51.2% | 54.1% | 56.6% | +5.4 | 2.8 |
| 4-8 pts | 191 | 48.7% | 54.2% | 51.3% | +2.6 | 3.4 |
| 8-100 pts | 45 | 50.2% | 62.0% | 66.7% | +16.4 | 7.1 |

## NBA player props (over side, same line at open and close)
351 props with 2+ snapshots. Brier (lower = more accurate): open 0.2430, close 0.2453 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 84 | 50.3% | 51.7% | 53.6% | +3.3 | 5.4 |
| 2-4 pts | 88 | 49.5% | 52.3% | 48.9% | -0.6 | 5.3 |
| 4-8 pts | 37 | 46.9% | 52.3% | 40.5% | -6.4 | 8.2 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
20885 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 14412 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 51 | 0.34 | +0.53 ± 0.26 | 156% |
| ast | 0.25-0.75 | 300 | 0.38 | +0.47 ± 0.13 | 125% |
| ast | 0.75-1.5 | 33 | 0.93 | +1.08 ± 0.53 | 116% |
| pra | 0.25-0.75 | 608 | 0.46 | +0.37 ± 0.32 | 80% |
| pra | 0.75-1.5 | 224 | 0.99 | +0.75 ± 0.52 | 76% |
| pra | 1.5-99 | 81 | 2.34 | +2.65 ± 0.87 | 113% |
| pts | 0.25-0.75 | 790 | 0.46 | -0.03 ± 0.23 | -6% |
| pts | 0.75-1.5 | 375 | 0.99 | +0.75 ± 0.35 | 76% |
| pts | 1.5-99 | 110 | 2.12 | +2.16 ± 0.61 | 102% |
| reb | 0.25-0.75 | 421 | 0.38 | +0.19 ± 0.13 | 50% |
| reb | 0.75-1.5 | 45 | 0.96 | +0.76 ± 0.44 | 79% |
| ALL | 0.25-0.75 | 2170 | 0.43 | +0.21 ± 0.13 | 48% |
| ALL | 0.75-1.5 | 677 | 0.99 | +0.77 ± 0.26 | 78% |
| ALL | 1.5-99 | 196 | 2.20 | +2.35 ± 0.50 | 107% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.