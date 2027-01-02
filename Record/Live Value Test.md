# Live value test

Rebuilt 2027-01-01 by `engine/study_live_value.py`. In-game DraftKings prices saved this season, matched to the score at that moment, graded on final scores. 834 games, 2948 prices. Chances come from games the weights never saw.

| Group | Bets | Games | Said | Hit | Return per $1 | Give or take |
|---|---|---|---|---|---|---|
| Every live price | 5896 | 834 | 50.0% | 50.0% | -9.2% | 1.5% |
| Blend says -30% to -6% | 2730 | 801 | 43.8% | 44.5% | -9.3% | 2.9% |
| Blend says -6% to -4% | 1122 | 514 | 53.3% | 52.4% | -6.7% | 3.8% |
| Blend says -4% to -2% | 734 | 412 | 63.9% | 63.5% | -4.7% | 3.7% |
| Blend says -2% to +0% | 640 | 366 | 79.5% | 78.6% | -3.2% | 2.9% |
| Blend says +0% to +2% | 148 | 113 | 61.5% | 60.1% | +8.6% | 12.7% |
| Blend says +2% to +30% | 117 | 94 | 51.4% | 49.6% | -4.5% | 10.6% |
| Books alone say DraftKings is 2%+ too cheap | 519 | 300 | 51.6% | 49.1% | -4.6% | 6.3% |
| Books and our model both say too cheap | 413 | 241 | 54.6% | 55.0% | +1.5% | 6.9% |
| The same spots with a 30% boost | 413 | 241 | 54.6% | 55.0% | +15.4% | 8.1% |

- Fair price = DraftKings without its cut, moved 40% toward the other books and 10% toward our model.
- DraftKings' live prices run about 30 seconds behind the score in our feed.
- Our model alone does not beat DraftKings. It helps as a second opinion.
- No group is a proven profit without a boost until its return is at least twice its give or take.
