# Calibration (settled real-money bets)

Built by `engine/calibration.py` after each results run. |z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.

## By kind

| kind         |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-------------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| DK boosted   |  35 |       0.213 |    0.229 |           7.451 |      8 |  0.245 |   1.074 |    66.24 |    11.11 |
| DK unboosted |  15 |       0.397 |    0.133 |           5.955 |      2 | -2.251 |   0.336 |    55.54 |   -43.77 |
| Pick6        |  77 |       0.223 |    0.338 |          17.145 |     26 |  2.455 |   1.516 |    96    |    74.34 |

## By predicted probability

| bin        |   n |   predicted |   actual |   expected_wins |   wins |      z |   ratio |   staked |   profit |
|:-----------|----:|------------:|---------:|----------------:|-------:|-------:|--------:|---------:|---------:|
| (0.0, 0.1] |   6 |       0.068 |    0     |           0.407 |      0 | -0.663 |   0     |     5.63 |    -5.63 |
| (0.1, 0.2] |  56 |       0.146 |    0.268 |           8.194 |     15 |  2.578 |   1.831 |    68.76 |    66.42 |
| (0.2, 0.3] |  44 |       0.27  |    0.295 |          11.901 |     13 |  0.374 |   1.092 |    63.27 |     7.83 |
| (0.3, 0.4] |   4 |       0.36  |    0.5   |           1.439 |      2 |  0.586 |   1.39  |     7.91 |     1.34 |
| (0.4, 0.5] |   6 |       0.46  |    0.333 |           2.757 |      2 | -0.621 |   0.725 |    31.2  |   -19.43 |
| (0.5, 0.6] |  11 |       0.532 |    0.364 |           5.853 |      4 | -1.121 |   0.683 |    41.01 |    -8.85 |

## By kind, counting each night once

net = wins above (+) or below (-) what we predicted.

| kind         |   net |   days |   z_by_day |
|:-------------|------:|-------:|-----------:|
| DK boosted   |  0.55 |     20 |       0.29 |
| DK unboosted | -3.96 |     11 |      -2.37 |
| Pick6        |  8.86 |     13 |       0.92 |

## Action

- **DK unboosted**: running below our stated chances (z -2.4). Cut this kind to 1/4 Kelly until it recovers.
