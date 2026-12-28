"""Predicted vs actual hit rate for settled real-money bets -> Record/Calibration.md.

    python engine/calibration.py

Groups by bet kind (DK boosted / DK unboosted / Pick6) and by predicted-probability bin, with a binomial z-score
(|z| >= 2 = real miscalibration, not luck) and the suggested shrink factor s for model_prob in that kind:
    p_used = 0.5 + s * (p - 0.5)      (singles)      or      p_used = p * r  with r = hits / expected   (parlays)
"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ledger
import numpy as np, pandas as pd

b = pd.read_csv("Record/bets.csv")
b = b[b.decision.isin(["bet", "placed"]) & (b.stake > 0) & b.model_prob.notna()].copy()
b["res"] = b.result.astype(str).str.upper().str[0]; b = b[b.res.isin(["W", "L"])]
b["win"] = (b.res == "W").astype(int)
b["kind"] = np.where(b.book.astype(str).str.contains("Pick6", case=False), "Pick6",
            np.where(b.type.astype(str).str.contains("boost", case=False), "DK boosted", "DK unboosted"))
b["bin"] = pd.cut(b.model_prob, [0, .1, .2, .3, .4, .5, .6, .7, 1])

def summ(g):
    n, exp, hit = len(g), g.model_prob.sum(), g.win.sum()
    sd = np.sqrt((g.model_prob * (1 - g.model_prob)).sum())
    return pd.Series(dict(n=n, predicted=exp / n, actual=hit / n, expected_wins=exp, wins=hit,
                          z=(hit - exp) / sd if sd > 0 else np.nan, ratio=hit / exp if exp > 0 else np.nan,
                          staked=g.stake.sum(), profit=g.profit.sum()))

K = b.groupby("kind").apply(summ, include_groups=False).round(3)
B = b.groupby("bin", observed=True).apply(summ, include_groups=False).round(3)
with open("Record/Calibration.md", "w") as f:
    f.write("# Calibration (settled real-money bets)\n\nBuilt by `engine/calibration.py` after each results run. "
            "|z| >= 2 means the gap between predicted and actual is unlikely to be luck; until then, keep the model as is.\n\n")
    f.write("## By kind\n\n" + K.to_markdown() + "\n\n## By predicted probability\n\n" + B.to_markdown() + "\n\n")
    # Slips on one night share players, so they win or lose together. Test by DAY, and never scale odds UP from a hot streak.
    b["miss"] = b.win - b.model_prob
    D = b.groupby(["kind", "date"]).miss.sum().reset_index().groupby("kind").miss.agg(net="sum", days="size", ss=lambda v: (v ** 2).sum())
    D["z_by_day"] = (D.net / np.sqrt(D.ss)).round(2); D = D[["net", "days", "z_by_day"]].round(2)
    f.write("## By kind, counting each night once\n\nnet = wins above (+) or below (-) what we predicted.\n\n" + D.to_markdown() + "\n\n## Action\n\n")
    low = D[(D.z_by_day <= -2) & (D.days >= 8)]; high = D[(D.z_by_day >= 2) & (D.days >= 8)]
    L = [f"- **{k}**: running below our stated chances (z {r.z_by_day:+.1f}). Cut this kind to 1/4 Kelly until it recovers." for k, r in low.iterrows()]
    L += [f"- **{k}**: running above our stated chances (z {r.z_by_day:+.1f}). Do NOT raise probabilities or stakes from this; keep logging." for k, r in high.iterrows()]
    f.write("\n".join(L or ["- No kind is off by more than luck when each night counts once. Keep the model as is."]) + "\n")
print(K.to_string())
