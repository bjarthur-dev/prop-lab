"""What makes a DraftKings pick strong? Does it matter how many books disagree with DK, and whether they agree with each other?
    python engine/study_strength.py  -> Record/Pick Strength Study.md + data/strength.json (numbers the app uses)
One row per NBA prop (over side) at the first look of the day. gap = other books' fair chance minus DK's own no-vig chance.
trust = how much of that gap was real: 100% means the others were exactly right, 0% means DK was. Two answer keys:
  movement = by the last look 60+ minutes later, how much of the gap closed because DK moved, against how much closed because the others did (less noisy).
  result = the box score (true but very noisy).
A first version compared with the closing average of all books. That was circular (more books = more of the average), so it was thrown out."""
import json, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
import study_dk_sleep as Z
from market_backtest import dec, imp
rng = np.random.default_rng(5)
def rows():
    o = Z.load(); key = ["date", "snap_et", "player", "market", "line"]; x = o[o.book != "draftkings"].copy(); x["w"] = x.book.map(Z.W).fillna(1.); x["wp"] = x.w * x.p
    g = x.groupby(key).agg(wp=("wp", "sum"), wo=("w", "sum"), n=("book", "nunique"), sd=("p", "std"), lo=("p", "min"), hi=("p", "max"), md=("p", "median"), mean=("p", "mean"), bo=("over", "max"), bu=("under", "max"), pin=("book", lambda s: "pinnacle" in set(s))).reset_index(); g["fo"] = g.wp / g.wo
    allx = o[~o.book.eq("draftkings")].groupby(["date", "snap_et", "player", "market"]).agg(books=("book", "nunique")).reset_index()
    d = o[o.book == "draftkings"].rename(columns={"p": "own"}).merge(g, on=key).merge(allx, on=["date", "snap_et", "player", "market"]).sort_values("snap_et"); d = d[d.n >= 2]; k = ["date", "player", "market"]
    e = d.drop_duplicates(k, keep="first"); l = d.drop_duplicates(k + ["line"], keep="last")[k + ["line", "fo", "own", "mins", "n"]].rename(columns={"fo": "cfo", "own": "cown", "mins": "cm", "n": "cn"}); e = e.merge(l, on=k + ["line"], how="left")
    b = pd.read_csv("engine/data/players_2026-27.csv", low_memory=False); b = b[pd.to_numeric(b.MIN, errors="coerce").fillna(0) > 0].copy(); b["PRA"] = b.PTS + b.REB + b.AST; b["PR"] = b.PTS + b.REB; b["PA"] = b.PTS + b.AST; b["RA"] = b.REB + b.AST; b["k"] = b.PLAYER_NAME.map(Z.norm); b["date"] = b.GAME_DATE.astype(str).str[:10]; e["k"] = e.player.map(Z.norm)
    m = e.merge(b[["k", "date", *set(Z.STAT.values())]].drop_duplicates(["k", "date"]), on=["k", "date"]); m["act"] = [r[Z.STAT[r["market"]]] for r in m.to_dict("records")]; m = m[m.act != m.line].copy(); m["y"] = (m.act > m.line).astype(int)
    m["gap"] = m.fo - m.own; m["close"] = np.where(m.mins - m.cm >= 60, (m.cn * m.cfo + m.cown) / (m.cn + 1), np.nan); m["agree"] = m.n / m.books
    m["side"] = np.where(((m.lo > m.own) | (m.hi < m.own)), 1, 0); m["miss"] = np.minimum(abs(m.lo - m.own), abs(m.hi - m.own)) * m.side   # side = every other book is on the same side of DK; miss = distance to the nearest one
    m["ncl"] = m.n; return m.reset_index(drop=True)
