# What makes a DraftKings pick strong?

23,326 NBA props over 62 days, first look of the day. Built by `engine/study_strength.py` (trust), `engine/study_pairs.py` (same-game pairs). 12/31/2026.

**Short answer**
- **How many other books have the line matters.** With 7+ the others were right about 95% of the gap, with 2 only about 64%.
- **Whether books have left DK's line matters most.** Every book still on it: 91%. Under half: 40%.
- **Tight against spread out hardly matters.** For gaps of 2+ points: 6+ books tight 96%, spread 93%; 4-5 books 82% and 76%; 2-3 books 80% and 74%. Tight is a little better each time, but the ranges overlap. So 7 spread-out books beat 5 tight ones.
- **Points and PRA gaps are less real (73%) than threes (95%), rebounds and assists (86%).**
- Same-game pairs of different players are close to independent (teammates -0.006, opponents -0.003). Best small ones: one player's assists with a teammate's points or threes (+0.04). So the best SGP pair is the two strongest props, and any cut DraftKings takes is pure cost.

"Trust by movement" is not a result: it asks who moved toward whom by the last look. Box-score results agree in direction but are very noisy.

**Strength score** = (value + 8%) / 10% x (trust - 30%) / 60%, each held between 0 and 1, times 100. Formula written once, not tuned. Trust numbers came from the other half of the season.

| score | props a day | hit | fair said | return, no boost | 90% range | with 30% boost |
|---|---:|---:|---:|---:|---|---:|
| 85+ | 17 | 50.9% | 50.9% | +1.9% | -3 to +8 | +17.2% |
| 70-85 | 27 | 50.2% | 51.6% | -3.0% | -7 to +1 | +11.0% |
| 55-70 | 51 | 51.1% | 51.9% | -3.3% | -6 to 0 | +10.3% |
| 40-55 | 84 | 52.4% | 52.3% | -2.5% | -5 to 0 | +11.0% |
| 25-40 | 105 | 51.7% | 52.2% | -5.0% | -6 to -3 | +8.0% |
| 10-25 | 94 | 50.9% | 51.1% | -5.7% | -7 to -4 | +7.3% |
| under 10 | 371 | 48.7% | 48.3% | -8.7% | -10 to -8 | +4.1% |

Top 3 a day by score with a 30% boost: +18.5% (range +3 to +33, 186 picks); old ranking +5.0%. Top 10: +14.8% against +12.3%. Top 25: +10.9% against +9.0%. The gain is consistent but small samples; expect less.

### All props

| group         |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result    |
|:--------------|--------:|:-------------------|:-------------------|:--------------------|:-------------------|
| all           |   23326 | 57%                | 10%                | 85% (82% to 88%)    | 68% (31% to 104%)  |
| gap 2+ points |    3447 | 59%                | 11%                | 85% (81% to 89%)    | 72% (24% to 121%)  |
| gap 3+ points |     784 | 65%                | 11%                | 85% (80% to 91%)    | 56% (-40% to 150%) |

### How many other books have DK's exact line

| group   |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result    |
|:--------|--------:|:-------------------|:-------------------|:--------------------|:-------------------|
| 2 to 2  |    2160 | 44%                | 25%                | 64% (49% to 78%)    | 77% (-61% to 195%) |
| 3 to 3  |    2987 | 46%                | 17%                | 74% (64% to 82%)    | 16% (-79% to 105%) |
| 4 to 4  |    4132 | 53%                | 17%                | 76% (70% to 81%)    | 136% (39% to 229%) |
| 5 to 5  |    4768 | 56%                | 11%                | 83% (77% to 91%)    | 42% (-37% to 128%) |
| 6 to 6  |    4849 | 62%                | 5%                 | 92% (88% to 96%)    | -16% (-95% to 59%) |
| 7 to 9  |    4430 | 65%                | 3%                 | 95% (91% to 99%)    | 158% (64% to 247%) |

### How spread out the others are (standard deviation of their fair chances)

| group               |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result     |
|:--------------------|--------:|:-------------------|:-------------------|:--------------------|:--------------------|
| tightest quarter    |    5832 | 54%                | 10%                | 84% (79% to 90%)    | 108% (15% to 200%)  |
| second              |    5831 | 58%                | 9%                 | 86% (81% to 92%)    | -23% (-100% to 55%) |
| third               |    5831 | 55%                | 14%                | 80% (74% to 87%)    | 49% (-40% to 126%)  |
| most spread quarter |    5832 | 59%                | 9%                 | 87% (83% to 91%)    | 124% (57% to 188%)  |

