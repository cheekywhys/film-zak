import sys
from hand import *
import cv2
cv2.setNumThreads(1)
from PIL import Image
PEN='deevad/soft-dip-pen';LIN='deevad/liner';RIG='deevad/rigger_brush';SOFT='classic/modelling';INK='#1d1a2b'
R=280;S=704;C=352;K=330;RK=1.0;SW=int(K*4.6);SH=int(K*math.pi)
FPS=60;DUR=6.0;N=int(FPS*DUR)
rd=lambda f:np.array(Image.open(f))
SHEET={k:rd(k+'.png')[...,:3] for k in('br','bd','kr','my','us','jp','de')}
_raw=[[rd(f'{n}{v}.png') for v in range(3)] for n in 'MGI'];_RES={}
def setres(k):
    """k — во сколько раз крупнее рисуем шар (для крупных планов)"""
    global R,S,C,RK,MM,GG,II,X0,Y0,Z0,DISK
    if k not in _RES:
        R=280*k;S=int(704*k);C=S/2
        q=[[cv2.resize(i,(S,S),interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA).astype(np.float32)/255 for i in g] if k!=1 else [i.astype(np.float32)/255 for i in g] for g in _raw]
        yy,xx=np.mgrid[0:S,0:S].astype(np.float32);x=(xx-C)/R;y=(yy-C)/R;rr=np.sqrt(x**2+y**2);d=np.clip((1-rr)*R+.3,0,1);m=np.maximum(1,rr/.998);x=x/m;y=y/m;_RES[k]=(R,S,C,q,x,y,np.sqrt(np.maximum(0,1-x**2-y**2)),d)
    R,S,C,q,X0,Y0,Z0,DISK=_RES[k];MM,GG,II=q;RK=k
setres(1.0)
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
class Tr:  # дорожка: ключи (t, значение)
    def __init__(s,*k): s.k=k
    def __call__(s,t):
        k=s.k
        if t<=k[0][0]: return k[0][1]
        for (a,u),(b,v) in zip(k,k[1:]):
            if t<=b: return u+(v-u)*ease((t-a)/(b-a))
        return k[-1][1]
class Face:
    def __init__(s,yaw,pitch,roll,seed):
        s.y,s.p,s.r=yaw,pitch,roll;s.rnd=random.Random(seed);s.out=[]
    def J(s,a): return (s.rnd.random()*2-1)*a
    def m(s,x,y,p=.5):
        d=math.hypot(x,y); 
        if d>.985: x*=.985/d;y*=.985/d
        z=math.sqrt(max(0,1-x*x-y*y))
        c,n=math.cos(s.p),math.sin(s.p); y,z=y*c+z*n,-y*n+z*c
        c,n=math.cos(s.y),math.sin(s.y); x,z=x*c+z*n,-x*n+z*c
        c,n=math.cos(s.r),math.sin(s.r); x,y=x*c-y*n,x*n+y*c
        if z<.05: p=0
        return (C+R*x,C+R*y,p)
    def pen(s,L,P,w=.014,col=INK,br=PEN,k=.6,**kw): L.stroke(br,col,R*w,[s.m(a[0]+s.J(.0022),a[1]+s.J(.0022),a[2]*k) for a in P],**kw)
    def fill(s,L,Q,col,w=.02,lock=False):
        Q=Q+[Q[0]];ys=[a[1] for a in Q];y=min(ys)+w*.8
        while y<max(ys)-w*.4:
            xs=sorted(x0+(y-y0)/(y1-y0)*(x1-x0) for (x0,y0),(x1,y1) in zip(Q,Q[1:]) if (y0<=y)!=(y1<=y))
            for u,v in zip(xs[::2],xs[1::2]):
                if v-u>w*1.7: L.stroke(LIN,col,R*w,[s.m(u+w*.9,y,.6),s.m((u+v)/2,y,.6),s.m(v-w*.9,y,.6)],speed=5000,lock=lock)
            y+=w*.85
        L.stroke(LIN,col,R*w*.55,[s.m(a[0],a[1],.6) for a in Q],speed=5000,lock=lock)
def mixh(a,b,t):
    f=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)]);return '#%02x%02x%02x'%tuple(int(v) for v in f(a)*(1-t)+f(b)*t)
def rgba(L):
    a=L.arr(S,S);al=np.clip(a[...,3:],0,1);c=np.where(al>1e-4,a[...,:3]/np.maximum(al,1e-4),0)
    return np.concatenate([np.clip(c,0,1)**(1/2.2)*al,al],2)   # премультиплицировано, sRGB
