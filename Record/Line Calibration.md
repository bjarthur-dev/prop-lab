# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1570 (ncaab 1366, ncaaf 165, nfl 39). Data window: 2026-10-31 to 2026-12-15.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 352 | 54.7% | 48.9% | -5.8 | 2.7 |
| (0.6, 0.7] | 281 | 64.6% | 68.0% | +3.3 | 2.9 |
| (0.7, 0.8] | 245 | 74.7% | 73.5% | -1.2 | 2.8 |
| (0.8, 0.9] | 247 | 85.3% | 85.4% | +0.2 | 2.3 |
| (0.9, 1.0] | 445 | 95.5% | 98.9% | +3.4 | 1.0 |
| **all** | 1570 | 76.0% | 76.1% | +0.1 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 306 | 54.6% | 47.1% | -7.5 | 2.8 |
| (0.6, 0.7] | 223 | 64.7% | 67.7% | +3.0 | 3.2 |
| (0.7, 0.8] | 194 | 74.9% | 70.6% | -4.3 | 3.1 |
| (0.8, 0.9] | 206 | 85.3% | 86.4% | +1.1 | 2.5 |
| (0.9, 1.0] | 437 | 95.5% | 98.9% | +3.3 | 1.0 |
| **all** | 1366 | 76.9% | 76.3% | -0.6 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 39 | 55.2% | 61.5% | +6.3 | 8.0 |
| (0.6, 0.7] | 43 | 63.8% | 72.1% | +8.3 | 7.3 |
| (0.7, 0.8] | 38 | 74.2% | 86.8% | +12.6 | 7.1 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 165 | 70.3% | 75.8% | +5.5 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 15 | 65.7% | 60.0% | -5.7 | 12.3 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 39 | 68.2% | 69.2% | +1.1 | 7.3 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).