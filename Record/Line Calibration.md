# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1400 (ncaab 1202, ncaaf 162, nfl 36). Data window: 2026-10-31 to 2026-12-09.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 309 | 54.7% | 49.2% | -5.5 | 2.8 |
| (0.6, 0.7] | 248 | 64.6% | 68.1% | +3.5 | 3.0 |
| (0.7, 0.8] | 221 | 74.7% | 73.3% | -1.4 | 2.9 |
| (0.8, 0.9] | 219 | 85.2% | 84.0% | -1.1 | 2.4 |
| (0.9, 1.0] | 403 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1400 | 76.1% | 76.1% | -0.0 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 264 | 54.7% | 47.3% | -7.3 | 3.1 |
| (0.6, 0.7] | 194 | 64.7% | 68.0% | +3.3 | 3.4 |
| (0.7, 0.8] | 171 | 74.9% | 70.2% | -4.8 | 3.3 |
| (0.8, 0.9] | 178 | 85.2% | 84.8% | -0.4 | 2.7 |
| (0.9, 1.0] | 395 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1202 | 77.1% | 76.4% | -0.7 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 39 | 55.2% | 61.5% | +6.3 | 8.0 |
| (0.6, 0.7] | 41 | 63.9% | 73.2% | +9.2 | 7.5 |
| (0.7, 0.8] | 37 | 74.1% | 86.5% | +12.4 | 7.2 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 162 | 70.3% | 75.9% | +5.6 | 3.5 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 6 | 54.3% | 50.0% | -4.3 | 20.3 |
| (0.6, 0.7] | 13 | 65.2% | 53.8% | -11.3 | 13.2 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 36 | 68.4% | 66.7% | -1.8 | 7.6 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).