"""Price an NBA slate with Playbook v2 rules. Usage:
  python engine/nba/price_slate.py ODDS_CSV [--pick6 PICK6_CSV] [--out "Name1,Name2"] [--after HH:MM]
- fair = no-vig consensus at the exact line, DK excluded, Pinnacle x2 / FanDuel x1.5, >=5 books, SD <= .035
- leans via engine/leans.py; --out = players ruled OUT (a >=28-min regular who played in one of his team's last 3 games -> teammate_out; long-term outs are already priced in)
- DK value = adj p x DK decimal; tier hint from book count / lean-only
- with --pick6: only lines Pick6 offers on BOTH sides, at the exact Pick6 line (rule 9b)"""
import sys,argparse,glob,re,pandas as pd,numpy as np
sys.path.insert(0,'engine'); from leans import adjust
a=argparse.ArgumentParser(); a.add_argument('odds'); a.add_argument('--pick6'); a.add_argument('--out',default=''); a.add_argument('--after',default='00:00'); a.add_argument('--csv'); x=a.parse_args()
ST={'player_points':'points','player_rebounds':'rebounds','player_assists':'assists','player_threes':'threes','player_points_rebounds_assists':'pra'}
def ip(o):
    o=np.asarray(o,dtype=float); return np.where(o>0,100/(np.abs(o)+100),np.abs(o)/(np.abs(o)+100))
def dec(o): return 1+o/100 if o>0 else 1+100/abs(o)
W={'pinnacle':2,'fanduel':1.5}
d=pd.read_csv(x.odds); d=d[d.market.isin(ST)&(d.start_et.str[11:16]>=x.after)]
# team + recent minutes from box scores
bx=pd.concat([pd.read_csv(f) for f in glob.glob('data/box/nba/*.csv') if re.search(r'\d{4}-\d{2}-\d{2}\.csv$',f)]).drop_duplicates(['date','player']).sort_values('date')
bx['min']=pd.to_numeric(bx['min'],errors='coerce'); last=bx.groupby('player').tail(5).groupby('player').agg(team=('team','last'),m5=('min','mean'))
outs=[s.strip() for s in x.out.split(',') if s.strip()]
# official NBA injury report (engine/cloud/nba_injuries.py): add today's Out/Doubtful players automatically
try:
    import os as _os
    _inj=pd.read_csv('data/injuries/nba/latest.csv'); _slate=str(d.start_et.iloc[0])[:10] if len(d) else ''
    if len(_inj) and str(_inj.report_et.iloc[0])[:10]==_slate:
        _add=sorted(set(_inj[_inj.status.isin(['Out','Doubtful'])].player)-set(outs)); outs+=_add
        print(f'official injury report {_inj.report_et.iloc[0]}: {len(_add)} Out/Doubtful added')
        _q=_inj[_inj.status=='Questionable'].player.tolist()
        if _q: print('questionable (check before placing):',', '.join(_q[:25]))
except FileNotFoundError: pass
# only a NEW absence counts: player must have played in one of his team's last 3 games
# (long-term outs are already priced in by the market; e.g. Edwards out for weeks)
tg=bx.groupby('team').date.apply(lambda s:sorted(s.unique())[-3:]); lastd=bx.groupby('player').date.max()
out_teams={last.team.get(p) for p in outs if p in last.index and last.m5.get(p,0)>=28 and lastd.get(p,'') in tg.get(last.team.get(p),[])}
print('teammate_out teams (recent absences only):',sorted(t for t in out_teams if t))
# box files abbreviate some names ("R. Kalkbrenner"): resolve odds names by initial + surname (suffixes ignored), unique matches only
_sfx={'jr.','jr','sr.','ii','iii','iv'}
_key=lambda n:(n[0].lower(),' '.join(t for t in n.lower().replace('.',' ').split()[1:] if t not in _sfx))
_bykey={}
for _n in last.index: _bykey.setdefault(_key(_n),[]).append(_n)
def boxname(pl): return pl if pl in last.index else (_bykey.get(_key(pl),[None])[0] if len(_bykey.get(_key(pl),[]))==1 else None)
outs=outs+[boxname(o) for o in list(outs) if boxname(o) and boxname(o)!=o]
rows=[]
for (mk,pl,ln),g in d.groupby(['market','player','line']):
    if pl in outs: continue
    gg=g.dropna(subset=['over','under']); dk=gg[gg.book=='draftkings']; b=gg[gg.book!='draftkings']
    if b.book.nunique()<5: continue
    po,pu=ip(b.over.values),ip(b.under.values); q=po/(po+pu)
    if q.std()>.035: continue
    p=float(np.average(q,weights=b.book.map(lambda k:W.get(k,1))))
    tm=last.team.get(boxname(pl) or pl); pa=adjust(p,'NBA',ST[mk],ln,{'teammate_out':tm in out_teams})
    for side,pp,price in [('MORE',pa,dk.over.iloc[0] if len(dk) else np.nan),('LESS',1-pa,dk.under.iloc[0] if len(dk) else np.nan)]:
        raw=p if side=='MORE' else 1-p
        val=pp*dec(price) if pd.notna(price) else np.nan
        tier='C' if b.book.nunique()==5 or (pd.notna(val) and raw*dec(price)<1 and val>=1) else ('A?' if b.book.nunique()>=7 else 'B')
        rows.append((g.game.iloc[0],pl,tm,ST[mk],ln,side,b.book.nunique(),round(raw,3),round(pp,3),price,None if np.isnan(val) else round(val,3),tier,tm in out_teams))
R=pd.DataFrame(rows,columns=['game','player','team','stat','line','side','books','raw_p','adj_p','dk','dk_value','tier','teammate_out'])
if x.pick6:
    p6=pd.read_csv(x.pick6); p6=p6[(p6.book=='pick6')&p6.market.isin(ST)]
    two=set((r.player,ST[r.market],r.line) for r in p6.itertuples() if pd.notna(r.over) and pd.notna(r.under))
    R=R[[ (r.player,r.stat,r.line) in two for r in R.itertuples()]]
    print(f"Pick6 two-sided lines matched: {R[['player','stat','line']].drop_duplicates().shape[0]}")
if x.csv: R.to_csv(x.csv,index=False)
print(R.drop(columns='game').sort_values(['dk_value','adj_p'],ascending=False).head(40).to_string(index=False))
