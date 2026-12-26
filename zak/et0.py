# et0.py — ПРОЛОГ И ЭТАЖ 0 (79,5 с, 1920х1080, 30 к/с). python3.12 et0.py s лист.jpg t… | r от до [шаг сдвиг]
from kash import *
import wave
size(1920,1080);W,H=1920,1080;F.W,F.H=W,H
LS={1:.6,2:7.2,3:9.85,4:12.3,5:14.9,6:17.6,7:20.2,8:25.0,9:27.2,10:32.7,11:34.6,12:40.4,13:45.7,14:48.5,15:51.6,16:57.7,17:58.75,18:62.0,19:64.4,20:67.2,21:70.5,22:75.0}
TB,TC,TD,TF,TE,TG,TH,TEND=6.5,24.5,28.9,41.7,44.5,60.4,72.0,79.5       # фото, шахта, коридор, снимок крупно, стена, лампы, погоня
from golos import voice
ENV={};DUR_={};WHO={}
for n_ in LS: WHO[n_],ENV[n_],DUR_[n_]=voice(n_)
def amp(n,t):
    k=t-LS[n]
    if k<0 or k>DUR_[n]: return 0.
    q=k*30;i=int(q);E_=ENV[n];return float(E_[min(i,len(E_)-1)])
def cur(t):                                                        # какая реплика звучит
    for n in LS:
        if LS[n]-.05<=t<=LS[n]+DUR_[n]+.05: return n
    return None
ALL=('us','ru','gb','de','it','eg','jp','in','au','br');PH={n:i*1.37 for i,n in enumerate(ALL)}
SMILE=dict(CALM,mc=.06,mw=.22);FLAT=dict(CALM,mc=-.02,mw=.18);SURP=dict(CALM,U=.25,D=.22,ps=.09,by=-.42)
BASE=dict(us=dict(CALM,mc=.07,mw=.24),ru=dict(FLAT,bt=.04),gb=dict(SMILE,mw=.17),de=dict(FLAT,bt=.04,by=-.30),it=SMILE,eg=dict(FLAT,lid=.6,mc=.02),jp=dict(CALM,mw=.13,mc=.02),au=dict(SMILE,lid=.6),br=SMILE)
BASE['in']=dict(SMILE,mw=.26)
def say(g,n,t):                                                    # рот по громкости голоса
    c=cur(t)
    if c is None or WHO[c]!=n: return g
    a=amp(c,t);a=0 if a<.10 else round(a*4)/4;g=dict(g);grin=g.get('cl',0)>.2
    g['cu']=-.03*a if grin else -.02-.05*a;g['cl']=(.10 if grin else .025)+(.24 if grin else .23)*a;g['te']=.07 if a>.2 else (.05 if grin else 0);g['to']=.38;g['mw']=g.get('mw',.2)*(1.02 if grin else .95)-.03*(a>.8);g['mc']=g.get('mc',0)*(.9 if grin else .4);return g
def blink(g,n,t):
    p=2.7+.35*(ALL.index(n)%5);u=(t+PH[n])%p
    if u<.16 and g.get('ps',.1)>.06: k=1-abs(u-.08)/.08;g=dict(g);g['U']=g['U']*(1-k)-g['D']*.85*k
    return g
def look(n,t,X):                                                   # все смотрят на того, кто говорит. X — {страна: x}
    pr=tg=0.;t0=-9
    for l in LS:
        if WHO[l] in X and LS[l]<=t: pr=tg;t0=LS[l];q=X[WHO[l]]-X[n];tg=0. if WHO[l]==n else math.copysign(min(.62,.16+abs(q)*.13),q)
    return pr+(tg-pr)*ease((t-t0-.05*(ALL.index(n)%5))/.30)
def idle(n,t): return .035*math.sin(t*1.9+PH[n])+.02*math.sin(t*3.3+PH[n]*2),.018*math.sin(t*3.1+PH[n])
def bob(n,t):                                                      # говорящий подпрыгивает на ударных слогах
    c=cur(t);return .07*amp(c,t) if c and WHO[c]==n else 0.
def jmp(t,a,v,g=11.): u=t-a;return max(0.,v*u-.5*g*u*u) if u>0 else 0.
def sqj(t,a,v,g=11.):
    T=2*v/g;s=.18*math.sin(math.pi*cl((t-a+.2)/.22)) if a-.2<t<a+.02 else 0.
    return s+(.24*math.exp(-(t-a-T)*8)*math.cos((t-a-T)*16) if t>a+T else 0)
_S={}
def st(key_,n,pos,T,**kw):                                         # одежда-пружины на сцену
    if (key_,n) not in _S: _S[key_,n]=sim(pos,n,T,**kw)
    return _S[key_,n]
def UPS(u,k=0.,w=0.): d={q:w*math.sin(k+i) for i,q in enumerate(('hat','hatb','p0','p1','p2','p3','p4','p5','p6','puch','k0','k1','ur'))};d.update(up=u,wy=-3.5,k0=1.1+w*math.sin(k*1.7),k1=.9+w*math.sin(k*1.3));return d
def ball(bg,n,g,i,X,Y,r,h=0,sq=0,rot=0,S=None,dark=0.,t=None,hand=0.,shade=.55):
    t=i/30 if t is None else t;g=blink(say(g,n,t),n,t);return OD_.odet(bg,n,g,i,X,Y,r,h,cl(sq,-.25,.6),rot,S,dark=dark,hand=hand,shade=shade)
def light(bg,k): return cv2.convertScaleAbs(bg,alpha=k) if k!=1 else bg
def fade(bg,k,c=0): return cv2.addWeighted(bg,1-k,np.full_like(bg,c),k,0) if k>.002 else bg
def im_(f):
    if 'e/'+f not in F._I: F._I['e/'+f]=cv2.resize(cv2.imread(Z+'e/'+f),(1920,1080),interpolation=cv2.INTER_AREA)[...,::-1].copy()
    return F._I['e/'+f]
