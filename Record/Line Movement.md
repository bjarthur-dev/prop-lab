# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1627, ncaaf 179, nfl 48)
1459 games with 2+ snapshots. Brier (lower = more accurate): open 0.1586, close 0.1568 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 287 | 47.2% | 48.6% | 54.4% | +7.2 | 2.5 |
| 2-4 pts | 257 | 51.2% | 54.0% | 56.4% | +5.2 | 2.8 |
| 4-8 pts | 190 | 48.8% | 54.3% | 51.6% | +2.8 | 3.4 |
| 8-100 pts | 45 | 50.2% | 62.0% | 66.7% | +16.4 | 7.1 |

## NBA player props (over side, same line at open and close)
349 props with 2+ snapshots. Brier (lower = more accurate): open 0.2429, close 0.2449 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 84 | 50.3% | 51.7% | 53.6% | +3.3 | 5.4 |
| 2-4 pts | 88 | 49.5% | 52.3% | 48.9% | -0.6 | 5.3 |
| 4-8 pts | 36 | 46.8% | 52.2% | 41.7% | -5.2 | 8.3 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
20571 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 14098 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 50 | 0.33 | +0.48 ± 0.26 | 143% |
| ast | 0.25-0.75 | 288 | 0.38 | +0.45 ± 0.14 | 120% |
| ast | 0.75-1.5 | 32 | 0.92 | +1.03 ± 0.54 | 111% |
| pra | 0.25-0.75 | 596 | 0.46 | +0.35 ± 0.33 | 76% |
| pra | 0.75-1.5 | 222 | 0.99 | +0.72 ± 0.52 | 73% |
| pra | 1.5-99 | 81 | 2.34 | +2.65 ± 0.87 | 113% |
| pts | 0.25-0.75 | 782 | 0.46 | -0.03 ± 0.23 | -7% |
| pts | 0.75-1.5 | 372 | 1.00 | +0.75 ± 0.35 | 75% |
| pts | 1.5-99 | 106 | 2.11 | +2.10 ± 0.62 | 99% |
| reb | 0.25-0.75 | 412 | 0.38 | +0.21 ± 0.13 | 55% |
| reb | 0.75-1.5 | 43 | 0.96 | +0.67 ± 0.45 | 70% |
| ALL | 0.25-0.75 | 2128 | 0.43 | +0.20 ± 0.13 | 46% |
| ALL | 0.75-1.5 | 669 | 0.99 | +0.75 ± 0.26 | 76% |
| ALL | 1.5-99 | 192 | 2.20 | +2.32 ± 0.50 | 105% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.