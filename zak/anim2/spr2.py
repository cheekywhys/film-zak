import core
from core import *
rn=random.Random(4);J=lambda a:rn.uniform(-a,a)
# футбольный мяч
L=Layer();o=160;r=120
rr=0
while rr<r: L.stroke(LIN,'#f4f1ea',8,[(o+rr*math.cos(i*.3),o+rr*math.sin(i*.3),.6) for i in range(23)],speed=9000);rr+=9
def poly(p,c,w=5):
    ys=[b for a,b in p];y=min(ys)+w*.6
    while y<max(ys):
        xs=sorted(a+(y-b)/(d-b)*(c_-a) for (a,b),(c_,d) in zip(p,p[1:]+p[:1]) if (b<=y)!=(d<=y))
        for u,v in zip(xs[::2],xs[1::2]):
            if v-u>w: L.stroke(LIN,c,w,[(u+w*.6,y,.6),((u+v)/2,y,.6),(v-w*.6,y,.6)],speed=9000,lock=True)
        y+=w*.9
pj=lambda a,b:(o+r*math.sin(a)*math.cos(b),o+r*math.sin(a)*math.sin(b))
pn=lambda ca,cb,s:[(lambda X,Y,Z:(o+r*X,o+r*Y))(*((lambda u,v:(lambda x,y,z:(x*math.cos(ca)*math.cos(cb)-y*math.sin(cb)+z*math.sin(ca)*math.cos(cb),x*math.cos(ca)*math.sin(cb)+y*math.cos(cb)+z*math.sin(ca)*math.sin(cb),z))(u,v,math.sqrt(1-u*u-v*v)))(s*math.cos(k*1.2566+.3),s*math.sin(k*1.2566+.3)))) for k in range(5)]
C0=pn(0,0,.36);poly(C0,'#23222e')
for k in range(5):
    b=k*1.2566+.3;q=pn(1.08,b,.36);poly(q,'#23222e');L.stroke(PEN,'#23222e',4,[(*C0[k],.6),(*pj(.62,b),.6)],lock=True)
    a,b2=pj(.80,b+.33),pj(.80,b-.33);e=pj(.86,b+.628);L.stroke(PEN,'#23222e',3.5,[(*a,.5),(*e,.5)],lock=True);L.stroke(PEN,'#23222e',3.5,[(*pj(.80,b+1.2566-.33),.5),(*e,.5)],lock=True);L.stroke(PEN,'#23222e',3.5,[(*e,.5),(*pj(1.25,b+.628),.5)],lock=True)
for k in range(120):
    a=rn.random()*6.28;d=r*math.sqrt(rn.random());x,y=d*math.cos(a),d*math.sin(a);s=max(0,(x*.6+y*.8)/r-.15)
    if s>0: L.stroke(RIG,'#4a4a86',9,[(o+x-12,o+y+8,.3),(o+x,o+y,.6),(o+x+12,o+y-8,.3)],lock=True,opaque=.22*s)
L.stroke(PEN,'#1d1a2b',6,[(o+r*math.cos(i*.21),o+r*math.sin(i*.21),.45+.25*math.sin(i*.21)) for i in range(32)]);sv=core.S;core.S=320;np.save('foot.npy',rgba(L));core.S=sv
# надписи кистью
G={'W':[[(0,0),(.22,1),(.5,.35),(.78,1),(1,0)]],'H':[[(0,0),(.03,1)],[(.8,0),(.78,1)],[(0,.5),(.8,.47)]],'O':[[(.45,0),(.05,.35),(.1,.8),(.5,1),(.88,.7),(.85,.2),(.42,0)]],'?':[[(.05,.22),(.3,0),(.68,.12),(.6,.42),(.34,.58),(.34,.72)],[(.34,.94),(.35,.98)]],'E':[[(.7,0),(.05,.03),(.03,.98),(.72,.97)],[(.04,.5),(.55,.47)]],'A':[[(0,1),(.4,0),(.8,1)],[(.16,.65),(.66,.62)]],'S':[[(.72,.12),(.35,0),(.06,.24),(.4,.48),(.72,.72),(.4,1),(.02,.86)]],'Y':[[(0,0),(.4,.5)],[(.8,0),(.4,.5),(.36,1)]],'!':[[(.15,0),(.12,.68)],[(.12,.94),(.13,.98)]],'N':[[(0,1),(.03,0),(.72,1),(.75,0)]],'D':[[(.05,0),(.05,1),(.6,.85),(.75,.45),(.5,.08),(.03,0)]],'I':[[(.12,0),(.1,1)]],'M':[[(0,1),(.12,0),(.45,.7),(.78,0),(.92,1)]],' ':[]}
WD={'W':1.18,'H':1.0,'O':1.05,'?':.9,'E':.9,'A':1.0,'S':.92,'Y':.95,'!':.45,'N':.95,'D':.95,'I':.38,'M':1.12,' ':.5}
def word(t,f,h,W=1000,H=420):
    L=Layer();w=sum(WD[c] for c in t)*h*.72;x=(W-w)/2;y0=60
    for c in t:
        dy,sk=J(12),J(.05)
        for p in G[c]:
            P=[(x+a*h*.62+sk*b*h+J(3),y0+dy+b*h+J(3)) for a,b in p]
            L.stroke(LIN,'#fff8e6',h*.075,[(*q,.6) for q in P],speed=2500,opaque=1.2)
            for k in range(4): L.stroke(RIG,'#ffffff' if k%2 else '#efe0bd',h*.035,[(a+J(6),b+J(6),.6) for a,b in P],speed=2500)
            if rn.random()<.6: a,b=P[-1];L.stroke(PEN,'#fff8e6',h*.028,[(a,b,.6),(a+J(2),b+h*.16,.5),(a+J(2),b+h*(.24+.2*rn.random()),.65)],speed=1500)
        x+=WD[c]*h*.72
    a=L.arr(W,H);al=np.clip(a[...,3:],0,1);c=np.where(al>1e-4,a[...,:3]/np.maximum(al,1e-4),0);np.save(f,np.concatenate([np.clip(c,0,1)**(1/2.2)*al,al],2).astype(np.float16))
word('WHO?','sg0.npy',230);word('AND HIM?','sg1.npy',165);word('???','sg2.npy',230);word('EASY!','sg3.npy',210)
