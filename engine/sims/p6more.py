import numpy as np, itertools
from statistics import NormalDist
rng=np.random.default_rng(9);nd=NormalDist()
def corr_hits(N,L,p,rho):
    z=rng.normal(size=(N,1))*np.sqrt(rho)+rng.normal(size=(N,L))*np.sqrt(1-rho)
    return z<nd.inv_cdf(p)
print("--- one-game NFL slate, legs correlated rho (worst case all same direction), bankroll 18.58, 6 legs")
for rho in (0,0.1,0.2,0.3):
  for nm,ent in (('disjoint 3',[(0,1),(2,3),(4,5)]),('ring 6',[(i,(i+1)%6) for i in range(6)]),('all pairs 15',list(itertools.combinations(range(6),2)))):
    N=150000;h=corr_hits(N,6,0.53,rho);g=rng.random(N)<.985
    net=-len(ent)+sum((h[:,i]&h[:,j]&g)*6 for i,j in ent)
    print(f" rho {rho:.1f} {nm:13s} $1 each: growth {np.mean(np.log(np.maximum(18.58+net,1e-9)/18.58))*100:5.2f}%  P(down) {(net<0).mean():.2f}  P(all lose) {(net==-len(ent)).mean():.2f}")
print("--- discounted (non-gimme) pick at p_d + normal 53% legs: EV per $1 by entry size (Pick6 2=3x,3=6x,4=10x)")
for pd in (0.60,0.65,0.70,0.75,0.80,0.90):
    ev={n:pay*pd*0.53**(n-1)-1 for n,pay in ((2,3),(3,6),(4,10))}
    print(f" p_d {pd:.2f}: 2-pick {ev[2]*100:+5.1f}%  3-pick {ev[3]*100:+5.1f}%  4-pick {ev[4]*100:+5.1f}%")
print("--- one boosted-multiplier pick (m=1.1/1.2/1.3) at its fair p + one 53% leg, 2-pick 3x; and 3-pick 6x with two 53% legs")
for m in (1.1,1.2,1.3):
  for p in (0.40,0.45,0.48,0.50):
    print(f" m {m}  p {p:.2f}: 2-pick {(3*m*p*0.53-1)*100:+5.1f}%   3-pick {(6*m*p*0.53**2-1)*100:+5.1f}%")
