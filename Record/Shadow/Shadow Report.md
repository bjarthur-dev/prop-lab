---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **13533** over 50 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2533 · market 0.2464 · blend 0.2460 → **model skill vs market -2.8%**, blend skill +0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3030 | 0.498 | 0.495 | 0.459 | -2.4% |
| fg3m | 2639 | 0.486 | 0.485 | 0.455 | -1.7% |
| pts | 3996 | 0.481 | 0.498 | 0.455 | -4.4% |
| reb | 3868 | 0.481 | 0.490 | 0.465 | -2.2% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 795 | 0.251 | 0.453 | 0.463 |
| (0.3, 0.4] | 2985 | 0.359 | 0.453 | 0.462 |
| (0.4, 0.5] | 5159 | 0.451 | 0.463 | 0.485 |
| (0.5, 0.6] | 3492 | 0.543 | 0.530 | 0.520 |
| (0.6, 0.7] | 955 | 0.638 | 0.564 | 0.547 |
| (0.7, 1.0] | 147 | 0.733 | 0.585 | 0.560 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2773 | 0.479 | 0.496 | -1.7 pts |
| (-0.1, -0.05] | 2640 | 0.478 | 0.492 | -1.4 pts |
| (-0.05, 0.0] | 3371 | 0.476 | 0.493 | -1.7 pts |
| (0.0, 0.05] | 2686 | 0.496 | 0.492 | +0.5 pts |
| (0.05, 0.1] | 1328 | 0.496 | 0.489 | +0.7 pts |
| (0.1, 1.0] | 735 | 0.525 | 0.491 | +3.4 pts |

Noise check: with 13533 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **16151** over 46 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2538 · market 0.2454 · blend 0.2456 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3734 | 0.495 | 0.494 | 0.483 | -2.3% |
| points | 4650 | 0.483 | 0.500 | 0.487 | -5.4% |
| rebounds | 4288 | 0.480 | 0.489 | 0.488 | -3.6% |
| threes | 3479 | 0.475 | 0.479 | 0.459 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1024 | 0.234 | 0.407 | 0.432 |
| (0.3, 0.4] | 2825 | 0.358 | 0.428 | 0.451 |
| (0.4, 0.5] | 5167 | 0.452 | 0.471 | 0.482 |
| (0.5, 0.6] | 4727 | 0.547 | 0.516 | 0.513 |
| (0.6, 0.7] | 1979 | 0.638 | 0.539 | 0.540 |
| (0.7, 1.0] | 428 | 0.747 | 0.556 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2612 | 0.473 | 0.489 | -1.6 pts |
| (-0.1, -0.05] | 2537 | 0.469 | 0.489 | -2.0 pts |
| (-0.05, 0.0] | 3576 | 0.484 | 0.489 | -0.5 pts |
| (0.0, 0.05] | 3323 | 0.484 | 0.494 | -0.9 pts |
| (0.05, 0.1] | 2254 | 0.488 | 0.496 | -0.7 pts |
| (0.1, 1.0] | 1849 | 0.507 | 0.492 | +1.4 pts |

Noise check: with 16151 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
