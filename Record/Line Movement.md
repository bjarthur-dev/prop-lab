# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1463, ncaaf 169, nfl 40)
1328 games with 2+ snapshots. Brier (lower = more accurate): open 0.1588, close 0.1569 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 261 | 48.0% | 49.5% | 54.8% | +6.8 | 2.6 |
| 2-4 pts | 236 | 51.5% | 54.4% | 55.9% | +4.4 | 2.9 |
| 4-8 pts | 174 | 48.4% | 53.8% | 52.3% | +3.9 | 3.5 |
| 8-100 pts | 43 | 49.7% | 61.6% | 65.1% | +15.4 | 7.2 |

## NBA player props (over side, same line at open and close)
311 props with 2+ snapshots. Brier (lower = more accurate): open 0.2434, close 0.2447 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 76 | 50.0% | 51.4% | 53.9% | +3.9 | 5.7 |
| 2-4 pts | 77 | 49.8% | 52.6% | 50.6% | +0.9 | 5.7 |
| 4-8 pts | 32 | 46.8% | 52.1% | 46.9% | +0.1 | 8.8 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
18286 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 11813 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 44 | 0.34 | +0.67 ± 0.26 | 198% |
| ast | 0.25-0.75 | 243 | 0.38 | +0.48 ± 0.15 | 126% |
| ast | 0.75-1.5 | 26 | 0.93 | +0.76 ± 0.62 | 82% |
| pra | 0.25-0.75 | 517 | 0.46 | +0.27 ± 0.36 | 59% |
| pra | 0.75-1.5 | 194 | 1.00 | +0.95 ± 0.54 | 96% |
| pra | 1.5-99 | 66 | 2.35 | +3.01 ± 0.97 | 128% |
| pts | 0.25-0.75 | 656 | 0.47 | +0.02 ± 0.25 | 4% |
| pts | 0.75-1.5 | 319 | 1.00 | +0.88 ± 0.39 | 88% |
| pts | 1.5-99 | 84 | 2.12 | +2.36 ± 0.68 | 111% |
| reb | 0.25-0.75 | 344 | 0.38 | +0.23 ± 0.15 | 62% |
| reb | 0.75-1.5 | 31 | 0.96 | +0.60 ± 0.58 | 63% |
| ALL | 0.25-0.75 | 1804 | 0.43 | +0.21 ± 0.14 | 49% |
| ALL | 0.75-1.5 | 570 | 0.99 | +0.88 ± 0.29 | 89% |
| ALL | 1.5-99 | 155 | 2.21 | +2.61 ± 0.55 | 118% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.