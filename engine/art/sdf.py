"""A small clay renderer: shapes as distance fields, ray marched straight on, lit with a key, fill, rim and contact shade. Units are the app's 100 x 140 drawing, y down, z toward you."""
import numpy as np
F=np.float32; hx=lambda s:(lambda s:np.array([int(s[i:i+2],16)/255 for i in(1,3,5)],F)**2.2)(s if len(s)==7 else '#'+''.join(c*2 for c in s[1:]))
def V(*a):return np.array(a,F)
ln=lambda p:np.sqrt((p*p).sum(-1))
def ell(c,r):
    c,r=V(*c),V(*r)
    def f(p):q=p-c;k0=ln(q/r);k1=ln(q/(r*r));return k0*(k0-1)/np.maximum(k1,1e-6)
    return f
def sph(c,r):c=V(*c);return lambda p:ln(p-c)-r
def cap(a,b,r,r2=None):
    a,b=V(*a),V(*b);r2=r if r2 is None else r2;ba=b-a;L=(ba*ba).sum()
    def f(p):h=np.clip(((p-a)*ba).sum(-1)/L,0,1);return ln(p-a-h[:,None]*ba)-(r+(r2-r)*h)
    return f
def box(c,b,r=1.,rot=None):
    c,b=V(*c),V(*b)
    def f(p):
        q=p-c
        if rot is not None:q=q@rot
        q=np.abs(q)-(b-r);return ln(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
    return f
def tor(c,R,r,ax=1,sq=(1,1)):
    c=V(*c);o=[i for i in range(3) if i!=ax]
    def f(p):q=p-c;m=np.sqrt((q[:,o[0]]/sq[0])**2+(q[:,o[1]]/sq[1])**2)-R;return np.sqrt(m*m+q[:,ax]**2)-r
    return f
def cyl(c,R,h,ax=2,r=1.):
    c=V(*c);o=[i for i in range(3) if i!=ax]
    def f(p):q=p-c;a=np.sqrt(q[:,o[0]]**2+q[:,o[1]]**2)-R+r;b=np.abs(q[:,ax])-h+r;return np.minimum(np.maximum(a,b),0)+np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)-r
    return f
def chain(P,r0,r1):
    P=[V(*q) for q in P];E=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];P=[.5*(2*E[i]+(E[i+1]-E[i-1])*t+(2*E[i-1]-5*E[i]+4*E[i+1]-E[i+2])*t*t+(3*E[i]-E[i-1]-3*E[i+1]+E[i+2])*t**3) for i in range(1,len(E)-2) for t in(0,.34,.67)]+[P[-1]];n=len(P)-1;S=[cap(P[i],P[i+1],r0+(r1-r0)*i/n,r0+(r1-r0)*(i+1)/n) for i in range(n)]
    return lambda p:np.min([s(p) for s in S],0)
cut=lambda f,g:(lambda p:np.maximum(f(p),g(p)));sub=lambda f,g:(lambda p:np.maximum(f(p),-g(p)));uni=lambda *fs:(lambda p:np.min([f(p) for f in fs],0))
pl=lambda n,d:(lambda p,n=V(*n)/np.linalg.norm(n):(p*n).sum(-1)-d)
def rotz(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]],F)
# a shape: (distance, color or color(p), blend, gloss, glow)
def S(f,c,k=0.,g=.25,e=0.):return(f,hx(c) if isinstance(c,str) else c,k,g,e)
def dist(sc,p):
    d=np.full(len(p),1e3,F)
    for f,_,k,_,_ in sc:
        x=f(p).astype(F)
        if k:h=np.clip(.5+.5*(d-x)/k,0,1);d=d*(1-h)+x*h-k*h*(1-h)
        else:d=np.minimum(d,x)
    return d
