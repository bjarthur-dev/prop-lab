---
tags: [system, health]
---

# System health (2026-12-10 08:26 ET)

Written by `engine/health.py` each morning. Fix STALE rows before trusting a card.

| feed | age | limit | status |
|---|---:|---:|---|
| results (box scores) | 0.0 d | 1.5 d | ok |
| odds board | 0.3 d | 1.5 d | ok |
| odds pregame | 1.6 d | 1.5 d | **STALE** |
| NBA game logs (cloud: API-NBA + morning gap fill) | 2.0 d | 2.5 d | ok |
| NBA matchup context (laptop, optional) | 3.7 d | 14 d | ok |
| NFL data (nflverse) | 1.6 d | 8 d | ok |

## Odds API credits

Lowest key seen today: 17994 left of 500 (about -1749/day on that key). 22 days until the 1st reset. Three keys x 500 = 1,500 a month, about 50/day sustainable.

## Problems

- odds pregame: check odds.yml pregame tag
