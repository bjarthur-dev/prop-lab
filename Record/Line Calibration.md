# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1520 (ncaab 1320, ncaaf 163, nfl 37). Data window: 2026-10-31 to 2026-12-12.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 342 | 54.7% | 48.5% | -6.1 | 2.7 |
| (0.6, 0.7] | 273 | 64.7% | 67.4% | +2.7 | 2.9 |
| (0.7, 0.8] | 237 | 74.7% | 73.4% | -1.3 | 2.8 |
| (0.8, 0.9] | 242 | 85.2% | 85.1% | -0.1 | 2.3 |
| (0.9, 1.0] | 426 | 95.5% | 98.8% | +3.4 | 1.0 |
| **all** | 1520 | 75.9% | 75.7% | -0.2 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 297 | 54.6% | 46.8% | -7.8 | 2.9 |
| (0.6, 0.7] | 217 | 64.8% | 67.3% | +2.5 | 3.2 |
| (0.7, 0.8] | 187 | 74.9% | 70.6% | -4.3 | 3.2 |
| (0.8, 0.9] | 201 | 85.3% | 86.1% | +0.8 | 2.5 |
| (0.9, 1.0] | 418 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1320 | 76.8% | 76.0% | -0.8 | 1.1 |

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
| (0.5, 0.6] | 6 | 54.3% | 50.0% | -4.3 | 20.3 |
| (0.6, 0.7] | 14 | 65.4% | 57.1% | -8.2 | 12.7 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 37 | 68.4% | 67.6% | -0.9 | 7.5 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).