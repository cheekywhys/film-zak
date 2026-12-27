# et6.py — ЭТАЖ 6, подъезд (80,9 с). python3.12 et6.py s лист.jpg t… | r от до [шаг сдвиг] → f6/
from akt import *
_LS6={139:1.0,140:6.7,141:11.2,142:15.3,143:18.2,144:22.8,145:26.7,146:30.4,147:34.2,148:36.0,149:37.0,150:39.6,151:41.4,152:44.7,153:48.3,154:51.0,155:54.7,156:58.1,157:60.6,158:63.0,159:68.8,160:75.0,161:76.7}
rep(_LS6);TEND6=80.9;A6=['us','br','jp','in','au','eg'];DEAD6=dict(DEAD,de=-1,it=-1,eg=74.6)
POD=lambda:CamY((0,-5.5,1.65),(0,10,1.95),1226.7);OFF6=74.45
STZ=lambda x,y:max(0.,min(2.09,(y-5.6)*.633)) if y>5.6 else 0.       # высота ступеней
SM=1170                                                             # этаж с перекрытием, точек
RL=[(4.55,5.35,1),(8.95,9.75,1),(13.25,13.75,1),(13.75,14.2,1),(14.2,14.7,1),(48.55,48.95,-1),(49.1,49.5,-1),(49.75,50.2,-1),(52.55,53.0,-1),(53.0,53.6,-1),(79.6,80.4,-1)]   # перелёты между этажами: вверх 1, вниз -1
def level(t):                                                       # что написано на стене
    return 1 if t<48.75 else 2 if t<49.3 else 3 if t<49.95 else 4 if t<52.8 else 5 if t<53.3 else 6 if t<80 else 7
