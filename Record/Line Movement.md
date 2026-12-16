# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1398, ncaaf 165, nfl 51)
1286 games with 2+ snapshots. Brier (lower = more accurate): open 0.1613, close 0.1594 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 248 | 47.9% | 49.4% | 54.8% | +6.9 | 2.7 |
| 2-4 pts | 229 | 51.4% | 54.3% | 55.5% | +4.0 | 3.0 |
| 4-8 pts | 174 | 48.8% | 54.3% | 52.3% | +3.5 | 3.5 |
| 8-100 pts | 45 | 49.7% | 61.5% | 64.4% | +14.7 | 7.1 |

## NBA player props (over side, same line at open and close)
284 props with 2+ snapshots. Brier (lower = more accurate): open 0.2426, close 0.2447 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 69 | 50.1% | 51.5% | 50.7% | +0.6 | 6.0 |
| 2-4 pts | 71 | 49.9% | 52.6% | 47.9% | -2.0 | 5.9 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
16566 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 10093 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 36 | 0.32 | +0.62 ± 0.31 | 194% |
| ast | 0.25-0.75 | 209 | 0.38 | +0.59 ± 0.16 | 154% |
| ast | 0.75-1.5 | 22 | 0.92 | +0.22 ± 0.52 | 24% |
| pra | 0.25-0.75 | 427 | 0.46 | +0.19 ± 0.39 | 42% |
| pra | 0.75-1.5 | 160 | 0.99 | +0.95 ± 0.60 | 96% |
| pra | 1.5-99 | 51 | 2.34 | +3.64 ± 1.10 | 156% |
| pts | 0.25-0.75 | 560 | 0.46 | -0.04 ± 0.27 | -8% |
| pts | 0.75-1.5 | 285 | 1.00 | +0.85 ± 0.42 | 85% |
| pts | 1.5-99 | 64 | 2.11 | +2.56 ± 0.80 | 122% |
| reb | 0.25-0.75 | 296 | 0.37 | +0.31 ± 0.16 | 84% |
| reb | 0.75-1.5 | 25 | 0.93 | +0.42 ± 0.70 | 45% |
| ALL | 0.25-0.75 | 1528 | 0.43 | +0.20 ± 0.15 | 46% |
| ALL | 0.75-1.5 | 492 | 0.99 | +0.83 ± 0.31 | 84% |
| ALL | 1.5-99 | 119 | 2.20 | +3.02 ± 0.64 | 137% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.