"""One reader for Record/bets.csv, so no report can silently skip real bets again (12/28: 'placed' rows were invisible).

REAL decisions = live (Oct-Nov), bet (Dec), placed (12/26-12/28), cashout. New rows: always log decision = 'bet'.
section(row) -> Sportsbook | Pick6 | Betr. Predictions has its own file (Record/predictions.csv) and its own bankroll.
"""
import re
import pandas as pd
REAL = ["live", "bet", "placed", "cashout"]
RES = {"W": "win", "WIN": "win", "L": "loss", "LOSS": "loss", "P": "push", "PUSH": "push", "V": "void", "VOID": "void",
       "REFUND": "refund", "CASHOUT": "cashout", "CASHED OUT": "cashout"}

def is_real(s): return s.astype(str).str.strip().str.lower().isin(REAL)

def section(r):
    t = f"{r.book} {r.type} {r.market}".lower()
    return "Betr" if "betr" in t else "Pick6" if "pick6" in t else "Sportsbook"

def kind(r):
    t = " ".join(str(r[c]) for c in ["type", "notes", "odds", "player"]).lower(); ty = str(r.type).lower()
    if r.section == "Pick6":
        if "gimme" in t: return "gimme"
        return "promo pick / discount" if re.search(r"boost|promo|discount|token", t) else "no promo"
    if "moonshot" in ty: return "moonshot (casino-style)"
    if re.search(r"bonus bet|bonus_bet", t): return "bonus bet"
    b = bool(re.search(r"boost|promo|token|bet & get|bet & earn", t))
    s = "SGP/SGPx" if "sgp" in ty else "parlay" if "parlay" in ty else "single"
    return f"boosted {s}" if b else f"unboosted {s}"

def load_real(settled=True, path="Record/bets.csv"):
    b = pd.read_csv(path, low_memory=False)
    for c in ["stake", "profit", "model_prob", "ev_pct", "payout_mult"]: b[c] = pd.to_numeric(b[c], errors="coerce")
    b["stake"] = b.stake.fillna(0)          # bonus bets cost $0 of cash but their winnings are real
    b = b[is_real(b.decision) & ((b.stake > 0) | (b.profit.fillna(0) != 0))].copy()
    b["result"] = b.result.where(b.result.isna(), b.result.astype(str).str.strip().str.upper().map(RES).fillna(b.result))
    b["section"] = b.apply(section, axis=1); b["kind"] = b.apply(kind, axis=1)
    return b[b.result.notna() & b.profit.notna()].copy() if settled else b
