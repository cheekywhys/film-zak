# et3.py — ЭТАЖ 3, пустыня (96,5 с). python3.12 et3.py s лист.jpg t… | r от до [шаг сдвиг] → f3/
import et2 as E2
from et2 import *
_LS3={66:1.9,67:6.5,68:9.5,69:18.4,70:20.9,71:22.9,72:26.2,73:31.4,74:35.0,75:39.1,76:43.0,77:48.5,78:51.6,79:58.4,80:59.6,81:60.7,82:62.1,83:63.7,84:65.3,85:66.6,86:68.4,87:71.1,88:73.2,89:76.3,90:82.3,91:88.2,92:91.2}
rep(_LS3);TEND3=96.5
W1,N1,M1,C1_,R1_,L1_=16.3,29.1,39.0,47.75,76.1,81.0                  # переход, стена, лампа, цепочка, бегом, лифт
A3=['us','br','jp','de','it','in','au','eg'];DEAD={'ru':-1,'gb':-1}
DES=lambda:CamY((0,-5.2,1.75),(.2,12,2.85),1226.7);NEB=lambda:CamY((5,17.5,2.162),(5,26,2.062),1280.);LFT=lambda:CamY((0,-5.1,1.62),(0,3,1.72),1386.7)
AN.update(ke=(500,498,324.))
G1={'in':(-3.35,.75),'us':(-2.05,.45),'br':(-.75,.35),'jp':(-1.45,1.75),'eg':(.55,.40),'it':(1.30,1.85),'de':(1.90,.50),'au':(3.25,.70)}
LF3={'us':.55,'br':.72,'eg':.85,'in':1.0,'de':1.1,'jp':1.25,'au':1.35,'it':1.5}
SXF=[None]                                                          # добавка к пружинам одежды: SXF[0](n,t,S)
def bodm(bg,C,n,t,i,M,F_,key_,T0,T,dk=0.,cap=.6,gz=lambda x,y:0.,shade=.55,rk=1.):
    x,y,h,s,ro,yw=M(n,t);X,Y,m=C.P(x,y,gz(x,y));r=RB[n]*(rk(n) if callable(rk) else rk);f=lambda v,n=n,r=r:(lambda w:(w[0]/r,w[2]/r,w[4],w[5]))(M(n,v+T0));S=st(key_,n,f,T,cap=cap)(max(0.,t-T0));S=SXF[0](n,t,S) if SXF[0] else S;g=F_(n,t);px=g.get('px',0) or cl(yw*1.1,-.8,.8)
    return ball(bg,n,dict(g,yaw=yw,px=px),i,X,Y,r*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S,dark=dk,shade=shade)
def dust(bg,C,L,t,gz=lambda x,y:0.):                                # песок из-под падающих: L — [(t0,x,y,сила)]
    s,c=surf();rn=random.Random(5)
    for t0,x,y,k in L:
        u=t-t0
        if 0<u<1.0:
            X,Y,m=C.P(x,y,gz(x,y))
            for _ in range(12): a=rn.random()*3.14;d=(.40+.85*(1-math.exp(-u*3.5)))*m*k*(.5+.6*rn.random());c.set_source_rgba(.93,.76,.50,.20*(1-u));c.arc(X+math.cos(a)*d*1.25,Y-math.sin(a)*d*.5+40*u*u,m*k*(.05+.15*u)*(.6+rn.random()),0,7);c.fill()
        else: [rn.random() for _ in range(24)]
    return lay(bg,s)
# ---------- А. будто настоящая пустыня
def m3(n,t):
    x,y=G1[n];k=ALL.index(n);ro,s=idle(n,t);yw=look(n,t,{q:v[0] for q,v in G1.items()});b=bounce(t,LF3[n],5.6);FT3=math.sqrt(2*5.6/15);h=0.
    if b is None: return x,y,9.,0,0,0
    T=LF3[n]+FT3;w=ease((t-T-.7)/.5);h=b[0];s=b[1]+s*w;ro=ro*w+(1-ease((t-LF3[n])/FT3))*1.8*(1 if x<0 else -1)
    if n=='br':
        for q in(1.95,3.2,4.6): h+=jmp(t,q,2.8);s+=sqj(t,q,2.8)
        yw=yw if t<2 or t>6.2 else .25*math.sin(t*2.2)
    if n=='us':
        for q in(6.5,7.6,8.4): h+=jmp(t,q,2.6);s+=sqj(t,q,2.6)
    if n=='eg': f=ease((t-9.3)/.4);y-=.30*f;h+=.55*math.sin(math.pi*cl((t-9.3)/.4));ro+=.05*math.sin((t-9.5)*1.6)*f;yw=yw*(1-f)+f*key(t,(9.5,-.35),(10.6,-.3),(11.0,.35),(12.4,.3),(12.8,0),(16.3,0))
    if t>14.9 and n!='eg': h+=jmp(t,15.0+.07*(k%5),1.3)
    if n in('it','jp','in','au') and 2.4<t<6: h+=jmp(t,2.9+.25*(k%4),1.8)
    return x,y,h,s,ro,yw
