import core,sys,os
from core import *
exec(open('seqs.py').read())
b_=.667;NB=29;FPS=60;N=int(round(NB*b_*FPS));FL=1500;FF=1655;RAD=212
HX,HY=540,1184
BR={'br':(['#0f8a42','#3fb56a','#0a6530'],('#7a5a22','#d8b050','#3a2810'),('#20181a','#6a4a30')),'bd':(['#0b6e4f']*3,('#5a3418','#b8793a','#2b170a'),('#17141c','#5a4438')),'kr':(['#e9e2d2']*3,('#3b2a22','#8a6248','#17100c'),('#1b1922','#55485a')),'my':(['#e9dcc4','#fff3dc','#c9b89e'],('#2f7f6a','#9fe0c0','#123f36'),('#1f1614','#6a4a34')),'us':(['#24386e','#4a62a8','#17264e'],('#2f7fc0','#a6e0ff','#153f70'),('#3a2416','#94683c')),'jp':(['#efe6d8']*3,('#8a3fa8','#f29ad6','#3d1b66'),('#1d1a2b','#5a4a5c'))}
def rdi(f): 
    a=cv2.imread(f,-1).astype(np.float32)/255
    if a.shape[2]==3: a=np.dstack([a,np.ones(a.shape[:2],np.float32)])
    a=a[...,[2,1,0,3]];a[...,:3]*=a[...,3:];return a
D=os.environ.get('FD','../fence/');pre=os.environ.get('FP','')
PLK=[rdi(f'{D}{pre}planks{k}.png') for k in range(4)];RAI=rdi(f'{D}{pre}rails.png');FRO=rdi(f'{D}{pre}front.png');BAC=rdi(f'{D}{pre}back.png');SKY=rdi(f'{D}{pre}sky.png')
_h=BAC.shape[0];_k=int(_h*.040);BAC[_h-_k:]=BAC[_h-3*_k:_h-2*_k][::-1]
BAC=np.vstack([BAC,BAC[-3*_k:][::-1]])
BCK=PLK[3].copy();BCK[...,:3]*=.80;_a=RAI[...,3:]*(BCK[...,3:]>.5);BCK=BCK*(1-_a)+np.dstack([RAI[...,:3]*.95,RAI[...,3]])*_a
PS=1080/PLK[0].shape[1];FRS=1080/FRO.shape[1];BS=1728/BAC.shape[1];PY=FL-3.75*225;FY=FL-.544*225
SG=[np.load(f'sg{k}.npy').astype(np.float32) for k in range(4)];FOOT=np.load('foot.npy').astype(np.float32)
for k in range(4):   # надпись — прямо в краску забора
    s=SG[k];h,w=PLK[k].shape[:2];M=np.array([[.62/PS,0,(540-310)/PS],[0,.62/PS,(792-PY)/PS]],np.float32);a=cv2.warpAffine(s,M,(w,h),flags=cv2.INTER_AREA if .62/PS<1 else cv2.INTER_LINEAR)
    al=PLK[k][...,3:];lum=np.clip(PLK[k][...,:3].mean(2,keepdims=True)/np.maximum(al,1e-3)*1.75,.55,1.12);PLK[k][...,:3]=PLK[k][...,:3]*(1-a[...,3:]*.93)+a[...,:3]*lum*al*.93
PW=PLK[0].shape[1]//10
def onto(bg,im,M,k=1.0):
    d=abs(M[0,0])+abs(M[0,1]);w=cv2.warpAffine(im,M[:2].astype(np.float32),(1080,1920),flags=cv2.INTER_AREA if d<.75 else cv2.INTER_LINEAR);return bg*(1-w[...,3:]*k)+w[...,:3]*k
def onto4(bg,im,src,dst):
    H=cv2.getPerspectiveTransform(np.array(src,np.float32),np.array(dst,np.float32));w=cv2.warpPerspective(im,H,(1080,1920),flags=cv2.INTER_AREA);return bg*(1-w[...,3:])+w[...,:3]
