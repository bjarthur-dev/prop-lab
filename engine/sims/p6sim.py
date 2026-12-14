import numpy as np, itertools, json
rng=np.random.default_rng(11)
def growth(B,legs_p,entries,stakes,pay=6,pg=0.99,N=200000,shared_gimme=True):
    """entries: list of (i,j) leg indexes; stakes: list of $ per entry. returns E[log], P(net<0), mean, P(lose >=50% of B)"""
    L=len(legs_p)
    hits=rng.random((N,L))<np.array(legs_p)
    g=rng.random(N)<pg
    net=np.zeros(N)
    for (i,j),s in zip(entries,stakes):
        win=hits[:,i]&hits[:,j]&g
        net+=win*s*pay - s
    end=B+net
    return dict(Elog=float(np.mean(np.log(np.maximum(end,1e-9)/B))),mean=float(net.mean()),pdown=float((net<0).mean()),pbig=float((net<=-0.5*B).mean()),staked=float(sum(stakes)))
out={}
for B in (10,20,50,100):
  for L in (2,4,6,8,12,20):
    p=[0.53]*L
    best=None;rows=[]
    disjoint=[(2*k,2*k+1) for k in range(L//2)]
    allpairs=list(itertools.combinations(range(L),2))
    for name,pool in (('disjoint',disjoint),('overlap',allpairs)):
      for k in range(1,len(pool)+1):
        for s in range(1,11):
          if k*s>B: continue
          ent=pool[:k]
          if name=='overlap' and k<=len(disjoint): continue
          r=growth(B,p,ent,[s]*k,N=60000)
          r.update(struct=name,k=k,s=s)
          rows.append(r)
    rows.sort(key=lambda r:-r['Elog'])
    out[f"{B}_{L}"]=rows[:3]
    b=rows[0];print(B,L,b['struct'],'entries',b['k'],'x $',b['s'],'staked',b['staked'],'Elog %.4f'%b['Elog'],'mean %.2f'%b['mean'],'Pdown %.2f'%b['pdown'],'P(lose half) %.3f'%b['pbig'])
json.dump(out,open('p6_grid.json','w'))
