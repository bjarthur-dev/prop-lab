---
description: Every idea for better chances, how it does on days it never saw, and which ones are switched on. Rebuilt daily.
---
# Lab report

`python engine/lab.py`, 2027-01-01T21:26. Gain is log loss x1000 against what the app uses now. An idea needs its whole 99.5% range above zero, then 10 more winning days, before it goes live. It is switched off by itself if it does worse once live.

## NBA props: 23,269 checks, 2026-10-24 to 2026-12-31

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Everything together | +0.27 | -0.10 to +0.69 | +0.42 | testing |
| Longshots, low lines and our projection | +0.21 | -0.05 to +0.46 | +0.19 | testing |
| Our projection plus the scale | +0.20 | -0.06 to +0.48 | +0.24 | testing |
| Add our projection | +0.12 | -0.08 to +0.33 | +0.19 | testing |
| Missing teammates | +0.09 | -0.10 to +0.26 | +0.02 | testing |
| Longshots and lines of 1.5 or less | +0.08 | -0.07 to +0.23 | -0.01 | testing |
| Straighten the scale | +0.07 | -0.08 to +0.23 | +0.08 | testing |
| Our projection, trusted by stat | +0.03 | -0.06 to +0.12 | +0.06 | testing |
| Opponent and expected score | -0.00 | -0.01 to +0.00 | +0.00 | testing |

## NFL props: 3,675 checks, 2026-10-25 to 2026-12-31

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Longshots and lines of 1.5 or less | +0.01 | -0.07 to +0.12 | +0.04 | testing |
| Opponent and expected score | -0.01 | -0.05 to +0.03 | -0.00 | testing |
| Missing teammates | -0.03 | -0.08 to +0.03 | -0.02 | testing |
| Longshots, low lines and our projection | -0.09 | -1.02 to +0.59 | -0.67 | testing |
| Add our projection | -0.10 | -1.02 to +0.54 | -0.71 | testing |
| Our projection, trusted by stat | -0.10 | -0.85 to +0.35 | -0.52 | testing |
| Straighten the scale | -0.64 | -1.81 to +0.68 | -0.60 | testing |
| Our projection plus the scale | -0.71 | -2.23 to +0.60 | -1.21 | testing |
| Everything together | -0.81 | -2.35 to +0.57 | -1.27 | testing |

## NHL props: 4,450 checks, 2026-11-07 to 2026-12-31

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Longshots and lines of 1.5 or less | +0.07 | -1.22 to +1.21 | -0.28 | testing |
| Longshots, low lines and our projection | +0.01 | -1.23 to +1.15 | -0.38 | testing |
| Opponent and expected score | -0.00 | -0.01 to +0.01 | -0.01 | testing |
| Missing teammates | -0.01 | -0.06 to +0.03 | -0.01 | testing |
| Our projection, trusted by stat | -0.03 | -0.10 to -0.00 | -0.05 | testing |
| Add our projection | -0.05 | -0.25 to +0.02 | -0.11 | testing |
| Straighten the scale | -0.18 | -1.45 to +0.85 | -0.56 | testing |
| Our projection plus the scale | -0.24 | -1.56 to +0.80 | -0.66 | testing |
| Everything together | -0.32 | -1.84 to +0.94 | -0.84 | testing |

## Bitcoin: 38,741 checks, 2026-04-06 to 2026-12-31

| idea | gain | range | second half | stage |
|---|---:|---|---:|---|
| Straighten the scale | +1.16 | -2.94 to +4.97 | +1.26 | testing |
| Everything together | +0.74 | -4.77 to +5.66 | +0.89 | testing |
| Long shots are worse than they look | +0.62 | -4.68 to +5.42 | +0.68 | testing |
| Trust our model more or less | -0.04 | -0.20 to +0.13 | -0.01 | testing |
| Trust it by time left | -0.04 | -0.15 to +0.07 | -0.02 | testing |

## Patterns: 296 tried, 0 passed the first 60% of days, checked after 2026-12-04

| pattern | early edge | later edge | later return at DraftKings | state |
|---|---:|---:|---:|---|
| NBA assists over, our projection likes it by 6+ | +4.4% (468) | +3.1% (252) | -1.8% | not sure yet |
| NBA rebounds under, favorite (58%+) | +5.4% (382) | +2.4% (270) | +0.5% | not sure yet |
| NBA assists under, favorite (58%+) | +7.7% (300) | +1.4% (212) | -3.2% | not sure yet |
| NFL receptions under, high line | +7.7% (180) | +1.2% (131) | -4.5% | not sure yet |
| NFL rush attempts under, any | +5.3% (167) | +0.9% (207) | -1.9% | not sure yet |
| NHL points over, away | +3.9% (570) | +0.1% (209) | -6.3% | not sure yet |
| NBA rebounds over, 4 or fewer books | +3.6% (832) | -0.7% (391) | -11.0% | faded |
| NBA rebounds over, line moved against us | +9.9% (184) | -1.1% (175) | -10.9% | faded |
| NBA rebounds over, our projection likes it by 6+ | +4.8% (505) | -1.8% (335) | -12.6% | faded |
| NBA rebounds over, regulars missing | +2.7% (2,474) | -1.8% (1,860) | -13.2% | faded |
| NBA points rebounds assists over, our projection likes it by 6+ | +4.9% (343) | -3.6% (313) | -16.4% | faded |
| NBA assists under, high line | +3.5% (645) | -4.5% (377) | -14.3% | faded |

## How close our projections land

| stat | props | our average miss | the line's average miss |
|---|---:|---:|---:|
| NBA assists | 4,404 | 1.652 | 1.659 |
| NBA points | 5,466 | 5.045 | 4.902 |
| NBA points rebounds assists | 3,265 | 6.441 | 6.274 |
| NBA rebounds | 5,607 | 2.02 | 2.024 |
| NBA threes | 4,527 | 1.155 | 1.181 |
| NFL reception yds | 1,071 | 19.564 | 18.891 |
| NFL receptions | 1,600 | 1.478 | 1.461 |
| NFL rush attempts | 374 | 4.014 | 3.516 |
| NFL rush yds | 569 | 18.704 | 17.279 |
| NHL assists | 1,411 | 0.546 | 0.593 |
| NHL points | 1,565 | 0.675 | 0.697 |
| NHL shots on goal | 1,474 | 1.231 | 1.254 |
