---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **12990** over 48 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2531 · market 0.2463 · blend 0.2458 → **model skill vs market -2.7%**, blend skill +0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2916 | 0.498 | 0.496 | 0.460 | -2.2% |
| fg3m | 2510 | 0.487 | 0.485 | 0.455 | -1.8% |
| pts | 3843 | 0.481 | 0.498 | 0.455 | -4.3% |
| reb | 3721 | 0.482 | 0.490 | 0.464 | -2.2% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 768 | 0.251 | 0.448 | 0.464 |
| (0.3, 0.4] | 2876 | 0.359 | 0.450 | 0.462 |
| (0.4, 0.5] | 4929 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 3369 | 0.543 | 0.531 | 0.520 |
| (0.6, 0.7] | 906 | 0.638 | 0.567 | 0.547 |
| (0.7, 1.0] | 142 | 0.733 | 0.577 | 0.560 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2678 | 0.475 | 0.496 | -2.1 pts |
| (-0.1, -0.05] | 2539 | 0.478 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 3224 | 0.477 | 0.493 | -1.6 pts |
| (0.0, 0.05] | 2567 | 0.503 | 0.492 | +1.2 pts |
| (0.05, 0.1] | 1275 | 0.496 | 0.489 | +0.6 pts |
| (0.1, 1.0] | 707 | 0.521 | 0.491 | +3.0 pts |

Noise check: with 12990 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **15474** over 44 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.481.
Brier: model 0.2540 · market 0.2454 · blend 0.2457 → **model skill vs market -3.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3574 | 0.495 | 0.494 | 0.485 | -2.1% |
| points | 4460 | 0.482 | 0.500 | 0.487 | -5.5% |
| rebounds | 4112 | 0.481 | 0.489 | 0.488 | -3.8% |
| threes | 3328 | 0.475 | 0.479 | 0.459 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 954 | 0.233 | 0.404 | 0.432 |
| (0.3, 0.4] | 2698 | 0.358 | 0.431 | 0.450 |
| (0.4, 0.5] | 4958 | 0.452 | 0.471 | 0.482 |
| (0.5, 0.6] | 4547 | 0.547 | 0.516 | 0.512 |
| (0.6, 0.7] | 1900 | 0.638 | 0.533 | 0.540 |
| (0.7, 1.0] | 416 | 0.748 | 0.558 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2463 | 0.473 | 0.489 | -1.6 pts |
| (-0.1, -0.05] | 2426 | 0.471 | 0.489 | -1.8 pts |
| (-0.05, 0.0] | 3438 | 0.485 | 0.489 | -0.4 pts |
| (0.0, 0.05] | 3184 | 0.483 | 0.494 | -1.1 pts |
| (0.05, 0.1] | 2180 | 0.490 | 0.495 | -0.5 pts |
| (0.1, 1.0] | 1783 | 0.503 | 0.492 | +1.0 pts |

Noise check: with 15474 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
