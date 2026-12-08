# NFL Prop Calibration
5863 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-07.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 247 | 50.0% | 52.6% | +2.7 | 3.2 |
| rec | 1212 | 48.7% | 46.1% | -2.6 | 1.4 |
| rec_yds | 2750 | 50.0% | 48.0% | -2.1 | 1.0 |
| rush_att | 307 | 49.8% | 42.3% | -7.4 | 2.8 |
| rush_yds | 1292 | 50.0% | 46.7% | -3.2 | 1.4 |
| ALL | 5863 | 49.7% | 47.2% | -2.6 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 141 | 37.5% | 34.8% | -2.7 |
| (0.4, 0.45] | 337 | 42.8% | 39.2% | -3.6 |
| (0.45, 0.55] | 5075 | 50.0% | 47.4% | -2.6 |
| (0.55, 0.6] | 220 | 57.0% | 57.3% | +0.2 |
| (0.6, 0.7] | 89 | 62.4% | 60.7% | -1.8 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 259 of 5863. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=246, said 50.0%, over hit 52.8%
- matched only rec: n=1136, said 48.8%, over hit 49.2%
- matched only rec_yds: n=2608, said 50.0%, over hit 50.6%
- matched only rush_att: n=305, said 49.8%, over hit 42.6%
- matched only rush_yds: n=1255, said 50.0%, over hit 48.1%

Low lines (rec <=2.5, yards <20): n=2269, books said over 49.7%, over hit 49.1% (-0.5).