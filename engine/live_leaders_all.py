"""Every game leader's real chance and the lowest DraftKings price worth taking with a 30% boost, from live lines. Needs /tmp/now.csv (player,pts,fg3m,reb,ast,min,pf). Change the game name in the filter. python engine/live_leaders_all.py LIVE.csv"""
import sys;sys.path.insert(0,'/home/claude/prop-lab-repo/engine')
import numpy as np,pandas as pd,unicodedata,re
from live_leaders import *
import glob
k=lambda n:re.sub(r'[^a-z]','',re.sub(r'\b(jr|sr|ii|iii)\b\.?','',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower()))
raw=pd.read_csv(sys.argv[1]);raw=raw[raw.game.str.contains('Brooklyn')&raw.book.ne('pick6')];print('snap',raw.snap_et.iloc[0],raw.start_et.iloc[0])
L=nv(raw);L['k']=L.player.map(k);now=pd.read_csv('/tmp/now.csv');now['k']=now.player.map(k);print('no box:',sorted(set(L.player[~L.k.isin(now.k)])))
L=L[L.book!='draftkings'];r=np.random.default_rng(7);N=300000;sm={}
pv=raw[raw.market=='player_points'].pivot_table(index=['player','book'],columns='side',values=['line','price'],aggfunc='first');print(pv[pv.index.get_level_values(0).str.contains('Murphy|Acuff|Sabonis|Brown')].to_string())
for s,mk in MK.items():
    S_=[];src=[]
    for _,p in now.iterrows():
        cur=float(p[s]);x=L[(L.k==p.k)&(L.market==mk)]
        if len(x): rem=fit_rest(x,cur,K[s]);src.append(f"{x.book.nunique()}bk")
        else: rem=max(cur,.5)*.45/.55*(.6 if p['min']<9 else 1);src.append('pace')
        lam=r.gamma(rem/(K[s]-1),K[s]-1,N) if K[s]>1.001 else np.full(N,rem);S_.append(cur+r.poisson(lam))
    sm[s]=(np.stack(S_,1),src)
sm['pra']=(sm['pts'][0]+sm['reb'][0]+sm['ast'][0],sm['pts'][1])
for s,(M,src) in sm.items():
    t=M==M.max(1,keepdims=True);sh=(t/t.sum(1,keepdims=True)).mean(0);print('==',s)
    for i in np.argsort(-sh)[:6]:
        q=sh[i];d=1+(1/q-1)/1.3;a=lambda d:round(-100/(d-1)) if d<2 else round(100*(d-1));print(f"{now.player[i]:20s} now {now[s][i] if s!='pra' else now.pts[i]+now.reb[i]+now.ast[i]} proj {M[:,i].mean():.1f} chance {q:.3f} fair {a(1/q)} break-even boosted {a(d)} +8% {a(1+(1.08/q-1)/1.3)} {src[i]}")
