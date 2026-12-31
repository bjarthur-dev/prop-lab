"""King of the Court: who leads a night in points + rebounds + assists, how many people back him, and which pick is worth the most?
    python engine/study_koc.py -> "Record/King of the Court Study.md" + data/koc.json (numbers the app uses)
Leader model: each man's PRA = expected x (1 + game-wide noise), drawn 6,000 times. Expected = his season so far (last 10 games weighted), only from games before that night. Fitted on last season, checked on this one.
Crowd model: backers from DraftKings' posted payouts (data/promos/koc_payouts.csv, pot / payout). log(backers) = a + b log(our chance to lead) + c log(chance)^2, checked by leaving out one night at a time."""
import json, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
import study_dk_sleep as Z
rg = np.random.default_rng(3); CONV = .68
def logs():
    o = []
    for y in ("2025-26", "2026-27"):
        d = pd.read_csv(f"engine/data/players_{y}.csv", low_memory=False); d = d[pd.to_numeric(d.MIN, errors="coerce").fillna(0) > 0]; d = pd.DataFrame(dict(date=d.GAME_DATE.astype(str).str[:10], k=d.PLAYER_NAME.map(Z.norm), n=d.PLAYER_NAME, team=d.TEAM_ABBREVIATION, v=(d.PTS + d.REB + d.AST).astype(float), yr=y)); o.append(d)
    d = pd.concat(o).sort_values(["k", "date"]).reset_index(drop=True); g = d.groupby(["k", "yr"]).v; s = g.transform(lambda x: x.shift().expanding().mean()); l = g.transform(lambda x: x.shift().rolling(10, min_periods=3).mean()); d["c"] = g.cumcount(); d["mu"] = .5 * s + .5 * l; return d
def lead(mu, k, sk, n=6000):   # chance each man leads. Variance = k x mean, with a right tail (gamma)
    mu = np.asarray(mu, float); a = mu / k; x = rg.gamma(a, k, (n, len(mu))) if sk else mu + np.sqrt(k * mu) * rg.standard_normal((n, len(mu))); x = np.round(x); m = x.max(1, keepdims=True); t = x == m; return (t / t.sum(1, keepdims=True)).mean(0)
def nights(d, yr): q = d[(d.yr == yr) & (d.c >= 5) & d.mu.notna()]; return [(t, g.sort_values("mu", ascending=False).head(40)) for t, g in q.groupby("date") if len(g) >= 30]
def score(N, k, sk):
    ll, r = 0, []
    for t, g in N:
        p = np.clip(lead(g.mu, k, sk, 2500), 1e-4, 1); w = (g.v == g.v.max()).to_numpy(); ll -= np.log(p[w].mean()); r.append((p, w / w.sum()))
    return ll / len(N), r
def main():
    d = logs(); A, B = nights(d, "2025-26"), nights(d, "2026-27"); best = min(((score(A, k, s)[0], k, s) for k in (2.2, 2.8, 3.4, 4, 4.8, 5.6) for s in (0, 1)), key=lambda z: z[0]); _, k, sk = best; base = score(B, 3.1, 0)[0]; new, R = score(B, k, sk); P = np.concatenate([a for a, _ in R]); W = np.concatenate([b for _, b in R]); T = ["| we said | it happened | players |\n|---:|---:|---:|"]
    for lo, hi in ((0, .02), (.02, .05), (.05, .1), (.1, .2), (.2, .35), (.35, 1)):
        q = (P > lo) & (P <= hi)
        if q.sum() > 5: T.append(f"| {P[q].mean():.1%} | {W[q].mean():.1%} | {q.sum():,} |")
    print("spread", k, "gamma" if sk else "normal", "this season score", round(new, 3), "app's old", round(base, 3)); print("\n".join(T))
    c = pd.read_csv("data/promos/koc_payouts.csv"); c["k"] = c.player.map(Z.norm); X = []
    for t, z in c.groupby("date"):
        g = d[(d.date == t) & d.mu.notna()].sort_values("mu", ascending=False).head(60); 
        if g.empty: print("no games", t); continue
        p = lead(g.mu, k, sk, 20000); pm = dict(zip(g.k, zip(p, g.mu, range(1, len(g) + 1), [g.team.nunique() / 2] * len(g))))
        for r in z.itertuples():
            if r.k in pm: X.append((t, r.player, r.backers, r.pot_millions, *pm[r.k]))
    X = pd.DataFrame(X, columns="date player backers pot p mu rank games".split()); X["y"] = np.log(X.backers); X["lp"] = np.log(X.p.clip(2e-4)); X["w"] = 1 / X.groupby("date").y.transform("size") ** .5
    def fit(q, F): M = np.column_stack([np.ones(len(q)), *[q[f] for f in F]]); w = q.w.to_numpy()[:, None] ** .5; return np.linalg.lstsq(M * w, q.y * w[:, 0], rcond=None)[0]
    X["lp2"] = X.lp ** 2; X["lmu"] = np.log(X.mu); X["lr"] = np.log(X["rank"]); O = {}
    for F in (["lp"], ["lp", "lp2"], ["lmu"], ["lr"], ["lp", "lmu"], ["lmu", "lr"]):
        e = []
        for t in X.date.unique(): b = fit(X[X.date != t], F); q = X[X.date == t]; e += list((q.y - np.column_stack([np.ones(len(q)), *[q[f] for f in F]]) @ b) * q.w)
        O[" + ".join(F)] = float(np.sqrt(np.sum(np.square(e)) / np.sum(X.w ** 2)))
    print({a: round(b, 3) for a, b in O.items()}); X.to_pickle("/tmp/koc.pkl"); print(X.sort_values(["date", "p"], ascending=[True, False]).groupby("date").head(7)[["date", "player", "backers", "p", "mu", "rank"]].round(3).to_string()); return d, X, k, sk, T, new, base
