# NFL context residuals (market miss = over hit − books' over price, in pts)
6872 lines with game context; split 2026-11-22. Keep a pattern only if both halves agree and the cell has n ≥ 60.

## rush_att (n=396)
| feature | bucket | n | H1 | H2 | both agree |
|---|---|---|---|---|---|
| team_fav | (-30.0, -3.5] | 130 | -10.0 | -4.1 | ✅ |
| team_fav | (-3.5, 3.5] | 148 | -2.4 | -12.1 |  |
| team_fav | (3.5, 30.0] | 118 | -5.7 | -3.4 | ✅ |
| total | (0, 42] | 163 | +7.5 | -13.4 |  |
| total | (42, 47] | 125 | -12.4 | -3.8 | ✅ |
| total | (47, 80] | 108 | -12.7 | +3.3 |  |
| form_gap | (-5.0, -0.15] | 104 | +18.0 | -0.8 |  |
| form_gap | (-0.15, 0.15] | 184 | -13.5 | -10.5 | ✅ |
| form_gap | (0.15, 50.0] | 94 | -13.9 | -5.5 | ✅ |
| is_home | (-0.5, 0.5] | 193 | -1.7 | -15.5 |  |
| is_home | (0.5, 1.5] | 203 | -10.6 | +0.3 |  |
| dome | (-0.5, 0.5] | 295 | -7.8 | -9.3 | ✅ |
| dome | (0.5, 1.5] | 101 | -2.0 | +1.0 |  |

## rush_yds (n=1529)
| feature | bucket | n | H1 | H2 | both agree |
|---|---|---|---|---|---|
| team_fav | (-30.0, -3.5] | 523 | -8.2 | -7.9 | ✅ |
| team_fav | (-3.5, 3.5] | 582 | +1.4 | +3.9 |  |
| team_fav | (3.5, 30.0] | 424 | -2.7 | -0.9 |  |
| total | (0, 42] | 567 | -2.2 | -6.9 |  |
| total | (42, 47] | 539 | -0.3 | +3.9 |  |
| total | (47, 80] | 423 | -7.7 | +2.8 |  |
| form_gap | (-5.0, -0.15] | 329 | -0.5 | +7.1 |  |
| form_gap | (-0.15, 0.15] | 447 | -0.2 | -9.2 |  |
| form_gap | (0.15, 50.0] | 624 | -2.7 | +2.8 |  |
| is_home | (-0.5, 0.5] | 746 | -1.9 | -13.5 |  |
| is_home | (0.5, 1.5] | 783 | -4.3 | +10.2 |  |
| dome | (-0.5, 0.5] | 1101 | -4.1 | -3.1 | ✅ |
| dome | (0.5, 1.5] | 428 | -0.9 | +4.9 |  |

## rec (n=1394)
| feature | bucket | n | H1 | H2 | both agree |
|---|---|---|---|---|---|
| team_fav | (-30.0, -3.5] | 469 | +0.3 | -0.3 |  |
| team_fav | (-3.5, 3.5] | 513 | +3.1 | +5.1 | ✅ |
| team_fav | (3.5, 30.0] | 412 | +3.0 | +7.1 |  |
| total | (0, 42] | 496 | +2.6 | +2.6 |  |
| total | (42, 47] | 488 | +2.9 | +5.3 |  |
| total | (47, 80] | 410 | +0.7 | +4.0 |  |
| form_gap | (-5.0, -0.15] | 318 | +3.3 | +8.4 | ✅ |
| form_gap | (-0.15, 0.15] | 455 | -5.2 | +0.1 |  |
| form_gap | (0.15, 50.0] | 571 | +9.6 | +6.1 | ✅ |
| is_home | (-0.5, 0.5] | 715 | -0.1 | +7.9 |  |
| is_home | (0.5, 1.5] | 679 | +4.4 | -0.4 |  |
| dome | (-0.5, 0.5] | 1014 | +4.1 | +4.7 | ✅ |
| dome | (0.5, 1.5] | 380 | -3.3 | +1.8 |  |

## rec_yds (n=3198)
| feature | bucket | n | H1 | H2 | both agree |
|---|---|---|---|---|---|
| team_fav | (-30.0, -3.5] | 1050 | -2.6 | +7.8 |  |
| team_fav | (-3.5, 3.5] | 1225 | -0.6 | +3.1 |  |
| team_fav | (3.5, 30.0] | 923 | +4.0 | +9.4 | ✅ |
| total | (0, 42] | 1108 | +1.6 | +9.7 |  |
| total | (42, 47] | 1174 | -0.2 | +4.0 |  |
| total | (47, 80] | 916 | -1.0 | +4.1 |  |
| form_gap | (-5.0, -0.15] | 597 | +5.2 | +10.2 | ✅ |
| form_gap | (-0.15, 0.15] | 724 | -11.7 | +8.0 |  |
| form_gap | (0.15, 50.0] | 1771 | +4.3 | +6.2 | ✅ |
| is_home | (-0.5, 0.5] | 1649 | -2.4 | +7.9 |  |
| is_home | (0.5, 1.5] | 1549 | +2.7 | +4.8 |  |
| dome | (-0.5, 0.5] | 2272 | +1.5 | +7.3 |  |
| dome | (0.5, 1.5] | 926 | -3.1 | +3.9 |  |

