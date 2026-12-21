# NFL Prop Calibration
8092 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-20.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 74 | 50.1% | 48.6% | -1.4 | 5.8 |
| pass_yds | 398 | 50.0% | 54.0% | +4.1 | 2.5 |
| rec | 1655 | 48.7% | 48.1% | -0.6 | 1.2 |
| rec_yds | 3762 | 50.0% | 50.0% | -0.1 | 0.8 |
| rush_att | 445 | 49.7% | 42.9% | -6.7 | 2.4 |
| rush_yds | 1758 | 50.0% | 46.3% | -3.7 | 1.2 |
| ALL | 8092 | 49.7% | 48.6% | -1.1 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 202 | 37.5% | 32.7% | -4.8 |
| (0.4, 0.45] | 457 | 42.8% | 39.8% | -3.0 |
| (0.45, 0.55] | 7006 | 50.0% | 48.9% | -1.1 |
| (0.55, 0.6] | 313 | 57.1% | 61.0% | +3.9 |
| (0.6, 0.7] | 113 | 62.6% | 61.1% | -1.5 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 357 of 8092. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=73, said 50.1%, over hit 49.3%
- matched only pass_yds: n=397, said 50.0%, over hit 54.2%
- matched only rec: n=1549, said 48.7%, over hit 51.4%
- matched only rec_yds: n=3564, said 50.1%, over hit 52.7%
- matched only rush_att: n=440, said 49.7%, over hit 43.4%
- matched only rush_yds: n=1712, said 50.0%, over hit 47.5%

Low lines (rec <=2.5, yards <20): n=3089, books said over 49.7%, over hit 49.6% (-0.1).