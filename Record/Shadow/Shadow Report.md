---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **11692** over 43 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.457.
Brier: model 0.2532 · market 0.2464 · blend 0.2462 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2641 | 0.498 | 0.495 | 0.458 | -2.2% |
| fg3m | 2225 | 0.486 | 0.485 | 0.453 | -1.9% |
| pts | 3460 | 0.484 | 0.498 | 0.453 | -4.6% |
| reb | 3366 | 0.481 | 0.490 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 725 | 0.250 | 0.448 | 0.464 |
| (0.3, 0.4] | 2611 | 0.359 | 0.452 | 0.463 |
| (0.4, 0.5] | 4416 | 0.451 | 0.464 | 0.485 |
| (0.5, 0.6] | 3015 | 0.543 | 0.533 | 0.519 |
| (0.6, 0.7] | 794 | 0.638 | 0.572 | 0.546 |
| (0.7, 1.0] | 131 | 0.733 | 0.557 | 0.560 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2489 | 0.476 | 0.496 | -1.9 pts |
| (-0.1, -0.05] | 2275 | 0.478 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 2871 | 0.474 | 0.493 | -1.9 pts |
| (0.0, 0.05] | 2274 | 0.507 | 0.491 | +1.6 pts |
| (0.05, 0.1] | 1151 | 0.494 | 0.489 | +0.5 pts |
| (0.1, 1.0] | 632 | 0.525 | 0.490 | +3.5 pts |

Noise check: with 11692 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2872** over 11 day(s). Over hit rate 0.499 vs market's average 0.495 vs model's 0.485.
Brier: model 0.2591 · market 0.2473 · blend 0.2471 → **model skill vs market -4.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 178 | 0.438 | 0.496 | 0.451 | -15.7% |
| rec_yds | 1316 | 0.514 | 0.499 | 0.491 | -0.4% |
| receptions | 976 | 0.487 | 0.487 | 0.479 | -4.2% |
| rush_yds | 402 | 0.507 | 0.498 | 0.496 | -15.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 230 | 0.239 | 0.487 | 0.467 |
| (0.3, 0.4] | 534 | 0.355 | 0.448 | 0.483 |
| (0.4, 0.5] | 825 | 0.454 | 0.490 | 0.493 |
| (0.5, 0.6] | 756 | 0.548 | 0.503 | 0.501 |
| (0.6, 0.7] | 340 | 0.644 | 0.544 | 0.509 |
| (0.7, 1.0] | 187 | 0.758 | 0.604 | 0.520 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 702 | 0.483 | 0.496 | -1.3 pts |
| (-0.1, -0.05] | 377 | 0.456 | 0.497 | -4.1 pts |
| (-0.05, 0.0] | 478 | 0.494 | 0.498 | -0.4 pts |
| (0.0, 0.05] | 428 | 0.481 | 0.494 | -1.2 pts |
| (0.05, 0.1] | 346 | 0.561 | 0.495 | +6.5 pts |
| (0.1, 1.0] | 541 | 0.529 | 0.490 | +3.8 pts |

Noise check: with 2872 props one standard error on a hit rate is about ±0.9 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **13698** over 39 day(s). Over hit rate 0.485 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2544 · market 0.2454 · blend 0.2457 → **model skill vs market -3.6%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3162 | 0.499 | 0.493 | 0.484 | -2.1% |
| points | 3939 | 0.486 | 0.500 | 0.486 | -5.8% |
| rebounds | 3654 | 0.479 | 0.489 | 0.487 | -3.8% |
| threes | 2943 | 0.476 | 0.478 | 0.459 | -2.1% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 872 | 0.233 | 0.408 | 0.434 |
| (0.3, 0.4] | 2429 | 0.358 | 0.434 | 0.451 |
| (0.4, 0.5] | 4343 | 0.453 | 0.473 | 0.482 |
| (0.5, 0.6] | 4018 | 0.547 | 0.519 | 0.512 |
| (0.6, 0.7] | 1672 | 0.638 | 0.531 | 0.540 |
| (0.7, 1.0] | 364 | 0.747 | 0.569 | 0.543 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2245 | 0.476 | 0.488 | -1.3 pts |
| (-0.1, -0.05] | 2151 | 0.473 | 0.489 | -1.6 pts |
| (-0.05, 0.0] | 3022 | 0.488 | 0.489 | -0.1 pts |
| (0.0, 0.05] | 2760 | 0.480 | 0.493 | -1.2 pts |
| (0.05, 0.1] | 1938 | 0.496 | 0.495 | +0.1 pts |
| (0.1, 1.0] | 1582 | 0.504 | 0.492 | +1.1 pts |

Noise check: with 13698 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
