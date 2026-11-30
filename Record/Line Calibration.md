# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1053 (ncaab 881, ncaaf 155, nfl 17). Data window: 2026-10-31 to 2026-11-29.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 229 | 54.8% | 49.3% | -5.5 | 3.3 |
| (0.6, 0.7] | 175 | 64.6% | 69.1% | +4.6 | 3.6 |
| (0.7, 0.8] | 163 | 74.7% | 74.8% | +0.1 | 3.4 |
| (0.8, 0.9] | 160 | 85.3% | 83.8% | -1.5 | 2.8 |
| (0.9, 1.0] | 326 | 95.5% | 98.5% | +3.0 | 1.1 |
| **all** | 1053 | 76.7% | 77.0% | +0.3 | 1.2 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 188 | 54.7% | 46.8% | -7.9 | 3.6 |
| (0.6, 0.7] | 130 | 64.7% | 68.5% | +3.8 | 4.2 |
| (0.7, 0.8] | 122 | 75.1% | 71.3% | -3.7 | 3.9 |
| (0.8, 0.9] | 122 | 85.3% | 84.4% | -0.9 | 3.2 |
| (0.9, 1.0] | 319 | 95.5% | 98.4% | +2.9 | 1.2 |
| **all** | 881 | 78.0% | 77.3% | -0.7 | 1.3 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 38 | 55.3% | 60.5% | +5.2 | 8.1 |
| (0.6, 0.7] | 39 | 64.0% | 71.8% | +7.7 | 7.7 |
| (0.7, 0.8] | 36 | 74.0% | 86.1% | +12.1 | 7.3 |
| (0.8, 0.9] | 35 | 85.1% | 80.0% | -5.1 | 6.0 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 155 | 70.3% | 75.5% | +5.2 | 3.5 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 3 | 56.4% | 66.7% | +10.3 | 28.6 |
| (0.6, 0.7] | 6 | 65.7% | 66.7% | +0.9 | 19.4 |
| (0.7, 0.8] | 5 | 71.6% | 80.0% | +8.4 | 20.2 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| **all** | 17 | 69.1% | 76.5% | +7.4 | 11.0 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).