# NFL Prop Calibration
5019 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-11-29.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 55 | 50.2% | 43.6% | -6.6 | 6.7 |
| pass_yds | 232 | 50.0% | 52.2% | +2.2 | 3.3 |
| rec | 1006 | 48.7% | 45.4% | -3.2 | 1.6 |
| rec_yds | 2374 | 50.0% | 46.2% | -3.9 | 1.0 |
| rush_att | 240 | 49.9% | 44.2% | -5.7 | 3.2 |
| rush_yds | 1112 | 49.9% | 46.6% | -3.4 | 1.5 |
| ALL | 5019 | 49.7% | 46.3% | -3.5 | 0.7 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 112 | 37.6% | 36.6% | -1.0 |
| (0.4, 0.45] | 290 | 42.8% | 37.6% | -5.2 |
| (0.45, 0.55] | 4359 | 50.0% | 46.4% | -3.6 |
| (0.55, 0.6] | 184 | 56.9% | 57.1% | +0.1 |
| (0.6, 0.7] | 73 | 62.3% | 61.6% | -0.7 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 227 of 5019. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=54, said 50.2%, over hit 44.4%
- matched only pass_yds: n=231, said 50.0%, over hit 52.4%
- matched only rec: n=939, said 48.7%, over hit 48.7%
- matched only rec_yds: n=2249, said 50.0%, over hit 48.7%
- matched only rush_att: n=238, said 49.9%, over hit 44.5%
- matched only rush_yds: n=1081, said 49.9%, over hit 47.9%

Low lines (rec <=2.5, yards <20): n=1896, books said over 49.6%, over hit 47.9% (-1.7).