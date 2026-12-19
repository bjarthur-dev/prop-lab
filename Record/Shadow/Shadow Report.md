---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **14573** over 53 day(s). Over hit rate 0.485 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2530 · market 0.2463 · blend 0.2461 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3277 | 0.499 | 0.496 | 0.460 | -2.5% |
| fg3m | 2753 | 0.490 | 0.486 | 0.457 | -1.8% |
| pts | 4341 | 0.483 | 0.498 | 0.456 | -4.3% |
| reb | 4202 | 0.474 | 0.490 | 0.464 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 833 | 0.251 | 0.454 | 0.463 |
| (0.3, 0.4] | 3195 | 0.359 | 0.450 | 0.462 |
| (0.4, 0.5] | 5598 | 0.451 | 0.463 | 0.485 |
| (0.5, 0.6] | 3752 | 0.543 | 0.527 | 0.520 |
| (0.6, 0.7] | 1037 | 0.638 | 0.571 | 0.547 |
| (0.7, 1.0] | 158 | 0.732 | 0.582 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2965 | 0.478 | 0.496 | -1.8 pts |
| (-0.1, -0.05] | 2831 | 0.478 | 0.493 | -1.4 pts |
| (-0.05, 0.0] | 3653 | 0.476 | 0.493 | -1.7 pts |
| (0.0, 0.05] | 2917 | 0.493 | 0.492 | +0.2 pts |
| (0.05, 0.1] | 1420 | 0.499 | 0.490 | +0.9 pts |
| (0.1, 1.0] | 787 | 0.524 | 0.492 | +3.2 pts |

Noise check: with 14573 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **3423** over 14 day(s). Over hit rate 0.508 vs market's average 0.495 vs model's 0.485.
Brier: model 0.2612 · market 0.2471 · blend 0.2474 → **model skill vs market -5.7%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 220 | 0.436 | 0.496 | 0.451 | -15.8% |
| rec_yds | 1560 | 0.528 | 0.500 | 0.489 | -1.8% |
| receptions | 1169 | 0.495 | 0.487 | 0.478 | -4.9% |
| rush_yds | 474 | 0.508 | 0.499 | 0.501 | -15.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 280 | 0.239 | 0.482 | 0.467 |
| (0.3, 0.4] | 628 | 0.356 | 0.481 | 0.482 |
| (0.4, 0.5] | 987 | 0.453 | 0.501 | 0.493 |
| (0.5, 0.6] | 906 | 0.547 | 0.506 | 0.502 |
| (0.6, 0.7] | 409 | 0.644 | 0.543 | 0.509 |
| (0.7, 1.0] | 213 | 0.760 | 0.601 | 0.521 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 833 | 0.510 | 0.495 | +1.5 pts |
| (-0.1, -0.05] | 463 | 0.464 | 0.497 | -3.2 pts |
| (-0.05, 0.0] | 569 | 0.499 | 0.498 | +0.1 pts |
| (0.0, 0.05] | 518 | 0.492 | 0.494 | -0.2 pts |
| (0.05, 0.1] | 408 | 0.561 | 0.496 | +6.6 pts |
| (0.1, 1.0] | 632 | 0.524 | 0.490 | +3.3 pts |

Noise check: with 3423 props one standard error on a hit rate is about ±0.9 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **17642** over 49 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.481.
Brier: model 0.2536 · market 0.2454 · blend 0.2455 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4074 | 0.497 | 0.494 | 0.484 | -2.1% |
| points | 5103 | 0.484 | 0.500 | 0.488 | -5.2% |
| rebounds | 4679 | 0.473 | 0.488 | 0.488 | -3.7% |
| threes | 3786 | 0.477 | 0.478 | 0.459 | -1.7% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1099 | 0.233 | 0.409 | 0.430 |
| (0.3, 0.4] | 3078 | 0.358 | 0.429 | 0.451 |
| (0.4, 0.5] | 5674 | 0.453 | 0.470 | 0.482 |
| (0.5, 0.6] | 5158 | 0.547 | 0.513 | 0.513 |
| (0.6, 0.7] | 2152 | 0.639 | 0.539 | 0.540 |
| (0.7, 1.0] | 480 | 0.750 | 0.567 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2792 | 0.472 | 0.488 | -1.6 pts |
| (-0.1, -0.05] | 2785 | 0.470 | 0.488 | -1.8 pts |
| (-0.05, 0.0] | 3930 | 0.482 | 0.489 | -0.7 pts |
| (0.0, 0.05] | 3637 | 0.484 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 2480 | 0.487 | 0.495 | -0.9 pts |
| (0.1, 1.0] | 2018 | 0.509 | 0.493 | +1.7 pts |

Noise check: with 17642 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
