# et5.py — ЭТАЖ 5, кухня бабушки (85,6 с). python3.12 et5.py s лист.jpg t… | r от до [шаг сдвиг] → f5/
from akt import *
from teni import babushka
_LS5={114:1.3,115:4.4,116:8.0,117:11.2,118:12.8,119:14.7,120:18.5,121:21.0,122:25.6,123:30.8,124:33.5,125:36.0,126:37.8,127:41.0,128:43.6,129:46.9,130:53.5,131:57.0,132:62.0,133:63.5,134:67.3,135:70.1,136:75.2,137:78.7,138:81.3}
rep(_LS5);TEND5=85.6;A5=['us','br','jp','it','in','au','eg'];DEAD5=dict(DEAD,de=-1,it=77.6)
KUH=lambda:CamY((0,-5.6,1.75),(0,10,1.95),1226.7)
S1_,D1_,S2_,N1_5,H1_,W1_,OFF5=14.3,40.7,46.65,56.8,63.35,66.95,76.75  # стол; дверь; снова стол; поворот; половник; вылетели; темно
AN.update(pa=(450,350,900/5.02),po=(300,560,300.),st=(960,0,266.7))
AN['pa']=(450,560,618.);AN['po']=(300,700,285.)
def plate(bg,C,x,y,z,k,fill,an=0.):                                 # тарелка: fill 0 пустая … 1 гора
    X,Y,m=C.P(x,y,z);f='pas0' if fill>.66 else 'pas1' if fill>.2 else 'pas2';sy=1. if fill<.2 else .80+.25*(fill if fill>.66 else fill*2);return prop(bg,f,X,Y,m,k,an,0,1.,sy)
def nonna(bg,C,t,i,x,y,k=1.,h=0.,stir=1.,sway=1.):                  # бабушка со спины; stir=0 — ложка замерла
    X,Y,m=C.P(x,y,0);return babushka(light(bg,1).copy(),i,X,Y-h*m,1.05*k*m,sway,stir)
# ---------- А. вошли на запах
Ga5={'it':(-.55,-.35),'us':(1.05,-.45),'br':(2.05,.35),'jp':(-1.55,.85),'in':(-2.15,-.05),'eg':(1.75,1.35),'au':(3.05,-.10)}
_f5={n:(x*.6-3.8 if x<0 else x*.6+3.6,y-2.4) for n,(x,y) in Ga5.items()}
Ma5=act(_f5,{n:[(.02+.06*k,1.1,x,y,3,.34)] for k,(n,(x,y)) in enumerate(Ga5.items())},jp=(('it',1.35,2.0),('it',2.5,2.6),('все',7.15,1.2),('us',8.1,1.2),('все',11.25,2.4),('us',12.85,1.2)),yw={'us':[(8.0,.1),(10.9,None)]},shk=(('все',11.2,12.6),),X_={q:v[0] for q,v in Ga5.items()})
def Ma5_(n,t):
    x,y,h,s,ro,yw=Ma5(n,t)
    if 3.2<t<13.9 and n!='us': yw=yw*.4+.25*(-1 if x>0 else 1)
    return x,y,h,s,ro,yw
Fa5=fac({'it':[(.6,.2,dict(SURP,py=-.4)),(1.3,.2,dict(LAUGH,cl=0,U=.28,D=.24,ps=.14)),(4.3,.3,dict(CALM,mc=.10,mw=.25,py=-.7))],'us':[(4.5,.3,dict(FLAT,lid=.3)),(8.0,.2,dict(WORRY,U=.23)),(11.2,.1,dict(WIDE)),(12.7,.2,dict(SURP,U=.26,ps=.06,mc=.02))]},((.0,.01,SURP),(3.3,.3,dict(SURP,py=-.8)),(7.3,.3,dict(WORRY,py=-.6)),(11.2,.1,'!'),(12.9,.3,dict(SURP,ps=.07))))
def scK1(t,i):
    q=[sh(t,11.25,20,6),sh(t,7.1,8,8)];z=key(t,(0,1.05),(1.0,1.1),(1.3,1.65),(3.3,1.7),(3.7,1.0),(7.6,1.12),(8.0,1.6),(10.9,1.65),(11.15,1.35),(12.5,1.45),(12.75,1.8),(14.3,1.9));cx=key(t,(0,960),(1.,960),(1.3,820),(3.3,830),(3.7,960),(7.6,960),(8.,1190),(10.9,1190),(11.15,960),(12.5,960),(12.75,1190),(14.3,1190));cy=key(t,(0,560),(1.,580),(1.3,740),(3.3,740),(3.7,520),(7.6,500),(8.0,740),(10.9,740),(11.15,480),(12.5,460),(12.75,740))
    C=KUH().view(z,cx,cy,q[0][0]+q[1][0],q[0][1]+q[1][1]);bg=C.bg(im_('kuhnya_A.jpg'));bg=kivi5(bg,C,t)
    hh=.05*abs(math.sin(t*2.2))+(.16*abs(math.sin(t*13)) if 11.2<t<12.4 else 0);bg=nonna(bg,C,t,i,0.,3.3,1.55,hh,3.5 if 11.2<t<12.4 or 7<t<7.4 else 1.);bg=ppl(bg,C,t,i,Ma5_,Fa5,'K5',0.,14.5,A5)
    return fade(vign(bg,.25),1-ease((t-.02)/.2))
