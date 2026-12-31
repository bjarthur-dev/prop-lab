---
description: Do retrained models beat the ones in use, on days they never saw? Rebuilt weekly.
---
# Training report

`python engine/train.py`, 2026-12-31. Fit on the first two thirds of days, scored on the last third. Positive = better than what the app uses. A change needs its whole range above zero.

## NBA props: chance the over hits

Fit 2026-10-24 to 2026-12-05, scored 2026-12-06 to 2026-12-29.

| version | checked | score (lower is better) | against the one in use | 95% range | verdict |
|---|---:|---:|---:|---|---|
| App's fair chance (in use) | 8,804 | 0.6849 | +0.00 | +0.00 to +0.00 | in use |
| Same, without the 1.5 point cut on overs | 8,804 | 0.6854 | -0.51 | -1.10 to +0.14 | no clear difference |
| DraftKings' own price | 8,804 | 0.6861 | -1.20 | -1.96 to -0.38 | worse |
| Average of the other books | 8,804 | 0.6854 | -0.45 | -1.02 to +0.19 | no clear difference |
| One flat trust, refit (35%), with the cut | 8,804 | 0.6852 | -0.30 | -0.54 to -0.05 | worse |
| App's chance, recalibrated | 8,804 | 0.6851 | -0.13 | -0.54 to +0.31 | no clear difference |
| App's chance + last game + season median | 8,804 | 0.6849 | -0.10 | -0.89 to +0.67 | no clear difference |

When the app said... it happened:

| said | happened | checks |
|---:|---:|---:|
| 37.4% | 35.3% | 645 |
| 42.7% | 41.6% | 1,359 |
| 47.8% | 48.0% | 4,354 |
| 51.9% | 51.3% | 1,768 |
| 56.9% | 60.5% | 585 |
| 62.3% | 63.4% | 93 |

## Bitcoin: chance it finishes above the target

Fit 2026-04-06 to 2026-10-02, scored 2026-10-03 to 2026-12-31.

| version | checked | score (lower is better) | against the one in use | 95% range | verdict |
|---|---:|---:|---:|---|---|
| Market moved toward our model (in use) | 14,815 | 0.4312 | +0.00 | +0.00 to +0.00 | in use |
| The market alone | 14,815 | 0.4318 | -0.67 | -2.87 to +1.68 | no clear difference |
| Our model alone | 14,815 | 0.4331 | -1.97 | -6.25 to +2.13 | no clear difference |
| Mix refit on earlier days (28%/47%/56%/52%) | 14,815 | 0.4314 | -0.24 | -1.12 to +0.64 | no clear difference |
| In use, recalibrated | 14,815 | 0.4329 | -1.73 | -9.49 to +4.95 | no clear difference |

When the app said... it happened:

| said | happened | checks |
|---:|---:|---:|
| 10.3% | 6.2% | 3,823 |
| 27.1% | 19.7% | 1,754 |
| 42.4% | 33.5% | 1,646 |
| 57.4% | 52.5% | 1,643 |
| 73.0% | 71.0% | 1,754 |
| 89.9% | 89.5% | 4,195 |

**Result:** nothing retrained beat what the app uses, so nothing changed.
