"""NFL context round 2: opponent defense vs stat, usage-share trend, wind. Strict test: effect beyond the stat's base miss,
z-score, both halves agree. Appends to Record/NFL Context Residuals.md"""
import pandas as pd,numpy as np
exec(open('engine/nfl/context_residuals.py').read().split("feats=")[0])   # builds d (lines + context)
pb=pbp.copy(); pb['gd']=pd.to_datetime(pb.game_date)
# opponent defense: yards allowed per game (rush yds, rec yds, pass yds) over previous 4 games, relative to league
gm=pb.groupby(['game_id','game_date','defteam']).agg(ra_yds=('rushing_yards','sum'),ra_att=('rush_attempt','sum'),pa_yds=('receiving_yards','sum'),rec_n=('complete_pass','sum')).reset_index().sort_values('game_date')
for c in ['ra_yds','ra_att','pa_yds','rec_n']:
    gm['o_'+c]=gm.groupby('defteam')[c].transform(lambda z:z.shift(1).rolling(4,min_periods=2).mean())
    gm['o_'+c]=gm['o_'+c]/gm[c].mean()-1        # + = defense allows more than league average
opp=pt[['game_id','game_date','k','posteam','home','away']].copy(); opp['defteam']=np.where(opp.posteam==opp.home,opp.away,opp.home)
opp=opp.merge(gm[['game_id','defteam','o_ra_yds','o_ra_att','o_pa_yds','o_rec_n']],on=['game_id','defteam'],how='left')
d=d.merge(opp[['game_date','k','o_ra_yds','o_ra_att','o_pa_yds','o_rec_n']].drop_duplicates(['game_date','k']),on=['game_date','k'],how='left')
d['opp_def']=np.select([d.stat.isin(['rush_yds']),d.stat.eq('rush_att'),d.stat.isin(['rec_yds','pass_yds']),d.stat.eq('rec')],[d.o_ra_yds,d.o_ra_att,d.o_pa_yds,d.o_rec_n],np.nan)
# usage share trend: player's share of team carries (RB) / targets (WR/TE) last 2 games vs previous 4
tg=pb[pb.receiver_player_name.notna()].groupby(['game_date','posteam','receiver_player_name']).size().rename('n').reset_index().rename(columns={'receiver_player_name':'nm'}); tg['kind']='tgt'
ca=pb[pb.rusher_player_name.notna()&(pb.rush_attempt==1)].groupby(['game_date','posteam','rusher_player_name']).size().rename('n').reset_index().rename(columns={'rusher_player_name':'nm'}); ca['kind']='car'
u=pd.concat([tg,ca]); u['team_n']=u.groupby(['game_date','posteam','kind']).n.transform('sum'); u['sh']=u.n/u.team_n; u=u.sort_values('game_date')
u['sh2']=u.groupby(['nm','kind']).sh.transform(lambda z:z.shift(1).rolling(2,min_periods=2).mean())
u['sh6']=u.groupby(['nm','kind']).sh.transform(lambda z:z.shift(3).rolling(4,min_periods=2).mean())
u['share_trend']=u.sh2-u.sh6
u['k']=u.nm.str.lower().str.replace('.','',regex=False).str.replace('-','',regex=False).str.replace("'","",regex=False)
d['kind']=np.where(d.stat.isin(['rush_att','rush_yds']),'car','tgt')
d=d.merge(u[['game_date','k','kind','share_trend']].drop_duplicates(['game_date','k','kind']),on=['game_date','k','kind'],how='left')
d['windy']=(pd.to_numeric(d.wind,errors='coerce')>=15).astype(float).where(d.wind.notna())
feats={'opp_def':[-1,-.15,.15,3],'share_trend':[-1,-.05,.05,1],'windy':[-.5,.5,1.5]}
rows=[]
for s,x in d.groupby('stat'):
    for f,b in feats.items():
        y=x.dropna(subset=[f]).copy(); y['b']=pd.cut(y[f],b)
        for bb,z in y.groupby('b',observed=True):
            if len(z)<60: continue
            rr=z.r-x.r.mean(); se=np.sqrt((z.p*(1-z.p)).sum())/len(z)
            rows.append((s,f,str(bb),len(z),round(rr.mean()*100,1),round(rr.mean()/se,2),round(rr[z.H==1].mean()*100,1),round(rr[z.H==2].mean()*100,1)))
R=pd.DataFrame(rows,columns=['stat','feat','bucket','n','extra','z','H1','H2'])
R['pass']=(R.z.abs()>=2.5)&(np.sign(R.H1)==np.sign(R.H2))
txt=["","## Round 2 (2026-12-17): opponent defense, usage-share trend, wind — extra beyond base miss",f"{len(R)} cells; expected |z|≥2.5 by chance ≈ {len(R)*0.0124:.1f}.","",R.to_markdown(index=False)]
open('Record/NFL Context Residuals.md','a').write("\n".join(txt)); print(R.sort_values('z').to_string(index=False))
