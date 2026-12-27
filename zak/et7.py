# et7.py — ЭТАЖ 7, последний поезд (92,5 с). python3.12 et7.py s лист.jpg t… | r от до [шаг сдвиг] → f7/
from akt import *
_LS7={162:.9,163:4.2,164:6.9,165:13.0,166:16.1,167:19.3,168:24.2,169:27.5,170:31.4,171:36.4,172:38.1,173:41.4,174:45.6,175:57.7,176:59.8,177:65.2,178:67.4,179:70.9,180:75.2,181:80.3,182:84.5,183:86.2,184:89.4}
rep(_LS7);TEND7=92.5;A7=['us','br','jp','in','au'];DEAD7=dict(DEAD,de=-1,it=-1,eg=-1,jp=79.05)
VOK=lambda:CamY((-1.35,-5.2,1.6),(-.75,12,1.85),1226.7);VAG=lambda:CamY((0,-5.3,1.55),(0,10,1.35),1226.7)
V1_,CH_,KB_,V2_,FO_,V3_,PR_,GO_=11.75,28.9,35.9,41.2,45.4,57.5,69.6,84.35  # вагон; погоня; кабина; Япония; снимок; уговоры; дверь; за дверью
# ---------- А. станция
Gs={'jp':(-1.15,-.15),'us':(.55,-.25),'br':(1.55,.55),'in':(-2.35,.55),'au':(-.15,1.35)};DT={'jp':10.55,'us':10.15,'br':10.35,'in':10.8,'au':10.95}
_s7={n:(x*.9-.4,y-3.6) for n,(x,y) in Gs.items()}
Ms=act(_s7,{n:[(.02+.07*k,1.1,x,y,3,.32),(DT[n],.62,2.62,3.45,2,.42)] for k,(n,(x,y)) in enumerate(Gs.items())},jp=(('jp',.95,1.3),('us',4.25,2.4),('us',5.4,2.0),('jp',7.0,1.2),('br',9.0,1.3),('все',9.75,1.7)),yw={'jp':[(1.0,-.3),(2.3,.15),(6.8,.5),(7.8,.1)],'us':[(4.1,.55),(6.6,None)]},X_={q:v[0] for q,v in Gs.items()})
Fs=fac({'jp':[(.8,.2,dict(SURP,py=-.4,ps=.13)),(2.2,.3,dict(CALM,U=.24,ps=.15,mc=.10,mw=.2)),(6.8,.2,dict(FLAT,U=.22,py=-.3)),(9.7,.1,dict(WIDE))],'us':[(3.9,.15,dict(GRIN,U=.28)),(7,.3,SURP)]},((0,.01,'!'),(1.0,.4,SURP),(3.2,.4,None),(9.6,.12,'!')))
DR7=lambda C:[C.P(2.96,y,z)[:2] for y,z in((4.09,2.25),(3.01,2.25),(3.01,.0),(4.09,.0))]
def kivi7(bg,C,t):                                                  # спрятанная птичка: на часах станции
    X,Y,m=C.P(-1.9,4.9,4.03);k=m*.36/300;h=.05*m*abs(math.sin(t*9)) if t%5<.7 else 0;return paste(bg,OD['kivi'],np.array([[k,0,X-k*172],[0,k,Y-h-k*250]]))
