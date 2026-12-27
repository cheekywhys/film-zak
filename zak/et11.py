# et11.py — ФИНАЛ (198,8 с). python3.12 et11.py s лист.jpg t… | r от до [шаг сдвиг] → f11/
from akt import *
from teni import ten
import akt as AK
_FT=AK._FT
_LS11={227:1.6,228:5.2,229:10.2,230:12.6,231:18.0,232:28.4,233:37.8,234:43.0,235:50.0,236:55.2,237:58.0,238:62.2,239:63.7,240:72.6,241:74.7,242:77.6,243:79.0,247:80.5,248:84.7,250:90.35,251:98.7,252:102.8,253:105.5,254:112.0,255:113.3,256:114.4,257:118.1,258:120.6,259:126.5,260:129.1,261:133.3,262:135.8,263:141.8,264:154.8,265:160.4,266:165.1,267:169.8,268:172.8,269:177.8,270:180.8}
_LM11={227:1.6,228:5.2,229:10.2,230:12.6,231:18.0,232:28.4,233:37.8,234:43.0,235:50.0,236:55.2,237:58.0,238:62.2,239:63.7,240:71.0,241:73.2,242:75.8,243:77.5,244:79.1,245:82.4,246:86.2,247:89.9,248:94.3,249:99.8,250:101.7,251:110.6,252:115.0,253:118.3,254:125.2,255:126.5,256:127.6,257:131.3,258:133.8,259:139.7,260:142.3,261:146.5,262:149.0,263:155.0,264:168.0,265:173.6,266:178.3,267:183.0,268:186.0,269:191.0,270:194.0}   # рты: счёт сцен до сокращения разговора
rep(_LM11);TEND11=185.6
for _k in(235,237,239,241,243,244,246,248,250,252,255,257): E0.WHO[_k]='nz'
for _j,_n in enumerate(('nz','fr','ca')): RB[_n]=.44;PH[_n]=11.3+_j*2.1;BASE[_n]=dict(CALM,mc=.03,mw=.2)
_bl=E0.blink;E0.blink=blink=lambda g,n,t:_bl(g,{'nz':'gb','fr':'it','ca':'in'}.get(n,n),t);_al=ALL;IDX=lambda n:{'nz':10,'fr':11,'ca':12}.get(n) if n in('nz','fr','ca') else _al.index(n)
FREE=dict(ru=-1,gb=-1,de=-1,it=-1,eg=-1,jp=-1,au=-1,br=-1);FREE['in']=-1;HOME=['ru','gb','de','it','eg','jp','in','au','br']
def hudf(bg,t):                                                     # все лампочки погасли, кроме США; потом загораются тёплым — они дома
    if t>163.2: return bg
    bg=hud(bg,99)
    for j,n in enumerate(HOME):
        a=t-38.4-.36*j;X,Y=74+ALL.index(n)*78,66
        if a<0: s,c=surf();c.set_source_rgba(.03,.03,.05,.86);c.arc(X,Y,34,0,7);c.fill();c.rectangle(X-10,Y-47,20,16);c.fill();c.set_source_rgba(.8,.8,.85,.75);c.set_line_width(3);c.move_to(X-12,Y-14);c.line_to(X-2,Y-2);c.line_to(X-9,Y+6);c.line_to(X+6,Y+18);c.stroke();bg=lay(bg,s)
        elif a<.5: s,c=surf();g=cairo.RadialGradient(X,Y,5,X,Y,120);g.add_color_stop_rgba(0,1,.95,.70,.9*(1-a*2));g.add_color_stop_rgba(1,1,.85,.4,0);c.set_source(g);c.arc(X,Y,120,0,7);c.fill();bg=lay(bg,s)
    return bg
DVR=lambda:CamY((0,-4.6,1.45),(0,10,1.75),1333.3)
# ---------- 1. первый!
def pied(bg,C,x,y): X,Y,m=C.P(x,y,0);im=spr('pied');k=m*1./(60/36*1300/7);return paste(bg,im,np.array([[k,0,X-650*k],[0,k,Y-506*k]]))
def confetti(bg,t,k):
    if k<=0: return bg
    s,c=surf();rn=random.Random(2)
    for j in range(230):
        x,ph,v,w,q,z=rn.random(),rn.random(),.22+.22*rn.random(),7+9*rn.random(),rn.randrange(6),rn.random()
        if z>k: continue
        u=(ph+t*v)%1.;c.save();c.translate(x*2000-40+40*math.sin(t*2+j),-30+u*1140);c.rotate(t*3+j);c.scale(1,.25+.75*abs(math.sin(t*4+j)));c.rectangle(-w,-w*.55,2*w,1.1*w);c.restore();c.set_source_rgb(*((1,.25,.25),(1,.78,.1),(.2,.65,1),(.25,.85,.35),(.95,.4,.85),(1,1,1))[q]);c.fill()
    return lay(bg,s)
def mF1(n,t):
    ro,s=idle(n,t);x,y,h=0.,-.1,.99;u=cl((t-.35)/.65);yw=.25*math.sin(t*1.8)*(t>1.2)*(t<4.8)
    if u<1: x=1.7*(1-u);y=-.1-1.2*(1-u);h=.99*u+1.1*math.sin(math.pi*u)
    for a in(1.7,2.5,3.2,3.9): h+=jmp(t,a,2.4);s+=sqj(t,a,2.4)
    if t>4.9: yw=key(t,(4.9,0),(5.6,-.6),(6.6,.6),(7.6,-.45),(8.6,.5),(9.6,.0),(12.6,.0),(13.2,-.7),(14.4,.7),(15.6,.0))
    return x,y,h,s,ro,yw
FF1=fac({'us':[(0,0,GRIN),(1.5,.1,dict(LAUGH,cl=.1)),(5.0,.2,GRIN),(6.4,.4,dict(SMILE,U=.22)),(7.8,.5,SURP),(9.8,.4,dict(WORRY,mc=-.05)),(12.4,.3,dict(SURP,U=.27,ps=.08)),(13.4,.2,dict(WORRY,U=.28,ps=.06,mc=-.10))]})
def scF1(t,i):
    z=key(t,(0,1.7),(1.0,1.55),(4.9,1.75),(8.6,1.6),(12.3,1.5),(13.0,1.25),(16.6,1.0));cy=key(t,(0,430),(1.0,430),(4.9,500),(12.3,510),(16.6,540));C=HC().view(z,960,cy,*sh(t,1.0,8,8));k=1-ease((t-7.6)/2.6);bg=light(C.bg(im_('komnaty.jpg')),1.12-.30*ease((t-11.5)/3))
    if k>.01:                                                       # пока сыплется конфетти, места не видно: всё в белом свете
        s,c=surf();X,Y=C.T(960,420);g=cairo.RadialGradient(X,Y,120,X,Y,1300);g.add_color_stop_rgba(0,1,.98,.90,.93*k);g.add_color_stop_rgba(1,1,.93,.75,.80*k);c.set_source(g);c.paint();bg=lay(bg,s)
    bg=pied(bg,C,0,.0);bg=ppl(bg,C,t,i,mF1,FF1,'F1',0.,17.5,['us'],cap=.7);bg=confetti(bg,t,cl(1.0-(t-5.4)/3.6) if t>5.4 else 1.)
    return fade(vign(bg,.15+.35*(1-k)),1-ease((t-.05)/.55),255)
