# Can a trained model predict crypto?

Built by `engine/study_ai_predict.py`. Rules were fixed before running; every test period is after its training data.

## B. Against the market price (11,651 checks, 2026-12-05 to 2026-12-28, trained on earlier days only)

| forecaster | error (lower is better) | trades when it disagrees by 3+ | profit per $1, no boost | 90% range | same, 40% boost | 90% range |
|---|---:|---:|---:|---|---:|---|
| market price | 0.1815 | - | - | - | - | - |
| simple model | 0.1840 | 3,821 | -7.7% | -12% to -3% | +7.9% | +2% to +14% |
| bigger model | 0.1844 | 4,963 | -16.8% | -21% to -13% | +1.8% | -3% to +7% |
| half model, half market | 0.1824 | 1,550 | -12.5% | -20% to -7% | +5.8% | -3% to +12% |

With a 40% boost near 50/50: either side, no model +9.1%; letting the model pick the side +6.2% (3,442 trades, range +2% to +10%).

## A. Calling the direction from the chart (3 years)

| coin | looks ahead | test calls | simple model right | bigger model right | 90% range | its most confident 10% | verdict |
|---|---|---:|---:|---:|---|---:|---|
| BTC | 15 min | 69,926 | 51.7% | 51.8% | 51.5% to 52.1% | 54.7% | beats a coin |
| BTC | 60 min | 17,479 | 51.7% | 51.7% | 51.1% to 52.2% | 54.2% | beats a coin |
| BTC | 240 min | 4,367 | 51.6% | 51.5% | 50.4% to 52.7% | 53.5% | beats a coin |
| ETH | 15 min | 69,922 | 52.4% | 52.4% | 52.1% to 52.7% | 54.7% | beats a coin |
| ETH | 60 min | 17,478 | 52.0% | 51.4% | 50.8% to 52.1% | 55.4% | beats a coin |
| ETH | 240 min | 4,365 | 52.1% | 53.5% | 52.2% to 54.8% | 53.1% | beats a coin |

DraftKings-like cost needs about 54% right to break even with no boost.


## C. Does the 3-year chart model pick a better side of real contracts?

Trained before 11/20, tested 11/21 on. Added after seeing A, so treat it as exploratory (`engine/study_ai_side.py`).

```
18500 5575 days 38
does the chart signal add to the price? up-signal vs (result - price): corr 0.005
all near 50/50 | boost 0 | n 5575 | model side -7.5% (-11% to -4%) | either side -7.7% | gain from model range -3.2% to +3.4%
all near 50/50 | boost 0.4 | n 5575 | model side +9.6% (+5% to +14%) | either side +9.2% | gain from model range -3.7% to +4.2%
model's most confident 20% | boost 0 | n 1115 | model side -3.7% (-10% to +3%) | either side -8.0% | gain from model range -2.1% to +10.9%
model's most confident 20% | boost 0.4 | n 1115 | model side +14.0% (+6% to +22%) | either side +8.8% | gain from model range -2.3% to +13.1%
```