# ---------- А. пустой коридор, рассказчик
def scA(t,i):
    fl=1.-.35*max(0,1-abs(t-1.7)/.07)-.5*max(0,1-abs(t-1.95)/.09)-.4*max(0,1-abs(t-4.05)/.08);C=HC().view(1.0+.075*t,960,540+14*t);bg=C.bg(im_('komnaty_t.jpg') if t<4.1 else im_('komnaty_tt.jpg'));bg=light(bg,fl)
    e=ease((t-4.9)/.25)*(1-max(0,1-abs(t-5.6)/.08))
    if e>.02: s,c=surf();X,Y,m=C.P(0,15,1.7);shadow(c,X,Y,m*.9,t,0,e,0,(0,.1),body=0);bg=lay(bg,s)
    return fade(vign(bg,.75),max(1-ease(t/.5),ease((t-6.25)/.22)))
# ---------- Б. общая фотография на лугу
hm=lambda x,y:-.05+max(0,y+.3)*.075
PB={'it':(-2.62,.55),'gb':(-1.32,.55),'us':(0.,.45),'au':(2.62,.55),'ru':(-2.95,2.6),'de':(-1.0,2.7),'br':(-1.9,3.0),'jp':(.80,2.5),'in':(1.85,2.9),'eg':(2.85,2.5)};RB={n:.47 for n in ALL};RB.update(us=.50,jp=.42,ru=.52)
HOLE,DROP=22.95,23.65
def mB(n,t):                                                       # x,y,h,sq,rot,yaw в метрах
    x,y=PB[n];ro,s=idle(n,t);h=0.;yw=look(n,t,{k:v[0] for k,v in PB.items()}) if t<LS[7]+.9 else 0.
    if n=='us':
        k=ease((t-6.75)/1.0);x=-6.2+6.2*k;h=.55*abs(math.sin(math.pi*min(3,3*(t-6.75)/1.0))) if 6.75<t<7.75 else 0;ro+=.35*(1-k);yw=.5*(1-k)+(0 if t<8 else yw*.8);h+=jmp(t,8.35,1.9)+jmp(t,21.25,2.2);s+=sqj(t,8.35,1.9)+sqj(t,21.25,2.2)
    push=math.exp(-max(0,t-7.5)*3)*math.sin(max(0,t-7.5)*9) if t>7.5 else 0
    if n=='gb': x-=.55*push*.8;ro-=.45*push;h+=jmp(t,9.9,1.4);s+=sqj(t,9.9,1.4)
    if n in('br','de','it'): x-=.16*push;ro-=.22*push
    if n in('br','jp'): h+=jmp(t,7.55+.1*(n=='jp'),1.2)
    if n=='it': w=1 if 12.4<t<14.6 else 0;ro+=.13*math.sin(t*19)*w;h+=.05*abs(math.sin(t*19))*w+jmp(t,12.3,2.1);s+=sqj(t,12.3,2.1)
    if n=='de':                                                    # выскакивает вперёд, чтобы всех поторопить
        k=ease((t-14.62)/.36)*(1-ease((t-17.35)/.40));x+=(-.66-x)*k;y+=(-.55-y)*k;h+=.75*math.sin(math.pi*cl((t-14.62)/.36))+.7*math.sin(math.pi*cl((t-17.35)/.40))+jmp(t,15.8,1.2)*(t<17.3)+jmp(t,16.5,1.2)*(t<17.3);s+=.22*math.exp(-max(0,t-14.98)*9)*(t>14.98);yw=0. if .2<k else yw
    if n=='au': yw=yw if t<17.4 else key(t,(17.4,yw),(17.75,-.62),(19.6,-.62),(20.1,-.35),(20.9,0));ro-=.12*ease((t-17.6)/.4)*(1-ease((t-20.2)/.4))
    if n not in('us','au') and t>21.7: h+=jmp(t,21.75+.06*(ALL.index(n)%4),.9)
    return x,y,h,s,ro,yw
def fB(n,t):
    g=BASE[n]
    if n=='us': g=fseq(t,(0,0,dict(GRIN,cl=.26)),(9.9,.2,BASE[n]),(17.8,.25,dict(FLAT,bt=.05)),(20.2,.2,GRIN))
    if n=='gb': g=fseq(t,(0,0,g),(7.55,.12,SCARE),(8.6,.3,dict(WORRY,bt=.10,mc=-.06)),(12.3,.4,BASE[n]))
    if n=='it': g=fseq(t,(0,0,g),(12.2,.15,dict(WORRY,U=.25)),(14.8,.3,BASE[n]))
    if n=='de': g=fseq(t,(0,0,g),(14.8,.2,dict(FLAT,bt=.14,by=-.27,mc=-.06)),(17.6,.3,BASE[n]))
    if n=='au': g=fseq(t,(0,0,g),(17.5,.25,dict(SURP,bt=-.08,mc=-.05,mw=.16)),(20.6,.4,dict(BASE[n],mc=.0)))
    if n in('br','jp','in') and 7.5<t<8.4: g=fseq(t,(0,0,g),(7.5,.1,SURP))
    if t>21.55: g=mix(g,dict(GRIN,mw={'gb':.24,'jp':.22,'ru':.20,'eg':.26,'de':.28}.get(n,.36),cl={'gb':.12,'jp':.13,'ru':.10,'eg':.14,'de':.17}.get(n,.28),to=.3,by=-.36),ease((t-21.55)/.2)) if n!='ru' else dict(FLAT,mc=.03,te=0)
    if t>HOLE+.12: d=ease((t-HOLE-.12-.02*ALL.index(n))/.15);g=mix(g,(SCARE,WIDE,ARC)[ALL.index(n)%3] if n!='ru' else SURP,d);g['py']=.9*d
    return g
