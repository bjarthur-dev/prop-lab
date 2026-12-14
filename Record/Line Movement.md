# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1323, ncaaf 163, nfl 37)
1216 games with 2+ snapshots. Brier (lower = more accurate): open 0.1610, close 0.1592 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 236 | 48.1% | 49.6% | 55.5% | +7.4 | 2.7 |
| 2-4 pts | 219 | 51.2% | 54.1% | 54.8% | +3.6 | 3.0 |
| 4-8 pts | 158 | 48.3% | 53.7% | 51.9% | +3.6 | 3.7 |
| 8-100 pts | 42 | 49.5% | 61.4% | 64.3% | +14.8 | 7.3 |

## NBA player props (over side, same line at open and close)
257 props with 2+ snapshots. Brier (lower = more accurate): open 0.2425, close 0.2449 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 60 | 50.4% | 51.8% | 50.0% | -0.4 | 6.4 |
| 2-4 pts | 65 | 50.2% | 53.0% | 44.6% | -5.6 | 6.2 |
| 4-8 pts | 31 | 46.9% | 52.2% | 48.4% | +1.5 | 8.9 |
| 8-100 pts | 7 | 47.0% | 56.7% | 28.6% | -18.4 | 18.8 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
15582 player-stat-days with an open and a close snapshot (median gap 6.0 h).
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

### Forward test (from Nov 15, 9109 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 32 | 0.32 | +0.64 ± 0.32 | 200% |
| ast | 0.25-0.75 | 174 | 0.38 | +0.51 ± 0.18 | 134% |
| ast | 0.75-1.5 | 18 | 0.92 | +0.38 ± 0.58 | 42% |
| pra | 0.25-0.75 | 369 | 0.45 | +0.13 ± 0.42 | 30% |
| pra | 0.75-1.5 | 130 | 0.99 | +0.74 ± 0.64 | 75% |
| pra | 1.5-99 | 38 | 2.36 | +2.77 ± 1.23 | 117% |
| pts | 0.25-0.75 | 501 | 0.46 | +0.06 ± 0.29 | 13% |
| pts | 0.75-1.5 | 231 | 0.99 | +0.84 ± 0.46 | 85% |
| pts | 1.5-99 | 53 | 2.14 | +2.80 ± 0.81 | 130% |
| reb | 0.25-0.75 | 250 | 0.37 | +0.34 ± 0.18 | 92% |
| reb | 0.75-1.5 | 22 | 0.92 | -0.00 ± 0.72 | -0% |
| ALL | 0.25-0.75 | 1326 | 0.43 | +0.21 ± 0.16 | 48% |
| ALL | 0.75-1.5 | 401 | 0.98 | +0.74 ± 0.34 | 75% |
| ALL | 1.5-99 | 94 | 2.22 | +2.74 ± 0.67 | 124% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.