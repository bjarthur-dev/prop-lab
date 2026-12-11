# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1416 (ncaab 1217, ncaaf 162, nfl 37). Data window: 2026-10-31 to 2026-12-10.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 315 | 54.7% | 48.9% | -5.8 | 2.8 |
| (0.6, 0.7] | 250 | 64.6% | 68.0% | +3.4 | 3.0 |
| (0.7, 0.8] | 222 | 74.7% | 73.4% | -1.2 | 2.9 |
| (0.8, 0.9] | 225 | 85.2% | 84.4% | -0.7 | 2.4 |
| (0.9, 1.0] | 404 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1416 | 76.1% | 76.0% | -0.1 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 270 | 54.6% | 47.0% | -7.6 | 3.0 |
| (0.6, 0.7] | 195 | 64.7% | 67.7% | +3.0 | 3.4 |
| (0.7, 0.8] | 172 | 74.9% | 70.3% | -4.6 | 3.3 |
| (0.8, 0.9] | 184 | 85.2% | 85.3% | +0.1 | 2.6 |
| (0.9, 1.0] | 396 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1217 | 77.0% | 76.3% | -0.8 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 39 | 55.2% | 61.5% | +6.3 | 8.0 |
| (0.6, 0.7] | 41 | 63.9% | 73.2% | +9.2 | 7.5 |
| (0.7, 0.8] | 37 | 74.1% | 86.5% | +12.4 | 7.2 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 162 | 70.3% | 75.9% | +5.6 | 3.5 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 6 | 54.3% | 50.0% | -4.3 | 20.3 |
| (0.6, 0.7] | 14 | 65.4% | 57.1% | -8.2 | 12.7 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 37 | 68.4% | 67.6% | -0.9 | 7.5 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).