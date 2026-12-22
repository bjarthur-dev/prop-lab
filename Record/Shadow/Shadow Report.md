---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **15200** over 56 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2531 · market 0.2463 · blend 0.2459 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3437 | 0.500 | 0.496 | 0.460 | -2.4% |
| fg3m | 2753 | 0.490 | 0.486 | 0.457 | -1.8% |
| pts | 4601 | 0.485 | 0.498 | 0.456 | -4.5% |
| reb | 4409 | 0.476 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 856 | 0.251 | 0.453 | 0.464 |
| (0.3, 0.4] | 3329 | 0.359 | 0.453 | 0.463 |
| (0.4, 0.5] | 5873 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 3901 | 0.543 | 0.527 | 0.519 |
| (0.6, 0.7] | 1080 | 0.638 | 0.574 | 0.547 |
| (0.7, 1.0] | 161 | 0.733 | 0.584 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3091 | 0.480 | 0.496 | -1.6 pts |
| (-0.1, -0.05] | 2955 | 0.479 | 0.493 | -1.4 pts |
| (-0.05, 0.0] | 3809 | 0.478 | 0.493 | -1.5 pts |
| (0.0, 0.05] | 3050 | 0.494 | 0.491 | +0.3 pts |
| (0.05, 0.1] | 1476 | 0.498 | 0.490 | +0.8 pts |
| (0.1, 1.0] | 819 | 0.526 | 0.492 | +3.4 pts |

Noise check: with 15200 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **18847** over 52 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2538 · market 0.2454 · blend 0.2456 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4344 | 0.495 | 0.494 | 0.483 | -2.3% |
| points | 5457 | 0.484 | 0.500 | 0.487 | -5.4% |
| rebounds | 4994 | 0.472 | 0.488 | 0.487 | -3.5% |
| threes | 4052 | 0.479 | 0.479 | 0.459 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1200 | 0.233 | 0.412 | 0.431 |
| (0.3, 0.4] | 3308 | 0.358 | 0.428 | 0.451 |
| (0.4, 0.5] | 6067 | 0.453 | 0.470 | 0.482 |
| (0.5, 0.6] | 5476 | 0.547 | 0.514 | 0.513 |
| (0.6, 0.7] | 2294 | 0.639 | 0.536 | 0.541 |
| (0.7, 1.0] | 501 | 0.750 | 0.567 | 0.542 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3039 | 0.471 | 0.488 | -1.7 pts |
| (-0.1, -0.05] | 2976 | 0.471 | 0.488 | -1.7 pts |
| (-0.05, 0.0] | 4184 | 0.481 | 0.489 | -0.7 pts |
| (0.0, 0.05] | 3877 | 0.485 | 0.494 | -0.9 pts |
| (0.05, 0.1] | 2637 | 0.485 | 0.495 | -1.0 pts |
| (0.1, 1.0] | 2134 | 0.508 | 0.493 | +1.5 pts |

Noise check: with 18847 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