def scS7(t,i):
    z=key(t,(0,1.0),(.9,1.05),(1.3,1.6),(3.8,1.7),(4.1,1.35),(6.4,1.4),(6.8,1.9),(8.2,1.7),(9.6,1.75),(9.9,1.05),(11.75,1.35));cx=key(t,(0,960),(.9,960),(1.3,760),(3.8,770),(4.1,1100),(6.4,1150),(6.8,800),(8.2,1060),(9.6,1080),(9.9,1010),(11.75,1300));cy=key(t,(0,540),(.9,560),(1.3,700),(3.8,700),(4.1,640),(6.4,630),(6.8,720),(8.2,610),(9.6,600),(9.9,570),(11.75,620));C=VOK().view(z,cx,cy);bg=C.bg(im_('vokzal_A.jpg'));bg=kivi7(bg,C,t);mr=max(0,1-abs(t-10.9)/.09)
    q=DR7(C);out=[n for n in A7 if t<DT[n]+.42];bg=ppl(bg,C,t,i,Ms,Fs,'S7',0.,11.9,out,vis={})
    if 8.4<t<10.6:                                                  # табло мигает последними секундами
        X,Y=C.P(.1,4.1,3.42)[:2];m=C.P(.1,4.1,0)[2];s,c=surf();k=.5+.5*math.sin(t*14);g=cairo.RadialGradient(X,Y,m*.1,X,Y,m*2.2);g.add_color_stop_rgba(0,1,.45,.05,.45*k);g.add_color_stop_rgba(1,1,.4,0,0);c.set_source(g);c.arc(X,Y,m*2.2,0,7);c.fill();bg=lay(bg,s)
    if t>11.45:                                                     # двери закрылись
        e=ease((t-11.45)/.18);s,c=surf()
        for a,b in((0,.5*e),(1,1-.5*e)):
            f=lambda u,v:(q[0][0]+(q[1][0]-q[0][0])*u+(q[3][0]-q[0][0])*v*(1-u)+(q[2][0]-q[1][0])*v*u,(q[0][1]*(1-u)+q[1][1]*u)*(1-v)+(q[3][1]*(1-u)+q[2][1]*u)*v);P=[f(a,0),f(b,0),f(b,1),f(a,1)];c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgb(.84,.86,.88);c.fill_preserve();c.set_source_rgb(.35,.38,.42);c.set_line_width(3);c.stroke()
        bg=lay(bg,s)
    return fade(vign(bg,.25),max(1-ease((t-.02)/.2),ease((t-11.62)/.12)))
# ---------- вагон
LP7=(-4,-1.2,1.6,4.4,7.);LOOP=40.;_v7={}
def strip7():
    if 'l' not in _v7:
        a=cv2.imread(Z+'e/lenta7.jpg')[...,::-1];h=a.shape[0];a=a[:,::-1] if 0 else a;pm=a.shape[1]/26.;w=int(14*pm);d=np.zeros((h,w,3),np.uint8);d[:]=(10,12,18);yy=np.arange(h)[:,None]
        for k in range(5): x0=int((1.2+k*2.8)*pm);cv2.rectangle(d,(x0,int(h*.30)),(x0+int(.9*pm),int(h*.335)),(255,236,190),-1);d=cv2.addWeighted(d,1,cv2.GaussianBlur(cv2.rectangle(np.zeros_like(d),(x0-40,int(h*.26)),(x0+int(.9*pm)+40,int(h*.40)),(120,96,50),-1),(0,0),30),.7,0)
        b=np.concatenate([a,d],1);q=int(1.0*pm);u=np.linspace(0,1,q)[None,:,None];n=a.shape[1];b[:,n-q:n]=(b[:,n-q:n]*(1-u)+np.array((10,12,18))*u).astype(np.uint8);b[:,:q]=(b[:,:q]*u+np.array((10,12,18))*(1-u)).astype(np.uint8);_v7['l']=(np.concatenate([b,b[:,:int(17*pm)]],1),pm)
    return _v7['l']
def outside(t,v,off=0):                                             # что за окнами: две стены за стёклами, поезд едет к нам (хвост от нас)
    S_,pm=strip7();bg=np.zeros((1080,1920,3),np.uint8);bg[:]=(8,10,15);C=VAG();p0=(t*v)%LOOP
    for sx in(-1,1):
        ya,yb=-4.2,11.5;x0=int(p0*pm);w=int((yb-ya)*pm);src=S_[:,x0:x0+w]
        if src.shape[1]<w: src=np.concatenate([src,S_[:,:w-src.shape[1]]],1)
        k=max(1,int(v/30*pm*.55));src=cv2.blur(src,(k,1)) if k>1 else src;h=src.shape[0];X=sx*4.0;zt,zb=1.72+h/pm/2,1.72-h/pm/2
        D_=np.float32([C.P(X,ya,zt)[:2],C.P(X,yb,zt)[:2],C.P(X,yb,zb)[:2],C.P(X,ya,zb)[:2]]);S4=np.float32([(0,0),(w,0),(w,h),(0,h)]);M_=cv2.getPerspectiveTransform(S4,D_);b=cv2.warpPerspective(src,M_,(1920,1080));bg[:,(0 if sx<0 else 960):(960 if sx<0 else 1920)]=b[:,(0 if sx<0 else 960):(960 if sx<0 else 1920)]
    return cv2.convertScaleAbs(bg,alpha=.55) if off else bg
