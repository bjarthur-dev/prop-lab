import sys; sys.path.insert(0,'engine')
import numpy as np,pandas as pd,study_ai_predict as A,study_predictions as S
from sklearn.ensemble import HistGradientBoostingClassifier as GB
out=[]
for a in("BTC","ETH"):
    d=pd.read_csv(f"{A.H}/long_{a}.csv.gz").sort_values("t").reset_index(drop=True); X=A.feats(d,5); d["T"]=d.t+300
    for se,lefts,m in((f"KX{a}15M",[10,5],10),(f"KX{a}D",[45,30,15],30)):
        q=S.load(se,a,lefts); 
        for lf in lefts:
            k=max(1,lf//5); ok=(d.t.shift(-k)-d.t==lf*60)&X.notna().all(axis=1); y=(d.close.shift(-k)>d.close).astype(int); cut=pd.Timestamp("2026-11-20",tz="UTC").timestamp(); tr=np.where(ok&(d["T"]<cut-lf*60)&(d.t%900==0))[0]
            g=GB(max_iter=150,learning_rate=.04,max_leaf_nodes=15,min_samples_leaf=100,l2_regularization=5,random_state=0).fit(X.iloc[tr],y.iloc[tr])
            x=q[q.left==lf].merge(pd.DataFrame(dict(t=d["T"],i=d.index)),on="t"); x=x[X.iloc[x.i].notna().all(axis=1).values]; x["up"]=g.predict_proba(X.iloc[x.i])[:,1]; out.append(x)
R=pd.concat(out,ignore_index=True); c=R[R.mid.between(.4,.6)].reset_index(drop=True); print(len(R),len(c),"days",c.day.nunique())
print("does the chart signal add to the price? up-signal vs (result - price): corr",round(np.corrcoef(c.up-.5,c.yes-c.mid)[0,1],4))
for nm,x in(("all near 50/50",c),("model's most confident 20%",c[(c.up-.5).abs()>=(c.up-.5).abs().quantile(.8)])):
    x=x.reset_index(drop=True); s=np.where(x.up>.5,1,-1); 
    for b in(0,.4):
        r=S.roi(x,s,b); base=pd.concat([S.roi(x,np.full(len(x),z),b) for z in(1,-1)]).mean(); lo,hi=S.rng(r,x.day); lo2,hi2=S.rng(r-pd.concat([S.roi(x,np.full(len(x),z),b) for z in(1,-1)],axis=1).mean(axis=1),x.day)
        print(f"{nm} | boost {b} | n {len(r)} | model side {r.mean():+.1%} ({lo:+.0%} to {hi:+.0%}) | either side {base:+.1%} | gain from model range {lo2:+.1%} to {hi2:+.1%}")