def slopes(t, ys):   # slope of each y on gap (with intercept), day-clustered draws
    t = t[t[ys].notna().all(axis=1)]; C = [t.gap ** 2, t.gap] + [z for y in ys for z in (t.gap * t[y], t[y])] + [t.gap * 0 + 1]; D = pd.concat(C, axis=1); D.columns = range(D.shape[1]); D = D.groupby(t.date.values).sum().to_numpy()
    f = lambda A: [(A[2 + 2 * i] - A[1] * A[3 + 2 * i] / A[-1]) / (A[0] - A[1] ** 2 / A[-1]) for i in range(len(ys))]; k = rng.integers(0, len(D), (600, len(D))); return len(t), np.array(f(D.sum(0))), np.array([f(D[q].sum(0)) for q in k])
def trust(t, tgt):
    if tgt == "y": t = t.assign(z=t.y - t.own); n, a, S = slopes(t, ["z"]); return n, a[0], np.quantile(S[:, 0], .05), np.quantile(S[:, 0], .95)
    t = t.assign(a=t.cown - t.own, b=t.fo - t.cfo).where(t.mins - t.cm >= 60); n, a, S = slopes(t, ["a", "b"]); g = lambda v: v[..., 0] / (v[..., 0] + v[..., 1]); return n, g(a), np.quantile(g(S), .05), np.quantile(g(S), .95), a[0], a[1]
def tab(m, L):
    R = []
    for nm, q in L:
        if q.sum() < 150: continue
        a, b = trust(m[q], "close"), trust(m[q], "y"); R.append({"group": nm, "props": int(q.sum()), "DK moved to them": f"{a[4]:.0%}", "they moved to DK": f"{a[5]:.0%}", "trust by movement": f"{a[1]:.0%} ({a[2]:.0%} to {a[3]:.0%})", "trust by result": f"{b[1]:.0%} ({b[2]:.0%} to {b[3]:.0%})"})
    return pd.DataFrame(R).to_markdown(index=False)
if __name__ == "__main__":
    m = rows(); m.to_pickle("/tmp/m.pkl"); print(len(m), m.date.nunique()); g2 = m.gap.abs() >= .02; T = []
    def add(t, L): T.append(f"\n### {t}\n\n{tab(m, L)}\n"); print(T[-1])
    print(m[["n", "sd", "gap", "books", "agree"]].describe().round(4))
    add("All props", [("all", m.n > 0), ("gap 2+ points", g2), ("gap 3+ points", m.gap.abs() >= .03), ("gap 5+ points", m.gap.abs() >= .05)])
    add("How many other books have DK's exact line", [(f"{a} to {b}", m.n.between(a, b)) for a, b in ((2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 9))])
    q = m.sd.quantile([.25, .5, .75]).tolist(); print("sd cut", q)
    add("How spread out the others are (standard deviation of their fair chances)", [("tightest quarter", m.sd <= q[0]), ("second", m.sd.between(q[0], q[1])), ("third", m.sd.between(q[1], q[2])), ("most spread quarter", m.sd > q[2])])
    add("The question: few and tight against many and spread, gap 2+ points", [(f"{a}, {b}", g2 & A & B) for a, A in (("2-3 books", m.n <= 3), ("4-5 books", m.n.between(4, 5)), ("6+ books", m.n >= 6)) for b, B in (("tight", m.sd <= q[1]), ("spread", m.sd > q[1]))])
    add("Is every other book on the same side of DK?", [("yes, gap 2+", g2 & (m.side == 1)), ("no, gap 2+", g2 & (m.side == 0)), ("nearest book 1+ point away", m.miss >= .01), ("nearest book 2+ points away", m.miss >= .02), ("nearest book 3+ points away", m.miss >= .03)])
    add("Share of books that have DK's line", [("under 50%", m.agree < .5), ("50 to 80%", m.agree.between(.5, .8)), ("80 to 99%", (m.agree > .8) & (m.agree < 1)), ("all of them", m.agree == 1)])
    add("Pinnacle", [("has the line", m.pin), ("doesn't", ~m.pin)])
    add("Market", [(k[7:], m.market == k) for k in Z.STAT if (m.market == k).sum() > 200])
    add("Hours before tip", [("8+", m.mins > 480), ("4 to 8", m.mins.between(240, 480)), ("under 4", m.mins < 240)])
    open("/tmp/strength.txt", "w").write("".join(T))
