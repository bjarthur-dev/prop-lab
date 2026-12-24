---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **15455** over 58 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.459.
Brier: model 0.2532 · market 0.2464 · blend 0.2460 → **model skill vs market -2.8%**, blend skill +0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3509 | 0.500 | 0.496 | 0.460 | -2.5% |
| fg3m | 2753 | 0.490 | 0.486 | 0.457 | -1.8% |
| pts | 4720 | 0.486 | 0.498 | 0.456 | -4.4% |
| reb | 4473 | 0.477 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 866 | 0.252 | 0.450 | 0.464 |
| (0.3, 0.4] | 3385 | 0.359 | 0.455 | 0.463 |
| (0.4, 0.5] | 5987 | 0.451 | 0.466 | 0.485 |
| (0.5, 0.6] | 3960 | 0.543 | 0.528 | 0.519 |
| (0.6, 0.7] | 1094 | 0.638 | 0.572 | 0.547 |
| (0.7, 1.0] | 163 | 0.733 | 0.583 | 0.559 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3139 | 0.480 | 0.496 | -1.6 pts |
| (-0.1, -0.05] | 3013 | 0.479 | 0.493 | -1.4 pts |
| (-0.05, 0.0] | 3875 | 0.480 | 0.493 | -1.3 pts |
| (0.0, 0.05] | 3093 | 0.495 | 0.491 | +0.4 pts |
| (0.05, 0.1] | 1506 | 0.497 | 0.490 | +0.7 pts |
| (0.1, 1.0] | 829 | 0.527 | 0.492 | +3.5 pts |

Noise check: with 15455 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **19799** over 54 day(s). Over hit rate 0.483 vs market's average 0.491 vs model's 0.480.
Brier: model 0.2538 · market 0.2455 · blend 0.2457 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4562 | 0.496 | 0.494 | 0.483 | -2.3% |
| points | 5735 | 0.485 | 0.501 | 0.486 | -5.3% |
| rebounds | 5239 | 0.471 | 0.488 | 0.486 | -3.4% |
| threes | 4263 | 0.480 | 0.478 | 0.458 | -1.9% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1247 | 0.233 | 0.411 | 0.430 |
| (0.3, 0.4] | 3506 | 0.358 | 0.431 | 0.451 |
| (0.4, 0.5] | 6397 | 0.453 | 0.471 | 0.482 |
| (0.5, 0.6] | 5746 | 0.547 | 0.513 | 0.513 |
| (0.6, 0.7] | 2379 | 0.639 | 0.537 | 0.541 |
| (0.7, 1.0] | 523 | 0.750 | 0.568 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3206 | 0.473 | 0.489 | -1.6 pts |
| (-0.1, -0.05] | 3144 | 0.471 | 0.487 | -1.6 pts |
| (-0.05, 0.0] | 4416 | 0.481 | 0.489 | -0.8 pts |
| (0.0, 0.05] | 4080 | 0.484 | 0.494 | -1.0 pts |
| (0.05, 0.1] | 2742 | 0.487 | 0.496 | -0.9 pts |
| (0.1, 1.0] | 2211 | 0.507 | 0.493 | +1.4 pts |

Noise check: with 19799 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
