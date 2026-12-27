# et12.py — ЛАБИРИНТ (15,6 с), между этажом 0 и этажом 1. python3.12 et12.py s лист.jpg t… | r от до [шаг сдвиг] → f12/
from akt import *
import et0 as Q0
_LS12={}
rep(_LS12);TEND12=15.6;TA,TB_,TC_,TD_=0.,4.8,8.3,11.9
for _k,_v in dict(ALL_=ALL).items(): pass
ORD=('us','it','br','au','in','jp','de','eg','gb','ru')
RUNF={'us':WIDE,'it':WIDE,'br':SCARE,'au':ARC,'in':WIDE,'jp':dict(WORRY,cu=-.04,cl=.14,mw=.14),'de':SCARE,'eg':ARC,'gb':dict(WORRY,cu=-.05,cl=.15,mw=.18),'ru':dict(FLAT,bt=.10)}
# ---------- вид сверху
_L={};HH=3.3
def lab():
    if 'l' not in _L:
        I=cv2.imread(Z+'e/labirint_b.jpg')[...,::-1].astype(np.float32);g=I.mean(2,keepdims=True);I=g+(I-g)*1.38;_L['l']=np.clip(I*np.array((1.02,.97,.80),np.float32),0,255).astype(np.uint8)
    return _L['l']
LC=lambda:Cam((0,-4.6,27),(0,-.15,0),1728.)
def view12(z,cx,cy,sx=0,sy=0):
    C=LC().view(z,cx,cy,sx,sy);I=lab();q=1920/I.shape[1];a,b=C.T(0,0);return C,cv2.warpAffine(I,np.float32([[z*q,0,a],[0,z*q,b]]),(W,H),flags=cv2.INTER_AREA if z*q<.9 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def path(P):
    o=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=abs(c-a)+abs(d-b);o+=[(a+(c-a)*k/n,b+(d-b)*k/n) for k in range(n)]
    return [((i-7)*2.,(4-j)*2.) for i,j in o+[P[-1]]]
def al(R,s): s=cl(s,0,(len(R)-1)*2-.001);i=int(s/2);f=s/2-i;a,b=R[i],R[i+1];return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
def als(R,s,w=.45): p=[al(R,s+q*w) for q in(-1,-.5,0,.5,1)];return sum(q[0] for q in p)/5,sum(q[1] for q in p)/5
PA=path([(1,1),(5,1),(5,3),(3,3),(3,7),(5,7),(5,5),(7,5),(7,1),(11,1),(11,3)])
PR=path([(13,5),(9,5),(9,3),(13,3),(13,5),(9,5)])
def dark12(bg,C,R,s0,s1,t):                                         # чернота, залившая пройденный путь
    s,c=surf();q=s0
    while q<s1:
        X,Y,m=C.P(*al(R,q),0);r=m*(2.5+.35*math.sin(q*2+t*5));g=cairo.RadialGradient(X,Y,r*.42,X,Y,r);g.add_color_stop_rgba(0,.008,.008,.012,.96);g.add_color_stop_rgba(1,.008,.008,.012,0);c.set_source(g);c.arc(X,Y,r,0,7);c.fill();q+=.6
    return lay(bg,s)
def tenS(bg,C,x,y,t,tg,eye=1.,grin=1.,look=(0,0),k=.62,arms=1):     # Тень сверху; tg — куда тянет руки
    X,Y,m=C.P(x,y,.5);s,c=surf()
    for i in range(2 if arms else 0):
        sg=i*2-1;w=.80+.20*math.sin(t*7+i*2.5);dx,dy=tg[0]-X,tg[1]-Y;d=math.hypot(dx,dy)+1e-6;nx,ny=-dy/d,dx/d;p2=(X+dx*w+nx*sg*m*.55,Y+dy*w+ny*sg*m*.55);tubec(c,[(X+nx*sg*m*.6,Y+ny*sg*m*.6),((X+p2[0])/2+nx*sg*m*1.0,(Y+p2[1])/2+ny*sg*m*1.0),p2],m*.20,m*.10);handc(c,*p2,math.atan2(dy,dx),m*.30,.15+.5*(1-w),t)
    shadow(c,X,Y,m*k,t,.45+.2*math.sin(t*6),eye,grin,look);return lay(bg,s)
def runner(bg,C,R,n,s,t,i,g,r=.56,side_=0.,rev=1,stop=0.):          # шарик бежит по дорожке
    a=als(R,s);b=als(R,s+.6*rev);dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy)+1e-6;dx,dy=dx/d,dy/d;x,y=a[0]-dy*side_,a[1]+dx*side_;X,Y,m=C.P(x,y,0);f=2.9+.25*(ALL.index(n)%4);u=t*f+PH[n];h=.30*abs(math.sin(math.pi*u))*(1-stop);sq=.16*max(0,1-h/.09)*(1-stop);yw=cl(dx*1.0,-.62,.62)*(1-.4*stop)
    return ball(bg,n,dict(g,yaw=yw,px=cl(dx*1.4,-.85,.85),py=cl(-dy*.7,-.6,.6),pitch=-.22*cl(dy,-1,1)*(1-stop)),i,X,Y+r*m*.35,r*m,h*m,sq,(.10*math.sin(math.pi*u)+.10*dx)*(1-stop),UPS(0.,t*17+PH[n],.30*(1-stop)+.05),dark=.04)
