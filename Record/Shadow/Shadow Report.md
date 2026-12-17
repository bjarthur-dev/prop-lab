---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **13955** over 51 day(s). Over hit rate 0.484 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2531 · market 0.2463 · blend 0.2460 → **model skill vs market -2.7%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3141 | 0.496 | 0.496 | 0.460 | -2.4% |
| fg3m | 2639 | 0.486 | 0.485 | 0.455 | -1.7% |
| pts | 4154 | 0.481 | 0.498 | 0.456 | -4.4% |
| reb | 4021 | 0.476 | 0.490 | 0.464 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 814 | 0.251 | 0.453 | 0.463 |
| (0.3, 0.4] | 3069 | 0.359 | 0.450 | 0.462 |
| (0.4, 0.5] | 5334 | 0.451 | 0.461 | 0.485 |
| (0.5, 0.6] | 3602 | 0.543 | 0.528 | 0.520 |
| (0.6, 0.7] | 986 | 0.638 | 0.565 | 0.547 |
| (0.7, 1.0] | 150 | 0.733 | 0.580 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2854 | 0.475 | 0.496 | -2.1 pts |
| (-0.1, -0.05] | 2720 | 0.477 | 0.492 | -1.5 pts |
| (-0.05, 0.0] | 3483 | 0.475 | 0.493 | -1.8 pts |
| (0.0, 0.05] | 2773 | 0.496 | 0.492 | +0.4 pts |
| (0.05, 0.1] | 1366 | 0.493 | 0.489 | +0.4 pts |
| (0.1, 1.0] | 759 | 0.520 | 0.491 | +2.9 pts |

Noise check: with 13955 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **16840** over 47 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.481.
Brier: model 0.2536 · market 0.2454 · blend 0.2456 → **model skill vs market -3.3%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3889 | 0.493 | 0.494 | 0.484 | -2.2% |
| points | 4867 | 0.483 | 0.500 | 0.488 | -5.3% |
| rebounds | 4472 | 0.475 | 0.488 | 0.488 | -3.5% |
| threes | 3612 | 0.476 | 0.479 | 0.460 | -1.6% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1048 | 0.234 | 0.406 | 0.431 |
| (0.3, 0.4] | 2924 | 0.358 | 0.426 | 0.450 |
| (0.4, 0.5] | 5416 | 0.453 | 0.469 | 0.482 |
| (0.5, 0.6] | 4944 | 0.547 | 0.514 | 0.513 |
| (0.6, 0.7] | 2055 | 0.639 | 0.539 | 0.540 |
| (0.7, 1.0] | 452 | 0.749 | 0.555 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2669 | 0.471 | 0.489 | -1.8 pts |
| (-0.1, -0.05] | 2647 | 0.469 | 0.488 | -2.0 pts |
| (-0.05, 0.0] | 3753 | 0.479 | 0.489 | -1.0 pts |
| (0.0, 0.05] | 3474 | 0.485 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 2368 | 0.485 | 0.495 | -1.1 pts |
| (0.1, 1.0] | 1929 | 0.509 | 0.493 | +1.6 pts |

Noise check: with 16840 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
