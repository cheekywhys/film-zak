# teni.py — страна в виде Тени и бабушка со спины.
# ten(bg,'nz',лицо,fr,x,y,r,rev=0…1) — rev: сколько сажи осыпалось (0 — вся чёрная, белые глаза; 1 — чистая). babushka(bg,fr,x,y,r)
from shariki import *
SOOT=np.array([20,17,20],np.float32)
def _noise(w,h,seed,q):
    rn=np.random.RandomState(seed);o=np.zeros((h,w),np.float32)
    for k,a in((q,.55),(q*.42,.30),(q*.16,.15)): m=rn.rand(max(2,int(h/k)+2),max(2,int(w/k)+2)).astype(np.float32);o+=a*cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC)
    return o
_N={}
def eyes(bg,x,y,r,al,evil,look,wide=1.):                           # белые глаза в темноте
    s,c=surf()
    for sg,k in((-1,1.),(1,1.05)):
        ex,ey=x+sg*.36*r,y-.21*r;a,b=.215*r*k,.235*r*k*wide;g=cairo.RadialGradient(ex,ey,a*.4,ex,ey,a*2.1);g.add_color_stop_rgba(0,1,.97,.80,.30);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.arc(ex,ey,a*2.1,0,7);c.fill()
        c.save();c.move_to(ex-sg*a*1.5,ey-b*(1.2-1.1*evil));c.line_to(ex+sg*a*1.6,ey-b*1.2);c.line_to(ex+sg*a*1.6,ey+b*2);c.line_to(ex-sg*a*1.5,ey+b*2);c.close_path();c.clip();c.save();c.translate(ex,ey);c.scale(a,b);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.99,.98,.93);c.fill();c.restore()
        c.set_source_rgb(.03,.03,.04);c.arc(ex+look[0]*a*.42,ey+b*.08+look[1]*b*.35,a*.30,0,7);c.fill()
    return lay(bg,s,al)
def ten(bg,n,g,fr,X,Y,r,rev=0.,h=0,sq=0.,rot=0.,S=None,hand=0.,evil=.0,look=(0,0)):
    t=fr/FPS;m=int(r*2.6);x0,x1,y0,y1=max(0,int(X-m)),min(F.W,int(X+m)),max(0,int(Y-h-r*3.8)),min(F.H,int(Y+r*.6))
    bg=soft(bg,X,Y-r*.02,r*.95,r*.18,.6)
    if rev<.995:
        a=np.zeros_like(bg);b=np.full_like(bg,255);kw=dict(h=h,sq=sq,rot=rot,S=S,shade=0,hand=hand);a=odet(a,n,g,fr,X,Y,r,**kw)[y0:y1,x0:x1].astype(np.float32);b=odet(b,n,g,fr,X,Y,r,**kw)[y0:y1,x0:x1].astype(np.float32)
        al=np.clip(1-(b-a).mean(2)/255,0,1);q=(x1-x0,y1-y0,n)
        if q not in _N:_N[q]=_noise(x1-x0,y1-y0,7,r*.42)
        yy=np.linspace(0,1,y1-y0,dtype=np.float32)[:,None];f=_N[q]*.75+yy*.42+.10;z_=np.sort(f[al>.5][::37]) if (al>.5).any() else np.array([0.,1.]);f=np.interp(f,z_,np.linspace(0,1,len(z_))).astype(np.float32);th=rev*1.12-.06;cov=np.clip((f-th)/.035,0,1) if rev>.004 else np.ones_like(f);edge_=np.clip(1-np.abs(f-th)/.07,0,1)*(rev>.004)
        tex=.75+.6*_N[q][...,None];ink_=SOOT*tex;rim=np.clip(al-cv2.GaussianBlur(al,(0,0),r*.05),0,1)[...,None]*34          # край чуть светлее, чтобы силуэт читался на тёмном
        col=a*(1-cov[...,None])*(1-.45*edge_[...,None]*(1-cov[...,None]))+(ink_+rim)*(al*cov)[...,None];R_=bg[y0:y1,x0:x1].astype(np.float32);bg[y0:y1,x0:x1]=np.clip(R_*(1-al[...,None])+col,0,255).astype(np.uint8)
    else: bg=odet(bg,n,g,fr,X,Y,r,h,sq,rot,S,shade=0,hand=hand)
    s,c=surf();rn=random.Random(9);cy=Y-h-r;k=(1-rev)                                   # дымные вихры по краю и падающая сажа
    c.set_source_rgb(*(SOOT/255))
    for i in range(int(46*k)):
        a_=rn.uniform(-.55,3.7);q=r*rn.uniform(.07,.24)*(1+.25*math.sin(t*2.3+i));x,y=X+math.cos(a_)*r*.97,cy+math.sin(a_)*r*.97;d=a_+.6*math.sin(t*1.7+i*1.3);tubec(c,[(x,y),(x+math.cos(d)*q*.6,y+math.sin(d)*q*.6),(x+math.cos(d+.7)*q,y+math.sin(d+.7)*q-q*.4)],r*rn.uniform(.03,.07),r*.006,10,0)
    am=.25+1.5*rev*(1-rev)*2
    for i in range(int(130*min(1,am)*(rev<.995))):
        T=rn.uniform(.7,1.5);u=((t+rn.random()*T)%T)/T;x=X+r*rn.uniform(-1.12,1.12)+r*.10*math.sin(t*3+i);y=cy+r*rn.uniform(-.6,.7)+r*1.3*u*u;z=r*rn.uniform(.008,.034)*(1-.4*u)
        if y<Y+r*.05: c.save();c.translate(x,y);c.rotate(t*4+i);c.scale(1,.6);c.arc(0,0,z,0,7);c.restore();c.fill()
    for i in range(int(60*rev*(rev<.995)+18*(rev<.995))): c.save();c.translate(X+r*rn.gauss(0,.55),Y+r*rn.uniform(-.02,.09));c.scale(1,.45);c.arc(0,0,r*rn.uniform(.01,.045),0,7);c.restore();c.fill()
    bg=lay(bg,s)
    if rev<.45: bg=eyes(bg,X+r*.3*math.sin(g.get('yaw',0)),cy,r,1-ease(rev/.45),evil,look)
    return bg
