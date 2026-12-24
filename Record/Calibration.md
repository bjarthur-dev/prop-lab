# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  23 |       0.212 |    0.217 |           4.876 |      5 |  0.068 |   1.025 |    25.63 |    11.38 |
| DK unboosted |  13 |       0.385 |    0.154 |           5.007 |      2 | -1.867 |   0.399 |    40.54 |   -28.77 |
| Pick6        |  57 |       0.239 |    0.263 |          13.596 |     15 |  0.441 |   1.103 |    74    |    49.86 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   4 |       0.066 |    0     |           0.264 |      0 | -0.534 |   0     |     3.87 |    -3.87 |
| (0.1, 0.2] |  33 |       0.143 |    0.121 |           4.703 |      4 | -0.35  |   0.851 |    36.34 |     8.3  |
| (0.2, 0.3] |  40 |       0.272 |    0.275 |          10.894 |     11 |  0.038 |   1.01  |    59.27 |    39.75 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   4 |       0.467 |    0.5   |           1.869 |      2 |  0.132 |   1.07  |    11.2  |     0.57 |
| (0.5, 0.6] |   8 |       0.539 |    0.375 |           4.31  |      3 | -0.93  |   0.696 |    21.58 |   -13.62 |

## Action

- No kind is miscalibrated beyond luck yet (all |z| < 2).