def kivi5(bg,C,t):                                                  # спрятанная птичка: на верхней полке между банками
    X,Y=C.T(1398,322) if 0 else C.T(1268,398);k=.105*C.z;h=8*abs(math.sin(t*9)) if t%6<.7 else 0;return paste(bg,OD['kivi'],np.array([[k,0,X-k*172],[0,k,Y-h*C.z*.4-k*250]]))
# ---------- Б. за столом
Gt={'it':(-.10,.05,.50),'us':(1.15,.05,.50),'br':(2.35,.05,.50),'jp':(-1.35,.05,.50),'in':(-2.55,.05,.50),'eg':(3.55,.10,.50),'au':(-3.70,.10,.50)}
FT=lambda t:key(t,(14,0.),(18,.12),(24,.45),(31,.8),(38,1.),(56,1.25))   # насколько раздулись
EAT={n:.9+.13*k for k,n in enumerate(A5)}
def refill(n,t):                                                    # заполнение тарелки и падение новой порции
    p=2.6+.25*ALL.index(n)%1.1;u=((t-14.3)/p+ALL.index(n)*.37)%1.
    if n=='jp' and 30.6<t<36.1: return 0.,0
    if t>50.9: return .9,0
    return (max(0,1-u*1.35)),(1-u)*0+(u>.86)*(u-.86)/.14
Mt=act(Gt,{},jp=(('in',14.8,1.3),('br',18.6,1.4),('jp',30.9,.7),('it',33.55,2.4),('it',37.9,1.9),('it',39.2,2.1),('us',47,1.4),('us',49.2,1.7),('it',53.6,.6)),yw={'br':[(18.4,.0),(20.8,None)],'it':[(33.4,-.45),(35.8,.0),(37.6,.05),(53.3,.45),(56,.4)],'us':[(46.8,-.05),(53.0,-.4)],'jp':[(30.7,.0),(33.5,.35),(35.9,None)]},shk=(('все',36.0,40.5),('it',52.2,57),('us',51.9,57)))
def Mt_(n,t):
    x,y,h,s,ro,yw=Mt(n,t);f=FT(t);k=ALL.index(n);x*=1+.06*f;s+=.10*f;c=cur(t)
    if not(c and WHO[c]==n) and 14.3<t<35.9 and refill(n,t)[0]>.05: s+=.045*math.sin(t*15+k);h+=.03*abs(math.sin(t*7.5+k));yw*=.35
    return x,y,h,s,ro,yw