### The question: few and tight against many and spread, gap 2+ points

| group             |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result      |
|:------------------|--------:|:-------------------|:-------------------|:--------------------|:---------------------|
| 2-3 books, tight  |     270 | 53%                | 13%                | 80% (65% to 96%)    | 109% (-136% to 332%) |
| 2-3 books, spread |     418 | 51%                | 18%                | 74% (61% to 86%)    | -9% (-147% to 126%)  |
| 4-5 books, tight  |     380 | 58%                | 13%                | 82% (71% to 95%)    | 25% (-129% to 176%)  |
| 4-5 books, spread |     911 | 55%                | 17%                | 76% (68% to 84%)    | 100% (-27% to 215%)  |
| 6+ books, tight   |     427 | 65%                | 3%                 | 96% (85% to 106%)   | -71% (-229% to 105%) |
| 6+ books, spread  |    1041 | 65%                | 5%                 | 93% (89% to 97%)    | 144% (47% to 240%)   |

### Is every other book on the same side of DK?

| group                       |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result     |
|:----------------------------|--------:|:-------------------|:-------------------|:--------------------|:--------------------|
| yes, gap 2+                 |    3131 | 60%                | 10%                | 85% (82% to 89%)    | 66% (21% to 115%)   |
| no, gap 2+                  |     316 | 48%                | 12%                | 80% (64% to 99%)    | 159% (-10% to 332%) |
| nearest book 1+ point away  |    2868 | 59%                | 13%                | 83% (79% to 86%)    | 79% (23% to 136%)   |
| nearest book 2+ points away |     555 | 69%                | 9%                 | 88% (82% to 95%)    | 58% (-62% to 155%)  |

### Share of books that have DK's line

| group       |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result     |
|:------------|--------:|:-------------------|:-------------------|:--------------------|:--------------------|
| under 50%   |    1120 | 26%                | 38%                | 40% (24% to 56%)    | 61% (-157% to 269%) |
| 50 to 80%   |    4372 | 34%                | 27%                | 56% (49% to 63%)    | -9% (-120% to 107%) |
| 80 to 99%   |    2357 | 46%                | 15%                | 75% (68% to 82%)    | -79% (-197% to 33%) |
| all of them |   15477 | 63%                | 6%                 | 91% (88% to 94%)    | 100% (51% to 142%)  |

### Pinnacle

| group        |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result   |
|:-------------|--------:|:-------------------|:-------------------|:--------------------|:------------------|
| has the line |    9240 | 56%                | 7%                 | 88% (85% to 91%)    | 73% (18% to 136%) |
| doesn't      |   14086 | 58%                | 13%                | 82% (78% to 87%)    | 61% (17% to 105%) |

### Market

| group                   |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result     |
|:------------------------|--------:|:-------------------|:-------------------|:--------------------|:--------------------|
| points                  |    5663 | 51%                | 18%                | 73% (69% to 77%)    | 17% (-51% to 93%)   |
| rebounds                |    5502 | 62%                | 10%                | 86% (80% to 92%)    | 41% (-28% to 105%)  |
| assists                 |    4354 | 59%                | 10%                | 86% (78% to 92%)    | 106% (29% to 180%)  |
| threes                  |    4370 | 58%                | 3%                 | 95% (88% to 101%)   | 117% (43% to 192%)  |
| points_rebounds_assists |    3437 | 46%                | 18%                | 73% (67% to 78%)    | 15% (-105% to 133%) |

### Hours before tip

| group   |   props | DK moved to them   | they moved to DK   | trust by movement   | trust by result    |
|:--------|--------:|:-------------------|:-------------------|:--------------------|:-------------------|
| 8+      |   10241 | 67%                | 10%                | 87% (83% to 91%)    | 78% (22% to 135%)  |
| 4 to 8  |   10758 | 48%                | 11%                | 81% (77% to 84%)    | 68% (2% to 136%)   |
| under 4 |    2327 | 44%                | 4%                 | 91% (67% to 108%)   | 19% (-92% to 131%) |
