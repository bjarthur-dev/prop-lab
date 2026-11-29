# NFL Prop Calibration
4497 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-11-27.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 229 | 50.0% | 52.0% | +2.0 | 3.3 |
| rec | 874 | 48.6% | 45.0% | -3.6 | 1.7 |
| rec_yds | 2140 | 50.0% | 45.5% | -4.6 | 1.1 |
| rush_att | 200 | 49.8% | 43.0% | -6.8 | 3.5 |
| rush_yds | 999 | 50.0% | 45.5% | -4.4 | 1.6 |
| ALL | 4497 | 49.7% | 45.6% | -4.1 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 101 | 37.6% | 38.6% | +1.0 |
| (0.4, 0.45] | 254 | 42.8% | 36.2% | -6.6 |
| (0.45, 0.55] | 3920 | 50.0% | 45.7% | -4.3 |
| (0.55, 0.6] | 157 | 57.0% | 55.4% | -1.5 |
| (0.6, 0.7] | 64 | 62.4% | 62.5% | +0.1 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 204 of 4497. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=228, said 50.0%, over hit 52.2%
- matched only rec: n=815, said 48.6%, over hit 48.2%
- matched only rec_yds: n=2029, said 50.0%, over hit 48.0%
- matched only rush_att: n=198, said 49.8%, over hit 43.4%
- matched only rush_yds: n=969, said 50.0%, over hit 47.0%

Low lines (rec <=2.5, yards <20): n=1676, books said over 49.6%, over hit 47.6% (-2.1).