# ---------- 2. снимок: все дома, одно место пустое
def lug(C,gone=()):                                                 # луг со счастливыми, без gone
    P0=dict(PB);[PB.pop(n,None) for n in gone];A0=E0.ALL;E0.ALL=tuple(n for n in A0 if n not in gone)
    try: return fotogr(C,{n:(RAD if k%2 else dict(LAUGH,cl=0,py=0,px=0)) for k,n in enumerate(HOME)})
    finally: PB.clear();PB.update(P0);E0.ALL=A0
def scF2(t,i):
    if t<18.0:                                                      # поднимает снимок с пола
        C=HC().view(1.9,960,700);bg=light(C.bg(im_('komnaty.jpg')),.80);x=0.;bg=ppl(bg,C,t,i,lambda n,t:(0,.1,jmp(t,16.75,1.0),sqj(t,16.75,1.),idle(n,t)[0],.0),lambda n,t:dict(WORRY,py=.8 if t<17.2 else .3,U=.24),'F2',16.6,1.8,['us']);X,Y,m=C.P(0,-.25,.02+.42*ease((t-16.9)/.5));return vign(stick(bg,_lugf(),X,Y,.80*m,.12*(1-ease((t-16.9)/.5)),.30+.70*ease((t-16.9)/.4)),.5)
    X,Y=fotopos('au');K=((18.0,985,620,1.13),(20.6,985,600,1.25),(21.0,900,500,1.9),(23.4,1050,470,2.0),(23.9,985,610,1.2),(25.4,985,610,1.25),(27.5,1040,640,1.9));cx,cy,z=[key(t,*[(k[0],k[j]) for k in K]) for j in(1,2,3)];hw,hh=960/z,540/z;cx=max(hw,min(1920-hw,cx));cy=max(hh,min(1080-hh,cy));bg=lug(HC().view(z,cx,cy),('us',));w=key(t,(18.0,46),(20.9,20),(21.2,0),(23.5,0),(24.0,30),(27.5,0));s,c=surf()
    if w>1: c.rectangle(0,0,1920,1080);c.rectangle(w,w,1920-2*w,1080-2*w);c.set_fill_rule(1);c.set_source_rgb(.98,.97,.93);c.fill();bg=lay(bg,s)
    return vign(bg,.15)
