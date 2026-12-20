# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1661 (ncaab 1452, ncaaf 169, nfl 40). Data window: 2026-10-31 to 2026-12-18.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 369 | 54.6% | 49.9% | -4.8 | 2.6 |
| (0.6, 0.7] | 295 | 64.6% | 67.1% | +2.5 | 2.8 |
| (0.7, 0.8] | 257 | 74.8% | 74.3% | -0.4 | 2.7 |
| (0.8, 0.9] | 263 | 85.2% | 85.9% | +0.7 | 2.2 |
| (0.9, 1.0] | 477 | 95.5% | 98.7% | +3.3 | 1.0 |
| **all** | 1661 | 76.1% | 76.5% | +0.4 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 320 | 54.6% | 47.8% | -6.8 | 2.8 |
| (0.6, 0.7] | 237 | 64.7% | 66.7% | +2.0 | 3.1 |
| (0.7, 0.8] | 206 | 75.0% | 71.8% | -3.1 | 3.0 |
| (0.8, 0.9] | 220 | 85.3% | 86.8% | +1.5 | 2.4 |
| (0.9, 1.0] | 469 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1452 | 77.0% | 76.7% | -0.4 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 42 | 55.1% | 64.3% | +9.2 | 7.7 |
| (0.6, 0.7] | 43 | 63.8% | 72.1% | +8.3 | 7.3 |
| (0.7, 0.8] | 38 | 74.2% | 86.8% | +12.6 | 7.1 |
| (0.8, 0.9] | 39 | 84.9% | 79.5% | -5.4 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 169 | 70.1% | 76.3% | +6.3 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 15 | 65.7% | 60.0% | -5.7 | 12.3 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 4 | 83.4% | 100.0% | +16.6 | 18.6 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 40 | 68.5% | 70.0% | +1.5 | 7.2 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).