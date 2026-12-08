# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1140, ncaaf 165, nfl 30)
1054 games with 2+ snapshots. Brier (lower = more accurate): open 0.1658, close 0.1636 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 191 | 47.2% | 48.7% | 52.9% | +5.7 | 3.0 |
| 2-4 pts | 199 | 52.2% | 55.1% | 57.3% | +5.1 | 3.2 |
| 4-8 pts | 132 | 47.4% | 52.8% | 52.3% | +4.9 | 4.1 |
| 8-100 pts | 41 | 49.7% | 61.7% | 63.4% | +13.7 | 7.4 |

## NBA player props (over side, same line at open and close)
227 props with 2+ snapshots. Brier (lower = more accurate): open 0.2438, close 0.2460 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 54 | 50.8% | 52.2% | 53.7% | +2.9 | 6.8 |
| 2-4 pts | 55 | 50.3% | 53.1% | 49.1% | -1.2 | 6.7 |
| 4-8 pts | 27 | 47.2% | 52.5% | 48.1% | +1.0 | 9.6 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
14088 player-stat-days with an open and a close snapshot (median gap 5.2 h).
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

### Forward test (from Nov 15, 7615 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 28 | 0.32 | +0.35 ± 0.30 | 109% |
| ast | 0.25-0.75 | 147 | 0.38 | +0.49 ± 0.19 | 128% |
| pra | 0.25-0.75 | 293 | 0.45 | +0.06 ± 0.45 | 14% |
| pra | 0.75-1.5 | 100 | 0.99 | +0.48 ± 0.76 | 49% |
| pra | 1.5-99 | 32 | 2.35 | +2.25 ± 1.38 | 95% |
| pts | 0.25-0.75 | 414 | 0.46 | +0.13 ± 0.31 | 28% |
| pts | 0.75-1.5 | 194 | 0.99 | +0.76 ± 0.47 | 77% |
| pts | 1.5-99 | 47 | 2.11 | +2.68 ± 0.87 | 127% |
| reb | 0.25-0.75 | 201 | 0.38 | +0.38 ± 0.21 | 102% |
| reb | 0.75-1.5 | 17 | 0.95 | +0.63 ± 0.68 | 66% |
| ALL | 0.25-0.75 | 1083 | 0.43 | +0.21 ± 0.18 | 50% |
| ALL | 0.75-1.5 | 325 | 0.98 | +0.66 ± 0.37 | 67% |
| ALL | 1.5-99 | 81 | 2.20 | +2.49 ± 0.74 | 113% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.