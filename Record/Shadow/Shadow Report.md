---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **11012** over 39 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.457.
Brier: model 0.2532 · market 0.2466 · blend 0.2466 → **model skill vs market -2.7%**, blend skill -0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2496 | 0.498 | 0.495 | 0.458 | -2.2% |
| fg3m | 2096 | 0.489 | 0.486 | 0.454 | -2.0% |
| pts | 3246 | 0.482 | 0.498 | 0.452 | -4.3% |
| reb | 3174 | 0.478 | 0.490 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 697 | 0.250 | 0.446 | 0.464 |
| (0.3, 0.4] | 2452 | 0.359 | 0.451 | 0.463 |
| (0.4, 0.5] | 4159 | 0.451 | 0.464 | 0.486 |
| (0.5, 0.6] | 2831 | 0.543 | 0.531 | 0.519 |
| (0.6, 0.7] | 750 | 0.638 | 0.573 | 0.546 |
| (0.7, 1.0] | 123 | 0.734 | 0.561 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2372 | 0.474 | 0.496 | -2.2 pts |
| (-0.1, -0.05] | 2146 | 0.475 | 0.493 | -1.8 pts |
| (-0.05, 0.0] | 2685 | 0.473 | 0.493 | -2.0 pts |
| (0.0, 0.05] | 2137 | 0.507 | 0.492 | +1.5 pts |
| (0.05, 0.1] | 1076 | 0.495 | 0.490 | +0.6 pts |
| (0.1, 1.0] | 596 | 0.527 | 0.490 | +3.7 pts |

Noise check: with 11012 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **12950** over 35 day(s). Over hit rate 0.485 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2544 · market 0.2454 · blend 0.2457 → **model skill vs market -3.7%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 3002 | 0.498 | 0.493 | 0.484 | -2.4% |
| points | 3717 | 0.485 | 0.501 | 0.485 | -5.6% |
| rebounds | 3457 | 0.477 | 0.489 | 0.487 | -4.0% |
| threes | 2774 | 0.479 | 0.478 | 0.459 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 846 | 0.232 | 0.407 | 0.434 |
| (0.3, 0.4] | 2302 | 0.358 | 0.433 | 0.451 |
| (0.4, 0.5] | 4060 | 0.453 | 0.474 | 0.483 |
| (0.5, 0.6] | 3807 | 0.547 | 0.516 | 0.512 |
| (0.6, 0.7] | 1590 | 0.638 | 0.531 | 0.540 |
| (0.7, 1.0] | 345 | 0.747 | 0.574 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2153 | 0.476 | 0.488 | -1.2 pts |
| (-0.1, -0.05] | 2022 | 0.471 | 0.489 | -1.8 pts |
| (-0.05, 0.0] | 2832 | 0.488 | 0.489 | -0.2 pts |
| (0.0, 0.05] | 2602 | 0.482 | 0.493 | -1.2 pts |
| (0.05, 0.1] | 1829 | 0.492 | 0.495 | -0.3 pts |
| (0.1, 1.0] | 1512 | 0.506 | 0.492 | +1.4 pts |

Noise check: with 12950 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
