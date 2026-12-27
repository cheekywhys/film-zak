# et9.py — ЭТАЖ 9, всё вверх ногами (49,4 с). python3.12 et9.py s лист.jpg t… | r от до [шаг сдвиг] → f9/
from akt import *
_LS9={203:1.3,204:3.9,205:7.5,206:9.1,207:11.9,208:13.6,209:17.0,210:22.5,211:25.9,212:28.6,213:36.6,214:41.9,215:44.0,216:47.2}
rep(_LS9);TEND9=49.4;A9=['us','br','au'];DEAD9=dict(DEAD,de=-1,it=-1,eg=-1,jp=-1,**{'in':-1,'au':41.05})
NAO=lambda:CamY((0,-5.4,1.6),(0,10,1.95),1226.7);OFF9=41.0
AN.update(kr=(450,690,281.),ch=AN['ch'])
G9_={'us':(.35,-.35),'br':(-1.35,.10),'au':(1.95,.25)}
def sx9(n,t,S):                                                     # всё лёгкое тянется вверх, к полу
    S=dict(S);u=(.95 if n=='us' else .38)*(1-math.exp(-max(0,t-.7)*2.2));u+=.10*math.sin(t*2.3+ALL.index(n))
    if n=='us':
        for a in(1.9,2.9): u-=.75*max(0,1-abs(t-a)/.18)              # хлоп — прижал шляпу, а она снова вверх
        u*=1-.55*ease((t-4.5)/.5)
    S['up']=S.get('up',0)+u;S['ur']=S.get('ur',0)+.12*math.sin(t*1.7)*u;return S
KR=(-2.55,.55)                                                      # кресло
M9=act(G9_,{'br':[(6.6,.45,-2.2,.25,1,.45),(7.35,.45,-.95,.30,2,.9),(24.4,.6,-1.9,.45,2,.3)],'us':[(10.6,.5,.70,-.15,1,.2),(11.75,.45,-.25,-.45,2,.8),(24.0,.7,-1.05,-.35,2,.3)],'au':[(25.2,.9,.55,.35,3,.35),(26.9,.8,.10,1.35,2,.3)]},jp=(('au',4.0,1.2),('au',5.3,1.2),('br',7.5,2.6),('us',11.9,2.6),('au',9.2,1.),('us',22.6,2.),('us',24.,1.8),('au',26.,1.5),('au',36.7,3.),('au',37.9,2.6),('au',39.2,2.8),('br',41.95,2.),('us',44.05,2.2)),yw={'au':[(3.8,.0),(9.0,-.5),(11.1,None),(13.5,-.45),(15.6,.0),(22.4,None),(25.7,-.3),(27.5,-.1),(36.5,.0)],'us':[(1.2,.0),(3.6,None),(22.4,.55)]},shk=(('us',41,49),('br',41,49)))
def m9_(n,t):
    x,y,h,s,ro,yw=M9(n,t);k=A9.index(n);u=cl((t-.08*k)/.62)
    if u<1: h+=3.3*(1-u*u);ro+=(1-u)*3.14*(1 if k%2 else -1)
    else: s+=.22*math.exp(-(t-.62-.08*k)*7)*math.cos((t-.62-.08*k)*20)
    if t>44.4 and n!='au': a=ease((t-45.0-.1*k)/1.1);y+=(-5.6-y)*a;h+=.3*abs(math.sin(a*math.pi*4))*(0<a<1)
    if n=='us' and 1.75<t<3.1: s+=.12*max(0,1-abs(t-1.9)/.15)+.12*max(0,1-abs(t-2.9)/.15)
    return x,y,h,s,ro,yw
