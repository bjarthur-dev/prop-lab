---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **10148** over 37 day(s). Over hit rate 0.484 vs market's average 0.493 vs model's 0.456.
Brier: model 0.2537 · market 0.2465 · blend 0.2467 → **model skill vs market -2.9%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 2312 | 0.494 | 0.495 | 0.456 | -2.4% |
| fg3m | 1905 | 0.488 | 0.486 | 0.453 | -2.3% |
| pts | 2987 | 0.480 | 0.498 | 0.451 | -4.7% |
| reb | 2944 | 0.478 | 0.490 | 0.464 | -2.0% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 665 | 0.250 | 0.450 | 0.464 |
| (0.3, 0.4] | 2286 | 0.359 | 0.453 | 0.464 |
| (0.4, 0.5] | 3820 | 0.451 | 0.463 | 0.486 |
| (0.5, 0.6] | 2587 | 0.543 | 0.526 | 0.519 |
| (0.6, 0.7] | 675 | 0.638 | 0.566 | 0.546 |
| (0.7, 1.0] | 115 | 0.733 | 0.574 | 0.558 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 2242 | 0.478 | 0.496 | -1.8 pts |
| (-0.1, -0.05] | 1985 | 0.475 | 0.493 | -1.8 pts |
| (-0.05, 0.0] | 2450 | 0.473 | 0.493 | -1.9 pts |
| (0.0, 0.05] | 1932 | 0.500 | 0.491 | +0.9 pts |
| (0.05, 0.1] | 991 | 0.496 | 0.489 | +0.7 pts |
| (0.1, 1.0] | 548 | 0.511 | 0.490 | +2.1 pts |

Noise check: with 10148 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **11943** over 33 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2545 · market 0.2451 · blend 0.2455 → **model skill vs market -3.8%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 2768 | 0.498 | 0.493 | 0.484 | -2.8% |
| points | 3415 | 0.482 | 0.501 | 0.486 | -5.7% |
| rebounds | 3193 | 0.475 | 0.489 | 0.487 | -3.8% |
| threes | 2567 | 0.478 | 0.477 | 0.458 | -2.2% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 798 | 0.231 | 0.406 | 0.432 |
| (0.3, 0.4] | 2107 | 0.358 | 0.430 | 0.451 |
| (0.4, 0.5] | 3721 | 0.452 | 0.472 | 0.482 |
| (0.5, 0.6] | 3521 | 0.547 | 0.518 | 0.512 |
| (0.6, 0.7] | 1481 | 0.638 | 0.523 | 0.540 |
| (0.7, 1.0] | 315 | 0.747 | 0.575 | 0.539 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 1995 | 0.478 | 0.487 | -0.9 pts |
| (-0.1, -0.05] | 1841 | 0.469 | 0.488 | -1.9 pts |
| (-0.05, 0.0] | 2601 | 0.483 | 0.489 | -0.6 pts |
| (0.0, 0.05] | 2413 | 0.484 | 0.493 | -0.9 pts |
| (0.05, 0.1] | 1695 | 0.491 | 0.495 | -0.4 pts |
| (0.1, 1.0] | 1398 | 0.497 | 0.491 | +0.6 pts |

Noise check: with 11943 props one standard error on a hit rate is about ±0.5 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