def scA12(t,i):
    s0=14.5+7.3*t;hd=s0-9.6-2.5-.7*(1-ease(t/1.2))+.35*math.sin(t*3);c_=[sum(q)/3 for q in zip(als(PA,s0-1.5,2.),als(PA,s0-6.,2.),als(PA,s0-11.,2.))];C0=LC();C0.view(1,960,540);q=C0.P(*c_,0);z=key(t,(0,1.50),(4.8,1.55));C,bg=view12(z,q[0],q[1],5*math.sin(t*31),4*math.cos(t*27))
    bg=dark12(bg,C,PA,-2,hd,t);tg=C.P(*al(PA,hd+2.6),.3);x,y=als(PA,hd);bg=tenS(bg,C,x,y,t,tg,look=(cl((tg[0]-C.P(x,y,.5)[0])/160,-1,1),cl((tg[1]-C.P(x,y,.5)[1])/160,-1,1)))
    L=[(n,s0-.98*k+.16*math.sin(t*2.3+k*1.7),.26*math.sin(t*1.9+k*2.4)) for k,n in enumerate(ORD)]
    for n,s,sd in sorted(L,key=lambda q:-al(PA,q[1])[1]): bg=runner(bg,C,PA,n,s,t,i,dict(RUNF[n]),side_=sd)
    return fade(vign(bg,.42),max(1-ease(t/.22),ease((t-4.68)/.12)))
# ---------- тупик: стена из фанеры
HIT=lambda k:.50+.13*k
WX=3.35
def plank(bg,T,z,a):                                                # перегородка поперёк коридора: a — на сколько упала вправо
    m=192*z;X,Y=T(*V_(WX,-2.6,0));hh=T(*V_(0,0,0))[1]-T(*V_(0,0,HH))[1]+m*.62;s,c=surf();c.translate(X,Y);c.rotate(a);w=m*1.05
    c.rectangle(-4,-hh,w+8,hh);c.set_source_rgb(.13,.07,.02);c.fill();g=cairo.LinearGradient(0,0,w,0);g.add_color_stop_rgb(0,.93,.70,.24);g.add_color_stop_rgb(.55,.80,.56,.17);g.add_color_stop_rgb(1,.52,.33,.09);c.rectangle(0,-hh+4,w,hh-8);c.set_source(g);c.fill()
    c.set_source_rgba(.35,.20,.05,.55);c.set_line_width(3)
    for k in range(1,9): c.move_to(w*k/9,-hh+6);c.line_to(w*k/9,-6);c.stroke()
    for k in range(4):
        for j in range(9): x_,y_=w*(k*2+1.5)/9,-hh*(j+.7)/9.5;c.move_to(x_-9*z,y_);c.line_to(x_,y_-13*z);c.line_to(x_+9*z,y_);c.stroke()
    c.rectangle(0,-m*.24,w,m*.22);c.set_source_rgb(.36,.19,.07);c.fill()
    pass
    return lay(bg,s)
