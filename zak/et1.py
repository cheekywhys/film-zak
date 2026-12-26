# et1.py — ЭТАЖ 1, магазин «$0» (82 с). python3.12 et1.py s лист.jpg t… | r от до [шаг сдвиг] → f1/
import et0 as E0
from et0 import *
_LS={23:2.2,24:6.1,25:7.6,26:14.7,27:18.1,28:21.9,29:24.6,30:29.1,31:30.7,32:33.6,33:35.2,34:37.2,35:41.5,36:43.8,37:49.7,38:53.9,39:59.5,40:63.0,41:66.9,42:68.3,43:70.5,44:75.7}
def rep(LS_):                                                       # подменить реплики движка на реплики этого этажа
    for d in(E0.LS,E0.ENV,E0.DUR_,E0.WHO): d.clear()
    E0.LS.update(LS_)
    for n_ in LS_: E0.WHO[n_],E0.ENV[n_],E0.DUR_[n_]=voice(n_)
rep(_LS)
TEND1=82.;TS2,TS3,TS4=40.6,51.9,75.0                                # гаснет свет; Россия уходит; снимок
SHOP=lambda:Cam((0,-4.6,1.55),(0,14,2.15),1173.3)
def spr(f,g=1.12):                                                  # предмет: премультиплицированная картинка, чуть сочнее
    k_='sp/'+f
    if k_ not in F._I:
        a=cv2.imread(Z+k_+'.png',-1);h=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.35,0,255);h[...,2]=255*(h[...,2]/255)**1.18;rgb=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB).astype(np.float32)/255;al=a[...,3:].astype(np.float32)/255;F._I[k_]=np.dstack([rgb*al,al])
    return F._I[k_]
AN={'to':(400,522,672.),'ut':(350,556,631.),'ko':(545,752,484.),'dv':(500,870,246.7)}    # точка на полу и точек в метре
def prop(bg,f,X,Y,m,k=1.,an=0.,dark=0.,sx=1.,sy=1.,mid=0.):         # mid — крутить вокруг середины, а не низа
    ax,ay,pm=AN[f[:2]];q=m*k/pm;c,s=math.cos(an),math.sin(an);B=np.array([[c*q*sx,-s*q*sy],[s*q*sx,c*q*sy]]);ay-=mid*pm;return paste(bg,spr(f),np.c_[B,np.array([X,Y])-B@[ax,ay]],dark=dark)
# ---------- кто где стоит
P1={'us':(-.62,-.30),'br':(.92,-.25),'de':(2.02,.0),'it':(2.95,.75),'in':(-2.62,.15),'jp':(.25,.95),'eg':(1.88,1.2),'gb':(-3.05,1.15),'ru':(-4.1,1.3),'au':(3.05,.0)}
P2=dict(P1,us=(-.55,-.15),it=(2.35,-.05),au=(3.05,.65),ru=(.45,-.35),gb=(-1.45,-.30),br=(1.35,.35),de=(-2.35,-.10),jp=(-.75,1.0),eg=(1.95,1.15))
CART=(-1.62,.45)
TH1=[10.35+.31*k for k in range(11)]+[17.55]                        # когда летит каждый тостер
SLOT=[(-.40,.55),(.16,.55),(-.13,.55),(.44,.55),(-.50,.80),(.12,.80),(-.20,.80),(.46,.80),(-.32,1.07),(.32,1.07),(0,1.09),(.02,1.44)]
KIND=('to_r','to_m','to_y','to_s')
TDU,TBK=29.62,33.0                                                  # утка сверху; тостеры улетают обратно
TOFF=38.75                                                          # утку поставили — дверь прыгает
def doorY(t):                                                       # где дверь: чем больше взяли, тем дальше
    y=5.2
    for a in TH1: y+=(2.0 if a<17 else 5.)*ease((t-a-.42)/.22)
    y+=18*ease((t-TDU-.45)/.35)
    y+=(8.-y)*ease((t-TBK-.3)/1.6)*(t>TBK)
    if t>TOFF: u=cl((t-TOFF-.1)/.42);y+=(2.55-y)*u*u
    return y
