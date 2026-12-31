# Oddball and timing study

NBA main props, 2026-10-24 to 2026-12-29, 23,905 player props at first look, 124,242 DK quotes in all.

### Is the fair price right when few books match DK's line? (all sides)

| group                     |     n |   said |   hit |   dk_says | edge   | real   | range90   |   h1 |   h2 |
|:--------------------------|------:|-------:|------:|----------:|:-------|:-------|:----------|-----:|-----:|
| 6+ same line              | 17738 |     50 |    50 |        50 | -6.2%  | -6.3%  | -6 to -6  |   -6 |   -6 |
| 4-5 same line             | 16916 |     50 |    50 |        50 | -6.2%  | -6.3%  | -6 to -6  |   -6 |   -6 |
| 2-3 same line             |  9184 |     50 |    50 |        50 | -6.2%  | -6.3%  | -7 to -6  |   -6 |   -6 |
| nobody else has DK's line |  2952 |     50 |    50 |        50 | -6.5%  | -6.7%  | -7 to -6  |   -7 |   -6 |

### Best-priced sides (0%+), by how many books match

| group                     |   n |   said |   hit |   dk_says | edge   | real   | range90    |   h1 |   h2 |
|:--------------------------|----:|-------:|------:|----------:|:-------|:-------|:-----------|-----:|-----:|
| 6+ same line              | 246 |   48.8 |  48   |      45.3 | +1.1%  | -1.0%  | -14 to +12 |  +10 |   -9 |
| 4-5 same line             | 266 |   49.5 |  46.6 |      45.9 | +1.3%  | -4.6%  | -15 to +6  |  -13 |   +4 |
| 2-3 same line             | 131 |   48.9 |  40.5 |      45.4 | +1.3%  | -16.0% | -31 to -2  |  -22 |   -9 |
| nobody else has DK's line | 334 |   57.5 |  57.8 |      52.9 | +2.1%  | +2.5%  | -5 to +10  |   +4 |   +1 |

### Big gaps (3%+), by how many books match

| group                     |   n |   said |   hit |   dk_says | edge   | real   | range90    |   h1 |   h2 |
|:--------------------------|----:|-------:|------:|----------:|:-------|:-------|:-----------|-----:|-----:|
| 4-5 same line             |  31 |   47.7 |  41.9 |      43   | +4.1%  | -8.1%  | -44 to +33 |  -33 |  +12 |
| nobody else has DK's line |  80 |   57.8 |  47.5 |      51.7 | +5.1%  | -13.6% | -31 to +3  |   -4 |  -20 |

### DK's line is different from the others, betting the friendly side

| group                               |    n |   said |   hit |   dk_says | edge   | real   | range90   |   h1 |   h2 |
|:------------------------------------|-----:|-------:|------:|----------:|:-------|:-------|:----------|-----:|-----:|
| DK line half a point or more better |  681 |   54.4 |  50.8 |      53.9 | -5.2%  | -11.8% | -17 to -6 |  -10 |  -13 |
| 1 point or more better              | 2467 |   55.5 |  55.7 |      53.8 | -3.1%  | -2.8%  | -6 to +0  |   -2 |   -3 |

###   and the price is still fair or better

| group                   |   n |   said |   hit |   dk_says | edge   | real   | range90    |   h1 |   h2 |
|:------------------------|----:|-------:|------:|----------:|:-------|:-------|:-----------|-----:|-----:|
| half point+ better, 0%+ | 391 |   57.4 |  57.8 |      52.8 | +2.2%  | +2.7%  | -5 to +11  |   +5 |   +1 |
| half point+ better, 3%+ |  94 |   58.1 |  51.1 |      51.8 | +5.6%  | -7.4%  | -25 to +11 |   +7 |  -22 |

### When DK disagrees, who moves by tip-off?

| dk_off_by   |     n | start_gap   | end_gap   | dk_moved_to_others   | others_moved_to_dk   |
|:------------|------:|:------------|:----------|:---------------------|:---------------------|
| 0-2%        | 14672 | 0.8%        | 0.3%      | +0.7%                | -0.1%                |
| 2-4%        |  4502 | 2.8%        | 0.8%      | +1.9%                | +0.1%                |
| 4-7%        |  1257 | 5.0%        | 1.4%      | +3.2%                | +0.3%                |
| 7-50%       |   204 | 8.9%        | 2.5%      | +4.4%                | +2.0%                |

