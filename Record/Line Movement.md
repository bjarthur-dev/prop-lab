# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1353, ncaaf 163, nfl 50)
1255 games with 2+ snapshots. Brier (lower = more accurate): open 0.1616, close 0.1598 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 243 | 48.1% | 49.6% | 55.6% | +7.4 | 2.7 |
| 2-4 pts | 224 | 51.4% | 54.3% | 54.9% | +3.5 | 3.0 |
| 4-8 pts | 167 | 48.3% | 53.8% | 51.5% | +3.2 | 3.6 |
| 8-100 pts | 44 | 49.5% | 61.2% | 63.6% | +14.2 | 7.2 |

## NBA player props (over side, same line at open and close)
272 props with 2+ snapshots. Brier (lower = more accurate): open 0.2423, close 0.2444 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 66 | 50.3% | 51.7% | 51.5% | +1.3 | 6.1 |
| 2-4 pts | 66 | 50.1% | 52.8% | 45.5% | -4.6 | 6.1 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 7 | 47.0% | 56.7% | 28.6% | -18.4 | 18.8 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
15848 player-stat-days with an open and a close snapshot (median gap 6.0 h).
Average miss: open mean 3.08, close mean 3.07 (close more accurate).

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

### Forward test (from Nov 15, 9375 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 33 | 0.32 | +0.76 ± 0.33 | 236% |
| ast | 0.25-0.75 | 185 | 0.38 | +0.56 ± 0.17 | 147% |
| ast | 0.75-1.5 | 19 | 0.92 | +0.33 ± 0.55 | 36% |
| pra | 0.25-0.75 | 387 | 0.45 | +0.17 ± 0.41 | 38% |
| pra | 0.75-1.5 | 138 | 0.98 | +0.91 ± 0.63 | 92% |
| pra | 1.5-99 | 43 | 2.40 | +3.63 ± 1.18 | 151% |
| pts | 0.25-0.75 | 513 | 0.46 | +0.06 ± 0.28 | 13% |
| pts | 0.75-1.5 | 240 | 0.99 | +0.87 ± 0.45 | 88% |
| pts | 1.5-99 | 56 | 2.14 | +3.00 ± 0.78 | 140% |
| reb | 0.25-0.75 | 259 | 0.37 | +0.35 ± 0.18 | 93% |
| reb | 0.75-1.5 | 23 | 0.93 | -0.00 ± 0.69 | -0% |
| ALL | 0.25-0.75 | 1377 | 0.43 | +0.23 ± 0.16 | 53% |
| ALL | 0.75-1.5 | 420 | 0.98 | +0.81 ± 0.33 | 82% |
| ALL | 1.5-99 | 103 | 2.24 | +3.24 ± 0.65 | 145% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.