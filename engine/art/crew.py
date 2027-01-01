import sys;sys.path.insert(0,__file__.rsplit("/",1)[0])
from sdf import *
from PIL import Image
def eye(c,r,look=(0,1),white='#f6eef0',iris='#3a2418',veins=0,pr=.42):
    w,i,b,v=hx(white),hx(iris),hx('#0d0a10'),hx('#e2566a');c3=V(*c);ce=V(c[0]+look[0]*r*.4,c[1]+look[1]*r*.3)
    def col(p):
        q=p[:,:2]-ce;m=ln(q)/r;n=ln(p[:,:2]-c3[:2])/r;o=np.broadcast_to(w,(len(p),3)).copy()
        if veins:a=np.arctan2(p[:,1]-c[1],p[:,0]-c[0]);z=np.clip((n-.45)*1.7,0,1)*veins;o=o*(1-z[:,None])+v*z[:,None];k=(np.abs(np.sin(a*5+n*5))<.1)&(n>.5);o[k]=v*.8
        o[m<pr]=i;o[m<pr*.62]=b;h=ln(p[:,:2]-ce-V(-r*.14,-r*.16))<r*.12;o[h]=1.1;return o
    return S(sph(c,r),col,0,.9)
def lid(c,r,drop,c1,tilt=0):return S(cut(sph(c,r*1.1),pl((tilt,1,-.15),c[0]*tilt/np.hypot(np.hypot(tilt,1),.15)+(c[1]+drop)/np.hypot(np.hypot(tilt,1),.15)-.15*c[2]/np.hypot(np.hypot(tilt,1),.15))),c1,.4,.2)
def R(c,cl):return c
# ---- Dusty, a raccoon
FUR,DK,CR='#8c8794','#35303f','#efe6da'
def furc(p):
    o=np.broadcast_to(hx(FUR),(len(p),3)).copy();x=np.abs(p[:,0]-50);y=p[:,1];u=(x-12.5)/12.5;v=(y-47-(x-10)*.22)/7.6;m=np.clip((1.08-np.sqrt(u*u+v*v))*6,0,1)[:,None];o=o*(1-m)+hx(DK)*m;b=np.clip((1-np.sqrt(((x-12)/12)**2+((y-34.5-(x-10)*.25)/3.8)**2))*4,0,1)[:,None];o=o*(1-b)+hx('#f5f0ea')*b;s=np.clip(1.6-x*.5,0,1)*np.clip((44-y)/8,0,1);return o*(1-.5*s[:,None])+hx(DK)*.5*s[:,None]
HD,HD2='#6a4be0','#4a2fb0'
TP=[(62,104,-10),(74,110,-12),(86,104,-13),(91,92,-13),(90,79,-13),(85,69,-13)]
def tailc(p):y=p[:,1];x=p[:,0];a=np.where(y>100,x*1.0-34,(100-y)*1.+56);o=np.where((np.sin(a*.52)>0)[:,None],hx(DK),hx('#a9a3b0'));return o
dusty_body=[S(chain(TP,6.5,8),tailc,0,.1),S(ell((85,66,-13),(7.5,8,7.5)),DK,3,.1),
 S(ell((50,91,0),(18,20,14)),HD,0,.12),S(ell((50,101,10),(12,6.5,5.5)),HD2,1.2,.1),S(cap((50,60,-2),(50,80,-1),11),HD2,2),S(tor((50,70.5,1),14.5,5,1,(1,.9)),HD2,2,.12),S(cap((45,77,14),(44,89,15.5),.9),'#f4f0ff',0,.3),S(cap((55,77,14),(56.5,87,15.5),.9),'#f4f0ff',0,.3),S(sph((44,90,15.5),1.5),'#f4f0ff'),S(sph((56.5,88,15.5),1.5),'#f4f0ff'),
 S(ell((29,26,-1),(8.5,10,5)),DK,0,.1),S(ell((71,26,-1),(8.5,10,5)),DK,0,.1),S(ell((29.5,27.5,3),(5,6.5,2.6)),'#e7a3ae',1,.1),S(ell((70.5,27.5,3),(5,6.5,2.6)),'#e7a3ae',1,.1),
 S(ell((50,46,0),(27,22,19)),furc,3,.1),S(ell((27,55,1),(9,8,9)),'#d9d3d8',5,.1),S(ell((73,55,1),(9,8,9)),'#d9d3d8',5,.1),S(ell((50,57.500,15),(11.5,8,10)),CR,3.5,.12),
 S(ell((50,52,25),(4.6,3.5,3.4)),'#17131c',.6,1.),S(cap((50,55,24.5),(50,59,24),.55),'#3a2c36',.3),S(chain([(44,61,22),(47,62.8,23.4),(50,62.6,23.8),(54,61.4,23.2),(57.5,58.6,20.8)],.75,.75),'#3a2030',.3),
 eye((38.500,46.500,13),8.2,(.1,.75),veins=.95),eye((61.5,46.5,13),8.2,(-.25,.75),veins=.95),lid((38.5,46.5,13),8.2,-.4,'#57506a',.12),lid((61.5,46.5,13),8.2,.6,'#57506a',-.1)]
