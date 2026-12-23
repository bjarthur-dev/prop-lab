# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1794 (ncaab 1569, ncaaf 171, nfl 54). Data window: 2026-10-31 to 2026-12-22.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 395 | 54.6% | 49.6% | -5.0 | 2.5 |
| (0.6, 0.7] | 328 | 64.6% | 65.9% | +1.2 | 2.6 |
| (0.7, 0.8] | 289 | 74.6% | 74.4% | -0.2 | 2.6 |
| (0.8, 0.9] | 283 | 85.2% | 85.9% | +0.7 | 2.1 |
| (0.9, 1.0] | 499 | 95.5% | 98.4% | +2.9 | 0.9 |
| **all** | 1794 | 75.9% | 75.9% | +0.0 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 345 | 54.6% | 47.5% | -7.0 | 2.7 |
| (0.6, 0.7] | 264 | 64.7% | 65.5% | +0.8 | 2.9 |
| (0.7, 0.8] | 233 | 74.9% | 72.5% | -2.3 | 2.8 |
| (0.8, 0.9] | 236 | 85.3% | 86.9% | +1.6 | 2.3 |
| (0.9, 1.0] | 491 | 95.5% | 98.4% | +2.9 | 0.9 |
| **all** | 1569 | 76.7% | 76.1% | -0.6 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 41 | 55.1% | 63.4% | +8.3 | 7.8 |
| (0.6, 0.7] | 43 | 63.8% | 72.1% | +8.3 | 7.3 |
| (0.7, 0.8] | 40 | 74.1% | 87.5% | +13.4 | 6.9 |
| (0.8, 0.9] | 40 | 84.9% | 80.0% | -4.9 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 171 | 70.3% | 76.6% | +6.3 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 9 | 54.9% | 66.7% | +11.7 | 16.6 |
| (0.6, 0.7] | 21 | 65.1% | 57.1% | -7.9 | 10.4 |
| (0.7, 0.8] | 16 | 72.6% | 68.8% | -3.8 | 11.2 |
| (0.8, 0.9] | 7 | 83.9% | 85.7% | +1.9 | 13.9 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 54 | 68.5% | 66.7% | -1.9 | 6.2 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).