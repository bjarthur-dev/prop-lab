# NFL Prop Calibration
5794 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-06.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 242 | 50.0% | 53.7% | +3.7 | 3.2 |
| rec | 1199 | 48.7% | 46.2% | -2.5 | 1.4 |
| rec_yds | 2721 | 50.0% | 47.8% | -2.2 | 1.0 |
| rush_att | 304 | 49.8% | 42.1% | -7.7 | 2.9 |
| rush_yds | 1273 | 50.0% | 46.4% | -3.5 | 1.4 |
| ALL | 5794 | 49.7% | 47.1% | -2.7 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 139 | 37.5% | 35.3% | -2.2 |
| (0.4, 0.45] | 335 | 42.8% | 39.1% | -3.7 |
| (0.45, 0.55] | 5015 | 50.0% | 47.3% | -2.7 |
| (0.55, 0.6] | 218 | 57.0% | 57.3% | +0.3 |
| (0.6, 0.7] | 86 | 62.5% | 60.5% | -2.0 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 254 of 5794. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=241, said 50.0%, over hit 53.9%
- matched only rec: n=1124, said 48.8%, over hit 49.3%
- matched only rec_yds: n=2581, said 50.0%, over hit 50.4%
- matched only rush_att: n=302, said 49.8%, over hit 42.4%
- matched only rush_yds: n=1238, said 50.0%, over hit 47.7%

Low lines (rec <=2.5, yards <20): n=2236, books said over 49.7%, over hit 48.8% (-0.8).