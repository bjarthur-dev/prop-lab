# NFL Calibration v2 (void-exact via snap counts)
6898 of 6976 lines kept (player had ≥1 offensive snap). Split 2026-11-22.

| stat | n | books said (over) | over hit | gap | H1 | H2 | ± |
|---|---|---|---|---|---|---|---|
| pass_att | 64 | 50.1% | 45.3% | -4.8 | -5.8 | +0.6 | 6.2 |
| pass_yds | 290 | 50.0% | 54.5% | +4.5 | +4.6 | +4.3 | 2.9 |
| rec | 1421 | 48.7% | 48.0% | -0.7 | -1.5 | +0.2 | 1.3 |
| rec_yds | 3242 | 50.0% | 49.6% | -0.4 | -2.8 | +2.8 | 0.9 |
| rush_att | 381 | 49.8% | 42.8% | -7.0 | -6.1 | -7.7 | 2.6 |
| rush_yds | 1500 | 50.0% | 47.1% | -2.9 | -3.6 | -1.9 | 1.3 |

## Context extra beyond base (66 cells; ≈0.8 pass by chance). offense_pct is same-game (look-ahead) — diagnostic only.

| stat     | feat        | bucket        |    n |   extra |     z |    H1 |    H2 | pass   |
|:---------|:------------|:--------------|-----:|--------:|------:|------:|------:|:-------|
| rec_yds  | offense_pct | (0.0, 0.5]    |  918 |    -7.2 | -4.35 |  -4   | -11.4 | True   |
| rush_att | offense_pct | (0.0, 0.5]    |  119 |   -14.8 | -3.25 | -10.2 | -18.8 | True   |
| rec      | offense_pct | (0.0, 0.5]    |  438 |    -7.2 | -3.07 |  -7.7 |  -6.7 | True   |
| rush_yds | offense_pct | (0.0, 0.5]    |  546 |    -6.5 | -3.05 |  -7.9 |  -4.5 | True   |
| rush_yds | team_fav    | (-30.0, -3.5] |  503 |    -6.1 | -2.72 |  -7.3 |  -4.1 | True   |
| rush_yds | is_home     | (-0.5, 0.5]   |  737 |    -4.4 | -2.42 |  -0.1 | -10.6 | False  |
| pass_yds | team_fav    | (-30.0, -3.5] |   96 |   -11.8 | -2.32 | -13.7 |  -7.7 | False  |
| pass_yds | total       | (42, 47]      |  106 |   -10.2 | -2.09 | -12.2 |  -4.6 | False  |
| rec_yds  | total       | (47, 80]      |  887 |    -2.6 | -1.56 |  -3.8 |  -0.6 | False  |
| rec_yds  | share_trend | (0.05, 1.0]   |  556 |    -2.9 | -1.38 |  -6.8 |   2.4 | False  |
| rec      | team_fav    | (-30.0, -3.5] |  474 |    -2.5 | -1.11 |  -3.1 |  -1.9 | False  |
| rush_yds | total       | (47, 80]      |  406 |    -2.7 | -1.08 |  -6.2 |   3.7 | False  |
| rec_yds  | team_fav    | (-3.5, 3.5]   | 1274 |    -1.4 | -1    |  -3.4 |   1.4 | False  |
| rush_yds | total       | (0, 42]       |  556 |    -2   | -0.92 |   0.1 |  -4   | False  |
| rush_yds | share_trend | (-1.0, -0.05] |  377 |    -2.3 | -0.89 |  -1.3 |  -3.7 | False  |
| rec      | total       | (47, 80]      |  399 |    -2   | -0.83 |  -2.7 |  -1   | False  |
| rush_att | is_home     | (-0.5, 0.5]   |  189 |    -3   | -0.82 |   2.3 |  -7.9 | False  |
| rec      | is_home     | (0.5, 1.5]    |  690 |    -1.5 | -0.79 |   0.6 |  -4   | False  |
| rush_att | total       | (42, 47]      |  122 |    -3.2 | -0.71 |  -8.3 |   1.5 | False  |
| rec      | share_trend | (0.05, 1.0]   |  241 |    -1.7 | -0.55 |  -2.9 |  -0.3 | False  |
| pass_yds | is_home     | (0.5, 1.5]    |  157 |    -1.7 | -0.42 |  -0.4 |  -4.5 | False  |
| rec_yds  | team_fav    | (-30.0, -3.5] | 1060 |    -0.6 | -0.41 |  -4.4 |   4.6 | False  |
| rec_yds  | total       | (42, 47]      | 1191 |    -0.6 | -0.38 |  -2.9 |   3.3 | False  |
| rush_att | share_trend | (-1.0, -0.05] |  112 |    -0.9 | -0.2  |   2.9 |  -4.9 | False  |
| rush_att | team_fav    | (-3.5, 3.5]   |  145 |    -0.7 | -0.17 |   7   |  -6.7 | False  |
| rec      | total       | (0, 42]       |  525 |    -0.2 | -0.11 |  -0.2 |  -0.3 | False  |
| rush_yds | share_trend | (-0.05, 0.05] |  455 |    -0.2 | -0.09 |  -6.8 |   8.6 | False  |
| rec_yds  | is_home     | (-0.5, 0.5]   | 1675 |    -0   | -0.03 |  -4.2 |   5.6 | False  |
| rush_att | share_trend | (0.05, 1.0]   |  122 |    -0.1 | -0.02 |   5.1 |  -3.7 | False  |
| pass_yds | team_fav    | (3.5, 30.0]   |   88 |     0.1 |  0.03 |   6.8 | -15.8 | False  |
| rec_yds  | is_home     | (0.5, 1.5]    | 1567 |     0   |  0.03 |  -0.4 |   0.7 | False  |
| pass_yds | offense_pct | (0.8, 1.01]   |  280 |     0.2 |  0.06 |   1.6 |  -2.7 | False  |
| rush_att | team_fav    | (3.5, 30.0]   |  110 |     0.4 |  0.08 |  -0.1 |   0.8 | False  |
| rush_att | team_fav    | (-30.0, -3.5] |  126 |     0.5 |  0.1  |  -4.9 |   5.3 | False  |
| pass_att | offense_pct | (0.8, 1.01]   |   62 |     1.5 |  0.23 |   0.7 |   5.4 | False  |
| rush_yds | team_fav    | (3.5, 30.0]   |  409 |     0.6 |  0.24 |   0.8 |   0.4 | False  |
| rush_att | total       | (0, 42]       |  162 |     1   |  0.26 |  12.7 |  -6   | False  |
| rec      | team_fav    | (3.5, 30.0]   |  409 |     0.6 |  0.26 |   0.1 |   1.4 | False  |
| rec      | offense_pct | (0.5, 0.8]    |  642 |     0.9 |  0.44 |   0.3 |   1.4 | False  |
| rush_att | total       | (47, 80]      |   97 |     2.3 |  0.45 |  -2.5 |   9.2 | False  |
| pass_yds | is_home     | (-0.5, 0.5]   |  133 |     2   |  0.45 |   0.8 |   4   | False  |
| rush_att | share_trend | (-0.05, 0.05] |  112 |     2.8 |  0.6  |  -2.4 |   7.3 | False  |
| rec      | is_home     | (-0.5, 0.5]   |  731 |     1.4 |  0.77 |  -2.1 |   5.5 | False  |
| rec      | team_fav    | (-3.5, 3.5]   |  538 |     1.7 |  0.81 |   0.6 |   2.9 | False  |
| rush_att | is_home     | (0.5, 1.5]    |  192 |     2.9 |  0.81 |  -0.8 |   5.8 | False  |
| rec      | total       | (42, 47]      |  497 |     1.9 |  0.85 |   0.4 |   3.8 | False  |
| pass_yds | total       | (0, 42]       |   96 |     5   |  0.97 |  16.1 | -12.1 | False  |
| pass_yds | total       | (47, 80]      |   88 |     6.8 |  1.28 |   0.7 |  18.8 | False  |
| rush_att | offense_pct | (0.8, 1.01]   |  121 |     5.9 |  1.31 |   3.5 |   7.9 | False  |
| rush_yds | offense_pct | (0.8, 1.01]   |  528 |     2.9 |  1.33 |  -0.1 |   7.2 | False  |
| rec_yds  | offense_pct | (0.8, 1.01]   |  857 |     2.6 |  1.54 |  -1.7 |   9.8 | False  |
| rec_yds  | team_fav    | (3.5, 30.0]   |  908 |     2.7 |  1.63 |   1.4 |   4.5 | False  |
| rec_yds  | total       | (0, 42]       | 1164 |     2.6 |  1.75 |  -0.4 |   5.5 | False  |
| rush_att | offense_pct | (0.5, 0.8]    |  141 |     7.4 |  1.77 |   7.8 |   7.1 | False  |
| rec      | share_trend | (-1.0, -0.05] |  213 |     6.1 |  1.81 |   2.3 |  10   | False  |
| rec_yds  | share_trend | (-0.05, 0.05] | 1743 |     2.3 |  1.88 |  -0.3 |   5.8 | False  |
| rush_yds | total       | (42, 47]      |  538 |     4   |  1.88 |   2.9 |   6.1 | False  |
| rush_yds | offense_pct | (0.5, 0.8]    |  426 |     4.8 |  1.98 |   8.4 |  -0.1 | False  |
| pass_yds | team_fav    | (-3.5, 3.5]   |  106 |    10.6 |  2.18 |   7.6 |  15.4 | False  |
| rec_yds  | offense_pct | (0.5, 0.8]    | 1467 |     3   |  2.26 |  -1.7 |   8.9 | False  |
| rec      | share_trend | (-0.05, 0.05] |  767 |     4.1 |  2.3  |   3.5 |   4.8 | False  |
| rush_yds | team_fav    | (-3.5, 3.5]   |  588 |     4.8 |  2.32 |   4.3 |   5.5 | False  |
| rush_yds | is_home     | (0.5, 1.5]    |  763 |     4.3 |  2.37 |  -1.2 |  12.2 | False  |
| rush_yds | share_trend | (0.05, 1.0]   |  433 |     6.5 |  2.7  |  10.3 |   0.9 | True   |
| rec      | offense_pct | (0.8, 1.01]   |  341 |     7.6 |  2.85 |   5.2 |  11   | True   |
| rec_yds  | share_trend | (-1.0, -0.05] |  514 |    11.5 |  5.2  |   6.8 |  16.9 | True   |