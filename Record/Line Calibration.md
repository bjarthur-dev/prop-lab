# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1430 (ncaab 1231, ncaaf 162, nfl 37). Data window: 2026-10-31 to 2026-12-11.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 319 | 54.7% | 48.3% | -6.4 | 2.8 |
| (0.6, 0.7] | 250 | 64.6% | 68.0% | +3.4 | 3.0 |
| (0.7, 0.8] | 224 | 74.7% | 73.2% | -1.4 | 2.9 |
| (0.8, 0.9] | 230 | 85.2% | 84.8% | -0.4 | 2.3 |
| (0.9, 1.0] | 407 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1430 | 76.1% | 75.9% | -0.2 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 274 | 54.6% | 46.4% | -8.3 | 3.0 |
| (0.6, 0.7] | 195 | 64.7% | 67.7% | +3.0 | 3.4 |
| (0.7, 0.8] | 174 | 74.9% | 70.1% | -4.8 | 3.3 |
| (0.8, 0.9] | 189 | 85.3% | 85.7% | +0.4 | 2.6 |
| (0.9, 1.0] | 399 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1231 | 77.0% | 76.1% | -0.9 | 1.1 |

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