# odezhda.py — одежда маслом: спрайты od_*.png (R шара = 280) и повязки прямо на развёртке флага
from body import *
exec('\n'.join(open('flags.py').read().split('\n')[2:36])) if 0 else None
import shutil
def inside(p,x,y):
    r=False
    for (a,b),(c,d) in zip(p,p[1:]+p[:1]):
        if (b<=y)!=(d<=y) and x<a+(y-b)/(d-b)*(c-a): r=not r
    return r
INK='#1d1a2b';SOFT='classic/modelling'
def pf(L,p,col,w=12,n=90,ang=0.,jt=.10,ln=34,lock=False,curve=0.):   # заливка в точках + живые мазки
    ys=[b for a,b in p];y=min(ys)+w*.5
    while y<max(ys)-w*.2:
        xs=sorted(a+(y-b)/(d-b)*(c-a) for (a,b),(c,d) in zip(p,p[1:]+p[:1]) if (b<=y)!=(d<=y))
        for u,v in zip(xs[::2],xs[1::2]):
            if v-u>w*1.2:L.stroke(LIN,col,w,[(u+w*.6+(v-u-w*1.2)*i/3,y,.6) for i in range(4)],speed=9000,lock=lock)
        y+=w*.85
    q=p+[p[0]]
    for i in range(0,len(q)-1,20):L.stroke(LIN,col,w*.22,[(*u,.6) for u in q[i:i+22]],speed=9000,lock=lock)
    c=un(col);x0,x1=min(a for a,b in p),max(a for a,b in p);y0,y1=min(ys),max(ys)
    for i in range(n):
        x,y=x0+(x1-x0)*rnd.random(),y0+(y1-y0)*rnd.random();l=ln*(.6+.8*rnd.random());a=ang+J(.2);s=[(x+l*k*math.cos(a),y+l*k*math.sin(a)+curve*(((x+l*k*math.cos(a))-(x0+x1)/2)/(x1-x0)*2)**2) for k in(-1,-.3,.4,1)]
        if not all(inside(p,*u) for u in s):continue
        e=c*(1+J(jt))+np.array([J(9),J(7),J(9)])
        if rnd.random()<.25:e=e*.84+un('#ffd9a0' if rnd.random()<.6 else '#7a86c8')*.16
        L.stroke(RIG if i%3 else OIL,hx(e),6 if i%3 else 4.5,[(*u,pr) for u,pr in zip(s,(.35,.7,.7,.25))],speed=6000,opaque=.8,lock=True)
def ink(L,P,w=4.2,lock=False,p0=.55): n=len(P);L.stroke(PEN,INK,w*.5,[(x+J(.7),y+J(.7),p0+.35*math.sin(i/max(1,n-1)*3.1)) for i,(x,y) in enumerate(P)],lock=lock)
def soft(L,P,col,w,op=.35): L.stroke(SOFT,col,w,[(*u,.6) for u in P],lock=True,opaque=op)
def el(cx,cy,a,b,t0=0.,t1=6.2832,n=40): return [(cx+a*math.cos(t0+(t1-t0)*i/n),cy+b*math.sin(t0+(t1-t0)*i/n)) for i in range(n+1)]
def out(L,f,W,H,L2=()):
    im=rgba(L,W,H).astype(float)
    for l in L2:
        b=rgba(l,W,H).astype(float);a=b[...,3:]/255;A=im[...,3:]/255;o=a+A*(1-a);im[...,:3]=np.where(o>0,(b[...,:3]*a+im[...,:3]*A*(1-a))/np.maximum(o,1e-4),0);im[...,3:]=o*255
    Image.fromarray((im+.5).clip(0,255).astype('uint8')).save('od_'+f+'.png');print(f,im.shape)
