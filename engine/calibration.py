"""Predicted vs actual hit rate for settled real-money bets -> Record/Calibration.md.

    python engine/calibration.py

Groups by bet kind (DK boosted / DK unboosted / Pick6) and by predicted-probability bin, with a binomial z-score
(|z| >= 2 = real miscalibration, not luck) and the suggested shrink factor s for model_prob in that kind:
    p_used = 0.5 + s * (p - 0.5)      (singles)      or      p_used = p * r  with r = hits / expected   (parlays)
"""
import numpy as np, pandas as pd

b = pd.read_csv("Record/bets.csv")
b = b[(b.decision == "bet") & (b.stake > 0) & b.model_prob.notna()].copy()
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
    flag = K[K.z.abs() >= 2]
    f.write("## Action\n\n" + ("\n".join(f"- **{k}**: actual/predicted = {r.ratio:.2f} (z {r.z:+.1f}). Scale that kind's probabilities by {r.ratio:.2f} until it recovers."
                                  for k, r in flag.iterrows()) if len(flag) else "- No kind is miscalibrated beyond luck yet (all |z| < 2).") + "\n")
print(K.to_string())
