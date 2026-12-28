# NFL Prop Calibration
9612 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-27.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 85 | 50.0% | 48.2% | -1.7 | 5.4 |
| pass_yds | 559 | 50.0% | 48.3% | -1.7 | 2.1 |
| rec | 1919 | 48.8% | 47.8% | -1.0 | 1.1 |
| rec_yds | 4465 | 50.0% | 48.7% | -1.4 | 0.7 |
| rush_att | 515 | 49.6% | 44.1% | -5.5 | 2.2 |
| rush_yds | 2069 | 50.0% | 47.1% | -2.9 | 1.1 |
| ALL | 9612 | 49.7% | 47.9% | -1.9 | 0.5 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 236 | 37.4% | 32.2% | -5.2 |
| (0.4, 0.45] | 524 | 42.8% | 39.3% | -3.5 |
| (0.45, 0.55] | 8355 | 50.0% | 48.2% | -1.9 |
| (0.55, 0.6] | 361 | 57.1% | 59.0% | +1.9 |
| (0.6, 0.7] | 135 | 62.5% | 63.0% | +0.4 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 462 of 9612. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=84, said 50.0%, over hit 48.8%
- matched only pass_yds: n=558, said 50.0%, over hit 48.4%
- matched only rec: n=1787, said 48.8%, over hit 51.3%
- matched only rec_yds: n=4202, said 50.1%, over hit 51.7%
- matched only rush_att: n=506, said 49.6%, over hit 44.9%
- matched only rush_yds: n=2013, said 50.0%, over hit 48.4%

Low lines (rec <=2.5, yards <20): n=3631, books said over 49.7%, over hit 48.5% (-1.2).