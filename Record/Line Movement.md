# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 840, ncaaf 116, nfl 13)
759 games with 2+ snapshots. Brier (lower = more accurate): open 0.1592, close 0.1570 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 146 | 47.9% | 49.4% | 50.7% | +2.7 | 3.4 |
| 2-4 pts | 133 | 51.8% | 54.7% | 58.6% | +6.8 | 3.9 |
| 4-8 pts | 92 | 48.5% | 54.0% | 54.3% | +5.9 | 4.9 |
| 8-100 pts | 30 | 49.9% | 61.7% | 63.3% | +13.5 | 8.6 |

## NBA player props (over side, same line at open and close)
208 props with 2+ snapshots. Brier (lower = more accurate): open 0.2436, close 0.2468 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 49 | 50.8% | 52.2% | 53.1% | +2.3 | 7.1 |
| 2-4 pts | 48 | 50.6% | 53.4% | 50.0% | -0.6 | 7.2 |
| 4-8 pts | 24 | 47.6% | 52.8% | 41.7% | -6.0 | 10.2 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
11517 player-stat-days with an open and a close snapshot (median gap 5.2 h).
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

### Forward test (from Nov 15, 5044 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 19 | 0.31 | +0.32 ± 0.30 | 101% |
| ast | 0.25-0.75 | 102 | 0.38 | +0.54 ± 0.22 | 140% |
| pra | 0.25-0.75 | 194 | 0.45 | -0.14 ± 0.58 | -31% |
| pra | 0.75-1.5 | 54 | 0.97 | +0.17 ± 0.95 | 18% |
| pra | 1.5-99 | 22 | 2.33 | +1.50 ± 1.50 | 64% |
| pts | 0.25-0.75 | 264 | 0.46 | +0.02 ± 0.41 | 3% |
| pts | 0.75-1.5 | 130 | 0.97 | +0.11 ± 0.54 | 11% |
| pts | 1.5-99 | 32 | 2.11 | +2.28 ± 0.82 | 108% |
| reb | 0.25-0.75 | 134 | 0.39 | +0.29 ± 0.24 | 74% |
| ALL | 0.25-0.75 | 713 | 0.43 | +0.11 ± 0.23 | 25% |
| ALL | 0.75-1.5 | 207 | 0.97 | +0.19 ± 0.42 | 19% |
| ALL | 1.5-99 | 56 | 2.19 | +1.95 ± 0.75 | 89% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.