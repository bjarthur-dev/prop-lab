"""Pick6 vs sportsbooks: when Pick6's line differs from the books' line (or offers only one side), how do MORE/LESS hit?
Outcome from data/box/nba. Fair p at the Pick6 line from books' no-vig consensus when books quote that exact line."""
import pandas as pd,numpy as np,glob,re
def imp(o): return np.where(o>0,100/(o+100),-o/(-o+100))
ST={'player_points':'pts','player_rebounds':'reb','player_assists':'ast','player_threes':'fg3m','player_points_rebounds_assists':'pra'}
bx=pd.concat([pd.read_csv(f) for f in glob.glob('data/box/nba/*.csv') if re.search(r'\d{4}-\d{2}-\d{2}\.csv$',f)]).drop_duplicates(['date','player'])
bx['pra']=bx.pts+bx.reb+bx.ast
rows=[]
for f in glob.glob('data/odds/nba/*/pick6_*.csv'):
    x=pd.read_csv(f); x=x[x.market.isin(ST)]; x['date']=x.start_et.str[:10]
    p6=x[x.book=='pick6'].drop_duplicates(['player','market','line'])
    bk=x[(x.book!='pick6')&(x.book!='draftkings')].dropna(subset=['over','under'])
    for r in p6.itertuples():
        b=bk[(bk.player==r.player)&(bk.market==r.market)]
        if b.empty: continue
        main=b.line.median()
        ex=b[b.line==r.line]
        fp=np.nan
        if len(ex)>=4:
            po,pu=imp(ex.over.values),imp(ex.under.values); fp=float(np.mean(po/(po+pu)))
        side='both' if pd.notna(r.over) and pd.notna(r.under) else ('more_only' if pd.notna(r.over) else 'less_only')
        rows.append((r.date,r.player,r.market,r.line,main,side,fp))
P=pd.DataFrame(rows,columns=['date','player','market','line','book_line','side','fair_over']).drop_duplicates(['date','player','market','line'])
P=P.merge(bx[['date','player','pts','reb','ast','fg3m','pra']],on=['date','player'],how='inner')
P['act']=[r[ST[r.market]] for _,r in P.iterrows()]; P=P[P.act!=P.line]; P['over']=(P.act>P.line).astype(int)
P['diff']=P.line-P.book_line
out=[f"# Pick6 line study (NBA, {len(P)} Pick6 lines with outcomes, {P.date.min()}–{P.date.max()})",""]
out+=["| Pick6 line vs books' main line | n | MORE hit | books' fair over at that line (n quoted) |","|---|---|---|---|"]
P['db']=pd.cut(P['diff'],[-50,-1.5,-0.25,0.25,1.5,50])
for b,z in P.groupby('db',observed=True):
    fz=z.dropna(subset=['fair_over'])
    out.append(f"| {b} | {len(z)} | {z.over.mean()*100:.1f}% | {fz.fair_over.mean()*100 if len(fz) else float('nan'):.1f}% ({len(fz)}) |")
out+=["","| sides offered | n | MORE hit |","|---|---|---|"]
for s,z in P.groupby('side'): out.append(f"| {s} | {len(z)} | {z.over.mean()*100:.1f}% |")
same=P[(P['diff'].abs()<.25)].dropna(subset=['fair_over'])
out+=["",f"Same line as books (n={len(same)}): books said over {same.fair_over.mean()*100:.1f}%, over hit {same.over.mean()*100:.1f}%."]
open('Record/Pick6 Line Study.md','w').write("\n".join(out)); print("\n".join(out))
