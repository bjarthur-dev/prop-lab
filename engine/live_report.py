"""Real-money results by method, after tool costs, plus the next-upgrade gate.
    python engine/live_report.py  -> Record/Live Report.md
Reads Record/bets.csv (decision == live, settled) and Record/expenses.csv (date,item,amount,notes).
Tiers by payout multiple: safe (<= 3x or singles), mid (3-8x), long shot (>= 8x), hedge (type live_hedge)."""
import os
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger
import pandas as pd

def tier(r):
    if str(r.type) == "live_hedge": return "hedge"
    m = r.payout_mult if pd.notna(r.payout_mult) else 0
    if r.type == "single" or m <= 3: return "safe"
    return "long shot" if m >= 8 else "mid"

def main():
    b = ledger.load_real(); b = b[b.result.isin(["win", "loss", "push", "refund"])].copy()
    b["profit"] = b.profit.fillna(0); b["tier"] = b.apply(tier, axis=1)
    b["boosted"] = b.notes.fillna("").str.contains("boost", case=False)
    ex = pd.read_csv("Record/expenses.csv") if os.path.exists("Record/expenses.csv") else pd.DataFrame(columns=["date", "item", "amount"])
    bk = open("Record/Bankroll.md").read()
    cur = float(bk.split("current_bankroll:")[1].split()[0])
    gross, staked, cost = b.profit.sum(), b.stake.sum(), ex.amount.sum()
    L = ["---", "tags: [record, live]", "---", "", "# Live results by method (real money)", "",
         "Written by `engine/live_report.py` each morning. Tool costs come from `Record/expenses.csv`.", "",
         f"**{len(b)} settled bets, staked ${staked:.2f}, profit ${gross:+.2f} (ROI {100*gross/max(staked,1):+.1f}%). "
         f"Tool costs ${cost:.2f}. Net after tools ${gross-cost:+.2f}.** Bankroll now ${cur:.2f}.", "",
         "| method | bets | won | staked | profit | ROI |", "|---|---:|---:|---:|---:|---:|"]
    for t, x in b.groupby("tier"):
        L.append(f"| {t} | {len(x)} | {int((x.result=='win').sum())} | ${x.stake.sum():.2f} | ${x.profit.sum():+.2f} | {100*x.profit.sum()/max(x.stake.sum(),.01):+.0f}% |")
    for flag, x in b.groupby("boosted"):
        L.append(f"| {'boosted' if flag else 'no boost'} (all tiers) | {len(x)} | {int((x.result=='win').sum())} | ${x.stake.sum():.2f} | ${x.profit.sum():+.2f} | {100*x.profit.sum()/max(x.stake.sum(),.01):+.0f}% |")
    L += ["", "| date | bets | profit | running |", "|---|---:|---:|---:|"]
    run = 0
    for d, x in b.groupby("date"):
        run += x.profit.sum(); L.append(f"| {d} | {len(x)} | ${x.profit.sum():+.2f} | ${run:+.2f} |")
    big = b.sort_values("profit", ascending=False).head(1)
    if len(big) and gross > 0:
        L += ["", f"Without the single biggest win ({big.date.iloc[0]}, ${big.profit.iloc[0]:+.2f}) profit would be "
              f"${gross-big.profit.iloc[0]:+.2f}: one long shot is carrying the record until the sample grows."]
    # upgrade gate (Bankroll.md funding rule)
    month = pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m")
    last30 = b[pd.to_datetime(b.date) >= pd.Timestamp.now() - pd.Timedelta(days=30)]
    mprofit = last30.profit.sum(); mcost = ex[ex.date.astype(str).str[:7] == month].amount.sum() if len(ex) else 0
    L += ["", "## Next upgrade gate", "",
          f"- Profit last 30 days ${mprofit:+.2f} vs tool costs this month ${mcost:.2f}.",
          "- Odds API paid tier (~$30/mo, confirm price): buy only when the price-edge report shows mean CLV > 0 over 50+ legs, "
          "30-day profit excluding the biggest win >= $60, and bankroll >= $150 (cost <= 15%, bankroll stays >= $60)."]
    ok = mprofit - (b.sort_values('profit').profit.iloc[-1] if len(b) else 0) >= 60 and cur >= 150
    L.append(f"- Status: **{'PASSES: check CLV, then buy' if ok else 'not yet'}**")
    # profit targets (user 2026-11-06): cover $50/month of tools; >= $100 profit per 2 weeks, aim $100/week (~$20/day)
    now = pd.Timestamp.now()
    def window(days):
        w = b[pd.to_datetime(b.date) > now - pd.Timedelta(days=days)]
        return w.profit.sum(), len(w)
    L += ["", "## Targets (tools cost $50/month = about $1.67/day)", "", "| window | bets | profit | minus tools | target | status |", "|---|---:|---:|---:|---:|---|"]
    for days, tgt in [(7, 100), (14, 100)]:
        pr, n = window(days); net = pr - 50 / 30 * days
        L.append(f"| last {days} days | {n} | ${pr:+.2f} | ${net:+.2f} | ${tgt} | {'on track' if net >= tgt else 'behind'} |")
    # tax tracker (user in Indiana, 2026 rules): every winning bet's profit is taxable income; losses only offset federally if itemizing (90% cap from 2026); Indiana allows no loss deduction
    yr = b[pd.to_datetime(b.date).dt.year == now.year]
    gw = yr.profit.clip(lower=0).sum(); gl = -yr.profit.clip(upper=0).sum()
    L += ["", f"## Tax tracker {now.year} (not tax advice; confirm with a tax pro)", "",
          f"- Gross winnings (sum of winning bets' profit): **${gw:.2f}**; losses: ${gl:.2f}; net: ${gw-gl:+.2f}.",
          f"- Indiana 2.95% + county tax applies to gross winnings (no loss deduction for casual bettors): about ${gw*0.045:.2f} at ~4.5% combined.",
          f"- Federal: winnings are income; losses count only if you itemize (capped at 90% of winnings from 2026). Suggested set-aside: ~15-20% of gross winnings = ${gw*0.15:.2f}-${gw*0.20:.2f}.",
          "- DraftKings issues a W-2G only for a single win of $2,000+ at 300-to-1 or longer; smaller wins are still taxable. Download DK's annual win/loss statement in January."]
    open("Record/Live Report.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[8:]))

if __name__ == "__main__":
    main()