EATF=lambda n,t:dict(CALM,mo=.0,mc=.02+.05*math.sin(t*15+ALL.index(n)),mw=.19+.04*math.sin(t*15+ALL.index(n)),lid=.25,py=.35)
_Ft=fac({'in':[(14.6,.2,dict(LAUGH,cl=.05))],'br':[(18.3,.2,dict(SURP,py=.6))],'au':[(20.9,.2,dict(GRIN,cl=.2))],'eg':[(25.5,.3,dict(SMILE,lid=.7,mc=.09))],'jp':[(30.6,.3,dict(CALM,U=.12,D=.0,mc=.07)),(33.6,.15,dict(SURP,U=.26,ps=.07)),(36,.2,dict(WIDE))],'it':[(33.3,.12,SCARE),(35.9,.15,dict(WIDE,py=-.3)),(37.6,.15,dict(ARC)),(52.0,.15,dict(SURP,U=.29,D=.27,ps=.045,mw=.12)),(53.3,.3,dict(WORRY,U=.28,D=.25,ps=.05,bt=-.26,mc=-.12))],'us':[(46.6,.0,dict(DIZZY,bt=-.2,mc=-.10)),(48.8,.2,dict(WORRY,bt=-.24,U=.24,mc=-.10)),(50.9,.2,dict(FLAT,bt=.12,by=-.28,cl=.10)),(52.05,.12,dict(SURP,ps=.06)),(53.4,.3,dict(WORRY,U=.26,ps=.06,mc=-.08))]},((14.3,0,dict(CALM,mc=.05)),(33.5,.15,SURP),(36.0,.15,dict(WORRY,U=.26,ps=.06)),(46.6,0,dict(DIZZY,mc=-.05)),(51.95,.1,'!'),(52.6,.3,dict(SURP,U=.28,ps=.05,mc=-.04))))
def Ft(n,t):
    g=_Ft(n,t);c=cur(t)
    if 14.3<t<35.6 and not(c and WHO[c]==n) and refill(n,t)[0]>.05 and not(n=='jp' and t>30.6): g=mix(g,EATF(n,t),.85)
    return g
def spag(bg,C,x,y,z,t,L=.85,br=0.):                                 # пучок сухих спагетти; br — сломан
    s,c=surf();X,Y,m=C.P(x,y,z);rn=random.Random(3);c.set_line_cap(1)
    for sd in((-1,1) if br>0 else (0,)):
        c.save();c.translate(X+sd*.10*m*min(1,br*2),Y+(.25*br*br*m if br else 0));c.rotate(sd*.55*min(1,br*2.2))
        for q in range(26):
            o=(q-12.5)*.0085*m+rn.uniform(-1,1);a=-L*m/2 if sd<=0 else 0;b=L*m/2 if sd>=0 else 0;b_=.02*m*rn.uniform(-1,1)
            c.move_to(a+(b_ if sd else 0),o);c.line_to(b+(b_ if sd else 0),o+rn.uniform(-1,1));c.set_line_width(max(2.2,.013*m));c.set_source_rgb(.97-.10*(q%3==0),.80-.10*(q%3==0),.40);c.stroke()
        c.restore()
    if 0<br<1:
        for q in range(26): a=rn.random()*6.28;v=rn.uniform(.5,2.)*m;u=br*.6;c.save();c.translate(X+math.cos(a)*v*u,Y+math.sin(a)*v*u+2.2*m*u*u);c.rotate(a+u*9);c.rectangle(-.05*m,-.006*m,.10*m,.012*m);c.restore();c.set_source_rgba(.97,.82,.42,1-br*.5);c.fill()
    return lay(bg,s)
