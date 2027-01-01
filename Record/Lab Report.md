---
description: Every idea for better chances, how it does on days it never saw, and which ones are switched on. Rebuilt daily.
---
# Lab report

`python engine/lab.py`, 2027-01-01T05:43. Gain is log loss x1000 against what the app uses now. An idea needs its whole 99.5% range above zero, then 10 more winning days, before it goes live. It is switched off by itself if it does worse once live.

## NBA props: 22,789 checks, 2026-10-24 to 2026-12-30

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Everything together | +0.22 | -0.16 to +0.63 | +0.33 | testing |
| Longshots, low lines and our projection | +0.18 | -0.07 to +0.44 | +0.14 | testing |
| Our projection plus the scale | +0.16 | -0.07 to +0.40 | +0.17 | testing |
| Missing teammates | +0.09 | -0.12 to +0.26 | +0.02 | testing |
| Add our projection | +0.09 | -0.10 to +0.29 | +0.14 | testing |
| Longshots and lines of 1.5 or less | +0.08 | -0.08 to +0.24 | -0.01 | testing |
| Straighten the scale | +0.07 | -0.10 to +0.23 | +0.06 | testing |
| Our projection, trusted by stat | +0.02 | -0.07 to +0.12 | +0.04 | testing |
| Opponent and expected score | +0.00 | -0.00 to +0.00 | +0.00 | testing |

## NFL props: 3,645 checks, 2026-10-25 to 2026-12-28

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Longshots and lines of 1.5 or less | +0.01 | -0.06 to +0.12 | +0.04 | testing |
| Opponent and expected score | -0.01 | -0.06 to +0.02 | -0.01 | testing |
| Missing teammates | -0.03 | -0.10 to +0.04 | -0.03 | testing |
| Our projection, trusted by stat | -0.07 | -0.79 to +0.39 | -0.53 | testing |
| Longshots, low lines and our projection | -0.09 | -1.03 to +0.57 | -0.69 | testing |
| Add our projection | -0.10 | -1.07 to +0.56 | -0.73 | testing |
| Straighten the scale | -0.70 | -1.90 to +0.70 | -0.72 | testing |
| Our projection plus the scale | -0.77 | -2.33 to +0.62 | -1.35 | testing |
| Everything together | -0.93 | -2.56 to +0.53 | -1.46 | testing |

## NHL props: 4,044 checks, 2026-11-07 to 2026-12-20

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Add our projection | +0.00 | -0.01 to +0.02 | -0.01 | testing |
| Opponent and expected score | -0.00 | -0.01 to +0.01 | -0.01 | testing |
| Our projection, trusted by stat | -0.01 | -0.03 to -0.00 | -0.01 | testing |
| Missing teammates | -0.01 | -0.07 to +0.04 | -0.01 | testing |
| Longshots and lines of 1.5 or less | -0.09 | -1.43 to +1.19 | -0.69 | testing |
| Longshots, low lines and our projection | -0.09 | -1.38 to +1.18 | -0.69 | testing |
| Our projection plus the scale | -0.28 | -1.72 to +0.95 | -0.86 | testing |
| Straighten the scale | -0.28 | -1.68 to +0.96 | -0.86 | testing |
| Everything together | -0.39 | -2.12 to +1.07 | -1.13 | testing |

## Bitcoin: 38,741 checks, 2026-04-06 to 2026-12-31

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Straighten the scale | +1.16 | -3.45 to +4.96 | +1.26 | testing |
| Everything together | +0.74 | -5.37 to +5.78 | +0.89 | testing |
| Long shots are worse than they look | +0.62 | -5.00 to +5.46 | +0.68 | testing |
| Trust our model more or less | -0.04 | -0.19 to +0.12 | -0.01 | testing |
| Trust it by time left | -0.04 | -0.15 to +0.07 | -0.02 | testing |

## Patterns: 284 tried, 0 passed the first 60% of days, checked after 2026-12-03

| pattern | early edge | later edge | later return at DraftKings | state |
|---|---:|---:|---:|---|
| NFL receptions under, high line | +7.7% (180) | +2.4% (128) | -2.2% | not sure yet |
| NBA rebounds under, favorite (58%+) | +5.3% (378) | +2.3% (264) | +0.4% | not sure yet |
| NBA assists under, favorite (58%+) | +7.9% (296) | +1.5% (205) | -2.9% | not sure yet |
| NBA assists over, our projection likes it by 6+ | +4.7% (461) | +1.5% (249) | -5.2% | not sure yet |
| NFL rush attempts under, 4 or fewer books | +5.8% (148) | +1.0% (151) | -2.2% | not sure yet |
| NBA rebounds over, line moved against us | +9.9% (181) | +0.4% (168) | -8.1% | not sure yet |
| NFL rush attempts under, any | +5.8% (162) | +0.1% (208) | -3.3% | not sure yet |
| NBA rebounds over, 4 or fewer books | +3.4% (822) | +0.1% (376) | -9.3% | not sure yet |
| NBA rebounds over, our projection likes it by 6+ | +4.7% (495) | -0.2% (330) | -9.4% | faded |
| NBA rebounds over, regulars missing | +2.6% (2,445) | -1.5% (1,794) | -12.6% | faded |
| NHL points over, away | +3.9% (570) | -2.6% (137) | -11.5% | faded |
| NBA assists under, high line | +3.4% (634) | -3.9% (370) | -13.2% | faded |

## How close our projections land

| stat | props | our average miss | the line's average miss |
|---|---:|---:|---:|
| NBA assists | 4,314 | 1.65 | 1.655 |
| NBA points | 5,353 | 5.05 | 4.902 |
| NBA points rebounds assists | 3,189 | 6.449 | 6.276 |
| NBA rebounds | 5,499 | 2.024 | 2.029 |
| NBA threes | 4,434 | 1.157 | 1.182 |
| NFL reception yds | 1,063 | 19.617 | 18.927 |
| NFL receptions | 1,587 | 1.478 | 1.458 |
| NFL rush attempts | 370 | 4.024 | 3.516 |
| NFL rush yds | 564 | 18.734 | 17.33 |
| NHL assists | 1,289 | 0.546 | 0.594 |
| NHL points | 1,418 | 0.676 | 0.695 |
| NHL shots on goal | 1,337 | 1.24 | 1.258 |