paw=lambda c,c1:[S(ell(c,(5.6,5.4,5)),c1,1.5,.15),S(sph((c[0]-3,c[1]+3.6,c[2]+2.5),2.2),c1,1.2),S(sph((c[0]+.4,c[1]+4.6,c[2]+2.5),2.2),c1,1.2),S(sph((c[0]+3.6,c[1]+3.4,c[2]+2.5),2.2),c1,1.2)]
def arm(a,m,b,r,c1,c2):return[S(chain([a,m,b],r,r*.92),c1,0,.12),S(tor((b[0],b[1],b[2]),r*.72,1.5,1),c2,1)]
dusty_L=arm((34,82,3),(23,91,6),(18,100,9),5.6,HD,HD2)+paw((17,105,10),DK)
dusty_R=arm((66,82,3),(77,91,6),(82,100,9),5.6,HD,HD2)+paw((83,105,10),DK)
PENC=lambda p:np.where((p[:,1]>70)[:,None],hx('#2b2f3a'),hx('#d59a35'))
dusty_H=arm((66,82,6),(79,84,16),(69.5,74,24),5.4,HD,HD2)+paw((65,69.5,27),DK)+[S(cap((66.5,73,31),(61,65,30),1.9),'#2b2f3a',0,.8),S(cap((61,65,30),(57.5,60.5,28),1.35),'#e0a93f',0,1.),S(sph((65,71.5,33),.9),'#5dffae',0,.2,1.)]
leg=lambda x,c1,c2,c3,s=1:[S(cap((x,108,0),(x-1*s,126,0),6.3,5.8),c1,0,.1),S(ell((x-2*s,133,5),(8.2,5,10.5)),c2,0,.35),S(ell((x-2*s,136.5,5),(8.8,2.4,11.2)),c3,.4,.3)]
dusty_l,dusty_r=leg(42,'#2c2b3b','#ff6f4e','#fff6ea'),leg(58,'#2c2b3b','#ff6f4e','#fff6ea',-1)
# ---- Hoss, a bullfrog
GR,GR2,BL='#5fa03c','#3f7a2c','#efe7b4'
def den(p):
    x,y=p[:,0],p[:,1];o=np.broadcast_to(hx('#3c62a8'),(len(p),3)).copy();st=(np.abs(y-96.5)<.45)|(np.abs(np.abs(x-50)-11)<.45)&(y<110)&(y>96);o[st&(np.sin(y*3+x*3)>-.2)]=hx('#ffc46b');return o