def f3(n,t):
    k=ALL.index(n);T=LF3[n]+.86;g=fseq(t,(0,0,(WIDE,SCARE,ARC)[k%3]),(T,.1,DIZZY),(T+.45+.1*(k%3),.25,dict(SURP,py=-.6)),(3.2+.15*k,.4,dict(SMILE,mc=.09) if n!='eg' else BASE['eg']))
    if n=='br': g=fseq(t,(0,0,g),(1.85,.12,dict(GRIN,py=-.5)),(6.4,.3,dict(SMILE,mc=.10)))
    if n=='us': g=fseq(t,(0,0,g),(6.35,.15,GRIN),(9.3,.3,dict(CALM,mc=.07)))
    if n=='eg': g=fseq(t,(0,0,g),(9.3,.25,dict(FLAT,lid=.55,by=-.38,mc=.06,mw=.24)))
    if t>13.5 and n=='jp': g=mix(g,dict(CALM,py=-.6,mc=-.03),ease((t-13.5)/.4))
    return g
def scG3(t,i):
    z=key(t,(0,1.0),(1.6,1.02),(1.9,1.42),(6.1,1.5),(6.45,1.45),(9.1,1.5),(9.45,1.55),(15.9,1.95));cx=key(t,(0,960),(1.6,960),(1.9,790),(6.1,780),(6.45,560),(9.1,560),(9.45,1040),(15.9,1060));cy=key(t,(0,540),(1.6,560),(1.9,640),(6.1,600),(6.45,680),(9.1,680),(9.45,690),(15.9,730));q=[sh(t,LF3[n]+.86,8,9) for n in A3]
    C=DES().view(z,cx,cy,sum(a[0] for a in q),sum(a[1] for a in q));bg=C.bg(im_('pustynya_A.jpg'))
    for n in sorted(A3,key=lambda q:-G1[q][1]):
        if m3(n,t)[2]<8: bg=bodm(bg,C,n,t,i,m3,f3,'G3',0.,16.5,cap=.9)
    bg=dust(bg,C,[(LF3[n]+.86,*G1[n],1.1) for n in A3],t);f=1-ease((t-.15)/.9);bg=fade(bg,f,255) if t<1.1 else bg
    return fade(vign(bg,.22),ease((t-16.1)/.2))
# ---------- Б. три часа пути: вид сбоку
_SL={}
def strip(f):                                                       # бесшовная полоса: конец перетекает в начало
    if f not in _SL:
        a=spr(f);k=4608/a.shape[1];P=int(3840/k);o=a.shape[1]-P;u=np.linspace(1,0,o)[None,:,None].astype(np.float32);b=a[:,:P].copy();b[:,:o]=a[:,:o]*(1-u)+a[:,P:]*u;_SL[f]=np.concatenate([b,b[:,:2400]],1)
    return _SL[f]
WX={'it':150,'de':375,'in':600,'jp':800,'au':1015,'br':1245,'us':1480,'eg':1735};GY=905
KEV=lambda t:(1900-(t-17.0)*640)
def m4(n,t):
    k=ALL.index(n);fq=1.35+.08*(k%4)+(.5 if n=='us' else 0);p=(t*fq+PH[n]);h=(.20 if n not in('it','in') else .10)*abs(math.sin(math.pi*p));s=.13*max(0,1-abs(math.sin(math.pi*p))*3);ro=.07*math.sin(math.pi*p)+.08;x=WX[n]/200.+.10*math.sin(t*.9+PH[n]);yw=.55;c=cur(t)
    if c and WHO[c]==n: yw=.12
    if n=='eg' and 20.8<t<22.7: yw=-.25
    if n=='au' and 22.8<t<26: yw=key(t,(22.8,.5),(23.1,.1),(24.2,.1),(24.5,-.2),(26,.1))
    if n=='us' and t>26: yw=.1 if t<27.6 else .6;h+=jmp(t,26.2,2.)+jmp(t,27.0,2.);x+=7.5*max(0,(t-27.7))**2
    return x,0.,h,s,ro,yw
def f4(n,t):
    g=dict(us=dict(CALM,mc=.05,mw=.24),br=dict(CALM,lid=.6,mc=-.02),de=dict(FLAT,lid=.6,mc=-.05),it=dict(DIZZY,mc=-.12),jp=dict(FLAT,lid=.4),au=dict(SMILE,lid=.7),eg=dict(FLAT,lid=.5,mc=.05,by=-.36))
    g['in']=dict(DIZZY,bt=-.18,mc=-.12);a=g[n]
    if n=='us' and t>26: a=dict(GRIN,cl=.24)
    if n=='us' and t>27.7: a=dict(LAUGH)
    if n in('br','it','in','de','au') and t>28: a=mix(a,SURP,ease((t-28)/.2))
    return a