def finish(d, X, k, sk, T, new, base):
    F = ["lp", "lmu"]; M = np.column_stack([np.ones(len(X)), X[F]]); w = X.w.to_numpy() ** .5; b = np.linalg.lstsq(M * w[:, None], X.y * w, rcond=None)[0]; crowd = lambda p, mu: np.exp(np.column_stack([np.ones(len(p)), np.log(np.clip(p, 2e-4, 1)), np.log(mu)]) @ b)
    # every night of both seasons as if the contest ran: who would each way of picking have backed, and what would it have paid?
    S = {n: [] for n in ("The most likely leader", "Second most likely", "Best value, any chance", "Best value, 3%+ chance", "Best value, 5%+ chance", "Best value, 8%+ chance")}
    for t, g in nights(d, "2025-26") + nights(d, "2026-27"):
        p = lead(g.mu, k, sk, 6000); B = crowd(p, g.mu.to_numpy()); v = p * 1e6 / B; win = (g.v == g.v.max()).to_numpy() / max(1, int((g.v == g.v.max()).sum())); pay = win * 1e6 / B; o = np.argsort(-p)
        for n, i in (("The most likely leader", o[0]), ("Second most likely", o[1]), ("Best value, any chance", int(np.argmax(np.where(p > 5e-4, v, 0)))), *[(f"Best value, {int(c * 100)}%+ chance", int(np.argmax(np.where(p >= c, v, 0)))) for c in (.03, .05, .08)]): S[n].append((t, p[i], win[i] > 0, pay[i], v[i], B[i]))
    out = []
    for n, z in S.items():
        z = pd.DataFrame(z, columns="t p w pay v B".split()); x = z.pay.to_numpy(); q = np.quantile(x[rg.integers(0, len(x), (4000, len(x)))].mean(1), [.05, .95]); out.append(dict(name=n, n=len(z), hit=float(z.w.mean()), said=float(z.p.mean()), share=float(1e6 / z.B.median()), avg=float(x.mean()), lo=float(q[0]), hi=float(q[1]), model=float(z.v.mean())))
    R = pd.DataFrame(out); print(R.round(3).to_string()); J = json.load(open("data/koc.json")) if __import__("os").path.exists("data/koc.json") else {}; json.dump(dict(td=J.get("td"), tb=J.get("tb"), k=k, b=[round(float(x), 4) for x in b], err=.64, nights=len(X.date.unique()), names=len(X)), open("data/koc.json", "w"))
    tb = "\n".join(f"| {r.name} | {r.n} | {r.said:.1%} | {r.hit:.1%} | ${r.share:,.0f} | ${r.avg:.0f} (${r.lo:.0f} to ${r.hi:.0f}) | ${r.avg * CONV:.0f} |" for r in R.rename(columns=dict(name="nm")).assign(name=R.name).itertuples(index=False))
    open("Record/King of the Court Study.md", "w").write(f"""---
description: How to pick King of the Court - who leads, how many people back him, and why the favorite pays so little. Read before any King of the Court pick.
---
# King of the Court study

`python engine/study_koc.py`. Leader model fitted on 2025-26 and checked on 2026-27. Crowd model from {len(X)} payouts DraftKings posted for {len(X.date.unique())} nights (data/promos/koc_payouts.csv; pot / payout = backers).

## Does our chance to lead come true? (this season, not used for fitting)

{chr(10).join(T)}

Score {new:.3f}, against {base:.3f} for the app's old spread (lower is better).

## Which pick is worth the most?

Every night of both seasons treated as a $1 million contest. Bonus bets counted at 68 cents on the dollar in the last column, before the cost of the $5 bet.

| pick | nights | we said | led | usual share | average bonus per night (90% range) | in cash terms |
|---|---:|---:|---:|---:|---:|---:|
{tb}

The payouts here come from the crowd model, which is typically off by a factor of about 1.9 either way for one player. The hit rates are real.
""")
if __name__ == "__main__": finish(*main())