def T3(a,b,c,d,e,f): return np.array([[a,b,c],[d,e,f],[0,0,1]],np.float32)
CAMK=[(0,(2.30,540,1130)),(2.75,(2.55,540,1140)),(3.0,(2.35,540,1140)),(3.55,(1.0,540,1120)),(5.9,(1.05,540,1130)),
 (6.95,(2.30,1620,1130)),(9.75,(2.60,1620,1140)),(10.0,(2.4,1620,1140)),(10.7,(1.0,1620,1120)),(12.9,(1.05,1640,1130)),
 (13.95,(2.30,2700,1130)),(16.7,(2.55,2700,1140)),(17.1,(1.55,2700,1200)),(18.0,(1.0,2700,1120)),(19.9,(1.05,2700,1130)),
 (20.95,(2.30,3780,1130)),(24.65,(2.85,3780,1145)),(24.95,(2.5,3780,1145)),(25.6,(1.0,3760,1120)),(27.85,(1.06,3740,1130)),(29,(2.30,4860,1130))]
SHK=[(3.0,16),(4.05,9),(10.0,9),(17.55,10),(25.15,24)]
def cam(q):
    v=CAMK[-1][1]
    for (a,u),(b,w) in zip(CAMK,CAMK[1:]):
        if a<=q<b:
            r=(q-a)/(b-a);far=abs(w[1]-u[1])>400;e=ease(r);e2=ease(max(0,(r-.42)/.58)) if far else e
            v=[lerp(u[0],w[0],e2),lerp(u[1],w[1],ease(min(1,r/.86)) if far else e),lerp(u[2],w[2],e)];break
    dx=dy=0
    for t0,am in SHK:
        d=(q-t0)*b_
        if 0<d<.8: dx+=am*math.exp(-7*d)*math.sin(55*d);dy+=am*.7*math.exp(-7*d)*math.sin(47*d+1)
    return v[0],v[1],v[2],dx,dy
# ---------------- игра
E0=dict(F0,**B0)
def base(**k): return dict(E0,**k)
HB=dict(U=.20,D=.205,tilt=0,ps=.125,by=-.33,bt=-.04,ba=.06,bw=.075,lid=0,mw=.12,mc=.04,my=.35,bl=1)
def at(ux,uy,k=1): return dict(x=HX-ux*RAD*k,h=FL-RAD*k-(HY-uy*RAD*k),fl=FL,sc=k)   # точка шара (ux,uy) в центре дырки
GRIN=dict(U=.20,D=.19,mw=.36,mc=.09,cu=.0,cl=.27,te=.10,to=.35,my=.13,by=-.38,ba=.08,bt=-.05)
LAUGH=dict(U=.105,D=-.075,by=-.38,ba=.08,mw=.42,mc=.10,cu=.04,cl=.40,te=.105,to=.5,my=.11)
def look(q,s=1): return dict(px=.8*math.sin(q*1.7*s)*(1 if math.sin(q*.9*s)>-.6 else -.6),py=.35*math.sin(q*1.15*s+1))
def blink(s,q,ts):
    k=max([0]+[1-abs(q-c)/.16 for c in ts]);s['U']=s['U']*(1-k)-s['D']*.85*k;return s
def BRA(q):   # 0..7
    s=base(**HB,**at(.16,-.12));s.update(look(q+2))
    s=blink(s,q,(1.15,1.45));s['x']+=8*math.sin(q*2.1);s['h']+=5*math.sin(q*2.9)
    if q>2.35: u=ease((q-2.35)/.45);s['x']+=300*u;s['wh']='b'
    s['wh']='b'
    if q>=3.12:
        s=seq(base(**HB)|GRIN|dict(x=HX,fl=FL,sc=.92),[(3.12,.95,dict(fl=FF,sc=1.0)),(4.6,.8,dict(px=0,py=-1.2)),(5.6,.4,LAUGH)],q);u=min(1,(q-3.12)/.95);s['h']=330*4*u*(1-u);s['roll']=(1-u)*-1.1;s['wh']='f' if q>3.2 else 'b'
        if u>=1:
            k=q-4.07;s['wx']=1+.24*math.exp(-3.4*k)*math.cos(8*k);s['sy']=s['wx']**-.8
            j=((q-4.55)/.62)%1 if q>4.55 else 1;s['h']=26*abs(math.sin(math.pi*(q-4.55)/.62)) if q>4.55 else 0;s['roll']=.10*math.sin(q*3)
    return s
