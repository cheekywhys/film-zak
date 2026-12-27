# et4.py — ЭТАЖ 4, контора справок (80,6 с). python3.12 et4.py s лист.jpg t… | r от до [шаг сдвиг] → f4/
from akt import *
_LS4={93:1.6,94:7.0,95:9.2,96:15.3,97:17.7,98:19.8,99:22.9,100:27.0,101:31.0,102:33.7,103:39.4,104:40.6,105:47.7,106:51.1,107:56.1,108:59.1,109:61.5,110:62.6,111:69.2,112:73.2,113:77.7}
rep(_LS4);TEND4=80.6;A4=A3;DEAD4=dict(DEAD,de=71.6)
KON=lambda:CamY((0,-5.0,1.7),(0,12,2.35),1226.7);TAB=lambda:CamY((0,3.2,2.0),(0,12,2.4),1226.7)
B1_,O2_,D4_,OFF4=9.05,33.35,54.5,67.65                               # к окошкам; снова зал; дверь; щёлк
_PP=None
def sheet(c,x,y,w,a,sk=.0,sh=1.,ln=1):                              # лист бумаги
    c.save();c.translate(x,y);c.rotate(a);c.transform(cairo.Matrix(1,sk,0,sh,0,0));h=w*1.4;c.rectangle(-w/2,-h/2,w,h);c.set_source_rgb(.95,.935,.89);c.fill_preserve();c.set_source_rgba(.35,.33,.30,.55);c.set_line_width(max(1,w*.014));c.stroke()
    if ln and w>26:
        c.set_source_rgba(.25,.27,.35,.55);c.set_line_width(max(1,w*.022));[(c.move_to(-w*.36,-h*.24+q*h*.095),c.line_to(w*(.36-.18*(q%3==2)),-h*.24+q*h*.095)) for q in range(6)];c.stroke();c.rectangle(-w*.2,-h*.42,w*.4,h*.07);c.set_source_rgba(.15,.15,.2,.7);c.fill();c.arc(w*.2,h*.36,w*.10,0,7);c.set_source_rgba(.85,.15,.12,.7);c.set_line_width(max(1,w*.03));c.stroke()
    c.restore()
def paperfall(bg,t,n=60,t0=0.,k=1.,seed=3,spd=1.,big=1.):            # листы кружат в воздухе по всему кадру
    s,c=surf();rn=random.Random(seed)
    for j in range(n):
        x,ph,v,w,a,q=rn.random(),rn.random(),.18+.30*rn.random(),(26+70*rn.random()**2)*big,rn.random()*6,rn.random()
        if q>k: continue
        u=(ph+(t-t0)*v*spd)%1.;X=x*2100-90+80*math.sin(t*1.7+j);Y=-140+u*1360;sheet(c,X,Y,w,a+math.sin(t*2.1+j)*.8,.3*math.sin(t*3+j),.35+.6*abs(math.sin(t*2.6+j)))
    return lay(bg,s)
def drawer(c,X,Y,w,a):                                              # вылетевший ящик
    c.save();c.translate(X,Y);c.rotate(a);h=w*.56
    c.move_to(-w/2,-h/2);c.line_to(-w*.36,-h*.82);c.line_to(w*.60,-h*.82);c.line_to(w/2,-h/2);c.close_path();c.set_source_rgb(.88,.86,.80);c.fill();c.move_to(w/2,-h/2);c.line_to(w*.60,-h*.82);c.line_to(w*.60,h*.18);c.line_to(w/2,h/2);c.close_path();c.set_source_rgb(.20,.27,.23);c.fill()
    c.rectangle(-w/2,-h/2,w,h);g=cairo.LinearGradient(0,-h/2,0,h/2);g.add_color_stop_rgb(0,.47,.56,.49);g.add_color_stop_rgb(1,.34,.42,.37);c.set_source(g);c.fill_preserve();c.set_source_rgb(.13,.17,.14);c.set_line_width(max(1.5,w*.018));c.stroke();c.rectangle(-w*.17,-h*.28,w*.34,h*.26);c.set_source_rgb(.90,.88,.80);c.fill();c.rectangle(-w*.14,h*.12,w*.28,h*.10);c.set_source_rgb(.80,.62,.28);c.fill();c.restore()
