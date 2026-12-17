"""NBA: when a regular teammate (avg >= 28 min over prior 5 games) is missing from today's box score, does the market
underprice the other players' overs? Market miss = over_hit - no-vig over price. Strict test vs each market's base miss."""
import pandas as pd,numpy as np,glob,re
d=pd.read_csv('/home/claude/work/nba_ctx.csv')
bx=pd.concat([pd.read_csv(f) for f in glob.glob('data/box/nba/*.csv') if re.search(r'\d{4}-\d{2}-\d{2}\.csv$',f)]).drop_duplicates(['date','player'])
bx['min']=pd.to_numeric(bx['min'],errors='coerce'); bx=bx.sort_values('date')
bx['m5']=bx.groupby('player')['min'].transform(lambda z:z.shift(1).rolling(5,min_periods=3).mean())
dates=sorted(bx.date.unique()); played=set(zip(bx.date,bx.player))
# regulars: last known team and m5>=28 as of each date; missing today while team played
last=bx[['date','player','team','m5']].copy()
team_days=bx.groupby(['date','team']).size().reset_index()[['date','team']]
miss=[]
for (dt,tm) in zip(team_days.date,team_days.team):
    prior=last[(last.date<dt)&(last.team==tm)].groupby('player').tail(1)
    prior=prior[(prior.m5>=28)&(pd.to_datetime(dt)-pd.to_datetime(prior.date)<=pd.Timedelta(days=6))]
    out=[p for p in prior.player if (dt,p) not in played]
    miss.append((dt,tm,len(out)))
M=pd.DataFrame(miss,columns=['date','team','n_out'])
d=d.merge(M,on=['date','team'],how='left'); d['n_out']=d.n_out.fillna(0)
d['star_out']=(d.n_out>=1).astype(int)
rows=[]
for mk,x in d.groupby('market'):
    for v in [0,1]:
        z=x[x.star_out==v]
        rr=z.r-x.r.mean(); se=np.sqrt((z.fair_over*(1-z.fair_over)).sum())/len(z)
        rows.append((mk,v,len(z),round(rr.mean()*100,1),round(rr.mean()/se,2),round(rr[z.H==1].mean()*100,1),round(rr[z.H==2].mean()*100,1)))
R=pd.DataFrame(rows,columns=['market','teammate_out','n','extra','z','H1','H2']); print(R.to_string(index=False))
open('Record/Research Log.md','a').write("\n\n## 2026-12-17 (round 4) NBA regular teammate (≥28 min) missing today\n"+R.to_markdown(index=False)+"\n")
