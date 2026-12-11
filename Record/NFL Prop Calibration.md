# NFL Prop Calibration
5996 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-10.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 57 | 50.2% | 45.6% | -4.6 | 6.6 |
| pass_yds | 259 | 50.0% | 52.1% | +2.2 | 3.1 |
| rec | 1236 | 48.7% | 46.2% | -2.5 | 1.4 |
| rec_yds | 2817 | 50.0% | 48.2% | -1.8 | 0.9 |
| rush_att | 312 | 49.8% | 42.0% | -7.8 | 2.8 |
| rush_yds | 1315 | 50.0% | 45.9% | -4.0 | 1.4 |
| ALL | 5996 | 49.7% | 47.1% | -2.6 | 0.6 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 147 | 37.5% | 34.0% | -3.5 |
| (0.4, 0.45] | 344 | 42.8% | 39.5% | -3.3 |
| (0.45, 0.55] | 5185 | 50.0% | 47.3% | -2.7 |
| (0.55, 0.6] | 228 | 57.1% | 57.0% | -0.1 |
| (0.6, 0.7] | 91 | 62.4% | 60.4% | -1.9 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 278 of 5996. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=56, said 50.2%, over hit 46.4%
- matched only pass_yds: n=258, said 50.0%, over hit 52.3%
- matched only rec: n=1154, said 48.8%, over hit 49.5%
- matched only rec_yds: n=2662, said 50.0%, over hit 51.0%
- matched only rush_att: n=310, said 49.8%, over hit 42.3%
- matched only rush_yds: n=1278, said 50.0%, over hit 47.3%

Low lines (rec <=2.5, yards <20): n=2313, books said over 49.7%, over hit 48.8% (-0.9).