def scB12(t,i):
    u=t-TB_;fall=ease((u-2.55)/.42)**1.6;cr=max(0,1-abs(u-2.2)/.25);z=key(t,(TB_,1.12),(TB_+.6,1.20),(TB_+2.0,1.36),(TB_+3.5,1.20));cx=2880+192*key(t,(TB_,-1.0),(TB_+.5,.6),(TB_+2.2,.9),(TB_+2.7,1.2),(TB_+3.5,4.6));k=sum(max(0,1-abs(u-HIT(j)-.03)/.09) for j in range(10));k+=1.6*max(0,1-abs(u-2.98)/.10);bg,T=side(t,stena(0),cx,600,z,7*k*math.sin(t*90),6*k*math.cos(t*77));m=192*z
    ed=-9.6+3.1*ease((u-1.55)/1.2)+2.2*ease((u-2.7)/.8)                # чернота слева
    X,Y=T(*V_(ed,-.4,1.75));s,c=surf();g=cairo.LinearGradient(X-m*2,0,X+m*3.4,0);g.add_color_stop_rgba(0,.01,.009,.012,1);g.add_color_stop_rgba(.55,.01,.009,.012,.8);g.add_color_stop_rgba(1,.01,.009,.012,0);c.set_source(g);c.paint()
    if u>1.4:
        shadow(c,X,Y,m*.95,t,.45,1,1,(.9,.1));w=.5+.5*math.sin(u*5);p2=(X+m*(2.6+.8*w),Y+m*(-.7+.3*w));tubec(c,[(X+m*1.1,Y-m*.4),(X+m*1.9,Y-m*1.5),p2],m*.17,m*.12);handc(c,*p2,.35,m*.42,.2+.4*(1-w),t)
    bg=lay(bg,s);sway=.03*math.sin(u*60)*cr+sum(.035*math.sin((u-HIT(j))*40)*math.exp(-(u-HIT(j))*9) for j in range(10) if u>HIT(j));bg=plank(bg,T,z,sway+fall*1.50)
    for k_,n in sorted(enumerate(ORD),key=lambda q:-(q[0]%2)):
        r=RB[n];h0=HIT(k_);y=-1.15 if k_%2==0 else -.55;x1=WX-.42-.60*k_;v=8.2
        if u<h0: x=x1-v*(h0-u);h=.30*abs(math.sin((u*3+PH[n])*math.pi));sq=0;ro=.18;g=RUNF[n];yw=.55
        else:
            a=u-h0;push=sum(.10*math.exp(-(u-HIT(j))*7)*(u>HIT(j)) for j in range(k_+1,10));x=x1+.16*math.exp(-a*6)+push-.05;sq=-.25*math.exp(-a*5)-.14*sum(math.exp(-(u-HIT(j))*8) for j in range(k_+1,10) if u>HIT(j));h=.05*math.exp(-a*3);ro=.03*math.sin(t*9+k_);yw=.45
            g=DIZZY if a<.45 and n!='us' else (dict(DIZZY) if n=='us' and u<1.7 else dict(FLAT,bt=.10,mc=-.07,lid=.35) if n!='us' else dict(SMILE,U=.24,ps=.08,mc=.10,mw=.30))
            if u>2.05: g=RUNF[n] if n!='ru' else dict(FLAT);yw=-.45;x+=.10*ease((u-2.05)/.4)
            if u>2.62: b=u-2.62-.035*k_;b=max(0,b);yw=.55;x+=.4*b+7.5*b*b*1.1;h=.34*abs(math.sin((b*3.2)*math.pi));ro=.2*ease(b/.2);sq=0
        X_,Y_=T(*V_(x,y,0));bg=ball(bg,n,dict(g,yaw=yw,px=cl(yw*1.3,-.8,.8)),i,X_,Y_,r*m,h*m,sq,ro,UPS(0.,t*15+PH[n],.25 if u<h0 or u>2.6 else .10),dark=.05)
    if fall>0 and u>2.95:                                            # пыль
        s,c=surf();a=(u-2.95)/.55;rn=random.Random(3)
        for q in range(26): X,Y=T(*V_(WX+.3+q*.13,-2.4,0));c.arc(X,Y-m*.35*a*rn.random()*2,m*(.10+.34*a)*rn.uniform(.5,1.2),0,7);c.set_source_rgba(.86,.74,.46,.55*max(0,1-a));c.fill()
        bg=lay(bg,s)
    return fade(vign(bg,.42),max(1-ease(u/.10),ease((u-3.40)/.10)))
