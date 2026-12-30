# Line Movement

Opening = first saved snapshot, closing = last saved snapshot before start (no-vig consensus, Pinnacle 2x, FanDuel 1.5x).

## Game moneylines (ncaab 1640, ncaaf 183, nfl 61)
1479 games with 2+ snapshots. Brier (lower = more accurate): open 0.1587, close 0.1566 -> close more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 288 | 47.2% | 48.7% | 54.2% | +6.9 | 2.5 |
| 2-4 pts | 261 | 51.0% | 53.8% | 55.9% | +5.0 | 2.8 |
| 4-8 pts | 192 | 48.9% | 54.4% | 52.1% | +3.2 | 3.4 |
| 8-100 pts | 48 | 50.6% | 62.7% | 68.8% | +18.1 | 6.9 |

## NBA player props (over side, same line at open and close)
357 props with 2+ snapshots. Brier (lower = more accurate): open 0.2434, close 0.2457 -> open more accurate.

| moved toward a side by | n | open said | close said | that side won | won - open | noise ± |
|---|---|---|---|---|---|---|
| 1-2 pts | 86 | 50.4% | 51.7% | 53.5% | +3.1 | 5.4 |
| 2-4 pts | 90 | 49.5% | 52.3% | 50.0% | +0.5 | 5.2 |
| 4-8 pts | 38 | 47.0% | 52.4% | 39.5% | -7.5 | 8.1 |
| 8-100 pts | 8 | 46.2% | 56.0% | 25.0% | -21.2 | 17.6 |

Read: if 'that side won' beats 'open said' by more than ~2x noise, line moves carry information -> bet early with the move / avoid betting against it. If close is more accurate than open, our prices should always come from the latest snapshot.
## NBA props by implied mean (line changes included)
22191 player-stat-days with an open and a close snapshot (median gap 6.4 h).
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

### Forward test (from Nov 15, 15718 so far)
| stat | mean moved by | n | avg move | result vs open, in move direction | share of move realised |
|---|---|---|---|---|---|
| 3pm | 0.25-0.75 | 53 | 0.34 | +0.53 ± 0.25 | 155% |
| ast | 0.25-0.75 | 322 | 0.38 | +0.51 ± 0.13 | 134% |
| ast | 0.75-1.5 | 36 | 0.93 | +0.97 ± 0.49 | 104% |
| pra | 0.25-0.75 | 660 | 0.45 | +0.31 ± 0.31 | 69% |
| pra | 0.75-1.5 | 248 | 1.00 | +0.63 ± 0.50 | 64% |
| pra | 1.5-99 | 92 | 2.31 | +2.45 ± 0.82 | 106% |
| pts | 0.25-0.75 | 850 | 0.46 | -0.01 ± 0.22 | -3% |
| pts | 0.75-1.5 | 409 | 1.00 | +0.77 ± 0.34 | 77% |
| pts | 1.5-99 | 123 | 2.13 | +1.99 ± 0.58 | 93% |
| reb | 0.25-0.75 | 455 | 0.38 | +0.25 ± 0.13 | 67% |
| reb | 0.75-1.5 | 49 | 0.97 | +0.63 ± 0.41 | 65% |
| ALL | 0.25-0.75 | 2340 | 0.43 | +0.21 ± 0.12 | 50% |
| ALL | 0.75-1.5 | 742 | 0.99 | +0.72 ± 0.25 | 73% |
| ALL | 1.5-99 | 220 | 2.20 | +2.17 ± 0.47 | 99% |

Share realised ~100% = the move was right and the close is fair; >100% = moves under-react (bet with moves early); <0% = moves are noise/overreaction.