When DK is 3%+ off, the actual result is best explained by 0.09 x the others + 0.88 x DK (90% range for DK's share 0.25 to 1.60, n=2956).

### Near-fair sides by market and side

| group                         |    n |   said |   hit |   dk_says | edge   | real   | range90   |   h1 |   h2 |
|:------------------------------|-----:|-------:|------:|----------:|:-------|:-------|:----------|-----:|-----:|
| points over                   |  743 |   51.7 |  49.3 |      49.4 | -1.2%  | -5.9%  | -11 to -0 |   -8 |   -4 |
| points under                  | 1149 |   51.9 |  50.7 |      49.5 | -1.1%  | -3.6%  | -8 to +1  |   -1 |   -6 |
| rebounds over                 |  461 |   51.1 |  47.3 |      48.5 | -1.4%  | -9.9%  | -16 to -4 |  -13 |   -6 |
| rebounds under                |  838 |   52.5 |  53.2 |      49.9 | -1.4%  | -0.2%  | -5 to +5  |  -11 |  +10 |
| assists over                  |  526 |   50.8 |  53.2 |      48.1 | -1.2%  | +3.4%  | -4 to +11 |   +3 |   +4 |
| assists under                 |  526 |   51.9 |  51.3 |      49.2 | -1.2%  | -3.0%  | -9 to +3  |   +0 |   -7 |
| threes over                   |  529 |   47.7 |  49.7 |      45.2 | -1.0%  | +3.1%  | -4 to +12 |   -3 |   +9 |
| threes under                  |  553 |   50.6 |  51.7 |      48.1 | -1.4%  | +1.5%  | -4 to +8  |   +2 |   +1 |
| points_rebounds_assists over  |  238 |   52.4 |  50.4 |      49.8 | -1.5%  | -5.2%  | -15 to +5 |   -9 |   -3 |
| points_rebounds_assists under |  481 |   52.2 |  53   |      49.6 | -1.5%  | +0.1%  | -6 to +6  |   +3 |   -2 |

### Do player patterns repeat?

182 players with 25+ props in each half. How far each beat or missed his price in the first half vs the second: correlation +0.01. The 15 best 'unders' of the first half: +16.4 points then, +2.1 after.
Teams: correlation -0.31.

### Best slip on the board by hours to tip (before any boost)

v = what it looked worth, cv = valued at the last fair price

|                   |   pulls |   looked |   p25 |   p75 |   at_close |
|:------------------|--------:|---------:|------:|------:|-----------:|
| (1, 'under 1.5h') |     119 |     -0.9 |  -1.8 |  -0.1 |        1.3 |
| (1, '1.5-3h')     |      67 |     -0.7 |  -1.5 |  -0   |        1.7 |
| (1, '3-5h')       |      78 |     -0.8 |  -1.3 |  -0.3 |        1.2 |
| (1, '5-7h')       |      83 |     -0.6 |  -1.2 |   0.1 |        1.4 |
| (1, '7-10h')      |      31 |     -1.2 |  -1.6 |  -0.9 |       -0.2 |
| (1, '10-14h')     |      52 |     -1   |  -1.4 |  -0.4 |        1   |
| (3, 'under 1.5h') |     119 |     -4.6 |  -6.6 |  -2.7 |        1.2 |
| (3, '1.5-3h')     |      67 |     -3.9 |  -5.7 |  -2   |        2.3 |
| (3, '3-5h')       |      78 |     -3.9 |  -5.4 |  -2.4 |        1   |
| (3, '5-7h')       |      83 |     -3.4 |  -4.8 |  -2.2 |        2.4 |
| (3, '7-10h')      |      31 |     -5   |  -6   |  -3.9 |       -0.5 |
| (3, '10-14h')     |      52 |     -5   |  -6.5 |  -3.3 |       -1.9 |

### Place now or wait? (all pairs of pulls on the same day, valued at the last fair price)

|              |   n |   now |   now_true |   later_true |   wait_wins |
|:-------------|----:|------:|-----------:|-------------:|------------:|
| (1, 'weak')  |  95 |  -2.1 |       -0.6 |          1.6 |        70.5 |
| (1, 'ok')    |  95 |  -1.1 |        0.2 |          2.8 |        70.5 |
| (1, 'good')  |  95 |  -0.5 |        2   |          3.5 |        61.1 |
| (1, 'great') |  95 |   0.5 |        3.3 |          3.7 |        45.3 |
| (3, 'weak')  |  95 |  -7.3 |       -3   |          1.7 |        74.7 |
| (3, 'ok')    |  95 |  -4.9 |       -0.8 |          3.7 |        69.5 |
| (3, 'good')  |  95 |  -3.1 |        2.6 |          6.2 |        67.4 |
| (3, 'great') |  95 |  -1.1 |        5.6 |          6.2 |        53.7 |

|                                      |   n |   now |   now_true |   later_true |   wait_wins |
|:-------------------------------------|----:|------:|-----------:|-------------:|------------:|
| (1, Interval(1, 3, closed='right'))  |  75 |  -0.7 |        1.6 |          2.6 |        53.3 |
| (1, Interval(3, 6, closed='right'))  | 137 |  -0.7 |        1.1 |          2.6 |        61.3 |
| (1, Interval(6, 9, closed='right'))  |  45 |  -0.7 |        1.1 |          2.8 |        62.2 |
| (1, Interval(9, 14, closed='right')) |  61 |  -1.1 |        0.8 |          4   |        73.8 |
| (3, Interval(1, 3, closed='right'))  |  75 |  -3.8 |        2.1 |          4   |        54.7 |
| (3, Interval(3, 6, closed='right'))  | 137 |  -3.7 |        1.2 |          4.4 |        68.6 |
| (3, Interval(6, 9, closed='right'))  |  45 |  -4   |        2.4 |          4.6 |        62.2 |
| (3, Interval(9, 14, closed='right')) |  61 |  -5.1 |       -1.9 |          6.4 |        82   |

### If you wait on a near-fair DK leg

205 legs. The line itself changed on 14%. When it didn't, DK's price got worse 90% of the time, better 6%. Average change -6.0% of value.

## Wait or place now: rules played out over 62 days with 2+ pulls

### Best 1-leg slip

| rule                                          | looked   | true_value   |   se |   hours_before | top6_real   |
|:----------------------------------------------|:---------|:-------------|-----:|---------------:|:------------|
| always the first pull                         | -0.8%    | +0.9%        |  0.4 |            9.5 | -5%         |
| always the last pull                          | -0.8%    | -3.1%        |  0.2 |            1   | +1%         |
| first pull worth -2.0% or more, else the last | -0.6%    | +1.0%        |  0.4 |            9.1 | -6%         |
| first pull worth -1.0% or more, else the last | -0.3%    | +1.2%        |  0.4 |            7.8 | -2%         |
| first pull worth -0.5% or more, else the last | -0.1%    | +0.3%        |  0.5 |            6.2 | -8%         |
| first pull worth +0.0% or more, else the last | -0.1%    | -0.7%        |  0.5 |            4.3 | +4%         |
| first pull worth +0.5% or more, else the last | -0.2%    | -1.7%        |  0.4 |            2.9 | +2%         |
| first pull worth +1.0% or more, else the last | -0.4%    | -2.1%        |  0.4 |            1.9 | +2%         |
| perfect hindsight (not possible)              | -0.4%    | +2.9%        |  0.4 |            6.7 | +1%         |

### Best 3-leg slip

| rule                                          | looked   | true_value   |   se |   hours_before | top6_real   |
|:----------------------------------------------|:---------|:-------------|-----:|---------------:|:------------|
| always the first pull                         | -4.1%    | -0.9%        |  0.9 |            9.5 | -5%         |
| always the last pull                          | -4.2%    | -10.5%       |  0.4 |            1   | +1%         |
| first pull worth -6.0% or more, else the last | -3.4%    | -0.6%        |  0.9 |            8.6 | -6%         |
| first pull worth -4.5% or more, else the last | -3.0%    | -0.8%        |  0.9 |            7.3 | -4%         |
| first pull worth -3.0% or more, else the last | -2.6%    | -2.8%        |  0.9 |            5.5 | -1%         |
| first pull worth -2.0% or more, else the last | -3.1%    | -5.6%        |  1   |            3.7 | +8%         |
| first pull worth -1.0% or more, else the last | -3.3%    | -7.8%        |  0.9 |            2.6 | +0%         |
| first pull worth +0.0% or more, else the last | -3.5%    | -8.4%        |  0.9 |            2   | +0%         |
| perfect hindsight (not possible)              | -3.2%    | +2.6%        |  0.8 |            6.8 | -2%         |

### What happens to one good leg if you wait 1.5+ hours

| leg_worth   |   n | line_changed   | price_worse   | price_better   | value_lost   |
|:------------|----:|:---------------|:--------------|:---------------|:-------------|
| -2 to -1%   | 490 | 11%            | 80%           | 12%            | -3.9%        |
| -1 to +0%   | 129 | 9%             | 88%           | 7%             | -5.6%        |
| +0 to +1%   |  24 | 8%             | 91%           | 9%             | -5.7%        |
| +1 to +50%  |   9 | 11%            | 88%           | 0%             | -5.9%        |
