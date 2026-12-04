# NFL Prop Calibration
5170 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-03.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 239 | 50.0% | 53.1% | +3.2 | 3.2 |
| rec | 1043 | 48.7% | 45.7% | -2.9 | 1.5 |
| rec_yds | 2445 | 50.0% | 46.8% | -3.2 | 1.0 |
| rush_att | 250 | 49.9% | 44.0% | -5.9 | 3.2 |
| rush_yds | 1138 | 49.9% | 46.8% | -3.1 | 1.5 |
| ALL | 5170 | 49.7% | 46.7% | -3.0 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 120 | 37.5% | 36.7% | -0.8 |
| (0.4, 0.45] | 298 | 42.8% | 37.9% | -4.9 |
| (0.45, 0.55] | 4483 | 50.0% | 46.9% | -3.1 |
| (0.55, 0.6] | 192 | 57.0% | 57.8% | +0.8 |
| (0.6, 0.7] | 76 | 62.5% | 60.5% | -1.9 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 227 of 5170. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=238, said 50.0%, over hit 53.4%
- matched only rec: n=976, said 48.7%, over hit 48.9%
- matched only rec_yds: n=2320, said 50.0%, over hit 49.4%
- matched only rush_att: n=248, said 49.9%, over hit 44.4%
- matched only rush_yds: n=1107, said 49.9%, over hit 48.1%

Low lines (rec <=2.5, yards <20): n=1965, books said over 49.6%, over hit 48.5% (-1.1).