# NFL Prop Calibration
7094 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-17.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 70 | 50.1% | 48.6% | -1.5 | 6.0 |
| pass_yds | 306 | 50.0% | 56.5% | +6.5 | 2.9 |
| rec | 1457 | 48.7% | 47.4% | -1.3 | 1.3 |
| rec_yds | 3317 | 50.0% | 49.4% | -0.6 | 0.9 |
| rush_att | 392 | 49.7% | 42.3% | -7.4 | 2.5 |
| rush_yds | 1552 | 50.0% | 45.7% | -4.2 | 1.3 |
| ALL | 7094 | 49.7% | 48.1% | -1.6 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 174 | 37.5% | 33.9% | -3.6 |
| (0.4, 0.45] | 413 | 42.8% | 40.0% | -2.8 |
| (0.45, 0.55] | 6128 | 50.0% | 48.3% | -1.7 |
| (0.55, 0.6] | 277 | 57.1% | 59.2% | +2.1 |
| (0.6, 0.7] | 101 | 62.4% | 62.4% | -0.1 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 330 of 7094. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=69, said 50.1%, over hit 49.3%
- matched only pass_yds: n=305, said 50.0%, over hit 56.7%
- matched only rec: n=1358, said 48.7%, over hit 50.9%
- matched only rec_yds: n=3133, said 50.0%, over hit 52.3%
- matched only rush_att: n=388, said 49.7%, over hit 42.8%
- matched only rush_yds: n=1511, said 50.0%, over hit 47.0%

Low lines (rec <=2.5, yards <20): n=2739, books said over 49.7%, over hit 49.1% (-0.6).