def frogc(p):
    x,y=p[:,0],p[:,1];o=np.broadcast_to(hx(GR),(len(p),3)).copy();m=np.clip((y-61-.006*(x-50)**2*-1)*.8,0,1)[:,None]*np.clip((27-np.abs(x-50))*.5,0,1)[:,None];o=o*(1-m)+hx(BL)*m
    for a,b,r in((26,49,3),(33,55,1.8),(73,48,3.2),(67,54.5,1.6),(50,40,2.4),(43,43,1.4),(58,42.500,1.500)):o[ln(p[:,:2]-V(a,b))<r]=hx(GR2)
    l=61.5-.0065*(x-50)**2;o[(np.abs(y-l)<.75)&(np.abs(x-50)<25)]=hx('#26361c');return o
hoss_body=[S(ell((50,90,0),(27,25,21)),BL,0,.25),S(cut(ell((50,92,0),(28.2,25.500,22.200)),pl((0,-1,0),-95)),den,0,.1),S(box((50,92,19),(13,9,3.5),3),den,1,.1),S(chain([(39,86,19),(33,74,14),(31,68,6)],2.6,2.6),den,0,.1),S(chain([(61,86,19),(67,74,14),(69,68,6)],2.6,2.6),den,0,.1),S(sph((39.5,86.5,22),2.1),'#ffcf5a',0,1.),S(sph((60.5,86.5,22),2.1),'#ffcf5a',0,1.),
 S(ell((50,55,3),(32,19,21)),frogc,4,.55),S(sph((32,37,7),9.5),GR,4,.5),S(sph((68,37,7),9.5),GR,4,.5),S(sph((45.500,51,22.500),1),'#26361c'),S(sph((54.5,51,22.5),1),'#26361c'),
 eye((31.5,36.5,12),8,(.2,.35),'#fff3c9','#c47a12'),eye((68.5,36.5,12),8,(-.2,.35),'#fff3c9','#c47a12'),lid((31.5,36.5,12),8,-1.5,GR2,-.18),lid((68.5,36.5,12),8,-1.5,GR2,.18),
 S(ell((50,35.5,3),(21,2.4,17)),lambda p:hx('#e8c36a')*(.86+.14*np.sin(ln(p[:,[0,2]]-V(50,2))*2.6))[:,None],0,.1),S(ell((50,29.5,3),(11,9,10)),lambda p:np.where((np.abs(p[:,1]-32.5)<1.9)[:,None],hx('#c8383f'),hx('#e8c36a')*(.88+.12*np.sin(p[:,1]*3.2))[:,None]),.6,.1),
 S(chain([(66,58,17),(74,55,22),(82,51,25)],.7,.5),'#d8b04a'),S(ell((84,50,25.5),(3.4,1.7,1.7)),'#e8c36a',.5)]
hand=lambda c,c1:[S(sph(c,5),c1,2,.5)]+[S(cap(c,(c[0]+a,c[1]+b,c[2]+2),1.7,2.3),c1,1.2,.5) for a,b in((-5.5,5),(0,7.5),(5.5,5))]
hoss_L=[S(chain([(28,76,4),(14,84,8),(11,96,11)],6.5,5),GR,0,.5)]+hand((11,99,12),GR);hoss_R=[S(chain([(72,76,4),(86,84,8),(89,96,11)],6.5,5),GR,0,.5)]+hand((89,99,12),GR)
foot=lambda x,s:[S(cap((x,108,0),(x,126,0),8,7.500),den,0,.1),S(tor((x,125,0),5.500,2.400,1),'#5d84cc',.5)]+[S(cap((x,132,2),(x+a,135.500,14),3.400,2.800),GR,1.5,.5) for a in(-7,0,7)]
hoss_l,hoss_r=foot(37,1),foot(63,-1)
# ---- Gravy, a possum who has seen things
PF='#ece8ea'
def plaid(p):
    x,y=p[:,0]+p[:,2]*.5,p[:,1];a=(np.sin(x*.62)>.25).astype(F);b=(np.sin(y*.62)>.25).astype(F);o=hx('#1f8f86')*(1-.34*(a+b))[:,None];t=(np.abs(np.sin(x*.31+.4))<.09)|(np.abs(np.sin(y*.31+.4))<.09);o[t]=hx('#f0d27a');return o
