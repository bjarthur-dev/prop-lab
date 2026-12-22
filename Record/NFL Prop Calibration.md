# NFL Prop Calibration
8187 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-21.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 74 | 50.1% | 48.6% | -1.4 | 5.8 |
| pass_yds | 408 | 50.0% | 53.4% | +3.5 | 2.5 |
| rec | 1671 | 48.7% | 48.1% | -0.6 | 1.2 |
| rec_yds | 3807 | 50.0% | 50.0% | -0.0 | 0.8 |
| rush_att | 447 | 49.7% | 43.2% | -6.5 | 2.4 |
| rush_yds | 1780 | 50.0% | 46.8% | -3.2 | 1.2 |
| ALL | 8187 | 49.7% | 48.7% | -1.0 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 205 | 37.5% | 32.7% | -4.8 |
| (0.4, 0.45] | 461 | 42.8% | 39.7% | -3.1 |
| (0.45, 0.55] | 7090 | 50.0% | 49.0% | -1.0 |
| (0.55, 0.6] | 317 | 57.1% | 60.9% | +3.8 |
| (0.6, 0.7] | 113 | 62.6% | 61.1% | -1.5 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 357 of 8187. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=73, said 50.1%, over hit 49.3%
- matched only pass_yds: n=407, said 50.0%, over hit 53.6%
- matched only rec: n=1565, said 48.7%, over hit 51.4%
- matched only rec_yds: n=3609, said 50.1%, over hit 52.8%
- matched only rush_att: n=442, said 49.7%, over hit 43.7%
- matched only rush_yds: n=1734, said 50.0%, over hit 48.0%

Low lines (rec <=2.5, yards <20): n=3137, books said over 49.7%, over hit 49.6% (-0.1).