def depth7():
    if 'd' not in _v7:
        C=VAG();cx,cy,_=C.P(0,200,1.55+(-.2/15.3)*205);X,Y=np.meshgrid(np.arange(1920,dtype=np.float32),np.arange(1080,dtype=np.float32));dx=np.abs(X-cx)/2.35;dy=np.where(Y>cy,(Y-cy)/1.55,(cy-Y)/1.2);_v7['d']=np.minimum(13.3,1226.7/np.maximum(1,np.maximum(dx,dy)))-5.3
    return _v7['d']
def _vt(A_):                                                       # темнота не глухая: чуть видны диваны и поручни
    if 'vt' not in _v7: q=spr('vagonT',1.);_v7['vt']=np.dstack([np.minimum(1,q[...,:3]+A_[...,:3]*np.array((.075,.092,.135),np.float32)),q[...,3:]])
    return _v7['vt']
def wagon(t,v,dark=99.,tail=1,eye=0.,sw=0.):                        # dark — глубина, дальше которой ламп уже нет; tail 1 свет в соседнем вагоне, 0 темно
    o=outside(t,v);A_=spr('vagon',1.);A_=A_ if A_.shape[1]==1920 else cv2.resize(A_,(1920,1080));T_=_vt(A_);C=VAG();X0,Y0,m=C.P(0,8.05,1.5);o=o.copy();w,h=int(.62*m),int(.52*m);a,b,c_,d_=int(X0-w),int(Y0-h),int(X0+w),int(Y0+h)
    if tail>.02:
        k=1.55;q=cv2.resize((A_[...,:3]*255*.9+20*(1-A_[...,3:])).clip(0,255).astype(np.uint8),(int(1920*.21*k),int(1080*.21*k)),interpolation=cv2.INTER_AREA);yy,xx=q.shape[0]//2,q.shape[1]//2;q=q[yy-(d_-b)//2:yy-(d_-b)//2+(d_-b),xx-(c_-a)//2:xx-(c_-a)//2+(c_-a)];o[b:d_,a:c_]=(q*tail).astype(np.uint8)
    else: o[b:d_,a:c_]=(5,6,10)
    if eye>0:
        s,c=surf();shadow(c,X0,Y0+.10*m,m*.30,t,0,eye,0,(0,.2),body=1.);e=lay(o,s);o[b:d_,a:c_]=e[b:d_,a:c_]
    if dark>=8.5: f=A_[...,:3];al=A_[...,3:]
    else:
        n=sum(l<dark for l in LP7);ed=((LP7[n-1]+LP7[n])/2 if 0<n<5 else (-9 if n==0 else 9));mk=np.clip((depth7()-ed)/1.6+.5,0,1)[...,None];f=A_[...,:3]*(1-mk)+T_[...,:3]*mk;al=A_[...,3:]*(1-mk)+T_[...,3:]*mk;o=(o*(1-.35*mk)).astype(np.uint8)
    return np.clip(o*(1-al)+f*255,0,255).astype(np.uint8)
