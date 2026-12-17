"""NFL prop calibration v2 — exact void handling via nflverse snap counts.
A line counts only if the player played >=1 offensive snap that game (active). Active with no touches = 0 (over loses).
Not in snap counts with offense snaps = inactive -> void (dropped). Then base gaps + strict context tests (spread/total/home,
usage-share trend, opponent defense) on the clean population. Writes Record/NFL Calibration v2.md"""
import pandas as pd,numpy as np,re
c=pd.read_csv('/home/claude/work/nfl_cal.csv')
sn=pd.read_csv('engine/data/nfl/snap_counts_2026.csv')
pbp=pd.read_csv('engine/data/nfl/pbp_2026_slim.csv.gz',low_memory=False)
gi=pbp.groupby('game_id').agg(game_date=('game_date','first'),home=('home_team','first'),away=('away_team','first'),spread=('spread_line','first'),total=('total_line','first')).reset_index()
sn=sn.merge(gi,on='game_id',how='inner')
def key(n):
    n=re.sub(r"\b(Jr|Sr|II|III|IV)\.?$","",str(n)).strip(); p=n.replace("'","").split()
    return (p[0][0]+"."+"".join(p[1:])).lower().replace(".","").replace("-","") if len(p)>1 else n.lower()
sn['k']=sn.player.map(key); sn=sn[sn.offense_snaps>0]
sn['is_home']=(sn.team==sn.home).astype(int); sn['team_fav']=np.where(sn.is_home==1,sn.spread,-sn.spread)
act=sn[['game_date','k','team','opponent','is_home','team_fav','total','offense_pct','position']].drop_duplicates(['game_date','k'])
d=c.merge(act,on=['game_date','k'],how='inner')      # active players only (inactives = void)
d['r']=d.y-d.p; med=pd.to_datetime(d.game_date).quantile(.5); d['H']=np.where(pd.to_datetime(d.game_date)<=med,1,2)
out=["# NFL Calibration v2 (void-exact via snap counts)",f"{len(d)} of {len(c)} lines kept (player had ≥1 offensive snap). Split {med.date()}.","","| stat | n | books said (over) | over hit | gap | H1 | H2 | ± |","|---|---|---|---|---|---|---|---|"]
for s,x in d.groupby('stat'):
    se=np.sqrt((x.p*(1-x.p)).sum())/len(x)
    out.append(f"| {s} | {len(x)} | {x.p.mean()*100:.1f}% | {x.y.mean()*100:.1f}% | {x.r.mean()*100:+.1f} | {x[x.H==1].r.mean()*100:+.1f} | {x[x.H==2].r.mean()*100:+.1f} | {se*100:.1f} |")
# usage share trend (team share of targets/carries), last 2 vs prior 4
for kind,col,flag in [('tgt','receiver_player_name',None),('car','rusher_player_name','rush_attempt')]:
    x=pbp[pbp[col].notna()] if flag is None else pbp[pbp[col].notna()&(pbp[flag]==1)]
    u=x.groupby(['game_date','posteam',col]).size().rename('n').reset_index().rename(columns={col:'nm'})
    u['sh']=u.n/u.groupby(['game_date','posteam']).n.transform('sum'); u=u.sort_values('game_date')
    u['tr']=u.groupby('nm').sh.transform(lambda z:z.shift(1).rolling(2,min_periods=2).mean()-z.shift(3).rolling(4,min_periods=2).mean())
    u['k']=u.nm.str.lower().str.replace('.','',regex=False).str.replace('-','',regex=False).str.replace("'","",regex=False)
    d=d.merge(u[['game_date','k','tr']].rename(columns={'tr':'tr_'+kind}).drop_duplicates(['game_date','k']),on=['game_date','k'],how='left')
d['share_trend']=np.where(d.stat.isin(['rush_att','rush_yds']),d.tr_car,d.tr_tgt)
feats={'team_fav':[-30,-3.5,3.5,30],'total':[0,42,47,80],'is_home':[-.5,.5,1.5],'share_trend':[-1,-.05,.05,1],'offense_pct':[0,.5,.8,1.01]}
rows=[]
for s,x in d.groupby('stat'):
    for f,b in feats.items():
        y=x.dropna(subset=[f]).copy(); y['b']=pd.cut(y[f],b)
        for bb,z in y.groupby('b',observed=True):
            if len(z)<60: continue
            rr=z.r-x.r.mean(); se=np.sqrt((z.p*(1-z.p)).sum())/len(z)
            rows.append((s,f,str(bb),len(z),round(rr.mean()*100,1),round(rr.mean()/se,2),round(rr[z.H==1].mean()*100,1),round(rr[z.H==2].mean()*100,1)))
R=pd.DataFrame(rows,columns=['stat','feat','bucket','n','extra','z','H1','H2']); R['pass']=(R.z.abs()>=2.5)&(np.sign(R.H1)==np.sign(R.H2))
out+=["",f"## Context extra beyond base ({len(R)} cells; ≈{len(R)*0.0124:.1f} pass by chance). offense_pct is same-game (look-ahead) — diagnostic only.","",R.sort_values('z').to_markdown(index=False)]
open('Record/NFL Calibration v2.md','w').write("\n".join(out)); print("\n".join(out[:12])); print(R[R['pass']].to_string(index=False))
