"""Running DK + Pick6 balance from the bet log, anchored to the last balance the user confirmed.

    python engine/balance.py                                   # estimate now -> Record/Balance.md
    python engine/balance.py --anchor 54.17 --at 2026-12-23T21:03 --note "screenshot"   # record a confirmed balance

Anchor = a balance the user showed (it already has every bet placed before it deducted).
  estimate = anchor
           + returns of bets placed before the anchor that settled after it   (W: stake+profit, void/push: stake, L: 0)
           - stakes of bets placed after the anchor
           + returns of those that have settled.
Re-anchor after any deposit, withdrawal or bonus (just send a balance screenshot). Auto-run by results.yml after autosettle.
"""
import argparse, csv, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger
import pandas as pd

A = "Record/balance_anchors.csv"
p = argparse.ArgumentParser(); p.add_argument("--anchor", type=float); p.add_argument("--at"); p.add_argument("--note", default=""); x = p.parse_args()
if x.anchor is not None:
    new = not os.path.exists(A)
    with open(A, "a", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if new: w.writerow(["at_et", "balance", "note"])
        w.writerow([x.at, x.anchor, x.note])
an = pd.read_csv(A).iloc[-1]
t0 = pd.Timestamp(an.at_et); t0 = t0.tz_localize("America/New_York") if t0.tzinfo is None else t0.tz_convert("America/New_York")
b = pd.read_csv("Record/bets.csv"); b = b[ledger.is_real(b.decision) & (b.stake > 0)].copy()
b["placed"] = pd.to_datetime(b.logged_at, utc=True, errors="coerce").dt.tz_convert("America/New_York")
b["res"] = b.result.astype(str).str.strip().str.upper().str[0]
b["settled"] = b.res.isin(["W", "L", "V", "P"])
b["ret"] = [(s + (pr if pd.notna(pr) else 0)) if r == "W" else s if r in ("V", "P") else 0.0 for s, pr, r in zip(b.stake, b.profit, b.res)]
recent = b[b.placed > t0 - pd.Timedelta(days=4)]            # bets placed before the anchor that could still be open
pre, post = recent[recent.placed <= t0], b[b.placed > t0]
pre_open_at_anchor = pre[(~pre.settled) | (pd.to_datetime(pre.close_ts, utc=True, errors="coerce") > t0) | pre.date.astype(str).ge(str(t0.date()))]
est = an.balance + pre_open_at_anchor[pre_open_at_anchor.settled].ret.sum() - post.stake.sum() + post[post.settled].ret.sum()
pend = pd.concat([pre_open_at_anchor[~pre_open_at_anchor.settled], post[~post.settled]])
maxret = (pend.stake * pend.payout_mult.where(pend.payout_mult > 1, 1).fillna(1)).sum()
L = ["# Balance", "", f"Anchor: ${an.balance:.2f} at {an.at_et} ({an.note})", "", f"**Estimated balance: ${est:.2f}**", "",
     f"Pending: {len(pend)} bets, ${pend.stake.sum():.2f} staked, up to ${maxret:.2f} back if all win", "", "| id | date | type | stake | result | return |", "|---|---|---|---|---|---|"]
for r in pd.concat([pre_open_at_anchor, post]).sort_values("id").itertuples():
    L.append(f"| {r.id} | {r.date} | {r.type} | {r.stake:.2f} | {r.res if r.settled else 'open'} | {r.ret:.2f} |")
open("Record/Balance.md", "w").write("\n".join(L) + "\n"); print("\n".join(L[2:7]))