def wave4(bg,C,t,yf,hh,seed=1,k=1.):                                # бумажная волна: передний край на глубине yf, высота hh
    X0,Yb,m=C.P(0,yf,0);_,Yt,_m=C.P(0,yf+.8,hh);s,c=surf();N_=60;P=[]
    for j in range(N_+1): u=j/N_;P.append((-60+2040*u,Yt+(.16*math.sin(u*9+t*5)+.11*math.sin(u*23-t*8+1)+.07*math.sin(u*47+t*11))*hh*_m*.55))
    B_=lambda u:Yb+m*.10*math.sin(u*17+t*4)+m*.06*math.sin(u*41-t*6);c.move_to(-60,B_(0));[c.line_to(*p) for p in P];[c.line_to(-60+2040*(1-j/N_),B_(1-j/N_)) for j in range(N_+1)];c.close_path();g=cairo.LinearGradient(0,Yt-hh*_m*.2,0,max(Yb,Yt+10));g.add_color_stop_rgb(0,.93,.91,.86);g.add_color_stop_rgb(1,.60,.57,.51);c.set_source(g);c.fill();rn=random.Random(seed);n=int(330*k);H_=max(60,min(1150,Yb+30)-Yt)
    for j in range(n):
        x,v,a,w=rn.random(),rn.random(),rn.random()*6.3,(.30+.22*rn.random())*m;vv=(v+t*(.35+.4*rn.random()))%1.;X=-80+2080*x+20*math.sin(t*3+j);u=x*N_;top=P[int(min(N_,max(0,u)))][1];Y=top+vv**1.2*H_
        sheet(c,X,Y,min(w,190),a+t*(rn.random()-.5)*5,.3*math.sin(j+t*4),.45+.5*abs(math.sin(j*1.7+t*3)),w>34)
    for j in range(7): x=(j*.171+.06)%1;X=x*1920;drawer(c,X,P[int(x*N_)][1]+20+30*math.sin(t*6+j),min(.95*m,260)*(.8+.3*(j%2)),.5*math.sin(t*4+j*2))
    return lay(bg,s)
