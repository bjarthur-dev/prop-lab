---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **16314** over 63 day(s). Over hit rate 0.486 vs market's average 0.493 vs model's 0.460.
Brier: model 0.2529 · market 0.2462 · blend 0.2460 → **model skill vs market -2.7%**, blend skill +0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3710 | 0.501 | 0.496 | 0.461 | -2.6% |
| fg3m | 2900 | 0.486 | 0.485 | 0.457 | -1.7% |
| pts | 4998 | 0.486 | 0.498 | 0.457 | -4.3% |
| reb | 4706 | 0.474 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 884 | 0.252 | 0.450 | 0.464 |
| (0.3, 0.4] | 3558 | 0.359 | 0.452 | 0.462 |
| (0.4, 0.5] | 6354 | 0.451 | 0.464 | 0.485 |
| (0.5, 0.6] | 4191 | 0.543 | 0.529 | 0.519 |
| (0.6, 0.7] | 1151 | 0.637 | 0.571 | 0.546 |
| (0.7, 1.0] | 176 | 0.733 | 0.585 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3257 | 0.481 | 0.496 | -1.5 pts |
| (-0.1, -0.05] | 3178 | 0.477 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 4126 | 0.480 | 0.493 | -1.3 pts |
| (0.0, 0.05] | 3283 | 0.492 | 0.491 | +0.1 pts |
| (0.05, 0.1] | 1594 | 0.498 | 0.490 | +0.8 pts |
| (0.1, 1.0] | 876 | 0.524 | 0.492 | +3.2 pts |

Noise check: with 16314 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **4315** over 17 day(s). Over hit rate 0.505 vs market's average 0.495 vs model's 0.485.
Brier: model 0.2619 · market 0.2469 · blend 0.2475 → **model skill vs market -6.0%**, blend skill -0.2% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 275 | 0.455 | 0.496 | 0.445 | -16.7% |
| rec_yds | 1966 | 0.515 | 0.500 | 0.492 | -1.7% |
| receptions | 1477 | 0.498 | 0.487 | 0.479 | -6.2% |
| rush_yds | 597 | 0.511 | 0.499 | 0.496 | -15.1% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 348 | 0.235 | 0.491 | 0.468 |
| (0.3, 0.4] | 790 | 0.356 | 0.477 | 0.482 |
| (0.4, 0.5] | 1224 | 0.452 | 0.495 | 0.494 |
| (0.5, 0.6] | 1153 | 0.547 | 0.503 | 0.502 |
| (0.6, 0.7] | 541 | 0.644 | 0.538 | 0.509 |
| (0.7, 1.0] | 259 | 0.761 | 0.595 | 0.521 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 1048 | 0.507 | 0.496 | +1.1 pts |
| (-0.1, -0.05] | 588 | 0.481 | 0.498 | -1.7 pts |
| (-0.05, 0.0] | 700 | 0.490 | 0.496 | -0.6 pts |
| (0.0, 0.05] | 647 | 0.490 | 0.495 | -0.5 pts |
| (0.05, 0.1] | 523 | 0.549 | 0.496 | +5.3 pts |
| (0.1, 1.0] | 809 | 0.517 | 0.491 | +2.6 pts |

Noise check: with 4315 props one standard error on a hit rate is about ±0.8 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **21524** over 59 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.478.
Brier: model 0.2538 · market 0.2453 · blend 0.2455 → **model skill vs market -3.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4940 | 0.498 | 0.494 | 0.483 | -2.3% |
| points | 6250 | 0.485 | 0.501 | 0.484 | -5.5% |
| rebounds | 5686 | 0.469 | 0.488 | 0.486 | -3.6% |
| threes | 4648 | 0.478 | 0.478 | 0.457 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1388 | 0.233 | 0.414 | 0.430 |
| (0.3, 0.4] | 3868 | 0.358 | 0.430 | 0.452 |
| (0.4, 0.5] | 6979 | 0.452 | 0.468 | 0.482 |
| (0.5, 0.6] | 6182 | 0.547 | 0.516 | 0.514 |
| (0.6, 0.7] | 2540 | 0.639 | 0.539 | 0.541 |
| (0.7, 1.0] | 566 | 0.750 | 0.560 | 0.540 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3558 | 0.475 | 0.488 | -1.4 pts |
| (-0.1, -0.05] | 3474 | 0.468 | 0.487 | -1.9 pts |
| (-0.05, 0.0] | 4792 | 0.479 | 0.489 | -1.0 pts |
| (0.0, 0.05] | 4405 | 0.488 | 0.494 | -0.6 pts |
| (0.05, 0.1] | 2927 | 0.490 | 0.495 | -0.6 pts |
| (0.1, 1.0] | 2368 | 0.503 | 0.493 | +0.9 pts |

Noise check: with 21524 props one standard error on a hit rate is about ±0.3 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
