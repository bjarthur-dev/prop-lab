"""Price every game in an NFL nflx file with Playbook leans + context (multi-game version of tonight.py).
Usage: python engine/nfl/slate.py NFLX_FILE GAMES_FILE [--csv OUT]
Spread per game is taken from the Pinnacle (else consensus) spread in GAMES_FILE. Prints fair per exact line (5+ books) and DK value."""
import sys,pandas as pd,numpy as np,re
sys.path.insert(0,'engine'); from leans import adjust
f,gf=sys.argv[1],sys.argv[2]; out_csv=sys.argv[sys.argv.index('--csv')+1] if '--csv' in sys.argv else None
AB={'Arizona Cardinals':'ARI','Atlanta Falcons':'ATL','Baltimore Ravens':'BAL','Buffalo Bills':'BUF','Carolina Panthers':'CAR','Chicago Bears':'CHI','Cincinnati Bengals':'CIN','Cleveland Browns':'CLE','Dallas Cowboys':'DAL','Denver Broncos':'DEN','Detroit Lions':'DET','Green Bay Packers':'GB','Houston Texans':'HOU','Indianapolis Colts':'IND','Jacksonville Jaguars':'JAX','Kansas City Chiefs':'KC','Las Vegas Raiders':'LV','Los Angeles Chargers':'LAC','Los Angeles Rams':'LA','Miami Dolphins':'MIA','Minnesota Vikings':'MIN','New England Patriots':'NE','New Orleans Saints':'NO','New York Giants':'NYG','New York Jets':'NYJ','Philadelphia Eagles':'PHI','Pittsburgh Steelers':'PIT','San Francisco 49ers':'SF','Seattle Seahawks':'SEA','Tampa Bay Buccaneers':'TB','Tennessee Titans':'TEN','Washington Commanders':'WAS'}
def ip(p): return 100/(p+100) if p>0 else -p/(-p+100)
def dec(p): return 1+p/100 if p>0 else 1+100/-p
W={'pinnacle':2,'fanduel':1.5}; MK={'player_rush_attempts':'rush_att','player_rush_yds':'rush_yds','player_receptions':'rec','player_reception_yds':'rec_yds','player_pass_yds':'pass_yds','player_pass_attempts':'pass_att','player_pass_completions':'pass_cmp'}
g=pd.read_csv(gf); sp=g[g.market=='spreads']
def home_fav(home):
    x=sp[sp.name==home]; x=x[x.book=='pinnacle'] if (x.book=='pinnacle').any() else x
    return -float(x.point.median()) if len(x) else 0.0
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
d=pd.read_csv(f); d['market']=d.market.str.replace('_alternate','')
QBS=set(d[d.market=='player_pass_yds'].player)
out=[]
for game,dg in d.groupby('game'):
    away,home=game.split('@'); hf=home_fav(home)
    m=dg[dg.market.isin(MK)]
    for (mk,pl,ln),z in m.groupby(['market','player','line']):
        pv=z.pivot_table(index='book',columns='side',values='price',aggfunc='first')
        if not {'Over','Under'}<=set(pv.columns): continue
        dk=pv.loc['draftkings'].to_dict() if 'draftkings' in pv.index else {}
        pv=pv.drop('draftkings',errors='ignore').dropna()
        if len(pv)<5: continue
        ps=[ip(r.Over)/(ip(r.Over)+ip(r.Under)) for r in pv.itertuples()]
        po=np.average(ps,weights=[W.get(b,1) for b in pv.index]); sd=float(np.std(ps))
        st=MK[mk]; kind='car' if st in('rush_att','rush_yds') else 'tgt'
        tr,tm=share.get((kind,key_full(pl)),(None,None))
        fav=None
        if tm: fav=hf if tm==AB.get(home) else (-hf if tm==AB.get(away) else None)
        pa=adjust(po,'NFL',st,ln,{'team_fav':fav,'share_trend':tr,'pos':'QB' if pl in QBS else None}) if st in('rush_att','rush_yds','rec','rec_yds','pass_yds') else po
        for side,p_raw,p_adj in [('MORE',po,pa),('LESS',1-po,1-pa)]:
            o=dk.get('Over' if side=='MORE' else 'Under')
            out.append(dict(game=f"{AB.get(away,away)}@{AB.get(home,home)}",player=pl,team=tm,stat=st,line=ln,side=side,books=len(pv),sd=round(sd,3),raw_p=round(p_raw,3),adj_p=round(p_adj,3),dk=o,dk_value=None if o is None or pd.isna(o) else round(p_adj*dec(o),3),team_fav=fav))
X=pd.DataFrame(out)
if out_csv: X.to_csv(out_csv,index=False)
pd.set_option('display.width',220)
print(X[X.sd<=.035].sort_values('dk_value',ascending=False).head(30).to_string(index=False))
