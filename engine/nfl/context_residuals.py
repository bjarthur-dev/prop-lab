"""Context residual study: does game context explain where NFL prop prices miss?
Target = outcome minus books' no-vig consensus (the market's miss). Features are known before kickoff.
Time-split: fit/measure on first half of dates, check the same sign on the second half.
Input: /home/claude/work/nfl_cal.csv (from prop_calibration.py), engine/data/nfl/pbp_2026_slim.csv.gz"""
import pandas as pd,numpy as np,re,sys
c=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else '/home/claude/work/nfl_cal.csv')
pbp=pd.read_csv('engine/data/nfl/pbp_2026_slim.csv.gz',low_memory=False)
g=pbp.groupby('game_id').agg(game_date=('game_date','first'),home=('home_team','first'),away=('away_team','first'),spread=('spread_line','first'),total=('total_line','first'),roof=('roof','first'),wind=('wind','first')).reset_index()
# player -> team per game
rows=[]
for col in ['passer_player_name','rusher_player_name','receiver_player_name']:
    x=pbp[pbp[col].notna()][['game_id','game_date',col,'posteam']].rename(columns={col:'nm'});rows.append(x)
pt=pd.concat(rows).drop_duplicates(['game_id','nm'])
pt['k']=pt.nm.str.lower().str.replace('.','',regex=False).str.replace('-','',regex=False).str.replace("'","",regex=False)
pt=pt.merge(g,on=['game_id','game_date'])
pt['is_home']=(pt.posteam==pt.home).astype(int)
pt['team_fav']=np.where(pt.is_home==1,pt.spread,-pt.spread)   # + = player's team favored by X
pt['dome']=pt.roof.isin(['dome','closed']).astype(int)
# recent form: player's stat average over previous 4 games
stat_cols={'rec':('receiver_player_name','complete_pass'),'rec_yds':('receiver_player_name','receiving_yards'),'rush_att':('rusher_player_name','rush_attempt'),'rush_yds':('rusher_player_name','rushing_yards'),'pass_yds':('passer_player_name','receiving_yards')}
form=[]
for s,(col,v) in stat_cols.items():
    x=pbp[pbp[col].notna()].groupby(['game_date',col])[v].sum().reset_index().rename(columns={col:'nm',v:'val'}).sort_values('game_date')
    x['f4']=x.groupby('nm').val.transform(lambda z:z.shift(1).rolling(4,min_periods=2).mean())
    x['k']=x.nm.str.lower().str.replace('.','',regex=False).str.replace('-','',regex=False).str.replace("'","",regex=False);x['stat']=s
    form.append(x[['game_date','k','stat','f4']])
form=pd.concat(form)
d=c.merge(pt[['game_date','k','team_fav','total','is_home','dome','wind']],on=['game_date','k'],how='left').merge(form,on=['game_date','k','stat'],how='left')
d=d.dropna(subset=['team_fav'])
d['r']=d.y-d.p; med=pd.to_datetime(d.game_date).quantile(.5); d['H']=np.where(pd.to_datetime(d.game_date)<=med,1,2)
d['form_gap']=(d.f4-d.line)/d.line.clip(lower=1)    # + = recent form above the line
feats={'team_fav':[-30,-3.5,3.5,30],'total':[0,42,47,80],'form_gap':[-5,-.15,.15,50],'is_home':[-.5,.5,1.5],'dome':[-.5,.5,1.5]}
out=["# NFL context residuals (market miss = over hit − books' over price, in pts)",f"{len(d)} lines with game context; split {med.date()}. Keep a pattern only if both halves agree and the cell has n ≥ 60.",""]
for s in ['rush_att','rush_yds','rec','rec_yds','pass_yds']:
    x=d[d.stat==s];out+=[f"## {s} (n={len(x)})","| feature | bucket | n | H1 | H2 | both agree |","|---|---|---|---|---|---|"]
    for f,b in feats.items():
        y=x.dropna(subset=[f]).copy();y['b']=pd.cut(y[f],b)
        for bb,z in y.groupby('b',observed=True):
            if len(z)<30: continue
            h1=z[z.H==1].r.mean()*100;h2=z[z.H==2].r.mean()*100
            ok='✅' if len(z)>=60 and np.sign(h1)==np.sign(h2) and min(abs(h1),abs(h2))>=3 else ''
            out.append(f"| {f} | {bb} | {len(z)} | {h1:+.1f} | {h2:+.1f} | {ok} |")
    out.append("")
open('Record/NFL Context Residuals.md','w').write("\n".join(out));print("\n".join(out))