def over(d,s): return s+d*(1-s[...,3:])
def face(F,g,lidc,iris,browc):
    """g — параметры позы лица"""
    lay=[]
    B=Layer()
    for sx in(-1,1):
        x,y=sx*.52,.17
        for k in range(3): B.stroke(SOFT,'#ff6a5e',R*.075,[F.m(x-.07,y+.01*k,.3),F.m(x,y,.5),F.m(x+.07,y+.01*k,.25)],opaque=.22*g['bl'])
        for k in range(4): F.pen(B,[(x-.055+k*.043,y-.045,.3),(x-.07+k*.043,y,.8),(x-.09+k*.043,y+.045,.05)],.010,'#a81f2c')
    lay.append(B)
    for i,sx in enumerate((-1,1)):
        es=g['es'];cx=sx*(.285+.10*(es-1));cy=-.17+(.012 if i else 0)+g['ey'];a=.205*es*(1 if i==0 else .94);U=g['U']*(1 if i==0 else .92)+g['tw']*(1 if i else 0);D=g['D'];tl=g['tilt']*sx*-1
        E=[math.cos(math.pi*(1-j/12)) for j in range(13)]; rnd_=lambda s:max(0,1-s*s)**.55
        up=[(cx+a*s,cy-U*rnd_(s)+tl*s*a) for s in E]; lo=[(cx+a*s,cy+D*rnd_(s)+tl*.25*s*a) for s in E]
        op=min(u[1]-l[1] for u,l in zip(lo,up)) if 0 else (U+D)
        L=Layer()
        if op>.05:
            vn=g['vn'];F.fill(L,up+lo[::-1][1:-1],mixh('#f8f4ea','#f2aaa0',vn*.75),.022)
            px=cx+g['px']*a*.62;py=cy+g['py']*.12;ps=g['ps'];w=.018
            circ=lambda r,n=16:[(px+r*math.cos(j*6.283/n),py+r*1.05*math.sin(j*6.283/n)) for j in range(n)]
            if vn>.05:
                rv=random.Random(41+i)
                for k in range(11):
                    t=k*.571+rv.random()*.3;l=(.25+.35*rv.random())*vn;Rm=lambda q:(cx+a*q*math.cos(t+.25*(1-q)*(rv.random()-.5)),cy+(D if math.sin(t)>0 else U)*q*math.sin(t))
                    A,B_,C_=Rm(1.0),Rm(1-l*.5),Rm(1-l);F.pen(L,[(*A,.8),(*B_,.6),(*C_,.05)],.011,'#c01c28',lock=True)
                    F.pen(L,[(*B_,.5),(B_[0]+.03*(rv.random()-.5)*2,B_[1]+.03*(rv.random()-.5)*2,.35),(C_[0]+.045*(rv.random()-.5)*2,C_[1]+.045*(rv.random()-.5)*2,.05)],.007,'#cf3a40',lock=True)
            for k in range(5): F.pen(L,[(cx-a*.9,cy-U*.72+k*.016,.4),(cx,cy-U*.93+k*.016,.7),(cx+a*.9,cy-U*.72+k*.016,.4)],.014,'#a3a9cc',br=RIG,lock=True,opaque=.6)
            F.fill(L,circ(ps),iris[0],w,True)
            for j in range(18):
                t=j*.349+F.J(.05);F.pen(L,[(px+ps*.92*math.cos(t),py+ps*.95*math.sin(t),.6),(px+ps*.5*math.cos(t),py+ps*.5*math.sin(t),.3)],.010,iris[1] if math.sin(t)>-.25 else iris[2],lock=True,k=1)
            F.fill(L,circ(ps*.56,12),'#0f0d18',w*.8,True)
            Q=circ(ps);F.pen(L,[(*u,.6) for u in Q+Q[:2]],.008,lock=True)
            F.pen(L,[(px-ps*.48,py-ps*.40,.6),(px-ps*.30,py-ps*.56,.95),(px-ps*.10,py-ps*.50,.5)],.030,'#ffffff',lock=True)
            if g['spk']>.05:
                z_=g['spk'];bob=.012*math.sin(g['t']*9)
                for k in range(5): F.pen(L,[(px-ps*.6+k*ps*.1,py+ps*(.62-.03*k),.2),(px,py+ps*(.80-.05*k),.7),(px+ps*.6-k*ps*.1,py+ps*(.62-.03*k),.2)],.02*z_,'#ffd9a0',br=RIG,lock=True,opaque=.5)
                F.fill(L,[(px-ps*.34+ps*.34*z_*math.cos(q*.6283),py-ps*.36+bob+ps*.28*z_*math.sin(q*.6283)) for q in range(10)],'#ffffff',.012,True)
                F.fill(L,[(px+ps*.36+ps*.15*z_*math.cos(q*.785),py+ps*.34-bob+ps*.15*z_*math.sin(q*.785)) for q in range(8)],'#ffffff',.010,True)
                for ax,ay,sz in((.05,.62,.16),(.52,-.30,.13)):
                    sz*=ps*z_*(1+.25*math.sin(g['t']*11+ax*9))
                    for dx,dy in((1,0),(0,1)): F.pen(L,[(px+ps*ax-dx*sz*1.6,py+ps*ay-dy*sz*1.6,.02),(px+ps*ax,py+ps*ay,.8),(px+ps*ax+dx*sz*1.6,py+ps*ay+dy*sz*1.6,.02)],.016,'#ffffff',lock=True)
            F.pen(L,[(px+ps*.40,py+ps*.45,.7),(px+ps*.5,py+ps*.3,.5)],.015,'#ffffff',lock=True)
        lay.append(L);L=Layer()
        if g['pt'] is not None and g['pt']<.97:   # глаза, нарисованные на веках: веко с рисунком сминается вверх
            o=g['pt'];T0=cy-.215;H=.43*(1-o);fy=lambda v:T0+H*v   # v 0..1
            q=[(cx+a*1.02*s,T0+.215*(1-rnd_(s))*(1-.75*o)) for s in E]+[(cx+a*1.02*s,fy(.5+.5*rnd_(s))) for s in E[::-1][1:-1]]
            F.fill(L,q,'#efe8d6',.022)
            pp=.105;vx=cx+g['px']*a*.45
            F.fill(L,[(vx+pp*math.cos(j*.449),fy(.52+.245*math.sin(j*.449))) for j in range(14)],'#6b4a2c',.016,True)
            F.fill(L,[(vx+pp*.55*math.cos(j*.524),fy(.52+.135*math.sin(j*.524))) for j in range(12)],'#17131c',.013,True)
            F.pen(L,[(a_,b_,.55) for a_,b_ in q+q[:2]],.013)
            if o>.03:
                F.pen(L,[(cx+a*1.05*s,fy(.5+.5*rnd_(s)),.35+.6*rnd_(s)) for s in E],.022)
                for j in(3,6,9): F.pen(L,[(cx+a*1.0*E[j],fy(.5+.5*rnd_(E[j])),.7),(cx+a*1.12*E[j],fy(.5+.5*rnd_(E[j]))+.05,.05)],.011)
            lay.append(L);L=Layer()
        # веко — своей краской
        full=.235
        if op>.05 and U<.17 and g['lid']>.02:
            so=[(cx+a*1.04*s,cy-(U+(full-U)*g['lid'])*rnd_(s)+tl*s*a) for s in E]
            F.fill(L,[(p[0],p[1]) for p in up]+so[::-1][1:-1],lidc[0],.02)
            for k in range(4): F.pen(L,[(cx-a*.6,cy-U-(full-U)*.25*(k+.6)+.05,.2),(cx-a*.05,cy-U-(full-U)*.22*(k+.6),.7),(cx+a*.6,cy-U-(full-U)*.25*(k+.6)+.05,.2)],.014,lidc[1+k%2],br=RIG,lock=True,opaque=.7)
        w=.020+.006*(op<.05)
        if g['pt'] is None or g['pt']>.5: F.pen(L,[(p[0],p[1],(.2,.55,.95,1,.95,.55,.2)[min(6,j//2)]) for j,p in enumerate(up)],w)
        if g['pt'] is not None and g['pt']<.06: pass
        elif op>.05: F.pen(L,[(p[0],p[1],.25+.35*rnd_(E[j])) for j,p in enumerate(lo)],.012)
        else:
            for k in(-1,0,1): F.pen(L,[(cx+sx*a*1.05,cy+k*.035,.7),(cx+sx*a*1.38,cy+k*.075-.005,.05)],.011)
            F.pen(L,[(cx-.1,cy+.045,.05),(cx,cy-.0,.5),(cx+.1,cy+.045,.05)],.009)
        # бровь
        by=cy+g['by']*(1 if i==0 else g['basym'])*(1+.9*(es-1));bt=g['bt']*-sx
        f=lambda t:(cx+sx*(-.17+.36*t),by-bt*sx*(.5-t)*.0+g['bt']*(.5-t)-g['ba']*math.sin(math.pi*t))
        th=g['bw'];wd=lambda t:th*(.6+.4*math.sin(math.pi*min(1,t*1.1+.15)))*(1-max(0,t-.45)*1.4)
        T=[j/7 for j in range(8)]
        F.fill(L,[(f(t)[0],f(t)[1]-wd(t)/2) for t in T]+[(f(t)[0],f(t)[1]+wd(t)/2) for t in T[::-1]],browc[0],.013)
        for k in range(34):
            t=F.rnd.random()*.93;x,y=f(t);x2,y2=f(min(1.1,t+.12));y+=F.J(.42)*wd(t)
            F.pen(L,[(x,y,.6),((x+x2)/2,(y+y2)/2-.016,.55),(x2+sx*.012,y2-.028-.015*F.rnd.random(),.03)],.0085,browc[1] if k%3==0 else browc[0])
        lay.append(L)
    # рот
    mx,my,mw,mc,cu,cl,e,mt=(g[k] for k in('mx','my','mw','mc','cu','cl','e','mt'))
    E=[math.cos(math.pi*(1-j/14)) for j in range(15)];h=lambda s:max(0,1-s*s)**e
    base=lambda s:my-mc*s*s+mt*s
    up=[(mx+mw*s,base(s)+cu*h(s)) for s in E];lo=[(mx+mw*s,base(s)+cl*h(s)) for s in E];op=cl-cu
    L=Layer()
    if op>.045:
        F.fill(L,up+lo[::-1][1:-1],'#3a0b18',.022)
        for k in range(4): F.pen(L,[(mx-mw*.6,my+cu+op*(.35+.07*k),.3),(mx,my+cu+op*(.30+.07*k),.7),(mx+mw*.6,my+cu+op*(.35+.07*k),.3)],.03,'#1c0510',br=RIG,lock=True)
        if g['to']>.03:
            ty=my+cl-op*g['to'];tw=mw*.62
            F.fill(L,[(mx+tw*u,ty+v*op) for u,v in((-1,.34),(-.75,.10),(-.38,.0),(-.02,.07),(.36,-.01),(.76,.10),(1,.34),(.7,.7),(-.7,.7))],'#d9485a',.022,True)
            for k in range(7): F.pen(L,[(mx-tw*.75+k*tw*.25,ty+.26*op,.2),(mx-tw*.7+k*tw*.235,ty+.15*op,.7),(mx-tw*.66+k*tw*.22,ty+.07*op,.2)],.02,('#f07a80','#ef6d78','#c23350')[k%3],br=RIG,lock=True)
            F.pen(L,[(mx-.01,ty+.12*op,.7),(mx-.015,ty+.24*op,.5),(mx-.02,ty+.4*op,.05)],.010,'#7c1830',lock=True)
        if g['te']>.02:
            F.fill(L,[(a,b-.01) for a,b in up]+[(a,b+g['te']*h(s)**.6) for (a,b),s in zip(up[::-1],E[::-1])],'#fbf6e6',.018,True)
            F.pen(L,[(a,b+g['te']*h(s)**.6,.55) for (a,b),s in zip(up,E)],.009,lock=True)
            for k in range(7):
                s=-.72+k*.24;a,b=mx+mw*s,base(s)+cu*h(s);F.pen(L,[(a,b+g['te']*.55*h(s)**.6,.1),(a+.004,b+g['te']*.95*h(s)**.6,.5)],.006,'#b9aebf',lock=True)
        if g['gr']>.3:
            F.fill(L,up+lo[::-1][1:-1],'#f7f0dd',.02,True)
            F.pen(L,[(mx+mw*s,base(s)+(cu+cl)/2*h(s)+.012*math.sin(j*2.1),.55) for j,s in enumerate(E)],.012,'#6a5560',lock=True)
            for k in range(4): F.pen(L,[(mx-mw*.8+k*.01,my+cl*.75,.1),(mx,my+cl*.92,.6),(mx+mw*.8,my+cl*.75,.1)],.018,'#bdb0b8',br=RIG,lock=True,opaque=.6)
        Q=up+lo[::-1][1:-1];O=Layer();F.pen(O,[(a,b,.55+.35*math.sin(j/len(Q)*6.28)) for j,(a,b) in enumerate(Q+Q[:2])],.017,g.get('mcol',INK));lay+=[L,O]
    else:
        n=len(up);F.pen(L,[(a,(b+lo[j][1])/2,.25+.7*math.sin(math.pi*(j+.3)/n)) for j,(a,b) in enumerate(up)],.027*g.get('mk',1.),g.get('mcol',INK))
        if g.get('lip'): F.pen(L,[(a,(b+lo[j][1])/2+.026,.3+.7*math.sin(math.pi*(j+.3)/n)) for j,(a,b) in enumerate(up)],.018,g['lip'])
        F.pen(L,[(mx-.07,my+cl+.085,.05),(mx,my+cl+.10,.5),(mx+.07,my+cl+.085,.05)],.009);lay.append(L)
    O=Layer()
    for s,j in(((-1,0),(1,-1)) if mw>.15 else ()):
        a,b=up[j];d=1 if mc>0 else -1; d*=min(1,mw/.2);k_=min(1,mw/.2);F.pen(O,[(a+s*.005,b-.055*d,.1),(a+s*.035*k_,b-.005*d,.8),(a+s*.03*k_,b+.045*d,.1)],.013*(.5+.5*k_))
    lay.append(O)
    # слёзы
    for (x,y,sz,ro) in g.get('tears',()):
        c,q=math.cos(ro),math.sin(ro);fx=lambda u,v:(x+sz*(u*c-v*q),y+sz*(u*q+v*c))
        P=[fx(u,v) for u,v in((0,-1.5),(.35,-.6),(.72,.1),(.62,.75),(0,1.05),(-.62,.75),(-.72,.1),(-.35,-.6))]
        F.fill(O,P,'#8fd3f2',.012);F.pen(O,[(*fx(.45,0),.4),(*fx(.4,.6),.9),(*fx(-.1,.85),.4)],.012,'#3b8fcb');F.pen(O,[(*fx(-.32,-.1),.5),(*fx(-.36,.35),.9)],.012,'#ffffff');F.pen(O,[(*p,.5) for p in P+P[:2]],.009)
    if g['bub']>.02:
        b_=g['bub'];x,y=.06+b_*.5,.12+b_*.55;c_=[(x+b_*math.cos(j*.449),y+b_*math.sin(j*.449)) for j in range(14)];Bb=Layer()
        F.fill(Bb,c_,'#bfe6f4',.02);bi=rgba(Bb)*.62;Bo=Layer()
        F.pen(Bo,[(*p,.6) for p in c_+c_[:2]],.012,'#2b4a68');F.pen(Bo,[(x-b_*.6,y-b_*.1,.2),(x-b_*.45,y-b_*.5,.9),(x-b_*.1,y-b_*.66,.2)],.02,'#ffffff')
        bub=over(bi,rgba(Bo))
    else: bub=None
    im=np.zeros((S,S,4),np.float32)
    for l in lay: im=over(im,rgba(l))
    if bub is not None: im=over(im,bub)
    return im
def ballimg(name,yaw,pitch,roll,v,fc,red=0):
    c,n=math.cos(-roll),math.sin(-roll);x=X0*c-Y0*n;y=X0*n+Y0*c;z=Z0
    c,n=math.cos(-yaw),math.sin(-yaw);x,z=x*c+z*n,-x*n+z*c
    c,n=math.cos(-pitch),math.sin(-pitch);y,z=y*c+z*n,-y*n+z*c
    u=SW/2+np.arctan2(x,z)*K;w=SH/2+np.arcsin(np.clip(y,-1,1))*K
    u=np.clip(u,24,SW-30);w=np.clip(w,75,SH-80)
    A=cv2.remap(SHEET[name],u.astype(np.float32),w.astype(np.float32),cv2.INTER_LINEAR).astype(np.float32)/255
    if red>0:
        lv=np.clip((Y0+1.15-2.3*(1-red))*2.2,0,1)[...,None]*.80;A=A*(1-lv)+np.array([.86,.07,.05],np.float32)*(.55+.45*A.max(2,keepdims=True))*lv
    M=MM[v];mul=M[...,:3]*M[...,3:]+(1-M[...,3:])*.6
    A=A*mul; al=GG[v][...,3:];b_=np.clip((GG[v][...,2:3]-.84)/.09,0,1);al=al*(b_+(1-b_)*.20);A=A*(1-al)+GG[v][...,:3]*al
    # свет падает и на лицо
    f=fc.copy();f[...,:3]*=(.35+.65*mul)
    im=np.concatenate([A*DISK[...,None],DISK[...,None]],2);im=over(im,f*DISK[...,None])
    i=II[v];im=over(im,np.concatenate([i[...,:3]*i[...,3:],i[...,3:]],2));return im