def posc(p):
    x,y,z=p[:,0]-50,p[:,1],p[:,2];o=np.broadcast_to(hx(PF),(len(p),3)).copy();m=np.clip((.9-ln(np.stack([(np.abs(x)-11)/7.5,(y-43)/8.5],-1)))*4,0,1)[:,None]*.75;o=o*(1-m)+hx('#4b4352')*m;c=np.clip((30-y)/6,0,1)[:,None];return o*(1-c)+hx('#8b8490')*c
def teeth(p):x=p[:,0];return np.where((np.abs(np.sin(x*1.25))<.2)[:,None],hx('#8a6a5c'),hx('#fffdf2'))
gravy_body=[S(chain([(40,106,-10),(24,112,-12),(12,104,-12),(9,90,-12),(15,80,-12),(22,82,-12)],2.8,1.3),lambda p:hx('#eba0a6')*(.9+.1*np.sin(ln(p[:,:2])*3))[:,None],0,.3),
 S(ell((50,92,0),(15.5,20,12.5)),plaid,0,.1),S(tor((50,73.5,0),9.5,2.8,1),plaid,2,.1),S(cap((50,76,11.500),(50,108,12.500),.8),'#17514c'),S(sph((52,84,13),1.1),'#fff'),S(sph((52,93,13.300),1.1),'#fff'),S(sph((52,102,12.500),1.1),'#fff'),S(ell((43,76,8),(8,4,5)),plaid,1,.1),S(ell((57,76,8),(8,4,5)),plaid,1,.1),
 S(ell((29,24,-2),(10,11,3.5)),'#2c2630',0,.15),S(ell((71,24,-2),(10,11,3.5)),'#2c2630',0,.15),S(ell((29.500,25,1),(7,8,2)),'#e58c98',.8,.2),S(ell((70.500,25,1),(7,8,2)),'#e58c98',.8,.2),
 S(ell((50,43,0),(22,20,17)),posc,3,.1),S(cap((50,49,8),(50,56,26),12.500,5.200),PF,5,.1),S(ell((50,54,32),(4.200,3.500,3)),'#ef7f92',.8,.9),
 S(ell((50,57,8),(15,11,14)),PF,5,.1),S(cap((50,58,-2),(50,78,-1),9),PF,2),S(box((50,62.500,20),(9.5,2.700,6),2.2),teeth,0,.6),S(chain([(38.500,59,15),(44,60.300,24),(50,60.200,28),(56,60.300,24),(61.500,59,15)],1.200,1.200),PF,1.,.1),S(chain([(39,65,14),(45,66.300,22),(50,66.500,25),(55,66.300,22),(61,65,14)],2.100,2.100),PF,1.,.1),
 eye((38,42.500,12),8.800,(-.35,-.1),'#fffef8','#1b1420',.25,.2),eye((62,42.500,12),7.400,(.45,.55),'#fffef8','#1b1420',.25,.24),
 S(chain([(33,31,13),(38,28.500,16),(43,30.500,16)],1.200,1),'#4b4352'),S(chain([(57,33,16),(62,31.500,15),(67,33.500,12)],1,1.200),'#4b4352'),
 *[S(cap((50+z*(13+a),55+a*2,20),(50+z*(33-a*2),51+a*6,20),.32,.12),'#fff') for a in range(3) for z in(-1,1)]]
