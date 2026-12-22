# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1583, ncaaf 171, nfl 53)
1451 games with 2+ snapshots. Brier (lower = more accurate): open 0.1600, close 0.1587 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 296 | 48.3% | 49.7% | 54.7% | +6.5 | 2.4 |
| 2-4 pts | 250 | 51.2% | 54.1% | 55.2% | +4.0 | 2.9 |
| 4-8 pts | 192 | 48.7% | 54.2% | 50.5% | +1.8 | 3.4 |
| 8-100 pts | 45 | 49.8% | 61.7% | 64.4% | +14.7 | 7.1 |

## NBA player props (over side, same line at open and close)
320 props with 2+ snapshots. Brier (lower = more accurate): open 0.2437, close 0.2457 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 78 | 50.2% | 51.6% | 53.8% | +3.7 | 5.6 |
| 2-4 pts | 79 | 49.8% | 52.6% | 49.4% | -0.4 | 5.6 |
| 4-8 pts | 35 | 46.8% | 52.1% | 42.9% | -3.9 | 8.4 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
19244 player-stat-days with an open and a close snapshot (median gap 6.5 h).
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

### Forward test (from Nov 15, 12771 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 47 | 0.34 | +0.49 ± 0.28 | 145% |
| ast | 0.25-0.75 | 270 | 0.38 | +0.49 ± 0.14 | 129% |
| ast | 0.75-1.5 | 29 | 0.93 | +0.76 ± 0.56 | 82% |
| pra | 0.25-0.75 | 557 | 0.46 | +0.30 ± 0.34 | 65% |
| pra | 0.75-1.5 | 207 | 0.99 | +0.71 ± 0.53 | 72% |
| pra | 1.5-99 | 73 | 2.37 | +2.48 ± 0.92 | 105% |
| pts | 0.25-0.75 | 710 | 0.46 | +0.02 ± 0.24 | 4% |
| pts | 0.75-1.5 | 345 | 1.00 | +0.83 ± 0.37 | 83% |
| pts | 1.5-99 | 95 | 2.13 | +2.09 ± 0.65 | 98% |
| reb | 0.25-0.75 | 382 | 0.38 | +0.18 ± 0.14 | 48% |
| reb | 0.75-1.5 | 35 | 0.96 | +0.46 ± 0.53 | 48% |
| ALL | 0.25-0.75 | 1966 | 0.43 | +0.20 ± 0.13 | 47% |
| ALL | 0.75-1.5 | 616 | 0.99 | +0.76 ± 0.28 | 77% |
| ALL | 1.5-99 | 173 | 2.22 | +2.24 ± 0.53 | 101% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.