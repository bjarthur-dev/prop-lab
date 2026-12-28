---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **15964** over 61 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.460.
Brier: model 0.2531 · market 0.2462 · blend 0.2464 → **model skill vs market -2.8%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3630 | 0.500 | 0.496 | 0.461 | -2.6% |
| fg3m | 2831 | 0.489 | 0.486 | 0.457 | -1.7% |
| pts | 4884 | 0.487 | 0.498 | 0.457 | -4.5% |
| reb | 4619 | 0.475 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 875 | 0.252 | 0.450 | 0.464 |
| (0.3, 0.4] | 3493 | 0.359 | 0.454 | 0.463 |
| (0.4, 0.5] | 6206 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 4101 | 0.543 | 0.529 | 0.519 |
| (0.6, 0.7] | 1120 | 0.638 | 0.572 | 0.547 |
| (0.7, 1.0] | 169 | 0.733 | 0.586 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3209 | 0.481 | 0.496 | -1.5 pts |
| (-0.1, -0.05] | 3122 | 0.478 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 4002 | 0.481 | 0.493 | -1.2 pts |
| (0.0, 0.05] | 3218 | 0.493 | 0.491 | +0.2 pts |
| (0.05, 0.1] | 1561 | 0.498 | 0.490 | +0.8 pts |
| (0.1, 1.0] | 852 | 0.528 | 0.492 | +3.7 pts |

Noise check: with 15964 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **20828** over 57 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.478.
Brier: model 0.2537 · market 0.2453 · blend 0.2455 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4789 | 0.496 | 0.494 | 0.482 | -2.4% |
| points | 6038 | 0.485 | 0.501 | 0.484 | -5.4% |
| rebounds | 5510 | 0.470 | 0.488 | 0.485 | -3.5% |
| threes | 4491 | 0.478 | 0.478 | 0.457 | -1.7% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1343 | 0.234 | 0.413 | 0.431 |
| (0.3, 0.4] | 3738 | 0.358 | 0.430 | 0.452 |
| (0.4, 0.5] | 6758 | 0.452 | 0.468 | 0.482 |
| (0.5, 0.6] | 5980 | 0.547 | 0.516 | 0.514 |
| (0.6, 0.7] | 2466 | 0.639 | 0.536 | 0.541 |
| (0.7, 1.0] | 542 | 0.750 | 0.565 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3457 | 0.473 | 0.489 | -1.6 pts |
| (-0.1, -0.05] | 3336 | 0.470 | 0.487 | -1.7 pts |
| (-0.05, 0.0] | 4638 | 0.479 | 0.489 | -1.0 pts |
| (0.0, 0.05] | 4268 | 0.486 | 0.494 | -0.8 pts |
| (0.05, 0.1] | 2835 | 0.489 | 0.496 | -0.6 pts |
| (0.1, 1.0] | 2294 | 0.504 | 0.493 | +1.1 pts |

Noise check: with 20828 props one standard error on a hit rate is about ±0.3 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