def door(bg,C,t,op=0,dark=0.):
    y=doorY(t);x=1.35*cl((9-y)/6.4)*(t>TOFF);sq=.0
    if t>TOFF+.5: u=t-TOFF-.52;sq=.16*math.exp(-u*7)*math.cos(u*22)
    for a in TH1+[TDU]:
        u=t-a-.64
        if 0<u<.5 and t<TBK: sq=.06*math.exp(-u*9)*math.cos(u*30)
    X,Y,m=C.P(x,y,0);hop=0 if t<TOFF else .5*math.sin(math.pi*cl((t-TOFF-.1)/.42))*m
    s,c=surf();g=cairo.RadialGradient(X,Y-hop-2.75*m,m*.2,X,Y-hop-2.75*m,m*1.3);k=(.10+.28*(dark>.1));g.add_color_stop_rgba(0,.2,1,.45,k);g.add_color_stop_rgba(1,.1,1,.4,0);c.set_source(g);c.arc(X,Y-hop-2.75*m,m*1.3,0,7);c.fill()
    c.save();c.translate(X,Y);c.scale(1,.16);g=cairo.RadialGradient(0,0,m*.2,0,0,m*1.15);g.add_color_stop_rgba(0,0,0,0,.5);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*1.15,0,7);c.fill();c.restore();bg=lay(bg,s)
    bg=prop(bg,'dver1' if op else 'dver0',X,Y-hop,m,1.,0,dark,1+sq*.6,1-sq)
    if op:                                                          # из двери бьёт свет
        s,c=surf();c.set_operator(cairo.OPERATOR_OVER);g=cairo.RadialGradient(X,Y-1.2*m,m*.3,X,Y-1.2*m,m*3.2);g.add_color_stop_rgba(0,1,.94,.74,.50*op);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.arc(X,Y-1.2*m,m*3.2,0,7);c.fill();bg=lay(bg,s)
    return bg
def cart(bg,C,t,dark=0.):                                           # тележка с горой тостеров
    X,Y,m=C.P(*CART,0);wob=0.
    for a in TH1+[TDU]:
        u=t-a-.40
        if 0<u<.6: wob+=.055*math.exp(-u*7)*math.sin(u*26)
    s,c=surf();c.translate(X,Y-.04*m);c.scale(1,.17);g=cairo.RadialGradient(0,0,m*.2,0,0,m*1.05);g.add_color_stop_rgba(0,0,0,0,.55);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*1.05,0,7);c.fill();bg=lay(bg,s);top=[]
    for i,a in enumerate(TH1):
        u=(t-a)/.42
        if u<=0: continue
        sx,sz=SLOT[i];px=X+(sx+wob*sz*1.6)*m;pz=Y-sz*m;b=t-TBK-.09*(11-i)
        ang=((i*37)%7-3)*.045+wob*2
        if b>0:                                                     # летят обратно на полку
            w=cl(b/.62);Q=C.P(-2.7+.2*(i%3),1.95,.9);px=px+(Q[0]-px)*w;pz=pz+(Q[1]-pz)*w-1.7*m*math.sin(math.pi*w);ang+=w*7
            if w>=1: continue
            top.append((KIND[i%4],px,pz,ang));continue
        if u<1:                                                     # летит из рук США
            x0,y0,h0=usx(a),-.30,1.15;q=C.P(x0,y0,h0);px=q[0]+(px-q[0])*u;pz=q[1]+(pz-q[1])*u-1.35*m*math.sin(math.pi*u);ang+=(1-u)*(5 if i%2 else -5);top.append((KIND[i%4],px,pz,ang));continue
        bg=prop(bg,KIND[i%4],px,pz,m,.70,ang,dark)
    if TDU<t<36.7:
        u=cl((t-TDU)/.45);px=X+(.02+wob*2.6)*m;pz=Y-(1.86 if t<TBK+.4 else 1.86-1.28*ease((t-TBK-.4)/1.0))*m
        if u<1: q=C.P(-.6,-.3,1.2);px=q[0]+(px-q[0])*u;pz=q[1]+(pz-q[1])*u-1.0*m*math.sin(math.pi*u)
        bg=prop(bg,'utka',px,pz,m,.74,wob*2+(1-u)*6,dark,mid=0)
    bg=prop(bg,'korz',X,Y,m,1.,wob*.5,dark)
    for f,px,pz,ang in top: bg=prop(bg,f,px,pz,m,.70,ang,dark,mid=.25)
    return bg
def usx(t):                                                         # США мечется между полкой и тележкой
    x=P1['us'][0]
    if 10.0<t<14.2: w=ease((t-10.0)/.3)*(1-ease((t-13.95)/.25));x+=w*(.55*math.sin((t-10.35)*2*math.pi/.62)*.55-.05)
    return x
