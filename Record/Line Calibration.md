# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1572 (ncaab 1358, ncaaf 163, nfl 51). Data window: 2026-10-31 to 2026-12-14.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 358 | 54.7% | 47.5% | -7.2 | 2.6 |
| (0.6, 0.7] | 289 | 64.7% | 67.8% | +3.2 | 2.8 |
| (0.7, 0.8] | 242 | 74.7% | 73.6% | -1.2 | 2.8 |
| (0.8, 0.9] | 247 | 85.2% | 85.0% | -0.2 | 2.3 |
| (0.9, 1.0] | 436 | 95.5% | 98.9% | +3.4 | 1.0 |
| **all** | 1572 | 75.7% | 75.4% | -0.3 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 307 | 54.6% | 46.3% | -8.3 | 2.8 |
| (0.6, 0.7] | 228 | 64.7% | 67.1% | +2.4 | 3.2 |
| (0.7, 0.8] | 190 | 75.0% | 70.5% | -4.4 | 3.1 |
| (0.8, 0.9] | 206 | 85.3% | 85.9% | +0.6 | 2.5 |
| (0.9, 1.0] | 427 | 95.5% | 98.8% | +3.3 | 1.0 |
| **all** | 1358 | 76.7% | 75.7% | -1.0 | 1.1 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 39 | 55.2% | 61.5% | +6.3 | 8.0 |
| (0.6, 0.7] | 42 | 63.9% | 71.4% | +7.6 | 7.4 |
| (0.7, 0.8] | 37 | 74.1% | 86.5% | +12.4 | 7.2 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 163 | 70.3% | 75.5% | +5.2 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 12 | 56.0% | 33.3% | -22.7 | 14.3 |
| (0.6, 0.7] | 19 | 65.4% | 68.4% | +3.0 | 10.9 |
| (0.7, 0.8] | 15 | 73.7% | 80.0% | +6.3 | 11.4 |
| (0.8, 0.9] | 3 | 84.3% | 100.0% | +15.7 | 21.0 |
| (0.9, 1.0] | 2 | 91.5% | 100.0% | +8.5 | 19.7 |
| **all** | 51 | 67.8% | 66.7% | -1.1 | 6.4 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).