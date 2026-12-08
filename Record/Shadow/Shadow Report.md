---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **11761** over 44 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.457.
Brier: model 0.2532 · market 0.2464 · blend 0.2462 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2651 | 0.498 | 0.495 | 0.458 | -2.1% |
| fg3m | 2236 | 0.485 | 0.485 | 0.453 | -1.9% |
| pts | 3488 | 0.483 | 0.498 | 0.453 | -4.6% |
| reb | 3386 | 0.481 | 0.490 | 0.464 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 730 | 0.250 | 0.448 | 0.464 |
| (0.3, 0.4] | 2629 | 0.359 | 0.451 | 0.463 |
| (0.4, 0.5] | 4441 | 0.451 | 0.464 | 0.485 |
| (0.5, 0.6] | 3031 | 0.543 | 0.532 | 0.519 |
| (0.6, 0.7] | 799 | 0.638 | 0.572 | 0.546 |
| (0.7, 1.0] | 131 | 0.733 | 0.557 | 0.560 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2506 | 0.476 | 0.496 | -1.9 pts |
| (-0.1, -0.05] | 2292 | 0.477 | 0.493 | -1.6 pts |
| (-0.05, 0.0] | 2889 | 0.473 | 0.493 | -2.0 pts |
| (0.0, 0.05] | 2283 | 0.508 | 0.491 | +1.6 pts |
| (0.05, 0.1] | 1156 | 0.495 | 0.489 | +0.5 pts |
| (0.1, 1.0] | 635 | 0.523 | 0.490 | +3.2 pts |

Noise check: with 11761 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2934** over 12 day(s). Over hit rate 0.500 vs market's average 0.495 vs model's 0.486.
Brier: model 0.2595 · market 0.2471 · blend 0.2471 → **model skill vs market -5.0%**, blend skill +0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 182 | 0.445 | 0.496 | 0.453 | -15.4% |
| rec_yds | 1350 | 0.516 | 0.499 | 0.492 | -0.6% |
| receptions | 990 | 0.485 | 0.487 | 0.479 | -4.4% |
| rush_yds | 412 | 0.510 | 0.499 | 0.498 | -16.5% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 232 | 0.238 | 0.483 | 0.467 |
| (0.3, 0.4] | 546 | 0.356 | 0.458 | 0.484 |
| (0.4, 0.5] | 837 | 0.454 | 0.491 | 0.493 |
| (0.5, 0.6] | 782 | 0.548 | 0.503 | 0.501 |
| (0.6, 0.7] | 346 | 0.644 | 0.535 | 0.509 |
| (0.7, 1.0] | 191 | 0.760 | 0.613 | 0.520 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 718 | 0.492 | 0.496 | -0.4 pts |
| (-0.1, -0.05] | 381 | 0.459 | 0.497 | -3.8 pts |
| (-0.05, 0.0] | 483 | 0.491 | 0.498 | -0.7 pts |
| (0.0, 0.05] | 444 | 0.482 | 0.494 | -1.2 pts |
| (0.05, 0.1] | 358 | 0.556 | 0.495 | +6.1 pts |
| (0.1, 1.0] | 550 | 0.527 | 0.491 | +3.6 pts |

Noise check: with 2934 props one standard error on a hit rate is about ±0.9 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **13917** over 40 day(s). Over hit rate 0.484 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2541 · market 0.2454 · blend 0.2456 → **model skill vs market -3.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3215 | 0.498 | 0.494 | 0.484 | -2.0% |
| points | 4007 | 0.485 | 0.500 | 0.486 | -5.7% |
| rebounds | 3709 | 0.479 | 0.489 | 0.487 | -3.7% |
| threes | 2986 | 0.475 | 0.478 | 0.459 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 886 | 0.233 | 0.403 | 0.434 |
| (0.3, 0.4] | 2464 | 0.358 | 0.432 | 0.451 |
| (0.4, 0.5] | 4396 | 0.452 | 0.473 | 0.482 |
| (0.5, 0.6] | 4094 | 0.547 | 0.519 | 0.512 |
| (0.6, 0.7] | 1706 | 0.638 | 0.531 | 0.540 |
| (0.7, 1.0] | 371 | 0.747 | 0.569 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2278 | 0.472 | 0.488 | -1.6 pts |
| (-0.1, -0.05] | 2186 | 0.471 | 0.489 | -1.8 pts |
| (-0.05, 0.0] | 3060 | 0.489 | 0.489 | -0.0 pts |
| (0.0, 0.05] | 2811 | 0.481 | 0.493 | -1.2 pts |
| (0.05, 0.1] | 1970 | 0.493 | 0.495 | -0.2 pts |
| (0.1, 1.0] | 1612 | 0.506 | 0.492 | +1.3 pts |

Noise check: with 13917 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