star=lambda x,y,r,n=5,k=.42,a0=-math.pi/2:[(x+(r if i%2==0 else r*k)*math.cos(a0+i*math.pi/n),y+(r if i%2==0 else r*k)*math.sin(a0+i*math.pi/n)) for i in range(2*n)]
W=sys.argv[1:] 
if not W or 'us' in W:                                              # цилиндр: низ полей cx=280, cy=400
    cx,cy=280,400;w0,w1,h=138,166,300
    L=Layer();pf(L,el(cx,cy,228,52),'#22356e',12,120,0,curve=0)       # поля
    soft(L,el(cx,cy+30,190,26,.2,2.9,12),'#0f1a40',46,.5);soft(L,el(cx-20,cy-8,200,30,2.6,4.2,8),'#6f8ad0',26,.45)
    for t in(.9,1.3,1.8,2.2): ink(L,el(cx,cy,214,44,t,t+.28,6),2.2)
    ink(L,el(cx,cy,228,52,0,6.4,46),5)
    B=Layer();K_=7;side=lambda u,v:(cx+(w0+(w1-w0)*v**1.4)*math.sin(u),cy-6-h*v+ (30*(1-v)+24*v)*math.cos(u))
    for i in range(K_):
        a=-1.5708+3.1416*i/K_;b=a+3.1416/K_;p=[side(a,j/10) for j in range(11)]+[side(a+(b-a)*j/4,1) for j in range(1,5)]+[side(b,1-j/10) for j in range(1,11)]+[side(b+(a-b)*j/4,0) for j in range(1,4)]
        pf(B,p,'#cf2338' if i%2==0 else '#f8f3e6',9,46,1.5708+(i-3)*-.03,ln=40)
    pf(B,el(cx,cy-6-h,w1,24),'#e9e0d2',9,40,0);soft(B,el(cx,cy-6-h,120,10,0,6.28,14),'#8f86a8',22,.4)
    for x,c,o in((-120,'#5a5890',.42),(-96,'#7a78a8',.25),(108,'#3d2f5c',.55),(134,'#2a2148',.6)): soft(B,[(cx+x*1.0,cy-20),(cx+x*1.08,cy-150),(cx+x*1.18,cy-290)],c,60,o)
    soft(B,[(cx-58,cy-30),(cx-62,cy-150),(cx-70,cy-280)],'#ffffff',34,.35)
    band=[side(-1.5708+3.1416*j/14,.02) for j in range(15)]+[side(1.5708-3.1416*j/14,.29) for j in range(15)];pf(B,band,'#22356e',10,90,0,curve=0);soft(B,[side(1.1,.03),side(1.15,.28)],'#0c1434',50,.6);soft(B,[side(-.75,.06),side(-.75,.26)],'#6f8ad0',30,.4)
    ink(B,[side(-1.5708+3.1416*j/14,.29) for j in range(15)],3.4);ink(B,[side(-1.5708+3.1416*j/14,.01) for j in range(15)],3.4)
    ink(B,[side(-1.5708,j/10) for j in range(11)],5);ink(B,[side(1.5708,j/10) for j in range(11)],5);ink(B,el(cx,cy-6-h,w1,24,0,6.4,40),4.4)
    for i in range(1,K_): ink(B,[side(-1.5708+3.1416*i/K_,.30+.7*j/6) for j in range(7)],1.8)
    out(L,'hat',560,480,[B])
    L=Layer();pf(L,star(50,52,38),'#fffaf0',6,14,.3,ln=14);soft(L,[(34,40),(52,60)],'#ffe9a8',26,.4);q=star(50,52,38);ink(L,q+q[:1],2.6);out(L,'star',100,100)
