# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  31 |       0.21  |    0.258 |           6.514 |      8 |  0.707 |   1.228 |    53.29 |    24.06 |
| DK unboosted |  13 |       0.385 |    0.154 |           5.007 |      2 | -1.867 |   0.399 |    40.54 |   -28.77 |
| Pick6        |  75 |       0.223 |    0.333 |          16.723 |     25 |  2.325 |   1.495 |    94    |    70.34 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   6 |       0.068 |    0     |           0.407 |      0 | -0.663 |   0     |     5.63 |    -5.63 |
| (0.1, 0.2] |  53 |       0.146 |    0.283 |           7.758 |     15 |  2.819 |   1.934 |    60.24 |    74.94 |
| (0.2, 0.3] |  42 |       0.273 |    0.286 |          11.479 |     12 |  0.181 |   1.045 |    61.27 |     3.83 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   5 |       0.467 |    0.4   |           2.337 |      2 | -0.303 |   0.856 |    21.2  |    -9.43 |
| (0.5, 0.6] |   9 |       0.536 |    0.444 |           4.824 |      4 | -0.552 |   0.829 |    31.58 |     0.58 |

## By kind, counting each night once

net = wins above (+) or below (-) what we predicted.

| kind         |   net |   days |   z_by_day |
|:-------------|------:|-------:|-----------:|
| DK boosted   |  1.49 |     17 |       0.86 |
| DK unboosted | -3.01 |      9 |      -1.97 |
| Pick6        |  8.28 |     12 |       0.86 |

## Action

- No kind is off by more than luck when each night counts once. Keep the model as is.
