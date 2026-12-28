# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1839 (ncaab 1602, ncaaf 184, nfl 53). Data window: 2026-10-31 to 2026-12-26.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 405 | 54.6% | 49.9% | -4.8 | 2.5 |
| (0.6, 0.7] | 336 | 64.7% | 67.0% | +2.3 | 2.6 |
| (0.7, 0.8] | 295 | 74.7% | 74.9% | +0.3 | 2.5 |
| (0.8, 0.9] | 285 | 85.2% | 86.0% | +0.8 | 2.1 |
| (0.9, 1.0] | 518 | 95.5% | 98.6% | +3.2 | 0.9 |
| **all** | 1839 | 75.9% | 76.3% | +0.4 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 352 | 54.6% | 48.0% | -6.5 | 2.7 |
| (0.6, 0.7] | 268 | 64.8% | 65.7% | +0.9 | 2.9 |
| (0.7, 0.8] | 233 | 74.8% | 72.5% | -2.3 | 2.8 |
| (0.8, 0.9] | 239 | 85.2% | 87.0% | +1.8 | 2.3 |
| (0.9, 1.0] | 510 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1602 | 76.8% | 76.5% | -0.4 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 46 | 55.2% | 63.0% | +7.8 | 7.3 |
| (0.6, 0.7] | 46 | 64.1% | 73.9% | +9.8 | 7.1 |
| (0.7, 0.8] | 45 | 74.3% | 86.7% | +12.3 | 6.5 |
| (0.8, 0.9] | 40 | 84.9% | 80.0% | -4.9 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 184 | 70.0% | 76.6% | +6.6 | 3.3 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 22 | 64.9% | 68.2% | +3.3 | 10.2 |
| (0.7, 0.8] | 17 | 73.2% | 76.5% | +3.3 | 10.7 |
| (0.8, 0.9] | 6 | 83.4% | 83.3% | -0.0 | 15.2 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 53 | 68.8% | 71.7% | +2.9 | 6.2 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).