def _lugf():
    k='bezus'
    if k not in _FT:
        f=FC+'foto_bezus.png'
        if not os.path.exists(f):
            b=lug(HC().view(1.13,985,620),('us',))[60:1050];w=1500;b=cv2.resize(b,(w,int(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA);p=np.full((b.shape[0]+190,w+90,3),(250,247,236),np.uint8);p[45:45+b.shape[0],45:45+w]=b;g=f'{f}.{os.getpid()}.png';cv2.imwrite(g,p[...,::-1]);os.replace(g,f)
        p=cv2.imread(f)[...,::-1].astype(np.float32)/255;_FT[k]=np.dstack([p,np.ones(p.shape[:2],np.float32)])
    return _FT[k]
# ---------- 3. обои
_w11={}
KLP=((2434,170),(2797,170),(2790,260),(2804,330),(2803,396),(2720,410),(2650,416),(2560,409),(2452,396),(2440,300),(2436,230))
def stena11(big=0):                                                 # 0 — старая надпись целиком; 1 — чистый участок слева
    if 'a' not in _w11:
        I=cv2.imread(Z+'e/stena_chisto.jpg')[...,::-1].copy();s=cairo.ImageSurface(cairo.FORMAT_ARGB32,5760,1080);c=cairo.Context(s);c.set_line_cap(1);rn=random.Random(3);x,y=V_(-4.95,.97,2.92);scrawl(c,"DON'T",x,y,128,rn);scrawl(c,"RUN",2458,y,112,rn);x,y=V_(-.10,.97,2.92);scrawl(c,"LOOK BACK",x,y,128,rn);a=np.frombuffer(s.get_data(),np.uint8).reshape(1080,5760,4).astype(np.float32);_w11['a']=np.clip(I*(1-a[...,3:]/255)+a[...,[2,1,0]],0,255).astype(np.uint8)
        b=E0.stena(1);m=np.zeros((300,420),np.uint8);cv2.fillPoly(m,[np.int32([(x-2410,y-150) for x,y in KLP])],255);m=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)[...,None]/255;_w11['k']=np.dstack([b[150:450,2410:2830].astype(np.float32)/255*m,m])
    return _w11['a']
def klok(bg,T,z,u,x0=2410.,y0=150.,sx=1.,sy=1.):                    # клочок: u=0 висит, 1 поднят (загнут вверх, видна изнанка)
    im=_w11['k'];k=math.cos(u*2.6);X,Y=T(x0,y0+20*sy)
    if k<0: b=im.copy();b[...,:3]=im[...,3:]*np.array((.86,.80,.62),np.float32);im=b
    s,c=surf();a,b_=T(x0+26*sx,y0+20*sy),T(x0+394*sx,y0+(20+262*max(.0,k))*sy);c.rectangle(a[0]+8*z,a[1]+6*z,b_[0]-a[0],max(0,b_[1]-a[1]));c.set_source_rgba(.20,.12,.0,.35);c.fill()
    if k>0: bg=cv2.addWeighted(bg,1,bg,0,0);o=lay(bg,s);bg=cv2.addWeighted(o,.8,cv2.GaussianBlur(o,(0,0),8),.2,0)
    return paste(bg,im,np.array([[z*sx,0,X],[0,z*sy*k,Y-20*z*sy*k]]))
def sth(bg,T,z,n,i,t,x,y,g,h=0.,s=0.,ro=0.,yw=0.,dk=0.,S=None):     # кто-то у стены
    X,Y=T(*V_(x,y,0));m=192*z;return ball(bg,n,dict(g,yaw=yw,px=g.get('px',0) or cl(yw*1.1,-.8,.8)),i,X,Y,RB[n]*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S,dark=dk)
def scF3(t,i):
    I=stena11();cx=2880+192*key(t,(27.5,-.6),(28.6,-1.2),(29.5,-1.3),(30.4,-.6),(31.8,-.3),(37.5,-.3),(42.4,-.6),(47.8,-1.5));z=key(t,(27.5,1.1),(28.4,1.45),(29.9,1.5),(31.8,1.02),(37.6,1.05),(38.0,1.6),(41.9,1.75),(42.6,1.7),(47.8,1.95));cy=key(t,(27.5,560),(28.4,470),(29.9,460),(31.8,540),(37.6,540),(38.0,700),(47.8,720));bg,T=side(t,I,cx,cy,z);u=ease((t-27.95)/.40)*(1+.06*math.sin((t-28.3)*16)*math.exp(-max(0,t-28.3)*4));bg=klok(bg,T,z,min(1.,u))
    x,y=-1.35,-1.45;ro,s=idle('us',t);h=jmp(t,27.55,4.6,9.8)*1.;s+=.35*sqj(t,27.55,3.);yw=0.;pit=-.26*ease((t-27.6)/.2)*(1-ease((t-37.7)/.3))
    g=fseq(t,(0,0,dict(SURP,py=-.9,U=.27)),(31.9,.3,dict(SURP,py=-.9,U=.29,ps=.13,mc=-.05)),(37.6,.3,dict(WORRY,U=.27,ps=.13,bt=-.2,py=0.,mc=-.05)),(40.2,.6,dict(CALM,U=.23,ps=.15,bt=-.2,mc=.09)),(42.8,.3,dict(WORRY,U=.26,ps=.09,mc=-.06)),(45.2,.3,dict(FLAT,U=.02,D=.0,bt=-.1,mc=-.08)));dk=0.
    if t>42.6: h+=jmp(t,43.1,.9)+jmp(t,44.1,1.1);s+=sqj(t,43.1,.9);ro+=.013*math.sin(t*46);yw=key(t,(45.0,0),(46.4,.35),(47.6,.78))
    bg=sth(bg,T,z,'us',i,t,x,y,dict(g,pitch=pit),h,s,ro,yw,0.,st('F3','us',lambda v:(0.,jmp(v+27.5,27.55,4.6,9.8)/.5,0,0),21.)(t-27.5))
    if 32.2<=t<37.4:                                                # вся погоня заново: теперь видно, что там всегда был свет
        k=min(3,int((t-32.2)/1.3));f=(t-32.2)/1.3-k;v=im_(f'vsp{k}.jpg');q=1.06+.10*f;v=cv2.warpAffine(v,np.float32([[q,0,960*(1-q)],[0,q,540*(1-q)]]),(W,H));bg=fade(cv2.addWeighted(v,1.0,cv2.GaussianBlur(v,(0,0),12),.18,0),max(0,1-f/.12)*.85,255)
    if t>46.0: bg=light(bg,1-.75*ease((t-46.6)/.12)*(1 if t>46.6 else 0)-.3*max(0,1-abs(t-46.2)/.06))
    return fade(vign(bg,.4),max(1-ease((t-27.5)/.12) if t<28 else 0,ease((t-47.75)/.2)))
# ---------- 4. кто ты
def nzg(t,*K): g=blink(say(fseq(t,(0,0,BASE['nz']),*K),'nz',t),'nz',t);return g
NZF=((55.3,.3,dict(CALM,U=.20,mc=.05)),(57.8,.2,dict(FLAT,lid=.45,mc=-.02)),(61.9,.3,dict(CALM,mc=.06)),(73.0,.2,dict(FLAT,lid=.35)),(79.0,.3,dict(WORRY,U=.22,mc=.03)),(82.3,.3,dict(SURP,U=.24,mc=.02)),(86.0,.3,dict(FLAT,lid=.6,bt=-.10,mc=-.06)),(94.0,.4,dict(WORRY,U=.20,py=.4,mc=-.05)),(101.6,.4,dict(CALM,lid=.3,mc=-.02)),(106.5,.4,dict(WORRY,U=.21,mc=-.04)),(114.8,.3,dict(SMILE,mc=.08)),(120,.4,dict(CALM,mc=.0)),(126.3,.12,dict(SURP,U=.28,ps=.08)),(131.2,.3,dict(WORRY,U=.27,ps=.13,bt=-.24,mc=-.04)),(134.0,.15,dict(SURP,U=.29,D=.26,ps=.10)),(137.0,.5,dict(CALM,U=.25,ps=.16,bt=-.24,mc=.10)),(143.,.3,RAD))
USF=fac({'us':[(48,0,dict(FLAT,U=.02,D=.0,bt=-.1,mc=-.10)),(54.9,.3,dict(SURP,U=.27,ps=.08)),(62.0,.3,SURP),(64.6,.3,dict(SURP,U=.28,ps=.14,mc=.04)),(70.8,.3,dict(FLAT,bt=.02,mc=-.03)),(75.6,.3,dict(FLAT,lid=.35,mc=-.06)),(82.2,.3,dict(SURP,U=.24)),(89.7,.3,dict(WORRY,U=.24,ps=.11,mc=-.06)),(99.6,.3,dict(WORRY,U=.23,mc=-.05)),(110.3,.4,dict(WORRY,U=.20,D=.10,py=.5,bt=-.26,mc=-.12)),(115.4,.4,dict(SURP,U=.24,ps=.14,bt=-.2)),(118.1,.4,dict(CALM,lid=.25,py=.2,bt=-.14,mc=-.04)),(124.8,.3,dict(CALM,U=.22,bt=.02,mc=.02)),(127.5,.3,dict(SMILE,mc=.10)),(139.5,.3,dict(FLAT,lid=.5,mc=.06)),(146.3,.3,dict(CALM,U=.21,bt=-.12,mc=.06)),(149,.3,dict(SMILE,bt=-.12,mc=.11)),(152.4,.4,dict(CALM,U=.19,bt=-.16,mc=.05))]})
DO=lambda t:key(t,(64.6,0),(65.9,1.),(152.6,1.),(153.7,0.))        # дверь: 0 закрыта 1 открыта
def dbg(t):
    a=DO(t);A_,H_,Z_=im_('dver_A.jpg'),im_('dver_H.jpg'),im_('dver_Z.jpg');dim=.60 if t<64.6 else key(t,(152.6,1.),(153.7,.55));Z_=light(Z_,dim if t<70 else .62)
    return Z_ if a<.02 else A_ if a>.98 else cv2.addWeighted(Z_,1-a*2,H_,a*2,0) if a<.5 else cv2.addWeighted(H_,2-a*2,A_,a*2-1,0)
OUT={'br':(.55,7.0),'au':(-.45,7.6),'jp':(.95,8.6),'in':(-.95,9.0),'eg':(.05,9.6),'ru':(-1.1,11.),'gb':(1.35,10.6),'de':(.55,11.6),'it':(-.3,12.2)}
HOt=lambda y:-.05+max(0,y-10.2)*.075
def mOut(n,t):
    x,y=OUT[n];y+=2.6*ease((t-70.7)/.1)*(1-ease((t-131.5)/1.2));k=ALL.index(n);ro,s=idle(n,t);h=.18*abs(math.sin(t*3.1+k*1.3));yw=.2*math.sin(t*1.3+k)
    if n=='au':
        a=ease((t-133.4)/.7);y+=(5.55-y)*a;x+=(-.15-x)*a;h+=.45*abs(math.sin((t-133.4)*6))*(133.4<t<139.4);b=ease((t-144.4)/.6);x+=(.40-x)*b;y+=(6.3-y)*b
    if n=='br': a=ease((t-145.9)/.6);y+=(5.7-y)*a;x+=(-.45-x)*a;h+=jmp(t,146.6,1.2)
    return x,y,h,s,ro,yw
FOut=lambda n,t:dict(RAD) if not(n=='br' and t>146) else dict(SMILE,U=.23)
def mF4(n,t):
    if n=='us':
        x=key(t,(48,-1.35),(64.4,-1.35),(65.2,-1.65),(127.3,-1.55),(128.,-.95),(130.6,-.95),(131.4,-1.25),(152.4,-1.2));y=.25;ro,s=idle(n,t);h=jmp(t,48.9,.5)+jmp(t,55.2,1.5)+jmp(t,65.0,1.5)+jmp(t,127.7,1.2);s+=sqj(t,55.2,1.5)
        yw=key(t,(48,-.1),(54.6,-.1),(55.2,.45),(64.7,.45),(65.2,.15),(70.6,.15),(71.0,.5),(89.6,.5),(110.4,.45),(110.9,.05),(115.,.05),(115.4,.5),(118.2,.5),(118.8,.0),(124.6,.0),(125.1,.45),(133.6,.45),(134.0,.25),(139.4,.25),(139.7,.5),(142,.25),(152.8,.25));ro+=.016*math.sin(t*46)*(t<55)
        if t>146: yw=.22
        return x,y,h,s,ro,yw
def scF4(t,i):
    z=key(t,(48,1.15),(49.9,1.35),(54.6,1.55),(55.1,2.0),(57.7,2.1),(58.0,2.0),(61.8,2.1),(62.1,2.0),(63.4,2.0),(64.4,1.05),(70.4,1.12),(70.9,1.9),(72.9,1.95),(73.1,2.0),(75.5,2.05),(75.8,2.2),(77.2,2.3),(77.45,2.2),(78.8,2.3),(79.1,1.45),(82.,1.5),(82.4,2.0),(85.7,2.1),(86.1,2.2),(89.4,2.5),(89.9,1.9),(93.9,2.0),(94.3,2.1),(99.4,2.5),(99.8,1.6),(101.4,1.5),(101.8,1.5),(110.,2.2),(110.6,2.1),(114.7,2.5),(115.,2.1),(117.7,2.1),(118.3,1.7),(124.4,2.7),(125.1,2.0),(126.3,2.0),(126.45,2.4),(127.4,2.4),(127.6,1.45),(130.9,1.6),(131.3,2.2),(133.5,2.4),(133.75,1.15),(139.3,1.4),(139.7,2.0),(142.,2.0),(142.3,1.35),(146.,1.5),(146.4,1.7),(148.7,1.7),(149.,1.8),(152.3,1.6),(153.9,1.1))
    U,N,M_=(710,790),(1230,800),(960,700)
    P=((48,U),(49.9,M_),(54.6,M_),(55.1,U),(57.7,U),(58.0,N),(61.8,N),(62.1,U),(63.4,U),(64.4,(960,560)),(70.4,(960,560)),(70.9,U),(72.9,U),(73.1,N),(75.5,N),(75.8,U),(77.2,U),(77.45,N),(78.8,N),(79.1,M_),(82.,M_),(82.4,U),(85.7,U),(86.1,N),(89.4,N),(89.9,U),(93.9,U),(94.3,N),(99.4,N),(99.8,M_),(101.4,M_),(101.8,(1080,660)),(110.,N),(110.6,U),(114.7,U),(115.,N),(117.7,N),(118.3,U),(126.3,U),(126.45,N),(127.4,N),(127.6,M_),(130.9,M_),(131.3,N),(133.5,N),(133.75,(960,600)),(139.3,(960,620)),(139.7,U),(142.,U),(142.3,(980,620)),(146.,(960,600)),(146.4,(930,620)),(148.7,(930,620)),(149.,U),(152.3,(780,740)),(153.9,(900,600)));cx=key(t,*[(a,b[0]) for a,b in P]);cy=key(t,*[(a,b[1]) for a,b in P])
    C=DVR().view(z,cx,cy);bg=C.bg(dbg(t));o=DO(t)
    if o>.9 or o>.5 and t>132.5:                    # за порогом — все
        q=ppl(bg.copy(),C,t,i,mOut,FOut,'O4',64.,90.,HOME if t<70.7 or t>132.5 else ['br','au','in','ru','eg'],gz=lambda x,y:HOt(y),shade=.4)
        if t>=144.4: X,Y,m=C.P(.98,5.85,-.05);q=ten(q,'nz',dict(RAD,yaw=-.25,px=-.3),i,X,Y,.42*m,rev=1.,h=.16*abs(math.sin(t*3.3))*m,rot=.05*math.sin(t*2.4))
        a=C.P(-1.22,5.2,2.92);b=C.P(1.22,5.2,.0);x0,y0,x1,y1=[int(v) for v in(max(0,a[0]),max(0,a[1]),min(1920,b[0]),min(1080,b[1]))];bg=bg.copy()
        if x1>x0 and y1>y0: bg[y0:y1,x0:x1]=q[y0:y1,x0:x1]
    if o>.05:                                                       # свет из двери на полу
        s,c=surf();A_,B_,D_,E_=C.P(-1.2,5.1,0),C.P(1.2,5.1,0),C.P(2.4,-2.5,0),C.P(-2.4,-2.5,0);c.move_to(*A_[:2]);[c.line_to(*p[:2]) for p in(B_,D_,E_)];c.close_path();g=cairo.LinearGradient(0,A_[1],0,max(A_[1]+10,D_[1]));g.add_color_stop_rgba(0,1,.92,.66,.42*o);g.add_color_stop_rgba(1,1,.88,.55,0);c.set_source(g);c.fill();bg=lay(bg,s)
    dk=.26*(1-o)+.06 if t<64.6 else .10;bg=ppl(bg,C,t,i,mF4,USF,'F4',48.,106.,['us'],dk=dk if t<54.5 or o<.5 else .06,cap=.4)
    # Новая Зеландия: чернота осыпается
    if t<144.42:
        rev=key(t,(48,0),(50.2,.0),(54.6,.30),(57.6,.62),(61.5,.92),(64.4,1.0));x=key(t,(48,2.9),(50.0,1.35),(131.,1.35),(133.6,1.35),(141.8,1.30),(142.6,.75));y=key(t,(48,3.6),(50.0,.35),(141.9,.35),(142.6,2.2),(143.6,4.4),(144.4,5.0));ro,s=idle('nz',t);h=.13*abs(math.sin(t*6))*(t<50.0)+jmp(t,58.2,1.)*0+jmp(t,126.5,1.4)+jmp(t,134.,1.6)+.3*abs(math.sin((t-141.9)*6))*(141.9<t<144.4)
        yw=key(t,(48,-.2),(50.4,-.45),(79,-.45),(101.6,-.3),(103,.3),(106,-.45),(133.6,-.45),(134.,-.10),(141.8,.0),(142.4,.0));X,Y,m=C.P(x,y,0);g=nzg(t,*NZF);u_=st('F4n','nz2',lambda v:(0,0,.05*math.sin(v*2),0),2.)(0.) if 0 else None
        ev=.5*(1-ease((t-49.6)/1.5));bg=ten(bg.copy(),'nz',dict(g,yaw=yw,px=cl(yw,-.8,.8)) if rev>.02 else dict(g,yaw=yw),i,X,Y,.44*m,rev=min(.9949 if t<62 else 1.,rev),h=(h+bob('nz',t)*.4)*m,sq=s+bob('nz',t)*.3+sqj(t,126.5,1.4),rot=ro,S=None,evil=ev,look=(-.4,.2))
    elif t>=144.6 and o>.5:                                         # обнялись на солнце
        pass
    return fade(vign(bg,.34),max(1-ease((t-48.)/.25) if t<49 else 0,ease((t-153.95)/.2)))
# ---------- 5. большие буквы
def big11(bg,T,z,p):                                                # p — сколько написано 0…1
    s,c=surf();rn=random.Random(6);c.save();a,b=T(0,0);c.translate(a,b);c.scale(z,z)
    for k,(txt,x,y,a0,a1) in enumerate((("DON'T",2280,190,.0,.36),("RUN",3160,190,.36,.56),("LOOK BACK",2280,440,.60,1.))):
        q=cl((p-a0)/(a1-a0))
        if q<=0: continue
        c.save();c.rectangle(x-60,y-30,(1490 if k==2 else 830 if k==0 else 560)*q+30,262);c.clip();scrawl(c,txt,x,y,196,random.Random(6+k));c.restore()
    c.restore();return lay(bg,s)
KU=lambda t:1-ease((t-163.9)/.35)*(1+0)                             # новый клочок падает на RUN
def wall5(t,p,z,cx,cy): stena11();bg,T=side(t,cv2.imread(Z+'e/stena_chisto.jpg')[...,::-1] if 'c' not in _w11 else _w11['c'],cx,cy,z);return big11(bg,T,z,p),T
def lest(bg,T,z,x,y):                                              # лесенка на колёсах: на ней США достаёт до обоев
    X,Y=T(*V_(x,y,0));m=192*z;s,c=surf();c.translate(X,Y);c.scale(m,m);c.set_line_join(1);c.set_line_cap(1)
    def pl(P,col,w=.03):
        c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(.13,.08,.04);c.set_line_width(w);c.stroke()
    c.save();c.scale(1,.13);c.arc(0,0,.95,0,7);c.restore();c.set_source_rgba(0,0,0,.30);c.fill()
    for k in (-1,1): pl([(k*.40,-1.18),(k*.47,-1.18),(k*.62,-.10),(k*.54,-.10)],(.44,.27,.12))      # задние ноги
    for k in (-1,1): pl([(k*.50,-1.24),(k*.61,-1.24),(k*.84,-.10),(k*.72,-.10)],(.72,.48,.23))
    for h,w in ((.30,.80),(.75,.71),(1.20,.66)): pl([(-w,-h-.05),(w,-h-.05),(w+.02,-h+.06),(-w-.02,-h+.06)],(.84,.60,.31))
    for k in (-1,1):
        c.arc(k*.78,-.06,.085,0,7);c.set_source_rgb(.16,.15,.16);c.fill();c.arc(k*.78,-.06,.032,0,7);c.set_source_rgb(.7,.7,.7);c.fill()
    return lay(bg,s)
def scF5(t,i):
    if 'c' not in _w11: _w11['c']=cv2.imread(Z+'e/stena_chisto.jpg')[...,::-1].copy()
    p=key(t,(154.2,.0),(159.6,1.));u=t;z=key(t,(154,1.0),(161.0,1.02),(161.3,1.45),(163.2,1.45),(163.5,1.35),(166.2,1.55));cx=key(t,(154,2930),(161.0,2930),(161.3,3100),(163.2,3150),(163.5,3280),(166.2,3310));cy=key(t,(154,540),(161.0,540),(161.3,640),(163.5,430),(166.2,390));bg,T=wall5(t,p,z,cx,cy);bg=light(bg,.92)
    q=p;row=(2280+1050*cl(q/.56),290) if q<.58 else (2280+1330*cl((q-.60)/.40),540);d_=ease((q-.555)/.055);v_=2250+830*cl(q/.36)+(610*cl((q-.36)/.20) if q>.36 else 0);X=v_*(1-d_)+(2250+1490*cl((q-.60)/.40))*d_+45;x=(X-2880)/192.
    if t<159.7: x0,h,ro=x,.80+.45*(1-d_)+.10*abs(math.sin(t*9)),.12*math.sin(t*13);yw=.3
    if t<161.4: bg=lest(bg,T,z,x+(9.*((t-159.75)/1.2)**2 if t>159.75 else 0.),.1)
    if t<159.7: pass
    else: a=ease((t-159.7)/.6);x0=x+(1.56-x)*a;h=1.0*(1-a)+.5*math.sin(math.pi*a);ro=0.;yw=0.
    if t>162.6: a=ease((t-162.6)/1.3);x0+=(6.0-x0)*a**1.3;h+=.32*abs(math.sin(a*math.pi*4))*(a<1);yw=.55*a
    g=fseq(t,(0,0,dict(CALM,py=-.5,mc=.04)),(159.8,.3,dict(LAUGH,cl=.0)),(161.4,.3,RAD));bg=sth(bg,T,z,'us',i,t,x0,-1.35 if t>159.7 else .2,g,h+jmp(t,161.4,1.7),sqj(t,161.4,1.7),ro+idle('us',t)[0],yw,.06) if t<164.0 else bg
    if t>163.6: bg=klok(bg,T,z,max(0.,min(1.,1-ease((t-163.85)/.40)+.10*math.sin((t-164.2)*13)*math.exp(-max(0,t-164.2)*3.5)*(t>164.2))),3080.,120.,1.50,1.08)
    return fade(vign(bg,.4),max(1-ease((t-154.05)/.2) if t<155 else 0,ease((t-166.1)/.25)))
# ---------- 6. следующие
PN={'fr':(-.74,-1.25),'ca':(.96,-1.35)};LN={'fr':166.55,'ca':166.95}
def scF6(t,i):
    if 'c' not in _w11: _w11['c']=cv2.imread(Z+'e/stena_chisto.jpg')[...,::-1].copy()
    z=key(t,(166.35,1.0),(167.7,1.05),(168.1,1.5),(172.9,1.6),(173.5,1.0),(175.9,1.05),(176.2,1.7),(181.8,1.75));cx=key(t,(166.35,2930),(167.7,2930),(168.1,2740),(172.9,2750),(173.5,2950),(175.9,2950),(176.2,3080),(181.8,3080));cy=key(t,(166.35,540),(168.1,700),(172.9,700),(173.5,540),(175.9,540),(176.2,700),(181.8,690));fl=1-.35*max(0,1-abs(t-177.9)/.06)-.8*(t>181.4);bg,T=wall5(t,1.,z,cx,cy);bg=light(klok(bg,T,z,0.,3080.,120.,1.50,1.08),fl)
    for n in('fr','ca'):
        x,y=PN[n];b=bounce(t,LN[n],3.9)
        if b is None: continue
        ro,s=idle(n,t);h=b[0]+jmp(t,{'fr':169.6,'ca':174.6}[n],1.4)+(jmp(t,171.4,1.8) if n=='fr' else jmp(t,178.5,1.2));w=ease((t-LN[n]-1.5)/.5);ro=ro*w+(1-ease((t-LN[n])/.72))*1.5;g=fseq(t,(0,0,FR('us')),(LN[n]+.8,.1,DIZZY),(LN[n]+1.4,.3,dict(SURP)),(169.6,.3,dict(FLAT,bt=.10,mc=-.06) if n=='fr' else dict(WORRY)),(173.4,.2,dict(SURP,py=-.9)),(176.0,.3,dict(WORRY,mc=-.04) if n=='ca' else SURP),(181.5,.1,SCARE));yw=.45 if n=='fr' else -.45;yw*=w*(1 if not 173.4<t<175.8 else .3)
        if n=='ca' and t>176: yw=key(t,(176,-.45),(178.2,-.45),(178.7,.6))
        bg=sth(bg,T,z,n,i,t,x,y,dict(g,pitch=-.2 if 173.4<t<175.9 else .02),h,b[1]+s*w,ro,yw,.0 if t<181.4 else .5)
    return fade(vign(bg,.4),max(1-ease((t-166.35)/.1),ease((t-181.75)/.1)))
def scF7(t,i):                                                      # чёрный силуэт в цилиндре
    late=t>=189.4;z=key(t,(181.85,1.0),(183.0,1.25),(185.6,1.5),(185.95,1.1),(189.3,1.0),(189.5,1.0),(193.6,1.12),(198.2,2.1));cy=key(t,(181.85,540),(183.,570),(185.6,580),(185.95,620),(189.5,540),(198.2,560));C=HC().view(z,960,cy);bg=C.bg(im_('komnaty_tt.jpg'));y=key(t,(181.85,7.5),(185.8,5.2),(189.4,4.0),(193.6,3.4),(198.,2.2));h=.14*abs(math.sin(t*5))+jmp(t,183.05,2.)+jmp(t,184.4,2.4);X,Y,m=C.P(0,y,0);g=blink(say(dict(GRIN if t<186 else CALM),'us',t),'us',t);vis_=1-ease((t-198.15)/.08)
    if t<198.2: bg=ten(bg.copy(),'us',dict(g,yaw=0),i,X,Y,.50*m*1.25,rev=0.,h=h*m if t<189 else .05*m*abs(math.sin(t*2)),rot=.03*math.sin(t*2),evil=.05,look=(.3*math.sin(t*1.5) if t<189 else 0,.1))
    if 185.9<t<189.4:                                               # удирают прямо на нас
        def M(n,t): a=(t-185.95)/2.6;x=(-.85 if n=='fr' else .95)+.15*math.sin(t*5);return x,2.6-6.2*max(0,a-.15 if n=='ca' else a)**1.2 if a>.15 else 2.6,.36*abs(math.sin(t*10+(n=='ca'))),.05*math.sin(t*20),.12*math.sin(t*10),.0
        for n in('fr','ca'):
            x,yy,h_,s,ro,yw=M(n,t)
            if yy<-3.9: continue
            X,Y,m=C.P(x,yy,0);bg=ball(bg,n,dict(SCARE if n=='fr' else WIDE,yaw=yw),i,X,Y,RB[n]*m,h_*m,s,ro,None,dark=.12)
    return fade(vign(bg,.5),max(1-ease((t-181.85)/.15),ease((t-198.35)/.3)))
# ---------- 8. вставки в разговор у двери: видно то, о чём говорят (время T — новое, фильма)
def dverca(bg,x0,y0,x1,y1,a,inside=None):                           # светлая дверь домой в тёмном месте; a — насколько открыта
    if a<=.01: return bg
    s,c=surf();xm=x0+(x1-x0)*a;g=cairo.RadialGradient((x0+x1)/2,(y0+y1)/2,60,(x0+x1)/2,(y0+y1)/2,900);g.add_color_stop_rgba(0,1,.93,.68,.55*a);g.add_color_stop_rgba(1,1,.85,.45,0);c.set_source(g);c.paint()
    c.move_to(x0,y1);c.line_to(xm,y1);c.line_to(xm+260*a,1080);c.line_to(x0-420*a,1080);c.close_path();g=cairo.LinearGradient(0,y1,0,1080);g.add_color_stop_rgba(0,1,.92,.62,.75);g.add_color_stop_rgba(1,1,.88,.55,.10);c.set_source(g);c.fill();bg=lay(bg,s).copy()
    P=im_('polyana.jpg');h=int(y1-y0);w=int(x1-x0);k=h/760;q=cv2.resize(P[250:1010,960-int(w/k/2):960+int(w/k/2)],(w,h),interpolation=cv2.INTER_AREA).copy()
    if inside: q=inside(q)
    w_=int((x1-x0)*a);bg[int(y0):int(y0)+h,int(x0):int(x0)+w_]=q[:,:w_]
    s,c=surf();c.set_line_join(0);c.set_line_width(26);c.set_source_rgb(.36,.20,.09);c.move_to(x0-13,y1);c.line_to(x0-13,y0-13);c.line_to(x1+13,y0-13);c.line_to(x1+13,y1);c.stroke();c.set_line_width(5);c.set_source_rgb(.10,.05,.02);c.rectangle(x0-28,y0-28,x1-x0+56,y1-y0+28);c.stroke()
    e=.30*(1-a)+.62*a;xl=x1+(x1-x0)*.50*a;c.move_to(xm if a<.98 else x1,y0);c.line_to(xl if a>.3 else x1,y0-46*a);c.line_to(xl if a>.3 else x1,y1+70*a);c.line_to(xm if a<.98 else x1,y1);c.close_path();c.set_source_rgb(.56,.34,.16);c.fill_preserve();c.set_source_rgb(.10,.05,.02);c.stroke()
    return lay(bg,s)
VA=((67.1,'magazin_t1.jpg','magazin_t3.jpg','ru',(300,1010)),(69.0,'vokzal_A.jpg','vokzal_A.jpg','jp',(250,1000)),(70.8,'svadba.jpg','svadba_T.jpg','in',(300,1010)))
def scVA(T,i):                                                      # те же этажи с его стороны: погасил свет — открыл дверь — напуганный вылетел домой
    k=max(j for j,v in enumerate(VA) if T>=v[0]-1e-6);t0,A_,B_,n,(sx,sy)=VA[k];u=T-t0;off=.42 if k==0 else .22;d=u-off;z=1.04+.05*u;L=im_(A_) if d<0 else light(im_(B_),(.30,.20,1.35)[k]);bg=cv2.warpAffine(L,np.float32([[z,0,960*(1-z)],[0,z,620*(1-z)]]),(W,H)).copy();x0,x1,y0,y1=1130,1500,330,880;a=ease((d-.10)/.22);f=cl((d-.18)/.62)
    def ins(q):
        if f<1: return q
        v=d-.80;o=np.zeros((H,W,3),np.uint8);o[:q.shape[0],:q.shape[1]]=q;return ball(o,n,dict(dict(SURP,U=.28) if v<.22 else RAD),i,185,505,118,95*abs(math.sin(v*8.5)) if v>.22 else 30*(1-v/.22),0.,.06*math.sin(v*9),None)[:q.shape[0],:q.shape[1]]
    bg=dverca(bg,x0,y0,x1,y1,a,ins)
    X,Y=865,930;g=dict(SMILE if d>.1 else CALM,U=.23,D=.20,yaw=.35 if d>.1 else -.1,px=.35);bg=ten(bg,'nz',g,i,X,Y,150,rev=.80,h=60*abs(math.sin(max(0,d)*7))*(d>.8),rot=.10*ease(d/.3),look=(.6,0))
    if f<1:
        e=f**1.4;x=sx+(1315-sx)*e;y=sy+(850-sy)*e;r=235-125*e;bg=ball(bg,n,dict(SCARE if n!='jp' else WIDE,yaw=.35),i,x,y,r,(230*math.sin(math.pi*e)+6*abs(math.sin(u*40))) if d>.18 else 22*abs(math.sin(u*9)),0.,.35*math.sin(e*7)*(d>.18)+.02*math.sin(u*50),None,dark=.0 if d<0 else .22*(1-e))
    return fade(vign(bg,.35),.8*max(0,1-u/.10) if k else max(0,1-u/.10),0)
def scVB(T,i):                                                      # он всё написал — а обои отклеились и закрыли
    stena11();told=T-1.5;z=key(T,(74.5,1.02),(76.5,1.05),(76.95,1.05),(77.35,1.22),(78.95,1.32));cx=key(T,(74.5,2822),(76.9,2822),(77.4,2640),(78.95,2620));cy=key(T,(74.5,540),(76.9,540),(77.4,520),(78.95,520));k=max(0,1-abs(T-77.28)/.10)*10;bg,T_=side(T,stena11(),cx,cy+k*math.sin(T*70),z)
    lx=-.9+7.*max(0,(T-75.55)/.9)**2;bg=lest(bg,T_,z,lx,.1) if T<77 else bg
    if T>76.95: bg=klok(bg,T_,z,max(0.,min(1.,1-ease((T-77.)/.28)+.10*math.sin((T-77.3)*13)*math.exp(-max(0,T-77.3)*3.5)*(T>77.3))))
    a=ease((T-75.4)/.55);x=-.9+(-1.75+.9)*a;y=.1-1.45*a;h=1.27*(1-a)+.6*math.sin(math.pi*a)+jmp(T,76.1,1.5);g=nzg(told,(74.0-1.5,.01,dict(SMILE,U=.23,mc=.10)),(75.0,.2,RAD),(75.75,.12,dict(SURP,U=.29,ps=.08,py=-.6)),(76.6,.4,dict(FLAT,lid=.5,bt=-.12,mc=-.10,py=-.3)));sq=sqj(T,76.1,1.5)+.16*ease((T-78.0)/.5);X,Y=T_(*V_(x,y,0));m=192*z
    bg=ten(bg.copy(),'nz',dict(g,yaw=key(T,(74.5,.35),(75.4,.0),(76.8,.0),(77.1,.45)),pitch=-.18*ease((T-77.1)/.2)),i,X,Y,.44*m,rev=.84,h=h*m,sq=sq,rot=.05*math.sin(T*6)*(T<75.4))
    return fade(vign(bg,.35),max(0,1-(T-74.5)/.10),255)
def scVC(T,i):                                                      # общий снимок: сбоку пустое место, и он в нём проступает
    X,Y=1500,960;C0=HC();z=key(T,(80.3,1.06),(81.6,1.12),(82.1,1.85),(84.5,2.05));cx=key(T,(80.3,960),(81.6,960),(82.1,1345),(84.5,1352));cy=key(T,(80.3,560),(81.6,560),(82.1,770),(84.5,790));bg=_vc(cx,cy,z)
    u=ease((T-82.7)/.8);x,y=960+(VCX-cx)*z,540+(VCY-cy)*z
    if T>81.7:                                                      # пунктирный кружок пустого места
        s,c=surf();a=ease((T-81.9)/.4);c.set_dash([26,18],T*40);c.set_line_width(9);c.set_source_rgba(1,1,1,.95*a);c.arc(x,y-105*z,122*z,0,2*math.pi);c.stroke();bg=lay(bg,s)
    if u>0: q=odet(bg.copy(),'nz',dict(CALM,U=.23,mc=.07,bt=-.12),i,x,y,100*z,h=(8*abs(math.sin(T*4)))*z);bg=cv2.addWeighted(q,.72*u,bg,1-.72*u,0)
    return fade(vign(bg,.25),max(0,1-(T-80.3)/.14),255)
VCX,VCY=1352,915
def _vc(cx,cy,z):
    if 'vc' not in _w11: _w11['vc']=fotogr(HC().view(1.0,960,540),{n:(RAD if k%2 else dict(LAUGH,cl=0,py=0,px=0)) for k,n in enumerate(ALL)})
    hw,hh=960/z,540/z;cx=max(hw,min(1920-hw,cx));cy=max(hh,min(1080-hh,cy));return cv2.warpAffine(_w11['vc'],np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(W,H),flags=cv2.INTER_CUBIC)
def scVD(T,i):                                                      # карта мира, где его забыли
    if 'kt' not in _w11: _w11['kt']=cv2.imread(Z+'e/karta.jpg')[...,::-1].copy()
    z=key(T,(87.4,.50),(88.0,.52),(88.75,1.55),(90.3,1.70));cx=key(T,(87.4,1920),(88.0,1920),(88.75,KX-150),(90.3,KX-130));cy=key(T,(87.4,1080),(88.0,1080),(88.75,KY-60),(90.3,KY-70));cx=max(960/z,min(3840-960/z,cx));cy=max(540/z,min(2160-540/z,cy));bg=cv2.warpAffine(_w11['kt'],np.float32([[z,0,960-cx*z],[0,z,540-cy*z]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR);x,y=960+(KX-cx)*z,540+(KY-cy)*z
    if T>88.6: u=min(1,(T-88.6)/.3);k=1+.25*math.sin(math.pi*u)*(u<1);g=nzg(T+9.6-.0,(97.,.01,dict(WORRY,U=.24,ps=.13,bt=-.24,mc=-.04)),(99.0,.3,dict(FLAT,lid=.4,bt=-.14,mc=-.07)));bg=odet(bg.copy(),'nz',dict(g,yaw=-.2,px=-.2),i,x,y+100,max(2,128*u*k),h=0,sq=.05*math.sin(T*5),rot=.05*math.sin(T*2.6))
    return fade(vign(bg,.35),max(0,1-(T-87.4)/.10),255)
KX,KY=3525,1629
def dvA(q):                                                         # открытая дверь; q 0…1 — створка наезжает обратно
    A_=im_('dver_A.jpg')
    if q<.01: return A_
    if 'dl' not in _w11:
        Z_=im_('dver_Z.jpg').astype(np.float32);A=A_.astype(np.float32);k=A[300:800,500:545].mean()/Z_[300:800,500:545].mean();m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32([(562,292),(790,350),(790,762),(562,838)])],255);m[:,786:]=0;m=cv2.GaussianBlur(m,(0,0),3).astype(np.float32)[...,None]/255;_w11['dl']=np.clip(A*(1-m)+Z_*k*1.28*m,0,255).astype(np.uint8);l=np.zeros((H,W),np.uint8);cv2.fillPoly(l,[np.int32([(572,304),(788,360),(788,752),(572,824)])],255);l=cv2.GaussianBlur(l,(0,0),1.).astype(np.float32)[...,None]/255;_w11['dm']=np.dstack([A/255*l,l])
    M=cv2.getPerspectiveTransform(np.float32([(572,304),(788,360),(788,752),(572,824)]),np.float32([(572+110*q,304-14*q),(788,360),(788,752),(572+110*q,824+26*q)]));l=cv2.warpPerspective(_w11['dm'],M,(W,H));return np.clip(_w11['dl'].astype(np.float32)*(1-l[...,3:])+l[...,:3]*255*(1-.12*q),0,255).astype(np.uint8)
def scVE(T,i):                                                      # как всё началось: он держал дверь другим — и остался последним
    s2=T>=94.6;dv=1-.42*max(0,math.sin((T-90.9)*3.6))**3 if not s2 else 1.
    if s2: z=key(T,(94.6,1.25),(98.7,2.25));cx=key(T,(94.6,900),(98.7,720));cy=key(T,(94.6,560),(98.7,610))
    else: z=key(T,(90.3,1.35),(94.6,1.55));cx,cy=930,520
    C=DVR().view(z,cx,cy);p=(1-dv)/.42;b=dvA(p);dim=1. if not s2 else key(T,(94.8,1.),(97.6,.34));bg=light(C.bg(b),dim)
    if not s2:
        for j,(n,a) in enumerate((('kr',90.45),('bd',91.65),('my',92.95))):
            u=(T-a)/1.25
            if not 0<u<1.: continue
            X,Y,m=C.P(2.1-1.75*u,1.2+5.6*u,0);q=ballat(bg.copy(),n,dict(LAUGH if j%2 else GRIN,yaw=.0),i,X,Y,.42*m,.5*abs(math.sin(u*10))*m,0.,.12*math.sin(u*10))
            if 1.2+5.6*u>5.2: q_,r_=C.P(-1.22,5.2,2.92),C.P(1.22,5.2,0);x0,y0,x1,y1=int(q_[0]),int(q_[1]),int(r_[0]),int(r_[1]);bg=bg.copy();bg[y0:y1,x0:x1]=q[y0:y1,x0:x1]
            else: bg=q
    X,Y,m=C.P(-1.42+.24*p,3.35,0);rev=1. if not s2 else key(T,(95.0,.99),(97.9,.0));g=dict(FLAT,U=.22,D=.17,ps=.11,bt=.10,mc=-.06,mw=.24) if not s2 else fseq(T,(0,0,dict(CALM,U=.23,mc=.02)),(95.6,.6,dict(WORRY,U=.23,mc=-.05)),(97.0,.4,dict(CALM,lid=.4)))
    bg=ten(bg.copy(),'nz',blink(dict(g,yaw=-.30 if not s2 else key(T,(94.6,.5),(95.4,.5),(96.2,.0)),px=-.2 if not s2 else 0),'nz',T),i,X,Y,.46*m,rev=rev,h=0,sq=.16*p,rot=-(.06+.20*p+.02*math.sin(T*38)) if not s2 else .10*(1-ease((T-95)/1.)),evil=0.,look=(0,.1))
    return fade(vign(bg,.35 if not s2 else key(T,(94.6,.35),(97.8,.75))),max(0,1-(T-90.3)/.10) if T<91 else max(0,1-abs(T-94.6)/.08),255 if T<91 else 0)
def scVF(T,i):                                                      # Бразилия за сеткой
    v=im_('vsp4.jpg');q=1.04+.05*(T-98.6);v=cv2.warpAffine(v,np.float32([[q,0,1050*(1-q)],[0,q,600*(1-q)]]),(W,H));return fade(v,max(0,1-(T-98.6)/.12)*.85,255)
def scVG(T,i): return scF1(12.95+(T-105.4)*1.25,i)
# ---------- склейка: (с какой секунды, сцена или сдвиг к старому счёту)
MT=((0,0.),(67.1,scVA),(72.5,-1.6),(74.5,scVB),(78.95,-1.5),(80.3,scVC),(84.5,9.6),(87.4,scVD),(90.3,scVE),(98.6,scVF),(100.6,11.9),(102.7,12.2),(105.4,scVG),(108.4,12.8),(111.5,13.2))
SC11=((0,scF1),(16.6,scF2),(27.5,scF3),(48.,scF4),(154.05,scF5),(166.35,scF6),(181.85,scF7))
def frame(i):
    T=i/30;q=[g for a,g in MT if T>=a-1e-6][-1]
    if callable(q): return hudf(q(T,i),90.)
    t=T+q;return hudf([g for a,g in SC11 if t>=a-1e-6][-1](t,i),t)
NF=int(TEND11*30)
if __name__=='__main__': main('11',frame,NF)