## pass_yds (n=291)
| feature | bucket | n | H1 | H2 | both agree |
|---|---|---|---|---|---|
| team_fav | (-30.0, -3.5] | 97 | -9.8 | -3.1 | ✅ |
| team_fav | (-3.5, 3.5] | 106 | +12.2 | +19.9 | ✅ |
| team_fav | (3.5, 30.0] | 88 | +11.4 | -11.3 |  |
| total | (0, 42] | 96 | +20.6 | -7.5 |  |
| total | (42, 47] | 106 | -7.7 | -0.1 |  |
| total | (47, 80] | 89 | +4.2 | +23.3 | ✅ |
| form_gap | (-5.0, -0.15] | 54 | +0.0 | +13.4 |  |
| form_gap | (-0.15, 0.15] | 176 | +8.3 | +9.5 | ✅ |
| form_gap | (0.15, 50.0] | 46 | +8.7 | -11.8 |  |
| is_home | (-0.5, 0.5] | 134 | +4.7 | +8.5 | ✅ |
| is_home | (0.5, 1.5] | 157 | +4.1 | +0.0 |  |
| dome | (-0.5, 0.5] | 220 | +6.1 | +0.2 |  |
| dome | (0.5, 1.5] | 71 | -1.0 | +16.5 |  |

## Caveats (2026-12-17)
- Only lines whose player shows up in play-by-play that day are included, so zero-touch games are missing. That biases these numbers TOWARD overs. Under findings (rush) are therefore conservative; the positive receiving residuals are inflated by this and are NOT treated as edges.
- Spread/total come from nflverse `spread_line`/`total_line` (closing market), a slight look-ahead vs. bet time.

## Adopted
- Underdog RB (team +3.5 or more): rush yards under +0.04, rush attempts under +0.04 on top of rule 4 (both halves −8/−8 and −10/−4).
- Underdog QB (team +3.5 or more): pass yards over lean removed (both halves −9.8/−3.1, n=97 — small).

## Round 2 (2026-12-17): opponent defense, usage-share trend, wind — extra beyond base miss
25 cells; expected |z|≥2.5 by chance ≈ 0.3.

| stat     | feat        | bucket        |    n |   extra |     z |    H1 |    H2 | pass   |
|:---------|:------------|:--------------|-----:|--------:|------:|------:|------:|:-------|
| pass_yds | opp_def     | (-0.15, 0.15] |  178 |     3.6 |  0.95 |   3.2 |   4.2 | False  |
| rec      | opp_def     | (-1.0, -0.15] |  227 |    -3.1 | -0.96 |  -2.6 |  -3.7 | False  |
| rec      | opp_def     | (-0.15, 0.15] |  899 |     0.9 |  0.55 |  -0.5 |   2.3 | False  |
| rec      | opp_def     | (0.15, 3.0]   |  268 |    -0.4 | -0.12 |  -0.4 |  -0.2 | False  |
| rec      | share_trend | (-1.0, -0.05] |  228 |     3.2 |  0.98 |   0.7 |   5.9 | False  |
| rec      | share_trend | (-0.05, 0.05] |  800 |     1.5 |  0.83 |   1.1 |   1.9 | False  |
| rec      | share_trend | (0.05, 1.0]   |  243 |    -4.5 | -1.43 |  -6.1 |  -2.6 | False  |
| rec_yds  | opp_def     | (-1.0, -0.15] |  575 |    -1.4 | -0.66 |  -3.3 |   2.8 | False  |
| rec_yds  | opp_def     | (-0.15, 0.15] | 2065 |     2.1 |  1.87 |   0.7 |   3.6 | False  |
| rec_yds  | opp_def     | (0.15, 3.0]   |  558 |    -6.2 | -2.93 | -11.4 |   5.4 | False  |
| rec_yds  | share_trend | (-1.0, -0.05] |  558 |     8.9 |  4.22 |   5.6 |  13.3 | True   |
| rec_yds  | share_trend | (-0.05, 0.05] | 1807 |    -0.4 | -0.32 |  -2.8 |   3   | False  |
| rec_yds  | share_trend | (0.05, 1.0]   |  560 |    -5.3 | -2.5  |  -9.6 |   0.5 | False  |
| rush_att | opp_def     | (-1.0, -0.15] |   70 |     7   |  1.17 |  -9   |  18.2 | False  |
| rush_att | opp_def     | (-0.15, 0.15] |  249 |    -0.3 | -0.09 |   3   |  -3.6 | False  |
| rush_att | opp_def     | (0.15, 3.0]   |   77 |    -5.4 | -0.96 |  -0.4 |  -9.3 | False  |
| rush_att | share_trend | (-1.0, -0.05] |  124 |    -0.6 | -0.13 |   4.5 |  -6.6 | False  |
| rush_att | share_trend | (-0.05, 0.05] |  113 |     2   |  0.43 |  -3.5 |   6.9 | False  |
| rush_att | share_trend | (0.05, 1.0]   |  124 |     0.5 |  0.11 |   2.8 |  -1.1 | False  |
| rush_yds | opp_def     | (-1.0, -0.15] |  406 |     1.7 |  0.68 |  -4.6 |  10.9 | False  |
| rush_yds | opp_def     | (-0.15, 0.15] |  717 |     1.2 |  0.64 |  -1.2 |   4.3 | False  |
| rush_yds | opp_def     | (0.15, 3.0]   |  406 |    -3.8 | -1.53 |   3.3 | -17.4 | False  |
| rush_yds | share_trend | (-1.0, -0.05] |  404 |    -3.3 | -1.34 |  -1.7 |  -5.8 | False  |
| rush_yds | share_trend | (-0.05, 0.05] |  463 |    -0.9 | -0.39 |  -7.3 |   7.7 | False  |
| rush_yds | share_trend | (0.05, 1.0]   |  441 |     7   |  2.93 |  10   |   2.6 | True   |