# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 964 (ncaab 835, ncaaf 116, nfl 13). Data window: 2026-10-31 to 2026-11-28.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 209 | 54.8% | 49.8% | -5.1 | 3.4 |
| (0.6, 0.7] | 154 | 64.5% | 66.2% | +1.8 | 3.9 |
| (0.7, 0.8] | 142 | 75.0% | 76.1% | +1.1 | 3.6 |
| (0.8, 0.9] | 140 | 85.4% | 82.1% | -3.3 | 3.0 |
| (0.9, 1.0] | 319 | 95.5% | 98.4% | +2.9 | 1.2 |
| **all** | 964 | 77.2% | 77.1% | -0.2 | 1.2 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 177 | 54.8% | 47.5% | -7.3 | 3.7 |
| (0.6, 0.7] | 121 | 64.5% | 66.1% | +1.6 | 4.4 |
| (0.7, 0.8] | 110 | 75.2% | 72.7% | -2.5 | 4.1 |
| (0.8, 0.9] | 112 | 85.4% | 82.1% | -3.3 | 3.3 |
| (0.9, 1.0] | 315 | 95.6% | 98.4% | +2.9 | 1.2 |
| **all** | 835 | 78.4% | 77.4% | -1.0 | 1.3 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 28 | 55.2% | 60.7% | +5.5 | 9.4 |
| (0.6, 0.7] | 28 | 64.2% | 67.9% | +3.7 | 9.1 |
| (0.7, 0.8] | 29 | 74.2% | 93.1% | +18.9 | 8.1 |
| (0.8, 0.9] | 27 | 85.5% | 81.5% | -4.0 | 6.8 |
| (0.9, 1.0] | 4 | 92.5% | 100.0% | +7.5 | 13.1 |
| **all** | 116 | 70.5% | 76.7% | +6.3 | 4.1 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 4 | 55.5% | 75.0% | +19.5 | 24.9 |
| (0.6, 0.7] | 5 | 65.2% | 60.0% | -5.2 | 21.3 |
| (0.7, 0.8] | 3 | 73.9% | 33.3% | -40.5 | 25.4 |
| (0.8, 0.9] | 1 | 84.7% | 100.0% | +15.3 | 36.0 |
| **all** | 13 | 65.7% | 61.5% | -4.2 | 12.9 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).