def babushka(bg,fr,X,Y,r,sway=1.,stir=1.):                         # только со спины; лица нет никогда
    t=fr/FPS;w=.025*math.sin(t*1.6)*sway;bg=soft(bg,X,Y-r*.02,r*.95,r*.17,.55);k=r/280.
    setres(1.35 if r>300 else 1.);im=F.ballimg('it',0,.02,w,(fr//8)%3,np.zeros((core.S,core.S,4),np.float32))[:,::-1].copy();kb=r/core.R;cy=Y-r
    def put(bg,o,ax,ay,px,py,a,sc=1.):
        c_,s_=math.cos(a),math.sin(a);B=np.array([[c_,-s_],[s_,c_]])*k*sc;return paste(bg,OD[o],np.c_[B,np.array([X+px*r,cy+py*r])-B@[ax,ay]])
    an=w*2+.10*math.sin(t*6)*stir;q=(1.06,.16);bg=put(bg,'lozhka',60,250,*q,.35+an,1.25);bg=paste(bg,im,np.array([[kb,0,X-kb*core.S/2],[0,kb,cy-kb*core.S/2]]))
    bg=put(bg,'fartuk',320,206,0,.42,w,.92);bg=put(bg,'nonna',320,480,0,0,w*1.5,1.0);return put(bg,'hvat',100,126,q[0],q[1]+.05,.2+an*.5,.95)
if __name__=='__main__':
    size(1920,2720);h=img('hall3.jpg');bg=np.zeros((2720,1920,3),np.uint8);A=lambda **k:dict(CALM,**k)
    for i in range(4): bg[i*680:(i+1)*680]=cv2.resize(h[1080-720:1040],(1920,680))
    R1=(('us',A(mc=.05,mw=.2),0),('br',GRIN,40),('jp',WORRY,80),('de',SMIRK,20),('it',LAUGH,60));R2=(('ru',A(bt=.03,mw=.2,mc=-.02),10),('gb',dict(SMIRK,px=.2),20),('eg',A(mc=.05,mw=.2),30),('in',GRIN,40));R3=(('au',LAUGH,50),('nz',A(mc=.05,mw=.17),60),('fr',WORRY,70),('ca',A(mc=.02),80))
    for i,(row,r) in enumerate(((R1,150),(R2,165),(R3,165))):
        for j,(n,g,fr) in enumerate(row): bg=sharik(bg,n,g,fr,1920*(j+.5)/len(row),(i+1)*680-60,r)
    Y=2720-60;bg=ten(bg,'nz',R3[1][1],40,250,Y,160,rev=0,evil=.75);bg=ten(bg,'nz',R3[1][1],70,700,Y,160,rev=.5);bg=ten(bg,'us',CALM,25,1130,Y,160,rev=0,evil=.1,look=(.5,0));bg=babushka(bg,30,1600,Y,205)
    cv2.imwrite(sys.argv[1],bg[...,::-1],[1,93])
