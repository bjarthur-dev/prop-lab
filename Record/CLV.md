# Closing-line value

Ticket CLV = product of closing no-vig leg probabilities / product at bet time - 1. Positive = the market moved toward us. Built by `engine/clv_tickets.py`.

Graded tickets: 51 of 72 with parseable legs.

|                           |   n |   mean_clv |   beat_close |   median_mins_before_tip |
|:--------------------------|----:|-----------:|-------------:|-------------------------:|
| ('DK multi-leg', 'bet')   |   6 |      -4.66 |         0.17 |                     51   |
| ('DK multi-leg', 'paper') |   7 |      -1.09 |         0    |                     81   |
| ('DK single', 'bet')      |   4 |      -0.84 |         0.25 |                     93.5 |
| ('DK single', 'paper')    |  25 |      -0.25 |         0.16 |                    111   |
| ('Pick6', 'bet')          |   7 |       2.98 |         0.71 |                     20   |
| ('Pick6', 'paper')        |   2 |       0.14 |         0.5  |                    101.5 |

## Last 20

|   id | date       | type                             |   legs |   p_bet |   p_close |   clv_pct |   min_mins_before_tip |
|-----:|:-----------|:---------------------------------|-------:|--------:|----------:|----------:|----------------------:|
|  889 | 2026-12-20 | single (boost only)              |      1 |  0.563  |    0.5514 |     -2.07 |                    59 |
|  891 | 2026-12-20 | parlay leg                       |      1 |  0.6246 |    0.6246 |      0    |                   196 |
|  892 | 2026-12-20 | parlay leg                       |      1 |  0.5847 |    0.5847 |      0    |                   196 |
|  894 | 2026-12-20 | SGPx boosted 25%                 |      3 |  0.1127 |    0.112  |     -0.57 |                    10 |
|  896 | 2026-12-20 | parlay leg                       |      1 |  0.5641 |    0.5806 |      2.93 |                    70 |
|  898 | 2026-12-21 | SGPx boosted 25% (+667)          |      3 |  0.1524 |    0.1421 |     -6.81 |                    51 |
|  902 | 2026-12-21 | parlay leg                       |      1 |  0.6005 |    0.6005 |      0    |                   111 |
|  903 | 2026-12-21 | parlay leg                       |      1 |  0.6282 |    0.628  |     -0.04 |                   142 |
|  905 | 2026-12-21 | parlay leg                       |      1 |  0.5902 |    0.5902 |      0    |                    81 |
|  906 | 2026-12-21 | parlay (boost >= 25% only)       |      3 |  0.2227 |    0.2226 |     -0.04 |                    81 |
|  900 | 2026-12-21 | pick6 4-pick mock                |      4 |  0.0735 |    0.0735 |     -0.07 |                   112 |
|  911 | 2026-12-22 | SGPx boosted 50% (+1063)         |      3 |  0.1302 |    0.109  |    -16.26 |                    51 |
|  912 | 2026-12-22 | single (King of the Court token) |      1 |  0.5532 |    0.5568 |      0.65 |                   261 |
|  913 | 2026-12-22 | parlay leg                       |      1 |  0.5835 |    0.5835 |      0    |                   111 |
|  914 | 2026-12-22 | parlay leg                       |      1 |  0.563  |    0.563  |      0    |                   111 |
|  915 | 2026-12-22 | SGP (boost >= 25% only)          |      2 |  0.3285 |    0.3285 |      0    |                   111 |
|  920 | 2026-12-23 | parlay leg                       |      1 |  0.615  |    0.615  |      0    |                    51 |
|  921 | 2026-12-23 | parlay leg                       |      1 |  0.5655 |    0.5655 |      0    |                   171 |
|  922 | 2026-12-23 | parlay leg                       |      1 |  0.5628 |    0.5628 |      0    |                   231 |
|  923 | 2026-12-23 | parlay (boost >= 25% only)       |      3 |  0.1957 |    0.1957 |      0    |                    51 |
