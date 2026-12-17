# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1374, ncaaf 165, nfl 39)
1252 games with 2+ snapshots. Brier (lower = more accurate): open 0.1606, close 0.1585 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 243 | 48.0% | 49.4% | 54.7% | +6.8 | 2.7 |
| 2-4 pts | 225 | 51.3% | 54.2% | 55.6% | +4.2 | 3.0 |
| 4-8 pts | 166 | 48.8% | 54.3% | 53.0% | +4.2 | 3.6 |
| 8-100 pts | 43 | 49.7% | 61.6% | 65.1% | +15.4 | 7.2 |

## NBA player props (over side, same line at open and close)
292 props with 2+ snapshots. Brier (lower = more accurate): open 0.2436, close 0.2454 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 71 | 49.9% | 51.3% | 52.1% | +2.2 | 5.9 |
| 2-4 pts | 73 | 49.7% | 52.5% | 49.3% | -0.4 | 5.8 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
17210 player-stat-days with an open and a close snapshot (median gap 6.5 h).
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

### Forward test (from Nov 15, 10737 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 38 | 0.33 | +0.61 ± 0.30 | 184% |
| ast | 0.25-0.75 | 229 | 0.38 | +0.53 ± 0.15 | 140% |
| ast | 0.75-1.5 | 25 | 0.92 | +0.71 ± 0.64 | 77% |
| pra | 0.25-0.75 | 472 | 0.46 | +0.26 ± 0.37 | 56% |
| pra | 0.75-1.5 | 176 | 0.99 | +1.17 ± 0.57 | 118% |
| pra | 1.5-99 | 56 | 2.34 | +3.35 ± 1.07 | 143% |
| pts | 0.25-0.75 | 606 | 0.46 | +0.11 ± 0.26 | 23% |
| pts | 0.75-1.5 | 301 | 1.00 | +0.99 ± 0.40 | 99% |
| pts | 1.5-99 | 72 | 2.11 | +2.35 ± 0.76 | 111% |
| reb | 0.25-0.75 | 320 | 0.38 | +0.30 ± 0.16 | 79% |
| reb | 0.75-1.5 | 27 | 0.95 | +0.49 ± 0.65 | 51% |
| ALL | 0.25-0.75 | 1665 | 0.43 | +0.26 ± 0.15 | 59% |
| ALL | 0.75-1.5 | 529 | 0.99 | +1.01 ± 0.30 | 102% |
| ALL | 1.5-99 | 132 | 2.20 | +2.77 ± 0.62 | 126% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.