def group(t,i,C,free=0):
    ph=im_('polyana.jpg');bg=C.bg(ph)
    if t>HOLE:                                                     # пола больше нет
        k=ease((t-HOLE)/.10);P=[C.P(x,y,hm(x,y))[:2] for x,y in((-5.2*k,3.6),(5.2*k,3.6),(4.6*k,-1.7),(-4.6*k,-1.7))];s,c=surf();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();g=cairo.LinearGradient(0,P[0][1],0,P[0][1]+420);g.add_color_stop_rgb(0,.42,.32,.08);g.add_color_stop_rgb(.25,.13,.10,.03);g.add_color_stop_rgb(1,.02,.016,.01);c.set_source(g);c.fill_preserve();c.set_source_rgb(.20,.14,.05);c.set_line_width(9);c.stroke();bg=lay(bg,s)
    for n in sorted(ALL,key=lambda q:-mB(q,t)[1]):
        x,y,h,s,ro,yw=mB(n,t);r=RB[n];X,Y,m=C.P(x,y,hm(x,y));f=lambda q,n=n,r=r:(lambda v:(v[0]/r,v[2]/r,v[4],v[5]))(mB(n,q+TB));S=st('B',n,f,18.2)(t-TB) if t<DROP else None;sh_=.55
        if t>HOLE: sh_=0
        if t>DROP+.03*(ALL.index(n)%4): u=t-DROP-.03*(ALL.index(n)%4);h-=9*u*u;S=UPS(min(1.1,u*2.4),PH[n]+t*9,.3);ro+=.5*u*(1 if ALL.index(n)%2 else -1)
        if t<TB+.02 and 0: continue
        bg=ball(bg,n,dict(fB(n,t),yaw=yw,px=cl(yw*1.1,-.8,.8)),i,X,Y,r*m,h*m,s+bob(n,t)*.35,ro,S,shade=sh_)
        if h==0 or 1: pass
    return bg
def tripod(bg,t):                                                  # спинка фотоаппарата в углу, лампочка мигает всё чаще
    s,c=surf();c.translate(150,905+3*math.sin(t*2));c.scale(.92,.92);c.set_source_rgb(.05,.05,.06);c.set_line_cap(1);c.set_line_width(20)
    for d in(-150,-10,140): c.move_to(0,90);c.line_to(d,420);c.stroke()
    def rr(x,y,w,h,r): c.new_sub_path();c.arc(x+w-r,y+r,r,-1.57,0);c.arc(x+w-r,y+h-r,r,0,1.57);c.arc(x+r,y+h-r,r,1.57,3.14);c.arc(x+r,y+r,r,3.14,4.71);c.close_path()
    rr(-150,-110,300,205,30);c.set_source_rgb(.09,.09,.105);c.fill();rr(-62,-158,124,66,16);c.fill();rr(-112,-74,186,132,10);c.set_source_rgb(.30,.44,.36);c.fill()
    c.save();rr(-112,-74,186,132,10);c.clip();c.set_source_rgb(.35,.60,.24);c.rectangle(-112,0,186,60);c.fill()
    for q in range(9): col=((.8,.2,.2),(.2,.3,.8),(.9,.9,.9),(.2,.6,.3),(.9,.7,.2))[q%5];c.set_source_rgb(*col);c.arc(-100+q*19+(18 if q>5 else 0),6+10*(q%2),9,0,7);c.fill()
    c.restore();f=1.2 if t<20 else 2+3*(t-20);on=math.sin(t*f*6.28)>0;c.arc(112,-66,13,0,7);c.set_source_rgb(*((1,.10,.06) if on else (.25,.03,.03)));c.fill()
    if on: g=cairo.RadialGradient(112,-66,6,112,-66,52);g.add_color_stop_rgba(0,1,.2,.1,.6);g.add_color_stop_rgba(1,1,.1,.05,0);c.set_source(g);c.arc(112,-66,52,0,7);c.fill()
    rr(94,-28,38,70,10);c.set_source_rgb(.17,.17,.19);c.fill();return lay(bg,s)
def scB(t,i):
    z=key(t,(6.5,1.02),(9.6,1.08),(9.95,1.38),(12.1,1.42),(12.4,1.50),(14.7,1.55),(15.0,1.36),(17.3,1.42),(17.7,1.50),(20.0,1.62),(20.3,1.10),(22.6,1.04),(24.4,1.10));cx=key(t,(6.5,960),(9.6,930),(9.95,760),(12.1,740),(12.4,470),(14.7,460),(15.0,745),(17.3,745),(17.7,1330),(20.0,1360),(20.3,980),(24.4,960));cy=key(t,(6.5,560),(9.6,610),(9.95,690),(20.0,700),(20.3,600),(24.4,640))
    a=sh(t,7.52,14,7);b=sh(t,HOLE,16,5);C=HC().view(z,cx,cy,a[0]+b[0],a[1]+b[1]);bg=group(t,i,C)
    if t>20.2 or t<9.7: bg=tripod(bg,t)
    f=ease((t-22.42)/.04)*(1-ease((t-22.52)/.42)) if t>22.4 else 0
    return fade(fade(vign(bg,.25),f,255),max(1-ease((t-6.5)/.2),ease((t-24.3)/.2)))
