# NFL Prop Calibration
8314 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-24.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 77 | 50.0% | 46.8% | -3.2 | 5.7 |
| pass_yds | 426 | 49.9% | 51.2% | +1.2 | 2.4 |
| rec | 1691 | 48.7% | 48.0% | -0.7 | 1.2 |
| rec_yds | 3862 | 50.0% | 49.7% | -0.3 | 0.8 |
| rush_att | 454 | 49.7% | 43.2% | -6.5 | 2.3 |
| rush_yds | 1804 | 50.0% | 47.2% | -2.8 | 1.2 |
| ALL | 8314 | 49.7% | 48.5% | -1.2 | 0.5 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 208 | 37.4% | 32.2% | -5.2 |
| (0.4, 0.45] | 468 | 42.8% | 39.5% | -3.3 |
| (0.45, 0.55] | 7201 | 50.0% | 48.8% | -1.2 |
| (0.55, 0.6] | 321 | 57.1% | 60.7% | +3.7 |
| (0.6, 0.7] | 115 | 62.5% | 61.7% | -0.8 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 372 of 8314. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=76, said 50.0%, over hit 47.4%
- matched only pass_yds: n=425, said 49.9%, over hit 51.3%
- matched only rec: n=1582, said 48.7%, over hit 51.3%
- matched only rec_yds: n=3657, said 50.1%, over hit 52.5%
- matched only rush_att: n=447, said 49.7%, over hit 43.8%
- matched only rush_yds: n=1755, said 50.0%, over hit 48.5%

Low lines (rec <=2.5, yards <20): n=3175, books said over 49.7%, over hit 49.4% (-0.2).