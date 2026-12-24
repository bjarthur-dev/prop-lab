# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  22 |       0.215 |    0.227 |           4.738 |      5 |  0.146 |   1.055 |    24.62 |    12.39 |
| DK unboosted |  13 |       0.385 |    0.154 |           5.007 |      2 | -1.867 |   0.399 |    40.54 |   -28.77 |
| Pick6        |  47 |       0.231 |    0.191 |          10.878 |      9 | -0.658 |   0.827 |    64    |    23.86 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   4 |       0.066 |    0     |           0.264 |      0 | -0.534 |   0     |     3.87 |    -3.87 |
| (0.1, 0.2] |  32 |       0.143 |    0.125 |           4.565 |      4 | -0.286 |   0.876 |    35.33 |     9.31 |
| (0.2, 0.3] |  30 |       0.273 |    0.167 |           8.176 |      5 | -1.304 |   0.612 |    49.27 |    13.75 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   4 |       0.467 |    0.5   |           1.869 |      2 |  0.132 |   1.07  |    11.2  |     0.57 |
| (0.5, 0.6] |   8 |       0.539 |    0.375 |           4.31  |      3 | -0.93  |   0.696 |    21.58 |   -13.62 |

## Action

- No kind is miscalibrated beyond luck yet (all |z| < 2).
