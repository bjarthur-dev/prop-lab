# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1792 (ncaab 1568, ncaaf 171, nfl 53). Data window: 2026-10-31 to 2026-12-21.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 394 | 54.6% | 50.0% | -4.6 | 2.5 |
| (0.6, 0.7] | 330 | 64.7% | 65.2% | +0.5 | 2.6 |
| (0.7, 0.8] | 288 | 74.7% | 74.7% | -0.0 | 2.6 |
| (0.8, 0.9] | 287 | 85.3% | 86.1% | +0.8 | 2.1 |
| (0.9, 1.0] | 493 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1792 | 75.8% | 75.9% | +0.0 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 344 | 54.6% | 48.0% | -6.6 | 2.7 |
| (0.6, 0.7] | 265 | 64.8% | 64.9% | +0.1 | 2.9 |
| (0.7, 0.8] | 232 | 74.9% | 72.8% | -2.1 | 2.8 |
| (0.8, 0.9] | 242 | 85.4% | 86.8% | +1.4 | 2.3 |
| (0.9, 1.0] | 485 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1568 | 76.7% | 76.1% | -0.6 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 41 | 55.1% | 63.4% | +8.3 | 7.8 |
| (0.6, 0.7] | 44 | 63.8% | 70.5% | +6.7 | 7.2 |
| (0.7, 0.8] | 40 | 74.1% | 87.5% | +13.4 | 6.9 |
| (0.8, 0.9] | 39 | 85.0% | 79.5% | -5.6 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 171 | 70.2% | 76.0% | +5.8 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 9 | 54.9% | 66.7% | +11.7 | 16.6 |
| (0.6, 0.7] | 21 | 65.1% | 57.1% | -7.9 | 10.4 |
| (0.7, 0.8] | 16 | 72.6% | 68.8% | -3.8 | 11.2 |
| (0.8, 0.9] | 6 | 84.0% | 100.0% | +16.0 | 15.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 53 | 68.3% | 67.9% | -0.3 | 6.3 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).