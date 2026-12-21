---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **15082** over 55 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2533 · market 0.2463 · blend 0.2461 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3406 | 0.499 | 0.496 | 0.460 | -2.5% |
| fg3m | 2753 | 0.490 | 0.486 | 0.457 | -1.8% |
| pts | 4546 | 0.485 | 0.498 | 0.456 | -4.6% |
| reb | 4377 | 0.477 | 0.489 | 0.464 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 849 | 0.251 | 0.453 | 0.464 |
| (0.3, 0.4] | 3304 | 0.359 | 0.453 | 0.463 |
| (0.4, 0.5] | 5818 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 3879 | 0.543 | 0.527 | 0.519 |
| (0.6, 0.7] | 1071 | 0.638 | 0.570 | 0.547 |
| (0.7, 1.0] | 161 | 0.733 | 0.584 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3066 | 0.481 | 0.496 | -1.6 pts |
| (-0.1, -0.05] | 2928 | 0.480 | 0.493 | -1.3 pts |
| (-0.05, 0.0] | 3788 | 0.478 | 0.493 | -1.4 pts |
| (0.0, 0.05] | 3018 | 0.494 | 0.491 | +0.2 pts |
| (0.05, 0.1] | 1468 | 0.497 | 0.490 | +0.7 pts |
| (0.1, 1.0] | 814 | 0.525 | 0.492 | +3.3 pts |

Noise check: with 15082 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **3895** over 15 day(s). Over hit rate 0.509 vs market's average 0.495 vs model's 0.483.
Brier: model 0.2615 · market 0.2469 · blend 0.2474 → **model skill vs market -5.9%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 251 | 0.442 | 0.496 | 0.447 | -16.0% |
| rec_yds | 1765 | 0.525 | 0.500 | 0.488 | -1.8% |
| receptions | 1337 | 0.499 | 0.487 | 0.477 | -5.8% |
| rush_yds | 542 | 0.509 | 0.499 | 0.496 | -14.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 327 | 0.236 | 0.489 | 0.468 |
| (0.3, 0.4] | 722 | 0.356 | 0.479 | 0.481 |
| (0.4, 0.5] | 1118 | 0.453 | 0.496 | 0.494 |
| (0.5, 0.6] | 1031 | 0.547 | 0.515 | 0.502 |
| (0.6, 0.7] | 461 | 0.644 | 0.547 | 0.508 |
| (0.7, 1.0] | 236 | 0.761 | 0.585 | 0.522 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 965 | 0.511 | 0.496 | +1.5 pts |
| (-0.1, -0.05] | 538 | 0.467 | 0.497 | -3.1 pts |
| (-0.05, 0.0] | 643 | 0.499 | 0.497 | +0.2 pts |
| (0.0, 0.05] | 575 | 0.497 | 0.495 | +0.2 pts |
| (0.05, 0.1] | 460 | 0.563 | 0.495 | +6.8 pts |
| (0.1, 1.0] | 714 | 0.520 | 0.490 | +3.0 pts |

Noise check: with 3895 props one standard error on a hit rate is about ±0.8 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **18301** over 51 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2538 · market 0.2454 · blend 0.2456 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4229 | 0.496 | 0.494 | 0.483 | -2.3% |
| points | 5284 | 0.485 | 0.500 | 0.487 | -5.3% |
| rebounds | 4852 | 0.475 | 0.488 | 0.487 | -3.7% |
| threes | 3936 | 0.479 | 0.479 | 0.459 | -1.7% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1151 | 0.233 | 0.411 | 0.430 |
| (0.3, 0.4] | 3216 | 0.358 | 0.431 | 0.451 |
| (0.4, 0.5] | 5884 | 0.453 | 0.471 | 0.482 |
| (0.5, 0.6] | 5327 | 0.547 | 0.514 | 0.513 |
| (0.6, 0.7] | 2228 | 0.639 | 0.538 | 0.541 |
| (0.7, 1.0] | 494 | 0.750 | 0.567 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2930 | 0.474 | 0.488 | -1.4 pts |
| (-0.1, -0.05] | 2891 | 0.471 | 0.488 | -1.7 pts |
| (-0.05, 0.0] | 4072 | 0.483 | 0.488 | -0.6 pts |
| (0.0, 0.05] | 3763 | 0.484 | 0.494 | -0.9 pts |
| (0.05, 0.1] | 2559 | 0.487 | 0.495 | -0.9 pts |
| (0.1, 1.0] | 2086 | 0.509 | 0.493 | +1.6 pts |

Noise check: with 18301 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
