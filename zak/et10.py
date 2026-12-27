# et10.py — ЭТАЖ 10, ворота (35,0 с). python3.12 et10.py s лист.jpg t… | r от до [шаг сдвиг] → f10/
from akt import *
_LS10={217:.8,218:3.4,219:4.8,220:6.6,221:10.6,222:16.1,223:19.8,224:22.3,225:28.3,226:32.2}
rep(_LS10);TEND10=35.0;DEAD10=dict(DEAD,de=-1,it=-1,eg=-1,jp=-1,**{'in':-1,'au':-1,'br':31.25})
VOR=lambda:CamY((0,-4.8,1.55),(0,12,2.75),1333.3)
class CamR(Cam):                                                    # камера от ворот назад, в темноту: x вправо = −x, глубина = 14.2−y
    def __init__(s): super().__init__((0,-14.2,1.55),(0,0,1.62),1333.3)
    def P(s,x,y,z): return super().P(-x,-y,z)
VR=lambda:CamR()
GT=((.0,'G15'),(.42,'A'),(.62,'G62'),(.80,'G80'),(.93,'G93'),(1.,'G100'))
def gate(k):                                                        # створки: 0 настежь … 1 сомкнуты
    k=max(0.,min(1.,k))
    for (a,f),(b,g) in zip(GT,GT[1:]):
        if k<=b: u=(k-a)/(b-a);A_,B_=im_(f'vorota_{f}.jpg'),im_(f'vorota_{g}.jpg');return A_ if u<.02 else B_ if u>.98 else cv2.addWeighted(A_,1-u,B_,u,0)
KZ=lambda t:key(t,(0,.0),(3.3,.10),(6.4,.20),(15.8,.36),(19.0,.42),(22.2,.46),(25.6,.50),(26.34,.52),(26.62,1.))
def net(bg,C,x0,x1,y,z0,z1,t,sag=.25,hold=None,al=1.):              # верёвочная сетка; hold=(x,z,r) — натянута вокруг шарика
    s,c=surf();n,m_=int((x1-x0)/.27),int((z1-z0)/.27);Q=[]
    for j in range(m_+1):
        R=[]
        for i in range(n+1):
            x=x0+(x1-x0)*i/n;z=z1-(z1-z0)*j/m_;x+=.05*math.sin(t*1.1+j*.35)*(j/m_)+.03*math.sin(i*1.7+j*2.3);z-=sag*math.sin(math.pi*i/n)*(1-j/m_)
            if hold: d=math.hypot(x-hold[0],z-hold[1]);w=math.exp(-(d/(hold[2]*1.5))**2);x+=(hold[0]-x)*w*.22;z+=(hold[1]-z)*w*.22
            R.append(C.P(x,y,z)[:2])
        Q.append(R)
    m=C.P(0,y,0)[2];c.set_line_cap(1)
    if hold: hx,hz=C.P(hold[0],y,hold[1]-.12)[:2];c.rectangle(0,0,W,H);c.new_sub_path();c.arc(hx,hz,m*.37,0,7);c.set_fill_rule(1);c.clip();c.set_fill_rule(0)   # лицо не закрываем
    for wd,col in((.030,(.10,.08,.06,.85*al)),(.018,(.86,.80,.66,.95*al))):
        c.set_line_width(max(1.2,m*wd));c.set_source_rgba(*col)
        for j in range(m_+1):
            for i in range(n+1):
                if i<n and j<m_: c.move_to(*Q[j][i]);c.line_to(*Q[j+1][i+1]);c.move_to(*Q[j][i+1]);c.line_to(*Q[j+1][i])
        c.stroke()
    c.set_line_width(m*.05);c.set_source_rgba(.70,.62,.46,al);c.move_to(*Q[0][0]);[c.line_to(*p) for p in Q[0][1:]];c.stroke();return lay(bg,s)
# ---------- А. ворота открыты
G10={'us':(.75,-.25),'br':(-.75,.05)};_s10={'us':(1.6,-3.7),'br':(-1.7,-3.8)}
MA=act(_s10,{n:[(.02+.1*k,.7,*G10[n],2,.35)] for k,n in enumerate(G10)},jp=(('us',.9,1.9),('us',2.2,1.6),('br',3.45,1.8),('us',4.85,2.3)),yw={'us':[(.7,-.55),(1.9,.1),(4.7,-.1)],'br':[(.9,.6),(3.4,.05)]},X_={'us':.7,'br':-.7})
def mA10(n,t):
    x,y,h,s,ro,yw=MA(n,t)
    if t>5.55: a=(t-5.55-.1*(n=='br'))/1.1;a=max(0,a);y+=6*a*a+2*a;h+=.32*abs(math.sin(a*8));x*=1-.25*min(1,a)
    return x,y,h,s,ro,yw
