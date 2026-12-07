# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1379 (ncaab 1184, ncaaf 165, nfl 30). Data window: 2026-10-31 to 2026-12-06.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 319 | 54.7% | 48.6% | -6.1 | 2.8 |
| (0.6, 0.7] | 244 | 64.6% | 70.1% | +5.5 | 3.1 |
| (0.7, 0.8] | 229 | 74.6% | 74.2% | -0.4 | 2.9 |
| (0.8, 0.9] | 207 | 85.2% | 81.6% | -3.6 | 2.5 |
| (0.9, 1.0] | 380 | 95.5% | 98.7% | +3.2 | 1.1 |
| **all** | 1379 | 75.6% | 75.4% | -0.2 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 274 | 54.6% | 46.7% | -7.9 | 3.0 |
| (0.6, 0.7] | 192 | 64.7% | 70.3% | +5.6 | 3.4 |
| (0.7, 0.8] | 179 | 74.9% | 70.9% | -4.0 | 3.2 |
| (0.8, 0.9] | 166 | 85.3% | 81.9% | -3.4 | 2.7 |
| (0.9, 1.0] | 373 | 95.5% | 98.7% | +3.1 | 1.1 |
| **all** | 1184 | 76.5% | 75.5% | -1.0 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 40 | 55.3% | 60.0% | +4.7 | 7.9 |
| (0.6, 0.7] | 41 | 63.9% | 73.2% | +9.2 | 7.5 |
| (0.7, 0.8] | 39 | 74.0% | 87.2% | +13.1 | 7.0 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 165 | 70.3% | 75.8% | +5.4 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 5 | 54.3% | 60.0% | +5.7 | 22.3 |
| (0.6, 0.7] | 11 | 64.7% | 54.5% | -10.2 | 14.4 |
| (0.7, 0.8] | 11 | 72.4% | 81.8% | +9.4 | 13.5 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| **all** | 30 | 67.8% | 70.0% | +2.2 | 8.4 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).