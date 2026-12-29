---
tags: [record, shadow]
---

# Shadow grading: every priced prop vs result and market

Written by `engine/shadow.py` (morning settlement runs it). Rules §9 uses this to decide when the model-health gate relaxes and when NFL/MLB go live.

## NBA
Graded props: **16147** over 62 day(s). Over hit rate 0.487 vs market's average 0.493 vs model's 0.460.
Brier: model 0.2530 · market 0.2462 · blend 0.2462 → **model skill vs market -2.7%**, blend skill +0.0% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| ast | 3670 | 0.501 | 0.496 | 0.461 | -2.5% |
| fg3m | 2871 | 0.487 | 0.486 | 0.457 | -1.7% |
| pts | 4937 | 0.487 | 0.498 | 0.457 | -4.3% |
| reb | 4669 | 0.475 | 0.489 | 0.464 | -1.8% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 882 | 0.252 | 0.450 | 0.464 |
| (0.3, 0.4] | 3522 | 0.359 | 0.453 | 0.462 |
| (0.4, 0.5] | 6280 | 0.451 | 0.465 | 0.485 |
| (0.5, 0.6] | 4155 | 0.543 | 0.529 | 0.519 |
| (0.6, 0.7] | 1136 | 0.637 | 0.572 | 0.547 |
| (0.7, 1.0] | 172 | 0.733 | 0.587 | 0.560 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3232 | 0.481 | 0.496 | -1.5 pts |
| (-0.1, -0.05] | 3147 | 0.477 | 0.493 | -1.5 pts |
| (-0.05, 0.0] | 4071 | 0.481 | 0.493 | -1.1 pts |
| (0.0, 0.05] | 3255 | 0.493 | 0.491 | +0.2 pts |
| (0.05, 0.1] | 1581 | 0.499 | 0.490 | +0.9 pts |
| (0.1, 1.0] | 861 | 0.527 | 0.492 | +3.6 pts |

Noise check: with 16147 props one standard error on a hit rate is about ±0.4 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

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
Graded props: **21049** over 58 day(s). Over hit rate 0.482 vs market's average 0.491 vs model's 0.478.
Brier: model 0.2537 · market 0.2453 · blend 0.2455 → **model skill vs market -3.4%**, blend skill -0.1% (positive = better than the market).

| market | n | over hit | market p | model p | model skill vs mkt |
|---|---:|---:|---:|---:|---:|
| assists | 4839 | 0.497 | 0.494 | 0.482 | -2.3% |
| points | 6104 | 0.485 | 0.501 | 0.484 | -5.3% |
| rebounds | 5568 | 0.469 | 0.488 | 0.486 | -3.6% |
| threes | 4538 | 0.477 | 0.478 | 0.457 | -1.7% |

Model calibration (P(over)):

| model p bin | n | predicted | actual | market p |
|---|---:|---:|---:|---:|
| (0.0, 0.3] | 1354 | 0.233 | 0.412 | 0.431 |
| (0.3, 0.4] | 3781 | 0.358 | 0.430 | 0.451 |
| (0.4, 0.5] | 6839 | 0.453 | 0.468 | 0.482 |
| (0.5, 0.6] | 6035 | 0.547 | 0.515 | 0.514 |
| (0.6, 0.7] | 2492 | 0.639 | 0.537 | 0.541 |
| (0.7, 1.0] | 547 | 0.749 | 0.565 | 0.541 |

Does disagreeing with the market pay? (over hit vs market p, by model−market gap)

| gap bin | n | over hit | market p | hit − market |
|---|---:|---:|---:|---:|
| (-1.0, -0.1] | 3489 | 0.472 | 0.489 | -1.7 pts |
| (-0.1, -0.05] | 3383 | 0.470 | 0.487 | -1.7 pts |
| (-0.05, 0.0] | 4688 | 0.479 | 0.489 | -1.0 pts |
| (0.0, 0.05] | 4304 | 0.486 | 0.494 | -0.8 pts |
| (0.05, 0.1] | 2865 | 0.489 | 0.495 | -0.6 pts |
| (0.1, 1.0] | 2320 | 0.503 | 0.493 | +1.0 pts |

Noise check: with 21049 props one standard error on a hit rate is about ±0.3 pts (game clustering makes it larger). Need ~1,500+ graded props before trusting a 2-pt difference.

(price-edge grading failed: 'DataFrame' object has no attribute 'over')

(steam grading failed: 'DataFrame' object has no attribute 'over')