def kivi(bg,C,t,dark=0.):                                           # спрятанная птичка: на балке правой полки
    a=(t%9.)-6.5;h=10*abs(math.sin(a*8)) if 0<a<.8 else 0;X,Y=C.T(1828,143-h);k=.17*C.z;im=OD['kivi'];sd=-1 if (t//4.5)%2 else 1;return paste(bg,im,np.array([[k*sd,0,X-k*sd*172],[0,k,Y-k*250]]),dark=dark)
def hud1(bg,t,out=62.0):                                            # лампочка России гаснет
    a=t-out;bg=hud(bg,99)
    if a>0:
        off=1. if a>.45 else float(math.sin(a*70)>0)
        X,Y=74+78,66
        if off: s,c=surf();c.set_source_rgba(.03,.03,.05,.86);c.arc(X,Y,34,0,7);c.fill();c.rectangle(X-10,Y-47,20,16);c.fill();c.set_source_rgba(.8,.8,.85,.75);c.set_line_width(3);c.move_to(X-12,Y-14);c.line_to(X-2,Y-2);c.line_to(X-9,Y+6);c.line_to(X+6,Y+18);c.stroke();bg=lay(bg,s)
    return bg
# ---------- А. магазин: восторг, гора тостеров, утка
def m1(n,t):
    x,y=P1[n];ro,s=idle(n,t);yw=look(n,t,{k:v[0] for k,v in P1.items()});h=0.;k=ALL.index(n)
    q=ease((t-.75-.09*(k%5))/1.0);sd=-1 if x<0 else 1;x+=sd*(1-q)*3.6;h+=.33*abs(math.sin(q*math.pi*3))*(q<1);ro-=sd*.3*(1-q)*(q>0)          # вбежали
    if 1.7<t<2.6 and n!='us': yw+=.5*math.sin(t*5+PH[n])
    if n=='us':
        x=x-P1[n][0]+usx(t);h+=jmp(t,2.25,2.2)+jmp(t,3.5,3.0)+jmp(t,8.9,2.4)+jmp(t,TDU-.08,2.3);s+=sqj(t,2.25,2.2)+sqj(t,3.5,3.)+sqj(t,8.9,2.4)+sqj(t,TDU-.08,2.3)
        if 10.1<t<14.1: h+=.30*abs(math.sin((t-10.35)*math.pi/.31));ro+=.22*math.cos((t-10.35)*2*math.pi/.62);yw=-.55
        if 17.45<t<18.: h+=jmp(t,17.42,2.3);yw=-.5
        g_=ease((t-36.6)/.3)*(1-ease((t-39.0)/.4));ro+=.03*math.sin(t*21)*g_;yw=yw*(1-g_)
    if n in('in','ru','gb') and t>9.9: a=ease((t-9.9-.08*(k%3))/.4);x-=.0*a;y+=.0
    if n in('br','de','it') and 9.8<t<14.2: yw=-.55
    if n=='de': h+=jmp(t,14.7,1.2);s+=sqj(t,14.7,1.2)
    if n=='in' and 21.7<t<24.4: yw=.65 if t<23.4 else yw;h+=jmp(t,21.95,1.3)
    if n=='eg': f=ease((t-30.35)/.35)*(1-ease((t-39.4)/.4));x+=(.42-x)*f;y+=(-.20-y)*f;h+=.55*math.sin(math.pi*cl((t-30.35)/.35))+jmp(t,31.5,1.2)+.35*math.sin(math.pi*cl((t-39.4)/.4));s+=.2*math.exp(-max(0,t-30.7)*9)*(t>30.7)
    if n=='br': f=ease((t-30.3)/.3);x+=.62*f;y+=.10*f
    if n=='de': f=ease((t-30.3)/.3);x+=.50*f;y+=.45*f
    if t>TOFF+.5: a=t-TOFF-.52-.03*(k%4);h+=jmp(t,TOFF+.52+.03*(k%4),1.7);s+=sqj(t,TOFF+.52+.03*(k%4),1.7);yw=yw*.3+(.5 if x<1.3 else -.5)*ease(a/.2)
    return x,y,h,s,ro,yw
def f1(n,t):
    g=BASE[n];k=ALL.index(n)
    g=fseq(t,(0,0,WORRY if n!='ru' else FLAT),(1.7+.05*k,.25,SURP if n not in('ru','eg') else dict(FLAT,lid=.6)),(4.5+.1*k,.4,BASE[n]))
    if n=='us': g=fseq(t,(0,0,WORRY),(1.55,.2,dict(SURP,U=.27,D=.25,ps=.12)),(2.2,.12,dict(GRIN,U=.26,D=.23,ps=.14,cl=.30)),(6.1,.3,dict(BASE['us'],mc=.10)),(7.5,.2,dict(GRIN,cl=.28)),(14.4,.3,dict(CALM,mc=.10,mw=.28)),(17.4,.15,GRIN),(21.6,.3,dict(CALM,mc=.08,mw=.26,lid=.5)),(28.9,.2,dict(SM,px=0)),(30.9,.2,dict(WORRY,U=.24)),(35.4,.4,dict(WORRY,U=.25,D=.23,ps=.14,bt=-.24,mc=-.12)),(39.3,.12,SURP))
    if n=='br': g=fseq(t,(0,0,g),(6.0,.2,dict(FLAT,bt=.06,mc=.02,lid=.4)),(10,.4,SMILE),(14.6,.3,SMILE))
    if n in('de','gb','in') and t>11: g=dict(SURP,mw=.14,mc=-.03) if t<14.4 else g
    if n=='de': g=fseq(t,(0,0,g),(14.6,.2,dict(FLAT,bt=.12,by=-.27,mc=-.05)),(21.6,.4,dict(FLAT,lid=.7,mc=-.04)))
    if n=='in' and t>21.6: g=dict(WORRY,mc=-.05)
    if n in('jp','au','it','gb') and t>22: g=mix(g,dict(WORRY,mc=-.05),ease((t-24.5)/.5))
    if n=='eg' and t>30.2: g=dict(FLAT,bt=.17,by=-.25,lid=.4,mc=-.08,mw=.22)
    if n=='br' and t>34.9: g=dict(FLAT,bt=-.12,lid=.6,mc=-.05)
    if t>TOFF+.45 and n!='us': g=mix(g,SURP,ease((t-TOFF-.5)/.12))
    return g
def tears(bg,X,Y,r,t,k):                                            # слёзы США
    s,c=surf()
    for sd in(-1,1):
        for q in range(4):
            u=(t*.8+q*.25+(.12 if sd>0 else 0))%1;x=X+sd*r*(.26+.16*u);y=Y-r*1.02+r*.95*u*u+r*.02;a=k*math.sin(math.pi*min(1,u*1.05));w=r*(.055+.03*u);c.move_to(x,y-w*1.9);c.curve_to(x+w*1.3,y-w*.2,x+w,y+w,x,y+w);c.curve_to(x-w,y+w,x-w*1.3,y-w*.2,x,y-w*1.9);c.set_source_rgba(.42,.76,1,.9*a);c.fill_preserve();c.set_source_rgba(.10,.35,.75,.7*a);c.set_line_width(2);c.stroke();c.arc(x-w*.3,y+w*.2,w*.28,0,7);c.set_source_rgba(1,1,1,.9*a);c.fill()
    return lay(bg,s)
def body(bg,C,n,t,i,M,F_,key_,T0,T,cap=.6,dark=0.):
    x,y,h,s,ro,yw=M(n,t);X,Y,m=C.P(x,y,0);r=RB[n];f=lambda v,n=n,r=r:(lambda w:(w[0]/r,w[2]/r,w[4],w[5]))(M(n,v+T0));S=st(key_,n,f,T,cap=cap)(t-T0);g=F_(n,t);px=g.get('px',0) or cl(yw*1.1,-.8,.8)
    return ball(bg,n,dict(g,yaw=yw,px=px),i,X,Y,r*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S,dark=dark),(X,Y-(h+bob(n,t)*.4)*m,r*m)
def scS(t,i):
    z=key(t,(0,1.0),(1.9,1.02),(2.2,1.62),(5.8,1.72),(6.0,1.40),(7.4,1.44),(7.6,1.50),(10.0,1.42),(10.3,1.06),(14.2,1.10),(14.6,1.40),(17.4,1.45),(17.7,1.42),(21.4,1.56),(21.8,1.40),(24.3,1.40),(24.7,1.52),(26.6,1.55),(27.0,1.12),(28.8,1.12),(29.0,1.45),(29.5,1.45),(29.8,1.0),(30.3,1.0),(30.6,1.42),(33.0,1.46),(33.2,1.12),(34.9,1.25),(35.2,1.45),(36.5,1.45),(36.9,1.75),(38.6,1.95),(38.85,1.05),(40.6,1.08))
    cx=key(t,(0,960),(1.9,960),(2.2,790),(5.8,770),(6.0,1090),(7.4,1090),(7.6,860),(10,830),(10.3,860),(14.2,880),(14.6,1160),(17.4,1180),(17.7,700),(21.4,670),(21.8,640),(24.3,690),(24.7,960),(26.6,960),(27.,960),(28.8,960),(29,780),(29.5,780),(29.8,900),(30.3,960),(30.6,1010),(33,1010),(33.2,820),(34.9,820),(35.2,1160),(36.5,1160),(36.9,760),(38.6,750),(38.85,960),(40.6,960))
    cy=key(t,(0,540),(1.9,540),(2.2,760),(5.8,760),(6,760),(10,740),(10.3,560),(14.2,560),(14.6,720),(17.4,720),(21.4,700),(21.8,680),(24.3,680),(24.7,650),(26.6,640),(27.,540),(28.8,540),(29.,680),(29.5,680),(29.8,520),(30.3,540),(30.6,740),(33,750),(33.2,600),(34.9,700),(35.2,740),(36.5,740),(36.9,790),(38.6,800),(38.85,560),(40.6,560))
    a=[sh(t,TOFF+.52,20,8)]+[sh(t,q+.44,4 if q<17 else 7,9) for q in TH1]+[sh(t,TDU+.8,9,7)];C=SHOP().view(z,cx,cy,sum(q[0] for q in a),sum(q[1] for q in a));bg=C.bg(im_('magazin.jpg'));bg=kivi(bg,C,t)
    bg=door(bg,C,t) if doorY(t)>2. else bg;L_=sorted(ALL,key=lambda q:-m1(q,t)[1]);dn=0
    for n in L_:
        if not dn and m1(n,t)[1]<CART[1]: bg=cart(bg,C,t);dn=1
        bg,B=body(bg,C,n,t,i,m1,f1,'M1',0.,41.2)
        if n=='us' and t>36.3: bg=tears(bg,*B[:2],B[2],t,ease((t-36.4)/.4)*(1-ease((t-39.3)/.3)))
    if 36.55<t: # утка: в руках, потом на полу
        X,Y,m=C.P(m1('us',t)[0],-.30,0);u=ease((t-38.35)/.45);dx=-.40*u;b=.03*math.sin(t*3);X2,Y2,m2=C.P(P1['us'][0]+dx,-.55,0);y_=Y+.02*m+(Y2-Y-.02*m)*u;x_=X+(X2-X)*u
        bg=prop(bg,'utka',x_,y_-.05*m*math.sin(math.pi*u),m,.66,b,0)
        if u<.5: k_=m/280*.40;bg=hands(bg,x_,y_-.15*m,.17*m,k_)
    on=0 if t<.35 else (1 if t>.95 else float(math.sin((t-.35)*60)>-.2)*(.5+.5*(t>.7)));return hud1(fade(vign(bg,.28),1-on),t)
# ---------- Б. лампы гаснут, все жмутся, Россия вызывается
D1,D2,D3=40.95,42.95,58.35
def m2(n,t):
    x0,y0=P1[n];x1,y1=P2[n];k=ALL.index(n);u=ease((t-D1-.25-.07*(k%5))/.7);x=x0+(x1-x0)*u;y=y0+(y1-y0)*u;ro,s=idle(n,t);h=.28*abs(math.sin(u*math.pi*2))*(u<1);yw=look(n,t,{q:v[0] for q,v in P2.items()});tr=ease((t-D2)/.4)
    if n!='ru': ro+=.010*math.sin(t*46+PH[n]*5)*tr
    for q in(D1+.05,D2+.05): h+=jmp(t,q+.03*(k%4),1.2);s+=sqj(t,q+.03*(k%4),1.2)
    if n=='it': h+=jmp(t,41.45,1.8);s+=sqj(t,41.45,1.8)
    if n=='ru':
        w=ease((t-43.55)/.4);x+=0*w;y-=.22*w;h+=.35*math.sin(math.pi*cl((t-43.55)/.4));ro+=.05*math.sin(t*2.2)*w
        a=cl((t-TS3-.1)/1.75);x+=(-.20-x)*a;y+=(4.1-y)*a;h+=.30*abs(math.sin(a*math.pi*5))*(0<a<1);yw=yw if a<=0 else .75;b=cl((t-57.3)/.8);y+=.5*b
    if n=='gb': h+=jmp(t,49.75,1.4);s+=sqj(t,49.75,1.4);x-=.25*ease((t-51.9)/.4)
    if t>TS3+.4 and n!='ru': yw=yw*.5+cl((-.3-x)*.35,-.6,.6)
    if t>TS3-.1 and n in('us','br','jp'): w=ease((t-TS3+.1)/.45);x+={'us':1.32,'br':.60,'jp':-.22}[n]*w;y+={'us':-.2,'br':0,'jp':.0}[n]*w;h+=.35*math.sin(math.pi*cl((t-TS3+.1)/.45))*(n=='us')
    if n=='in': f=ease((t-59.15)/.35);x+=(-1.05-x)*f;y+=(.05-y)*f;h+=.35*math.sin(math.pi*cl((t-59.15)/.35))
    if n=='gb' and t>59: x-=.55*ease((t-59.1)/.35)
    if n=='de': f=ease((t-66.55)/.3);x+=(-.10-x)*f;y+=(-.42-y)*f;h+=.4*math.sin(math.pi*cl((t-66.55)/.3))
    if n=='it': h+=jmp(t,68.3,1.7)+jmp(t,69.2,1.5);s+=sqj(t,68.3,1.7)+sqj(t,69.2,1.5)
    if t>70.3:                                                      # пятятся и бегут в дверь
        o={'us':0,'it':.35,'br':.55,'gb':.95,'in':.8,'de':1.15,'au':1.3,'eg':1.5,'jp':1.72}.get(n,0);y-=.12*ease((t-70.3)/.5)*(t<71.6+o)
        if n=='us': h+=sum(jmp(t,q,1.5) for q in(70.5,70.98,71.45))
        r_=cl((t-71.75-o)/.95);x+=(1.35-x)*ease(r_);y+=(2.50-y)*(cl((r_-.45)/.55) if n in('gb','in','de') else r_);h+=.32*abs(math.sin(r_*math.pi*3))*(r_<1);yw=yw*(1-min(1,r_*4))+cl((1.35-x)*.6,-.7,.7)*min(1,r_*4)
    return x,y,h,s,ro,yw
def f2(n,t):
    k=ALL.index(n);g=fseq(t,(0,0,SURP),(D1+.1+.04*(k%4),.15,dict(WORRY,U=.25)),(D2+.1,.2,(WORRY,dict(WORRY,U=.26,ps=.07),dict(SURP,bt=-.14,mc=-.06))[k%3]))
    if n=='ru': g=fseq(t,(0,0,SURP),(41.3,.3,FLAT),(43.5,.3,dict(FLAT,bt=.10,by=-.28,mc=.02)))
    if n=='gb': g=fseq(t,(0,0,g),(49.4,.2,dict(SURP,U=.27,D=.25)))
    if t>D3 and n!='ru': g=mix(g,(SCARE,WIDE,ARC)[k%3],ease((t-D3-.05)/.12)*(1-ease((t-59.2)/.4)*.999)) if t<59.6 else dict(WORRY,U=.26,D=.23,ps=.07,mc=-.08)
    if t>66.5 and n!='ru': g=dict(WORRY,U=.27,D=.24,ps=.06,mc=-.11)
    if t>71.6: g=(SCARE,WIDE,ARC)[k%3]
    return g
def scT(t,i):
    fk=lambda q:1. if t<q else (0. if t>q+.42 else float(math.sin((t-q)*72)>.2));I='magazin.jpg' if fk(D1)>.5 else('magazin_t1.jpg' if fk(D2)>.5 else('magazin_t2.jpg' if fk(D3)>.5 else 'magazin_t3.jpg'))
    a=[sh(t,D1,5,8),sh(t,D2,7,8),sh(t,D3,14,6),sh(t,74.45,14,8)]
    z=key(t,(40.6,1.08),(41.3,1.08),(41.5,1.42),(42.8,1.45),(43.1,1.12),(43.5,1.14),(43.8,1.55),(49.2,1.75),(49.6,1.5),(51.8,1.5),(52.1,1.10),(53.4,1.15),(53.9,2.1),(57.1,2.35),(57.4,1.9),(58.4,1.95),(58.8,1.15),(59.2,1.15),(59.5,1.45),(61.4,1.50),(61.9,1.08),(62.8,1.10),(66.3,1.75),(66.6,1.45),(68.0,1.45),(68.3,1.48),(70.2,1.48),(70.45,1.35),(71.7,1.30),(72.2,1.12),(75,1.18))
    cx=key(t,(40.6,960),(41.3,960),(41.5,1420),(42.8,1420),(43.1,960),(43.5,960),(43.8,1070),(49.2,1080),(49.6,620),(51.8,620),(52.1,960),(53.4,930),(53.9,900),(58.4,910),(58.8,960),(59.2,960),(59.5,700),(61.4,700),(61.9,960),(62.8,960),(66.3,900),(66.6,930),(68.0,930),(68.3,1400),(70.2,1400),(70.45,860),(71.7,860),(72.2,1040),(75,1080))
    cy=key(t,(40.6,560),(41.3,560),(41.5,720),(42.8,720),(43.1,560),(43.5,560),(43.8,780),(49.2,770),(49.6,760),(51.8,760),(52.1,560),(53.4,560),(53.9,640),(57.1,640),(57.4,590),(58.4,580),(58.8,580),(59.2,600),(59.5,730),(61.4,730),(61.9,560),(62.8,560),(66.3,540),(66.6,760),(68,760),(68.3,720),(70.2,720),(70.45,740),(71.7,720),(72.2,600),(75,600))
    C=SHOP().view(z,cx,cy,sum(q[0] for q in a),sum(q[1] for q in a));bg=C.bg(im_(I));dk=0 if t<D1+.4 else(.05 if t<D2+.4 else(.16 if t<D3+.4 else .24));bg=kivi(bg,C,t,min(.7,dk*3.5)) if t<D3 else bg
    # Тень в проходе
    ey=ease((t-56.95)/.35)*(1-ease((t-58.15)/.12))*(1-max(0,1-abs(t-57.55)/.07));gr=ease((t-57.75)/.2)*(1-ease((t-58.12)/.14))
    if 56.9<t<58.75: s,c=surf();X,Y,m=C.P(-.35,11.0,2.75);shadow(c,X,Y,m,t,.35*ease((t-57.9)/.2),ey,gr,(0,.5),body=1.);bg=lay(bg,s,ease((t-56.9)/.12)*(1-ease((t-58.3)/.42)))
    if 62.9<t:                                                 # голос России из темноты: два маленьких глаза на её высоте
        e=ease((t-63.0)/.3)*(1-max(0,1-abs(t-64.55)/.08))*(1-max(0,1-abs(t-67.9)/.08));d=key(t,(63,17),(66.4,15.5),(70,13.),(72.2,9.),(74.5,5.2));s,c=surf();X,Y,m=C.P(-.35,d,1.0 if t<69.9 else 1.0+1.6*ease((t-69.9)/1.2));shadow(c,X,Y,m*(.42+.55*ease((t-69.9)/1.2)),t,0,e,ease((t-65.6)/.6),(0,0),body=1. if t>69.5 else 0);bg=lay(bg,s)
    sh0=0;L_=sorted(ALL,key=lambda q:-m2(q,t)[1]);op=ease((t-71.62)/.15) if t<74.45 else 0;dn=0;dc=0
    for n in L_:
        x,y=m2(n,t)[:2]
        if y<2.55 and not dn: bg=door(bg,C,t,op,dk);dn=1
        if y<CART[1] and not dc: bg=cart(bg,C,t,dk);dc=1
        if y>=2.42 and t>71 and n!='ru': continue
        d2=dk+(.30*cl((y-1)/6.)+.25*ease((t-57.8)/.4) if n=='ru' else 0);bg=bg if n=='ru' and t>58.24 else body(bg,C,n,t,i,m2,f2,'M2',TS2-.1,34.8,dark=min(.75,d2))[0]
        if n=='ru' and 57.95<t<58.9:                                     # тьма закрывает Россию
            s,c=surf();X,Y,m=C.P(x,y,.5);q=ease((t-57.95)/.3)*(1-ease((t-58.4)/.45));g=cairo.RadialGradient(X,Y,m*.2,X,Y,m*1.9);g.add_color_stop_rgba(0,.01,.01,.015,q);g.add_color_stop_rgba(.6,.01,.01,.015,q);g.add_color_stop_rgba(1,.01,.01,.015,0);c.set_source(g);c.arc(X,Y,m*1.9,0,7);c.fill();bg=lay(bg,s)
    if not dn: bg=door(bg,C,t,op,dk)
    if not dc: bg=cart(bg,C,t,dk)
    X,Y,m=C.P(P1['us'][0]-.40,-.55,0);bg=prop(bg,'utka',X,Y,m,.66,.04*math.sin(t*2.3) if t>72 else 0,dk)
    return hud1(fade(vign(bg,.35+.35*(t>D2)),ease((t-74.5)/.2)),t)
# ---------- В. на снимке Россия улыбается
_P2=[None,None]
def fRU(v): return dict(GRIN,U=.27,D=.25,ps=.050,mw=.44,mc=.19,cl=.20,cu=.0,te=.13,to=0,by=-.36,bt=.10,py=0,px=-.75) if v==0 else dict(GRIN,U=.29,D=.27,ps=.045,mw=.50,mc=.22,cl=.30,cu=.0,te=.15,to=0,by=-.36,bt=.16,py=0,px=0)
def grp(C,v):                                                       # тот же луг, но у России чужая улыбка
    o=E0.fB;ls,wd,dd=dict(E0.LS),dict(E0.WHO),dict(E0.DUR_);[q.clear() for q in(E0.LS,E0.WHO,E0.DUR_)];E0.LS[7]=20.2;E0.WHO[7]='nar';E0.DUR_[7]=0.;E0.fB=lambda n,t:fRU(v) if n=='ru' else o(n,t);b=E0.group(22.40,672,C);E0.fB=o;[(q.clear(),q.update(a)) for q,a in((E0.LS,ls),(E0.WHO,wd),(E0.DUR_,dd))];return b
grd=lambda b:np.clip(b.astype(np.float32)*np.array([1.05,1.0,.90])+8,0,255).astype(np.uint8)
def snimok2(v=0):
    if _P2[v] is None:
        f=FC+f'snimok2{v}.png'
        if not os.path.exists(f):
            b=grp(HC().view(1.13,985,620),v)[60:1050];w=1500;b=grd(cv2.resize(b,(w,int(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA));p=np.full((b.shape[0]+190,w+90,3),(250,247,236),np.uint8);p[45:45+b.shape[0],45:45+w]=b;cv2.imwrite(f+f'.{os.getpid()}.png',p[...,::-1]);os.replace(f+f'.{os.getpid()}.png',f)
        p=cv2.imread(f)[...,::-1].astype(np.float32)/255;_P2[v]=np.dstack([p,np.ones(p.shape[:2],np.float32)])
    return _P2[v]
def scU(t,i):
    u=t-TS4;C=SHOP().view(1.5,960,560);b=cv2.GaussianBlur(cv2.resize(C.bg(im_('ochered.jpg')),(480,270)),(0,0),7);bg=light(cv2.resize(b,(W,H)),.60)
    if t<78.05:                                                     # Япония держит снимок сбоку и говорит
        p=snimok2();k=1+.05*u;ro=.03*math.sin(t*1.8);r=300*k;X,Y=640,900+10*math.sin(t*1.9);g=fseq(t,(0,0,dict(CALM,mw=.14)),(76.6,.4,dict(WORRY,mw=.14,U=.24,mc=-.05)))
        bg=ball(bg,'jp',dict(g,yaw=.32,px=.85 if t<77.0 else (.0 if t<77.55 else .85),py=.25),i,X,Y,r,0,bob('jp',t)*.3,ro,UPS(0,t*2,.05),shade=0);w=800*k;X2,y_=1390,590+8*math.sin(t*1.9);bg=stick(bg,p,X2,y_,w,.05+.03*math.sin(t*1.5));bg=hands(bg,X2,y_+30,w*.5,1.0*k);return hud1(fade(vign(bg,.55),1-ease(u/.25)),99)
    v=t-78.05;va=int(v>2.35);p=snimok2(va);z=key(v,(0,1.),(.45,1.03),(1.75,4.2),(3.9,4.7));w=1330*z;k=w/p.shape[1];C2=HC().view(1.13,985,620);gx,gy=C2.P(-2.88,2.6,.62)[:2];gx=45+gx*1500/1920;gy=45+(gy-60)*1500/1920;fo=ease((v-.35)/1.3);cx=960-(gx-p.shape[1]/2)*k*fo;cy=540-(gy-p.shape[0]/2)*k*fo+20*fo
    bg=stick(bg,p,cx,cy,w,.0);q=.78125;X0=((p.shape[1]/2+(960-cx)/k-45)/q-960)/1.13+985;Y0=((p.shape[0]/2+(540-cy)/k-45)/q+60-540)/1.13+620;Zm=1.13*q*k
    if Zm>1.6 and 960/Zm<=X0<=1920-960/Zm and 540/Zm<=Y0<=1080-540/Zm:  # вблизи — рисуем заново, чтобы было чётко
        b=grd(grp(HC().view(Zm,X0,Y0),va));L=int(max(0,cx-w/2+45*k));Tp=int(max(0,cy-p.shape[0]*k/2+45*k));R=int(min(W,cx+w/2-45*k));Bt=int(min(H,cy-p.shape[0]*k/2+(45+p.shape[0]-190)*k));bg[Tp:Bt,L:R]=b[Tp:Bt,L:R]
    bg=hands(bg,cx,cy+60*z,w*.5+2+(z-1)*300,1.25*min(z,1.4));d=ease((v-1.2)/.8)
    if d>0: s,c=surf();g=cairo.RadialGradient(960,500,250,960,500,760);g.add_color_stop_rgba(0,0,0,.02,0);g.add_color_stop_rgba(1,0,0,.02,.86*d);c.set_source(g);c.paint();bg=lay(bg,s)
    fl=.75*max(0,1-abs(v-2.35)/.09)+.35*max(0,1-abs(v-2.15)/.05);return hud1(fade(vign(bg,.4),max(fl,ease((t-81.7)/.25))),99)
SC1=((0,scS),(TS2,scT),(TS4,scU))
def frame(i): t=i/30;return [g for a,g in SC1 if t>=a-1e-6][-1](t,i)
NF=int(TEND1*30)
if __name__=='__main__':
    import time
    if sys.argv[1]=='s':
        T0=time.time();R_=[cv2.resize(frame(int(round(float(x)*30))),(960,540),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T0)/len(R_),2),'новых лиц',STAT_[0]);k=2 if len(R_)<=8 else 3
        while len(R_)%k: R_.append(np.zeros_like(R_[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R_[q:q+k]) for q in range(0,len(R_),k)])[...,::-1],[1,88])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);st_,of=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1,0);os.makedirs(Z+'f1',exist_ok=True)
        for i in range(a+of,min(b,NF),st_):
            f=f'{Z}f1/{i:05d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',frame(i)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