FA10=fac({'us':[(.7,.15,dict(LAUGH,cl=0,U=.28)),(3.6,.2,SURP),(4.7,.15,GRIN)],'br':[(.9,.2,GRIN),(3.3,.12,'!'),(5.,.2,GRIN)]},((0,0,'!'),))
def scA10(t,i):
    z=key(t,(0,1.05),(.6,1.1),(.9,1.55),(3.0,1.35),(3.3,2.3),(3.9,2.6),(4.4,2.4),(4.75,1.6),(5.6,1.5),(6.5,1.35));cx=key(t,(0,960),(.9,1060),(3.0,960),(3.3,960),(4.4,960),(4.75,1080),(5.6,1000),(6.5,960));cy=key(t,(0,560),(.9,680),(3.,600),(3.3,560),(4.4,560),(4.75,690),(6.5,620));C=VOR().view(z,cx,cy,*sh(t,3.35,5,6));bg=C.bg(gate(KZ(t)));bg=ppl(bg,C,t,i,mA10,FA10,'A10',0.,6.8,['us','br'],dk=.0)
    return fade(vign(bg,.35),max(1-ease((t-.02)/.2),0))
# ---------- Б. бегом! (от ворот смотрим назад)
def dark10(bg,C,yd):                                                # всё, что глубже yd, уже в темноте
    if yd<=-6: return bg
    if 'd10' not in F._I:
        q=VR();cx,cy,_=q.P(0,-190,1.62);X,Y=np.meshgrid(np.arange(1920,dtype=np.float32),np.arange(1080,dtype=np.float32));F._I['d10']=1333.3/np.maximum(1,np.maximum(np.abs(X-cx)/4.6,np.where(Y>cy,(Y-cy)/1.55,(cy-Y)/4.65)))
    D_=14.2-F._I['d10'];mk=np.clip((yd-D_)/1.2+.5,0,1);mk=cv2.warpAffine(mk,np.float32([[C.z,0,C.T(0,0)[0]],[0,C.z,C.T(0,0)[1]]]),(W,H),borderMode=cv2.BORDER_REPLICATE)[...,None];return (bg*(1-.90*mk)+np.array((4,5,9))*mk).astype(np.uint8)
NT=(-2.7,-.35,6.2,.05,3.5)                                          # сетка свисает у стены (слева на экране — справа по месту)
def mB10(n,t):
    k=n=='br';u=cl((t-6.5)/3.35);ro,s=idle(n,t);h=.36*abs(math.sin(t*9.2+k*1.4))
    if n=='us': x=.95+.15*math.sin(t*3);y=2.6+7.2*u;y+=4.5*cl((t-9.85)/1.2);h*=1.
    else: x=-1.05+.12*math.sin(t*2.6);y=1.9+4.25*u
    if n=='br' and t>9.8: a=t-9.8;h=.16+.10*math.exp(-a*2)*math.cos(a*13);x=-1.15+.16*math.exp(-a*1.6)*math.sin(a*11);y=6.15;ro=.35*math.exp(-a*1.4)*math.sin(a*9)+.10+.05*math.sin(t*3.1)+(.10*math.sin(t*15) if 10.4<t<14.6 or 19.6<t<20.3 else 0);s=.05*math.sin(t*7)*(t<15)
    yw=.25*math.sin(t*4+k) if t<9.8 else (-.45 if t<27 else -.35)
    if n=='br' and t>9.8 and 10.4<t<12.4: yw=.1
    return x,y,h,s,ro+(.12*math.sin(t*9.2+k) if t<9.8 else 0),yw