SWY=lambda t:(5*math.sin(t*2.1)+2*math.sin(t*13),3*abs(math.sin(t*6.6)))      # качка
Gv7={'us':(.95,-.55),'br':(1.75,.35),'jp':(-.85,-.35),'in':(-1.75,.55),'au':(.15,1.0)}
SPD=lambda t:18.
GZ7=lambda x,y:.44*ease((abs(x)-1.22)/.22)                         # кто у стены — на диване
Mv7=act(Gv7,{'in':[(23.7,.5,-.35,2.3,2,.2)],'us':[(27.2,.4,.55,-.9,1,.15)]},jp=(('in',13.0,1.5),('au',16.2,1.1),('au',17.6,1.1),('in',24.4,1.4),('us',27.5,2.4),('все',26.9,1.5)),yw={'jp':[(19.1,.0),(21.5,-.4),(23.8,None)],'in':[(12.9,-.5),(15.8,None),(24.0,.05)],'au':[(16.,.5),(17.4,-.5),(19,None)]})
def Mv7_(n,t):
    x,y,h,s,ro,yw=Mv7(n,t);k=A7.index(n);ro+=.05*math.sin(t*2.1+.3)
    if t<12.6: u=cl((t-V1_-.05*k)/.45);h+=.5*math.sin(math.pi*u);x+=1.6*(1-u);ro+=1.2*(1-u)
    if t>27.9: a=cl((t-27.95-.05*k)/.95);y-=5.5*a**1.4;h+=.3*abs(math.sin(a*math.pi*2))
    return x,y,h,s,ro,yw
Fv7=fac({'us':[(11.7,0,GRIN),(17,.3,dict(FLAT,lid=.3)),(27.2,.12,dict(ARC))],'in':[(12.8,.2,dict(SURP,U=.27)),(24.,.2,dict(SURP,U=.29,D=.26,ps=.055,mc=-.04))],'jp':[(19.2,.3,dict(FLAT,lid=.35,mc=-.02)),(21.6,.3,dict(CALM,mc=.05))],'au':[(16,.2,dict(FLAT,lid=.35))]},((11.7,0,SMILE),(13.6,.3,SURP),(26.8,.12,'!')))
def scV7(t,i):
    z=key(t,(11.75,1.05),(12.8,1.1),(13.1,1.7),(15.6,1.75),(16.0,1.35),(18.9,1.4),(19.2,1.7),(23.6,1.8),(24.0,1.6),(25.6,2.4),(26.6,2.6),(26.85,1.4),(28.9,1.05));cx=key(t,(11.75,960),(12.8,960),(13.1,640),(15.6,620),(16.,960),(18.9,980),(19.2,740),(23.6,730),(24.0,880),(25.6,955),(26.6,958),(26.85,1000),(28.9,960));cy=key(t,(11.75,540),(12.8,560),(13.1,690),(15.6,680),(16.,620),(18.9,620),(19.2,700),(23.6,700),(24.,640),(25.6,560),(26.6,548),(26.85,680),(28.9,560))
    fl=1. if t<23.9 else key(t,(23.9,1),(24.0,.2),(24.1,1),(24.35,.1),(24.45,.7),(24.6,0));e=ease((t-25.7)/.25)*(1-max(0,1-abs(t-26.35)/.06));dk=99 if t<28.35 else 6.
    C=VAG().view(z,cx,cy,*SWY(t));bg=C.bg(wagon(t,SPD(t),dk,fl,e));return fade(vign(ppl(bg,C,t,i,Mv7_,Fv7,'V7',11.7,17.4,A7,gz=GZ7),.25),1-ease((t-V1_)/.12) if t<12 else 0)
