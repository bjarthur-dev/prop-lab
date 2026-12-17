# NBA context residuals (market miss = over hit − books' over price, pts)
14947 lines; split 2026-11-18. spread = player's team spread (− = favored). ✅ = n ≥ 100, both halves same sign, both |gap| ≥ 2.

## player_assists (n=2733)
| feature | bucket | n | H1 | H2 | |
|---|---|---|---|---|---|
| total | (0, 220] | 627 | -5.8 | +0.0 |  |
| total | (220, 232] | 1561 | -0.6 | +1.7 |  |
| total | (232, 260] | 545 | -2.2 | +0.8 |  |
| home | (-0.5, 0.5] | 2733 | -1.8 | +1.1 |  |
| b2b | (-0.5, 0.5] | 2390 | -2.2 | +0.9 |  |
| b2b | (0.5, 1.5] | 343 | +0.4 | +2.6 |  |
| form_gap | (-5.0, -0.15] | 520 | -1.6 | +0.3 |  |
| form_gap | (-0.15, -0.05] | 319 | -1.5 | +6.1 |  |
| form_gap | (-0.05, 0.05] | 342 | -4.4 | -2.4 | ✅ |
| form_gap | (0.05, 0.15] | 334 | -1.3 | -0.7 |  |
| form_gap | (0.15, 5.0] | 801 | +1.7 | +1.6 |  |
| min_trend | (-3, 3] | 1698 | -0.4 | +2.1 |  |
| min_trend | (3, 40] | 159 | +32.5 | -7.8 |  |

## player_points (n=3923)
| feature | bucket | n | H1 | H2 | |
|---|---|---|---|---|---|
| total | (0, 220] | 877 | -5.7 | +1.5 |  |
| total | (220, 232] | 2244 | -4.2 | -2.1 | ✅ |
| total | (232, 260] | 802 | -3.1 | -4.3 | ✅ |
| home | (-0.5, 0.5] | 3923 | -4.1 | -1.3 |  |
| b2b | (-0.5, 0.5] | 3383 | -4.5 | -1.4 |  |
| b2b | (0.5, 1.5] | 540 | -2.5 | -0.6 |  |
| form_gap | (-5.0, -0.15] | 653 | -3.7 | -6.6 | ✅ |
| form_gap | (-0.15, -0.05] | 534 | -0.5 | +2.4 |  |
| form_gap | (-0.05, 0.05] | 670 | -3.7 | +1.0 |  |
| form_gap | (0.05, 0.15] | 543 | -2.8 | -1.1 |  |
| form_gap | (0.15, 5.0] | 872 | -10.7 | -2.4 | ✅ |
| min_trend | (-40, -3] | 79 | +17.1 | +1.8 |  |
| min_trend | (-3, 3] | 2436 | -2.2 | -1.7 |  |
| min_trend | (3, 40] | 251 | +0.4 | -0.6 |  |

## player_points_rebounds_assists (n=2145)
| feature | bucket | n | H1 | H2 | |
|---|---|---|---|---|---|
| total | (0, 220] | 544 | -3.7 | +2.1 |  |
| total | (220, 232] | 1289 | -3.6 | -1.4 |  |
| total | (232, 260] | 312 | +2.9 | -4.9 |  |
| home | (-0.5, 0.5] | 2145 | -2.6 | -0.8 |  |
| b2b | (-0.5, 0.5] | 1896 | -2.5 | -0.3 |  |
| b2b | (0.5, 1.5] | 249 | -3.2 | -5.7 | ✅ |
| form_gap | (-5.0, -0.15] | 268 | +0.5 | -1.1 |  |
| form_gap | (-0.15, -0.05] | 446 | -2.0 | +1.5 |  |
| form_gap | (-0.05, 0.05] | 677 | -1.1 | -5.0 |  |
| form_gap | (0.05, 0.15] | 414 | -6.2 | +3.0 |  |
| form_gap | (0.15, 5.0] | 323 | -5.0 | -0.1 |  |
| min_trend | (-3, 3] | 1752 | -2.3 | -1.0 |  |
| min_trend | (3, 40] | 157 | +7.5 | -2.9 |  |

## player_rebounds (n=3457)
| feature | bucket | n | H1 | H2 | |
|---|---|---|---|---|---|
| total | (0, 220] | 780 | -4.8 | -3.0 | ✅ |
| total | (220, 232] | 1959 | -2.3 | -0.2 |  |
| total | (232, 260] | 718 | -1.0 | +0.6 |  |
| home | (-0.5, 0.5] | 3457 | -2.3 | -1.0 |  |
| b2b | (-0.5, 0.5] | 2996 | -2.1 | -0.6 |  |
| b2b | (0.5, 1.5] | 461 | -3.4 | -4.5 | ✅ |
| form_gap | (-5.0, -0.15] | 699 | -1.5 | -3.6 |  |
| form_gap | (-0.15, -0.05] | 459 | -5.4 | +2.0 |  |
| form_gap | (-0.05, 0.05] | 499 | -0.8 | -3.2 |  |
| form_gap | (0.05, 0.15] | 475 | -5.8 | -1.5 |  |
| form_gap | (0.15, 5.0] | 775 | -5.0 | +1.0 |  |
| min_trend | (-40, -3] | 66 | -10.6 | +7.8 |  |
| min_trend | (-3, 3] | 2089 | -3.5 | -1.5 |  |
| min_trend | (3, 40] | 213 | +8.3 | +0.9 |  |

## player_threes (n=2689)
| feature | bucket | n | H1 | H2 | |
|---|---|---|---|---|---|
| total | (0, 220] | 621 | -0.1 | -1.9 |  |
| total | (220, 232] | 1519 | +1.3 | +0.7 |  |
| total | (232, 260] | 549 | +0.2 | +0.6 |  |
| home | (-0.5, 0.5] | 2689 | +0.8 | -0.1 |  |
| b2b | (-0.5, 0.5] | 2317 | +1.1 | -0.8 |  |
| b2b | (0.5, 1.5] | 372 | -0.8 | +5.4 |  |
| form_gap | (-5.0, -0.15] | 639 | -0.5 | -1.3 |  |
| form_gap | (-0.15, -0.05] | 207 | +10.3 | +4.4 | ✅ |
| form_gap | (-0.05, 0.05] | 143 | -3.1 | -0.0 |  |
| form_gap | (0.05, 0.15] | 280 | +8.1 | -2.5 |  |
| form_gap | (0.15, 5.0] | 989 | +1.3 | -0.0 |  |
| min_trend | (-40, -3] | 52 | +12.4 | -12.0 |  |
| min_trend | (-3, 3] | 1709 | +3.2 | -0.1 |  |
| min_trend | (3, 40] | 165 | +17.8 | -1.1 |  |

## Strict check (2026-12-17): context EXTRA beyond each market's base lean
65 cells with n ≥ 100 tested. None has |z| ≥ 2.5 with both halves agreeing (≈0.8 expected by chance). The ✅ rows above are mostly the base under-lean showing up inside each bucket, not extra context.
Verdict: spread, total, home/away, back-to-back, form vs line and minutes trend add NO reliable NBA edge beyond rule 4 yet. Re-test as data grows.