fB10=fac({'us':[(6.4,0,LAUGH),(9.85,.1,SCARE)],'br':[(6.4,0,dict(LAUGH,cl=.05)),(9.7,.08,dict(ARC)),(10.5,.1,SCARE),(15.4,.3,dict(WORRY,U=.27,bt=-.22,mc=-.10)),(19.5,.3,dict(WORRY,U=.28,D=.24,ps=.13,bt=-.28,mc=-.10,py=.1)),(27.0,.2,dict(WORRY,U=.23,ps=.12,bt=-.24,mc=-.08)),(30.0,.6,dict(CALM,U=.15,D=.05,ps=.12,bt=-.22,mc=-.07,py=.4))]})
YD=lambda t:key(t,(6.5,-.6),(9.8,2.4),(15.,3.0),(21,3.8),(27.,4.6),(31,5.0))
def scB10(t,i):
    if t<16: z=key(t,(6.5,1.0),(9.6,1.15),(9.85,1.9),(10.5,1.9),(15.9,2.35));cx=key(t,(6.5,960),(9.6,960),(9.85,1090),(15.9,1110));cy=key(t,(6.5,560),(9.6,570),(9.85,600),(15.9,600))
    elif t<22: z=key(t,(19.5,2.7),(22.2,3.0));cx,cy=1115,602
    else: z=key(t,(27.,1.9),(28.2,2.2),(30.6,2.6),(31.3,2.6),(35,1.7));cx=key(t,(27,1090),(31.3,1115),(35,1060));cy=key(t,(27,590),(35,590))
    q=(7*math.sin(t*33),5*math.cos(t*29)) if t<9.8 else sh(t,9.8,14,6);C=VR().view(z,cx,cy,*q);off=t>=31.25;g=1. if t<26.62 else .55;bg=light(C.bg(im_('vorota_R.jpg')),(1-.30*KZ(t))*g);bg=dark10(bg,C,YD(t)) if t<31.25 else light(bg,.13)
    ys=YD(t)-1.6 if t<9.8 else YD(t)-1.9;e=ease((t-6.6)/.3) if t<9.9 else 1.;e*=(1-max(0,1-abs(t-13.0)/.07));
    if t<31.25 or t>31.9:
        yy=ys if t<31.2 else 4.6;bg=eyes(bg,C,.0 if t<9.8 else (.5 if t<31.2 else -.6),yy,1.6,t,.72,1.25 if t<9.8 else 1.,e if t<31.2 else ease((t-32.0)/.3)*(1-ease((t-34.4)/.1))*(1-max(0,1-abs(t-33.0)/.07)),1. if 7<t<9.8 else 0,(0,.3))
    hold=None
    if t>9.8: x,y,h,*_=mB10('br',t);hold=(x,h+.55,.55)
    bg=net(bg,C,.5,2.9,8.9,.1,3.7,t,.2) if t<27 else bg;nm=[n for n in('us','br') if not(n=='us' and (t>10.9 or mB10('us',t)[1]>12.6))]
    if t<9.8: bg=net(bg,C,*NT[:3],*NT[3:],t);bg=ppl(bg,C,t,i,_flip(mB10),fB10,'B10',6.4,28.8,nm,dk=0.)
    elif t<31.35: bg=ppl(bg,C,t,i,_flip(mB10),fB10,'B10',6.4,28.8,nm,dk=.10 if t<26.62 else .30);bg=net(bg,C,*NT[:2],6.6,*NT[3:],t,.25,hold)
    else: bg=net(bg,C,*NT[:2],6.6,*NT[3:],t,.25,None,.35)
    return fade(vign(bg,.35+.25*(t>26.6)),max(1-ease((t-6.5)/.08) if t<7 else 0,1-ease((t-27.0)/.15) if 26.9<t<27.5 else 0,ease((t-34.75)/.22)))
def _flip(M): return lambda n,t:(lambda w:(w[0],w[1],w[2],w[3],w[4],-w[5]))(M(n,t))
# ---------- В. десять шагов
def scC10(t,i):                                                     # США крупно, за спиной закрываются ворота
    k=KZ(t);z=key(t,(15.95,2.3),(19.5,2.7),(22.15,2.9),(25.6,3.1));B_=VOR().view(z,960,620);bg=cv2.GaussianBlur(B_.bg(gate(k)),(0,0),3.2);v=t;x,s_=0.,0.;ro,s=idle('us',t)
    yw=key(t,(15.9,.0),(16.6,.70),(18.2,.70),(18.5,-.6),(19.5,-.6)) if t<20 else key(t,(20.8,-.6),(21.6,.65),(22.2,.0),(24.3,.0),(24.8,.65));g=fseq(t,(0,0,dict(WORRY,U=.26,ps=.08,mc=-.06)),(18.4,.3,dict(WORRY,U=.27,ps=.10,bt=-.22,mc=-.09)),(22.1,.2,dict(WORRY,U=.28,ps=.09,bt=-.28,mc=-.13)),(24.7,.2,dict(WORRY,U=.10,D=.02,bt=-.28,mc=-.14)))
    X=960+30*math.sin(t*1.3);Y=1010;r=330;h=0
    if t>25.35: a=(t-25.35);u=ease(a/1.05);r=330*(1-.80*u);Y=1010-118*u;X=960;h=70*abs(math.sin(a*11))*(1-u*.6);yw=.1;ro+=.1*math.sin(a*11)
    if t<26.42: bg=ball(bg,'us',dict(g,yaw=yw,px=cl(yw*1.2,-.8,.8)),i,X,Y,r,h+bob('us',t)*150,s+.012*math.sin(t*40),ro+.012*math.sin(t*44),st('C10','us',lambda q:(0,0,.03*math.sin(q*3),0),12.)(t-15.8),dark=.10+.25*k)
    if t>26.62: bg=light(cv2.GaussianBlur(B_.bg(im_('vorota_G100.jpg')),(0,0),2),key(t,(26.62,1.),(26.98,.30)))
    return fade(vign(bg,.45),max(1-ease((t-15.95)/.1) if t<17 else 0,1-ease((t-20.8)/.1) if 20.7<t<21.5 else 0,.8*max(0,1-abs(t-26.62)/.05)))
SC10=((0,scA10),(6.5,scB10),(15.95,scC10),(19.45,scB10),(20.8,scC10),(27.0,scB10))
def frame(i): t=i/30;return hudx([g for a,g in SC10 if t>=a-1e-6][-1](t,i),t,DEAD10)
NF=int(TEND10*30)
if __name__=='__main__': main('10',frame,NF)