F9=fac({'us':[(1.2,.2,dict(SURP,py=-.9,U=.27)),(4.5,.4,dict(FLAT,py=-.6)),(11.75,.1,dict(ARC)),(13.8,.4,dict(WORRY,mc=-.06)),(22.3,.2,dict(FLAT,bt=.12,by=-.28,lid=.1))],'br':[(7.35,.1,SCARE),(9.2,.4,WORRY)],'au':[(.8,.3,SMILE),(3.8,.3,dict(CALM,lid=.55,mc=.10,mw=.26)),(9.0,.3,dict(SMILE,lid=.6)),(13.5,.2,dict(FLAT,lid=.35)),(16.8,.4,dict(WORRY,U=.23,bt=-.2,py=-.5,px=.4,mc=-.06)),(25.6,.2,dict(SURP,U=.26)),(28.4,.3,dict(CALM,mc=.05)),(33.0,.4,dict(FLAT,bt=-.08,mc=-.05)),(35.2,.4,dict(SURP,U=.26,ps=.10,mw=.12)),(36.45,.1,dict(LAUGH,cl=0,U=.30,D=.27,ps=.14)),(39.6,.2,dict(GRIN,U=.30,D=.27))]},((0,.01,'!'),(1.0,.4,SURP),(3.5,.4,None),(41.0,.1,'!'),(43,.4,dict(WORRY,U=.27,ps=.06))))
def kivi9(bg,C,t):                                                  # спрятанная птичка: вниз головой на диване
    X,Y,m=C.P(2.9,6.6,3.02);k=m*.36/300;h=.05*m*abs(math.sin(t*9)) if t%5<.7 else 0;return paste(bg,OD['kivi'],np.array([[k,0,X-k*172],[0,-k,Y+h+k*250]]))
def kreslo(bg,C,t,dk):
    c=1 if 7.28<t<7.75 or(7.75<t and (t*1.1)%2.6<.16 and t<16) else 0;h=.10*abs(math.sin((t-7.2)*9))*(7.2<t<8.2);X,Y,m=C.P(*KR,h);an=.10*math.exp(-abs(t-7.35)*5)*math.sin(t*40);return prop(bg,'krok',X,Y,m,1.05,an,dk,1.10 if c else 1.,.74 if c else 1.+.02*math.sin(t*5))
def chaynik(bg,C,t,dk):                                             # чайник крадётся к США и кусает
    if t<9.6: return bg
    x=key(t,(9.6,3.9),(11.4,1.35),(11.75,.98),(12.4,1.75),(13.5,3.5),(16.5,3.7),(24,4.2));u=(t*3.2)%1;h=.10*abs(math.sin(u*math.pi))*(t<11.4 or 12.4<t<15)+.45*math.sin(math.pi*cl((t-11.45)/.32));y=-.35;X,Y,m=C.P(x,y,h);s,c=surf();c.translate(X,C.P(x,y,0)[1]);c.scale(1,.2);g=cairo.RadialGradient(0,0,2,0,0,m*.4);g.add_color_stop_rgba(0,0,0,0,.5);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*.4,0,7);c.fill();bg=lay(bg,s);im=spr('chay');k=m*1.45/ (105/36*760/3.25);an=-.35*math.sin(math.pi*cl((t-11.45)/.5))+.08*math.sin(t*9);c_,s_=math.cos(an),math.sin(an);B=np.array([[c_*k,-s_*k],[s_*k,c_*k]]);bg=paste(bg,im,np.c_[B,np.array([X,Y])-B@[330,560]],dark=dk)
    s,c=surf();[ (c.arc(X-m*.02+m*.5*math.cos(-1.1)+q*7,Y-m*.62-((t*60+q*31)%95),5+((t*60+q*31)%95)*.16,0,7),c.set_source_rgba(1,1,1,.26*(1-((t*60+q*31)%95)/95)),c.fill()) for q in range(4)];return lay(bg,s)
