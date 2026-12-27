# NFL Prop Calibration
8892 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-26.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 85 | 50.0% | 48.2% | -1.7 | 5.4 |
| pass_yds | 507 | 49.9% | 50.3% | +0.4 | 2.2 |
| rec | 1782 | 48.7% | 47.9% | -0.9 | 1.2 |
| rec_yds | 4122 | 50.0% | 49.4% | -0.6 | 0.8 |
| rush_att | 483 | 49.6% | 43.3% | -6.3 | 2.3 |
| rush_yds | 1913 | 50.0% | 47.3% | -2.7 | 1.1 |
| ALL | 8892 | 49.7% | 48.4% | -1.4 | 0.5 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 221 | 37.4% | 31.2% | -6.1 |
| (0.4, 0.45] | 487 | 42.8% | 39.4% | -3.4 |
| (0.45, 0.55] | 7721 | 50.0% | 48.7% | -1.3 |
| (0.55, 0.6] | 336 | 57.1% | 60.1% | +3.0 |
| (0.6, 0.7] | 126 | 62.6% | 61.1% | -1.5 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 411 of 8892. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=84, said 50.0%, over hit 48.8%
- matched only pass_yds: n=506, said 49.9%, over hit 50.4%
- matched only rec: n=1662, said 48.8%, over hit 51.3%
- matched only rec_yds: n=3893, said 50.1%, over hit 52.4%
- matched only rush_att: n=475, said 49.6%, over hit 44.0%
- matched only rush_yds: n=1861, said 50.0%, over hit 48.6%

Low lines (rec <=2.5, yards <20): n=3372, books said over 49.7%, over hit 49.1% (-0.6).