# NFL engine v1 — 2026-11-30

Priced 82 sides; 0 PAPER, 19 WATCH.

| player            | key            | market     |   line | side   | book       |   price |   mean |   median |   p_model |   p_market |   p_blend |   break_even |   shrunk_edge_pts |   model_vs_market_pts | decision   |   why |
|:------------------|:---------------|:-----------|-------:|:-------|:-----------|--------:|-------:|---------:|----------:|-----------:|----------:|-------------:|------------------:|----------------------:|:-----------|------:|
| Bucky Irving      | B.Irving|TB    | carries    |   18.5 | under  | draftkings |    -123 |   16.2 |     16   |     0.665 |      0.521 |     0.557 |        0.552 |               4.5 |                  14.4 | WATCH      |   nan |
| Bucky Irving      | B.Irving|TB    | rush_yds   |   83.5 | under  | draftkings |    -113 |   67.2 |     62.7 |     0.718 |      0.5   |     0.555 |        0.531 |               7.5 |                  21.8 | WATCH      |   nan |
| Chris Godwin      | C.Godwin|TB    | rec_yds    |   24.5 | over   | draftkings |    -110 |   33.3 |     28.3 |     0.564 |      0.493 |     0.511 |        0.524 |               1.6 |                   7.1 | WATCH      |   nan |
| Chris Godwin      | C.Godwin|TB    | receptions |    2.5 | over   | draftkings |    -132 |    3.3 |      3   |     0.612 |      0.531 |     0.551 |        0.569 |               1.7 |                   8.2 | WATCH      |   nan |
| Chuba Hubbard     | C.Hubbard|CAR  | rec_yds    |   18.5 | under  | draftkings |    -107 |   20.1 |     14.8 |     0.576 |      0.496 |     0.516 |        0.517 |               2.4 |                   8   | WATCH      |   nan |
| Chuba Hubbard     | C.Hubbard|CAR  | receptions |    2.5 | under  | draftkings |     117 |    2.3 |      2   |     0.608 |      0.434 |     0.478 |        0.461 |               5.9 |                  17.4 | WATCH      |   nan |
| Cade Otton        | C.Otton|TB     | receptions |    2.5 | over   | draftkings |    -130 |    3.2 |      3   |     0.604 |      0.54  |     0.556 |        0.565 |               1.6 |                   6.5 | WATCH      |   nan |
| Jalen Coker       | J.Coker|CAR    | rec_yds    |   44.5 | under  | draftkings |    -110 |   40.4 |     34.6 |     0.626 |      0.492 |     0.525 |        0.524 |               4.1 |                  13.4 | WATCH      |   nan |
| Jalen Coker       | J.Coker|CAR    | receptions |    3.5 | under  | draftkings |    -107 |    3.4 |      3   |     0.571 |      0.48  |     0.503 |        0.517 |               2.2 |                   9.1 | WATCH      |   nan |
| John Metchie III  | J.Metchie|CAR  | rec_yds    |    7.5 | over   | draftkings |    -116 |   19.2 |     14.3 |     0.658 |      0.506 |     0.544 |        0.537 |               4.9 |                  15.2 | WATCH      |   nan |
| John Metchie III  | J.Metchie|CAR  | receptions |    1.5 | over   | draftkings |     156 |    2   |      2   |     0.549 |      0.361 |     0.408 |        0.391 |               6.3 |                  18.8 | WATCH      |   nan |
| Kenny Gainwell    | K.Gainwell|TB  | rec_yds    |   16.5 | over   | draftkings |    -114 |   26.5 |     21.8 |     0.603 |      0.51  |     0.533 |        0.533 |               2.8 |                   9.3 | WATCH      |   nan |
| Kenny Gainwell    | K.Gainwell|TB  | receptions |    2.5 | over   | draftkings |     110 |    3.3 |      3   |     0.607 |      0.445 |     0.486 |        0.476 |               5.2 |                  16.2 | WATCH      |   nan |
| Ted Hurst III     | T.Hurst|TB     | receptions |    1.5 | over   | draftkings |    -158 |    2.6 |      2   |     0.709 |      0.58  |     0.612 |        0.612 |               3.9 |                  12.9 | WATCH      |   nan |
| Tez Johnson       | T.Johnson|TB   | rec_yds    |   11.5 | over   | draftkings |    -108 |   24.7 |     18.4 |     0.623 |      0.48  |     0.515 |        0.519 |               4.1 |                  14.3 | WATCH      |   nan |
| Tez Johnson       | T.Johnson|TB   | receptions |    1.5 | over   | draftkings |     181 |    1.9 |      2   |     0.542 |      0.344 |     0.393 |        0.356 |               7.4 |                  19.8 | WATCH      |   nan |
| Tetairoa McMillan | T.McMillan|CAR | receptions |    4.5 | under  | draftkings |     107 |    4.5 |      4   |     0.541 |      0.459 |     0.48  |        0.483 |               2.3 |                   8.2 | WATCH      |   nan |
| Tommy Tremble     | T.Tremble|CAR  | rec_yds    |   21.5 | under  | draftkings |    -113 |   19.7 |     14.8 |     0.63  |      0.5   |     0.532 |        0.531 |               4   |                  13   | WATCH      |   nan |
| Tommy Tremble     | T.Tremble|CAR  | receptions |    2.5 | under  | draftkings |    -146 |    2   |      2   |     0.679 |      0.569 |     0.597 |        0.593 |               3.4 |                  11   | WATCH      |   nan |

## N1 trigger candidates (RB/TE rec yds ≤ 24.5)
| player        |   line | book        |   over |   under |
|:--------------|-------:|:------------|-------:|--------:|
| C.Hubbard|CAR |   18.5 | draftkings  |   -117 |    -107 |
| B.Irving|TB   |   16.5 | draftkings  |   -115 |    -109 |
| K.Gainwell|TB |   16.5 | draftkings  |   -114 |    -110 |
| K.Gainwell|TB |   15.5 | fanduel     |   -113 |    -113 |
| C.Hubbard|CAR |   17.5 | fanduel     |   -113 |    -113 |
| B.Irving|TB   |   16.5 | fanduel     |   -113 |    -113 |
| C.Hubbard|CAR |   17.5 | betrivers   |   -121 |    -110 |
| K.Gainwell|TB |   17.5 | betrivers   |   -120 |    -110 |
| B.Irving|TB   |   18.5 | betrivers   |   -118 |    -113 |
| C.Hubbard|CAR |   18.5 | betonlineag |   -118 |    -110 |
| B.Irving|TB   |   15.5 | betonlineag |   -118 |    -110 |
| K.Gainwell|TB |   14.5 | betonlineag |   -108 |    -120 |
| B.Irving|TB   |   17.5 | betmgm      |   -115 |    -115 |
| K.Gainwell|TB |   16.5 | betmgm      |   -120 |    -110 |
| C.Hubbard|CAR |   17.5 | betmgm      |   -120 |    -110 |
| B.Irving|TB   |   17.5 | pinnacle    |    104 |    -126 |
| C.Hubbard|CAR |   18.5 | pinnacle    |   -110 |    -110 |
| K.Gainwell|TB |   15.5 | pinnacle    |   -108 |    -112 |
| B.Irving|TB   |   17.5 | espnbet     |   -105 |    -125 |
| C.Hubbard|CAR |   19.5 | espnbet     |    100 |    -130 |