# ---------- погоня по вагонам: три вагона подряд
CUT=(28.9,31.25,33.55)
def scCh(t,i):
    j=[k for k,a in enumerate(CUT) if t>=a][-1];a=CUT[j];b=(CUT+(KB_,))[j+1];u=(t-a)/(b-a);z=1.0+.10*u;C=VAG().view(z,960,560,SWY(t)[0]*2+8*math.sin(t*31),SWY(t)[1]*2+6*math.cos(t*27));dk=key(u,(0,8.0),(.2,6.0),(.40,3.0),(.6,.2),(.8,-2.5),(.93,-5.));bg=C.bg(wagon(t,22.,dk,0));ys=key(u,(0,9.2-1.2*j),(.35,6.4),(.62,3.4),(.85,.2),(1.,-1.6))
    XS={'us':-.1+.9*(j%2),'br':1.55-.6*j*.4,'jp':-1.35+.3*j,'in':.75-1.5*(j==1),'au':-1.7+2.2*(j==2)};OR=['us','br','in','jp','au'] if j%2==0 else ['us','in','au','br','jp']
    def M(n,t):
        k=OR.index(n);v=cl((u*1.28-.02-.05*k));y=5.9-10.3*v**1.12;h=.34*abs(math.sin(t*9.5+k*1.3));return XS[n]*.68+.12*math.sin(t*4+k),y,h,.10*max(0,1-abs(math.sin(t*9.5+k*1.3))*3),.13*math.sin(t*9.5+k),.25*math.sin(t*5+k)
    X,Y,m=C.P(0,max(ys,-3.6),1.35);bg=eyes(bg,C,0,max(ys,-3.4),1.30,t,.52,1.25,1.,1. if u>.55 else 0,(0,.4));L=[n for n in A7 if M(n,t)[1]>-4.3]
    s,c=surf();[tubec(c,[(X+sg*m*.8,Y+.1*m),(X+sg*m*(1.5+.3*math.sin(t*9+sg)),Y-.3*m),(X+sg*m*(1.7+.3*math.sin(t*7)),Y+.8*m)],m*.13,m*.09) for sg in(-1,1)];bg=lay(bg,s)
    g=lambda n,t:FR(n) if not(cur(t) and WHO[cur(t)]==n) else dict(ARC);bg=ppl(bg,C,t,i,M,g,'C7%d'%j,a,b-a+.2,L,dk=lambda n:.0 if M(n,t)[1]<dk+1.2 else .45,cap=.8);return fade(vign(bg,.35),max(1-ease((t-a)/.07),ease((t-b+.08)/.08)))
# ---------- пустая кабина
Gk={'br':(-1.05,.55),'in':(.98,.70),'us':(1.95,.55),'jp':(-1.95,1.45),'au':(1.75,2.0)}
Mk=act({n:(x*1.3,y-3.) for n,(x,y) in Gk.items()},{n:[(35.9+.05*k,.5,x,y,2,.3)] for k,(n,(x,y)) in enumerate(Gk.items())},jp=(('br',36.5,1.4),('in',38.2,1.7),('in',39.4,2.3),('все',39.9,1.5)),yw={'br':[(36.3,.45),(37.5,.0)],'in':[(37.6,-.35),(38.6,.1)]},X_={q:v[0] for q,v in Gk.items()})
Fk=fac({'br':[(36.2,.2,dict(SURP,U=.27,ps=.07))],'in':[(37.9,.15,SCARE)]},((35.9,0,'!'),(37,.3,dict(WORRY,U=.26)),(38.9,.12,'!')))
def scK7(t,i):
    z=key(t,(35.9,1.0),(36.4,1.12),(37.9,1.35),(38.1,1.55),(39.4,1.6),(41.2,1.1));cx=key(t,(35.9,960),(37.9,950),(38.1,1150),(39.4,1170),(41.2,980));cy=key(t,(35.9,540),(37.9,520),(38.1,640),(39.4,640),(41.2,560));C=CamY((0,-3.0,1.55),(0,10,1.40),1226.7).view(z,cx,cy,*SWY(t))
    im=spr('kabina',1.);s,c=surf();c.set_source_rgb(.03,.035,.05);c.paint();x0,y0=960,528;rn=random.Random(3)   # тоннель летит навстречу, та же станция впереди
    for k in range(9):
        u=((t*1.1+k/9.)%1.)**2.2;r=30+900*u;c.rectangle(x0-r*1.3,y0-r*.72,r*2.6,r*1.44);c.set_line_width(2+26*u);c.set_source_rgba(.30,.33,.40,.25+.5*u);c.stroke()
        for sg in(-1,1): c.rectangle(x0+sg*r*1.1-4-14*u,y0-r*.45,8+28*u,4+16*u);c.set_source_rgba(1,.92,.68,.3+.7*u);c.fill()
    g=(t*.55)%1.;q=26+150*g**3;L_=lay(np.zeros((1080,1920,3),np.uint8),s);st_=cv2.resize(im_('vokzal_A.jpg'),(int(q*2.6),int(q*1.46)));yy,xx=st_.shape[:2];a_,b_=int(x0-xx/2),int(y0-yy/2);L_[max(0,b_):b_+yy,max(0,a_):a_+xx]=st_[max(0,-b_):,max(0,-a_):][:1080-max(0,b_)]
    bg=C.bg(np.clip(L_*(1-im[...,3:])+im[...,:3]*255,0,255).astype(np.uint8));return fade(vign(ppl(bg,C,t,i,Mk,Fk,'K7',35.8,5.6,A7,gz=GZ7),.3),max(1-ease((t-35.9)/.08),ease((t-41.1)/.1)))