if not W or 'br' in W:                                              # перья: корень (70,330)
    for k,(c,c2,c3) in enumerate((('#ffcf1f','#ff9d12','#fff1a0'),('#17a550','#0b6c38','#8be36a'),('#1f63d6','#123a94','#7cc2ff'))):
        L=Layer();H=300;wd=lambda v:46*math.sin(math.pi*min(1,v*.93+.07))**.62;ctr=lambda v:70+10*math.sin(v*2.2)
        p=[(ctr(v)-wd(v)*(1+.05*(j%2)),330-H*v) for j,v in enumerate([i/16 for i in range(2,17)])]+[(ctr(v)+wd(v)*(1+.05*(j%2)),330-H*v) for j,v in enumerate([1-i/16 for i in range(0,15)])]
        pf(L,p,c,8,0)
        for i in range(210):                                       # бородки
            v=.10+.86*rnd.random();s=-1 if i%2 else 1;x=ctr(v);y=330-H*v;l=wd(v)*(.75+.3*rnd.random());col=un(c)*(1+J(.12)) if rnd.random()<.6 else un(c2 if rnd.random()<.6 else c3)
            L.stroke(RIG if i%3 else OIL,hx(col),5,[(x+s*2,y,.6),(x+s*l*.55,y-l*.42,.7),(x+s*l*.98,y-l*.95,.12)],speed=6000,lock=i%5!=0,opaque=.85)
        e=el(ctr(.80),330-H*.80,24,34);pf(L,e,c2,6,14,1.2,ln=14,lock=True);e=el(ctr(.80),330-H*.79,13,20);pf(L,e,c3,5,6,1.2,ln=9,lock=True)
        soft(L,[(ctr(v)+wd(v)*.7,330-H*v) for v in(.1,.4,.7,.9)],'#2a1d50',30,.35);soft(L,[(ctr(v)-wd(v)*.55,330-H*v) for v in(.3,.6,.85)],'#ffffff',18,.35)
        O=Layer();O.stroke(LIN,'#fff4d0',5,[(ctr(v),330-H*v,.9-.6*v) for v in(0,.2,.4,.6,.8,.92)]);ink(O,p[:1]+p+p[:1],3.2)
        for i in range(9): v=.2+.08*i;s=-1 if i%2 else 1;ink(O,[(ctr(v)+s*wd(v)*1.02,330-H*v-8),(ctr(v)+s*wd(v)*.62,330-H*v+12)],1.8)
        out(L,f'pero{k}',140,350,[O])
if not W or 'jp' in W:
    L=Layer()                                                      # самурайский пучок: корень (90,190)
    p=[(66,192),(58,150),(40,120),(34,84),(52,48),(90,34),(128,48),(146,84),(140,120),(122,150),(114,192)];pf(L,p,'#1c1826',8,60,1.3,ln=26)
    for i in range(60): u=J(1);L.stroke(RIG,('#463c5e','#2c2538','#6d5f92')[i%3],4,[(90+u*20,186,.4),(90+u*48,110,.7),(90+u*30,46,.2)],speed=6000,lock=True,opaque=.7)
    soft(L,[(66,110),(62,78),(82,54)],'#a99bd8',22,.5)
    t=[(60,150),(90,158),(120,150),(118,132),(90,140),(62,132)];pf(L,t,'#d3263a',6,14,0,ln=12);ink(L,t+t[:1],2.6);ink(L,p+p[:1],4.4);out(L,'puchok',180,200)
    for k in range(2):                                             # концы повязки: корень (10,45), тянутся вправо
        L=Layer();n=14;f=lambda u:45+9*math.sin(u*5.2+k*2);wd=lambda u:15+17*u
        p=[(10+300*i/n,f(i/n)-wd(i/n)) for i in range(n+1)]+[(292,f(1))]+[(10+300*(1-i/n),f(1-i/n)+wd(1-i/n)) for i in range(n+1)]
        pf(L,p,'#fbf7ec',9,70,.05,ln=30);soft(L,[(20,f(.05)+10),(150,f(.5)+16),(290,f(.95)+20)],'#8f8cc0',26,.45);soft(L,[(60,f(.2)),(100,f(.33)),(130,f(.43))],'#a7a4cc',18,.4)
        for s in(-1,1):L.stroke(LIN,'#d3263a',6,[(10+300*i/n,f(i/n)+s*(wd(i/n)-8),.7) for i in range(n+1)],lock=True)
        ink(L,p+p[:1],4.2);out(L,f'konec{k}',325,100)
    L=Layer();p=el(45,40,30,24);pf(L,p,'#fbf7ec',8,20,.6,ln=14);soft(L,[(40,54),(62,46)],'#8f8cc0',20,.5);ink(L,p,4);ink(L,[(30,34),(44,42),(62,36)],2);out(L,'uzel',90,80)
