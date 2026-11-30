---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **9910** over 36 day(s). Over hit rate 0.485 vs market's average 0.493 vs model's 0.456.
Brier: model 0.2536 · market 0.2465 · blend 0.2465 → **model skill vs market -2.9%**, blend skill -0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2262 | 0.493 | 0.495 | 0.456 | -2.4% |
| fg3m | 1850 | 0.490 | 0.487 | 0.453 | -2.2% |
| pts | 2918 | 0.480 | 0.498 | 0.451 | -4.5% |
| reb | 2880 | 0.481 | 0.490 | 0.463 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 650 | 0.250 | 0.445 | 0.464 |
| (0.3, 0.4] | 2236 | 0.359 | 0.455 | 0.464 |
| (0.4, 0.5] | 3729 | 0.451 | 0.464 | 0.486 |
| (0.5, 0.6] | 2524 | 0.543 | 0.527 | 0.519 |
| (0.6, 0.7] | 657 | 0.638 | 0.571 | 0.546 |
| (0.7, 1.0] | 114 | 0.734 | 0.570 | 0.558 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2194 | 0.479 | 0.496 | -1.7 pts |
| (-0.1, -0.05] | 1940 | 0.475 | 0.493 | -1.8 pts |
| (-0.05, 0.0] | 2387 | 0.473 | 0.492 | -2.0 pts |
| (0.0, 0.05] | 1881 | 0.503 | 0.492 | +1.2 pts |
| (0.05, 0.1] | 971 | 0.497 | 0.489 | +0.8 pts |
| (0.1, 1.0] | 537 | 0.516 | 0.490 | +2.6 pts |

Noise check: with 9910 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2398** over 9 day(s). Over hit rate 0.492 vs market's average 0.495 vs model's 0.480.
Brier: model 0.2616 · market 0.2473 · blend 0.2476 → **model skill vs market -5.8%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 142 | 0.451 | 0.496 | 0.454 | -18.8% |
| rec_yds | 1112 | 0.499 | 0.500 | 0.486 | -1.4% |
| receptions | 804 | 0.483 | 0.486 | 0.470 | -4.7% |
| rush_yds | 340 | 0.509 | 0.498 | 0.497 | -17.3% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 206 | 0.238 | 0.495 | 0.468 |
| (0.3, 0.4] | 470 | 0.356 | 0.464 | 0.484 |
| (0.4, 0.5] | 688 | 0.454 | 0.472 | 0.493 |
| (0.5, 0.6] | 625 | 0.548 | 0.496 | 0.501 |
| (0.6, 0.7] | 261 | 0.645 | 0.517 | 0.509 |
| (0.7, 1.0] | 148 | 0.761 | 0.608 | 0.521 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 618 | 0.489 | 0.495 | -0.7 pts |
| (-0.1, -0.05] | 316 | 0.446 | 0.496 | -5.0 pts |
| (-0.05, 0.0] | 414 | 0.498 | 0.499 | -0.1 pts |
| (0.0, 0.05] | 349 | 0.470 | 0.494 | -2.4 pts |
| (0.05, 0.1] | 281 | 0.555 | 0.495 | +6.1 pts |
| (0.1, 1.0] | 420 | 0.502 | 0.490 | +1.2 pts |

Noise check: with 2398 props one standard error on a hit rate is about ±1.0 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **11601** over 32 day(s). Over hit rate 0.484 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2545 · market 0.2452 · blend 0.2456 → **model skill vs market -3.8%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 2693 | 0.496 | 0.493 | 0.484 | -2.9% |
| points | 3311 | 0.481 | 0.500 | 0.487 | -5.6% |
| rebounds | 3105 | 0.479 | 0.489 | 0.487 | -3.8% |
| threes | 2492 | 0.479 | 0.478 | 0.459 | -2.2% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 765 | 0.234 | 0.410 | 0.432 |
| (0.3, 0.4] | 2042 | 0.358 | 0.428 | 0.451 |
| (0.4, 0.5] | 3608 | 0.452 | 0.472 | 0.482 |
| (0.5, 0.6] | 3436 | 0.547 | 0.521 | 0.511 |
| (0.6, 0.7] | 1438 | 0.638 | 0.521 | 0.540 |
| (0.7, 1.0] | 312 | 0.748 | 0.577 | 0.539 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 1924 | 0.479 | 0.487 | -0.8 pts |
| (-0.1, -0.05] | 1780 | 0.463 | 0.488 | -2.5 pts |
| (-0.05, 0.0] | 2519 | 0.487 | 0.489 | -0.3 pts |
| (0.0, 0.05] | 2362 | 0.486 | 0.493 | -0.7 pts |
| (0.05, 0.1] | 1657 | 0.491 | 0.495 | -0.4 pts |
| (0.1, 1.0] | 1359 | 0.499 | 0.491 | +0.8 pts |

Noise check: with 11601 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
