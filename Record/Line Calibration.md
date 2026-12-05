# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1226 (ncaab 1048, ncaaf 155, nfl 23). Data window: 2026-10-31 to 2026-12-03.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 276 | 54.7% | 49.3% | -5.5 | 3.0 |
| (0.6, 0.7] | 211 | 64.6% | 68.7% | +4.1 | 3.3 |
| (0.7, 0.8] | 185 | 74.7% | 73.0% | -1.7 | 3.2 |
| (0.8, 0.9] | 190 | 85.3% | 83.7% | -1.6 | 2.6 |
| (0.9, 1.0] | 364 | 95.5% | 98.6% | +3.1 | 1.1 |
| **all** | 1226 | 76.3% | 76.2% | -0.1 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 233 | 54.6% | 47.2% | -7.4 | 3.3 |
| (0.6, 0.7] | 163 | 64.7% | 68.7% | +4.0 | 3.7 |
| (0.7, 0.8] | 143 | 75.0% | 69.2% | -5.8 | 3.6 |
| (0.8, 0.9] | 152 | 85.4% | 84.2% | -1.2 | 2.9 |
| (0.9, 1.0] | 357 | 95.5% | 98.6% | +3.1 | 1.1 |
| **all** | 1048 | 77.4% | 76.4% | -0.9 | 1.2 |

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
| (0.5, 0.6] | 5 | 54.3% | 60.0% | +5.7 | 22.3 |
| (0.6, 0.7] | 9 | 65.3% | 55.6% | -9.7 | 15.9 |
| (0.7, 0.8] | 6 | 71.8% | 83.3% | +11.6 | 18.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| **all** | 23 | 67.1% | 69.6% | +2.5 | 9.6 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).