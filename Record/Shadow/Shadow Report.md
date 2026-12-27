---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **15596** over 60 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2532 · market 0.2464 · blend 0.2461 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3552 | 0.501 | 0.496 | 0.460 | -2.5% |
| fg3m | 2753 | 0.490 | 0.486 | 0.457 | -1.8% |
| pts | 4775 | 0.486 | 0.498 | 0.456 | -4.4% |
| reb | 4516 | 0.476 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 869 | 0.252 | 0.449 | 0.464 |
| (0.3, 0.4] | 3421 | 0.359 | 0.455 | 0.463 |
| (0.4, 0.5] | 6040 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 4002 | 0.543 | 0.528 | 0.519 |
| (0.6, 0.7] | 1101 | 0.638 | 0.572 | 0.547 |
| (0.7, 1.0] | 163 | 0.733 | 0.583 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3170 | 0.480 | 0.496 | -1.6 pts |
| (-0.1, -0.05] | 3042 | 0.478 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 3905 | 0.481 | 0.493 | -1.2 pts |
| (0.0, 0.05] | 3121 | 0.495 | 0.491 | +0.4 pts |
| (0.05, 0.1] | 1520 | 0.498 | 0.490 | +0.8 pts |
| (0.1, 1.0] | 838 | 0.526 | 0.492 | +3.5 pts |

Noise check: with 15596 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NFL
Graded props: **3965** over 16 day(s). Over hit rate 0.510 vs market's average 0.495 vs model's 0.484.
Brier: model 0.2606 · market 0.2470 · blend 0.2472 → **model skill vs market -5.5%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| carries | 251 | 0.442 | 0.496 | 0.447 | -16.0% |
| rec_yds | 1810 | 0.525 | 0.500 | 0.490 | -1.2% |
| receptions | 1353 | 0.499 | 0.487 | 0.478 | -5.6% |
| rush_yds | 551 | 0.517 | 0.499 | 0.496 | -14.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 328 | 0.236 | 0.488 | 0.468 |
| (0.3, 0.4] | 731 | 0.356 | 0.477 | 0.482 |
| (0.4, 0.5] | 1131 | 0.452 | 0.496 | 0.494 |
| (0.5, 0.6] | 1047 | 0.547 | 0.512 | 0.502 |
| (0.6, 0.7] | 487 | 0.645 | 0.559 | 0.508 |
| (0.7, 1.0] | 241 | 0.761 | 0.593 | 0.522 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 976 | 0.508 | 0.496 | +1.2 pts |
| (-0.1, -0.05] | 543 | 0.470 | 0.497 | -2.8 pts |
| (-0.05, 0.0] | 651 | 0.495 | 0.497 | -0.2 pts |
| (0.0, 0.05] | 582 | 0.498 | 0.495 | +0.3 pts |
| (0.05, 0.1] | 467 | 0.563 | 0.496 | +6.8 pts |
| (0.1, 1.0] | 746 | 0.529 | 0.490 | +3.9 pts |

Noise check: with 3965 props one standard error on a hit rate is about ±0.8 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

## NBA matchup engine v1 (context vs market)
Graded props: **20287** over 56 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.479.
Brier: model 0.2537 · market 0.2454 · blend 0.2456 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4666 | 0.496 | 0.494 | 0.483 | -2.4% |
| points | 5875 | 0.484 | 0.501 | 0.485 | -5.2% |
| rebounds | 5369 | 0.471 | 0.488 | 0.486 | -3.5% |
| threes | 4377 | 0.478 | 0.478 | 0.458 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1283 | 0.233 | 0.410 | 0.430 |
| (0.3, 0.4] | 3621 | 0.358 | 0.431 | 0.451 |
| (0.4, 0.5] | 6579 | 0.452 | 0.468 | 0.482 |
| (0.5, 0.6] | 5861 | 0.547 | 0.515 | 0.513 |
| (0.6, 0.7] | 2415 | 0.639 | 0.536 | 0.541 |
| (0.7, 1.0] | 527 | 0.750 | 0.565 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3318 | 0.472 | 0.489 | -1.7 pts |
| (-0.1, -0.05] | 3251 | 0.471 | 0.487 | -1.6 pts |
| (-0.05, 0.0] | 4522 | 0.480 | 0.489 | -0.9 pts |
| (0.0, 0.05] | 4171 | 0.485 | 0.494 | -0.9 pts |
| (0.05, 0.1] | 2786 | 0.488 | 0.496 | -0.8 pts |
| (0.1, 1.0] | 2239 | 0.505 | 0.493 | +1.2 pts |

Noise check: with 20287 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
