# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1857 (ncaab 1613, ncaaf 183, nfl 61). Data window: 2026-10-31 to 2026-12-29.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 410 | 54.7% | 50.2% | -4.4 | 2.5 |
| (0.6, 0.7] | 338 | 64.7% | 67.2% | +2.5 | 2.6 |
| (0.7, 0.8] | 298 | 74.7% | 75.2% | +0.5 | 2.5 |
| (0.8, 0.9] | 288 | 85.2% | 86.1% | +0.9 | 2.1 |
| (0.9, 1.0] | 523 | 95.5% | 98.7% | +3.2 | 0.9 |
| **all** | 1857 | 75.9% | 76.5% | +0.6 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 353 | 54.5% | 48.2% | -6.4 | 2.7 |
| (0.6, 0.7] | 268 | 64.8% | 65.7% | +0.9 | 2.9 |
| (0.7, 0.8] | 235 | 74.8% | 72.3% | -2.5 | 2.8 |
| (0.8, 0.9] | 242 | 85.2% | 87.2% | +1.9 | 2.3 |
| (0.9, 1.0] | 515 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1613 | 76.9% | 76.6% | -0.3 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 46 | 55.3% | 63.0% | +7.8 | 7.3 |
| (0.6, 0.7] | 46 | 64.1% | 73.9% | +9.8 | 7.1 |
| (0.7, 0.8] | 44 | 74.4% | 88.6% | +14.3 | 6.6 |
| (0.8, 0.9] | 40 | 84.9% | 80.0% | -4.9 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 183 | 70.0% | 77.0% | +7.0 | 3.3 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 11 | 55.6% | 63.6% | +8.0 | 15.0 |
| (0.6, 0.7] | 24 | 64.8% | 70.8% | +6.0 | 9.7 |
| (0.7, 0.8] | 19 | 73.3% | 78.9% | +5.6 | 10.1 |
| (0.8, 0.9] | 6 | 83.4% | 83.3% | -0.0 | 15.2 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 61 | 68.1% | 73.8% | +5.7 | 5.9 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).