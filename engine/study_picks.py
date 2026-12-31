"""What the pick log teaches: does the rating hold up, what happens to a price after we rate it, and do moves tell us anything new?  python engine/study_picks.py -> Record/Pick Log Report.md, data/app/pick_study.json
Every side of every logged prop with a result. Ranges are 90%, from resampling whole days."""
import glob, json, time
import numpy as np, pandas as pd
dec = lambda o: np.where(o < 0, 1 + 100 / np.abs(np.where(o == 0, 1, o)), 1 + o / 100); BINS = [(85, 101, "A, 85 and up"), (70, 85, "B, 70 to 84"), (50, 70, "C, 50 to 69"), (25, 50, "25 to 49"), (0, 25, "Under 25")]
def sides():
    D = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/picks/*.csv.gz"))], ignore_index=True); D = D[D.actual.notna()]; o = []
    for sd, s in (("Over", 1), ("Under", 0)):
        x = pd.DataFrame(dict(date=D.date, sport=D.sport, market=D.market, player=D.player, game=D.game, side=sd, looks=D.looks, start=D.start, oa=D.o_at, ca=D.c_at, ol=D.o_line, cl=D.c_line, actual=D.actual))
        for n in "och":
            f = D[n + "_f"]; x[n + "p"] = f if s else 1 - f; x[n + "d"] = dec(D[n + ("_over" if s else "_under")].values); x[n + "r"] = D[n + ("_ro" if s else "_ru")]; x[n + "n"] = D[n + "_n"]; L = D[n + "_line"]; x[n + "hit"] = np.where(D.actual == L, np.nan, ((D.actual > L) == bool(s)).astype(float))
        o.append(x)
    return pd.concat(o, ignore_index=True)
def boot(x, col, n=1000, seed=1):
    g = x.groupby("date")[col].agg(["sum", "count"]).values; r = np.random.default_rng(seed); i = r.integers(0, len(g), (n, len(g))); m = g[i].sum(1); v = m[:, 0] / m[:, 1]; return float(np.quantile(v, .05)), float(np.quantile(v, .95))
def band(X, n, out, boost=.3):
    x = X[X[n + "p"].notna() & X[n + "hit"].notna()].copy(); x["roi"] = x[n + "hit"] * x[n + "d"] - 1; x["rb"] = x[n + "hit"] * (1 + (x[n + "d"] - 1) * (1 + boost)) - 1; R = []
    for a, b, nm in BINS:
        q = x[(x[n + "r"] >= a) & (x[n + "r"] < b)]
        if len(q) < 30: continue
        lo, hi = boot(q, "roi"); same = q[q.ol == q.cl]; ev = (q[n + "p"] * q[n + "d"] - 1).mean(); R.append(dict(g=nm, n=len(q), hit=q[n + "hit"].mean(), fair=q[n + "p"].mean(), roi=q.roi.mean(), lo=lo, hi=hi, rb=q.rb.mean(), ev=ev))
    return R
def main():
    X = sides(); J = dict(at=int(time.time()), props=len(X) // 2, days=X.date.nunique(), first=X.date.min(), last=X.date.max()); J["open"], J["close"] = band(X, "o", 0), band(X, "c", 0); J["sport"] = {}
    for s in ("nba", "nfl", "nhl"): J["sport"][s] = band(X[X.sport == s], "o", 0)
    # after we rate it: what the same bet is worth at the close
    q = X[X.op.notna() & X.cp.notna() & (X.ol == X.cl) & (X.ca > X.oa + 1800)].copy(); q["clv"] = q.cp * q.od - 1; q["ev"] = q.op * q.od - 1; q["dp"] = q.cd / q.od - 1; M = []
    for a, b, nm in BINS:
        z = q[(q["or"] >= a) & (q["or"] < b)]
        if len(z) < 30: continue
        mv = X[(X["or"] >= a) & (X["or"] < b) & X.op.notna() & X.cp.notna() & (X.ca > X.oa + 1800)]; M.append(dict(g=nm, n=len(z), ev=z.ev.mean(), clv=z.clv.mean(), worse=(z.dp < -.002).mean(), better=(z.dp > .002).mean(), still=(z.cr >= max(a, 1)).mean(), line=float((mv.ol != mv.cl).mean())))
    J["after"] = M
    # among picks rated 70+ at the open: the ones whose fair chance rose against the ones where it fell
    z = q[(q["or"] >= 70)].copy(); z["roi"] = z.ohit * z.od - 1; z["chg"] = z.cp - z.op; T = []
    for nm, m in (("Fair chance rose 1 point or more", z.chg >= .01), ("Stayed within 1 point", z.chg.abs() < .01), ("Fell 1 point or more", z.chg <= -.01)):
        w = z[m & z.ohit.notna()]
        if len(w) > 30: lo, hi = boot(w, "roi"); T.append(dict(g=nm, n=len(w), hit=w.ohit.mean(), fair=w.op.mean(), close=w.cp.mean(), roi=w.roi.mean(), lo=lo, hi=hi))
    J["moved"] = T
    # does the closing fair beat the opening fair as a forecast, and does the move add anything on top of the close?
    w = q[q.ohit.notna() & (q.side == "Over")]; ll = lambda p, y: float(-(y * np.log(p) + (1 - y) * np.log(1 - p)).mean()); J["log"] = dict(n=len(w), open=ll(w.op.clip(.02, .98), w.ohit), close=ll(w.cp.clip(.02, .98), w.ohit)); lg = lambda p: np.log(p / (1 - p)); A = np.column_stack([np.ones(len(w)), lg(w.cp.clip(.02, .98)), lg(w.cp.clip(.02, .98)) - lg(w.op.clip(.02, .98))]); b = np.array([0, 1., 0]); y = w.ohit.values
    for _ in range(25): p = 1 / (1 + np.exp(-A @ b)); H = (A * (p * (1 - p))[:, None]).T @ A; b = b + np.linalg.solve(H, A.T @ (y - p))
    J["log"] |= dict(move=float(b[2]), se=float(np.linalg.inv(H)[2, 2] ** .5), slope=float(b[1]))
    # best 3 a day by opening rating, one per player
    d = X[X.op.notna() & X.ohit.notna() & (X.sport == "nba")].sort_values("or", ascending=False).drop_duplicates(["date", "player"]); t = d.groupby("date").head(3).copy(); t["roi"] = t.ohit * t.od - 1; t["rb"] = t.ohit * (1 + (t.od - 1) * 1.3) - 1; lo, hi = boot(t, "rb"); J["top3"] = dict(n=len(t), hit=t.ohit.mean(), fair=t.op.mean(), roi=t.roi.mean(), rb=t.rb.mean(), lo=lo, hi=hi)
    json.dump(J, open("data/app/pick_study.json", "w"), separators=(",", ":"), default=float); P = lambda v: f"{v:+.1%}"; H = lambda R: "\n".join(f"| {r['g']} | {r['n']:,} | {r['hit']:.1%} | {r['fair']:.1%} | {P(r['roi'])} | {P(r['lo'])} to {P(r['hi'])} | {P(r['rb'])} |" for r in R); hd = "| rating | sides | hit | we said | return | 90% range | with a 30% boost |\n|---|---:|---:|---:|---:|---|---:|\n"
    t = f"""# Pick log report

{J['props']:,} props with results, {J['days']} days, {J['first']} to {J['last']}. Built by `engine/study_picks.py` from `data/picks/`. Updated {time.strftime('%Y-%m-%d')}.

## By rating at the first look
{hd}{H(J['open'])}

## By rating at the last look before the game
{hd}{H(J['close'])}

""" + "".join(f"## {s.upper()} only, first look\n{hd}{H(J['sport'][s])}\n\n" for s in J["sport"]) + "## What happens after we rate it (same line at both looks)\n| rating | sides | value when rated | value against the close | price got worse | price got better | still rated that high | line moved |\n|---|---:|---:|---:|---:|---:|---:|---:|\n" + "\n".join(f"| {r['g']} | {r['n']:,} | {P(r['ev'])} | {P(r['clv'])} | {r['worse']:.0%} | {r['better']:.0%} | {r['still']:.0%} | {r['line']:.0%} |" for r in M) + "\n\n## Picks rated 70+ at the first look, by how our fair chance moved\n| | sides | hit | we said | close said | return at the first price | 90% range |\n|---|---:|---:|---:|---:|---:|---|\n" + "\n".join(f"| {r['g']} | {r['n']:,} | {r['hit']:.1%} | {r['fair']:.1%} | {r['close']:.1%} | {P(r['roi'])} | {P(r['lo'])} to {P(r['hi'])} |" for r in T) + f"\n\n## Forecast quality\nOpening fair chance scores {J['log']['open']:.5f}, closing {J['log']['close']:.5f} (lower is better) on {J['log']['n']:,} props. On top of the close, the direction of the move has a weight of {b[2]:+.2f} (error {J['log']['se']:.2f}).\n\n## Top 3 NBA picks a day at the first look\n{J['top3']['n']} picks: hit {J['top3']['hit']:.1%}, we said {J['top3']['fair']:.1%}, return {P(J['top3']['roi'])}, with a 30% boost {P(J['top3']['rb'])} (range {P(lo)} to {P(hi)}).\n"
    open("Record/Pick Log Report.md", "w").write(t); print(t)
if __name__ == "__main__": main()