def ball_f(q):   # футбольный мяч: x,y,масштаб,поворот
    if q<2.92: return None
    if q<3.75: u=(q-2.92)/.83;return 540+70*u,HY-460*math.sin(math.pi*.55*u),.34+.62*u,-q*5
    if q<4.55: u=(q-3.75)/.8;return 610-70*u,lerp(730,FF-2*RAD-38,u*u),.96-.48*u,-q*4
    j=((q-4.55)/.62)%1;return 540+16*math.sin(q*3),FF-2*RAD-38-150*4*j*(1-j),.48,-q*3
def BAN(q):   # 7..14, разгадка 10
    u=ease((q-8.75)/1.1);s=base(**HB,**at(lerp(-.02,.50,u),lerp(-.04,-.14,u),1.32));s.update(look(q+.6,1.2));s=blink(s,q,(8.1,9.55));s['h']+=5*math.sin(q*2.7);s['wh']='b'
    if q>10:
        s=seq(base(**HB)|dict(x=HX,fl=FL,h=0,sc=.94,U=.23,D=.22,mw=.10,cu=-.06,cl=.09,by=-.40),[(10.05,1.15,dict(fl=FF,sc=1.0)),(11.1,.5,dict(px=.95,py=-.7)),(11.9,.5,dict(LAUGH,px=.6))],q)
        u=min(1,(q-10.05)/1.15);s['roll']=-2*math.pi*(1-ease(u))*1.0;s['wh']='f' if q>10.35 else 'b';s['x']=HX-40*u
        if q>12: s['h']=22*abs(math.sin(math.pi*(q-12)/.45));s['sy']=1+.05*abs(math.sin(math.pi*(q-12)/.45))
    return s
def JPN(q):   # выглядывает над забором: «а я?»
    s=base(**HB)|dict(x=HX+290,fl=FL,ps=.10,U=.24,D=.235,by=-.44,mw=.10,cu=-.05,cl=.09,px=-.9,py=.5,wh='b',lid=0)
    u=ease((q-11.15)/.7)*(1-ease((q-13.05)/.6));s['h']=lerp(150,640,u)+8*math.sin(q*4);s=seq(s,[(12.1,.5,dict(bt=-.28,mc=-.10,mw=.16,cu=0,cl=0,U=.17,ps=.16)),],q);return s
def KOR(q):   # 14..21, разгадка 17
    u=q-14;s=base(**HB,**at(-.05+.33*math.sin(u*.95),.02+.10*math.sin(u*1.5)));s.update(look(q,1.1));s=blink(s,q,(15.2,16.4));s['wh']='b'
    if q>16.75:
        s=seq(base(**HB)|dict(x=HX,fl=FL,h=30,sc=.92,wx=1,sy=1,wh='b',px=0,U=.09,D=.10,mw=.18,cu=-.03,cl=.05,gr=1,bt=.12),[(16.78,.32,dict(wx=.40,sy=1.62,h=0)),(17.15,.42,dict(fl=FF-40,sc=1.0)),(17.5,.12,dict(wx=1.42,sy=.70,fl=FF,U=.25,D=.24,gr=0,mw=.12,cu=-.08,cl=.13,bt=-.05,by=-.42)),(17.62,1.1,dict(wx=1,sy=1)),(18.6,.5,dict(GRIN,te=0,cl=.17,to=.5,mw=.26)),(19.3,.4,dict(U=.10,D=-.07))],q)
        if q>17.62: k=q-17.62;s['wx']*=1+.20*math.exp(-1.9*k)*math.sin(9*k);s['sy']=s['wx']**-.85
        s['wh']='f' if q>17.2 else 'b';s['roll']=.05*math.sin(q*6)*(q>18)
    return s
