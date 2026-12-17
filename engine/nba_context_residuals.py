"""NBA context residual study. Market miss = over_hit - books' no-vig over price (data/market_bt.csv),
explained by pre-game context: team spread, game total, home/away, back-to-back, blowout risk, recent form vs line,
minutes trend. Time-split: a pattern counts only if both halves agree. Writes Record/NBA Context Residuals.md"""
import pandas as pd,numpy as np,glob,os,re
m=pd.read_csv('data/market_bt.csv',low_memory=False).dropna(subset=['fair_over','over_hit'])
m=m.drop_duplicates(['date','player','market','line'])[['date','game','player','market','line','fair_over','over_hit','PTS','REB','AST','FG3M','PRA']]
# box -> team per player-date, minutes, history
bx=pd.concat([pd.read_csv(f) for f in glob.glob('data/box/nba/*.csv') if re.search(r'\d{4}-\d{2}-\d{2}\.csv$',f)])
bx=bx.drop_duplicates(['date','player']); bx['pra']=bx.pts+bx.reb+bx.ast
bx=bx.sort_values('date')
STAT={'player_points':'pts','player_rebounds':'reb','player_assists':'ast','player_threes':'fg3m','player_points_rebounds_assists':'pra'}
for s in set(STAT.values()): bx['f5_'+s]=bx.groupby('player')[s].transform(lambda z:z.shift(1).rolling(5,min_periods=3).mean())
bx['min_f5']=bx.groupby('player')['min'].transform(lambda z:pd.to_numeric(z,errors='coerce').shift(1).rolling(5,min_periods=3).mean())
bx['min_f15']=bx.groupby('player')['min'].transform(lambda z:pd.to_numeric(z,errors='coerce').shift(1).rolling(15,min_periods=6).mean())
td=bx[['date','team']].drop_duplicates(); td['d']=pd.to_datetime(td.date)
prev=set(zip((td.d+pd.Timedelta(days=1)).dt.strftime('%Y-%m-%d'),td.team))
bx['b2b']=[int((d,t) in prev) for d,t in zip(bx.date,bx.team)]
d=m.merge(bx[['date','player','team','b2b','min_f5','min_f15']+[c for c in bx if c.startswith('f5_')]],on=['date','player'],how='inner')
d['home']=[int(str(g).split('@')[-1]==t) for g,t in zip(d.game,d.team)]
# spreads/totals: last snapshot per day from games_*.csv
G=[]
for f in glob.glob('data/odds/nba/*/games*.csv'):
    try: x=pd.read_csv(f,usecols=['snap_et','home','away','start','book','market','name','point'])
    except Exception: continue
    G.append(x)
G=pd.concat(G); G=G[G.market.isin(['spreads','totals'])]
G['date']=(pd.to_datetime(G.start,utc=True)-pd.Timedelta(hours=5)).dt.strftime('%Y-%m-%d')
G=G[pd.to_datetime(G.snap_et,utc=True)<pd.to_datetime(G.start,utc=True)]
sp=G[G.market=='spreads'].groupby(['date','name']).point.median().reset_index().rename(columns={'name':'team','point':'spread'})
tt=G[G.market=='totals'].groupby(['date','home']).point.median().reset_index().rename(columns={'point':'total'})
d=d.merge(sp,on=['date','team'],how='left')
d['home_team']=d.game.str.split('@').str[-1]; d=d.merge(tt.rename(columns={'home':'home_team'}),on=['date','home_team'],how='left')
d['form_gap']=[(r['f5_'+STAT[r.market]]-r.line)/max(r.line,1) if pd.notna(r['f5_'+STAT[r.market]]) else np.nan for _,r in d.iterrows()]
d['min_trend']=d.min_f5-d.min_f15
d['r']=d.over_hit-d.fair_over; med=pd.to_datetime(d.date).quantile(.5); d['H']=np.where(pd.to_datetime(d.date)<=med,1,2)
F={'spread':[-30,-9.5,-3.5,3.5,9.5,30],'total':[0,220,232,260],'home':[-.5,.5,1.5],'b2b':[-.5,.5,1.5],'form_gap':[-5,-.15,-.05,.05,.15,5],'min_trend':[-40,-3,3,40]}
out=["# NBA context residuals (market miss = over hit − books' over price, pts)",f"{len(d)} lines; split {med.date()}. spread = player's team spread (− = favored). ✅ = n ≥ 100, both halves same sign, both |gap| ≥ 2.",""]
for mk,x in d.groupby('market'):
    out+=[f"## {mk} (n={len(x)})","| feature | bucket | n | H1 | H2 | |","|---|---|---|---|---|---|"]
    for f,b in F.items():
        y=x.dropna(subset=[f]).copy(); y['b']=pd.cut(y[f],b)
        for bb,z in y.groupby('b',observed=True):
            if len(z)<50: continue
            h1=z[z.H==1].r.mean()*100;h2=z[z.H==2].r.mean()*100
            ok='✅' if len(z)>=100 and np.sign(h1)==np.sign(h2) and min(abs(h1),abs(h2))>=2 else ''
            out.append(f"| {f} | {bb} | {len(z)} | {h1:+.1f} | {h2:+.1f} | {ok} |")
    out.append("")
open('Record/NBA Context Residuals.md','w').write("\n".join(out)); print("\n".join(out))
d.to_csv('/home/claude/work/nba_ctx.csv',index=False)