def shade(sc,p):
    n=len(p);d=np.full(n,1e3,F);C=np.zeros((n,3),F);G=np.zeros(n,F);E=np.zeros(n,F)
    for f,c,k,g,e in sc:
        x=f(p).astype(F);c=c(p) if callable(c) else np.broadcast_to(c,(n,3));h=np.clip(.5+.5*(d-x)/k,0,1) if k else (x<d).astype(F)
        d=d*(1-h)+x*h-(k*h*(1-h));C=C*(1-h[:,None])+c*h[:,None];G=G*(1-h)+g*h;E=E*(1-h)+e*h
    return C,G,E
def render(sc,W=100,H=140,px=4,ss=2,x0=0,y0=0,occ=None):
    s=px*ss;w,h=int(W*s),int(H*s);X,Y=np.meshgrid((np.arange(w)+.5)/s+x0,(np.arange(h)+.5)/s+y0);o=np.stack([X.ravel(),Y.ravel(),np.full(w*h,60,F)],-1).astype(F);t=np.zeros(w*h,F);a=np.arange(w*h);hit=np.zeros(w*h,bool)
    for i in range(110):
        q=o[a].copy();q[:,2]-=t[a];d=dist(sc,q);hh=d<.03;hit[a[hh]]=1;t[a]+=np.maximum(d*.82,.02);k=~hh&(t[a]<125);a=a[k]
        if not len(a):break
    ix=np.where(hit)[0];img=np.zeros((w*h,4),F)
    if len(ix):
        p=o[ix].copy();p[:,2]-=t[ix];e=.12;N=np.stack([dist(sc,p+V(*(e*(j==i) for j in range(3))))-dist(sc,p-V(*(e*(j==i) for j in range(3)))) for i in range(3)],-1);N/=np.maximum(ln(N),1e-6)[:,None]
        full=(sc+occ) if occ else sc;L=V(-.5,-.72,.62);L/=np.linalg.norm(L);C,G,E=shade(sc,p);sh=np.ones(len(p),F);tt=np.full(len(p),1.2,F)
        for _ in range(22):d=dist(full,p+N*.3+L*tt[:,None]);sh=np.minimum(sh,np.clip(5*d/tt+.5,0,1));tt+=np.clip(d,.8,6)
        ao=np.ones(len(p),F)
        for j,q in((1.,.5),(3,.3),(7,.18)):ao-=q*np.clip((j-dist(full,p+N*j))/j,0,1)
        ao=np.clip(ao,.25,1);nl=np.clip((N@L)*.85+.15,0,1);f=V(.75,-.1,.45);f/=np.linalg.norm(f);fl=np.clip(N@f,0,1);rim=np.clip(1-N[:,2],0,1)**2.6;up=.5-.5*N[:,1]
        H2=L+V(0,0,1);H2/=np.linalg.norm(H2);sp=np.clip(N@H2,0,1);col=C*(V(1.,.93,.84)*(1.55*nl*(.25+.75*sh))[:,None]+V(.5,.62,1.)*(.42*fl*ao)[:,None]+V(.55,.55,.72)*((.34+.28*up)*ao)[:,None])
        col+=C*V(1,.45,.35)*(.16*np.clip(1-np.abs(N@L),0,1)*ao)[:,None]+V(.75,.85,1.)*(rim*.38*ao)[:,None]*(.35+C)+(G*(sp**55)*1.5*sh+G*.14*sp**9)[:,None];col=col*(1-E[:,None])+C*1.5*E[:,None]
        col=np.clip(col,0,None);col=col*(1+col/5)/(1+col*.72)*1.08;img[ix,:3]=np.clip(col,0,1)**(1/2.2);img[ix,3]=1
    img=img.reshape(h,w,4);al=img[...,3:];P=(img[...,:3]*al).reshape(h//ss,ss,w//ss,ss,3).mean((1,3));A=al.reshape(h//ss,ss,w//ss,ss,1).mean((1,3));return np.concatenate([np.where(A>0,P/np.maximum(A,1e-4),0),A],-1)