# ---------- Япония: «посмотрите на снимок»
SM7={n:RAD for n in('ru','gb','de','it','eg')}
G77={'jp':(-.10,-.25),'us':(1.45,-.75),'br':(1.95,.35),'in':(-1.85,-.05),'au':(-1.35,.95)}
M77=act(G77,{'us':[(69.0,.6,1.75,-2.75,2,.3)],'br':[(68.9,.7,-1.35,-2.75,2,.3)],'in':[(68.7,.6,-1.95,-3.9,2,.3)],'au':[(68.8,.6,1.9,-4.0,2,.3)]},jp=(('jp',41.5,1.2),('us',57.8,2.2),('us',58.6,1.8),('jp',60.,.7),('us',65.3,2.),('us',66.2,2.)),yw={'jp':[(41.3,.0),(43.2,-.15),(57.6,.4),(59.5,.0),(62.5,.15)],'us':[(57.6,-.45)]},shk=(('us',57.6,69),('br',60,69),('in',62,69)),X_=None)
def M77_(n,t):
    x,y,h,s,ro,yw=M77(n,t);ro+=.045*math.sin(t*2.1+.3)
    if n=='jp': b=math.sin(math.pi*cl((t-67.5)/1.6));s+=.20*b;ro+=.25*b;h+=0
    return x,y,h,s,ro,yw
F77=fac({'jp':[(41.2,0,dict(CALM,U=.23,ps=.10,mc=-.03)),(57.4,0,dict(SURP,U=.25)),(59.6,.3,dict(CALM,U=.22,D=.18,ps=.12,mc=.02)),(63.5,.5,dict(SURP,U=.25,ps=.13,mc=.03)),(67.2,.3,dict(CALM,lid=.35,mc=.09))],'us':[(57.4,.1,dict(ARC)),(65.0,.12,SCARE)]},((41.2,0,'!'),(42.3,.4,SURP),(59.7,.4,dict(WORRY,U=.25,ps=.07)),(64.0,.4,dict(SURP,mc=-.05)),(68.6,.2,WORRY)))
def scJ(t,i):
    if t<FO_: z=key(t,(41.2,1.4),(41.6,1.75),(45.4,2.0));cx=key(t,(41.2,960),(45.4,1000));cy=key(t,(41.2,660),(45.4,690))
    else: z=key(t,(57.5,1.5),(59.4,1.6),(59.8,1.7),(64.9,2.4),(65.15,1.6),(66.9,1.7),(67.3,1.75),(69.6,1.6));cx=key(t,(57.5,1150),(59.4,1170),(59.8,940),(64.9,930),(65.15,1190),(66.9,1200),(67.3,940),(69.6,940));cy=key(t,(57.5,680),(59.4,690),(59.8,700),(64.9,690),(65.15,690),(66.9,700),(67.3,690),(69.6,680))
    fl=99 if not(66.2<t<66.35 or t>68.2) else 6.;C=VAG().view(z,cx,cy,*SWY(t));bg=C.bg(wagon(t,18.,fl,0,ease((t-62)/.6)*(1-max(0,1-abs(t-64.2)/.07)) if t>57 else 0));bg=ppl(bg,C,t,i,M77_,F77,'J7',41.1,28.6,A7,gz=GZ7)
    if t<FO_+.1 or 57.4<t<67.2:
        x,y,h,s_,ro,_=M77_('jp',t);X,Y,m=C.P(x-.62,y-.15,h+.45);p=foto(SM7,'e7');bg=stick(bg,p,X,Y+4*math.sin(t*2),.70*m,-.08+.04*math.sin(t*1.7)+ro);bg=hands(bg,X+.1*m,Y+.10*m,.30*m,.62*z*.6)
    return vign(bg,.27)
