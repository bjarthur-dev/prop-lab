---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **12743** over 47 day(s). Over hit rate 0.485 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2532 · market 0.2464 · blend 0.2459 → **model skill vs market -2.8%**, blend skill +0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2868 | 0.497 | 0.496 | 0.460 | -2.3% |
| fg3m | 2454 | 0.486 | 0.485 | 0.454 | -1.9% |
| pts | 3771 | 0.480 | 0.498 | 0.455 | -4.4% |
| reb | 3650 | 0.482 | 0.490 | 0.465 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 758 | 0.251 | 0.449 | 0.464 |
| (0.3, 0.4] | 2831 | 0.359 | 0.451 | 0.462 |
| (0.4, 0.5] | 4833 | 0.451 | 0.463 | 0.485 |
| (0.5, 0.6] | 3298 | 0.543 | 0.531 | 0.520 |
| (0.6, 0.7] | 883 | 0.638 | 0.566 | 0.547 |
| (0.7, 1.0] | 140 | 0.733 | 0.571 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2639 | 0.476 | 0.496 | -2.0 pts |
| (-0.1, -0.05] | 2479 | 0.475 | 0.493 | -1.8 pts |
| (-0.05, 0.0] | 3168 | 0.476 | 0.493 | -1.7 pts |
| (0.0, 0.05] | 2516 | 0.503 | 0.492 | +1.1 pts |
| (0.05, 0.1] | 1249 | 0.496 | 0.489 | +0.7 pts |
| (0.1, 1.0] | 692 | 0.517 | 0.491 | +2.7 pts |

Noise check: with 12743 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2960** over 13 day(s). Over hit rate 0.501 vs market's average 0.495 vs model's 0.486.
Brier: model 0.2594 · market 0.2471 · blend 0.2470 → **model skill vs market -5.0%**, blend skill +0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 186 | 0.441 | 0.496 | 0.454 | -14.6% |
| rec_yds | 1359 | 0.517 | 0.499 | 0.492 | -0.6% |
| receptions | 999 | 0.487 | 0.488 | 0.479 | -4.4% |
| rush_yds | 416 | 0.505 | 0.499 | 0.498 | -16.4% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 233 | 0.239 | 0.481 | 0.467 |
| (0.3, 0.4] | 551 | 0.356 | 0.459 | 0.483 |
| (0.4, 0.5] | 842 | 0.454 | 0.492 | 0.493 |
| (0.5, 0.6] | 789 | 0.548 | 0.501 | 0.501 |
| (0.6, 0.7] | 351 | 0.644 | 0.538 | 0.509 |
| (0.7, 1.0] | 194 | 0.760 | 0.613 | 0.521 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 722 | 0.492 | 0.496 | -0.4 pts |
| (-0.1, -0.05] | 386 | 0.461 | 0.497 | -3.6 pts |
| (-0.05, 0.0] | 486 | 0.492 | 0.497 | -0.6 pts |
| (0.0, 0.05] | 446 | 0.480 | 0.494 | -1.4 pts |
| (0.05, 0.1] | 363 | 0.554 | 0.495 | +5.8 pts |
| (0.1, 1.0] | 557 | 0.530 | 0.491 | +3.8 pts |

Noise check: with 2960 props one standard error on a hit rate is about ±0.9 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **15193** over 43 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.481.
Brier: model 0.2540 · market 0.2455 · blend 0.2457 → **model skill vs market -3.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3511 | 0.494 | 0.494 | 0.485 | -2.2% |
| points | 4381 | 0.482 | 0.500 | 0.488 | -5.4% |
| rebounds | 4035 | 0.481 | 0.488 | 0.488 | -3.7% |
| threes | 3266 | 0.474 | 0.478 | 0.459 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 931 | 0.233 | 0.405 | 0.431 |
| (0.3, 0.4] | 2658 | 0.358 | 0.430 | 0.450 |
| (0.4, 0.5] | 4858 | 0.452 | 0.470 | 0.482 |
| (0.5, 0.6] | 4471 | 0.547 | 0.516 | 0.512 |
| (0.6, 0.7] | 1865 | 0.638 | 0.533 | 0.540 |
| (0.7, 1.0] | 409 | 0.748 | 0.557 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2413 | 0.473 | 0.489 | -1.5 pts |
| (-0.1, -0.05] | 2386 | 0.468 | 0.489 | -2.1 pts |
| (-0.05, 0.0] | 3379 | 0.484 | 0.489 | -0.5 pts |
| (0.0, 0.05] | 3116 | 0.485 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 2138 | 0.490 | 0.495 | -0.5 pts |
| (0.1, 1.0] | 1761 | 0.503 | 0.492 | +1.0 pts |

Noise check: with 15193 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
