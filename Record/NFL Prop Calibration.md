# NFL Prop Calibration
6875 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-13.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 60 | 50.2% | 46.7% | -3.5 | 6.5 |
| pass_yds | 281 | 50.0% | 54.4% | +4.5 | 3.0 |
| rec | 1426 | 48.7% | 47.3% | -1.4 | 1.3 |
| rec_yds | 3228 | 50.0% | 49.1% | -1.0 | 0.9 |
| rush_att | 379 | 49.8% | 42.2% | -7.5 | 2.6 |
| rush_yds | 1501 | 50.0% | 46.3% | -3.7 | 1.3 |
| ALL | 6875 | 49.7% | 47.9% | -1.8 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 171 | 37.5% | 34.5% | -3.0 |
| (0.4, 0.45] | 402 | 42.8% | 40.0% | -2.7 |
| (0.45, 0.55] | 5930 | 50.0% | 48.1% | -1.9 |
| (0.55, 0.6] | 271 | 57.1% | 59.0% | +1.9 |
| (0.6, 0.7] | 100 | 62.4% | 63.0% | +0.6 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 319 of 6875. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=59, said 50.2%, over hit 47.5%
- matched only pass_yds: n=280, said 50.0%, over hit 54.6%
- matched only rec: n=1331, said 48.7%, over hit 50.7%
- matched only rec_yds: n=3051, said 50.0%, over hit 51.9%
- matched only rush_att: n=375, said 49.8%, over hit 42.7%
- matched only rush_yds: n=1460, said 50.0%, over hit 47.6%

Low lines (rec <=2.5, yards <20): n=2672, books said over 49.7%, over hit 49.1% (-0.6).