def kivi4(bg,C,t):                                                  # спрятанная птичка: на часах
    X,Y=C.T(730,341);k=.115*C.z;h=9*abs(math.sin(t*9)) if t%7<.7 else 0;sd=-1 if (t//3.7)%2 else 1;return paste(bg,OD['kivi'],np.array([[k*sd,0,X-k*sd*172],[0,k,Y-h*C.z*.4-k*250]]))
# ---------- А. вошли; Германия в раю
Ga={'de':(-.10,-.35),'us':(1.55,-.20),'br':(2.75,.55),'jp':(.95,1.35),'eg':(-2.65,.75),'in':(-1.55,.20),'it':(-.95,1.55),'au':(2.05,1.75)}
_mv={n:[(.0+.07*k,1.25,x,y,3,.34)] for k,(n,(x,y)) in enumerate(Ga.items())};_S0={n:(x*1.35,y-4.0) for n,(x,y) in Ga.items()}
Ma=act(_S0,_mv,jp=(('de',1.75,1.9),('de',4.6,2.3),('us',7.1,1.4)),yw={'de':[(1.4,-.35),(2.9,.35),(4.4,0.),(7.0,.1)]},X_={q:v[0] for q,v in Ga.items()})
FAa=fac({'de':[(0,0,SURP),(1.5,.2,dict(SURP,U=.29,D=.26,ps=.13,mw=.16)),(3.9,.4,dict(CALM,U=.22,D=.20,ps=.15,bt=-.16,by=-.42,mc=.13,mw=.28))],'us':[(3,.3,dict(FLAT,lid=.4)),(7.0,.2,dict(FLAT,bt=.05))],'br':[(2.2,.3,SMILE)],'it':[(2.4,.4,dict(WORRY,mc=-.05))]},((0,0,SURP),(2.2,.4,None)))
def scO1(t,i):
    z=key(t,(0,1.0),(1.4,1.05),(1.75,1.55),(4.4,1.85),(6.5,1.95),(6.95,1.4),(9.05,1.45));cx=key(t,(0,960),(1.4,960),(1.75,930),(6.5,930),(6.95,1130),(9.05,1140));cy=key(t,(0,540),(1.4,570),(1.75,740),(6.5,770),(6.95,730));C=KON().view(z,cx,cy);bg=kivi4(C.bg(im_('kontora_A.jpg')),C,t);bg=ppl(bg,C,t,i,Ma,FAa,'K4',0.,9.2,A4)
    if 4.2<t<6.9:                                                   # сердечки порядка: штампы «OK» вокруг счастливой Германии
        s,c=surf();x,y,h,*_=Ma('de',t);X,Y,m=C.P(x,y,h+.6)
        for q in range(6): u=((t-4.2)*.55+q/6)%1;a=q*1.05;sheet(c,X+math.cos(a+t*.8)*m*(.75+.25*u),Y-m*.1+math.sin(a+t*.8)*m*.62,m*.17,math.sin(t*2+q)*.4,0,1.) if t>4.2+q*.12 else 0
        bg=lay(bg,s)
    return fade(vign(bg,.25),1-ease((t-.02)/.22))
# ---------- Б. окошко А, окошко Б
Gb={'de':(-3.15,9.75),'in':(.20,8.6),'br':(5.2,9.2),'us':(-1.6,8.2),'jp':(-5.6,8.9),'it':(5.8,8.9),'eg':(-6.4,9.4),'au':(6.6,9.6)}
Mb=act(Gb,{'de':[(11.9,1.35,3.05,9.75,4,.36)],'br':[(19.2,.55,1.95,9.25,2,.3)],'jp':[(26.2,.7,-.85,9.35,2,.3)],'it':[(29.9,.7,.75,9.3,2,.3)],'in':[(26.0,.6,3.6,8.3,2,.3)],'us':[(26.1,.6,-3.0,8.0,2,.3)]},jp=(('de',9.3,1.3),('de',13.6,1.5),('in',15.35,1.2),('br',19.9,1.1),('de',23.0,2.1),('de',24.7,2.3),('it',31.1,1.9)),shk=(('de',17.2,27),),yw={'de':[(9.1,.1),(13.4,-.1),(17.4,.0),(22.8,-.3),(24.6,0.)],'jp':[(26.9,.25),(30.6,None)],'us':[(9,-.3),(12.2,.4)]})
FBb=fac({'de':[(9.1,.0,dict(SMILE,mc=.10)),(13.2,.3,SMILE),(15.2,.2,dict(SURP,py=.2)),(17.2,.25,dict(FLAT,U=.22,D=.20,ps=.07,mc=-.05)),(19.5,.4,dict(CALM,mc=.10,mw=.28,U=.22,D=.18,ps=.06,bt=-.10)),(22.9,.1,dict(ARC,bt=.12)),(24.6,.2,dict(GRIN,U=.28,D=.24,ps=.055,bt=.05))],'in':[(15.2,.2,dict(WORRY,mc=-.02))],'br':[(19.4,.2,dict(WORRY,U=.23,mc=-.05))],'us':[(9,0,dict(FLAT,lid=.3)),(17.5,.2,dict(FLAT,lid=.7,mc=-.08))],'jp':[(26,.1,dict(CALM,py=-.8,mc=-.02))],'it':[(30,.2,dict(WORRY,U=.26,bt=-.24,mc=-.12))]})
def scT(t,i):
    z=key(t,(9.05,1.42),(11.8,1.46),(13.2,1.42),(15.1,1.46),(15.3,1.5),(17.3,1.55),(17.6,2.3),(19.4,2.6),(19.7,1.95),(22.8,2.0),(23.0,2.3),(26.4,2.5),(26.75,1.45),(28.6,1.52),(30.7,1.6),(31.0,1.8),(33.3,1.95));cx=key(t,(9.05,480),(11.8,500),(13.2,1360),(15.1,1360),(15.3,1130),(17.3,1140),(17.6,1420),(19.4,1430),(19.7,1335),(22.8,1340),(23.0,1430),(26.4,1430),(26.75,900),(28.6,910),(30.7,910),(31.0,1010),(33.3,1020));cy=key(t,(9.05,700),(15.1,700),(17.6,860),(19.4,870),(19.7,820),(22.8,820),(23.,850),(26.4,870),(26.75,690),(28.6,680),(30.7,690),(31.0,830),(33.3,840))
    C=TAB().view(z,cx,cy,*(sh(t,24.75,8,6) if t>23 else (0,0)));bg=C.bg(im_('kontora_tab.jpg'));nm=[n for n in A4 if (n!='us' or 9.<t<26) and n not in('eg','au')]
    def tw(n,t): g=FBb(n,t);return dict(g,lid=max(g.get('lid',0),.0),D=g['D']*(1-.75*max(0,math.sin(t*31))*(math.sin(t*3.1)>-.2)),U=g['U']*(1-.35*max(0,math.sin(t*31))*(math.sin(t*3.1)>-.2))) if n=='de' and 17.4<t<26.5 else g
    return vign(ppl(bg,C,t,i,Mb,tw,'T4',9.,24.5,nm),.25)
# ---------- В. опечатка и лавина
Gc={'de':(.0,-.45),'us':(1.60,-.10),'br':(-2.55,.35),'jp':(1.05,1.55),'eg':(-3.1,1.55),'in':(2.70,.65),'it':(-1.05,1.45),'au':(-1.45,-.15)};AV=46.7
Mc0=act(Gc,{},jp=(('de',35.2,1.7),('de',37.7,1.3),('au',39.4,1.1),('de',40.8,1.4),('de',43.3,2.0),('de',44.9,2.5),('все',46.25,1.7)),yw={'de':[(33.4,.1),(36.9,.55),(39.0,-.1),(40.7,.1)]},shk=(('все',45.8,60),))
def yfront(t): return key(t,(AV,10.5),(48.6,3.4),(50.9,1.1),(54.5,-1.9))
def Mc(n,t):
    x,y,h,s,ro,yw=Mc0(n,t)
    if t>AV:
        k=ALL.index(n);a=ease((t-49.1-.12*(k%4)-(.0 if y>1 else .3))/.55);yf=yfront(t);ry=yf+.35+.35*(k%3);x+=(x*.25+.5*math.sin(t*1.7+k*2))*a
        run=ease((t-47.0-.05*k)/1.2)*(1-a);y-=(.9 if y>.5 else .35)*run;h+=.3*abs(math.sin(t*8+k))*run;yw+=-.3*run
        y+=(ry-y)*a;h+=(1.75+.35*math.sin(t*4.3+k*1.9)+.55*(n=='de')-h)*a+.8*math.sin(math.pi*a);ro+=a*(.45*math.sin(t*3.1+k*1.3) if n!='de' else .10*math.sin(t*4))
    return x,y,h,s,ro,yw
Fc_=fac({'de':[(33.4,0,dict(FLAT,py=.8,bt=.08,by=-.28,mc=-.02)),(34.6,.12,dict(SURP,U=.27,ps=.07)),(36.8,.2,dict(FLAT,bt=.14,by=-.26,U=.2,ps=.10)),(40.6,.3,dict(SURP,U=.26,ps=.07,mc=.05)),(43.2,.2,dict(LAUGH,cl=.06)),(46.3,.15,dict(LAUGH,cl=0,U=.26)),(49.3,.2,LAUGH)],'au':[(39.3,.2,dict(FLAT,lid=.5))],'us':[(44.5,.3,dict(WORRY,mc=-.05))]},((33.4,0,dict(CALM,mc=-.03)),(41.,.4,SURP),(46.25,.12,'!')))
def scO2(t,i):
    q=[sh(t,46.2,16,3),sh(t,48.4,18,2.2)];g_=(10*math.sin(t*41),7*math.cos(t*37)) if t>45.9 else (0,0)
    z=key(t,(33.35,1.9),(34.6,2.0),(35.2,2.35),(36.6,2.3),(37.1,2.7),(38.9,3.0),(39.25,1.6),(40.5,1.6),(40.75,1.85),(43.2,2.0),(45.7,2.35),(46.15,1.0),(50.8,1.05),(51.2,1.45),(53.8,1.5),(54.5,1.3));cx=key(t,(33.35,960),(36.6,960),(37.1,1188),(38.9,1188),(39.25,800),(40.5,800),(40.75,950),(45.7,960),(46.15,960),(50.8,960),(51.2,960),(54.5,960));cy=key(t,(33.35,790),(36.6,770),(37.1,392),(38.9,392),(39.25,730),(40.5,740),(40.75,740),(45.7,740),(46.15,540),(50.8,560),(51.2,430),(53.8,450),(54.5,520))
    C=KON().view(z,cx,cy,q[0][0]+q[1][0]+g_[0]*.5,q[0][1]+q[1][1]+g_[1]*.5)
    if 51.0<t<54.3:                                                 # камера за Германией на гребне
        x,y,h,*_=Mc('de',t);X,Y,m=KON().P(x,y,h+.4);a=ease((t-51.0)/.35);C=KON().view(z,cx+(X-cx)*.85*a,cy+(Y-30-cy)*.85*a,g_[0]*.6,g_[1]*.6)
    fl=1-(.35*max(0,math.sin(t*23))*(45.2<t<48));bg=light(kivi4(C.bg(im_('kontora_A.jpg')),C,t),fl);nm=A4;yf=yfront(t);hh=2.4*ease((t-AV)/1.2)
    if t<AV: bg=ppl(bg,C,t,i,Mc,Fc_,'V4',33.3,21.4,nm)
    else:
        up=[n for n in nm if Mc(n,t)[2]>.9 or Mc(n,t)[1]>yf];dn=[n for n in nm if n not in up];bg=wave4(bg,C,t,yf+.9,hh,1);bg=ppl(bg,C,t,i,Mc,Fc_,'V4',33.3,21.4,up);bg=wave4(bg,C,t,yf,hh*.52,2,.8);bg=ppl(bg,C,t,i,Mc,Fc_,'V4',33.3,21.4,dn)
        s,c=surf();rn=random.Random(8)                              # ящики выстреливают из стен
        for j in range(26):
            t0=46.25+rn.random()*7.2;sd=1 if j%2 else -1;y=1+7*rn.random();z0=1.5+4*rn.random();u=t-t0
            if 0<u<1.1: X,Y,m=C.P(sd*(5-6.5*u),y-3.5*u,z0+1.6*u-4.4*u*u);drawer(c,X,Y,.95*m,sd*u*5)
        bg=lay(bg,s)
    if t>46.2: bg=paperfall(bg,t,80,46.2,ease((t-46.2)/2.5),5,1.7,1.5)
    if 33.4<t<36.95 or 39.2<t<45.9:                                 # бланк у Германии
        x,y,h,s_,ro,_=Mc('de',t);X,Y,m=C.P(x+.52,y-.1,h+.42);bg=stick(bg,pic_('form'),X,Y,.46*m,.12+.06*math.sin(t*3)+ro)
    if t>53.7:                                                      # бумага залепляет кадр
        s,c=surf();rn=random.Random(4);u=(t-53.7)/.75
        for j in range(90):
            if rn.random()<u*1.25: sheet(c,rn.random()*1920,rn.random()*1080,300+260*rn.random(),rn.random()*6.3,0,1)
            else: [rn.random() for _ in range(4)]
        bg=lay(bg,s)
    return vign(bg,.25)
# ---------- Г. «мы свет не выключили»
Gd={'us':(-.6,-1.1),'br':(.9,-1.6),'jp':(1.9,-.8),'it':(-1.8,-1.5),'in':(2.9,-1.2),'au':(-2.9,-.7),'eg':(3.8,-.3),'de':(-3.7,-.3)}
Md0=act(Gd,{'br':[(55.4,.7,-.35,3.75,3,.36),(59.3,.6,.05,5.9,2,.3)],'us':[(56.3,.9,1.45,5.55,4,.36)],'jp':[(56.6,.9,.75,7.2,4,.3)],'in':[(56.9,1.0,1.55,8.3,4,.34)],'it':[(57.1,1.1,.15,8.2,4,.3)],'au':[(57.3,1.2,.9,9.4,4,.34)],'eg':[(57.5,1.0,1.9,7.0,4,.28)],'de':[(57.9,.9,.90,4.05,3,.34),(65.2,1.9,-2.0,4.0,5,.34)]},jp=(('br',56.2,1.6),('de',59.2,1.1),('us',61.5,1.9),('de',67.25,3.2),('br',69.3,.8),('us',76.55,2.2),('br',76.6,2.0)),yw={'de':[(58.7,.0),(59.0,-.45),(62.5,.15),(65.1,None),(67.0,-.1),(68.8,.0),(69.9,-.6),(71.0,-.35)],'br':[(59.9,-.35),(65.3,-.5)],'us':[(58,-.3),(65.3,-.5)]},shk=(('br',68.0,78),('us',68.0,78)))
def Md(n,t):
    x,y,h,s,ro,yw=Md0(n,t);k=ALL.index(n);u=cl((t-54.55-.06*k)/.75)
    if u<1: h+=3.2*(1-u*u);ro+=(1-u)*2.2*(1 if k%2 else -1)
    else: s+=.24*math.exp(-(t-55.3-.06*k)*7)*math.cos((t-55.3-.06*k)*20)
    if t>76.6 and n!='de': a=ease((t-76.75-.04*k)/.9);x+=(4.2-x)*a;h+=.3*abs(math.sin((t-76.7)*13+k))*(0<a<1);yw+=.5*a
    return x,y,h,s,ro,yw
Fd=fac({'de':[(54.5,0,LAUGH),(57.9,.3,dict(SMILE,mc=.12)),(58.8,.2,dict(SURP,ps=.10)),(62.5,.3,dict(FLAT,bt=.06,by=-.30,mc=.03)),(67.7,.2,dict(CALM,mc=.11,mw=.26)),(69.7,.3,dict(SURP,U=.25,ps=.08)),(70.8,.3,dict(SURP,U=.28,D=.26,ps=.06,mc=-.05))],'br':[(55.4,.2,GRIN),(59.6,.2,dict(WORRY,U=.23)),(67.7,.15,dict(WORRY,U=.26,ps=.07,mc=-.09)),(73.3,.2,dict(SURP,U=.27,ps=.06)),(76.5,.1,'!')],'us':[(55.6,.2,GRIN),(59.2,.2,dict(FLAT,lid=.2)),(61.4,.1,dict(ARC,bt=.12)),(67.7,.15,dict(SURP,U=.27,ps=.06)),(76.5,.1,'!')]},((54.5,0,'!'),(55.6,.3,SURP),(66,.2,WORRY)))
def scD4(t,i):
    off=t>=OFF4;z=key(t,(54.5,1.0),(56.0,1.05),(56.3,1.5),(58.4,1.45),(58.8,1.95),(61.3,2.05),(61.45,2.1),(62.4,2.1),(62.6,2.1),(65.1,2.2),(65.9,1.7),(67.2,2.0),(67.65,1.9),(69.0,1.75),(69.25,2.5),(71.0,2.6),(71.25,1.6),(71.9,1.5),(72.8,1.3),(76.4,1.75),(77.4,1.25),(80.6,1.05));cx=key(t,(54.5,960),(56.0,960),(56.3,930),(58.4,1000),(58.8,1080),(61.3,1090),(61.45,1130),(62.4,1130),(62.6,1080),(65.1,1090),(65.9,800),(67.2,700),(69.0,740),(69.25,1040),(71.0,1045),(71.25,800),(71.9,800),(72.8,960),(76.4,1060),(77.4,960));cy=key(t,(54.5,560),(56.3,700),(58.8,700),(65.1,690),(67.2,640),(69.0,640),(69.25,690),(71.0,700),(71.25,660),(72.8,600),(76.4,660),(77.4,560),(80.6,540))
    C=KON().view(z,cx,cy,*sh(t,OFF4,6,9));bg=C.bg(im_('kontora_DT.jpg' if off else 'kontora_D.jpg'));nm=A4 if t<76.7 else ['de']
    IN_=lambda n:Md(n,t)[1]>4.9;dk=lambda n:0. if (not off or IN_(n)) else .80
    if off and t>69.75:                                             # за спиной у Германии поднимаются глаза
        a=ease((t-69.8)/1.4);bg=eyes(bg,C,-3.25+.55*a,4.55,1.35+.5*a,t,.62,1.,ease((t-69.95)/.3)*(1-ease((t-72.0)/.12)) if t<77.7 else 0,0,(.5,.4)) if t<72.2 else bg
    vis={'de':(0,71.62)}
    for n in ('us','br'):
        if t>69 and n=='us': vis[n]=(0,99)
    bg=ppl(bg,C,t,i,Md,Fd,'D4',54.4,24.,nm,dk=dk,vis=vis)
    if 76.7<=t<77.9:                                                # удирают за косяк: рисуем только в проёме двери
        q=ppl(bg.copy(),C,t,i,Md,Fd,'D4',54.4,24.,[n for n in A4 if n!='de']);a,b=C.T(919,430);d,e=C.T(1221,801);a,b,d,e=[int(v) for v in(max(0,a),max(0,b),min(1920,d),min(1080,e))];bg=bg.copy();bg[b:e,a:d]=q[b:e,a:d]
    if 71.15<t<72.4:                                                # темнота накрывает
        a=ease((t-71.2)/.4)*(1-ease((t-72.0)/.35));bg=eyes(bg,C,-2.25,3.7,.75,t,.52*(.4+.6*a),1.,0,0,al=a)
    if t>77.9:                                                      # пустая дверь; в темноте кто-то смотрит на нас
        e=ease((t-78.2)/.2)*(1-ease((t-80.05)/.1))*(1-max(0,1-abs(t-79.3)/.07));bg=eyes(bg,C,-1.35,3.4,1.25,t,.62,1.,e,0,(.0,.3),body=1.,al=ease((t-77.9)/.3))
    if t<57: bg=paperfall(bg,t,60,54.5,1-ease((t-55)/2),7,.8)
    if t<55.1:
        s,c=surf();rn=random.Random(4);u=(t-54.5)/.55
        for j in range(90): x,y,w,a=rn.random(),rn.random(),rn.random(),rn.random();sheet(c,x*1920+(x-.5)*2600*u*u,y*1080+(y-.3)*2300*u*u,(300+260*w),a*6.3+u*3,0,1)
        bg=lay(bg,s)
    return fade(vign(bg,.25+.3*off),ease((t-80.35)/.22))
SC4=((0,scO1),(B1_,scT),(O2_,scO2),(D4_,scD4))
def frame(i): t=i/30;return hudx([g for a,g in SC4 if t>=a-1e-6][-1](t,i),t,DEAD4)
NF=int(TEND4*30)
if __name__=='__main__': main('4',frame,NF)
