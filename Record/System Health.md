---
tags: [system, health]
---

# System health (2026-12-31 03:57 ET)

Written by `engine/health.py` each morning. Fix STALE rows before trusting a card.

| feed | age | limit | status |
|---|---:|---:|---|
| results (box scores) | 0.6 d | 1.5 d | ok |
| odds board | 0.5 d | 1.5 d | ok |
| odds pregame | 0.4 d | 1.5 d | ok |
| NBA game logs (cloud: API-NBA + morning gap fill) | 2.0 d | 2.5 d | ok |
| NBA matchup context (laptop, optional) | 59.6 d | 14 d | **STALE** |
| NFL data (nflverse) | 1.6 d | 8 d | ok |

## Odds API credits

Lowest key seen today: 6681 left of 500 (about -199/day on that key). 1 days until the 1st reset. Three keys x 500 = 1,500 a month, about 50/day sustainable.

## Problems

- NBA matchup context (laptop, optional): optional: run update_nba_context.bat when the laptop is on (context is WHY-text only; picks do not depend on it, System/Lessons.md #4)
