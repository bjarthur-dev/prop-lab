# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1747 (ncaab 1533, ncaaf 172, nfl 42). Data window: 2026-10-31 to 2026-12-19.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 388 | 54.6% | 49.7% | -4.9 | 2.5 |
| (0.6, 0.7] | 321 | 64.7% | 66.4% | +1.6 | 2.7 |
| (0.7, 0.8] | 277 | 74.7% | 74.7% | -0.0 | 2.6 |
| (0.8, 0.9] | 279 | 85.3% | 86.4% | +1.1 | 2.1 |
| (0.9, 1.0] | 482 | 95.5% | 98.8% | +3.3 | 0.9 |
| **all** | 1747 | 75.8% | 76.1% | +0.3 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 339 | 54.6% | 47.8% | -6.8 | 2.7 |
| (0.6, 0.7] | 261 | 64.8% | 65.9% | +1.1 | 3.0 |
| (0.7, 0.8] | 225 | 74.9% | 72.4% | -2.5 | 2.9 |
| (0.8, 0.9] | 234 | 85.4% | 87.2% | +1.8 | 2.3 |
| (0.9, 1.0] | 474 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1533 | 76.7% | 76.3% | -0.4 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 42 | 55.1% | 64.3% | +9.2 | 7.7 |
| (0.6, 0.7] | 44 | 63.8% | 70.5% | +6.7 | 7.2 |
| (0.7, 0.8] | 39 | 74.2% | 87.2% | +13.0 | 7.0 |
| (0.8, 0.9] | 40 | 85.0% | 80.0% | -5.0 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 172 | 70.1% | 76.2% | +6.0 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 16 | 65.4% | 62.5% | -2.9 | 11.9 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 5 | 83.4% | 100.0% | +16.6 | 16.6 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 42 | 68.7% | 71.4% | +2.7 | 7.0 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).