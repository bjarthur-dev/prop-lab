# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1614 (ncaab 1409, ncaaf 166, nfl 39). Data window: 2026-10-31 to 2026-12-16.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 359 | 54.7% | 49.3% | -5.4 | 2.6 |
| (0.6, 0.7] | 285 | 64.6% | 68.1% | +3.4 | 2.8 |
| (0.7, 0.8] | 251 | 74.7% | 73.7% | -1.0 | 2.7 |
| (0.8, 0.9] | 253 | 85.2% | 85.4% | +0.1 | 2.2 |
| (0.9, 1.0] | 466 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1614 | 76.1% | 76.3% | +0.2 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 312 | 54.6% | 47.4% | -7.2 | 2.8 |
| (0.6, 0.7] | 227 | 64.7% | 67.8% | +3.1 | 3.2 |
| (0.7, 0.8] | 200 | 75.0% | 71.0% | -4.0 | 3.1 |
| (0.8, 0.9] | 212 | 85.3% | 86.3% | +1.0 | 2.4 |
| (0.9, 1.0] | 458 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1409 | 77.0% | 76.6% | -0.5 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 40 | 55.2% | 62.5% | +7.3 | 7.9 |
| (0.6, 0.7] | 43 | 63.8% | 72.1% | +8.3 | 7.3 |
| (0.7, 0.8] | 38 | 74.2% | 86.8% | +12.6 | 7.1 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 166 | 70.2% | 75.9% | +5.7 | 3.4 |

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