if not W or 'ruk' in W:                                            # перчатка держит поля: точка захвата (100,150)
    L=Layer();lay=[]
    pal=[(48,122),(44,84),(62,52),(98,40),(136,50),(154,82),(152,122),(128,138),(72,138)];pf(L,pal,'#fdfaf2',9,40,.4,ln=20);soft(L,[(140,70),(146,110),(120,132)],'#8a88b8',30,.5);ink(L,pal+pal[:1],4.6);ink(L,[(80,66),(84,86)],2.4);ink(L,[(102,62),(103,84)],2.4);ink(L,[(122,68),(120,88)],2.4)
    for i,(x,l) in enumerate(((58,46),(86,54),(114,54),(140,44))):
        q=Layer();p=el(x,118,16,16,3.14,6.283,10)+[(x+15,118+l*.6)]+el(x,118+l*.7,15,15,0,3.14,10)+[(x-16,118)];pf(q,p,'#fdfaf2',7,10,1.57,ln=12);soft(q,[(x+9,120),(x+8,118+l*.75)],'#8a88b8',14,.5);ink(q,p,4);lay.append(q)
    out(L,'hvat',200,200,lay)
if not W or 'obr' in W:                                            # обручи — в краску развёртки
    from importlib import import_module
    def strip(name,la,lb,col,fn):
        shutil.copy('nude_'+name+'.png',name+'.png');L=Layer();X=lambda lo:SW/2+lo*K;Y=lambda la:SH/2+la*K;y=Y(la)+7
        while y<Y(lb)-3:L.stroke(LIN,col,8,[(24+(SW-48)*i/24,y,.6) for i in range(25)],speed=9000);y+=9
        for i in range(260):
            x=30+(SW-60)*rnd.random();y=Y(la)+7+(Y(lb)-Y(la)-14)*rnd.random();l=20+26*rnd.random();L.stroke(RIG if i%3 else OIL,hx(un(col)*(1+J(.13))+np.array([J(8),J(8),J(8)])),6,[(x-l,y,.3),(x,y+J(1),.7),(x+l,y,.3)],speed=6000,lock=True,opaque=.8)
        fn(L,X,Y);[L.stroke(PEN,INK,2.6,[(10+(SW-20)*i/40,Y(q)+J(.8),.75) for i in range(41)]) for q in(la,lb)]
        a=np.array(Image.open(name+'.png')).astype(float);sh=np.zeros(a.shape[:2]);yy=np.arange(SH);d=np.clip(1-(yy-Y(lb))/26,0,1)*(yy>=Y(lb));a[...,:3]*=(1-.34*d)[:,None,None]
        b=rgba(L,SW,SH).astype(float);al=b[...,3:]/255;a[...,:3]=a[...,:3]*(1-al)+b[...,:3]*al;Image.fromarray((a+.5).clip(0,255).astype('uint8')).save(name+'.png');print('обруч',name)
    def jp(L,X,Y):
        for q in(-1.10,-.80):L.stroke(LIN,'#d3263a',8,[(24+(SW-48)*i/24,Y(q),.8) for i in range(25)],lock=True)
        p=[(X(0)+math.cos(t*.2856)*30/math.cos(.95),Y(-.95)+30*math.sin(t*.2856)) for t in range(22)];pf(L,p,'#d3202f',7,20,.3,ln=12,lock=True)
        for lo in(-2.0,-1.3,-.75,.75,1.3,2.0):ink(L,[(X(lo),Y(-1.12)),(X(lo+.03),Y(-.95)),(X(lo-.02),Y(-.79))],2,True)
    strip('jp',-1.16,-.74,'#fbf7ec',jp)
    def br(L,X,Y):
        for q,c in((-1.10,'#fff2a8'),(-.82,'#a8620c')):L.stroke(LIN,c,7,[(24+(SW-48)*i/24,Y(q),.8) for i in range(25)],lock=True)
        for i,lo in enumerate((-2.1,-1.5,-.95,-.45,0,.45,.95,1.5,2.1)):
            s=30 if lo==0 else 19;c=('#d3203a','#1f8fe0','#12a45a')[i%3] if lo else '#19b45f';kx=1/math.cos(.95);e=[(X(lo)+s*kx*math.cos(t*.2992),Y(-.96)+s*math.sin(t*.2992)) for t in range(22)];pf(L,e,c,6,16,.8,ln=9,lock=True)
            L.stroke(LIN,'#ffffff',7,[(X(lo)-s*.45*kx,Y(-.96)-s*.35,.7),(X(lo)-s*.1*kx,Y(-.96)-s*.5,.4)],lock=True);ink(L,e+e[:1],3,True)
    strip('br',-1.16,-.76,'#f2b21c',br)