def MAL(q):   # 21..29, разгадка 25
    u=ease((q-22.6)/1.6);s=base(**HB,**at(lerp(.52,.34,u),lerp(.12,-.06,u)));s.update(look(q,1.0));s=blink(s,q,(22.2,24.2));s['wh']='b'
    if q>25.05:
        s=seq(base(**HB)|dict(x=HX+30,fl=FL,h=0,wh='f' if q>25.3 else 'b',px=0,py=0),[(25.1,.9,dict(x=HX+228,fl=FL+150)),(25.5,.5,dict(GRIN,mt=.03,px=-.6)),(26.5,.5,dict(LAUGH))],q)
        if q>26.3: H=abs(math.sin(math.pi*(q-26.3)/.45));s['h']=30*H;s['sy']=1+.05*H
        else: s['h']=120*max(0,math.sin(math.pi*min(1,max(0,q-25.1)/.9)))
    return s
def USA(q):
    s=seq(base(**HB)|dict(x=HX-222,fl=FL+20,h=0,wh='f' if q>25.3 else 'b',px=0,mw=.30,mc=.10,U=.10,D=.19,lid=1,bt=.0,by=-.28,basym=1.35),[(25.15,.7,dict(fl=FL+125)),(25.7,.5,dict(px=1.0)),(26.05,.3,dict(U=.25,D=.25,ps=.055,lid=0,cu=-.08,cl=.50,mw=.18,mc=0,my=.24,to=.4,by=-.46,ba=.08,basym=1)),(27.2,.5,dict(U=.06,tilt=.38,bt=.22,by=-.22,ps=.11,lid=1,cl=.05,cu=-.05,gr=1,mw=.24,my=.35,red=.55,tr=2))],q)
    if 26.05<q<26.7: s['h']=90*math.sin(math.pi*(q-26.05)/.65)
    return s
