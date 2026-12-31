# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1900 (ncaab 1658, ncaaf 187, nfl 55). Data window: 2026-10-31 to 2026-12-30.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 414 | 54.7% | 50.0% | -4.7 | 2.4 |
| (0.6, 0.7] | 342 | 64.7% | 66.4% | +1.6 | 2.6 |
| (0.7, 0.8] | 305 | 74.7% | 75.1% | +0.4 | 2.5 |
| (0.8, 0.9] | 295 | 85.2% | 86.1% | +0.9 | 2.1 |
| (0.9, 1.0] | 544 | 95.5% | 98.7% | +3.2 | 0.9 |
| **all** | 1900 | 76.1% | 76.5% | +0.4 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 359 | 54.6% | 48.2% | -6.4 | 2.6 |
| (0.6, 0.7] | 273 | 64.8% | 65.2% | +0.4 | 2.9 |
| (0.7, 0.8] | 242 | 74.8% | 72.3% | -2.5 | 2.8 |
| (0.8, 0.9] | 248 | 85.3% | 87.1% | +1.8 | 2.3 |
| (0.9, 1.0] | 536 | 95.5% | 98.7% | +3.2 | 0.9 |
| **all** | 1658 | 77.0% | 76.7% | -0.4 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 46 | 55.3% | 63.0% | +7.8 | 7.3 |
| (0.6, 0.7] | 48 | 64.2% | 72.9% | +8.7 | 6.9 |
| (0.7, 0.8] | 45 | 74.5% | 88.9% | +14.4 | 6.5 |
| (0.8, 0.9] | 41 | 84.9% | 80.5% | -4.4 | 5.6 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 187 | 70.1% | 77.0% | +6.9 | 3.2 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 9 | 55.4% | 55.6% | +0.2 | 16.6 |
| (0.6, 0.7] | 21 | 65.1% | 66.7% | +1.6 | 10.4 |
| (0.7, 0.8] | 18 | 73.2% | 77.8% | +4.6 | 10.4 |
| (0.8, 0.9] | 6 | 83.4% | 83.3% | -0.0 | 15.2 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 55 | 68.6% | 70.9% | +2.3 | 6.1 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).