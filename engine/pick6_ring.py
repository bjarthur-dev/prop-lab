"""Build a Pick6 gimme ring (user rule 12/16) from a priced slate, validated by promo_check before it is shown.

    python engine/nba/price_slate.py ODDS.csv --pick6 PICK6.csv --csv /tmp/slate.csv
    python engine/pick6_ring.py /tmp/slate.csv --gimme "Nikola Jokic" --cash 65.18 [--exclude "Name1,Name2"] [--json ring.json]

Pick ranking = shrunk fair p x predicted Pick6 multiplier (engine/pick6_mults.py bands):
  - thin markets shrink toward 0.5 (5 books x0.6, 6 books x0.8, 7+ x1.0)
  - only sides predicted 1x, or 0.9x with mult*p >= 0.50 (never 0.8x or >= 1.1x on a gimme ring)
  - at most 2 picks per game, one prop per player, nothing on the gimme player or --exclude players
Pairing: the two picks in an entry come from different games; pairs chosen to maximise expected hits.
Entries = min(10, floor(cash)). Verify every multiplier on the card before placing.
"""
import argparse, json, random, subprocess, sys
import pandas as pd
sys.path.insert(0, "engine")
from pick6_mults import predict, bands

a = argparse.ArgumentParser(); a.add_argument("slate"); a.add_argument("--gimme", required=True); a.add_argument("--cash", type=float, required=True)
a.add_argument("--exclude", default=""); a.add_argument("--json", default="/tmp/ring.json"); a.add_argument("--seed", type=int, default=1); x = a.parse_args()
n_entries = min(10, int(x.cash)); need = 2 * n_entries
R = pd.read_csv(x.slate); R["p"] = (R.raw_p + R.adj_p) / 2
excl = {s.strip() for s in x.exclude.split(",") if s.strip()} | {x.gimme}
R = R[(R.books >= 5) & (~R.player.isin(excl))].copy()
R["p_more"] = R.apply(lambda r: r.p if r.side == "MORE" else 1 - r.p, axis=1)
B = bands()
R["mult"] = R.apply(lambda r: float(predict(r.p_more, B).split("/")[0 if r.side == "MORE" else 1]), axis=1)
R["pa"] = 0.5 + (R.p - 0.5) * R.books.map(lambda b: {5: 0.6, 6: 0.8}.get(b, 1.0))
R = R[(R.mult == 1.0) | ((R.mult == 0.9) & (R.mult * R.pa >= 0.50))]
R["val"] = R.pa * R.mult
R = R.sort_values("val", ascending=False).drop_duplicates("player")
sel, cnt = [], {}
for r in R.itertuples():
    if cnt.get(r.game, 0) >= 2: continue
    sel.append(r); cnt[r.game] = cnt.get(r.game, 0) + 1
    if len(sel) == need: break
S = pd.DataFrame(sel).reset_index(drop=True)
if len(S) < need: sys.exit(f"only {len(S)} qualifying picks for {need} slots")
random.seed(x.seed); idx = list(range(need)); best = None
for it in range(40000):
    perm = sorted(idx, key=lambda i: -S.val[i]) if it == 0 else random.sample(idx, need)
    pairs = [(perm[i], perm[i + 1]) for i in range(0, need, 2)]
    if any(S.game[i] == S.game[j] for i, j in pairs): continue
    sc = sum(S.val[i] * S.val[j] for i, j in pairs)
    if best is None or sc > best[0]: best = (sc, pairs)
pairs = sorted(best[1], key=lambda t: -(S.val[t[0]] * S.val[t[1]]))
abbr = lambda g: "@".join(t.split()[-1][:3].upper() for t in g.split("@"))
G = dict(player=x.gimme, team="GIMME", game="gimme", stat="points", line=0.5, side="over", promo=True, sport="NBA")
slips = []
print(f"{n_entries} x $1 entries: {x.gimme} gimme + 2 picks   (expected hits ~{0.99 * best[0]:.2f})\n")
for k, (i, j) in enumerate(pairs, 1):
    legs = [G] + [dict(player=S.player[t], team=str(S.team[t]) if pd.notna(S.team[t]) else S.game[t].split("@")[0], game=S.game[t], stat=S.stat[t], line=float(S.line[t]),
                       side=S.side[t].lower(), mult=float(S.mult[t]), p=float(S.pa[t]), sport="NBA") for t in (i, j)]
    slips.append(dict(stake=1.0, legs=legs))
    q = 0.99 * S.val[i] * S.val[j]
    print(f"{k:>2}. {S.player[i]} {S.side[i]} {S.line[i]:g} {S.stat[i]} ({abbr(S.game[i])}, {S.books[i]}bk, {S.pa[i]:.3f}, {S.mult[i]:g}x)"
          f"  +  {S.player[j]} {S.side[j]} {S.line[j]:g} {S.stat[j]} ({abbr(S.game[j])}, {S.books[j]}bk, {S.pa[j]:.3f}, {S.mult[j]:g}x)   hit {q:.1%}")
spec = dict(promo=dict(kind="gimme_ring"), cash=x.cash, slips=slips); json.dump(spec, open(x.json, "w"), indent=1)
chk = subprocess.run([sys.executable, "engine/promo_check.py", x.json], capture_output=True, text=True)
print("\npromo_check:", chk.stdout.strip())
bk = R[~R.player.isin(S.player)].head(4)
print("backups:", "; ".join(f"{r.player} {r.side} {r.line:g} {r.stat} ({abbr(r.game)}, {r.pa:.3f})" for r in bk.itertuples()))