phand=lambda c:[S(sph(c,3.800),'#eba0a6',1.5,.3)]+[S(cap(c,(c[0]+a,c[1]+b,c[2]+2),1.200,1.100),'#eba0a6',.8,.3) for a,b in((-4,5),(-1.300,6.800),(1.500,6.800),(4,5))]
gravy_L=[S(chain([(37,80,2),(25,89,6),(20,101,8)],4.800,4.200),plaid,0,.1)]+phand((19,105,9));gravy_R=[S(chain([(63,80,2),(75,89,6),(80,101,8)],4.800,4.200),plaid,0,.1)]+phand((81,105,9))
gravy_l,gravy_r=leg(43,'#4d4034','#e9dcc0','#7a5a3a'),leg(57,'#4d4034','#e9dcc0','#7a5a3a',-1)
# ---- El Silbon, from the old legend: a starved giant in a storm hat, whistling, his father's bones on his back
SK,PL='#b9cdf2','#39246b'
def pon(p):
    a=np.arctan2(p[:,0]-50,p[:,2]+30)*26;y=p[:,1]+np.abs(((a+3)%6)-3)*.9;o=np.broadcast_to(hx(PL),(len(p),3)).copy()
    for c,y0,w in(('#21c2b0',76,1.3),('#ef4f86',83,2.2),('#ffb24a',89,1.2),('#ef4f86',96,2.2),('#21c2b0',103,1.3)):o[np.abs(y-y0)<w]=hx(c)
    return o
def ponf(p):
    q=p-V(50,66,0);y=np.clip(q[:,1],0,46);R=9+y*.44-.0028*y*y;r=np.sqrt(q[:,0]**2+(q[:,2]/.72)**2);a=np.arctan2(q[:,0],q[:,2]);hem=42+1.9*np.sin(a*13)+1.300*np.sin(a*5);return np.maximum((r-R)*.62,np.maximum(q[:,1]-hem,-q[:,1]-4)*.9)-1.1
def sackc(p):o=np.broadcast_to(hx('#8a6238'),(len(p),3))*(.9+.1*np.sin(p[:,0]*3)*np.sin(p[:,1]*3))[:,None];return o
bone=lambda a,b:[S(cap(a,b,1.9),'#f4ecd6',0,.3),S(sph((b[0]-1.900,b[1]-.8,b[2]),2.700),'#f4ecd6',.8,.3),S(sph((b[0]+1.900,b[1]+1,b[2]),2.700),'#f4ecd6',.8,.3)]
def skinc(p):
    o=np.broadcast_to(hx(SK),(len(p),3)).copy();x=np.abs(p[:,0]-50);y=p[:,1];m=np.clip(1.25-ln(np.stack([(x-6.200)/5.600,(y-38.500-(x-6)*-.25)/5],-1)),0,1)[:,None];m=np.clip(m*2,0,1);o=o*(1-m)+hx('#15102a')*m;k=np.clip(1-np.abs(x-9.500+(y-50)*.12)/1.100,0,1)*(y>46)*(y<59);return o*(1-.35*k[:,None])
whist_body=[S(ell((75,84,-15),(17,22,13)),sackc,0,.05),S(tor((72,63,-14),7,2.200,1),'#5d3f22',1.5),*bone((70,66,-14),(66,48,-13)),*bone((75,66,-15),(80,45,-15)),*bone((79,68,-12),(92,54,-11)),S(box((80,90,-2.500),(4.500,4.500,1),.8,rotz(12)),'#b98a4e',.3),
 S(ponf,pon,0,.08),S(cap((50,56,0),(50,70,0),4.500),SK,2),S(tor((50,67,0),9.500,2.600,1,(1,.8)),'#21c2b0',1,.1),
 S(ell((50,35,0),(14.500,17,13.500)),skinc,0,.18),S(cap((50,44,2),(50,55,5),8.500,5.800),skinc,5,.18),S(cap((50,38,13),(50,46,17.500),1.600,2.500),SK,2,.2),
 S(ell((43.800,38.500,11.200),(2.300,1.500,1.300)),'#ffd33a',0,.2,1.),S(ell((56.200,38.500,11.200),(2.300,1.500,1.300)),'#ffd33a',0,.2,1.),
 S(tor((50,53.500,12),2.500,1.400,2),'#8fa6d6',.8,.3),S(sph((50,53.500,11),2.300),'#150f22'),
 S(lambda p:ell((50,22.500,0),(45,2.400,30))(p-np.stack([0*p[:,0],((p[:,0]-50)/45)**2*-5+((p[:,2])/30)**2*3,0*p[:,0]],-1))*.7,'#1c1533',0,.15),S(ell((50,15,-1),(16,13,14)),lambda p:np.where((np.abs(p[:,1]-18.500)<1.800)[:,None],hx('#21c2b0'),hx('#1c1533')),1,.15),S(ell((50,4,0),(4,3,9)),'#120d24',2.5)]