_pl={}
def place(n,off):                                                   # подъезд с нужным номером этажа
    if (n,off) not in _pl:
        a=im_('podyezd_T.jpg' if off else 'podyezd_A.jpg').copy()
        if n!=1:
            C=POD();q=cv2.imread(Z+f'tex/et{n}.png')[...,:3][...,::-1];h,w=q.shape[:2];D_=np.float32([C.P(x,5.57,z)[:2] for x,z in((-3.78,3.20),(-2.28,3.20),(-2.28,2.70),(-3.78,2.70))]);M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),D_);b=cv2.warpPerspective(q,M_,(1920,1080),flags=cv2.INTER_AREA);m_=cv2.warpPerspective(np.full((h,w),255,np.uint8),M_,(1920,1080),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255;k=.16 if off else .80
            a=(a*(1-m_)+b*k*m_).astype(np.uint8)
        _pl[n,off]=a
    return _pl[n,off]
def back(C,t,off=0):                                                # фон с перелётом между этажами
    r=[q for q in RL if q[0]<=t<q[1]]
    if not r: return C.bg(place(level(t),off)),0.
    a,b,d=r[0];u=(t-a)/(b-a);u=u*u*(3-2*u) if b-a>.6 else u;A_=place(level(a-.01),off);B_=place(level(b+.01),off);sl=np.full((SM-1080,1920,3),(58,54,48),np.uint8);sl[:14]=(30,28,25);sl[-14:]=(30,28,25)
    big=np.vstack([B_,sl,A_]) if d>0 else np.vstack([A_,sl,B_]);y0=int(SM*(1-u) if d>0 else SM*u);y0=max(0,min(big.shape[0]-1080,y0));f=big[y0:y0+1080];v=SM/(b-a)/30;k=max(1,int(v*.55*(math.sin(math.pi*u)**.5)))
    if k>2: f=cv2.blur(f,(1,k))
    return C.bg(f),math.sin(math.pi*u)
def run6(bg,t,i,d):                                                 # бегут по ступеням, пока этажи мелькают
    for k,n in enumerate(sorted(A6,key=lambda n:-ALL.index(n)%4)):
        p=t*4.2+k*.37;h=abs(math.sin(p*math.pi))*70;X=330+252*k+30*math.sin(t*3+k);Y=1000-(k%2)*170;g=(SCARE,WIDE,ARC)[k%3] if d>0 else (LAUGH if n in('in','us') else SURP);bg=ball(bg,n,dict(g,yaw=(.35 if d>0 else -.1)*(1 if k%2 else .6),px=.3*d),i,X,Y,118-(k%2)*16,h,.12*max(0,1-abs(math.sin(p*math.pi))*3),.10*math.sin(p*6),st('R6',n,lambda v,k=k:(330/118+.2*math.sin(v*3+k),abs(math.sin((v*4.2+k*.37)*math.pi))*.6,0,0),82,cap=.7)(t))
    return bg
def dq(C,sx,y0,z0=.03,z1=2.34,w=1.14,e=0.):                         # углы двери на экране: дальний верх, ближний верх, ближний низ, дальний низ
    X=sx*(4.3-.14);a=y0+w/2;b=a-w*(1-e);return np.float32([C.P(X,a,z1)[:2],C.P(X,b,z1)[:2],C.P(X,b,z0)[:2],C.P(X,a,z0)[:2]])
def glow(bg,C,sx,y0,k,e=0.,off=0):                                  # тёплый свет: щель под дверью и глазок (k), открытие (e)
    X=sx*(4.3-.15);s,c=surf()
    if e>.01:
        q=dq(C,sx,y0);a0,a1=[int(v) for v in(q[:,0].min(),q[:,0].max()+1)];q2=dq(C,sx,y0,e=e*.90);src=bg.copy();c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();g=cairo.LinearGradient(0,q[1][1],0,q[2][1]);g.add_color_stop_rgb(0,1,.93,.62);g.add_color_stop_rgb(.6,1,.97,.82);g.add_color_stop_rgb(1,1,.86,.48);c.set_source(g);c.fill();bg=lay(bg,s);M_=cv2.getPerspectiveTransform(q,q2);w=cv2.warpPerspective(src,M_,(W,H));m_=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m_,q2.astype(np.int32),255);w=cv2.convertScaleAbs(w,alpha=.75);bg=bg.copy();bg[m_>0]=w[m_>0];s,c=surf()
        P=[C.P(X,y0-.57+0,0)[:2],C.P(X,y0+.57,0)[:2],C.P(sx*(4.3-4.6*e),y0+1.0,0)[:2],C.P(sx*(4.3-4.2*e),y0-2.4*e,0)[:2]];A_,B_=C.P(X,y0,0)[:2],C.P(sx*(4.3-4.4*e),y0-.6,0)[:2];c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();g=cairo.LinearGradient(*A_,*B_);g.add_color_stop_rgba(0,1,.86,.45,.75);g.add_color_stop_rgba(1,1,.80,.35,0);c.set_source(g);c.fill()
        x,y=C.P(X,y0,1.2)[:2];m=C.P(X,y0,0)[2];g=cairo.RadialGradient(x,y,m*.2,x,y,m*(1.2+2.6*e));g.add_color_stop_rgba(0,1,.88,.50,.62*e);g.add_color_stop_rgba(1,1,.80,.35,0);c.set_source(g);c.arc(x,y,m*(1.2+2.6*e),0,7);c.fill()
    if k>.01:
        a,b=C.P(X,y0-.57,.02)[:2],C.P(X,y0+.57,.02)[:2];m=C.P(X,y0,0)[2];c.set_line_width(m*.055);c.set_source_rgba(1,.88,.50,k);c.move_to(*a);c.line_to(*b);c.stroke();x,y=C.P(X-sx*.4,y0,0)[:2];c.save();c.translate(x,y);c.scale(1,.28);g=cairo.RadialGradient(0,0,2,0,0,m*1.15);g.add_color_stop_rgba(0,1,.84,.42,.62*k);g.add_color_stop_rgba(1,1,.8,.35,0);c.set_source(g);c.arc(0,0,m*1.15,0,7);c.fill();c.restore();x,y=C.P(X-sx*.05,y0,1.62)[:2];g=cairo.RadialGradient(x,y,1,x,y,m*.20);g.add_color_stop_rgba(0,1,.97,.75,k);g.add_color_stop_rgba(1,1,.85,.4,0);c.set_source(g);c.arc(x,y,m*.20,0,7);c.fill()
    return lay(bg,s)