def scX(t,i):
    off=t>=OFF9;E3.SXF[0]=sx9
    z=key(t,(0,1.0),(1.0,1.05),(1.35,1.7),(3.5,1.75),(3.9,1.6),(6.5,1.7),(6.9,1.5),(8.7,1.6),(9.1,1.7),(10.9,1.6),(11.2,1.55),(13.2,1.7),(13.6,1.8),(15.6,1.85),(16.9,1.6),(21.8,2.2),(22.4,1.4),(25.0,1.35),(25.9,1.5),(27.9,1.7),(36.3,1.8),(36.6,2.1),(40.6,2.6),(41.0,2.6),(41.02,1.5),(43.8,1.5),(44.1,1.6),(45.7,1.3),(46.6,1.05),(49.4,1.0));cx=key(t,(0,960),(1.35,1010),(3.5,1020),(3.9,1360),(6.5,1370),(6.9,620),(8.7,700),(9.1,1380),(10.9,1300),(11.2,1050),(13.2,1010),(13.6,1370),(15.6,1370),(16.9,1370),(21.8,1390),(22.4,1200),(25.,1150),(25.9,1080),(27.9,960),(36.3,960),(36.6,975),(41.02,900),(43.8,800),(44.1,800),(45.7,900),(46.6,960));cy=key(t,(0,540),(1.35,640),(3.5,630),(3.9,700),(6.5,700),(6.9,680),(9.1,700),(13.6,700),(16.9,690),(21.8,700),(22.4,660),(25.9,620),(27.9,560),(36.3,600),(36.6,640),(40.6,660),(41.02,660),(45.7,660),(46.6,560),(49.4,540));C=NAO().view(z,cx,cy,*sh(t,.62,14,8)) if t<2 else NAO().view(z,cx,cy,*sh(t,OFF9,6,9))
    if 28.45<t<35.55:                                               # карта крупно
        p=pic_('map');h,w=p.shape[:2];K=key;zz=K(t,(28.45,1.0),(29.0,1.25),(30.3,1.3),(30.8,1.25),(32.0,1.3),(32.6,1.9),(35.5,2.5));fx=K(t,(28.45,.5),(29.0,.42),(30.3,.42),(30.8,.55),(32.0,.62),(32.6,.82),(35.5,.83));fy=K(t,(28.45,.5),(29.0,.45),(30.3,.45),(30.8,.75),(32.0,.75),(32.6,.74),(35.5,.74));k=1920/w*1.02*zz;tx=960-fx*w*k;ty=470-fy*h*k;tx=min(0,max(1920-w*k,tx));ty=min(0,max(1080-h*k,ty)) if h*k>1080 else ty;bg=np.zeros((1080,1920,3),np.uint8);bg[:]=(60,38,20);bg=paste(bg,p,np.array([[k,0,tx],[0,k,ty]]));bg=light(bg,.92)
        g=dict(CALM,py=-.8,px=key(t,(28.5,-.3),(32,-.1),(32.8,.5)),mc=.05) if t<32.8 else dict(FLAT,bt=-.08,py=-.8,px=.5,mc=-.04,U=.22);bg=ball(bg,'au',dict(g,yaw=.25),i,400,1290,300,14*abs(math.sin(t*1.7))+bob('au',t)*200,0,.03*math.sin(t*2),UPS(.45,t*2,.06),shade=0);return fade(vign(bg,.3),max(1-ease((t-28.45)/.12),ease((t-35.42)/.13)),255 if t<29 else 0)
    bg=C.bg(im_('naoborot_T.jpg' if off else 'naoborot_A.jpg'));bg=kivi9(bg,C,t) if not off else bg;dk=.62 if off else 0.
    if t>40.2 and not off: bg=light(bg,1-.5*max(0,math.sin(t*37)))
    if t<46.5 and t<28.4: bg=kreslo(bg,C,t,dk)
    if off:
        f=ease((t-46.4)/.4)*(1-ease((t-48.75)/.1))*(1-max(0,1-abs(t-47.0)/.07));bg=eyes(bg,C,0,2.2,1.5,t,.66,1.,f,0,(0,.35)) if t>46.3 else bg
        bg=ppl(bg,C,t,i,m9_,F9,'X9',0.,49.6,['us','br'] if t<46.6 else [],dk=dk,cap=.7);
        if t<41.5: f=1-ease((t-41.15)/.3);bg=eyes(bg,C,.1,1.0,.8,t,.52,1.,0,0,al=f)
    else:
        L=['us','br','au'];bg=ppl(bg,C,t,i,m9_,F9,'X9',0.,49.6,L,dk=dk,cap=.7);bg=chaynik(bg,C,t,dk) if t<25 else bg
        if 7.3<t<8.6:                                               # перья Бразилии летят
            s,c=surf();rn=random.Random(5);u=t-7.35;X,Y,m=C.P(-2.0,.2,1.0)
            for q in range(9): a=rn.random()*6.28;v=rn.uniform(.5,1.6)*m;c.save();c.translate(X+math.cos(a)*v*u,Y+math.sin(a)*v*u*.6-1.6*m*u*u*.6);c.rotate(a+u*5);c.scale(1,.32);c.arc(0,0,.09*m,0,7);c.restore();c.set_source_rgba(*((.1,.65,.2),(1,.8,.1),(.1,.3,.8))[q%3],max(0,1-u*.75));c.fill()
            bg=lay(bg,s)
    return fade(vign(bg,.25+.3*off),max(1-ease((t-.02)/.15),ease((t-49.15)/.22)))
def frame(i):
    t=i/30
    try: return hudx(scX(t,i),t,DEAD9)
    finally: E3.SXF[0]=None
NF=int(TEND9*30)
if __name__=='__main__': main('9',frame,NF)