claw=lambda c,s:[S(sph(c,3),SK,1.5)]+[S(cap(c,(c[0]+a*s,c[1]+b,c[2]+2),1.200,.6),SK,.8) for a,b in((-3.500,7),(0,9),(3,8))]
whist_L=[S(chain([(36,76,8),(22,90,12),(17,105,13)],2.700,2.300),SK,0,.15)]+claw((17,107,13),1);whist_R=[S(chain([(64,76,8),(78,90,12),(83,105,13)],2.700,2.300),SK,0,.15)]+claw((83,107,13),-1)
wl=lambda x,s:[S(chain([(x,104,-2),(x-1.500*s,118,1),(x,131,-1)],3,2.600),'#1c1533',0,.1),S(ell((x-2.500*s,134.500,4),(6.500,3.600,8.500)),'#5d3f22',1,.3)]
whist_l,whist_r=wl(43,1),wl(57,-1)
# ---- things Dusty can wear, one per rank
fit=dict(f0=[S(ell((50,27,0),(27,3,21)),'#b6f03c',0,.1),S(ell((50,19,0),(17,11,15)),lambda p:np.where((np.abs(p[:,1]-22.500)<2)[:,None],hx('#1c1a26'),hx('#b6f03c')),2,.1)],
 f1=[S(box((50,46,20.500),(25,6.500,4),4),lambda p:np.where((p[:,1]<41.500)[:,None],hx('#f6f6f9'),hx('#ff3d9a')*np.clip((72-p[:,0])/44,0,1)[:,None]+hx('#ffb02e')*np.clip((p[:,0]-28)/44,0,1)[:,None]),0,1.),S(cap((25,45,18),(22,46,2),1.800),'#f6f6f9'),S(cap((75,45,18),(78,46,2),1.800),'#f6f6f9')],
 f2=[S(cut(tor((50,43,0),28.500,2.600,2),pl((0,1,0),44)),'#23262f',0,.6),S(cyl((22,48,2),8.500,5,0,2),'#ff5b5b',0,.5),S(cyl((78,48,2),8.500,5,0,2),'#ff5b5b',0,.5)],
 f3=[S(lambda p:np.maximum(ell((50,98,-16),(30,34,5))(p),-(p[:,1]-74)),'#d8304f',0,.2)],
 f4=[S(lambda p:np.maximum(np.abs(np.sqrt((p[:,0]-50)**2+p[:,2]**2)-15)-1.1,np.maximum(p[:,1]-27,(24-15*np.abs(1-((np.arctan2(p[:,0]-50,p[:,2])*3.5/np.pi)%2)))-p[:,1]-1.5)*.7)*.8,'#ffc933',.3,1.),S(tor((50,26.500,0),15,2,1),'#ffb000',.8,1.),S(sph((50,26.500,15.500),2.500),'#ff3d6e',0,1.),S(sph((39,26.500,11.500),2),'#35c8ff',0,1.),S(sph((61,26.500,11.500),2),'#35c8ff',0,1.)],
 f5=[S(chain([(42,27,0),(38,15,2),(33,8,4)],1.300,1),'#3d444f',0,.5),S(chain([(58,27,0),(62,15,2),(67,8,4)],1.300,1),'#3d444f',0,.5),S(sph((32.500,6.500,4),4.500),'#7dffa6',0,.4,.75),S(sph((67.500,6.500,4),4.500),'#7dffa6',0,.4,.75)],
 f6=[S(lambda p:tor((50,9,0),17,2.300,1,(1,.6))(p+np.stack([0*p[:,0],p[:,2]*.38,0*p[:,0]],-1))*.55,'#ffe27a',0,.6,.7)])