CR=51.95                                                            # хруст
def scT5(t,i):
    q=[sh(t,33.6,7,7),sh(t,CR,14,4)];z=key(t,(14.3,1.0),(14.6,1.9),(18.0,2.0),(18.45,1.95),(20.8,2.0),(21.0,1.85),(25.3,1.95),(25.6,1.85),(30.4,1.95),(30.75,1.7),(33.2,1.95),(33.45,1.65),(35.7,1.7),(35.95,1.0),(37.5,1.06),(37.75,1.55),(40.7,1.35),(46.65,1.35),(48.8,1.7),(51.4,2.1),(51.9,2.35),(53.1,2.4),(53.45,1.9),(56.8,2.3))
    cx=key(t,(14.3,960),(14.6,330),(18.,340),(18.45,1540),(20.8,1530),(21.0,20),(25.3,20),(25.6,1900),(30.4,1890),(30.75,630),(33.2,640),(33.45,800),(35.7,800),(35.95,960),(37.5,960),(37.75,900),(40.7,930),(46.65,1200),(51.4,1240),(53.1,1245),(53.45,985),(56.8,960));cy=key(t,(14.3,560),(14.6,700),(35.7,700),(35.95,520),(37.5,500),(37.75,700),(40.7,660),(46.65,680),(51.4,730),(53.1,740),(53.45,690),(56.8,690))
    C=KUH().view(z,cx,cy,q[0][0]+q[1][0],q[0][1]+q[1][1]);w=1-.45*ease((t-35.9)/.15)*(t<37.5)-.30*ease((t-CR-.1)/.3)*(t>CR);bg=light(C.bg(im_('kuhnya_A.jpg')),w)
    stop=35.95<t<37.55 or t>CR;bg=nonna(bg,C,t,i,0.,3.6,1.45,0 if stop else .06*abs(math.sin(t*2.6)),0. if stop else 1.,0. if stop else 1.)
    bg=ppl(bg,C,t,i,Mt_,Ft,'T5',14.3,43.,A5,rk=lambda n:1+.17*FT(t) if n!='it' or t<33 else 1+.13*FT(t),cap=.35,dk=.12*(stop))
    X,Y,m=C.P(0,-1.68,.655);X0,_,_m=C.P(0,-1.05,0);im=spr('stol',1.);k=1920/im.shape[1]*C.z;a,b=C.T(0,0);bg=paste(bg,im,np.array([[k,0,a],[0,k,b]]),dark=.15*stop)
    for n in A5:                                                    # тарелки и летящие добавки
        x=Mt_(n,t)[0];f,u=refill(n,t);kk=.74 if t<36 else .92 if t<46 else .70;f=.4 if t>46 or(cur(t) and WHO[cur(t)]==n and f>.5 and t<36) else f;big=1.+.35*(FT(t))*(t<46);bg=plate(bg,C,x,-1.02,.655,kk*(big if t>37 else 1),f)
        if u>0 and t<36: X,Y,m=C.P(x,-1.02,.70+2.6*(1-u)**1.0);bg=prop(bg,'pas0',X,Y,m,kk*.9,(1-u)*2.2*(1 if x>0 else -1),0,1,1,.15)
        if 37.7<t<40.7:                                             # «ещё, Нонна!» — град порций
            for j in range(3):
                v=((t-37.7)*1.5+j*.33+ALL.index(n)*.13)%1.
                if t-37.7>v/1.5: X,Y,m=C.P(x+.2*math.sin(j*3),-1.02-.1*j,.75+.18*j+3.2*(1-v));bg=prop(bg,'pas0',X,Y,m,.85,(1-v)*3,0,1,1,.15)
    if 50.6<t<56.8:
        x,y,h,*_=Mt_('us',t);e=ease((t-50.6)/.3);br=cl((t-CR)/.9) if t>=CR else 0;z0=.26+h+.10*e
        if br<1: bg=spag(bg,C,x-.02,-.62,z0+(.02*math.sin(t*60) if 51.2<t<CR else 0),t,.95,br)
    if CR<=t<CR+.10: bg=fade(bg,.5,255)
    return fade(vign(bg,.25+.25*(stop)),1-ease((t-14.3)/.08) if t<15 else 0)
# ---------- В. дверь стала меньше
Gv={'us':(-1.6,.2),'jp':(-1.75,1.6),'br':(3.0,1.2),'in':(-3.2,.9),'it':(2.6,-.3),'eg':(4.2,.9),'au':(-4.2,-.1)}
Mv=act(Gv,{'us':[(40.75,.55,.58,3.62,2,.3)],'jp':[(42.9,.5,-1.05,2.9,2,.25)]},jp=(('us',41.6,1.0),('us',42.4,1.0),('jp',43.7,.9),('us',45.2,1.6)),yw={'us':[(41.2,.0),(43.5,-.45)],'jp':[(43.4,.05),(45,.2)]})
def Mv_(n,t):
    x,y,h,s,ro,yw=Mv(n,t);s+=.10
    if n=='us' and t>41.2: a=t-41.2;ro+=.07*math.sin(a*11)*(1 if a<4.6 else 0);s+=.10*math.sin(a*11)*(a<4.6)
    if n=='us' and t>45.9: u=(t-45.9);y-=3.*u;h+=max(0,3.*u-5*u*u)
    return x,y,h,s,ro,yw
