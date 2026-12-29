# NFL Prop Calibration
9685 player-lines (2+ books, last pregame quote) joined to play-by-play, 2026-10-25 to 2026-12-28.
Over side. 'Books said' = no-vig consensus chance of the over.

| stat | n | books said (over) | over hit | gap | noise ± |
|---|---|---|---|---|---|
| pass_att | 85 | 50.0% | 48.2% | -1.7 | 5.4 |
| pass_yds | 566 | 50.0% | 48.2% | -1.7 | 2.1 |
| rec | 1932 | 48.8% | 47.8% | -1.0 | 1.1 |
| rec_yds | 4499 | 50.0% | 48.6% | -1.4 | 0.7 |
| rush_att | 520 | 49.6% | 44.2% | -5.4 | 2.2 |
| rush_yds | 2083 | 50.0% | 46.9% | -3.1 | 1.1 |
| ALL | 9685 | 49.7% | 47.8% | -1.9 | 0.5 |

| priced (over) | n | books said | over hit | gap |
|---|---|---|---|---|
| (0.3, 0.4] | 236 | 37.4% | 32.2% | -5.2 |
| (0.4, 0.45] | 528 | 42.8% | 39.4% | -3.4 |
| (0.45, 0.55] | 8420 | 50.0% | 48.1% | -1.9 |
| (0.55, 0.6] | 365 | 57.1% | 58.9% | +1.8 |
| (0.6, 0.7] | 135 | 62.5% | 63.0% | +0.4 |
| (0.7, 1.0] | 1 | 71.2% | 0.0% | -71.2 |

Zero-stat games assumed (player known, no touch/target that day; true inactives would have voided): 463 of 9685. Results below with them counted as 0; 'matched only' excludes them (upper bound for overs).
- matched only pass_att: n=84, said 50.0%, over hit 48.8%
- matched only pass_yds: n=565, said 50.0%, over hit 48.3%
- matched only rec: n=1799, said 48.8%, over hit 51.3%
- matched only rec_yds: n=4236, said 50.1%, over hit 51.7%
- matched only rush_att: n=511, said 49.6%, over hit 45.0%
- matched only rush_yds: n=2027, said 50.0%, over hit 48.2%

Low lines (rec <=2.5, yards <20): n=3653, books said over 49.7%, over hit 48.4% (-1.3).