f6t=None
# ---- the truck, 220 x 130. Paint, lift arms, shocks and rims are gray here: the app tints them from a class map (see cls below)
GY='#a8a8a8'
gl=lambda p:hx('#16202e')*(1+1.6*(np.abs(((p[:,0]+p[:,1]*.8)%26)-13)<2.2))[:,None]
body=[(1,S(box((110,62,0),(92,13,26),5),GY,0,.9)),(1,S(box((96,42,0),(34,18,23),8),GY,3,.9)),(1,S(box((168,55,0),(34,9,25),7),GY,3,.9)),(0,S(box((42,49,0),(27,5,20),3),'#1a1322',0,.1)),
 (0,S(box((84,40,22.5),(13,9.5,2.4),3),gl,0,1.)),(0,S(box((112,40,22.5),(12,9.5,2.4),3),gl,0,1.)),(0,S(box((98,61,26),(.5,12,.8),.4),'#1d1d22')),(0,S(box((104,56,27),(4,1.2,1),.8),'#e9e9f2',0,1.)),
 (0,S(box((203,68,0),(4,6,27),2),'#d9dbe6',0,1.)),(0,S(box((16,68,0),(4,5,26),2),'#d9dbe6',0,1.)),(0,S(ell((200,56,19),(3.5,4,6)),'#fff6c8',0,.5,.9)),(0,S(box((18,57,24),(2,4.5,3),1),'#ff2e46',0,.5,.6)),
 (0,S(cyl((60,26,14),3,24,1,1),'#dfe2ee',0,1.)),(0,S(box((96,22.5,0),(20,2,16),1.5),'#20242e')),*[(0,S(ell((a,20,8),(3.8,3.4,3)),'#fff3b0',0,.4,.95)) for a in(82,91.5,101,110.5)],(0,S(box((110,79,0),(84,3,14),2),'#15181f'))]
susp=[*[(2,S(cap((x+a,80,10),(x-a*.5,122,10),2),GY,0,.5)) for x in(46,172) for a in(-26,26)],*[(3,S(uni(*[tor((x+d,83+i*3.6,18),4.6,1.3,1) for i in range(5)]),GY,0,.6)) for x in(46,172) for d in(-9,9)],
 *[(2,S(cap((a,82,8),(b,122,8),1.7),GY,0,.5)) for a,b in((74,50),(146,168),(98,122),(122,98))],(0,S(box((109,121,6),(66,2,5),1.5),'#2a2e38',0,.5))]
def tread(p):a=np.arctan2(p[:,1]-25,p[:,0]-25);r=ln(p[:,:2]-V(25,25));return cyl((25,25,0),23.5,11,2,5)(p)+np.where((r>18)&(np.sin(a*22)>.2),.55,0)
wheel=[(0,S(sub(tread,cyl((25,25,10),13,6,2,1)),'#1a1b20',0,.15)),(4,S(cyl((25,25,4),12.5,3,2,1),GY,0,1.)),*[(4,S(cap((25,25,8),(25+11*np.cos(a),25+11*np.sin(a),7),2,2.6),GY,1,1.)) for a in np.arange(6)*np.pi/3],(2,S(sph((25,25,9),3.5),GY,.5,.8))]
def pats(p):   # which designs cover this spot of paint, one bit each: wave, racing, flames, camo, two-tone
    x,y=p[:,0],p[:,1];w=np.abs(y-62-3*np.sin(x*.09))<2.2;r=((y>54)&(y<57.5))|((y>59)&(y<61));f=x>197-62*(.28+.72*np.abs(np.sin((y-47)*.36))**1.4);f&=y>44
    c=np.sin(x*.19+1.7*np.sin(y*.17))+np.sin(y*.31+x*.07)+.6*np.sin(x*.41-y*.23)>.55;t=y>61.5;return w*1+r*2+f*4+c*8+t*16
