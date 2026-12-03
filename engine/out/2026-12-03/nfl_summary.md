# NFL engine v1 — 2026-12-03

Priced 112 sides; 0 PAPER, 10 WATCH.

| player             | market     |   line | decision   |   why | key          | side   | book       |   price |   mean |   median |   p_model |   p_market |   p_blend |   break_even |   shrunk_edge_pts |   model_vs_market_pts |
|:-------------------|:-----------|-------:|:-----------|------:|:-------------|:-------|:-----------|--------:|-------:|---------:|----------:|-----------:|----------:|-------------:|------------------:|----------------------:|
| Emmett Johnson     | carries    |    5.5 | WATCH      |   nan | E.Johnson|KC | over   | draftkings |    -131 |   12.8 |     12   |     0.916 |      0.528 |     0.625 |        0.567 |              13.9 |                  38.7 |
| Emmett Johnson     | rec_yds    |   15.5 | WATCH      |   nan | E.Johnson|KC | over   | draftkings |    -110 |   32.3 |     24.9 |     0.643 |      0.5   |     0.536 |        0.524 |               4.8 |                  14.3 |
| Emmett Johnson     | rush_yds   |   21.5 | WATCH      |   nan | E.Johnson|KC | over   | fanduel    |    -113 |   55.4 |     50.9 |     0.868 |      0.5   |     0.592 |        0.531 |              13.5 |                  36.8 |
| Emmett Johnson     | rush_yds   |   22.5 | WATCH      |   nan | E.Johnson|KC | over   | draftkings |    -113 |   55.4 |     50.9 |     0.858 |      0.496 |     0.586 |        0.531 |              13.1 |                  36.2 |
| Josh Downs         | rec_yds    |   36.5 | WATCH      |   nan | J.Downs|KC   | under  | draftkings |    -113 |   34.7 |     29.9 |     0.6   |      0.5   |     0.525 |        0.531 |               2.8 |                  10   |
| Kenneth Walker III | receptions |    2.5 | WATCH      |   nan | K.Walker|KC  | under  | draftkings |     109 |    2.5 |      2   |     0.562 |      0.471 |     0.494 |        0.478 |               3.3 |                   9.1 |
| Kenneth Walker III | rush_yds   |   60.5 | WATCH      |   nan | K.Walker|KC  | over   | fanduel    |    -113 |   71.6 |     67.1 |     0.577 |      0.5   |     0.519 |        0.531 |               1.9 |                   7.7 |
| Xavier Worthy      | rec_yds    |   17.5 | WATCH      |   nan | X.Worthy|KC  | over   | fanduel    |    -113 |   30.2 |     25   |     0.628 |      0.508 |     0.538 |        0.531 |               3.9 |                  12   |
| Xavier Worthy      | rec_yds    |   18.5 | WATCH      |   nan | X.Worthy|KC  | over   | draftkings |    -115 |   30.2 |     25   |     0.61  |      0.5   |     0.527 |        0.535 |               3   |                  11   |
| Xavier Worthy      | receptions |    2.5 | WATCH      |   nan | X.Worthy|KC  | over   | fanduel    |     148 |    2.8 |      2   |     0.5   |      0.387 |     0.415 |        0.403 |               3.9 |                  11.3 |

## N1 trigger candidates (RB/TE rec yds ≤ 24.5)
| player        |   line | book           |   over |   under |
|:--------------|-------:|:---------------|-------:|--------:|
| K.Williams|LA |   21.5 | draftkings     |   -113 |    -111 |
| K.Walker|KC   |   16.5 | draftkings     |   -111 |    -113 |
| B.Corum|LA    |   16.5 | draftkings     |   -109 |    -115 |
| E.Johnson|KC  |   15.5 | draftkings     |   -110 |    -114 |
| E.Johnson|KC  |   15.5 | williamhill_us |   -114 |    -114 |
| B.Corum|LA    |   16.5 | williamhill_us |   -110 |    -118 |
| K.Williams|LA |   20.5 | williamhill_us |   -117 |    -113 |
| K.Walker|KC   |   15.5 | williamhill_us |   -118 |    -110 |
| E.Johnson|KC  |   15.5 | fanduel        |   -113 |    -113 |
| K.Walker|KC   |   15.5 | fanduel        |   -113 |    -113 |
| B.Corum|LA    |   16.5 | fanduel        |   -113 |    -113 |
| K.Williams|LA |   20.5 | fanduel        |   -113 |    -113 |
| B.Corum|LA    |   16.5 | betonlineag    |   -112 |    -115 |
| E.Johnson|KC  |   15.5 | betonlineag    |   -114 |    -114 |
| K.Walker|KC   |   16.5 | betonlineag    |   -115 |    -112 |
| K.Williams|LA |   21.5 | betonlineag    |   -110 |    -118 |
| B.Corum|LA    |   15.5 | betrivers      |   -114 |    -117 |
| E.Johnson|KC  |   15.5 | betrivers      |   -115 |    -115 |
| K.Walker|KC   |   15.5 | betrivers      |   -117 |    -114 |
| K.Williams|LA |   19.5 | betrivers      |   -112 |    -120 |
| B.Corum|LA    |   16.5 | pinnacle       |   -110 |    -110 |
| E.Johnson|KC  |   15.5 | pinnacle       |   -113 |    -107 |
| K.Walker|KC   |   16.5 | pinnacle       |   -117 |    -113 |
| K.Williams|LA |   20.5 | pinnacle       |   -112 |    -108 |
| K.Williams|LA |   19.5 | espnbet        |   -130 |     100 |
| K.Walker|KC   |   17.5 | espnbet        |    100 |    -130 |
| E.Johnson|KC  |   15.5 | espnbet        |   -115 |    -115 |
| B.Corum|LA    |   15.5 | espnbet        |   -125 |    -105 |
| K.Walker|KC   |   16.5 | betmgm         |   -115 |    -115 |
| B.Corum|LA    |   14.5 | betmgm         |   -120 |    -111 |
| K.Williams|LA |   21.5 | betmgm         |   -105 |    -130 |
| E.Johnson|KC  |   15.5 | betmgm         |   -115 |    -115 |
| B.Corum|LA    |   16.5 | pick6          |   -137 |    -137 |
| K.Williams|LA |   21.5 | pick6          |   -137 |    -137 |
| E.Johnson|KC  |   15.5 | pick6          |   -137 |    -137 |
| K.Walker|KC   |   16.5 | pick6          |   -137 |    -137 |