# ---------- обежали круг и догнали её сами
def scC12(t,i):
    u=t-TC_;st_=ease((u-1.45)/.22);tn=ease((u-2.15)/.75);bk=max(0,u-2.98);shs=13.2+1.5*u-.0*st_ if u<1.6 else 13.2+1.5*1.6;lead=2.2+(shs-3.05-2.2)*min(1,u/1.62)**.85;lead-=0 if bk<=0 else 13*bk*bk
    sh_=al(PR,shs);C0=LC();C0.view(1,960,540);q0=C0.P(11-7*0-3.0,0,0);mid=((9-7)*2+4.4,0.);qa=C0.P(*mid,0);hd=al(PR,shs-1.6);qb=C0.P(hd[0],hd[1]-.2,0);e=ease((u-1.35)/.55)*(1-.55*ease(bk/.4));z=1.92+(3.1-1.92)*e;jol=max(0,1-abs(u-3.02)/.18);C,bg=view12(z,qa[0]+(qb[0]-qa[0])*e,qa[1]+(qb[1]-qa[1])*e,9*jol*math.sin(t*95),8*jol*math.cos(t*83))
    X,Y,m=C.P(*sh_,.5);s,c=surf();g=cairo.RadialGradient(X+m*.6,Y,m*.8,X+m*.6,Y,m*3.4);g.add_color_stop_rgba(0,.01,.01,.014,.85);g.add_color_stop_rgba(1,.01,.01,.014,0);c.set_source(g);c.paint();bg=lay(bg,s)
    grin=ease((u-2.75)/.2);tgx=(X+m*(3.4 if tn<.5 else -2.3),Y+m*.1);arm=1 if tn<.05 or tn>.9 else 0;lk=(1.4-2.4*tn,.05);sd=1-tn
    def shad(bg):
        bg=tenS(bg,C,sh_[0]+.10*math.sin(u*6)*(1-st_),sh_[1],t,tgx,0.,0.,arms=arm)
        if tn>.12:                                                  # глаза выезжают из-за края: поворачивается
            s,c=surf();shadow(c,X+m*.72*(1-tn),Y,m*.62*(1-.25*(1-tn)),t,.2+.5*grin,ease((tn-.12)/.4),grin,(-.9,.05),body=0);bg=lay(bg,s)
        return bg
    L=[(n,lead-1.0*k-(0 if u<1.6 else .0),.24*math.sin(k*2.4+u*1.5*(1-st_))) for k,n in enumerate(ORD)];O=sorted(L,key=lambda q:-al(PR,q[1])[1]);done=False
    for n,s_,sd_ in O:
        k=ORD.index(n);jj=jmp(u,1.62+.03*k,1.5)+jmp(u,2.92+.02*k,2.6);g=RUNF[n] if u<1.55 or u>2.92 else dict(SURP,U=.27,ps=.07,mc=-.05) if n!='ru' else dict(SURP);rv=1 if bk<=.05 else -1
        a=als(PR,s_);
        if st_>.5 and bk<=.05:
            x,y=a[0],a[1];X_,Y_,m_=C.P(x,y+sd_*.6,0);dr=.62 if a[1]>.5 and abs(a[0]-4)>.6 else .2;trem=.015*math.sin(t*50+k);bg=ball(bg,n,dict(g,yaw=dr,px=.8,py=-.15),i,X_,Y_+.56*m_*.35,.56*m_,jj*m_,sqj(u,1.62+.03*k,1.5)+.02*math.sin(t*44+k),trem-.12*math.exp(-max(0,u-1.6)*6),UPS(0.,t*4+PH[n],.10),dark=.04)
        else: bg=runner(bg,C,PR,n,s_,t,i,dict(g),side_=sd_,rev=rv)
    bg=shad(bg)
    return fade(vign(bg,.42),max(1-ease(u/.10),ease((u-3.48)/.10)))
