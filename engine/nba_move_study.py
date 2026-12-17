"""NBA: does intraday line movement (earliest vs latest pre-tip consensus at the SAME line) predict the market miss
at the latest quote? If moves keep going, bet with the move late. Strict time-split + z."""
import pandas as pd,numpy as np,glob,re,os
def imp(o): return np.where(o>0,100/(o+100),-o/(-o+100))
W={'pinnacle':2,'fanduel':1.5}
res=pd.read_csv('data/market_bt.csv',low_memory=False).dropna(subset=['over_hit']).drop_duplicates(['date','player','market','line'])[['date','player','market','line','over_hit']]
rows=[]
for day in sorted(os.listdir('data/odds/nba')):
    fs=[f for f in glob.glob(f'data/odds/nba/{day}/*.csv') if re.search(r'/(board|pregame|close|open)_\d+\.csv$',f)]
    if not fs: continue
    snaps=[]
    for f in fs:
        try: x=pd.read_csv(f,usecols=['snap_et','start_et','book','market','player','line','over','under'])
        except Exception: continue
        snaps.append(x)
    if not snaps: continue
    x=pd.concat(snaps).dropna(subset=['over','under']); x=x[x.book!='draftkings']
    x=x[pd.to_datetime(x.snap_et,utc=True)<pd.to_datetime(x.start_et,utc=True)]
    po,pu=imp(x.over.values),imp(x.under.values); x['p']=po/(po+pu); x['w']=x.book.map(lambda b:W.get(b,1))
    x['snap']=x.snap_et.str[:16]
    g=x.groupby(['player','market','line','snap']).apply(lambda z:pd.Series({'p':np.average(z.p,weights=z.w),'n':len(z),'t':z.snap_et.iloc[0]}),include_groups=False).reset_index()
    g=g[g.n>=4].sort_values('t')
    a=g.groupby(['player','market','line']).agg(p0=('p','first'),p1=('p','last'),t0=('t','first'),t1=('t','last')).reset_index()
    a=a[a.t0!=a.t1]; a['date']=day; rows.append(a)
A=pd.concat(rows).merge(res,on=['date','player','market','line'])
A['move']=A.p1-A.p0; A['r']=A.over_hit-A.p1; med=pd.to_datetime(A.date).quantile(.5); A['H']=np.where(pd.to_datetime(A.date)<=med,1,2)
A['mb']=pd.cut(A.move,[-1,-.04,-.015,.015,.04,1])
out=[]
for b,z in A.groupby('mb',observed=True):
    se=np.sqrt((z.p1*(1-z.p1)).sum())/len(z); out.append((str(b),len(z),round(z.r.mean()*100,1),round(z.r.mean()/se,2),round(z[z.H==1].r.mean()*100,1),round(z[z.H==2].r.mean()*100,1)))
R=pd.DataFrame(out,columns=['move (over prob, early→late)','n','miss vs late','z','H1','H2']);print(len(A),'lines');print(R.to_string(index=False))
b=np.polyfit(A.move,A.r,1)[0];print('slope (miss per unit move)',round(b,3))
open('Record/Research Log.md','a').write(f"\n\n## 2026-12-17 (round 5) NBA intraday move → miss at latest quote ({len(A)} lines, same line early vs late, 4+ books, DK excluded)\n"+R.to_markdown(index=False)+f"\nSlope of miss on move: {b:.3f} (positive = moves keep going after our latest pull).\n")
