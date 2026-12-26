# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  27 |       0.226 |    0.259 |           6.096 |      7 |  0.45  |   1.148 |    48.43 |    24.01 |
| DK unboosted |  13 |       0.385 |    0.154 |           5.007 |      2 | -1.867 |   0.399 |    40.54 |   -28.77 |
| Pick6        |  60 |       0.236 |    0.233 |          14.161 |     14 | -0.049 |   0.989 |    77    |    40.86 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   4 |       0.066 |    0     |           0.264 |      0 | -0.534 |   0     |     3.87 |    -3.87 |
| (0.1, 0.2] |  38 |       0.145 |    0.132 |           5.506 |      5 | -0.234 |   0.908 |    42.14 |    13.73 |
| (0.2, 0.3] |  40 |       0.272 |    0.25  |          10.894 |     10 | -0.318 |   0.918 |    59.27 |    33.75 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   5 |       0.467 |    0.4   |           2.337 |      2 | -0.303 |   0.856 |    21.2  |    -9.43 |
| (0.5, 0.6] |   9 |       0.536 |    0.444 |           4.824 |      4 | -0.552 |   0.829 |    31.58 |     0.58 |

## Action

- No kind is miscalibrated beyond luck yet (all |z| < 2).
