"""Do the stats people look at (form, streaks, matchup, rest, head to head) tell us anything the price doesn't already know?
    python engine/study_factors.py -> Record/Stat Factors Study.md + data/factors.json
One row per NBA prop at DK's first look of the day (study_strength.rows). Each factor uses only games before that day.
For each factor: top fifth vs bottom fifth, how often the over hit minus the no-vig price chance of the books together (fo), and what betting the side it points to at DK's price returned. Day-clustered 95% ranges."""
import json, sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd
import study_strength as S, study_dk_sleep as Z
from market_backtest import dec
rng = np.random.default_rng(7); m = S.rows(); m = m.drop(columns=["mins"]); m["pay_o"] = m.over.map(dec); m["pay_u"] = m.under.map(dec)
b = pd.concat([pd.read_csv(f"engine/data/players_{y}.csv", low_memory=False).assign(yr=y) for y in ("2025-26", "2026-27")]); b = b[pd.to_numeric(b.MIN, errors="coerce").fillna(0) > 0].copy(); b["PRA"] = b.PTS + b.REB + b.AST; b["k"] = b.PLAYER_NAME.map(Z.norm); b["date"] = b.GAME_DATE.astype(str).str[:10]; b["opp"] = b.MATCHUP.str[-3:]; b["hm"] = b.MATCHUP.str.contains("vs").astype(int); b = b.sort_values("date")
b = b.reset_index(drop=True); q = b.MATCHUP.str.extract(r"^(\w+) (\S+) (\w+)$"); b["hm"] = (b.TEAM_ABBREVIATION == np.where(q[1] == "@", q[2], q[0])).astype(int); b["opp"] = np.where(q[2] == b.TEAM_ABBREVIATION, q[0], q[2])
B = {n: g for n, g in b.groupby("k")}; now = b[b.yr == "2026-27"]; TG = now.groupby(["opp", "date"])[["PTS", "REB", "AST", "FG3M", "PRA"]].sum().reset_index()   # what each defence gave up in each game
rows = []
for r in m.itertuples():
    g = B.get(r.k); st = Z.STAT[r.market]
    if g is None: continue
    d = g.date.values; i = np.searchsorted(d, r.date); h = g.iloc[:i]; t = g.iloc[i] if i < len(g) and d[i] == r.date else None
    s = h[h.yr == "2026-27"]
    if t is None or len(s) < 10: continue
    v = s[st].values.astype(float); L = r.line; mi = s.MIN.values.astype(float); o = TG[(TG.opp == t.opp) & (TG.date < r.date)][st]; al = TG[TG.date < r.date][st]; vs = h[h.opp == t.opp][st].values
    rest = (pd.Timestamp(r.date) - pd.Timestamp(s.date.iloc[-1])).days; sd = max(v.std(), .8); st3 = np.sign(v[-3:] - L).sum()
    rows.append(dict(i=r.Index, l5=(v[-5:].mean() - L) / sd, l10=(v[-10:] > L).mean(), season=(v > L).mean(), last=(v[-1] - L) / sd, hot=v[-5:].mean() / max(v.mean(), .5), streak=st3, opp=o.mean() / al.mean() if len(o) >= 8 else np.nan, h2h=(vs > L).mean() if len(vs) >= 3 else np.nan, home=t.hm, b2b=int(rest == 1), rest3=int(rest >= 3), mins=mi[-5:].mean() / mi.mean(), avg=(v.mean() - L) / sd, med=(np.median(v) - L) / sd))
F = pd.DataFrame(rows).set_index("i"); m = m.join(F, how="inner"); m["res"] = m.y - m.fo; print(len(m), m.date.nunique(), "avg over residual", m.res.mean())
NM = dict(l5="Last 5 average against the line", l10="Hit rate over the last 10", season="Hit rate this season", last="Last game against the line", hot="Hot or cold: last 5 against his season", streak="Won or lost 3 straight", opp="What the opponent allows", h2h="Hit rate against this team", mins="Minutes going up", avg="Season average against the line", med="Season median against the line", home="Home game", b2b="Second night of a back to back", rest3="3 or more days of rest")
days = m.date.unique(); out = []
def boot(t, c):   # day-clustered mean of c
    a = t.groupby("date")[c].agg(["sum", "count"]).to_numpy(float); j = rng.integers(0, len(a), (2000, len(a))); z = a[j].sum(1); z = z[:, 0] / z[:, 1]; return t[c].mean(), *np.quantile(z, [.025, .975])
for c, n in NM.items():
    t = m[m[c].notna()].copy()
    if c in ("home", "b2b", "rest3"): hi, lo = t[t[c] == 1], t[t[c] == 0]
    elif c == "streak": hi, lo = t[t[c] == 3], t[t[c] == -3]
    else: a, z = t[c].quantile([.2, .8]); hi, lo = t[t[c] >= z], t[t[c] <= a]
    hi = hi.assign(roi=np.where(hi.y == 1, hi.pay_o - 1, -1)); lo = lo.assign(roi=np.where(lo.y == 0, lo.pay_u - 1, -1))
    A = hi.groupby("date").res.agg(["sum", "count"]).reindex(days, fill_value=0).to_numpy(float); C = lo.groupby("date").res.agg(["sum", "count"]).reindex(days, fill_value=0).to_numpy(float); j = rng.integers(0, len(days), (2000, len(days))); x, w = A[j].sum(1), C[j].sum(1); df = x[:, 0] / x[:, 1] - w[:, 0] / w[:, 1]; gap = hi.res.mean() - lo.res.mean(); r = boot(pd.concat([hi, lo]) if c not in ("home", "b2b", "rest3") else hi, "roi")
    out.append(dict(k=c, name=n, n=len(hi) + len(lo), hit=hi.y.mean(), price=hi.fo.mean(), hitlo=lo.y.mean(), pricelo=lo.fo.mean(), gap=gap, lo=np.quantile(df, .025), hi=np.quantile(df, .975), roi=r[0], rlo=r[1], rhi=r[2])); print({a: round(b, 3) if isinstance(b, float) else b for a, b in out[-1].items()})
json.dump(dict(n=len(m), days=len(days), a=str(m.date.min()), z=str(m.date.max()), rows=[{a: (round(float(b), 4) if not isinstance(b, str) else b) for a, b in r.items()} for r in out]), open("data/factors.json", "w"), indent=1)
T = "\n".join(f"| {r['name']} | {r['n']:,} | {r['hit']:.1%} vs {r['price']:.1%} | {r['hitlo']:.1%} vs {r['pricelo']:.1%} | {r['gap']*100:+.1f} ({r['lo']*100:+.1f} to {r['hi']*100:+.1f}) | {r['roi']:+.1%} ({r['rlo']:+.1%} to {r['rhi']:+.1%}) |" for r in out)
open("Record/Stat Factors Study.md", "w").write(f"---\ndescription: Tested whether form, streaks, matchup, rest and head to head beat the price (they mostly don't). Read before leaning on a stat trend.\n---\n# Stat factors study\n\n`python engine/study_factors.py`, {len(m):,} NBA props over {len(days)} days ({m.date.min()} to {m.date.max()}), DK's first price of the day. Each factor uses only earlier games. High = top fifth, low = bottom fifth. Price chance = the other books' no-vig chance of the over.\n\n| Factor | Props | High: over hit vs price said | Low: over hit vs price said | Extra signal, points (95% range) | Betting that side at DK, no boost |\n|---|---|---|---|---|---|\n{T}\n\n**Extra signal** is how much more the over beat its price in the high group than in the low group. If the range includes 0, the price already knew.\n")
