# Line Calibration

Do the books' prices match what happens? Favourite's no-vig win chance (consensus of all books, Pinnacle 2x, FanDuel 1.5x) from the last saved snapshot before kickoff, vs. how often the favourite actually won.
Games: 1627 (ncaab 1421, ncaaf 166, nfl 40). Data window: 2026-10-31 to 2026-12-18.

## All sports
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 362 | 54.7% | 48.9% | -5.8 | 2.6 |
| (0.6, 0.7] | 287 | 64.7% | 67.9% | +3.3 | 2.8 |
| (0.7, 0.8] | 254 | 74.8% | 74.0% | -0.7 | 2.7 |
| (0.8, 0.9] | 254 | 85.2% | 85.4% | +0.2 | 2.2 |
| (0.9, 1.0] | 470 | 95.5% | 98.7% | +3.3 | 1.0 |
| **all** | 1627 | 76.1% | 76.3% | +0.2 | 1.0 |

## NCAAB
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 315 | 54.6% | 47.0% | -7.6 | 2.8 |
| (0.6, 0.7] | 229 | 64.7% | 67.7% | +2.9 | 3.2 |
| (0.7, 0.8] | 203 | 75.0% | 71.4% | -3.5 | 3.0 |
| (0.8, 0.9] | 212 | 85.3% | 86.3% | +1.0 | 2.4 |
| (0.9, 1.0] | 462 | 95.5% | 98.7% | +3.2 | 1.0 |
| **all** | 1421 | 77.0% | 76.5% | -0.5 | 1.0 |

## NCAAF
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 40 | 55.2% | 62.5% | +7.3 | 7.9 |
| (0.6, 0.7] | 43 | 63.8% | 72.1% | +8.3 | 7.3 |
| (0.7, 0.8] | 38 | 74.2% | 86.8% | +12.6 | 7.1 |
| (0.8, 0.9] | 38 | 85.0% | 78.9% | -6.0 | 5.8 |
| (0.9, 1.0] | 7 | 93.0% | 100.0% | +7.0 | 9.6 |
| **all** | 166 | 70.2% | 75.9% | +5.7 | 3.4 |

## NFL
| favourite priced | games | books said | actually won | gap (pts) | noise ± |
|---|---|---|---|---|---|
| (0.5, 0.6] | 7 | 54.8% | 57.1% | +2.4 | 18.8 |
| (0.6, 0.7] | 15 | 65.7% | 60.0% | -5.7 | 12.3 |
| (0.7, 0.8] | 13 | 72.8% | 76.9% | +4.1 | 12.3 |
| (0.8, 0.9] | 4 | 83.4% | 100.0% | +16.6 | 18.6 |
| (0.9, 1.0] | 1 | 91.2% | 100.0% | +8.8 | 28.4 |
| **all** | 40 | 68.5% | 70.0% | +1.5 | 7.2 |

Gap within about 2x the noise column = the prices were right. Small samples: re-run as data grows (results.yml).