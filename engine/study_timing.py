"""Place now or wait: replays every logged day price by price. python engine/study_timing.py  -> prints the tables in Record/Timing Study.md. The curve and the 2 / 1.5 / 1% bars are in timing() in DraftKings/desk/index.html."""
import pandas as pd,glob,json,numpy as np
d=pd.concat([pd.read_csv(f) for f in sorted(glob.glob('data/picks/*.csv.gz'))],ignore_index=True);
import pandas as pd,numpy as np,json,itertools,collections
fix=json.load(open('data/over_fix.json'))['fix'];d['date']=d.date.astype(str)
dec=lambda o:1+o/100 if o>0 else 1-100/o
E=collections.defaultdict(list)
for r in d.itertuples():
    for q in json.loads(r.path):
        if q[4] is None or q[0]>=r.start-600: continue
        E[(r.sport,r.date)].append((q[0],r.Index,r.game,r.player,r.market,q[1],q[2],q[3],q[4]+fix.get(f'{r.sport}|{r.market}',fix.get(r.sport+'|*',0)),q[6] if len(q)>6 else 5,r.start,r.actual,r.played))
def win(a,l,s): return None if a is None or a!=a or a==l else (a>l)==(s=='O')
out=[]
for (sp,dt),L in E.items():
    if sp not in('nba','nfl'): continue
    T=sorted({x[0]//600 for x in L});times=[]
    for t in T:
        if not times or t-times[-1]>1: times.append(t)
        else: times[-1]=t
    last=max(x[10] for x in L)
    for t in times:
        now=(t+1)*600;cur={}
        for x in L:
            if x[0]<=now and x[0]>now-3300 and x[10]>now: 
                if x[1] not in cur or cur[x[1]][0]<x[0]: cur[x[1]]=x
        leg=[]
        for x in cur.values():
            if x[9]<4: continue
            for s,o,p in(('O',x[6],x[8]),('U',x[7],1-x[8])):
                if not o or p<.4 or p>.78: continue
                D=dec(o);v=p*D-1
                if v>-.04: leg.append((v,p,D,x[2],x[3],x[4],x[5],s,x[11],x[12],x[10]))
        if len(leg)<10: continue
        rec=dict(sp=sp,date=dt,t=now,h=(last-now)/3600,n=len(leg),ng=len({z[3] for z in leg}))
        # no sweat single: refund worth 68%
        b=max(leg,key=lambda z:(lambda w,c,p:p*w-(1-p)*c-.5*p*(1-p)*(w+c)**2*10/173)(z[2]-1,.32,z[1]));rec|=dict(ns_v=b[0],ns_ev=b[1]*(b[2]-1)-(1-b[1])*.32,ns_w=win(b[8],b[6],b[7]) if b[9]==1 else None,ns_D=b[2],ns_st=b[10])
        # 3 legs from different games, 50% boost, growth for the bankroll
        P=sorted(leg,reverse=True)[:45];B=None
        for c in itertools.combinations(P,3):
            if len({z[3] for z in c})<3: continue
            p=c[0][1]*c[1][1]*c[2][1];X=c[0][2]*c[1][2]*c[2][2];w=1.5*(X-1);e=p*w-(1-p)
            if e<=0: continue
            z=min(.115,e/w/3);g=e*z-p*(1-p)*(w+1)**2*z*z/2
            if B is None or g>B[0]: B=(g,p,X,e,c)
        if B:
            W=[win(z[8],z[6],z[7]) if z[9]==1 else None for z in B[4]];F=np.prod([1+z[0] for z in B[4]])**(1/3)-1;rec|=dict(b_f=F,b_g=B[0],b_ev=B[3],b_p=B[1],b_X=B[2],b_w=None if any(w is None for w in W) else all(W),b_st=min(z[10] for z in B[4]))
        out.append(rec)
o=pd.DataFrame(out);o.to_pickle('engine/out/timing_sim.pkl');print(len(o),o.groupby('sp').date.nunique())
from sklearn.linear_model import LogisticRegression as LR
o=pd.read_pickle('engine/out/timing_sim.pkl').sort_values(['sp','date','t']).reset_index(drop=True);rng=np.random.default_rng(4)
def run(x,col,th,ev,w,D,kind):
    R=[]
    for (sp,dt),g in x.groupby(['sp','date']):
        g=g.dropna(subset=[col]); 
        if len(g)<3: continue
        c=None
        for r in g.itertuples():
            v=getattr(r,col)
            if v>=th(r.h): c=r;break
        if c is None: c=list(g.itertuples())[-1]
        rw=getattr(c,w);real=np.nan if rw is None or rw!=rw else ((1.5*(getattr(c,D)-1) if kind=='b' else getattr(c,D)-1) if rw else (-1 if kind=='b' else -.32))
        R.append((dt,getattr(c,ev),getattr(c,col),real,c.h))
    return pd.DataFrame(R,columns=['d','ev','v','real','h'])
P={'first look of the day':lambda h:-9,'always the last look':lambda h:9,'2% any time':lambda h:.02,'2% early, 1.5 mid, 1 late':lambda h:.02 if h>6 else .015 if h>3 else .01,'2.5% early, 2 mid, 1.25 late':lambda h:.025 if h>6 else .02 if h>3 else .0125,'3/2/1':lambda h:.03 if h>6 else .02 if h>3 else .01,'1% any time':lambda h:.01}
for kind,col,ev,w,D in(('b','b_f','b_ev','b_w','b_X'),('n','ns_v','ns_ev','ns_w','ns_D')):
    print('\n','BOOST 3 legs 50%' if kind=='b' else 'NO SWEAT single')
    for k,th in P.items():
        r=run(o,col,th,ev,w,D,kind);a=r[r.d<=np.sort(r.d.unique())[len(r.d.unique())//2]];b=r.drop(a.index);q=r.real.dropna().values;ci=np.percentile([rng.choice(q,len(q)).mean() for _ in range(2000)],[5,95])
        print(f"  {k:30s} days {len(r)} promised {r.ev.mean()*100:+.1f}% (first half {a.ev.mean()*100:+.1f} second {b.ev.mean()*100:+.1f}) per leg {r.v.mean()*100:+.2f}%  real {q.mean()*100:+.0f}% ({ci[0]*100:+.0f} to {ci[1]*100:+.0f}) hours out {r.h.mean():.1f}")
# chance a later look beats it
x=o.copy()
for col in('b_f','ns_v'):
    y=x.dropna(subset=[col]).copy();y['later']=y[::-1].groupby(['sp','date'])[col].transform(lambda s:s.shift(1).cummax());y=y[y.h>1].copy();y['b']=(y.later>y[col]).astype(int);X=np.c_[y[col]*100,np.log(y.h)];m=LR(C=100).fit(X,y.b);print(col,'intercept',m.intercept_.round(3),'per 1% value, log hours',m.coef_.round(3),'n',len(y));
    for v in(-1,0,1,2,3): print('  value',v,[f"{h}h {m.predict_proba([[v,np.log(h)]])[0,1]:.0%}" for h in(1.5,3,6,10)])
