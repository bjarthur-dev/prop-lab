---
tags: [record, live]
---

# Live results by method (real money)

Written by `engine/live_report.py` each morning. Tool costs come from `Record/expenses.csv`.

**277 settled bets, staked $1084.60, profit $+264.73 (ROI +24.4%). Tool costs $60.00. Net after tools $+204.73.** Bankroll now $97.28.

| method | bets | won | staked | profit | ROI |
|---|---:|---:|---:|---:|---:|
| hedge | 1 | 0 | $16.38 | $-16.38 | -100% |
| long shot | 33 | 6 | $84.81 | $+160.89 | +190% |
| mid | 148 | 40 | $343.46 | $+94.00 | +27% |
| safe | 95 | 36 | $639.95 | $+26.22 | +4% |
| no boost (all tiers) | 171 | 48 | $703.48 | $+9.29 | +1% |
| boosted (all tiers) | 106 | 34 | $381.12 | $+255.44 | +67% |

| date | bets | profit | running |
|---|---:|---:|---:|
| 2026-10-26 | 1 | $+0.00 | $+0.00 |
| 2026-10-27 | 1 | $-5.00 | $-5.00 |
| 2026-10-28 | 1 | $-5.00 | $-10.00 |
| 2026-10-31 | 6 | $+0.14 | $-9.86 |
| 2026-11-01 | 5 | $+94.67 | $+84.81 |
| 2026-11-02 | 2 | $-4.00 | $+80.81 |
| 2026-11-04 | 2 | $-16.81 | $+64.00 |
| 2026-11-05 | 5 | $+53.67 | $+117.67 |
| 2026-11-06 | 3 | $-25.00 | $+92.67 |
| 2026-11-07 | 12 | $-9.18 | $+83.49 |
| 2026-11-08 | 7 | $-29.00 | $+54.49 |
| 2026-11-09 | 27 | $-3.44 | $+51.05 |
| 2026-11-10 | 4 | $+10.05 | $+61.10 |
| 2026-11-11 | 3 | $+1.75 | $+62.85 |
| 2026-11-12 | 10 | $-10.93 | $+51.92 |
| 2026-11-13 | 4 | $+32.60 | $+84.52 |
| 2026-11-14 | 5 | $+37.58 | $+122.10 |
| 2026-11-15 | 8 | $+17.12 | $+139.22 |
| 2026-11-16 | 5 | $+1.96 | $+141.18 |
| 2026-11-17 | 5 | $+15.27 | $+156.45 |
| 2026-11-18 | 4 | $-11.73 | $+144.72 |
| 2026-11-19 | 5 | $-25.00 | $+119.72 |
| 2026-11-20 | 4 | $+41.15 | $+160.87 |
| 2026-11-21 | 5 | $-15.55 | $+145.32 |
| 2026-11-22 | 4 | $+27.83 | $+173.15 |
| 2026-11-23 | 6 | $-16.46 | $+156.69 |
| 2026-11-24 | 4 | $-4.50 | $+152.19 |
| 2026-11-27 | 2 | $+0.10 | $+152.29 |
| 2026-12-08 | 2 | $+0.69 | $+152.98 |
| 2026-12-10 | 2 | $+1.00 | $+153.98 |
| 2026-12-11 | 2 | $+0.93 | $+154.91 |
| 2026-12-12 | 11 | $+6.37 | $+161.28 |
| 2026-12-13 | 2 | $-0.42 | $+160.86 |
| 2026-12-14 | 1 | $-0.24 | $+160.62 |
| 2026-12-15 | 12 | $-9.75 | $+150.87 |
| 2026-12-16 | 3 | $+38.12 | $+188.99 |
| 2026-12-17 | 9 | $+16.41 | $+205.40 |
| 2026-12-18 | 15 | $+6.24 | $+211.64 |
| 2026-12-19 | 6 | $-0.75 | $+210.89 |
| 2026-12-20 | 2 | $-1.86 | $+209.03 |
| 2026-12-21 | 2 | $-4.84 | $+204.19 |
| 2026-12-22 | 2 | $-6.18 | $+198.01 |
| 2026-12-23 | 11 | $+18.99 | $+217.00 |
| 2026-12-24 | 3 | $-3.00 | $+214.00 |
| 2026-12-25 | 4 | $+12.63 | $+226.63 |
| 2026-12-26 | 16 | $+69.38 | $+296.01 |
| 2026-12-27 | 2 | $-1.76 | $+294.25 |
| 2026-12-28 | 1 | $-2.37 | $+291.88 |
| 2026-12-29 | 8 | $-5.25 | $+286.63 |
| 2026-12-30 | 2 | $-8.40 | $+278.23 |
| 2026-12-31 | 9 | $-13.50 | $+264.73 |

Without the single biggest win (2026-11-01, $+105.67) profit would be $+159.06: one long shot is carrying the record until the sample grows.

## Next upgrade gate

- Profit last 30 days $+112.44 vs tool costs this month $0.00.
- Odds API paid tier (~$30/mo, confirm price): buy only when the price-edge report shows mean CLV > 0 over 50+ legs, 30-day profit excluding the biggest win >= $60, and bankroll >= $150 (cost <= 15%, bankroll stays >= $60).
- Status: **not yet**

## Targets (tools cost $50/month = about $1.67/day)

| window | bets | profit | minus tools | target | status |
|---|---:|---:|---:|---:|---|
| last 7 days | 38 | $+38.10 | $+26.43 | $100 | behind |
| last 14 days | 68 | $+53.09 | $+29.76 | $100 | behind |

## Tax tracker 2027 (not tax advice; confirm with a tax pro)

- Gross winnings (sum of winning bets' profit): **$0.00**; losses: $-0.00; net: $+0.00.
- Indiana 2.95% + county tax applies to gross winnings (no loss deduction for casual bettors): about $0.00 at ~4.5% combined.
- Federal: winnings are income; losses count only if you itemize (capped at 90% of winnings from 2026). Suggested set-aside: ~15-20% of gross winnings = $0.00-$0.00.
- DraftKings issues a W-2G only for a single win of $2,000+ at 300-to-1 or longer; smaller wins are still taxable. Download DK's annual win/loss statement in January.
