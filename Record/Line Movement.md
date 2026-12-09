# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1125, ncaaf 162, nfl 36)
1034 games with 2+ snapshots. Brier (lower = more accurate): open 0.1635, close 0.1614 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 190 | 46.9% | 48.4% | 52.6% | +5.8 | 3.0 |
| 2-4 pts | 191 | 51.8% | 54.7% | 56.0% | +4.2 | 3.3 |
| 4-8 pts | 132 | 47.4% | 52.8% | 52.3% | +4.9 | 4.1 |
| 8-100 pts | 41 | 49.7% | 61.7% | 63.4% | +13.7 | 7.4 |

## NBA player props (over side, same line at open and close)
243 props with 2+ snapshots. Brier (lower = more accurate): open 0.2424, close 0.2449 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 58 | 50.4% | 51.8% | 50.0% | -0.4 | 6.5 |
| 2-4 pts | 60 | 50.2% | 53.0% | 45.0% | -5.2 | 6.4 |
| 4-8 pts | 30 | 47.1% | 52.4% | 50.0% | +2.9 | 9.1 |
| 8-100 pts | 6 | 46.3% | 56.2% | 16.7% | -29.7 | 20.3 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
14400 player-stat-days with an open and a close snapshot (median gap 5.2 h).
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

### Forward test (from Nov 15, 7927 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 29 | 0.32 | +0.47 ± 0.32 | 148% |
| ast | 0.25-0.75 | 155 | 0.38 | +0.48 ± 0.19 | 127% |
| ast | 0.75-1.5 | 16 | 0.93 | +0.33 ± 0.65 | 36% |
| pra | 0.25-0.75 | 304 | 0.46 | -0.13 ± 0.45 | -28% |
| pra | 0.75-1.5 | 105 | 0.99 | +0.42 ± 0.72 | 43% |
| pra | 1.5-99 | 35 | 2.37 | +2.26 ± 1.26 | 95% |
| pts | 0.25-0.75 | 429 | 0.46 | -0.02 ± 0.31 | -4% |
| pts | 0.75-1.5 | 206 | 0.99 | +0.82 ± 0.49 | 82% |
| pts | 1.5-99 | 51 | 2.12 | +2.53 ± 0.81 | 120% |
| reb | 0.25-0.75 | 209 | 0.38 | +0.37 ± 0.20 | 99% |
| reb | 0.75-1.5 | 18 | 0.95 | +0.12 ± 0.82 | 13% |
| ALL | 0.25-0.75 | 1126 | 0.43 | +0.11 ± 0.18 | 25% |
| ALL | 0.75-1.5 | 345 | 0.98 | +0.64 ± 0.37 | 65% |
| ALL | 1.5-99 | 89 | 2.20 | +2.39 ± 0.68 | 108% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.