WF=((45.4,None),(45.6,'ru'),(47.15,'gb'),(48.7,'de'),(50.3,'it'),(52.0,'eg'),(53.6,None))
def scF7(t,i):                                                      # снимок во весь экран: камера едет от лица к лицу
    K=[(45.4,985,620,1.13)]
    for a,n in WF[1:-1]:
        X,Y=fotopos(n);X=max(960/3.0,min(1920-960/3.0,X));Y=min(1080-540/3.,Y-14);K+=[(a+.28,X,Y,3.0),(a+1.38,X,Y,3.2)]
    K+=[(53.95,985,620,1.13),(57.5,985,600,1.30)];cx,cy,z=[key(t,*[(k[0],k[j]) for k in K]) for j in(1,2,3)];hw,hh=960/z,540/z;cx=max(hw,min(1920-hw,cx));cy=max(hh,min(1080-hh,cy));bob_=sum(math.exp(-max(0,t-a)*6)*(t>a)*math.sin((t-a)*22)*.06 for a,n in WF[1:-1])
    bg=fotogr(HC().view(z,cx,cy),SM7);s,c=surf();c.rectangle(0,0,1920,1080);w=key(t,(45.4,46),(45.75,0),(53.7,0),(54.0,46),(57.5,20))
    if w>1: c.rectangle(w,w,1920-2*w,1080-2*w);c.set_fill_rule(1);c.set_source_rgb(.98,.97,.93);c.fill()
    else: c.new_path()
    g=cairo.LinearGradient(-300+((t*260)%2600),0,300+((t*260)%2600),400);g.add_color_stop_rgba(0,1,1,1,0);g.add_color_stop_rgba(.5,1,1,1,.09);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.paint();bg=lay(bg,s)
    d=ease((t-54.2)/1.2)
    if d>0: s,c=surf();g=cairo.RadialGradient(960,520,420,960,520,1150);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,.02,.6*d);c.set_source(g);c.paint();bg=lay(bg,s)
    return fade(bg,max(0,.5*(1-(t-45.4)/.12)),255) if t<45.6 else vign(bg,.2)
# ---------- дверь между вагонами: Япония осталась
def Mp(n,t):
    ro,s=idle(n,t);ro+=.04*math.sin(t*2.1+.3);h=0.
    if n=='jp':
        yw=key(t,(69.6,0),(74.7,0),(76.2,.05),(78.6,.8));a=ease((t-69.8)/.6);return -.0,-.9+3.1*a,.2*math.sin(math.pi*a),s,ro,yw
    x,y=dict(br=(-1.02,-2.80),us=(1.10,-2.85),**{'in':(-1.75,-3.55),'au':(1.85,-3.5)})[n];x+=(-x*.0)
    if n=='br': h=jmp(t,71.0,1.4)+jmp(t,72.4,1.6)+jmp(t,73.9,1.5);x+=.10*ease((t-70.8)/.4)
    yw=.50 if x<0 else -.50
    if n=='us' and t>79.1: yw=-.2
    return x,y,h,s,ro+.012*math.sin(t*46+x*3),yw
