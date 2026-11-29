---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **9464** over 35 day(s). Over hit rate 0.484 vs market's average 0.493 vs model's 0.456.
Brier: model 0.2537 · market 0.2466 · blend 0.2470 → **model skill vs market -2.9%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2168 | 0.491 | 0.495 | 0.456 | -2.3% |
| fg3m | 1742 | 0.490 | 0.486 | 0.452 | -2.2% |
| pts | 2793 | 0.477 | 0.498 | 0.451 | -4.5% |
| reb | 2761 | 0.480 | 0.490 | 0.464 | -2.1% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 609 | 0.251 | 0.445 | 0.465 |
| (0.3, 0.4] | 2146 | 0.359 | 0.454 | 0.464 |
| (0.4, 0.5] | 3564 | 0.451 | 0.463 | 0.486 |
| (0.5, 0.6] | 2407 | 0.543 | 0.525 | 0.519 |
| (0.6, 0.7] | 631 | 0.638 | 0.563 | 0.546 |
| (0.7, 1.0] | 107 | 0.734 | 0.570 | 0.555 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2087 | 0.478 | 0.496 | -1.8 pts |
| (-0.1, -0.05] | 1863 | 0.475 | 0.493 | -1.8 pts |
| (-0.05, 0.0] | 2276 | 0.471 | 0.492 | -2.1 pts |
| (0.0, 0.05] | 1795 | 0.501 | 0.492 | +0.9 pts |
| (0.05, 0.1] | 930 | 0.494 | 0.489 | +0.5 pts |
| (0.1, 1.0] | 513 | 0.513 | 0.490 | +2.3 pts |

Noise check: with 9464 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2004** over 8 day(s). Over hit rate 0.488 vs market's average 0.495 vs model's 0.476.
Brier: model 0.2640 · market 0.2475 · blend 0.2484 → **model skill vs market -6.7%**, blend skill -0.4% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 111 | 0.441 | 0.496 | 0.453 | -23.4% |
| rec_yds | 942 | 0.494 | 0.500 | 0.482 | -2.3% |
| receptions | 668 | 0.481 | 0.485 | 0.462 | -3.9% |
| rush_yds | 283 | 0.505 | 0.498 | 0.496 | -21.1% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 177 | 0.237 | 0.508 | 0.469 |
| (0.3, 0.4] | 411 | 0.356 | 0.470 | 0.485 |
| (0.4, 0.5] | 585 | 0.454 | 0.477 | 0.494 |
| (0.5, 0.6] | 509 | 0.548 | 0.473 | 0.500 |
| (0.6, 0.7] | 208 | 0.644 | 0.510 | 0.509 |
| (0.7, 1.0] | 114 | 0.763 | 0.605 | 0.522 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 544 | 0.493 | 0.495 | -0.2 pts |
| (-0.1, -0.05] | 263 | 0.456 | 0.497 | -4.0 pts |
| (-0.05, 0.0] | 348 | 0.503 | 0.499 | +0.4 pts |
| (0.0, 0.05] | 284 | 0.447 | 0.492 | -4.5 pts |
| (0.05, 0.1] | 234 | 0.543 | 0.496 | +4.7 pts |
| (0.1, 1.0] | 331 | 0.486 | 0.490 | -0.3 pts |

Noise check: with 2004 props one standard error on a hit rate is about ±1.1 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **11123** over 31 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2549 · market 0.2454 · blend 0.2458 → **model skill vs market -3.8%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 2585 | 0.495 | 0.493 | 0.484 | -3.1% |
| points | 3179 | 0.478 | 0.500 | 0.487 | -5.7% |
| rebounds | 2982 | 0.477 | 0.489 | 0.487 | -3.9% |
| threes | 2377 | 0.477 | 0.477 | 0.458 | -2.1% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 732 | 0.234 | 0.415 | 0.432 |
| (0.3, 0.4] | 1966 | 0.358 | 0.428 | 0.451 |
| (0.4, 0.5] | 3469 | 0.452 | 0.469 | 0.482 |
| (0.5, 0.6] | 3271 | 0.547 | 0.519 | 0.511 |
| (0.6, 0.7] | 1384 | 0.638 | 0.519 | 0.539 |
| (0.7, 1.0] | 301 | 0.747 | 0.575 | 0.539 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 1851 | 0.478 | 0.487 | -0.9 pts |
| (-0.1, -0.05] | 1727 | 0.462 | 0.488 | -2.6 pts |
| (-0.05, 0.0] | 2408 | 0.485 | 0.489 | -0.4 pts |
| (0.0, 0.05] | 2234 | 0.483 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 1587 | 0.487 | 0.495 | -0.8 pts |
| (0.1, 1.0] | 1316 | 0.498 | 0.491 | +0.6 pts |

Noise check: with 11123 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
