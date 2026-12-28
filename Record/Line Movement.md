# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1624, ncaaf 184, nfl 53)
1462 games with 2+ snapshots. Brier (lower = more accurate): open 0.1588, close 0.1570 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 286 | 47.2% | 48.6% | 54.2% | +7.0 | 2.5 |
| 2-4 pts | 259 | 51.3% | 54.1% | 56.4% | +5.1 | 2.8 |
| 4-8 pts | 191 | 48.7% | 54.2% | 51.3% | +2.6 | 3.4 |
| 8-100 pts | 45 | 50.2% | 62.0% | 66.7% | +16.4 | 7.1 |

## NBA player props (over side, same line at open and close)
354 props with 2+ snapshots. Brier (lower = more accurate): open 0.2433, close 0.2456 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 84 | 50.3% | 51.7% | 53.6% | +3.3 | 5.4 |
| 2-4 pts | 89 | 49.5% | 52.3% | 49.4% | -0.0 | 5.3 |
| 4-8 pts | 38 | 47.0% | 52.4% | 39.5% | -7.5 | 8.1 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
21457 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 14984 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 52 | 0.34 | +0.55 ± 0.26 | 161% |
| ast | 0.25-0.75 | 311 | 0.38 | +0.49 ± 0.13 | 130% |
| ast | 0.75-1.5 | 35 | 0.92 | +0.95 ± 0.51 | 104% |
| pra | 0.25-0.75 | 629 | 0.45 | +0.38 ± 0.32 | 84% |
| pra | 0.75-1.5 | 239 | 1.00 | +0.68 ± 0.51 | 68% |
| pra | 1.5-99 | 87 | 2.32 | +2.49 ± 0.85 | 107% |
| pts | 0.25-0.75 | 808 | 0.46 | +0.01 ± 0.23 | 1% |
| pts | 0.75-1.5 | 392 | 1.00 | +0.76 ± 0.34 | 76% |
| pts | 1.5-99 | 117 | 2.14 | +2.02 ± 0.60 | 95% |
| reb | 0.25-0.75 | 433 | 0.38 | +0.24 ± 0.13 | 64% |
| reb | 0.75-1.5 | 47 | 0.97 | +0.65 ± 0.43 | 67% |
| ALL | 0.25-0.75 | 2233 | 0.43 | +0.24 ± 0.13 | 56% |
| ALL | 0.75-1.5 | 713 | 0.99 | +0.74 ± 0.26 | 74% |
| ALL | 1.5-99 | 209 | 2.21 | +2.21 ± 0.49 | 100% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.