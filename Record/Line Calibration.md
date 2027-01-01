# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1941 (ncaab 1697, ncaaf 189, nfl 55). Data window: 2026-10-31 to 2026-12-30.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 430 | 54.7% | 50.0% | -4.7 | 2.4 |
| (0.6, 0.7] | 353 | 64.7% | 66.6% | +1.9 | 2.5 |
| (0.7, 0.8] | 311 | 74.7% | 75.2% | +0.6 | 2.5 |
| (0.8, 0.9] | 301 | 85.1% | 86.4% | +1.3 | 2.1 |
| (0.9, 1.0] | 546 | 95.5% | 98.7% | +3.3 | 0.9 |
| **all** | 1941 | 75.9% | 76.4% | +0.5 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 373 | 54.6% | 48.5% | -6.1 | 2.6 |
| (0.6, 0.7] | 284 | 64.8% | 65.5% | +0.7 | 2.8 |
| (0.7, 0.8] | 248 | 74.8% | 72.6% | -2.2 | 2.8 |
| (0.8, 0.9] | 254 | 85.2% | 87.4% | +2.2 | 2.2 |
| (0.9, 1.0] | 538 | 95.5% | 98.7% | +3.2 | 0.9 |
| **all** | 1697 | 76.8% | 76.6% | -0.2 | 0.9 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 48 | 55.2% | 60.4% | +5.3 | 7.2 |
| (0.6, 0.7] | 48 | 64.2% | 72.9% | +8.7 | 6.9 |
| (0.7, 0.8] | 45 | 74.5% | 88.9% | +14.4 | 6.5 |
| (0.8, 0.9] | 41 | 84.9% | 80.5% | -4.4 | 5.6 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 189 | 69.9% | 76.2% | +6.3 | 3.2 |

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