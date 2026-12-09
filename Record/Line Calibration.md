# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1326 (ncaab 1128, ncaaf 162, nfl 36). Data window: 2026-10-31 to 2026-12-07.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 294 | 54.7% | 48.6% | -6.0 | 2.9 |
| (0.6, 0.7] | 234 | 64.6% | 69.2% | +4.7 | 3.1 |
| (0.7, 0.8] | 214 | 74.7% | 73.4% | -1.3 | 3.0 |
| (0.8, 0.9] | 204 | 85.2% | 83.3% | -1.9 | 2.5 |
| (0.9, 1.0] | 380 | 95.5% | 98.7% | +3.2 | 1.1 |
| **all** | 1326 | 76.0% | 75.9% | -0.1 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 249 | 54.6% | 46.6% | -8.0 | 3.2 |
| (0.6, 0.7] | 180 | 64.7% | 69.4% | +4.8 | 3.6 |
| (0.7, 0.8] | 164 | 75.0% | 70.1% | -4.9 | 3.4 |
| (0.8, 0.9] | 163 | 85.3% | 84.0% | -1.3 | 2.8 |
| (0.9, 1.0] | 372 | 95.5% | 98.7% | +3.1 | 1.1 |
| **all** | 1128 | 77.1% | 76.2% | -0.9 | 1.2 |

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