def scW(t,i):
    z=key(t,(16.3,1.0),(18.0,1.02),(18.4,1.75),(20.6,1.8),(20.9,1.75),(22.6,1.7),(22.9,1.65),(26.0,1.65),(26.3,1.5),(27.6,1.45),(28.0,1.0),(29.1,1.0));cx=key(t,(16.3,960),(18.0,960),(18.4,640),(20.6,650),(20.9,1500),(22.6,1500),(22.9,1030),(26.0,1040),(26.3,1420),(27.6,1420),(28.0,960));cy=key(t,(16.3,540),(18.,540),(18.4,770),(27.6,770),(28.0,540));cx=cl(cx,960/z,1920-960/z);cy=cl(cy,540/z,1080-540/z);TX=lambda x,y:((x-cx)*z+960,(y-cy)*z+540);d=(t-16.3)*640
    if 'sky2' not in F._I: F._I['sky2']=cv2.imread(Z+'tex/sky2.png')[...,::-1].copy()
    a=F._I['sky2'];sx=(d*.03)%1000;k=z*.95;a_,b_=TX(-sx*.95,-60);bg=cv2.warpAffine(a,np.float32([[k,0,a_],[0,k,b_]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    s,c=surf();X,Y=TX(1330-sx*.2,170);g=cairo.RadialGradient(X,Y,30*z,X,Y,330*z);g.add_color_stop_rgba(0,1,.97,.80,.95);g.add_color_stop_rgba(.17,1,.95,.75,.85);g.add_color_stop_rgba(.2,1,.93,.70,.35);g.add_color_stop_rgba(1,1,.92,.7,0);c.set_source(g);c.arc(X,Y,330*z,0,7);c.fill();bg=lay(bg,s)
    for f,y0,v in(('dal',120,.22),('pesok',650,1.)):
        im=strip(f);q=3840/ (im.shape[1]-2400);x0=-((d*v)%3840);a_,b_=TX(x0,y0);bg=paste(bg,im,np.array([[q*z,0,a_],[0,q*z,b_]]))
        if f=='dal': s,c=surf();g=cairo.LinearGradient(0,TX(0,300)[1],0,TX(0,760)[1]);g.add_color_stop_rgba(0,.72,.84,.95,.38);g.add_color_stop_rgba(1,.90,.88,.80,.10);c.set_source(g);X0,Y0=TX(-50,250);X1,Y1=TX(2000,800);c.rectangle(0,Y0,W,Y1-Y0);DM_=bg.copy()
    for j in range(-1,9):                                           # один и тот же камень Кевин, на нём птичка
        kx=KEV(t)+j*1560
        if -300<kx<2300: X,Y=TX(kx,GY-140);bg=prop(bg,'kevin',X,Y,225*z,1.0);hp=8*abs(math.sin(t*7)) if (t*.6)%2>1.6 else 0;q=.25*z;bg=paste(bg,OD['kivi'],np.array([[q,0,X+20*z-q*172],[0,q,Y-168*z-hp*z-q*250]]))
    for n in sorted(A3,key=lambda q:WX[q]%3):
        x,_,h,s_,ro,yw=m4(n,t);X,Y=TX(x*200,GY+(8 if ALL.index(n)%2 else -14));r=RB[n]*215*z;f=lambda v,n=n:(lambda w:(w[0]*.55+(v*3.2)*.10,w[2]/.5,w[4],w[5]))(m4(n,v+16.3));S=st('W3',n,f,13.,cap=.4)(t-16.3);g=f4(n,t)
        if X>-400 and X<2300: bg=ball(bg,n,dict(g,yaw=yw,px=cl(yw,-.8,.8)),i,X,Y,r,(h+bob(n,t)*.3)*215*z,s_+bob(n,t)*.3,ro,S)
    s,c=surf();rn=random.Random(9)                                  # пыль из-под шагов и пот
    for n in A3:
        x,_,h,_1,_2,_3=m4(n,t);X,Y=TX(x*200,GY)
        for q in range(5): u=(t*1.5+rn.random())%1;c.set_source_rgba(.95,.80,.55,.13*(1-u));c.arc(X-(40+190*u)*z,Y-(6+30*u)*z,(8+24*u)*z,0,7);c.fill()
    if 27.75<t<28.6:
        for q in range(26): u=(t-27.75)/.85;c.set_source_rgba(.95,.80,.55,.30*(1-u));c.arc(1440+rn.random()*560*u*2,900-rn.random()*120*u*2,18+60*u*rn.random(),0,7);c.fill()
    return fade(vign(lay(bg,s),.22),max(1-ease((t-16.3)/.2),ease((t-28.95)/.13)))
# ---------- В. небо твёрдое
hzN=lambda x,y:(lambda d,e:.9*max(d,e)*(1+.9*math.sin(x*.33+y*.12)+.5*math.sin(x*.19-y*.31+1)))(cl((y-7)/8),cl((abs(x)-5.5)/6))
BK=30.15;G5={'us':(5.45,25.15),'de':(3.5,22.9),'br':(7.3,23.3),'jp':(8.6,22.2),'eg':(1.9,22.0),'au':(6.55,21.6)}
def m5(n,t):
    x,y=G5[n];ro,s=idle(n,t);yw=look(n,t,{q:v[0] for q,v in G5.items()});h=0.;k=ALL.index(n)
    if n=='us':
        u=cl((t-N1)/(BK-N1));x=3.0+2.45*u;y=19.2+(25.55-19.2)*u;h=.42*abs(math.sin(u*math.pi*3.5));yw=.3*(1-u);ro=.12
        if t>=BK: v=t-BK;sl=ease((v-.35)/.75);h=1.05*(1-sl);s=-.18+.18*sl+.10*math.exp(-v*9)*math.cos(v*40);ro=.25*(1-sl)+.10*math.sin(t*3)*sl*(t<33.5);y=25.55-.75*sl;yw=0 if t<34.8 else yw
        if t>31.3: h+=jmp(t,31.45,1.8);s+=sqj(t,31.45,1.8)
    else:
        a=ease((t-{'de':33.7,'br':33.9,'jp':34.3,'eg':34.2,'au':34.5}[n])/.9);y-=3.4*(1-a);h+=.3*abs(math.sin(a*math.pi*3))*(0<a<1)
        if n=='de': w=ease((t-34.75)/.3)*(1-ease((t-38.6)/.3));x+=.42*w;y+=1.5*w;h+=sum(jmp(t,q,1.1) for q in(35.6,36.9,37.7))*w;yw=(.35*(1-w)+.12*w) if t>34.7 else yw
    return x,y,h,s,ro,yw
def f5(n,t):
    if n=='us': return fseq(t,(0,0,LAUGH),(BK-.12,.08,SCARE),(BK+.02,.04,dict(DIZZY,U=.05,mw=.30,mc=-.02)),(31.2,.2,dict(WORRY,bt=.12,U=.24)),(34.6,.3,dict(FLAT,bt=.05)))
    if n=='de': return fseq(t,(0,0,SURP),(34.8,.2,dict(FLAT,bt=.10,by=-.30,lid=.5,mc=-.07)))
    if n=='jp': return dict(SURP,py=-.6,mc=-.03)
    return dict(SURP,mw=.15,mc=-.03) if n!='eg' else dict(WORRY,U=.25)
def crack(bg,C,t):                                                  # трещины, отбитая краска и под ней знакомые обои
    if t<BK: return bg
    u=t-BK;X,Y,m=C.P(5.55,25.93,hzN(5.5,25.6)+1.62);s,c=surf();rn=random.Random(12);n=22;P=[(X+math.cos(6.283*q/n)*m*.62*(1+rn.uniform(-.3,.3)),Y+math.sin(6.283*q/n)*m*.55*(1+rn.uniform(-.3,.3))) for q in range(n)];k=ease(u/.08)
    c.set_line_cap(1);c.set_line_join(1)
    for q in range(11):
        a=6.283*q/11+rn.uniform(-.2,.2);x,y=X,Y;L=m*rn.uniform(1.0,2.0)*k;c.move_to(x,y)
        for j in range(6): a+=rn.uniform(-.45,.45);x+=math.cos(a)*L/6;y+=math.sin(a)*L/6;c.line_to(x,y)
        c.set_line_width(max(1.5,m*.028));c.set_source_rgba(.16,.18,.20,.85);c.stroke()
    c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgb(.93,.92,.88);c.set_line_width(m*.07);c.stroke_preserve();c.clip();c.set_source_rgb(.74,.58,.16);c.paint()
    for q in range(-12,13): c.set_source_rgba(.52,.38,.07,.55);c.rectangle(X+q*m*.16,Y-m*2,m*.05,m*4);c.fill()
    c.reset_clip()
    for q in range(34):                                             # куски штукатурки
        a=rn.random()*6.283;v0=rn.uniform(1.0,3.4)*m;x=X+math.cos(a)*v0*u*.6;y=Y+math.sin(a)*v0*u*.5-m*1.2*u+m*4.6*u*u;w=m*rn.uniform(.03,.10);r_=rn.random()*6+u*9
        if u<1.6: c.save();c.translate(x,y);c.rotate(r_);c.rectangle(-w,-w*.6,2*w,1.2*w);c.restore();c.set_source_rgb(*((.42,.66,.84),(.90,.90,.87),(.55,.74,.86))[q%3]);c.fill()
    return lay(bg,s)
def stars(bg,X,Y,r,t,k):
    s,c=surf()
    for q in range(5):
        a=t*4+q*1.2566;x=X+math.cos(a)*r*1.05;y=Y-r*1.95+math.sin(a)*r*.26;c.save();c.translate(x,y);c.rotate(a);[c.line_to(math.cos(j*.6283)*r*(.17 if j%2 else .07),math.sin(j*.6283)*r*(.17 if j%2 else .07)) for j in range(10)];c.close_path();c.restore();c.set_source_rgba(1,.84,.18,k);c.fill_preserve();c.set_source_rgba(.45,.28,.0,k);c.set_line_width(2.5);c.stroke()
    return lay(bg,s)
def scN(t,i):
    a=sh(t,BK,30,7);z=key(t,(N1,1.0),(30.0,1.15),(30.2,1.5),(31.1,1.45),(31.4,1.75),(34.2,1.8),(34.7,1.12),(35.0,1.35),(38.4,1.5),(39.,1.45));cx=key(t,(N1,960),(30.2,1010),(34.2,1015),(34.7,960),(35.0,860),(38.4,870));cy=key(t,(N1,600),(30.2,560),(31.1,600),(31.4,640),(34.2,640),(34.7,600),(35.,620),(38.4,620))
    C=NEB().view(z,cx,cy,*a);bg=C.bg(im_('nebo.jpg'));bg=crack(bg,C,t)
    if t>36: # Германия отколупывает небо: свисает клочок
        pass
    for n in sorted(G5,key=lambda q:-m5(q,t)[1]):
        if n!='us' and t<33.6: continue
        bg=bodm(bg,C,n,t,i,m5,f5,'N3',N1,10.2,gz=hzN)
        if n=='us' and BK+.4<t<33.6: x,y,h,*_=m5(n,t);X,Y,m=C.P(x,y,hzN(x,y));bg=stars(bg,X,Y-h*m,.5*m,t,1-ease((t-33.1)/.4))
    bg=dust(bg,C,[(BK+1.05,5.45,24.8,1.)],t,hzN);f=.7*max(0,1-(t-BK)/.12) if t>=BK else 0
    return fade(fade(vign(bg,.22),f,255),1-ease((t-N1)/.12))
# ---------- Г. это не солнце
D0_=47.2;G6=dict(G1,jp=(-.55,.05),br=(-1.75,1.0),eg=(.75,.30),us=(-2.45,.35))
def m6(n,t):
    x,y=G6[n];ro,s=idle(n,t);yw=look(n,t,{q:v[0] for q,v in G6.items()});k=ALL.index(n);h=0.
    if n=='jp': h+=jmp(t,39.15,1.4);s+=sqj(t,39.15,1.4)
    if t>41: yw=yw*.3+.30*ease((t-41)/.4)
    if t>46.2: q=46.35+.05*(k%4);h+=jmp(t,q,1.5);s+=sqj(t,q,1.5);ro+=.012*math.sin(t*50+k)
    return x,y,h,s,ro,yw
def f6(n,t):
    k=ALL.index(n);g=fseq(t,(0,0,dict(WORRY,mc=-.04)),(40.9+.05*k,.25,dict(SURP,py=-.85,px=.5)),(43.0,.4,dict(WORRY,U=.26,ps=.075,py=-.7,px=.45)),(46.3+.03*k,.12,dict((SCARE,WIDE,ARC)[k%3],py=-.5,px=.4)))
    if n=='jp' and t<41.1: g=dict(SURP,mw=.13,mc=-.03,py=-.5)
    if n=='eg' and 42.9<t<46.3: g=dict(WORRY,U=.27,D=.24,ps=.065,py=-.6,px=.4,mc=-.10)
    return g
def scM(t,i):
    z=key(t,(39.,1.45),(41.0,1.5),(42.2,2.7),(42.85,2.75),(43.0,1.12),(45.9,1.22),(46.3,1.9),(47.75,2.1));cx=key(t,(39.,830),(41.,840),(42.2,1235),(42.85,1235),(43.,1010),(45.9,1050),(46.3,1165),(47.75,1165));cy=key(t,(39.,700),(41.,690),(42.2,319),(42.85,319),(43.,560),(45.9,540),(46.3,372),(47.75,372))
    if 42.85<t<43.0: z,cx,cy=(2.75,1235,319) if t<42.93 else (1.12,1010,560)
    if 45.95<t<46.3: z,cx,cy=(1.22,1050,540) if t<46.1 else (1.9,1165,372)
    C=DES().view(z,cx,cy,*sh(t,46.2,8,5));bg=C.bg(im_('pustynya_B.jpg'));fl=1-.25*max(0,1-abs(t-41.7)/.06)-.3*max(0,1-abs(t-45.0)/.07);bg=light(bg,fl);X,Y=C.T(1235,319);R=53*C.z;s,c=surf()
    b=ease((t-46.15)/.35);r=R/(1.08*.285)
    if b>0: shadow(c,X-.42*r,Y+.32*r,r/1.85,t,.25*ease((t-46.7)/.2),0,ease((t-46.45)/.3),(0,0),body=1.);bg=lay(bg,s,b);s,c=surf()
    e2=ease((t-46.3)/.22)*(1-ease((t-47.12)/.07))
    if e2>.02: c.save();c.translate(X-.84*r,Y+.02*r);c.scale(1,e2);c.arc(0,0,R*.92,0,7);c.restore();c.set_source_rgb(1,.98,.90);c.fill()
    p=ease((t-42.25)/.18);lid=ease((t-47.12)/.07) if t>47 else max(0,1-abs(t-42.7)/.07)*(t>42.4)+max(0,1-abs(t-44.4)/.08)
    if p>0:
        lx,ly=(key(t,(42.3,0),(42.5,-.35),(42.8,.0),(43.4,-.42),(46.2,-.45),(46.6,-.30)),key(t,(42.3,0),(42.8,.10),(43.4,.42),(47,.45)))
        if lid>0: c.arc(X,Y,R,0,7);c.clip();c.set_source_rgb(.05,.05,.06);c.rectangle(X-R,Y-R,2*R,2*R*cl(lid));c.fill();c.reset_clip()
        if lid<.8: c.set_source_rgb(.02,.02,.03);c.arc(X+lx*R,Y+ly*R,R*.24*p*(1+.25*math.sin(t*9)*(t<42.6)),0,7);c.fill();(c.arc(X-.84*r+lx*R,Y+.02*r+ly*R,R*.22*e2,0,7),c.fill()) if e2>.3 else 0
    bg=lay(bg,s)
    for n in sorted(A3,key=lambda q:-G6[q][1]): bg=bodm(bg,C,n,t,i,m6,f6,'M3',M1,9.)
    return fade(vign(bg,.3+.3*b),max(1-ease((t-M1)/.12),ease((t-47.17)/.05)))
# ---------- Д. пересчёт в темноте
ORD=['us','br','jp','de','it','in','au','eg'];SP=345
def m7(n,t):
    j=ORD.index(n);ro,s=idle(n,t);h=0.;yw=0.;L=79+j
    h+=jmp(t,LS[L],1.5);s+=sqj(t,LS[L],1.5);ro+=.010*math.sin(t*47+j*3)
    if t>72.1: yw=.62*ease((t-72.6-.10*(7-j))/.5)
    if t>75.95: h+=jmp(t,75.97,2.);yw*=1-ease((t-75.9)/.15)
    return j*SP/300.,0.,h,s,ro,yw
def f7(n,t):
    j=ORD.index(n);g=dict(WORRY,U=.25,D=.22,ps=.085,mc=-.07)
    if n in('eg','jp'): g=dict(CALM,U=.21,mc=-.03)
    if n=='it' and t<51.4: g=dict(WORRY,U=.27,bt=-.24,ps=.07,mc=-.12)
    if 71.05<t<72.2: g=mix(g,dict(SURP,U=.27,D=.25,ps=.06),ease((t-71.6)/.2))
    if t>=72.2: g=dict(SURP,U=.28,D=.26,ps=.05,mw=.13,mc=-.05)
    if t>75.9: g=(SCARE,WIDE,ARC)[j%3]
    return g
def scC3(t,i):
    pts=[(47.75,4.0),(51.3,4.0),(51.6,7.0),(56.9,7.0),(58.2,.35)]+[(LS[79+j]-.05,j+.0) for j in range(8)]+[(70.2,7.0),(70.95,7.75),(72.25,7.75),(72.6,5.3),(73.2,5.6),(75.8,5.6),(75.95,3.5)]
    cx=key(t,*pts)*SP;z=key(t,(47.75,1.35),(51.3,1.55),(51.6,1.45),(56.9,1.3),(57.6,.85),(58.2,1.3),(70.2,1.35),(70.95,1.25),(72.25,1.3),(72.6,.95),(73.2,1.1),(75.8,1.2),(75.95,.72));TX=lambda x,y:((x-cx)*z+960,(y-760)*z+720)
    if 'cb' not in F._I: a=cv2.GaussianBlur(cv2.resize(im_('pustynya_T.jpg'),(480,270)),(0,0),8);F._I['cb']=cv2.convertScaleAbs(cv2.resize(a,(W,H)),alpha=.55)
    bg=cv2.warpAffine(F._I['cb'],np.float32([[1.5,0,-300-cx*.10],[0,1.5,-200]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    s,c=surf();X,Y=TX(0,760);g=cairo.LinearGradient(0,Y-90*z,0,Y+260*z);g.add_color_stop_rgba(0,.10,.085,.08,0);g.add_color_stop_rgba(.25,.12,.10,.09,.9);g.add_color_stop_rgba(1,.03,.03,.04,1);c.set_source(g);c.rectangle(0,Y-90*z,W,900);c.fill();bg=lay(bg,s);gl=ease((t-56.4)/.5)
    if t>69.6 and t<72.62:                                          # девятый в цепочке
        s,c=surf();X,Y=TX(8.05*SP,760-168);e=ease((t-70.75)/.2)*(1-ease((t-72.35)/.12));shadow(c,X,Y,z*100,t,.12*ease((t-71.05)/.1)*(1-ease((t-72.1)/.2)),e,ease((t-71.0)/.35),(-.35,.25),body=1.);hx,hy=TX(7.5*SP-10,760-120);p0=TX(8.05*SP-150,760-170);tubec(c,[p0,((p0[0]+hx)/2,hy+60*z),(hx+26*z,hy)],17*z,13*z);handc(c,hx+26*z,hy,3.0,38*z,.65,t);bg=lay(bg,s,ease((t-69.7)/.4))
    for n in ORD:
        x,_,h,s_,ro,yw=m7(n,t);X,Y=TX(x*300,760)
        if not -260<X<2180: continue
        r=RB[n]*330*z;f=lambda v,n=n:(lambda w:(w[0],w[2]/.5,w[4],w[5]))(m7(n,v+C1_));S=st('C3',n,f,28.6)(t-C1_);cu=cur(t);sp=cu and WHO[cu]==n;dk=.66-.36*(sp or 0)
        if t>72.2: dk=.42
        bg=ball(bg,n,dict(f7(n,t),yaw=yw,px=cl(yw*1.2,-.8,.8)),i,X,Y,r,(h+bob(n,t)*.4)*330*z,s_+bob(n,t)*.3,ro,S,dark=dk,shade=.3)
    if gl>.02 and t<75.95:
        for j in range(8):                                          # держатся за руки
            X,Y=TX((j+.5)*SP,760-118+7*math.sin(t*2+j))
            if -60<X<1980 and not(j==7 and t<69.5):
                for sd in((-1,1) if j<7 else (-1,)): B=np.array([[.42*z*sd*gl,0],[0,.42*z*gl]])@np.array([[0,1.],[-1.,0]]);bg=paste(bg,OD['hvat'],np.c_[B,np.array([X+sd*17*z,Y])-B@[100,126]],dark=.42)
    return fade(vign(bg,.75),max(1-ease((t-C1_)/.5) if t<48.4 else 0,ease((t-76.0)/.08)))
# ---------- Е. в пирамиду!
G8={'us':(-1.0,.4),'br':(.1,.3),'jp':(-.5,1.5),'de':(1.1,.5),'it':(2.0,.3),'in':(.9,1.6),'au':(2.5,1.4),'eg':(1.9,2.1)}
def m8(n,t):
    x,y=G8[n];ro,s=idle(n,t);k=A3.index(n);h=0.;o=.10*k;u=cl((t-76.35-o)/2.45);a=u**1.25;x+=(-3.6+.35*math.sin(k*2)-x)*ease(cl(u*1.25));y+=(8.3-y)*a;h=.34*abs(math.sin(math.pi*(t*(2.6+.2*(k%3))+k*.3)))*(0<u<1);ro+=.12*math.sin(t*15+k)*(0<u<1);yw=-.45*(1 if math.sin(t*3+k)<.4 else -.9)
    if n=='us' and t<77.2: yw=-.1
    return x,y,h,s,ro,yw
def scR(t,i):
    q=[sh(t,76.1,14,8)];z=key(t,(76.1,1.5),(77.2,1.35),(78.6,1.35),(80.9,2.1));cx=key(t,(76.1,900),(77.2,880),(78.6,800),(80.9,612));cy=key(t,(76.1,690),(77.2,660),(78.6,650),(80.9,640));C=DES().view(z,cx,cy,*q[0]);bg=C.bg(im_('pustynya_T.jpg'));u=t-76.4
    x=key(t,(76.1,6.5),(78.0,3.0),(80.9,-1.6));y=key(t,(76.1,4.),(80.9,6.4));X,Y,m=C.P(x,y,2.0);s,c=surf();shadow(c,X,Y,m*.85,t,.35+.2*math.sin(t*6),1,1,(-.9,.2))
    for sg in(-1,1): w=.5+.5*math.sin(t*5+sg*1.4);p0=(X-m*1.0,Y+sg*m*.5);p2=(X-m*(2.0+1.1*w),Y+m*(sg*.55+.3*w));tubec(c,[p0,((p0[0]+p2[0])/2,p0[1]-m*.8*(.4 if sg>0 else 1)),p2],m*.15,m*.11);handc(c,*p2,3.0-.3*sg,m*.36,.15+.5*(1-w),t)
    drawn=0
    for n in sorted(A3,key=lambda q:-m8(q,t)[1]):
        yy=m8(n,t)[1]
        if not drawn and yy<y: bg=lay(bg,s);drawn=1
        if yy>=8.25: continue
        g=(SCARE,WIDE,ARC)[ALL.index(n)%3];bg=bodm(bg,C,n,t,i,m8,lambda n,t:g,'R3',R1_,5.2,dk=.30)
    if not drawn: bg=lay(bg,s)
    return fade(vign(bg,.6),max(1-ease((t-R1_)/.1),ease((t-80.75)/.2)))
# ---------- Ж. лифт
G9={'it':(-1.36,.10,0),'eg':(-.46,.0,0),'us':(.46,.05,0),'br':(1.36,.10,0),'au':(-1.32,.95,.80),'de':(-.46,1.0,.84),'jp':(.42,1.0,.80),'in':(1.30,.95,.82)}
def m9(n,t):
    x,y,h0=G9[n];ro,s=idle(n,t);k=A3.index(n);u=ease((t-81.05-.05*k)/.42);y=y-(1-u)*3.6;h=h0*u+.6*math.sin(math.pi*u)*(u<1);s+=.16*math.exp(-max(0,t-81.5-.05*k)*7)*math.cos((t-81.5)*22)*(t>81.5)+.04;ro=ro*.6+.035*math.sin(t*2.09)+(.03 if k%2 else -.03);yw=look(n,t,{q:v[0] for q,v in G9.items()})*.9
    if n=='eg': ro+=.05*math.sin(t*2.6)*(82.3<t<87.8);h+=jmp(t,83.4,.9)+jmp(t,85.6,.9)
    if 91.4<t<94.3: yw=.7*math.sin((t-91.4)*2.2+k*1.9)
    if t>94.3: yw*=1-ease((t-94.3)/.2)
    s+=.12*max(0,1-abs(t-94.35)/.12);return x,y,h,s,ro,yw
def f9(n,t):
    k=ALL.index(n);g=fseq(t,(0,0,(SCARE,WIDE,ARC)[k%3]),(81.9+.06*k,.4,dict(FLAT,mc=-.03,lid=.3)))
    if n=='eg': g=fseq(t,(0,0,g),(82.1,.25,dict(FLAT,bt=.16,by=-.27,mc=-.08,mw=.22)),(87.9,.35,dict(FLAT,lid=.6,mc=.05,bt=0,py=.3)),(90.6,.3,dict(FLAT,mc=.02)))
    if n=='us': g=dict(g,U=.2,lid=0) if t>82.5 else g
    if 91.2<t<94.4: g=mix(g,dict(CALM,mc=-.05,U=.21,lid=.2),ease((t-91.2)/.4))
    if t>94.4: g=dict(SURP,U=.28,D=.26,ps=.055,py=-.9,mc=-.05,mw=.14)
    return g
SEG={'8':'abcdefg','9':'abcdfg','/':''}
def cifra(c,ch,x,y,w,h,col):
    P={'a':(0,0,1,0),'b':(1,0,1,.5),'c':(1,.5,1,1),'d':(0,1,1,1),'e':(0,.5,0,1),'f':(0,0,0,.5),'g':(0,.5,1,.5)};c.set_line_cap(1);c.set_line_width(w*.20)
    if ch=='/': c.set_source_rgba(*col,1);c.move_to(x+w*.85,y);c.line_to(x+w*.15,y+h);c.stroke();return
    for q,(a,b,d,e) in P.items(): c.set_source_rgba(*col,1. if q in SEG[ch] else .10);c.move_to(x+a*w,y+b*h);c.line_to(x+d*w,y+e*h);c.stroke()
def scL(t,i):
    z=key(t,(81.0,1.0),(82.0,1.02),(82.3,1.45),(87.7,1.6),(88.1,1.75),(90.5,1.8),(91.1,1.06),(94.2,1.0),(96.5,1.0));cx=key(t,(81.,960),(82.,960),(82.3,860),(90.5,840),(91.1,960));cy=key(t,(81.,540),(82.,560),(82.3,680),(90.5,700),(91.1,560),(94.2,540));C=LFT().view(z,cx,cy,*sh(t,94.3,5,8));bg=light(C.bg(im_('lift.jpg')),.84*(1-.35*max(0,1-abs(t-94.35)/.07)-.3*max(0,1-abs(t-95.2)/.06)))
    if t>92.9:                                                      # в зеркале — кто-то девятый
        e=ease((t-93.2)/.35)*(1-max(0,1-abs(t-94.0)/.08));X,Y=C.T(960,520);s,c=surf();x0,y0=C.T(712,380);x1,y1=C.T(1208,610);c.rectangle(x0,y0,x1-x0,y1-y0);c.clip();shadow(c,X,Y,52*C.z,t,0,e,ease((t-93.9)/.4),(0,.4),body=1.);bg=lay(bg,s,ease((t-92.9)/.3))
    s,c=surf();n9=t>94.3;bl=(not n9) or (t*3)%1<.62;col=(1,.10,.06) if n9 else (1,.62,.12);X,Y=C.T(960,52);k=C.z*62
    if bl:
        for j,ch in enumerate('9/8' if n9 else '8/8'): cifra(c,ch,X+(j-1.27)*k*.95,Y-k*.48,k*.52,k*.95,col)
    if n9 and bl: g=cairo.RadialGradient(X,Y,10,X,Y,k*5);g.add_color_stop_rgba(0,1,.1,.05,.30);g.add_color_stop_rgba(1,1,0,0,0);c.set_source(g);c.arc(X,Y,k*5,0,7);c.fill()
    bg=lay(bg,s)
    for n in sorted(A3,key=lambda q:-m9(q,t)[1]): bg=bodm(bg,C,n,t,i,m9,f9,'L3',L1_,15.6,cap=.25,rk=.96,shade=.45)
    return fade(vign(bg,.35),max(1-ease((t-L1_)/.15),ease((t-96.15)/.3)))
SC3=((0,scG3),(W1,scW),(N1,scN),(M1,scM),(C1_,scC3),(R1_,scR),(L1_,scL))
def frame(i): t=i/30;return hudx([g for a,g in SC3 if t>=a-1e-6][-1](t,i),t,DEAD)
NF=int(TEND3*30)
if __name__=='__main__': main('3',frame,NF)