Fv=fac({'us':[(40.7,0,GRIN),(41.15,.1,dict(ARC)),(43.4,.2,dict(FLAT,bt=-.1,mc=-.05)),(45.2,.2,dict(WORRY,U=.26))],'jp':[(42.8,0,dict(FLAT,lid=.35,mc=-.03))]},((40.7,0,dict(DIZZY,mc=-.04)),))
def scV(t,i):
    z=key(t,(40.7,1.2),(41.2,1.75),(43.3,1.85),(43.6,1.8),(46.65,1.9));cx=key(t,(40.7,960),(41.2,1010),(43.3,1010),(43.6,930),(46.65,930));cy=key(t,(40.7,600),(41.2,660),(46.65,665));C=KUH().view(z,cx,cy,*sh(t,41.28,10,8));bg=C.bg(im_('kuhnya_D.jpg'));bg=ppl(bg,C,t,i,Mv_,Fv,'V5',40.6,6.4,['us','jp','br','in','au'],rk=1.24,cap=.3)
    if 41.25<t<45.9:                                                # крошки штукатурки от косяка
        s,c=surf();X,Y=C.T(1010,560)
        for q in range(10): u=(t*1.8+q*.1)%1;c.set_source_rgba(.92,.85,.70,.8*(1-u));c.arc(X+(-1)**q*(60+16*(q%4))*C.z,Y+(20+190*u*u)*C.z,(2+2*(q%3))*C.z,0,7);c.fill()
        bg=lay(bg,s)
    return vign(bg,.25)
# ---------- Г. она поворачивается
def scN5(t,i):                                                      # Нонна во весь кадр со спины; кто в ужасе — внизу
    z=key(t,(56.8,1.5),(61.8,2.15),(62.0,1.2),(63.35,1.3));cx=960;cy=key(t,(56.8,520),(61.8,430),(62.0,600),(63.35,590));u=[sh(t,a,12,7) for a in(57.05,58.5,60.0)];C=KUH().view(z,cx,cy,sum(a[0] for a in u),sum(a[1] for a in u));bg=light(C.bg(im_('kuhnya_A.jpg')),.42-.08*math.sin(t*9))
    X,Y=C.T(960,560);s,c=surf();g=cairo.RadialGradient(X,Y,60*z,X,Y,760*z);g.add_color_stop_rgba(0,1,.45,.10,.62+.10*math.sin(t*11));g.add_color_stop_rgba(1,1,.2,.0,0);c.set_source(g);c.paint();bg=lay(bg,s)
    rise=.10*sum(math.exp(-max(0,t-a)*5)*(t>a) for a in(57.05,58.5,60.0));tr=ease((t-61.0)/2.2)
    x=.0+.10*math.sin(t*38)*(t>62.2)*.3;bg=nonna(bg,C,t,i,x,2.6,1.75+.12*tr,rise,2.*(t>62.2),1.+5*tr)
    if t>=62.0:
        M=lambda n,t:(lambda w:(w[0]*.85,-.9,w[2]*0+.02,w[3],w[4],w[5]))(Mt_(n,t));bg=ppl(bg,C,t,i,M,lambda n,t:dict((SCARE,WIDE,ARC)[ALL.index(n)%3],py=-.6) if n!='us' else dict(SURP,U=.29,D=.27,ps=.05,py=-.6,mc=-.06),'N5',61.9,1.8,['us','br','jp','it','in'],rk=1.2,cap=.3,dk=.25)
    return vign(bg,.6)
# ---------- Д. половник
HIT={n:63.75+.42*k for k,n in enumerate(['us','au','br','in','jp','eg'])}
def m_h(n,t):
    x,y,h,s,ro,yw=Mt_(n,t);x*=.78;y=-.2;h=0;a=t-63.35;ro+=.05*math.sin(a*40)
    if n=='it': return x-.1,.5,h+.12*abs(math.sin(a*9)),s,ro,0.
    u=t-HIT[n]
    if u>0: d=1 if x>=0 else -1;x+=d*2.0*u;y-=5.2*u*1.0;h+=4.6*u-3.5*u*u;ro+=u*14*d;s+=.4*math.exp(-u*9)
    return x,y,h,s,ro,yw