# ---------- рука ищет над головами
XD={'ru':-3.75,'gb':-2.95,'jp':-2.15,'in':-1.3,'eg':-.45,'de':.42,'it':1.25,'br':2.1,'au':2.95,'us':3.75}
SN=1.95
def scD12(t,i):
    u=t-TD_;dv=ease((u-2.72)/.16);fl=max(0,u-2.86);z=key(t,(TD_,1.10),(TD_+1.5,1.18),(TD_+1.85,1.75),(TD_+2.35,1.75),(TD_+2.55,1.25),(TD_+3.7,1.18));cx=2880+192*key(t,(TD_,0),(TD_+1.5,.1),(TD_+1.85,.42),(TD_+2.35,.42),(TD_+2.55,.2),(TD_+3.7,.2));cy=key(t,(TD_,560),(TD_+1.5,560),(TD_+1.85,640),(TD_+2.35,640),(TD_+2.55,570));jl=max(0,1-abs(u-SN-.05)/.14)+1.4*max(0,1-abs(u-2.9)/.14);bg,T=side(t,stena(0),cx,cy,z,9*jl*math.sin(t*90),8*jl*math.cos(t*80));m=192*z;bg=light(bg,.62-.10*(math.sin(t*37)>.8))
    if fl>0:                                                        # пол раскрылся
        k=ease(fl/.16);s,c=surf();A=[T(*V_(x,y,0)) for x,y in((-6.4*k,.88),(6.4*k,.88),(7.0*k,-2.0),(-7.0*k,-2.0))];c.move_to(*A[0]);[c.line_to(*q) for q in A[1:]];c.close_path();c.set_source_rgb(.02,.015,.01);c.fill_preserve();c.set_source_rgb(.30,.19,.06);c.set_line_width(9*z);c.stroke();bg=lay(bg,s)
    fe=int(T(*V_(0,-2.0,0))[1]);keep=bg[max(0,min(H,fe)):].copy()
    for n in sorted(XD,key=lambda q:q!='de'):
        x=XD[n];k=ALL.index(n);r=RB[n];trem=.012*math.sin(t*52+k*2);g=dict(SCARE,cl=.0,mw=.16,mc=-.10,U=.25) if k%3 else dict(WORRY,U=.10,D=.03,mc=-.12,bt=-.2);hx=key(t,(TD_,-6.6),(TD_+1.75,.15),(TD_+2.3,.42));yw=cl((hx-x)*.25,-.5,.5);h=0.;s_=.03*math.sin(t*40+k);py=-.7 if abs(hx-x)<1.6 else -.2
        if n=='ru': g=dict(FLAT,bt=.05);py=-.4
        if n=='de':
            tw=ease((u-1.25)/.4)*(u<SN);g=dict(WORRY,U=.20-.12*tw,D=.14,by=-.45-.05*tw,bt=-.2,cu=-.05*tw,cl=.20*tw,mw=.17+.05*tw,mc=-.05);s_-=.16*tw;yw*=(1-tw)
            if u>SN: g=dict(SCARE,U=.02,D=.0,cl=.42,mw=.30,cu=-.05) if u<SN+.16 else dict(SURP,U=.28,ps=.06,mc=-.10,mw=.16);h=jmp(u,SN,1.6);s_=.26*math.exp(-(u-SN)*7);yw=0;py=-.9*ease((u-SN-.3)/.2)
        elif u>SN+.12 and u<2.75: yw=cl((.42-x)*.6,-.62,.62);py=0;g=dict(FLAT,U=.27,ps=.07,mc=-.09,bt=.06)
        elif u>=2.75: g=RUNF[n] if n!='ru' else SURP
        X,Y=T(*V_(x+trem,.32 if n!='de' else .18,0));dr=0.
        if fl>0: f=max(0,fl-.05-.02*(k%5));dr=.5*13*f*f-.35*math.sin(math.pi*min(1,f/.18))*(f<.18);h=0;s_=-.18*min(1,f*5)
        if dr<6: bg=ball(bg,n,dict(g,yaw=yw,px=cl(yw*1.4,-.85,.85),py=py),i,X,Y+dr*m,r*m,h*m,s_,trem*3+(fl*1.5*(-1)**k if fl>0 else 0),UPS(min(1.,max(0,fl)*4),t*9+k,.12),dark=min(.8,.12+max(0,dr)*.25),shade=.55 if fl<=0 else 0.)
    if fl>0: bg=bg.copy();bg[max(0,min(H,fe)):]=keep
    if n and 0<=u: 
        s,c=surf();hx=key(t,(TD_,-6.8),(TD_+.55,-3.6),(TD_+.75,-3.4),(TD_+1.15,-1.5),(TD_+1.3,-1.4),(TD_+1.75,.15),(TD_+SN,.42),(TD_+3.7,.42));hz=2.35+.10*math.sin(u*5)-.0;hz=hz+.18*ease((u-SN)/.12)*(1-dv)-1.75*dv+.35*ease((u-3.1)/.3);X,Y=T(*V_(hx,-.2,hz));p0=T(*V_(hx-5.2,-.2,2.9));tubec(c,[p0,(X-m*1.9,Y-m*1.15),(X,Y)],m*.24,m*.16,140);handc(c,X,Y,math.pi/2-.25+.15*math.sin(u*3)*(1-dv),m*.52,.10+.25*math.sin(u*9)**2*(u<SN)+.75*dv,t);bg=lay(bg,s)
    if u<1.0 or 1: 
        s,c=surf();g=cairo.LinearGradient(0,0,760,0);g.add_color_stop_rgba(0,.01,.009,.012,.96);g.add_color_stop_rgba(1,.01,.009,.012,0);c.set_source(g);c.paint();bg=lay(bg,s)
    return fade(vign(bg,.5),max(1-ease(u/.12),ease((u-3.35)/.25)))
SC12=((0,scA12),(TB_,scB12),(TC_,scC12),(TD_,scD12))
def frame(i): t=i/30;return hud([g for a,g in SC12 if t>=a-1e-6][-1](t,i),99,1.-ease((t-15.25)/.25))
NF=int(TEND12*30)
if __name__=='__main__': main('12',frame,NF)
