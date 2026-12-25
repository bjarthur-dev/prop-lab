# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1839 (ncaab 1614, ncaaf 178, nfl 47). Data window: 2026-10-31 to 2026-12-23.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 404 | 54.6% | 49.5% | -5.1 | 2.5 |
| (0.6, 0.7] | 331 | 64.7% | 66.5% | +1.8 | 2.6 |
| (0.7, 0.8] | 294 | 74.7% | 75.5% | +0.9 | 2.5 |
| (0.8, 0.9] | 288 | 85.2% | 86.1% | +1.0 | 2.1 |
| (0.9, 1.0] | 522 | 95.5% | 98.7% | +3.2 | 0.9 |
| **all** | 1839 | 76.0% | 76.4% | +0.4 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 353 | 54.6% | 48.2% | -6.4 | 2.7 |
| (0.6, 0.7] | 268 | 64.8% | 65.7% | +0.9 | 2.9 |
| (0.7, 0.8] | 237 | 74.8% | 73.0% | -1.8 | 2.8 |
| (0.8, 0.9] | 242 | 85.2% | 87.2% | +2.0 | 2.3 |
| (0.9, 1.0] | 514 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1614 | 76.9% | 76.6% | -0.2 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 44 | 55.1% | 59.1% | +4.0 | 7.5 |
| (0.6, 0.7] | 44 | 63.9% | 72.7% | +8.8 | 7.2 |
| (0.7, 0.8] | 43 | 74.2% | 88.4% | +14.1 | 6.7 |
| (0.8, 0.9] | 40 | 84.9% | 80.0% | -4.9 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 178 | 70.1% | 75.8% | +5.7 | 3.3 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 19 | 65.3% | 63.2% | -2.1 | 10.9 |
| (0.7, 0.8] | 14 | 72.7% | 78.6% | +5.8 | 11.9 |
| (0.8, 0.9] | 6 | 83.4% | 83.3% | -0.0 | 15.2 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 47 | 68.8% | 70.2% | +1.4 | 6.6 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).