def scH5(t,i):
    q=[sh(t,a+.02,16,9) for a in HIT.values()];z=key(t,(63.35,1.15),(66.95,1.0));C=KUH().view(z,960,key(t,(63.35,600),(66.95,560)),sum(a[0] for a in q),sum(a[1] for a in q));bg=light(C.bg(im_('kuhnya_A.jpg')),.8);X,Y=C.T(960,560);s,c=surf();g=cairo.RadialGradient(X,Y,60,X,Y,900);g.add_color_stop_rgba(0,1,.45,.10,.35);g.add_color_stop_rgba(1,1,.2,.0,0);c.set_source(g);c.paint();bg=lay(bg,s)
    k=(t-63.75)/.42;ph=k-math.floor(k);sw=math.sin(ph*math.pi*2);bg=nonna(bg,C,t,i,.0,1.6,1.5,.18*abs(math.sin(t*7.5)),4.,2.)
    L=sorted(A5,key=lambda n:-m_h(n,t)[1]);bg=ppl(bg,C,t,i,m_h,lambda n,t:(SCARE,WIDE,ARC)[ALL.index(n)%3],'H5',63.3,4.,[n for n in A5 if m_h(n,t)[1]>-4.6],rk=1.22,cap=.4)
    n=min(HIT,key=lambda n:abs(t-HIT[n]-.02));u=t-HIT[n];x,_,h,*_=m_h(n,min(t,HIT[n]));X,Y,m=C.P(x,-.55,.55);d=1 if x>=0 else -1;an=d*(-1.25+2.1*ease((u+.17)/.24));bg=prop(bg,'polov',X-d*.25*m*0,Y-0*m,m,1.55,math.pi+an*.9+(0 if d>0 else 0),0,1,1,mid=0) if 0 else _lad(bg,C,x,u,d)
    if 0<=u<.12:
        s,c=surf()
        for q in range(12): a=q*.5236;c.move_to(X+math.cos(a)*m*.35,Y+math.sin(a)*m*.35);c.line_to(X+math.cos(a)*m*(.9+.2*(q%2)),Y+math.sin(a)*m*(.9+.2*(q%2)));c.set_line_width(9);c.set_source_rgba(1,.95,.6,.9);c.stroke()
        bg=lay(bg,s)
    return fade(vign(bg,.35),max(.6*(1-ease((t-63.35)/.12)),ease((t-66.86)/.08)),255 if t<64 else 0)
def _lad(bg,C,x,u,d):                                               # огромный половник прилетает сверху по дуге: чаша попадает в точку x
    X,Y,m=C.P(x,-.6,.62);a=d*key(u,(-.25,-1.5),(-.02,-.15),(.06,.25),(.20,1.0));R=2.75*m;px,py=X+.0*m,Y-R;cx_,cy_=px+math.sin(a)*R*-1*-1*0+math.sin(a)*R,py+math.cos(a)*R;f=spr('polov');k=m*1.6/393.;c,s=math.cos(-a),math.sin(-a);B=np.array([[c*k,-s*k],[s*k,c*k]]);return paste(bg,f,np.c_[B,np.array([cx_,cy_])-B@[300,842]])
# ---------- Е. за порогом; Италия осталась
Gw={'us':(1.35,6.3),'br':(.15,5.6),'au':(.75,5.1),'in':(.25,7.6),'jp':(1.25,7.7),'eg':(.8,8.8),'it':(-1.55,2.2)}
Mw=act(Gw,{'it':[(74.95,.5,-1.75,2.0,1,.15)],'us':[(78.7,.5,.80,5.0,1,.2)],'au':[(78.6,.5,.10,6.4,1,.15)]},jp=(('au',67.4,1.5),('au',68.6,1.6),('it',70.2,1.6),('it',72.0,1.4),('it',73.6,1.6),('br',75.3,1.9),('us',81.4,1.2),('us',83.6,2.6),('br',83.7,2.)),yw={'it':[(70.0,-.35),(72.0,-.55),(73.6,-.2),(75.6,.45),(76.8,.2)],'br':[(74.9,-.45)],'us':[(77,-.4),(83.5,-.2)]},shk=(('br',76.8,84),('us',76.8,81)))
def Mw_(n,t):
    x,y,h,s,ro,yw=Mw(n,t);k=ALL.index(n)
    if n!='it': u=cl((t-66.95-.09*(k%6))/.55);y=y-6.0*(1-u);h+=1.2*math.sin(math.pi*u)+.55*(1-u);ro+=(1-u)*7;s+=.25*math.exp(-max(0,t-67.5-.09*(k%6))*7)*math.cos((t-67.5)*20)*(u>=1)
    if t>83.9 and n!='it': a=ease((t-83.95-.05*(k%5))/.8);x+=(3.9-x)*a;h+=.3*abs(math.sin(t*13+k))*(0<a<1);yw+=.5*a
    return x,y,h,s,ro,yw
