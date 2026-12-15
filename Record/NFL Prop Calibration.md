# NFL Prop Calibration
6976 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-14.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 65 | 50.1% | 44.6% | -5.5 | 6.2 |
| pass_yds | 291 | 50.0% | 54.3% | +4.3 | 2.9 |
| rec | 1441 | 48.7% | 47.3% | -1.4 | 1.3 |
| rec_yds | 3269 | 50.0% | 49.2% | -0.8 | 0.9 |
| rush_att | 385 | 49.7% | 42.3% | -7.4 | 2.5 |
| rush_yds | 1525 | 50.0% | 46.3% | -3.7 | 1.3 |
| ALL | 6976 | 49.7% | 48.0% | -1.8 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 172 | 37.5% | 34.3% | -3.2 |
| (0.4, 0.45] | 407 | 42.8% | 40.0% | -2.7 |
| (0.45, 0.55] | 6022 | 50.0% | 48.1% | -1.8 |
| (0.55, 0.6] | 273 | 57.1% | 59.3% | +2.2 |
| (0.6, 0.7] | 101 | 62.4% | 62.4% | -0.1 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 327 of 6976. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=64, said 50.1%, over hit 45.3%
- matched only pass_yds: n=290, said 50.0%, over hit 54.5%
- matched only rec: n=1344, said 48.7%, over hit 50.7%
- matched only rec_yds: n=3086, said 50.0%, over hit 52.1%
- matched only rush_att: n=381, said 49.8%, over hit 42.8%
- matched only rush_yds: n=1484, said 50.0%, over hit 47.6%

Low lines (rec <=2.5, yards <20): n=2716, books said over 49.7%, over hit 49.1% (-0.6).