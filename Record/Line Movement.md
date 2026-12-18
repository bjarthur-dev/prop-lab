# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1417, ncaaf 166, nfl 39)
1290 games with 2+ snapshots. Brier (lower = more accurate): open 0.1596, close 0.1576 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 250 | 47.9% | 49.4% | 55.2% | +7.3 | 2.6 |
| 2-4 pts | 232 | 51.6% | 54.4% | 56.0% | +4.5 | 3.0 |
| 4-8 pts | 169 | 48.7% | 54.1% | 52.7% | +4.0 | 3.6 |
| 8-100 pts | 43 | 49.7% | 61.6% | 65.1% | +15.4 | 7.2 |

## NBA player props (over side, same line at open and close)
293 props with 2+ snapshots. Brier (lower = more accurate): open 0.2437, close 0.2454 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 71 | 49.9% | 51.3% | 52.1% | +2.2 | 5.9 |
| 2-4 pts | 74 | 49.7% | 52.4% | 50.0% | +0.3 | 5.8 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
17402 player-stat-days with an open and a close snapshot (median gap 6.5 h).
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

### Forward test (from Nov 15, 10929 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 40 | 0.33 | +0.60 ± 0.28 | 182% |
| ast | 0.25-0.75 | 233 | 0.38 | +0.51 ± 0.15 | 134% |
| ast | 0.75-1.5 | 25 | 0.92 | +0.71 ± 0.64 | 77% |
| pra | 0.25-0.75 | 482 | 0.46 | +0.22 ± 0.37 | 48% |
| pra | 0.75-1.5 | 182 | 0.99 | +1.03 ± 0.56 | 104% |
| pra | 1.5-99 | 57 | 2.32 | +3.31 ± 1.05 | 142% |
| pts | 0.25-0.75 | 618 | 0.47 | +0.10 ± 0.26 | 20% |
| pts | 0.75-1.5 | 306 | 1.00 | +0.98 ± 0.40 | 98% |
| pts | 1.5-99 | 72 | 2.11 | +2.35 ± 0.76 | 111% |
| reb | 0.25-0.75 | 323 | 0.38 | +0.27 ± 0.16 | 71% |
| reb | 0.75-1.5 | 27 | 0.95 | +0.49 ± 0.65 | 51% |
| ALL | 0.25-0.75 | 1696 | 0.43 | +0.23 ± 0.14 | 54% |
| ALL | 0.75-1.5 | 540 | 0.99 | +0.96 ± 0.30 | 97% |
| ALL | 1.5-99 | 133 | 2.19 | +2.76 ± 0.61 | 126% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.