Fw=fac({'au':[(67.2,.2,dict(LAUGH,cl=.05))],'it':[(66.95,0,dict(WORRY,U=.26,bt=-.25,mc=-.12)),(75.4,.2,SURP),(76.85,.15,dict(SURP,U=.28,D=.25,ps=.06,mc=-.04))],'br':[(74.8,.15,SCARE)],'us':[(77.0,.2,dict(WORRY,U=.26,ps=.07)),(79.6,.3,dict(CALM,U=.23,ps=.15,mc=.07)),(82.8,.15,ARC)]},((66.9,0,DIZZY),(68.3,.3,SMILE),(76.8,.15,dict(WORRY,U=.26,ps=.07)),(83.6,.1,'!')))
def scW5(t,i):
    off=t>=OFF5;z=key(t,(66.95,1.0),(67.25,1.75),(69.9,1.85),(70.1,1.6),(73.0,1.85),(74.9,1.9),(75.15,2.4),(76.6,2.4),(76.75,1.35),(78.5,1.25),(81.0,2.3),(83.5,2.6),(83.8,1.5),(85.6,1.05));cx=key(t,(66.95,960),(67.25,1030),(69.9,1030),(70.1,760),(74.9,760),(75.15,1010),(76.6,1010),(76.75,900),(81.,1010),(83.5,1020),(85.6,960));cy=key(t,(66.95,560),(67.25,660),(69.9,660),(70.1,690),(74.9,690),(75.15,640),(76.6,640),(76.75,600),(81.,650),(83.5,650),(85.6,540))
    C=KUH().view(z,cx,cy,*sh(t,OFF5,6,9));bg=C.bg(im_('kuhnya_DT.jpg' if off else 'kuhnya_D.jpg'));IN=[n for n in A5 if n!='it'];q=bg.copy();q=ppl(q,C,t,i,Mw_,Fw,'W5',66.9,19.,[n for n in IN if Mw_(n,t)[1]>4.2],cap=.5)
    a,b=C.T(DOOR5[0],DOOR5[1]);d,e=C.T(DOOR5[2],DOOR5[3]);a,b,d,e=[int(v) for v in(max(0,a),max(0,b),min(1920,d),min(1080,e))];bg=bg.copy()
    if d>a and e>b: bg[b:e,a:d]=q[b:e,a:d]
    bg=ppl(bg,C,t,i,Mw_,Fw,'W5',66.9,19.,[n for n in IN if Mw_(n,t)[1]<=4.2],cap=.5)
    if off and t<77.75: f=ease((t-76.95)/.45);bg=eyes(bg,C,-2.05,3.2,1.0+.45*f,t,.62,1.,ease((t-77.0)/.2)*(1-ease((t-77.6)/.1)),0,(.3,.5))
    if t<77.62: bg=ppl(bg,C,t,i,Mw_,Fw,'W5',66.9,19.,['it'],dk=.78 if off else 0.,rk=1.12,cap=.4)
    if 77.3<t<78.3: f=ease((t-77.3)/.3)*(1-ease((t-77.9)/.35));bg=eyes(bg,C,-1.75,1.9,.70,t,.50*(.4+.6*f),1.,0,0,al=f)
    return fade(vign(bg,.25+.3*off),ease((t-85.35)/.2))
DOOR5=(0,0,0,0)
def _door5():                                                       # проём двери на кадре главной камеры
    C=KUH();X0,Y0,_=C.P(.6-.725,4.0,1.62);X1,Y1,_=C.P(.6+.725,4.0,0);return X0,Y0,X1,Y1
DOOR5=_door5()
SC5=((0,scK1),(S1_,scT5),(D1_,scV),(S2_,scT5),(N1_5,scN5),(H1_,scH5),(W1_,scW5))
def frame(i): t=i/30;return hudx([g for a,g in SC5 if t>=a-1e-6][-1](t,i),t,DEAD5)
NF=int(TEND5*30)
if __name__=='__main__': main('5',frame,NF)
