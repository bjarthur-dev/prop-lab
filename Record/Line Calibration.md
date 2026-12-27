# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1832 (ncaab 1602, ncaaf 179, nfl 51). Data window: 2026-10-31 to 2026-12-25.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 403 | 54.6% | 49.6% | -5.0 | 2.5 |
| (0.6, 0.7] | 335 | 64.7% | 66.9% | +2.2 | 2.6 |
| (0.7, 0.8] | 291 | 74.6% | 75.3% | +0.6 | 2.6 |
| (0.8, 0.9] | 285 | 85.2% | 86.0% | +0.8 | 2.1 |
| (0.9, 1.0] | 518 | 95.5% | 98.6% | +3.2 | 0.9 |
| **all** | 1832 | 75.9% | 76.4% | +0.4 | 0.9 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 352 | 54.6% | 48.0% | -6.5 | 2.7 |
| (0.6, 0.7] | 268 | 64.8% | 65.7% | +0.9 | 2.9 |
| (0.7, 0.8] | 233 | 74.8% | 72.5% | -2.3 | 2.8 |
| (0.8, 0.9] | 239 | 85.2% | 87.0% | +1.8 | 2.3 |
| (0.9, 1.0] | 510 | 95.5% | 98.6% | +3.1 | 0.9 |
| **all** | 1602 | 76.8% | 76.5% | -0.4 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 44 | 55.1% | 61.4% | +6.3 | 7.5 |
| (0.6, 0.7] | 45 | 64.0% | 73.3% | +9.3 | 7.2 |
| (0.7, 0.8] | 43 | 74.2% | 88.4% | +14.1 | 6.7 |
| (0.8, 0.9] | 40 | 84.9% | 80.0% | -4.9 | 5.7 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 179 | 70.1% | 76.5% | +6.5 | 3.3 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 22 | 64.9% | 68.2% | +3.3 | 10.2 |
| (0.7, 0.8] | 15 | 72.7% | 80.0% | +7.3 | 11.5 |
| (0.8, 0.9] | 6 | 83.4% | 83.3% | -0.0 | 15.2 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 51 | 68.5% | 72.5% | +4.1 | 6.4 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).