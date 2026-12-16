# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1604 (ncaab 1388, ncaaf 165, nfl 51). Data window: 2026-10-31 to 2026-12-15.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 361 | 54.7% | 47.6% | -7.0 | 2.6 |
| (0.6, 0.7] | 293 | 64.6% | 67.9% | +3.3 | 2.8 |
| (0.7, 0.8] | 248 | 74.7% | 73.8% | -0.9 | 2.8 |
| (0.8, 0.9] | 251 | 85.3% | 85.3% | -0.0 | 2.2 |
| (0.9, 1.0] | 451 | 95.5% | 98.9% | +3.4 | 1.0 |
| **all** | 1604 | 75.9% | 75.7% | -0.2 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 310 | 54.6% | 46.5% | -8.1 | 2.8 |
| (0.6, 0.7] | 231 | 64.7% | 67.1% | +2.4 | 3.1 |
| (0.7, 0.8] | 195 | 74.9% | 70.8% | -4.1 | 3.1 |
| (0.8, 0.9] | 210 | 85.4% | 86.2% | +0.8 | 2.4 |
| (0.9, 1.0] | 442 | 95.5% | 98.9% | +3.3 | 1.0 |
| **all** | 1388 | 76.8% | 76.0% | -0.8 | 1.0 |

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
| (0.5, 0.6] | 12 | 56.0% | 33.3% | -22.7 | 14.3 |
| (0.6, 0.7] | 19 | 65.4% | 68.4% | +3.0 | 10.9 |
| (0.7, 0.8] | 15 | 73.7% | 80.0% | +6.3 | 11.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 2 | 91.5% | 100.0% | +8.5 | 19.7 |
| **all** | 51 | 67.8% | 66.7% | -1.1 | 6.4 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).