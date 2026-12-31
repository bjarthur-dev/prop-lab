"""Results the Prop desk home page shows, from the real bet log.  python engine/app_record.py -> data/app/record.json"""
import json, os, sys, time
import pandas as pd
sys.path.insert(0, "engine"); import ledger
b = ledger.load_real(); b["date"] = b.date.astype(str).str[:10]; p = pd.read_csv("Record/predictions.csv"); p = p[p.result.notna()]
f = lambda q: dict(n=len(q), w=int((q.result == "win").sum()), st=round(float(q.stake.sum()), 2), p=round(float(q.profit.sum()), 2))
sec = {k.lower(): f(q) for k, q in b.groupby("section")}; sec["predictions"] = dict(n=len(p), w=int((p.result == "W").sum()), st=round(float(p.stake.sum()), 2), p=round(float(p.profit.sum()), 2))
pd_ = p.assign(date=p.logged_at.astype(str).str[:10]).groupby("date").profit.sum(); day = b.groupby("date").profit.sum().add(pd_, fill_value=0)
a = pd.read_csv("Record/balance_anchors.csv"); q = pd.read_csv("Record/predictions_anchors.csv"); a["d"] = a.at_et.str[:10]; q["d"] = q.at_et.str[:10]; A = a.groupby("d").balance.last(); Q = q.groupby("d").balance.last(); idx = sorted(set(A.index) | set(Q.index)); T = pd.DataFrame({"a": A, "q": Q}).reindex(idx).ffill().fillna(0).sum(axis=1)
rid = set(b.id.astype(int)) | {int(x) for x in []}
json.dump(dict(at=int(time.time()), ids=sorted(rid)[-400:], pids=[f"p{i}" for i in p.id], sec=sec, kind={k: f(z) for k, z in b.groupby("kind")}, day=[[d, round(float(v), 2)] for d, v in day.sort_index().items()], bal=[[d, round(float(v), 2)] for d, v in T.items()]), open("data/app/record.json", "w"), separators=(",", ":")); print(sec, "days", len(day))
