# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  34 |       0.215 |    0.235 |           7.323 |      8 |  0.305 |   1.092 |    63.74 |    13.61 |
| DK unboosted |  14 |       0.395 |    0.143 |           5.535 |      2 | -2.096 |   0.361 |    45.54 |   -33.77 |
| Pick6        |  75 |       0.223 |    0.333 |          16.723 |     25 |  2.325 |   1.495 |    94    |    70.34 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   6 |       0.068 |    0     |           0.407 |      0 | -0.663 |   0     |     5.63 |    -5.63 |
| (0.1, 0.2] |  55 |       0.147 |    0.273 |           8.066 |     15 |  2.647 |   1.86  |    66.26 |    68.92 |
| (0.2, 0.3] |  42 |       0.273 |    0.286 |          11.479 |     12 |  0.181 |   1.045 |    61.27 |     3.83 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   5 |       0.467 |    0.4   |           2.337 |      2 | -0.303 |   0.856 |    21.2  |    -9.43 |
| (0.5, 0.6] |  11 |       0.532 |    0.364 |           5.853 |      4 | -1.121 |   0.683 |    41.01 |    -8.85 |

## By kind, counting each night once

net = wins above (+) or below (-) what we predicted.

| kind         |   net |   days |   z_by_day |
|:-------------|------:|-------:|-----------:|
| DK boosted   |  0.68 |     19 |       0.36 |
| DK unboosted | -3.54 |     10 |      -2.19 |
| Pick6        |  8.28 |     12 |       0.86 |

## Action

- **DK unboosted**: running below our stated chances (z -2.2). Cut this kind to 1/4 Kelly until it recovers.
