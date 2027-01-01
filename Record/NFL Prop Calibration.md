# NFL Prop Calibration
9854 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-31.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 90 | 49.9% | 47.8% | -2.1 | 5.3 |
| pass_yds | 587 | 50.0% | 50.1% | +0.1 | 2.1 |
| rec | 1954 | 48.8% | 48.0% | -0.8 | 1.1 |
| rec_yds | 4574 | 50.0% | 49.1% | -1.0 | 0.7 |
| rush_att | 528 | 49.6% | 44.3% | -5.3 | 2.2 |
| rush_yds | 2121 | 50.0% | 46.6% | -3.4 | 1.1 |
| ALL | 9854 | 49.7% | 48.1% | -1.6 | 0.5 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 238 | 37.4% | 32.4% | -5.0 |
| (0.4, 0.45] | 535 | 42.8% | 39.6% | -3.2 |
| (0.45, 0.55] | 8574 | 50.0% | 48.4% | -1.6 |
| (0.55, 0.6] | 369 | 57.1% | 59.3% | +2.2 |
| (0.6, 0.7] | 137 | 62.6% | 63.5% | +0.9 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 469 of 9854. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=89, said 49.9%, over hit 48.3%
- matched only pass_yds: n=586, said 50.0%, over hit 50.2%
- matched only rec: n=1819, said 48.8%, over hit 51.6%
- matched only rec_yds: n=4307, said 50.1%, over hit 52.1%
- matched only rush_att: n=519, said 49.6%, over hit 45.1%
- matched only rush_yds: n=2065, said 50.0%, over hit 47.8%

Low lines (rec <=2.5, yards <20): n=3710, books said over 49.7%, over hit 48.7% (-1.0).