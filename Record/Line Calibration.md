# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1140 (ncaab 963, ncaaf 155, nfl 22). Data window: 2026-10-31 to 2026-12-01.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 249 | 54.8% | 50.2% | -4.6 | 3.2 |
| (0.6, 0.7] | 194 | 64.7% | 68.0% | +3.4 | 3.4 |
| (0.7, 0.8] | 174 | 74.8% | 74.1% | -0.6 | 3.3 |
| (0.8, 0.9] | 175 | 85.2% | 84.0% | -1.2 | 2.7 |
| (0.9, 1.0] | 348 | 95.5% | 98.6% | +3.1 | 1.1 |
| **all** | 1140 | 76.6% | 76.8% | +0.2 | 1.2 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 207 | 54.7% | 48.3% | -6.4 | 3.5 |
| (0.6, 0.7] | 146 | 64.8% | 67.8% | +3.0 | 4.0 |
| (0.7, 0.8] | 132 | 75.1% | 70.5% | -4.6 | 3.8 |
| (0.8, 0.9] | 137 | 85.3% | 84.7% | -0.6 | 3.0 |
| (0.9, 1.0] | 341 | 95.6% | 98.5% | +3.0 | 1.1 |
| **all** | 963 | 77.9% | 77.3% | -0.6 | 1.2 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 38 | 55.3% | 60.5% | +5.2 | 8.1 |
| (0.6, 0.7] | 39 | 64.0% | 71.8% | +7.7 | 7.7 |
| (0.7, 0.8] | 36 | 74.0% | 86.1% | +12.1 | 7.3 |
| (0.8, 0.9] | 35 | 85.1% | 80.0% | -5.1 | 6.0 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 155 | 70.3% | 75.5% | +5.2 | 3.5 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 4 | 55.3% | 50.0% | -5.3 | 24.9 |
| (0.6, 0.7] | 9 | 65.3% | 55.6% | -9.7 | 15.9 |
| (0.7, 0.8] | 6 | 71.8% | 83.3% | +11.6 | 18.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| **all** | 22 | 67.8% | 68.2% | +0.4 | 9.8 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).