# ---------- В. шахта: взгляд вниз, стены летят навстречу
_y,_x=np.mgrid[0:540,0:960].astype(np.float32);_T=[None]
def scC(t,i):
    u=t-TC
    if _T[0] is None: w=cv2.imread(Z+'tex/wall.png')[...,::-1];_T[0]=cv2.resize(w,(512,512),interpolation=cv2.INTER_AREA)
    an=.30*math.sin(u*.9)+.12*u;cxx=480+46*math.sin(u*1.7);cyy=270+34*math.cos(u*1.3);x=_x-cxx;y=_y-cyy;c_,s_=math.cos(an),math.sin(an);x,y=x*c_-y*s_,x*s_+y*c_;ax,ay=abs(x),abs(y);M=np.maximum(np.maximum(ax,ay),1.);D=300*2.2/M;uu=np.where(ax>ay,y,x)/M*2.2;vv=D*1.0+u*15.
    I=cv2.remap(_T[0],((uu*.42+.5+(ax>ay)*.31)%1*511).astype(np.float32),((vv*.42)%1*511).astype(np.float32),cv2.INTER_LINEAR).astype(np.float32);sh_=np.exp(-np.maximum(0,D-2.)*.20)*(.72+.28*(ax>ay));fr_=(vv/7.)%1;lm=((fr_<.13)&(abs(uu)<.55)).astype(np.float32);gl_=np.exp(-((fr_-.065)/.10)**2)*.55;lm=cv2.GaussianBlur(lm,(0,0),2.2)
    bd=((abs(uu)>2.12)).astype(np.float32)*.5;I=I*(sh_*(.95+gl_)*(1-bd))[...,None]+(lm*np.minimum(1,sh_*1.5))[...,None]*np.array([255,244,205],np.float32);bg=cv2.resize(np.clip(I,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
    s,c=surf();rn=random.Random(5);c.set_line_cap(1)               # струи воздуха
    for k in range(34):
        a_=rn.random()*6.28;p=(u*(1.1+rn.random())+rn.random())%1;r0=120+1000*p*p;l=60+240*p;c.set_line_width(1.5+4*p);c.set_source_rgba(1,.97,.85,.28*math.sin(math.pi*p));X,Y=cxx*2,cyy*2;c.move_to(X+math.cos(a_)*r0,Y+math.sin(a_)*r0);c.line_to(X+math.cos(a_)*(r0+l),Y+math.sin(a_)*(r0+l));c.stroke()
    bg=lay(bg,s);kI=ease((t-24.75)/.35)*(1-ease((t-26.75)/.35));kR=ease((t-26.85)/.35)
    P=[('de',430,300,86),('it',1490,300,92),('eg',960,220,80),('jp',240,620,92),('gb',1700,640,98),('br',600,820,112),('us',1330,860,122),('au',960,960,100),('ru',760,520,96),('in',1180,560,98)]
    for q,(n,x,y,r) in enumerate(P):
        f=1.
        if n=='in': x+=(960-x)*kI;y+=(640-y)*kI;f=1+1.25*kI
        if n=='ru': x+=(960-x)*kR;y+=(640-y)*kR;f=1+1.4*kR
        x+=46*math.sin(u*2.1+PH[n]);y+=38*math.sin(u*2.6+PH[n]*1.7);P[q]=(n,x,y,r*f)
    for n,x,y,r in sorted(P,key=lambda q:q[3]):
        ro=(.9*math.sin(u*2.4+PH[n])+(.0 if n in('in','ru') else (u*(2.2 if ALL.index(n)%2 else -2.)*(ALL.index(n)%3==0))));g={'ru':dict(FLAT,lid=.5,mc=0),'us':WIDE,'gb':ARC,'de':SCARE,'it':WIDE,'eg':dict(SURP,mc=-.04),'jp':ARC,'au':SCARE,'br':SCARE,'in':dict(WIDE,by=-.44)}[n]
        if n=='ru': ro=.05*math.sin(u*2)
        if n=='in': ro*=.3
        bg=ball(bg,n,dict(g,yaw=.35*math.sin(u*1.8+PH[n])*(n!='ru'),py=.3),i,x,y+r,r,0,-.05,ro,UPS(.5+.22*math.sin(u*7+PH[n]),PH[n]+u*8,.35),shade=0)
    return fade(vign(bg,.8),max(1-ease((t-TC)/.15),ease((t-28.72)/.14)))
# ---------- Г. жёлтый коридор
def kivi0(bg,C,t):                                                  # спрятанная птичка на фотоаппарате
    a=(t%7.)-5;h=8*abs(math.sin(a*8)) if 0<a<.8 else 0;X,Y=C.T(1376,508-h);k=.15*C.z;sd=-1 if (t//3.5)%2 else 1;return paste(bg,OD['kivi'],np.array([[k*sd,0,X-k*sd*172],[0,k,Y-k*250]]))
PD={'it':(-2.55,.35),'eg':(-1.38,.62),'us':(-.15,.25),'jp':(1.02,.35),'au':(2.75,.55),'br':(1.75,1.9),'gb':(-2.05,2.2),'de':(-.85,2.5),'ru':(.40,2.7),'in':(2.75,2.9)};LT={'de':29.35,'gb':29.6,'eg':29.75,'ru':30.0,'it':30.2,'jp':30.45,'in':30.6,'au':30.85,'br':31.05,'us':31.45};FT=math.sqrt(2*3.9/15)
def mD(n,t):
    x,y=PD[n];ro,s=idle(n,t);b=bounce(t,LT[n],3.9)
    if b is None: return x,y,9.,0,0,0
    T=LT[n]+FT;w=ease((t-T-.8)/.6);ro=ro*w+(1-ease((t-LT[n])/FT))*1.6*(1 if x<0 else -1)+.22*math.exp(-max(0,t-T)*2.2)*math.sin((t-T)*11)*(t>T);yw=look(n,t,{k:v[0] for k,v in PD.items()})*w+.4*math.sin(t*1.7+PH[n])*w*(t<34.5);h=b[0];q=b[1]+s*w
    if n=='jp': yw=yw if t<39 else key(t,(39,yw),(39.4,0),(41.7,0));h+=jmp(t,39.75,2.6);q+=sqj(t,39.75,2.6)
    if n=='br': h+=jmp(t,32.7,1.2);q+=sqj(t,32.7,1.2)
    return x,y,h,q,ro,yw
def photo_xy(t):                                                   # снимок планирует к Японии: x,z в метрах и наклон
    k=cl((t-37.9)/2.35);return 1.02+1.5*math.sin(k*9.2)*(1-k),3.7-2.55*k,.7*math.sin(k*9.2+1.2)*(1-k*.8)
_PH=[None]
def snimok():                                                      # сам снимок: кадр вспышки, США в центре, место рядом с Австралией пустое
    if _PH[0] is None:
        f=FC+'snimok.png'
        if not os.path.exists(f):
            C=HC().view(1.13,985,620);b=group(22.40,672,C);b=b[60:1050,0:1920];w=1500;b=cv2.resize(b,(w,int(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA);b=np.clip(b.astype(np.float32)*np.array([1.05,1.0,.90])+8,0,255).astype(np.uint8);p=np.full((b.shape[0]+190,w+90,3),(250,247,236),np.uint8);p[45:45+b.shape[0],45:45+w]=b;cv2.imwrite(f+f'.{os.getpid()}.png',p[...,::-1]);os.replace(f+f'.{os.getpid()}.png',f)
        p=cv2.imread(f)[...,::-1].astype(np.float32)/255;_PH[0]=np.dstack([p,np.ones(p.shape[:2],np.float32)])
    return _PH[0]
def stick(bg,im,cx,cy,w,an,sy=1.): k=w/im.shape[1];c,s=math.cos(an),math.sin(an);B=np.array([[c*k,-s*k*sy],[s*k,c*k*sy]]);return paste(bg,im,np.c_[B,np.array([cx,cy])-B@[im.shape[1]/2,im.shape[0]/2]])
def scD(t,i):
    q=[sh(t,LT[n]+FT,10 if n!='us' else 26,9) for n in ALL];z=key(t,(28.9,1.0),(31.4,1.03),(32.5,1.12),(34.3,1.16),(34.75,1.75),(39.0,1.80),(39.4,1.45),(41.7,1.62));cx=key(t,(28.9,960),(34.3,960),(34.75,640),(39.0,640),(39.4,1190),(41.7,1215));cy=key(t,(28.9,540),(32.5,640),(34.3,650),(34.75,740),(39.0,735),(39.4,640),(41.7,700))
    C=HC().view(z,cx,cy,sum(a[0] for a in q),sum(a[1] for a in q));bg=kivi0(C.bg(im_('komnaty.jpg')),C,t);bg=light(bg,1-.18*max(0,1-abs(t-32.2)/.07)-.12*max(0,1-abs(t-36.6)/.08))
    for n in sorted(ALL,key=lambda q:-PD[q][1]):
        x,y,h,s,ro,yw=mD(n,t)
        if h>8: continue
        r=RB[n];X,Y,m=C.P(x,y,0);T=LT[n]+FT;f=lambda v,n=n,r=r:(lambda w:(w[0]/r,min(3.9,w[2])/r,w[4],w[5]))(mD(n,v+TD));S=st('D',n,f,13.)(t-TD) if t>T else UPS(.7,PH[n]+t*9,.3)
        g=fseq(t,(0,0,(WIDE,SCARE,ARC)[ALL.index(n)%3] if n!='ru' else FLAT),(T+.05,.12,DIZZY if n!='ru' else dict(FLAT,mc=-.03)),(T+1.35+.1*(ALL.index(n)%4),.35,dict(BASE[n],mc=-.04) if n in('us','ru','de','eg') else WORRY),(39.2,.4,BASE[n] if n in('jp','au','us') else dict(CALM,mc=-.03)))
        if n=='br' and 32.6<t<34.5: g=dict(WORRY,U=.24)
        if n=='eg' and 34.5<t<39.4: g=dict(FLAT,lid=.8,by=-.36,mc=-.05,mw=.2)
        if n=='jp' and t>39: g=fseq(t,(0,0,g),(39.1,.25,dict(SURP,py=-.7)),(40.35,.2,dict(SMILE,py=.6)))
        px=cl(yw*1.1,-.8,.8);bg=ball(bg,n,dict(g,yaw=yw,px=px),i,X,Y,r*m,(h+bob(n,t)*.5)*m,s+bob(n,t)*.3,ro,S)
        if n=='jp' and t>=40.22:                                   # держит снимок перед собой
            hh=(h+.10)*m;bg=stick(bg,snimok(),X,Y-hh-r*m*.42,r*m*1.5,.04*math.sin(t*2));bg=hands(bg,X,Y-hh-r*m*.42,r*m*.78,r*m/280*.72)
    if 37.9<t<40.22: x,zz,an=photo_xy(t);X,Y,m=C.P(x,.30,zz);bg=stick(bg,snimok(),X,Y,.72*m,an,.35+.65*abs(math.cos(an*1.6)))
    s,c=surf();rn=random.Random(3)                                 # пыль после падения
    for n in ALL:
        u=t-LT[n]-FT
        if 0<u<1.1:
            X,Y,m=C.P(*PD[n],0)
            for k in range(9): a=rn.random()*3.14;d=(.45+.9*(1-math.exp(-u*3)))*m*(.6+.5*rn.random());c.set_source_rgba(.93,.84,.58,.15*(1-u/1.1));c.arc(X+math.cos(a)*d*1.2,Y-math.sin(a)*d*.35-u*18,m*(.06+.16*u)*(.6+rn.random()),0,7);c.fill()
    return fade(vign(lay(bg,s),.45),1-ease((t-TD)/.12))
def hands(bg,X,Y,w,k):
    for sd in(-1,1): B=np.array([[k*sd,0],[0,k]])@np.array([[0,1.],[-1.,0]]);bg=paste(bg,OD['hvat'],np.c_[B,np.array([X+sd*w,Y+w*.18])-B@[100,126]])
    return bg
def scF(t,i):                                                      # снимок во весь экран
    u=t-TF;C=HC().view(1.6,1150,640);bg=cv2.GaussianBlur(cv2.resize(C.bg(im_('komnaty.jpg')),(480,270)),(0,0),6);bg=light(cv2.resize(bg,(W,H)),.62);z=key(u,(0,1.0),(.9,1.03),(2.4,1.42));an=.03*math.sin(u*2)-.03;p=snimok();w=1330*z;k=w/p.shape[1];C2=HC().view(1.13,985,620);gx,gy=C2.P(1.30,.55,.45)[:2];gx=45+gx*1500/1920;gy=45+(gy-60)*1500/1920;foc=ease((u-.8)/1.4);cx=960-(gx-p.shape[1]/2)*k*foc*.75;cy=520-(gy-p.shape[0]/2)*k*foc*.6
    bg=stick(bg,p,cx,cy,w,an);bg=hands(bg,cx,cy+60*z,w*.5+2,1.25*z);return fade(vign(bg,.5),0)
# ---------- Д. стена с надписью
_WL=[None,None]
LET.update({'R':[[(0,0),(.02,1)],[(0,0),(.5,.12),(.45,.45),(.03,.5)],[(.2,.5),(.58,1)]],'U':[[(0,0),(.05,.8),(.3,1),(.55,.8),(.56,0)]]})
V_=lambda x,y,zz:(2880+192*x,540-192*((zz-1.42)*.969+y*.248))
def stena(txt):
    k=int(txt)
    if _WL[k] is None:
        I=cv2.resize(cv2.imread(Z+'e/stena.jpg'),(5760,1080))[...,::-1].copy()
        if txt:
            s=cairo.ImageSurface(cairo.FORMAT_ARGB32,5760,1080);c=cairo.Context(s);c.set_line_cap(cairo.LINE_CAP_ROUND);rn=random.Random(3);x,y=V_(-4.95,.97,2.92);scrawl(c,"DON'T",x,y,128,rn);x,y=V_(-.10,.97,2.92);scrawl(c,"LOOK BACK",x,y,128,rn);a=np.frombuffer(s.get_data(),np.uint8).reshape(1080,5760,4).astype(np.float32);I=np.clip(I*(1-a[...,3:]/255)+a[...,[2,1,0]],0,255).astype(np.uint8)
        _WL[k]=I
    return _WL[k]
def side(t,I,cx,cy,z,sx=0,sy=0):
    cx=cl(cx,960/z,5760-960/z);cy=cl(cy,540/z,1080-540/z);T=lambda X,Y:((X-cx)*z+960+sx,(Y-cy)*z+540+sy);x0=max(0,int(cx-960/z)-12);x1=min(5760,int(cx+960/z)+13);a,b=T(x0,0);return cv2.warpAffine(I[:,x0:x1],np.float32([[z,0,a],[0,z,b]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),T
PE={'it':(-4.25,-1.5),'de':(-3.5,-.6),'gb':(-2.65,-1.5),'jp':(-1.2,-1.35),'eg':(.45,-.6),'us':(1.15,-1.6),'ru':(1.65,-.55),'br':(2.45,-1.5),'in':(3.35,-.65),'au':(4.25,-1.45)}
def mE(n,t):
    x,y=PE[n];ro,s=idle(n,t);yw=look(n,t,{k:v[0] for k,v in PE.items()});h=0.;pi=0.
    u=ease((t-44.55-.05*(ALL.index(n)%5))/.9);x-=2.2*(1-u);h+=.28*abs(math.sin(u*math.pi*2.5))*(1-u*.3)*(u<1);up=ease((t-45.3)/.3)*(1-ease((t-48.6-.06*(ALL.index(n)%5))/.3));pi=-.24*up;yw*=(1-up)
    if n=='jp': k=ease((t-48.4)/.4)*(1-ease((t-51.55)/.18));pi-=.24*k;h+=jmp(t,48.45,1.5)+jmp(t,49.9,2.0);s+=sqj(t,48.45,1.5)+sqj(t,49.9,2.0);x-=.35*k;q=ease((t-51.6)/.25);x-=.75*q;ro-=.5*math.sin(math.pi*cl((t-51.6)/.5))
    if n=='us': k=ease((t-51.35)/.35);x-=1.8*k;h+=.35*math.sin(math.pi*cl((t-51.35)/.35))+jmp(t,55.0,2.0)+jmp(t,56.35,2.6)+jmp(t,58.75,3.0);s+=sqj(t,55.,2.)+sqj(t,56.35,2.6)+sqj(t,58.75,3.0)
    if n in('gb','br','ru','in') and t>58.9: h+=jmp(t,58.95+.08*ALL.index(n)%.3,1.)
    if n=='de': h+=jmp(t,57.7,1.1);s+=sqj(t,57.7,1.1)
    return x,y,h,s,ro,yw,pi
def hud(bg,t,k=1.):                                                # десять лампочек-жизней
    for j,n in enumerate(ALL):
        e=k*cl((t-HT-.07*j)/.12)
        if e<=0: continue
        e2=e*(1+.35*math.sin(math.pi*cl((t-HT-.07*j)/.28)));X,Y=74+j*78,66;s,c=surf();r=30*e2;g=cairo.RadialGradient(X,Y,r*.5,X,Y,r*1.75);g.add_color_stop_rgba(0,1,.86,.45,.75);g.add_color_stop_rgba(1,1,.80,.35,0);c.set_source(g);c.arc(X,Y,r*1.75,0,7);c.fill();c.set_source_rgb(.16,.13,.09);c.arc(X,Y,r+4,0,7);c.fill();c.rectangle(X-9*e2,Y-r-15*e2,18*e2,15*e2);c.fill();bg=lay(bg,s);im,R_,S_=fsprite(n,dict(CALM,mc=.05,mw=.2,yaw=0.,pitch=0.),0,0,True);q=r*.94/R_;bg=paste(bg,im,np.array([[q,0,X-q*S_/2],[0,q,Y-q*S_/2]]))
    return bg
HT=56.6
def scE(t,i):
    cx=2880+192*key(t,(44.5,-2.4),(45.6,-1.6),(47.9,1.3),(48.35,-1.2),(51.4,-1.3),(51.8,-.7),(56.3,-.32),(57.5,-.3),(57.75,-3.2),(58.6,-3.2),(58.85,-.25),(60.4,-.25));z=key(t,(44.5,1.12),(45.6,1.26),(47.9,1.26),(48.35,1.40),(51.4,1.50),(51.8,1.35),(54.9,1.42),(56.3,1.02),(57.5,1.02),(57.75,1.75),(58.6,1.78),(58.85,1.02),(60.4,1.0));cy=key(t,(44.5,560),(45.6,455),(47.9,455),(48.35,485),(51.4,480),(51.8,620),(56.3,555),(57.5,555),(57.75,690),(58.6,690),(58.85,545),(60.4,540));a=sh(t,51.62,13,8);bg,T=side(t,stena(1),cx,cy,z,*a)
    for n in sorted(ALL,key=lambda q:-PE[q][1]):
        x,y,h,s,ro,yw,pi=mE(n,t);r=RB[n];X,Y=T(*V_(x,y,0));m=192*z;f=lambda v,n=n,r=r:(lambda w:(w[0]/r,w[2]/r,w[4],w[5]))(mE(n,v+TE));S=st('E',n,f,16.2,cap=.35)(t-TE);g=fseq(t,(0,0,dict(CALM,mc=-.02,mw=.17)),(45.4,.3,dict(SURP,mc=-.03)),(48.7,.3,dict(BASE[n],mc=-.02)))
        if n=='gb': g=fseq(t,(0,0,g),(45.6,.2,WORRY),(49,.4,dict(CALM,mc=-.05)))
        if n=='jp': g=fseq(t,(0,0,g),(48.4,.2,dict(SURP,mw=.13)),(51.6,.1,SCARE),(52.4,.3,dict(FLAT,mc=-.06,mw=.13)))
        if n=='us': g=fseq(t,(0,0,g),(51.3,.2,dict(FLAT,bt=.06,lid=.5)),(54.0,.2,dict(GRIN,cl=.24)),(57.7,.2,BASE[n]),(58.7,.1,LAUGH))
        if n=='de': g=fseq(t,(0,0,g),(57.4,.2,dict(WORRY,U=.25)))
        if t>56.4 and n in('au','br','in','it'): g=mix(g,SMILE,ease((t-56.4)/.4))
        bg=ball(bg,n,dict(g,yaw=yw,pitch=.02+pi,px=cl(yw*1.1,-.8,.8),py=.2-1.0*(pi<-.2)),i,X,Y,r*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S)
    return hud(vign(bg,.4),t)
# ---------- Е. лампы гаснут
PG={'us':(-.95,.35),'in':(-2.35,.65),'au':(2.45,.6),'it':(-3.15,2.5),'br':(1.05,.9),'jp':(-1.75,2.8),'gb':(2.85,2.5),'de':(-.35,3.1),'ru':(.55,3.2),'eg':(1.75,3.2)}
L1,L2,L3,EY=61.35,63.85,65.35,66.35;JR=70.55
def mG(n,t):
    x,y=PG[n];ro,s=idle(n,t);yw=look(n,t,{k:v[0] for k,v in PG.items()});h=0.;tr=ease((t-65.4)/.5)
    if n=='in': yw=key(t,(60,0),(61.45,0),(61.7,1.15),(62.15,.55),(64.,.45),(64.4,.3)) if t<66 else yw
    if t>61.5 and n!='in': yw+=.0
    if n=='au': yw=yw if t<66.5 else key(t,(66.5,yw),(66.85,-1.25),(69.6,-1.2),(69.9,0))
    ro+=.010*math.sin(t*46+PH[n]*5)*tr;k=.045*(ALL.index(n)%5)
    if t>L2 and t<65: h+=jmp(t,L2+.1+k,1.0);s+=sqj(t,L2+.1+k,1.)
    if t>JR: h+=jmp(t,JR+k,3.0);s+=sqj(t,JR+k,3.0);run=ease((t-JR-.55-k)/.75);sd=1 if x>=0 else -1;x+=sd*1.6*run;y-=3.4*run;h+=.35*abs(math.sin((t-JR)*13+PH[n]))*(run>0)
    return x,y,h,s,ro,yw
def scG(t,i):
    fk=lambda q:1. if t<q else (0. if t>q+.42 else float(math.sin((t-q)*72)>.2));I='komnaty.jpg' if fk(L1)>.5 else ('komnaty_t.jpg' if fk(L3)>.5 else 'komnaty_tt.jpg');a=[sh(t,q,k,8) for q,k in((L1,4),(L2,6),(L3,9),(70.0,16),(JR,16))]
    z=key(t,(60.4,1.05),(61.5,1.05),(61.9,1.42),(63.7,1.46),(64.1,1.36),(65.3,1.40),(65.6,1.08),(66.9,1.12),(67.2,1.30),(69.6,1.42),(69.9,1.06),(71.9,1.10));cx=key(t,(60.4,960),(61.5,960),(61.9,480),(63.7,480),(64.1,1180),(65.3,1190),(65.6,960),(66.9,960),(67.2,1230),(69.6,1200),(69.9,960));cy=key(t,(60.4,560),(61.9,640),(65.3,650),(65.6,560),(66.9,560),(67.2,600),(69.6,610),(69.9,570));C=HC().view(z,cx,cy,sum(q[0] for q in a),sum(q[1] for q in a));bg=C.bg(im_(I))
    if L2-.02<t<L3: bg=light(bg,.86 if t>L2+.4 or math.sin((t-L2)*72)>0 else 1.)
    ey=ease((t-EY)/.35)*(1-max(0,1-abs(t-67.05)/.09))*(1-max(0,1-abs(t-68.9)/.08));gr=ease((t-69.75)/.25);d=key(t,(66,13.5),(69.6,12.5),(71.9,8.6))
    if t>66:
        s,c=surf();X,Y,m=C.P(0,d,2.45);g=cairo.RadialGradient(X,Y,m*1.2,X,Y,m*4.4);g.add_color_stop_rgba(0,0,0,0,ease((t-66)/.4));g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(X,Y,m*4.4,0,7);c.fill();shadow(c,X,Y,m,t,.30*ease((t-70.2)/.2),ey,gr,(0,.2),body=1. if t>69.5 else 0)
        if t>69.7:
            w=ease((t-69.7)/.6)
            for sg in(-1,1): p0=(X+sg*1.6*m,Y);p2=C.P(sg*3.2,d-1.5-3.*w,2.5)[:2];tubec(c,[p0,((p0[0]+p2[0])/2,p0[1]-1.6*m),p2],m*.17,m*.13);handc(c,*p2,-1.57+sg*.35,m*.42,.15,t)
        bg=lay(bg,s)
    for n in sorted(ALL,key=lambda q:-PG[q][1]):
        x,y,h,s,ro,yw=mG(n,t);y=max(y,-2.6);X,Y,m=C.P(x,y,0);r=RB[n];f=lambda v,n=n,r=r:(lambda w:(w[0]/r,w[2]/r,w[4],w[5]))(mG(n,v+TG));S=st('G',n,f,11.8,cap=.5)(t-TG);k=ALL.index(n)
        g=fseq(t,(0,0,dict(BASE[n])),(L1+.35+.06*(k%4),.25,dict(CALM,mc=-.04,mw=.17)),(L2+.1+.05*(k%4),.2,dict(WORRY,mc=-.07) if n!='ru' else FLAT),(L3+.15,.2,dict(WORRY,U=.25,ps=.075) if n!='ru' else FLAT),(69.95+.05*(k%3),.12,((SCARE,WIDE,ARC)[k%3]) if n!='ru' else SURP))
        if n=='us' and t<L1+2.4: g=BASE['us']
        if n=='us' and 70.4<t: g=WIDE
        if n=='in' and 61.6<t<64: g=dict(WORRY,U=.25,mc=-.05)
        if n=='au' and 67<t<69.9: g=dict(SCARE,cl=.10,cu=-.02,mw=.14,te=0,to=0)
        px=key(t,(0,0),(L1+.4,0),(L1+.6,.9 if x<0 else -.9),(63.8,.9 if x<0 else -.9),(64.1,0)) if n not in('in','au') else (.8 if n=='in' and 61.6<t<63.9 else -.7*(yw<-.4))
        dk=.10*(t>L2)+.20*(t>L3+.2);bg=ball(bg,n,dict(g,yaw=yw,px=px if abs(px)>.05 else cl(yw,-.8,.8)),i,X,Y,r*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S,dark=dk)
    return hud(fade(vign(bg,.5+.3*(t>L3)),ease((t-71.8)/.2)),99)
# ---------- Ж. погоня
def scH(t,i):
    u=t-TH;zz=1.22;v0=4.1;lead=-9.85+v0*u+.9*ease((u-5.2)/1.6)*4;cam_=2880+192*(-9.6+v0*u);a=sh(t,72.9,8,1.2);bg,T=side(t,stena(1),cam_,600,zz,3*math.sin(t*37),3*math.cos(t*31))
    F_=[('us',3.7,-1.5),('it',2.6,-.6),('br',2.05,-1.75),('au',1.2,-.75),('in',.55,-1.8),('jp',-.15,-.65),('de',-.75,-1.6),('eg',-1.5,-.8),('gb',-2.2,-1.75),('ru',-3.0,-1.1)]
    edge=-13.15+v0*u+.35*math.sin(u*2.3)+3.2*ease((u-5.4)/1.4)*3.4;X,Y=T(*V_(edge,-.4,1.75));s,c=surf();k=ease((u-.15)/.6);m=192*zz
    g=cairo.LinearGradient(X-m*2.,0,X+m*3.2,0);g.add_color_stop_rgba(0,.01,.009,.012,1);g.add_color_stop_rgba(.55,.01,.009,.012,.80);g.add_color_stop_rgba(1,.01,.009,.012,0);c.set_source(g);c.rectangle(0,0,W,H);c.fill();bg=lay(bg,s);behind=[]
    s,c=surf();shadow(c,X,Y,m*.98,t,.35+.2*math.sin(u*5),1,1,(.9,.1))
    for sg,yy_ in((0,-1.1),(1,.55)): w=.5+.5*math.sin(u*4.2+sg*2.6);p2=(X+m*(2.3+1.0*w),Y+m*(yy_+.25*w));p0=(X+m*1.2,Y+m*yy_*.5);tubec(c,[p0,((p0[0]+p2[0])/2,p0[1]-m*(.9-.8*sg)),p2],m*.17,m*.13);handc(c,*p2,.1+.3*sg,m*.40,.15+.5*(1-w),t)
    front=lay(bg,s)
    bg=front
    for q,(n,dx,y) in enumerate(sorted(F_,key=lambda q:-q[2])):
        fq=2.7+.25*(ALL.index(n)%4);r=RB[n];pos=lambda v,n=n,dx=dx,fq=fq,r=r:((v0*v+dx)/r*.55,.30*abs(math.sin(math.pi*(v*fq+PH[n])))/r,.12*math.sin(math.pi*(v*fq+PH[n])),.6);p=pos(u);h=p[1]*r;sq=.17*max(0,1-h/.30*3.);X_,Y_=T(*V_(lead+dx*.93+.24*math.sin(u*1.7+PH[n]*2),y,0));S=st('H',n,pos,8.,cap=.20,gh=22.)(u)
        g={'us':WIDE,'it':WIDE,'br':SCARE,'au':ARC,'in':WIDE,'jp':dict(WORRY,cu=-.04,cl=.14,mw=.14),'de':SCARE,'eg':ARC,'gb':dict(WORRY,cu=-.05,cl=.15,mw=.18),'ru':FLAT}[n];bl=.75*math.sin(t*3+PH[n])>.55 and n not in('ru','us');bg=ball(bg,n,dict(g,yaw=.55 if not bl else .2,px=.7 if not bl else -.9,py=.1),i,X_,Y_,r*m,h*m,sq,.10+p[2]*.7,S,dark=.08)
    e=ease((u-6.35)/.35);bg=fade(vign(bg,.6),max(1-ease(u/.2),e))
    if u>6.6:                                                      # чернота, два глаза моргнули и погасли
        s,c=surf();o=ease((u-6.65)/.12)*(1-max(0,1-abs(u-7.0)/.06))*(1-ease((u-7.25)/.08));shadow(c,960,600,150,t,0,o,0,(0,0),body=0);bg=lay(bg,s)
        return bg
    return hud(bg,99,1-e)
SC=((0,scA),(TB,scB),(TC,scC),(TD,scD),(TF,scF),(TE,scE),(TG,scG),(TH,scH))
def frame(i):
    t=i/30;f=[g for a,g in SC if t>=a-1e-6][-1];return f(t,i)
NF=int(TEND*30)
if __name__=='__main__':
    import time
    if sys.argv[1]=='s':
        T0=time.time();R_=[cv2.resize(frame(int(round(float(x)*30))),(960,540),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T0)/len(R_),2),'новых лиц',STAT_[0]);k=2 if len(R_)<=8 else 3
        while len(R_)%k: R_.append(np.zeros_like(R_[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R_[q:q+k]) for q in range(0,len(R_),k)])[...,::-1],[1,88])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);st_,of=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1,0);os.makedirs(Z+'f0',exist_ok=True)
        for i in range(a+of,min(b,NF),st_):
            f=f'{Z}f0/{i:05d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',frame(i)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