def cls(sc,W,H,px):
    I=np.array([i for i,_ in sc]);X,Y=np.meshgrid((np.arange(W*px)+.5)/px,(np.arange(H*px)+.5)/px);o=np.stack([X.ravel(),Y.ravel(),np.full(X.size,60)],-1).astype(F);t=np.zeros(len(o),F);S_=[q for _,q in sc]
    for _ in range(90):q=o.copy();q[:,2]-=t;d=dist(S_,q);t+=np.where(t<125,np.maximum(d*.82,0),0)
    q=o.copy();q[:,2]-=t;D=np.stack([f(q) for f,*_ in S_]);k=I[D.argmin(0)];k[D.min(0)>.6]=0;g=pats(q)*(k==1);a=np.zeros((H*px,W*px,3),'uint8');a[...,0]=(k*40).reshape(H*px,W*px);a[...,1]=(g*8).reshape(H*px,W*px);return a
LAY={f'{n}_{k}':globals()[f'{n}_{k}'] for n in('dusty','hoss','gravy','whist') for k in('body','L','R','l','r')};LAY['dusty_H']=dusty_H;LAY.update(fit)
ORD=('l','r','L','body','R')
if __name__=='__main__':
    px=int(sys.argv[1]) if len(sys.argv)>1 else 3;ss=int(sys.argv[2]) if len(sys.argv)>2 else 1;im=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('uint8'),'RGBA');T=Image.new('RGB',(5*100*px,140*px),'#2a2340')
    for i,n in enumerate(('dusty','hoss','gravy','whist','dustyH')):
        m=n.replace('H','')
        for k in ORD:
            k='H' if n=='dustyH' and k=='R' else k;j=im(render(LAY[f'{m}_{k}'],px=px,ss=ss,occ=LAY[f'{m}_body'] if k!='body' else None));T.paste(j,(i*100*px,0),j)
    T.save('/tmp/prev.png')
    U=Image.new('RGB',(7*100*px,300*px),'#2a2340')
    for i in range(7):
        for k in(('f3','l','r','L','body','R') if i==3 else ('l','r','L','body','R',f'f{i}')):q=k if k[0]=='f' else 'dusty_'+k;j=im(render(LAY[q],px=px,ss=ss));U.paste(j,(i*100*px,0),j)
    U.save('/tmp/prev2.png')
    if px>3:   # the real thing: every layer cropped, as small WebP pictures, for DraftKings/desk/fun.js
        import base64,io,json,os;J='DraftKings/desk/crew_art.json';only=sys.argv[3] if len(sys.argv)>3 else '';O=json.load(open(J)) if only and os.path.exists(J) else {}
        def put(k,a,b,**kw):f=io.BytesIO();a.crop(b).save(f,'WEBP',method=6,**kw);O[k]=[round(v/px,2) for v in(b[0],b[1],b[2]-b[0],b[3]-b[1])]+[base64.b64encode(f.getvalue()).decode()];print(k,O[k][:4],len(O[k][4]),flush=True)
        if not only:
            for k,q in LAY.items():a=im(render(q,px=px,ss=ss,occ=LAY[k.split('_')[0]+'_body'] if '_' in k and not k.endswith('body') else None));put(k,a,a.getbbox(),quality=84)
        O.pop('truck',None);O.pop('wheel',None)
        for k,q,W,H in(('tbody',body,220,90),('tsusp',susp,220,130),('twheel',wheel,50,50)):
            a=im(render([z for _,z in q],W=W,H=H,px=px,ss=ss));m=cls(q,W,H,px);b=a.getbbox();L=np.asarray(a.convert('L'));A=np.asarray(a)[...,3];mid={int(c):round(float(np.median(L[(m[...,0]==c*40)&(A>250)]))/255,3) for c in np.unique(m[...,0]//40) if c};put(k,a,b,quality=86);O[k].append(mid);put(k+'_m',Image.fromarray(m,'RGB'),b,lossless=True);print(mid)
        json.dump(O,open(J,'w'),separators=(',',':'))
