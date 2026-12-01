# NFL Prop Calibration
5082 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-11-30.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 236 | 50.0% | 53.0% | +3.0 | 3.3 |
| rec | 1021 | 48.6% | 45.6% | -3.0 | 1.5 |
| rec_yds | 2401 | 50.0% | 46.5% | -3.5 | 1.0 |
| rush_att | 244 | 49.9% | 43.9% | -6.0 | 3.2 |
| rush_yds | 1125 | 50.0% | 46.8% | -3.1 | 1.5 |
| ALL | 5082 | 49.7% | 46.5% | -3.2 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 115 | 37.6% | 35.7% | -1.9 |
| (0.4, 0.45] | 293 | 42.8% | 37.9% | -4.9 |
| (0.45, 0.55] | 4413 | 50.0% | 46.7% | -3.3 |
| (0.55, 0.6] | 187 | 57.0% | 57.2% | +0.3 |
| (0.6, 0.7] | 73 | 62.3% | 61.6% | -0.7 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 227 of 5082. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=235, said 50.0%, over hit 53.2%
- matched only rec: n=954, said 48.7%, over hit 48.8%
- matched only rec_yds: n=2276, said 50.0%, over hit 49.0%
- matched only rush_att: n=242, said 49.9%, over hit 44.2%
- matched only rush_yds: n=1094, said 50.0%, over hit 48.2%

Low lines (rec <=2.5, yards <20): n=1924, books said over 49.6%, over hit 48.1% (-1.6).