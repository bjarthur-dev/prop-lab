"""Price an NFL nflx odds file with Playbook leans + context. Usage: python engine/nfl/tonight.py FILE HOME_FAV_PTS
HOME_FAV_PTS = points the HOME team is favored by (negative if underdog). Prints fair over/under per main line (5+ books)."""
import sys,pandas as pd,numpy as np,re
sys.path.insert(0,'engine'); from leans import adjust
f=sys.argv[1]; home_fav=float(sys.argv[2])
d=pd.read_csv(f); g=d.game.iloc[0]; away,home=g.split('@')
def ip(p): return 100/(p+100) if p>0 else -p/(-p+100)
W={'pinnacle':2,'fanduel':1.5}; MK={'player_rush_attempts':'rush_att','player_rush_yds':'rush_yds','player_receptions':'rec','player_reception_yds':'rec_yds','player_pass_yds':'pass_yds'}
pbp=pd.read_csv('engine/data/nfl/pbp_2026_slim.csv.gz',low_memory=False,usecols=['game_date','posteam','receiver_player_name','rusher_player_name','rush_attempt'])
def key_full(n):
    n=re.sub(r"\b(Jr|Sr|II|III|IV)\.?$","",str(n)).strip(); p=n.replace("'","").split(); return (p[0][0]+"."+p[-1]).lower() if len(p)>1 else n.lower()
share={}
for kind,col,flt in [('tgt','receiver_player_name',None),('car','rusher_player_name','rush_attempt')]:
    x=pbp[pbp[col].notna()] if flt is None else pbp[pbp[col].notna()&(pbp[flt]==1)]
    u=x.groupby(['game_date','posteam',col]).size().rename('n').reset_index()
    u['sh']=u.n/u.groupby(['game_date','posteam']).n.transform('sum'); u=u.sort_values('game_date')
    for nm,z in u.groupby(col):
        s=z.sh.values
        if len(s)>=4: share[(kind,nm.lower())]=(s[-2:].mean()-s[-6:-2].mean(),z.posteam.iloc[-1])
TEAMS={'San Francisco 49ers':'SF','Los Angeles Chargers':'LAC'}
m=d[d.market.isin(MK)]; out=[]
for (mk,pl,ln),z in m.groupby(['market','player','line']):
    pv=z.pivot_table(index='book',columns='side',values='price',aggfunc='first')
    if not {'Over','Under'}<=set(pv.columns): continue
    dk=pv.loc['draftkings'].to_dict() if 'draftkings' in pv.index else {}
    pv=pv.drop('draftkings',errors='ignore').dropna()
    if len(pv)<5: continue
    po=np.average([ip(r.Over)/(ip(r.Over)+ip(r.Under)) for r in pv.itertuples()],weights=[W.get(b,1) for b in pv.index])
    st=MK[mk]; kind='car' if st in('rush_att','rush_yds') else 'tgt'
    tr,tm=share.get((kind,key_full(pl)),(None,None))
    fav=None
    if tm: fav=home_fav if tm==TEAMS.get(home,home) else -home_fav
    pa=adjust(po,'NFL',st,ln,{'team_fav':fav,'share_trend':tr})
    out.append((pl,st,ln,len(pv),round(po,3),round(pa,3),round(1-pa,3),dk.get('Over'),dk.get('Under'),None if tr is None else round(tr,3),fav))
X=pd.DataFrame(out,columns=['player','stat','line','n','raw_over','adj_over','adj_under','dk_over','dk_under','share_trend','team_fav'])
X['best']=X[['adj_over','adj_under']].max(axis=1); X['side']=np.where(X.adj_over>X.adj_under,'MORE','LESS')
print(X.sort_values('best',ascending=False).to_string(index=False))