CAST=[('br',BRA,0,0,8.2),('bd',BAN,1,5.8,15.2),('jp',JPN,1,11.1,13.8),('kr',KOR,2,12.8,22.2),('my',MAL,3,19.8,29.1),('us',USA,3,24.9,29.1),('br',lambda q:BRA(q-29),4,27.7,29.1)]
def wview(CM,q): pass
def frame(i,fast=False):
    t=i/FPS;q=t/b_;v=(i//8)%3;st=i//6;z,cx,cy,sx,sy_=cam(q)
    CM=T3(z,0,540-cx*z+sx,0,z,1090-cy*z+sy_)
    z2,cx2=cam(q+.5/FPS/b_)[:2];spd=abs((cx2-cx)*(z+z2)/2)
    # небо и двор: дальше — едут медленнее
    zb=1+(z-1)*.55;bg=np.zeros((1920,1080,3),np.float32)
    ss=1180/SKY.shape[1];zs=1+(z-1)*.25;bg=onto(bg,SKY,T3(ss*zs,0,540-590*zs,0,ss*zs,900-1000*zs-30))
    for k in(-1,0,1,2):
        X=k*1728-cx*.4+216;x0=540+zb*X-zb*324
        if x0>1080 or x0+zb*1728<0: continue
        bg=onto(bg,BAC,T3(BS*zb,0,x0,0,BS*zb,1090-cy*zb+sy_*.6))
    core.setres(2.0 if z>1.7 else 1.0)
    act=[]
    for nm,fn,sg,a,b in CAST:
        if a<=q<b:
            p=fn(q);X=p['x']+1080*sg
            if abs((X-cx)*z)<540+RAD*1.5*z: act.append((nm,fn,sg,p))
    imgs={}
    def ballpic(e):
        nm,fn,sg,p=e;g={k:p[k] for k in F0};g['tears']=();g['t']=t
        F=Face(p['yaw'],p['pitch'],p['roll'],st*7+sum(map(ord,nm)));return ballimg(nm,p['yaw'],p['pitch'],p['roll'],v,face(F,g,*BR[nm]),p['red'])
    def aff(p,sg):
        k=RAD*p['sc']/core.R;C_=core.C;a=k*p['wx']*p['sy']**-.4;b=-k*p['sk'];d=k*p['sy'];x=p['x']+1080*sg+p['tr']*(1.7*math.sin(t*71)+math.sin(t*113));return T3(a,b,x-a*C_-b*(C_+core.R),0,d,p['fl']-p['h']-d*(C_+core.R))
    def putball(bg,e):
        nm,fn,sg,p=e;im=ballpic(e);p2=fn(q+.5/FPS/b_);sp=math.hypot(p2['x']-p['x'],p2['h']-p['h']-(p2['fl']-p['fl']))*z;n=1 if sp<3.5 or p2['wh']!=p['wh'] else min(8,4+int(sp/4));w=0
        for k in range(n):
            u=k/n;pp={**p,**{c:lerp(p[c],p2[c],u) for c in('x','h','sy','wx','sk','sc','fl')}} if n>1 else p
            w=w+cv2.warpAffine(im,(CM@aff(pp,sg))[:2],(1080,1920),flags=cv2.INTER_AREA if RAD*z/core.R<.75 else cv2.INTER_LINEAR)/n
        return bg*(1-w[...,3:])+w[...,:3]
    def shade(bg,L):   # мягкие тени на траве
        m=np.zeros((480,270),np.float32)
        for x,y,a,b,al in L:
            Q=CM@np.array([x,y,1]);e=np.zeros_like(m);cv2.ellipse(e,((float(Q[0])/4,float(Q[1])/4),(max(.5,2*a*z/4),max(.5,2*b*z/4)),0),float(max(0,al)),-1,cv2.LINE_AA);np.maximum(m,e,out=m)
        m=cv2.resize(cv2.GaussianBlur(m,(0,0),4*z),(1080,1920))[...,None];return bg*(1-m)+np.array([.02,.07,.03],np.float32)*m
    bk=[e for e in act if e[3]['wh']=='b'];fr=[e for e in act if e[3]['wh']=='f']
    sl=[(e[3]['x']+1080*e[2]+40,e[3]['fl']-4,RAD*1.05,34,.5-e[3]['h']*.0012) for e in bk if e[3]['h']<200]
    if sl: bg=shade(bg,sl)
    for e in bk: bg=putball(bg,e)
    # тень от досок на том, кто за забором
    segs=[k for k in range(5) if abs((1080*k+540-cx)*z)<540+540*z+60]
    def state(k):
        kk=k%4;qq=q-29 if k==4 else q
        return kk,qq
    FM=lambda k:CM@T3(PS,0,1080*k,0,PS,PY)
    if bk:
        A=np.zeros((960,540),np.float32)
        for k in segs:
            kk,qq=state(k)
            if (kk==0 and qq>3) or (kk==1 and qq>10) or (kk==2 and qq>16.75) or (kk==3 and qq>24.8): continue
            M=T3(.5,0,7*z,0,.5,10*z)@FM(k);A=np.maximum(A,cv2.warpAffine(PLK[kk][...,3],M[:2],(540,960),flags=cv2.INTER_AREA))
        A=cv2.resize(cv2.GaussianBlur(A,(0,0),3.2*z),(1080,1920))[...,None];bg=bg*(1-.50*A)
    fly=[]
    H_,W_=PLK[0].shape[:2]
    for k in segs:
        kk,qq=state(k);P=PLK[kk];M=FM(k);R=RAI
        op={0:qq>3.0,1:qq>10.0,2:qq>16.75,3:qq>24.8}[kk]
        if kk==3 and op:   # секция падает вперёд целиком
            u=min(1,(qq-24.8)/.40);th=math.pi/2*min(1,u**2.2);bounce=.05*math.exp(-3*(qq-25.2))*abs(math.sin(9*(qq-25.2))) if qq>25.2 else 0
            c,s_=math.cos(th),math.sin(th);y1=FL-843*c+300*s_-bounce*300;w=1+.34*s_;f=lambda x,y:(CM@np.array([x+1080*k,y,1]))[:2]
            dst=[f(540-540*w,y1),f(540+540*w,y1),f(1080,FL+6),f(0,FL+6)];Q_=BCK if th>1.30 else P;fly.append(('q',np.dstack([Q_[...,:3]*(1-.12*s_),Q_[...,3:]]),[(0,0),(W_,0),(W_,int(843/PS)),(0,int(843/PS))],dst));continue
        if not op: bg=onto(bg,R,M);bg=onto(bg,P,M);continue
        i0,i1={0:(3,7),1:(3,7),2:(4,6)}[kk];Rm=R.copy();e0,e1=i0*PW,i1*PW
        if kk<2:
            Rm[:,e0:e1]=0
            for s0,sg_ in((e0,1),(e1,-1)):   # излом бруса
                for y in range(0,H_,3): j=int(PW*.16*(1+math.sin(y*.9)*.6+math.sin(y*.37)));a,b=(s0-j,s0) if sg_>0 else (s0,s0+j);Rm[y:y+3,a:b]=0
        bg=onto(bg,Rm,M);Pm=P.copy();Pm[:,e0:e1]=0;bg=onto(bg,Pm,M)
        if kk==0:
            u=(qq-3.0)*b_*1.75
            for i in range(i0,i1):
                d=np.zeros_like(P[:,:PW]);d=P[:,i*PW:(i+1)*PW];sd=(i-4.5);vx=sd*430+(30 if i%2 else -30);vy=-900-170*(i%3);x=i*108+54+vx*u;y=PY+450+vy*u+1500*u*u;ro=sd*2.6*u+(.6 if i%2 else -.5)*u;sc=PS*(1+1.15*u)
                if y<2500: a,b=sc*math.cos(ro),sc*math.sin(ro);cxp,cyp=PW/2,450/PS;fly.append(('a',d,CM@T3(a,-b,x-a*cxp+b*cyp+1080*k,b,a,y-b*cxp-a*cyp)))
        elif kk==1:   # калитка для кошки: щит качается на верхней петле
            u=(qq-10.0)*b_;th=1.35*math.exp(-1.15*u)*abs(math.cos(4.3*u-.0)) if u>.12 else 1.35*ease(u/.12)
            c,s_=math.cos(th),math.sin(th);x0,x1=i0*108,i1*108;ht=FL-12;w=1+.30*s_;f=lambda x,y:(CM@np.array([x+1080*k,y,1]))[:2];xm=(x0+x1)/2;hw=(x1-x0)/2;yt=PY+100;yb=yt+(ht-yt)*c+50*s_
            d=P[:,e0:e1];dst=[f(x0,yt),f(x1,yt),f(xm+hw*w,yb),f(xm-hw*w,yb)];ty=int((yt-PY)/PS);by=int((ht-PY)/PS);it=('q',np.dstack([d[...,:3]*(1-.25*s_),d[...,3:]]),[(0,ty),(e1-e0,ty),(e1-e0,by),(0,by)],dst)
            top=P.copy();top[ty+2:]=0;top[:,:e0]=0;top[:,e1:]=0;bg=onto(bg,top,M)
            if s_>.25 or qq<11: fly.append(it)
            else: bg=onto4(bg,*it[1:])
        else:   # доски расходятся
            u=ease((qq-16.75)/.35)*(1-.45*ease((qq-17.5)/.8))
            for i in(4,5):
                sd=-1 if i==4 else 1;ro=sd*.17*u+sd*.035*math.exp(-2*(qq-17.5))*math.sin(12*(qq-17.5))*(qq>17.5);d=P[:,i*PW:(i+1)*PW];a,b=PS*math.cos(ro),PS*math.sin(ro);px_,py_=(0 if sd<0 else PW),843/PS;X=i*108+(0 if sd<0 else 108)+sd*78*u;bg=onto(bg,d,CM@T3(a,-b,X-a*px_+b*py_+1080*k,b,a,FL-b*px_-a*py_))
    for k in range(-1,6):
        if abs((1080*k+540-cx)*z)<540+540*z+10: bg=onto(bg,FRO,CM@T3(FRS,0,1080*k,0,FRS*1.10,FY-12))
    bg_f=[f for f in fly if f[0]=='q' and len(f)==4]
    for f in fly:
        if f[0]=='q': bg=onto4(bg,*f[1:])
    sl=[(e[3]['x']+1080*e[2]+46,e[3]['fl']-6,RAD*(1.05-e[3]['h']/700),36,.62-e[3]['h']*.0014) for e in fr]
    if sl: bg=shade(bg,sl)
    if q<8:
        B=ball_f(q)
        if B and q<3.75: pass
    for e in fr: bg=putball(bg,e)
    for f in fly:
        if f[0]=='a': bg=onto(bg,*f[1:])
    B=ball_f(q) if q<8 else None
    if B: x,y,k,ro=B;a,b=k*math.cos(ro),k*math.sin(ro);bg=onto(bg,FOOT,CM@T3(a,-b,x-a*160+b*160,b,a,y-b*160-a*160))
    # мазки: щепки, пыль, пот
    L=Layer();used=False;W2=lambda x,y,p=.5:(z*x+CM[0,2],z*y+CM[1,2],p)
    for t0,x0,y0,n,kd in((3.0,540,HY,26,'w'),(4.07,540,FF,12,'d'),(10.0,1620,FL,10,'d'),(17.5,2700,FF,12,'d'),(17.05,2700,HY,10,'w'),(25.2,3780,FL+290,34,'d')):
        u=(q-t0)*b_/(.75 if kd=='w' else 1.0)
        if not 0<=u<1: continue
        used=True;rn=random.Random(int(t0*100))
        for k in range(n):
            if kd=='w':
                a=rn.uniform(0,6.28);sp=rn.uniform(350,1100);x=x0+math.cos(a)*sp*u*.75;y=y0+math.sin(a)*sp*u*.6+700*u*u;l=rn.uniform(14,46);an=a+u*8*rn.uniform(-1,1);L.stroke(PEN,rn.choice(['#8a5a34','#c08a58','#5fb4b8','#6b4426']),rn.uniform(4,8)*z*(1-u*.5),[W2(x-math.cos(an)*l,y-math.sin(an)*l,.15),W2(x,y,.8),W2(x+math.cos(an)*l,y+math.sin(an)*l,.05)],speed=5000)
            else:
                wd=rn.uniform(60,560 if n>30 else 260);sd=rn.choice((-1,1));x=x0+sd*(40+wd*(1-(1-u)**3));y=y0-rn.uniform(4,60)*u*1.6;L.stroke(SOFT,rn.choice(['#e8dcb4','#cfd79a','#f3ead0']),rn.uniform(24,46)*z*(.55+u),[W2(x,y,.5),W2(x+sd*24,y-8,.5)],speed=4000,opaque=.8*(1-u))
    if used:
        a=L.arr(1080,1920);al=np.clip(a[...,3:],0,1);c=np.clip(a[...,:3]/np.maximum(al,1e-4),0,1)**(1/2.2);bg=bg*(1-al)+c*al
    if spd>9: k=int(min(130,spd*1.1))|1;bg=cv2.blur(bg,(k,1))
    vg=seq(dict(k=.55),[(2.95,.2,dict(k=.10)),(6.2,.8,dict(k=.55)),(9.95,.2,dict(k=.10)),(13.2,.8,dict(k=.55)),(16.75,.3,dict(k=.10)),(20.2,.8,dict(k=.55)),(22.5,2,dict(k=.85)),(25,.2,dict(k=.10)),(28,1,dict(k=.55))],q)['k'];bg=bg*(1-VR*vg)
    fl=sum(max(0,1-abs(q-c-.05)/.22)*k for c,k in((3.0,.45),(10.0,.28),(17.1,.18),(25.2,.5)))
    if fl>0: bg=bg*(1-fl)+np.array([1,.98,.90],np.float32)*fl
    return (np.clip(bg,0,1)*255+.5).astype(np.uint8)
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32);VR=np.clip((np.sqrt(((xx-540)/640)**2+((yy-1090)/1050)**2)-.60)*1.25,0,1)[...,None]**1.4
if __name__=='__main__':
    import time
    if sys.argv[1]=='s':
        T=time.time();im=[frame(min(N-1,int(float(x)*b_*FPS))) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T)/len(im),2))
        r=[np.concatenate([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in im[k:k+6]],1) for k in range(0,len(im),6)];Image.fromarray(np.concatenate([np.pad(x,((0,0),(0,2160-x.shape[1]),(0,0))) for x in r],0)).save(sys.argv[2])
    else:
        a,b,s_=map(int,sys.argv[1:4]);os.makedirs('fs',exist_ok=True)
        for i in range(a,min(b,N),s_):
            f=f'fs/{i:04d}.jpg'
            if not os.path.exists(f): Image.fromarray(frame(i)).save(f+'.tmp','JPEG',quality=96,subsampling=0);os.rename(f+'.tmp',f)