Fp=fac({'jp':[(69.6,0,dict(CALM,mc=.06)),(74.9,.3,dict(CALM,U=.21,ps=.13,mc=.10,mw=.2)),(76.6,.5,dict(CALM,U=.23,ps=.13,mc=.0)),(77.9,.4,dict(SURP,U=.28,D=.25,ps=.15,mc=.04))],'br':[(69.6,0,'!'),(75.3,.3,dict(WORRY,U=.28,ps=.06,mc=-.12)),(84.4,.2,dict(SURP,U=.25,ps=.11,mc=.02)),(88.8,.3,dict(WORRY,mc=-.02))],'us':[(69.6,0,SURP),(79.1,.1,SCARE),(86.0,.15,dict(LAUGH,cl=0,U=.02,D=.0,bt=.14,by=-.28,mw=.3)),(88.8,.3,dict(FLAT,U=.12,D=.0,bt=.14,by=-.28,mc=-.08))]},((69.6,0,WORRY),(79.05,.1,'!'),(81.,.5,dict(WORRY,U=.27,ps=.06))))
def scP7(t,i):
    off=t>79.05;z=key(t,(69.6,1.1),(70.7,1.15),(70.95,1.45),(74.6,1.5),(75.0,2.2),(78.9,2.9),(79.05,1.15),(80.2,1.15),(84.1,1.3),(84.4,1.75),(85.9,1.8),(86.1,1.85),(88.8,1.8),(89.3,1.2),(92.5,1.0));cx=key(t,(69.6,960),(70.7,960),(70.95,820),(74.6,830),(75.0,960),(78.9,960),(79.05,960),(84.1,960),(84.4,620),(85.9,620),(86.1,1290),(88.8,1290),(89.3,960));cy=key(t,(69.6,560),(70.95,650),(74.6,670),(75.0,640),(78.9,690),(79.05,560),(84.1,580),(84.4,700),(88.8,700),(89.3,560));C=VAG().view(z,cx,cy,*SWY(t))
    dk=99 if t<76.4 else key(t,(76.4,7.5),(77.0,5.),(77.7,2.8),(78.4,1.0),(79.04,.2),(79.05,-9));bg=C.bg(wagon(t,18.,dk,0));e=ease((t-76.5)/.3)
    if 76.4<t<80.2: bg=eyes(bg,C,-.0+.9*ease((t-78)/1.),key(t,(76.4,7.6),(78.9,4.2)),1.45,t,.60,1.,e*(1-ease((t-79.6)/.15)),0,(.0,.3))
    if t<79.35: bg=ppl(bg,C,t,i,Mp,Fp,'P7',69.5,23.1,['jp'],dk=.75 if off else 0.)
    if 77.6<t<79.05 or 79.9<t<84.6:                                 # тёплый отсвет, которого никто не замечает
        X,Y,m=C.P(.9 if t<79.05 else 0,1.2,.6);k=.38*ease((t-77.6)/.9) if t<79.05 else .5*ease((t-79.9)/.4)*(1-ease((t-84.)/.5));s,c=surf();g=cairo.RadialGradient(X,Y,m*.1,X,Y,m*2.2);g.add_color_stop_rgba(0,1,.86,.50,k);g.add_color_stop_rgba(1,1,.8,.4,0);c.set_source(g);c.arc(X,Y,m*2.2,0,7);c.fill();bg=lay(bg,s)
    a=1-ease((t-70.35)/.38) if t<71 else 0;D_=spr('vdver',1.);k=1920/D_.shape[1]*C.z;x0,y0=C.T(0,0);bg=paste(bg,D_,np.array([[k,0,x0+a*2.05*396*C.z],[0,k,y0]]),dark=.72 if off else 0);bg=sl7(bg,C,'vstena',.55 if off else 0)
    if 76<t<79.05: bg=light(bg,1.)
    nm=['br','us','in','au'];return fade(vign(ppl(bg,C,t,i,Mp,Fp,'P7',69.5,23.1,nm,dk=.42 if off else 0,gz=lambda x,y:.44),.3+.2*off),max(1-ease((t-69.6)/.08),ease((t-92.2)/.28)))
def sl7(bg,C,f,dark): im=spr(f,1.);k=1920/im.shape[1]*C.z;a,b=C.T(0,0);return paste(bg,im,np.array([[k,0,a],[0,k,b]]),dark=dark)
SC7=((0,scS7),(V1_,scV7),(CH_,scCh),(KB_,scK7),(V2_,scJ),(FO_,scF7),(V3_,scJ),(PR_,scP7))
def frame(i): t=i/30;return hudx([g for a,g in SC7 if t>=a-1e-6][-1](t,i),t,DEAD7)
NF=int(TEND7*30)
if __name__=='__main__': main('7',frame,NF)
