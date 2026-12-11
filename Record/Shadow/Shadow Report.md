---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **12392** over 46 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.458.
Brier: model 0.2533 · market 0.2465 · blend 0.2462 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2793 | 0.497 | 0.496 | 0.459 | -2.2% |
| fg3m | 2373 | 0.485 | 0.485 | 0.454 | -1.9% |
| pts | 3671 | 0.481 | 0.498 | 0.454 | -4.5% |
| reb | 3555 | 0.483 | 0.490 | 0.464 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 745 | 0.251 | 0.448 | 0.463 |
| (0.3, 0.4] | 2764 | 0.359 | 0.452 | 0.463 |
| (0.4, 0.5] | 4683 | 0.451 | 0.463 | 0.485 |
| (0.5, 0.6] | 3203 | 0.543 | 0.532 | 0.520 |
| (0.6, 0.7] | 860 | 0.638 | 0.565 | 0.546 |
| (0.7, 1.0] | 137 | 0.733 | 0.562 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2590 | 0.477 | 0.496 | -1.9 pts |
| (-0.1, -0.05] | 2415 | 0.477 | 0.493 | -1.6 pts |
| (-0.05, 0.0] | 3075 | 0.473 | 0.493 | -2.0 pts |
| (0.0, 0.05] | 2421 | 0.507 | 0.491 | +1.5 pts |
| (0.05, 0.1] | 1217 | 0.496 | 0.489 | +0.7 pts |
| (0.1, 1.0] | 674 | 0.516 | 0.491 | +2.6 pts |

Noise check: with 12392 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **14767** over 42 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.481.
Brier: model 0.2541 · market 0.2454 · blend 0.2457 → **model skill vs market -3.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3411 | 0.494 | 0.494 | 0.485 | -2.2% |
| points | 4261 | 0.483 | 0.500 | 0.487 | -5.5% |
| rebounds | 3927 | 0.481 | 0.489 | 0.488 | -3.8% |
| threes | 3168 | 0.473 | 0.478 | 0.459 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 916 | 0.233 | 0.405 | 0.432 |
| (0.3, 0.4] | 2595 | 0.358 | 0.429 | 0.450 |
| (0.4, 0.5] | 4697 | 0.452 | 0.472 | 0.482 |
| (0.5, 0.6] | 4333 | 0.547 | 0.517 | 0.512 |
| (0.6, 0.7] | 1821 | 0.638 | 0.531 | 0.540 |
| (0.7, 1.0] | 404 | 0.748 | 0.557 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2366 | 0.472 | 0.488 | -1.7 pts |
| (-0.1, -0.05] | 2318 | 0.470 | 0.489 | -1.9 pts |
| (-0.05, 0.0] | 3259 | 0.485 | 0.489 | -0.3 pts |
| (0.0, 0.05] | 3020 | 0.484 | 0.493 | -1.0 pts |
| (0.05, 0.1] | 2078 | 0.489 | 0.495 | -0.6 pts |
| (0.1, 1.0] | 1726 | 0.503 | 0.492 | +1.1 pts |

Noise check: with 14767 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
