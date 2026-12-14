# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1560 (ncaab 1347, ncaaf 163, nfl 50). Data window: 2026-10-31 to 2026-12-13.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 352 | 54.7% | 47.4% | -7.3 | 2.7 |
| (0.6, 0.7] | 287 | 64.6% | 67.6% | +3.0 | 2.8 |
| (0.7, 0.8] | 241 | 74.7% | 73.9% | -0.9 | 2.8 |
| (0.8, 0.9] | 247 | 85.2% | 85.0% | -0.2 | 2.3 |
| (0.9, 1.0] | 433 | 95.4% | 98.8% | +3.4 | 1.0 |
| **all** | 1560 | 75.8% | 75.4% | -0.3 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 301 | 54.6% | 46.2% | -8.4 | 2.9 |
| (0.6, 0.7] | 227 | 64.7% | 67.0% | +2.2 | 3.2 |
| (0.7, 0.8] | 189 | 74.9% | 70.9% | -4.0 | 3.2 |
| (0.8, 0.9] | 206 | 85.3% | 85.9% | +0.6 | 2.5 |
| (0.9, 1.0] | 424 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1347 | 76.7% | 75.8% | -0.9 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 39 | 55.2% | 61.5% | +6.3 | 8.0 |
| (0.6, 0.7] | 42 | 63.9% | 71.4% | +7.6 | 7.4 |
| (0.7, 0.8] | 37 | 74.1% | 86.5% | +12.4 | 7.2 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 163 | 70.3% | 75.5% | +5.2 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 12 | 56.0% | 33.3% | -22.7 | 14.3 |
| (0.6, 0.7] | 18 | 65.2% | 66.7% | +1.5 | 11.2 |
| (0.7, 0.8] | 15 | 73.7% | 80.0% | +6.3 | 11.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 2 | 91.5% | 100.0% | +8.5 | 19.7 |
| **all** | 50 | 67.7% | 66.0% | -1.7 | 6.5 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).