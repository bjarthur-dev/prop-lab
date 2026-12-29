"""Which contract is best for a trade match (reward paid win or lose)? Cost without the match by price, on settled Kalshi contracts at DraftKings-like cost."""
import sys; sys.path.insert(0, "engine")
import numpy as np, pandas as pd, study_predictions as S
D = pd.concat([S.load("KXBTC15M","BTC",[10,5]),S.load("KXETH15M","ETH",[10,5]),S.load("KXBTCD","BTC",[45,30,15]),S.load("KXETHD","ETH",[45,30,15])],ignore_index=True)
h = pd.read_csv("data/predictions/hist/horizons.csv.gz"); h = h[h.coin.isin(["BTC","ETH"])]; h["mid"]=(h.bid+h.ask)/2; h["day"]=pd.to_datetime(h.close,unit="s").dt.strftime("%Y-%m-%d"); h["series"]="long"
full = []
for s in ("KXBTCD","KXETHD","KXBTC15M","KXETH15M"):
    m=pd.read_csv(f"{S.H}/{s}_markets.csv.gz"); q=pd.read_csv(f"{S.H}/{s}_quotes.csv.gz").merge(m[["ticker","day","close","yes"]],on="ticker"); q["left"]=(q.close-q.t)//60; q=q[q.left.isin([45,30,15] if s.endswith("D") else [10,5])]; q=q[(q.ask>q.bid)&(q.ask-q.bid<=.06)]; q["mid"]=(q.bid+q.ask)/2; full.append(q)
D = pd.concat(full+[h],ignore_index=True)
print("price | n | paid incl fee | hit | return without match")
for a,b in [(.45,.55),(.55,.65),(.65,.75),(.75,.85),(.85,.90),(.90,.93),(.93,.96)]:
    R=[]
    for sd in (1,-1):
        c=np.where(sd>0,D.mid,1-D.mid)+.015; w=np.where(sd>0,D.yes,1-D.yes); k=(c>=a)&(c<b); cost=c[k]+np.where(c[k]<=.96,.02,.01); R.append(pd.DataFrame(dict(day=D.day[k],cost=cost,w=w[k],r=w[k]/cost-1)))
    R=pd.concat(R); lo,hi=S.rng(R.r.reset_index(drop=True),R.day.reset_index(drop=True)); print(f"{a:.0%}-{b:.0%} | {len(R)} | {R.cost.mean():.3f} | {R.w.mean():.1%} | {R.r.mean():+.1%} ({lo:+.1%} to {hi:+.1%})")
