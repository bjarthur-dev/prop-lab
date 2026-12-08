# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1411 (ncaab 1211, ncaaf 165, nfl 35). Data window: 2026-10-31 to 2026-12-07.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 324 | 54.7% | 48.1% | -6.5 | 2.8 |
| (0.6, 0.7] | 250 | 64.6% | 69.6% | +5.0 | 3.0 |
| (0.7, 0.8] | 236 | 74.7% | 74.2% | -0.5 | 2.8 |
| (0.8, 0.9] | 212 | 85.2% | 81.6% | -3.6 | 2.4 |
| (0.9, 1.0] | 389 | 95.5% | 98.7% | +3.2 | 1.1 |
| **all** | 1411 | 75.6% | 75.3% | -0.3 | 1.1 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 278 | 54.6% | 46.4% | -8.2 | 3.0 |
| (0.6, 0.7] | 197 | 64.7% | 70.1% | +5.3 | 3.4 |
| (0.7, 0.8] | 184 | 74.9% | 71.2% | -3.7 | 3.2 |
| (0.8, 0.9] | 171 | 85.2% | 81.9% | -3.4 | 2.7 |
| (0.9, 1.0] | 381 | 95.5% | 98.7% | +3.2 | 1.1 |
| **all** | 1211 | 76.5% | 75.5% | -1.1 | 1.1 |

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
| (0.5, 0.6] | 6 | 54.3% | 50.0% | -4.3 | 20.3 |
| (0.6, 0.7] | 12 | 64.8% | 50.0% | -14.8 | 13.8 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 35 | 68.4% | 65.7% | -2.7 | 7.7 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).