import numpy as np, itertools
rng=np.random.default_rng(5)
def sim(B,L,entries,s,pbar=0.53,bias_sd=0.025,pg=0.985,N=150000,pay=6):
    bias=rng.normal(0,bias_sd,(N,1))           # our fair % could be systematically off
    p=np.clip(pbar+bias,0.3,0.8)
    hits=rng.random((N,L))<p
    g=rng.random(N)<pg
    net=-s*len(entries)+sum((hits[:,i]&hits[:,j]&g)*s*pay for i,j in entries)
    end=np.maximum(B+net,1e-9)
    return np.mean(np.log(end/B)),net.mean(),(net<0).mean(),(net<=-0.5*B).mean()
for B in (18.58,40,100):
  print('=== bankroll',B)
  for L in (4,6,8,12,18):
    dis=[(2*k,2*k+1) for k in range(L//2)]
    allp=list(itertools.combinations(range(L),2))
    # "ring": each leg used twice (k=L entries)
    ring=[(i,(i+1)%L) for i in range(L)]
    res=[]
    for nm,ent in (('disjoint',dis),('each leg x2',ring),('all pairs',allp)):
      for s in range(1,11):
        if s*len(ent)>B*0.6: break
        e,m,pd_,pb=sim(B,L,ent,s)
        res.append((e,nm,len(ent),s,m,pd_,pb))
    res.sort(reverse=True)
    for r in res[:3]: print(f" L={L:2d} {r[1]:12s} {r[2]:3d} entries x ${r[3]}  growth {r[0]*100:5.2f}%  avg {r[4]:+6.2f}  P(down) {r[5]:.2f}  P(lose half) {r[6]:.3f}")
