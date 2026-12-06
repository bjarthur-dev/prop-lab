# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1288 (ncaab 1103, ncaaf 162, nfl 23). Data window: 2026-10-31 to 2026-12-05.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 300 | 54.7% | 48.3% | -6.4 | 2.9 |
| (0.6, 0.7] | 224 | 64.6% | 69.2% | +4.6 | 3.2 |
| (0.7, 0.8] | 200 | 74.7% | 73.5% | -1.2 | 3.1 |
| (0.8, 0.9] | 195 | 85.2% | 83.1% | -2.2 | 2.5 |
| (0.9, 1.0] | 369 | 95.5% | 98.6% | +3.1 | 1.1 |
| **all** | 1288 | 75.8% | 75.5% | -0.3 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 255 | 54.6% | 46.3% | -8.4 | 3.1 |
| (0.6, 0.7] | 175 | 64.7% | 69.1% | +4.4 | 3.6 |
| (0.7, 0.8] | 156 | 74.9% | 69.9% | -5.1 | 3.5 |
| (0.8, 0.9] | 155 | 85.3% | 83.9% | -1.4 | 2.8 |
| (0.9, 1.0] | 362 | 95.5% | 98.6% | +3.1 | 1.1 |
| **all** | 1103 | 76.8% | 75.7% | -1.1 | 1.2 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 40 | 55.3% | 60.0% | +4.7 | 7.9 |
| (0.6, 0.7] | 40 | 64.0% | 72.5% | +8.5 | 7.6 |
| (0.7, 0.8] | 38 | 74.0% | 86.8% | +12.8 | 7.1 |
| (0.8, 0.9] | 37 | 85.0% | 78.4% | -6.6 | 5.9 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 162 | 70.2% | 75.3% | +5.1 | 3.5 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 5 | 54.3% | 60.0% | +5.7 | 22.3 |
| (0.6, 0.7] | 9 | 65.3% | 55.6% | -9.7 | 15.9 |
| (0.7, 0.8] | 6 | 71.8% | 83.3% | +11.6 | 18.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| **all** | 23 | 67.1% | 69.6% | +2.5 | 9.6 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).