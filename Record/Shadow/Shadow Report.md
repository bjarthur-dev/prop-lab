---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **10518** over 38 day(s). Over hit rate 0.485 vs market's average 0.493 vs model's 0.457.
Brier: model 0.2535 · market 0.2466 · blend 0.2468 → **model skill vs market -2.8%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2392 | 0.495 | 0.495 | 0.457 | -2.3% |
| fg3m | 1988 | 0.487 | 0.486 | 0.454 | -2.0% |
| pts | 3095 | 0.482 | 0.498 | 0.452 | -4.6% |
| reb | 3043 | 0.478 | 0.490 | 0.464 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 675 | 0.250 | 0.447 | 0.464 |
| (0.3, 0.4] | 2350 | 0.359 | 0.451 | 0.464 |
| (0.4, 0.5] | 3962 | 0.451 | 0.465 | 0.486 |
| (0.5, 0.6] | 2699 | 0.543 | 0.529 | 0.519 |
| (0.6, 0.7] | 712 | 0.638 | 0.565 | 0.546 |
| (0.7, 1.0] | 120 | 0.734 | 0.558 | 0.558 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2284 | 0.475 | 0.496 | -2.0 pts |
| (-0.1, -0.05] | 2054 | 0.477 | 0.493 | -1.7 pts |
| (-0.05, 0.0] | 2551 | 0.474 | 0.493 | -1.9 pts |
| (0.0, 0.05] | 2018 | 0.503 | 0.492 | +1.1 pts |
| (0.05, 0.1] | 1036 | 0.498 | 0.489 | +0.9 pts |
| (0.1, 1.0] | 575 | 0.515 | 0.490 | +2.5 pts |

Noise check: with 10518 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **2432** over 10 day(s). Over hit rate 0.494 vs market's average 0.495 vs model's 0.480.
Brier: model 0.2614 · market 0.2472 · blend 0.2475 → **model skill vs market -5.8%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 145 | 0.448 | 0.496 | 0.454 | -18.3% |
| rec_yds | 1126 | 0.502 | 0.500 | 0.486 | -1.4% |
| receptions | 818 | 0.485 | 0.486 | 0.471 | -4.7% |
| rush_yds | 343 | 0.510 | 0.498 | 0.497 | -17.6% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 207 | 0.238 | 0.498 | 0.468 |
| (0.3, 0.4] | 475 | 0.356 | 0.463 | 0.484 |
| (0.4, 0.5] | 699 | 0.454 | 0.478 | 0.493 |
| (0.5, 0.6] | 635 | 0.547 | 0.494 | 0.501 |
| (0.6, 0.7] | 267 | 0.644 | 0.524 | 0.509 |
| (0.7, 1.0] | 149 | 0.760 | 0.611 | 0.522 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 624 | 0.489 | 0.495 | -0.6 pts |
| (-0.1, -0.05] | 321 | 0.452 | 0.496 | -4.5 pts |
| (-0.05, 0.0] | 417 | 0.499 | 0.499 | -0.0 pts |
| (0.0, 0.05] | 357 | 0.473 | 0.494 | -2.0 pts |
| (0.05, 0.1] | 287 | 0.561 | 0.495 | +6.6 pts |
| (0.1, 1.0] | 426 | 0.502 | 0.490 | +1.2 pts |

Noise check: with 2432 props one standard error on a hit rate is about ±1.0 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **12394** over 34 day(s). Over hit rate 0.484 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2544 · market 0.2453 · blend 0.2456 → **model skill vs market -3.7%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 2876 | 0.498 | 0.493 | 0.484 | -2.6% |
| points | 3546 | 0.484 | 0.501 | 0.486 | -5.6% |
| rebounds | 3310 | 0.477 | 0.489 | 0.487 | -3.7% |
| threes | 2662 | 0.479 | 0.478 | 0.458 | -2.2% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 816 | 0.232 | 0.404 | 0.433 |
| (0.3, 0.4] | 2186 | 0.358 | 0.431 | 0.451 |
| (0.4, 0.5] | 3881 | 0.453 | 0.475 | 0.482 |
| (0.5, 0.6] | 3653 | 0.547 | 0.518 | 0.512 |
| (0.6, 0.7] | 1529 | 0.638 | 0.528 | 0.540 |
| (0.7, 1.0] | 329 | 0.747 | 0.571 | 0.540 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2060 | 0.478 | 0.487 | -1.0 pts |
| (-0.1, -0.05] | 1918 | 0.468 | 0.489 | -2.1 pts |
| (-0.05, 0.0] | 2708 | 0.486 | 0.489 | -0.3 pts |
| (0.0, 0.05] | 2505 | 0.484 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 1760 | 0.493 | 0.496 | -0.3 pts |
| (0.1, 1.0] | 1443 | 0.501 | 0.492 | +0.9 pts |

Noise check: with 12394 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
