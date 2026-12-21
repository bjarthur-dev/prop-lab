# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1545, ncaaf 172, nfl 42)
1408 games with 2+ snapshots. Brier (lower = more accurate): open 0.1593, close 0.1576 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 285 | 48.2% | 49.7% | 55.8% | +7.6 | 2.5 |
| 2-4 pts | 243 | 51.2% | 54.1% | 55.6% | +4.4 | 2.9 |
| 4-8 pts | 185 | 48.6% | 54.0% | 50.8% | +2.2 | 3.4 |
| 8-100 pts | 44 | 49.8% | 61.6% | 65.9% | +16.1 | 7.2 |

## NBA player props (over side, same line at open and close)
316 props with 2+ snapshots. Brier (lower = more accurate): open 0.2439, close 0.2453 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 78 | 50.2% | 51.6% | 53.8% | +3.7 | 5.6 |
| 2-4 pts | 78 | 49.8% | 52.5% | 50.0% | +0.2 | 5.6 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
18817 player-stat-days with an open and a close snapshot (median gap 6.5 h).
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

### Forward test (from Nov 15, 12344 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 45 | 0.34 | +0.55 ± 0.28 | 161% |
| ast | 0.25-0.75 | 255 | 0.38 | +0.47 ± 0.14 | 124% |
| ast | 0.75-1.5 | 27 | 0.92 | +0.77 ± 0.60 | 84% |
| pra | 0.25-0.75 | 541 | 0.46 | +0.32 ± 0.35 | 69% |
| pra | 0.75-1.5 | 200 | 1.00 | +0.93 ± 0.54 | 93% |
| pra | 1.5-99 | 72 | 2.34 | +2.61 ± 0.93 | 112% |
| pts | 0.25-0.75 | 683 | 0.46 | +0.00 ± 0.24 | 0% |
| pts | 0.75-1.5 | 328 | 1.00 | +0.87 ± 0.38 | 88% |
| pts | 1.5-99 | 90 | 2.10 | +2.06 ± 0.68 | 98% |
| reb | 0.25-0.75 | 362 | 0.38 | +0.22 ± 0.15 | 58% |
| reb | 0.75-1.5 | 34 | 0.96 | +0.45 ± 0.54 | 46% |
| ALL | 0.25-0.75 | 1886 | 0.43 | +0.21 ± 0.14 | 49% |
| ALL | 0.75-1.5 | 589 | 0.99 | +0.86 ± 0.28 | 87% |
| ALL | 1.5-99 | 167 | 2.20 | +2.28 ± 0.54 | 104% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.