def kivi6(bg,C,t):                                                  # спрятанная птичка: на почтовых ящиках
    if any(a<=t<b for a,b,_ in RL): return bg
    X,Y,m=C.P(-2.74,5.5,1.86);k=m*.36/300;h=.05*m*abs(math.sin(t*9)) if t%5.5<.7 else 0;sd=-1 if (t//4.1)%2 else 1;return paste(bg,OD['kivi'],np.array([[k*sd,0,X-k*sd*172],[0,k,Y-h-k*250]]))
VD=((144,-1,3.7),(146,1,3.7),(147,-1,3.7),(148,1,3.7),(155,1,3.7))  # чей голос из какой двери
def dvk(n,t): return .35+.65*amp(n,t) if LS[n]-.25<t<LS[n]+DUR_[n]+.2 else 0.
def knock(bg,C,t):
    for n,sx,y in VD:
        k=dvk(n,t)
        if k: bg=glow(bg,C,sx,y,k)
    return bg
# ---------- где стоят
G6a={'us':(.95,-.15),'br':(2.15,.45),'jp':(-1.15,.95),'in':(-.35,-.05),'au':(-2.25,.15),'eg':(1.55,1.65)}
def runin(n,t,t0,G,top=0):                                          # вбегают: снизу кадра (от камеры) или сверху по лестнице спиной
    k=A6.index(n);x,y=G[n];u=ease((t-t0-.08*k)/.75);return x*.7*(1-u)+x*u,y-3.8*(1-u)+0*u,.34*abs(math.sin(u*math.pi*3))*(0<u<1)
def runup(n,t,t0,sd=1):                                             # убегают вверх по правому маршу
    k=A6.index(n);return ease((t-t0-.07*k)/1.0)
W6={'us':1.3,'br':2.7,'jp':1.7,'in':2.2,'au':3.1,'eg':1.0}
M6=act(G6a,{},jp=(('in',6.8,1.2),('in',11.3,1.3),('au',19.6,1.0),('все',22.95,1.5),('jp',26.8,1.),('br',37.1,.8),('us',39.7,2.4),('in',41.5,1.6),('in',43.2,1.6),('us',44.8,1.3),('us',51.1,1.7),('us',52.0,1.7),('все',54.75,1.),('au',60.7,2.2),('us',76.8,2.2),('us',78.2,2.0),('in',75.05,1.2)),yw={'us':[(15.2,.05),(18.0,None)],'eg':[(54.8,.55),(57.9,.2),(60.5,-.3),(62.9,.1),(66.9,.6),(68.4,.45)],'jp':[(26.6,.0),(28.6,-.55),(30.2,None)],'in':[(41.4,.1)]},shk=(('все',23,26.4),('все',30.5,36.8),('все',74.5,80.9)))
def m6_(n,t):
    x,y,h,s,ro,yw=M6(n,t);k=A6.index(n)
    for a,b in((0.0,3.55),(5.35,7.95),(9.75,12.45),(14.7,99)):      # вбежали, потом удрали вверх
        if a<=t<(b+1.3 if b<90 else 999):
            G=G6a;u=ease((t-a-.08*k)/.75);y=G[n][1]-3.8*(1-u);x=G[n][0];h+=.34*abs(math.sin(u*math.pi*3))*(0<u<1)
            if b<90 and t>b:
                v=ease((t-b-.05*k)/.95);y+=(8.6-y)*v;x+=(W6[n]-x)*min(1,v*2);h+=.30*abs(math.sin(v*math.pi*5))*(0<v<1);yw+=.4*math.sin(math.pi*v)
    if 14.6<t<18.1 and n=='us': s+=.05*math.sin(t*13)                # задыхается
    if 22.7<t<53:                                                   # испуганные двери: сбились в кучу
        e=ease((t-23.0)/.5)*(1-ease((t-41.0)/.5));x+=(x*.72-x)*e
    if 22.8<t<41:                                                   # отшатываются от говорящей двери
        for q,sx,_y in VD[:4]:
            w=ease((t-LS[q])/.25)*(1-ease((t-LS[q]-DUR_[q]-.5)/.5));x-=sx*.38*w;yw+=(sx*.62-yw)*w*(n!='jp' or q!=144)
    if 46.3<t<48.9:                                                 # спиной вперёд — на лестницу
        i0=0 if n=='in' else .75+.10*k;v=ease((t-46.35-i0)/1.6 if n=='in' else (t-47.3-.07*k)/1.1);yb=8.3 if n=='in' else 7.6;y+=(yb-y)*v;x+=(W6[n]-x)*min(1,v*1.7);h+=.26*abs(math.sin(v*math.pi*4))*(0<v<1);yw=yw*(1-v)
    if 48.9<=t<50.2: y=8.;x=W6[n]
    if 50.2<=t<52.6:
        x,y=G6a[n]
        if t>51.9: v=ease((t-51.95-.05*k)/.6);y+=(8.-y)*v;x+=(W6[n]-x)*min(1,v*2);h+=.3*abs(math.sin(v*math.pi*3))*(0<v<1)
    if t>=53.6: x,y=G7a[n];u=ease((t-53.6-.06*k)/.7);y+=2.2*(1-u)*(y>-9);h+=.3*abs(math.sin(u*math.pi*2))*(0<u<1)
    if t>=53.6 and n=='eg':
        a=ease((t-66.2)/1.2);x+=(2.75-x)*a;y+=(3.35-y)*a;h+=.22*abs(math.sin(a*math.pi*3))*(0<a<1);b=ease((t-73.0)/1.0);x+=(4.05-x)*b;y+=(3.7-y)*b;h+=.12*math.sin(math.pi*b)
    if t>=53.6 and n=='au' and t>60.4: a=ease((t-60.5)/.4)*(1-ease((t-66)/.6));x+=.35*a
    if t>78.6 and n!='eg': v=ease((t-78.65-.06*k)/.95);y+=(8.6-y)*v;x+=(W6[n]-x)*min(1,v*2);h+=.3*abs(math.sin(v*math.pi*4))*(0<v<1);yw=yw*(1-v)-.0
    return x,y,h,s,ro,cl(yw,-.8,.8)
G7a={'us':(.15,-.20),'br':(-1.0,.35),'jp':(-1.75,1.15),'in':(-2.45,.05),'au':(1.15,.65),'eg':(2.35,.25)}
F6_=fac({'in':[(6.6,.2,dict(SURP,py=-.5)),(8.0,.2,SMILE),(11.1,.2,dict(FLAT,bt=-.05,mc=-.05)),(41.0,.2,dict(SURP,bt=.05,U=.24,ps=.13)),(43.0,.3,SMIRK),(46.2,.2,GRIN),(50.6,.3,SMILE),(75,.2,dict(WORRY,U=.26))],'us':[(3.4,.1,GRIN),(6.0,.2,GRIN),(8,.2,GRIN),(9.8,.2,SURP),(14.7,.2,dict(DIZZY,mw=.24)),(18.4,.3,dict(FLAT,lid=.3)),(20.6,.3,dict(SURP,mc=-.05)),(39.5,.1,dict(ARC)),(44.6,.2,dict(FLAT,lid=.5,bt=.05)),(50.9,.2,dict(SMIRK)),(76.6,.1,'!')],'au':[(18.1,.2,dict(SMILE,lid=.5)),(60.4,.12,SCARE)],'eg':[(54.8,.2,dict(SURP,lid=0)),(58.0,.3,dict(CALM,mc=.03)),(62.9,.3,dict(FLAT,lid=.5,mc=.05)),(68.2,.3,dict(SURP,U=.28,D=.25,ps=.15,py=-.1)),(71.3,.8,dict(CALM,U=.20,D=.12,ps=.16,mc=.15,mw=.28,bt=-.08))],'br':[(37,.2,dict(SURP,mc=.03)),(44.9,.3,WORRY)],'jp':[(26.5,.2,dict(FLAT,U=.22)),(31,.3,WORRY)]},((0,0.01,SURP),(1.2,.3,WORRY),(5.9,.3,None),(9.8,.2,SURP),(14.7,.1,DIZZY),(17.5,.4,None),(22.9,.12,'!'),(24.5,.4,dict(WORRY,U=.26,ps=.07)),(40.9,.4,None),(54.7,.15,SURP),(60.4,.3,WORRY),(67.6,.3,dict(SURP,U=.27)),(74.5,.12,'!'),(75.6,.3,dict(WORRY,U=.27,ps=.06)),(78.5,.1,'!')))
def scP(t,i):
    off=t>=OFF6
    z=key(t,(0,1.0),(3.5,1.06),(4.5,1.35),(5.35,1.0),(5.9,1.0),(6.3,2.0),(6.6,1.75),(7.8,1.75),(8.9,1.35),(9.75,1.0),(10.6,1.0),(11.0,1.8),(12.4,1.85),(13.2,1.3),(14.7,1.0),(15.1,1.75),(17.9,1.9),(18.1,1.5),(22.4,1.6),(22.75,1.55),(23.2,2.5),(26.3,2.7),(26.65,1.8),(30.1,1.85),(30.4,2.3),(33.9,2.45),(34.1,2.4),(35.9,2.4),(36.6,2.4),(36.95,1.5),(39.4,1.55),(39.6,1.75),(40.9,1.75),(41.3,1.8),(44.5,1.95),(44.7,1.75),(46.2,1.4),(46.5,1.15),(47.8,1.25),(48.4,1.0),(50.2,1.0),(50.6,1.3),(51.0,1.7),(52.4,1.5),(53.6,1.0),(54.6,1.3),(54.9,1.9),(57.7,2.0),(58.0,1.8),(60.4,1.85),(60.6,1.6),(62.7,1.6),(63.0,1.9),(66.0,2.1),(67.4,1.5),(68.7,1.8),(71.0,2.2),(73.0,2.3),(74.4,1.7),(75.0,1.35),(76.5,1.4),(76.7,1.7),(78.6,1.5),(79.6,1.15),(80.9,1.1))
    cx=key(t,(0,960),(4.5,1080),(5.9,960),(6.3,420),(6.6,820),(7.8,840),(8.9,1080),(9.75,960),(10.6,960),(11.0,840),(12.4,840),(13.2,1080),(14.7,960),(15.1,1120),(17.9,1140),(18.1,800),(22.4,800),(22.75,700),(23.2,440),(26.3,410),(26.65,740),(30.1,720),(30.4,1510),(33.9,1540),(34.1,440),(35.9,410),(36.05,1520),(36.6,1530),(36.95,1100),(39.6,1050),(41.3,900),(44.5,900),(44.7,1020),(46.5,1000),(47.8,1150),(48.4,960),(50.2,960),(50.6,1000),(52.4,1050),(53.6,960),(54.9,1430),(57.7,1450),(58.0,1420),(60.4,1420),(60.6,1300),(62.7,1300),(63.0,1420),(66.,1440),(67.4,1400),(68.7,1410),(73.0,1440),(74.4,1300),(75.0,940),(76.5,900),(76.7,980),(79.6,1000))
    cy=key(t,(0,540),(3.5,560),(4.5,500),(5.35,540),(5.9,540),(6.3,300),(6.6,700),(7.8,710),(8.9,500),(9.75,540),(10.6,540),(11.0,710),(12.4,720),(13.2,480),(14.7,540),(15.1,720),(22.4,720),(23.2,600),(26.3,590),(26.65,710),(30.1,710),(30.4,600),(35.9,590),(36.6,600),(36.95,710),(46.2,700),(47.8,500),(48.4,540),(50.2,540),(51.,720),(52.4,650),(53.6,540),(54.9,620),(57.7,610),(58.0,700),(66.,720),(67.4,640),(73.,630),(74.4,610),(75.,660),(78.6,680),(79.6,540))
    C=POD().view(z,cx,cy,*sh(t,OFF6,5,9));bg,rl=back(C,t,off);bg=knock(kivi6(bg,C,t),C,t)
    if rl>0 or any(a<=t<b for a,b,_ in RL): bg=run6(bg,t,i,[d for a,b,d in RL if a<=t<b][0]);return fade(vign(bg,.25+.2*off),ease((t-80.0)/.38))
    e=0.
    if t>67.7: e=.30*ease((t-67.75)/.5)+.70*ease((t-70.9)/1.6);e*=1-ease((t-73.9)/.45)
    if e>.005: bg=glow(light(bg,1),C,1,3.7,0,e)
    if t>74.3: bg=glow(bg,C,1,3.7,.9*(1-ease((t-76.4)/.3)))
    if off and t>75.8: a=ease((t-75.9)/.5);bg=eyes(bg,C,-3.1,3.9-.5*ease((t-76)/3),1.35,t,.66,1.,a*(1-max(0,1-abs(t-77.6)/.07)),.0,(.5,.4))
    vis={'eg':(0,74.05)};nm=[n for n in A6 if m6_(n,t)[1]<8.5 or t<1]
    dk=lambda n:.62 if off else (0. if e<.05 or n=='eg' else -.0);bg=ppl(bg,C,t,i,m6_,F6_,'P6',0.,81.5,nm,dk=dk,vis=vis,gz=STZ,cap=.5)
    if e>.02 and t<74.3:                                            # золотой свет ложится на Египет
        x,y,h,*_=m6_('eg',t);X,Y,m=C.P(x,y,h+.47);s,c=surf();g=cairo.RadialGradient(X+.35*m,Y,m*.05,X+.1*m,Y,m*.62);g.add_color_stop_rgba(0,1,.88,.45,.50*e);g.add_color_stop_rgba(1,1,.80,.35,0);c.set_source(g);c.arc(X,Y,m*.6,0,7);c.fill();bg=lay(bg,s)
    return fade(vign(bg,.28+.25*off),max(1-ease((t-.02)/.2),0))
def frame(i): t=i/30;return hudx(scP(t,i),t,DEAD6)
NF=int(TEND6*30)
if __name__=='__main__': main('6',frame,NF)
