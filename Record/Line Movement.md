# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1693, ncaaf 187, nfl 55)
1514 games with 2+ snapshots. Brier (lower = more accurate): open 0.1573, close 0.1557 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 293 | 47.2% | 48.7% | 54.3% | +7.1 | 2.4 |
| 2-4 pts | 264 | 50.9% | 53.7% | 56.1% | +5.2 | 2.8 |
| 4-8 pts | 194 | 49.0% | 54.5% | 51.0% | +2.0 | 3.4 |
| 8-100 pts | 47 | 50.2% | 62.0% | 66.0% | +15.7 | 6.9 |

## NBA player props (over side, same line at open and close)
360 props with 2+ snapshots. Brier (lower = more accurate): open 0.2433, close 0.2453 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 86 | 50.4% | 51.7% | 53.5% | +3.1 | 5.4 |
| 2-4 pts | 92 | 49.6% | 52.3% | 51.1% | +1.5 | 5.2 |
| 4-8 pts | 39 | 47.0% | 52.4% | 41.0% | -6.0 | 8.0 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
22530 player-stat-days with an open and a close snapshot (median gap 6.2 h).
Average miss: open mean 3.11, close mean 3.10 (close more accurate).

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

### Forward test (from Nov 15, 16057 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 54 | 0.34 | +0.52 ± 0.25 | 154% |
| ast | 0.25-0.75 | 327 | 0.38 | +0.51 ± 0.13 | 134% |
| ast | 0.75-1.5 | 36 | 0.93 | +0.97 ± 0.49 | 104% |
| pra | 0.25-0.75 | 667 | 0.45 | +0.30 ± 0.31 | 67% |
| pra | 0.75-1.5 | 251 | 1.00 | +0.65 ± 0.49 | 65% |
| pra | 1.5-99 | 98 | 2.35 | +2.51 ± 0.80 | 107% |
| pts | 0.25-0.75 | 857 | 0.46 | -0.02 ± 0.22 | -4% |
| pts | 0.75-1.5 | 418 | 1.00 | +0.79 ± 0.33 | 79% |
| pts | 1.5-99 | 130 | 2.14 | +2.28 ± 0.57 | 107% |
| reb | 0.25-0.75 | 462 | 0.38 | +0.25 ± 0.13 | 66% |
| reb | 0.75-1.5 | 49 | 0.97 | +0.63 ± 0.41 | 65% |
| ALL | 0.25-0.75 | 2367 | 0.43 | +0.21 ± 0.12 | 49% |
| ALL | 0.75-1.5 | 755 | 0.99 | +0.74 ± 0.25 | 75% |
| ALL | 1.5-99 | 234 | 2.22 | +2.37 ± 0.46 | 107% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.