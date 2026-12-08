# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1167, ncaaf 165, nfl 35)
1075 games with 2+ snapshots. Brier (lower = more accurate): open 0.1657, close 0.1634 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 194 | 47.2% | 48.7% | 53.1% | +5.9 | 3.0 |
| 2-4 pts | 203 | 52.1% | 54.9% | 57.1% | +5.1 | 3.2 |
| 4-8 pts | 136 | 47.3% | 52.8% | 52.9% | +5.6 | 4.0 |
| 8-100 pts | 41 | 49.7% | 61.7% | 63.4% | +13.7 | 7.4 |

## NBA player props (over side, same line at open and close)
241 props with 2+ snapshots. Brier (lower = more accurate): open 0.2423, close 0.2446 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 58 | 50.4% | 51.8% | 50.0% | -0.4 | 6.5 |
| 2-4 pts | 58 | 50.2% | 53.0% | 46.6% | -3.7 | 6.5 |
| 4-8 pts | 30 | 47.1% | 52.4% | 50.0% | +2.9 | 9.1 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
14258 player-stat-days with an open and a close snapshot (median gap 5.2 h).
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

### Forward test (from Nov 15, 7785 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 29 | 0.32 | +0.47 ± 0.32 | 148% |
| ast | 0.25-0.75 | 152 | 0.38 | +0.48 ± 0.19 | 126% |
| ast | 0.75-1.5 | 15 | 0.90 | +0.33 ± 0.69 | 37% |
| pra | 0.25-0.75 | 293 | 0.45 | +0.06 ± 0.45 | 14% |
| pra | 0.75-1.5 | 100 | 0.99 | +0.48 ± 0.76 | 49% |
| pra | 1.5-99 | 32 | 2.35 | +2.25 ± 1.38 | 95% |
| pts | 0.25-0.75 | 422 | 0.46 | -0.02 ± 0.32 | -4% |
| pts | 0.75-1.5 | 199 | 0.99 | +0.93 ± 0.50 | 95% |
| pts | 1.5-99 | 50 | 2.11 | +2.57 ± 0.83 | 121% |
| reb | 0.25-0.75 | 204 | 0.38 | +0.39 ± 0.20 | 105% |
| reb | 0.75-1.5 | 18 | 0.95 | +0.12 ± 0.82 | 13% |
| ALL | 0.25-0.75 | 1100 | 0.43 | +0.16 ± 0.18 | 38% |
| ALL | 0.75-1.5 | 332 | 0.98 | +0.73 ± 0.38 | 74% |
| ALL | 1.5-99 | 85 | 2.19 | +2.41 ± 0.71 | 110% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.