# film.py — проба «Закулисье»: python3.12 film.py s лист.jpg t1 t2… | film.py r от до шаг
import os,sys,math,random; os.environ["OMP_NUM_THREADS"]="1"
Z=os.path.dirname(os.path.abspath(__file__))+'/'; A2=Z+'anim2/' if os.path.isdir(Z+'anim2') else '/home/claude/mas/anim2/'; os.chdir(A2); sys.path.insert(0,A2)
import re,core; from core import *; import cairo
exec(re.search(r'^BR=.*$',open('who.py').read(),re.M).group(0)); exec([l for l in open('seqs.py').read().split('\n') if l.startswith('F0=')][0])
FPS=30; W,H=1920,1080; DUR=45.0; NF=int(DUR*FPS); setres(1.0)
cl=lambda v,a=0.,b=1.:max(a,min(b,v)); sm=lambda t,a,d:ease((t-a)/d)
def key(t,*k):                                                    # (t,v),… плавно
    if t<=k[0][0]: return k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<=b: return u+(v-u)*ease((t-a)/(b-a))
    return k[-1][1]
def load(f,w=W):
    I=cv2.imread(Z+'r/'+f); 
    if I is None: I=np.full((H,w,3),60,np.uint8)
    I=cv2.resize(I,(w,I.shape[0]*w//I.shape[1]),interpolation=cv2.INTER_AREA if I.shape[1]>w else cv2.INTER_CUBIC); return grade(I)
def grade(I,s=1.26,g=.90):
    h=cv2.cvtColor(I,cv2.COLOR_BGR2HSV);h[...,1]=cv2.LUT(h[...,1],np.clip(np.arange(256)*s,0,255).astype(np.uint8));h[...,2]=cv2.LUT(h[...,2],np.clip(255*(np.arange(256)/255)**g,0,255).astype(np.uint8));return cv2.cvtColor(h,cv2.COLOR_HSV2RGB)
_I={}
def img(f,w=W):
    if f not in _I:_I[f]=load(f,w)
    return _I[f]
class Cam:                                                        # камера места + наезд поверх
    def __init__(s,loc,tgt,f): s.l=loc;d=np.array(tgt,float)-loc;s.p=math.atan2(d[2],d[1]);s.f=f;s.z=1.;s.c=(960.,540.);s.o=(960.,540.)
    def view(s,z,cx,cy,sx=0,sy=0): s.z=z;s.c=(cl(cx,960/z,W-960/z),cl(cy,540/z,H-540/z));s.o=(960+sx,540+sy);return s
    def P(s,x,y,z):
        Y=y-s.l[1];Q=z-s.l[2];d=Y*math.cos(s.p)+Q*math.sin(s.p);v=Q*math.cos(s.p)-Y*math.sin(s.p);d=max(.2,d)
        return s.T(960+s.f*(x-s.l[0])/d,540-s.f*v/d)+(s.f/d*s.z,)
    def T(s,X,Y): return ((X-s.c[0])*s.z+s.o[0],(Y-s.c[1])*s.z+s.o[1])
    def bg(s,I): 
        if s.z==1 and s.o==(960.,540.): return I.copy()
        a,b=s.T(0,0);return cv2.warpAffine(I,np.float32([[s.z,0,a],[0,s.z,b]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# ---------- шары
_F={}
def sprite(n,g,fr,big=0):                                         # лицо пишется заново 15 раз в секунду
    q=(n,fr//2,big)
    if q not in _F:
        if len(_F)>8:_F.clear()
        setres(1.35 if big else 1.);p=dict(F0);p.update(t=fr/FPS,vn=0);p.update(g);y,pi,r=p.pop('yaw',0),p.pop('pitch',.02),p.pop('roll',0);[p.pop(k,0) for k in('sq','rot','kn')]
        F=Face(y,pi,r,(fr//2)//3*7+ord(n[0])*13+ord(n[1]));_F[q]=(ballimg(n,y,pi,r,(fr//8)%3,face(F,p,*BR[n])),R,S)
    return _F[q]
def paste(bg,im,M,k=1.,dark=0.,al=1.):                            # im — премультиплицированная RGBA 0…1
    h,w=im.shape[:2];q=(np.array([(0,0),(w,0),(w,h),(0,h)],float)@M[:,:2].T)+M[:,2];x0,y0=np.maximum(np.floor(q.min(0)).astype(int),0);x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+1,(W,H))
    if x1<=x0 or y1<=y0: return bg
    N=M.copy();N[:,2]-=(x0,y0);d=abs(M[0,0])+abs(M[0,1]);v=cv2.warpAffine(im,N.astype(np.float32),(int(x1-x0),int(y1-y0)),flags=cv2.INTER_AREA if d<.7 else cv2.INTER_LINEAR);r=bg[y0:y1,x0:x1].astype(np.float32)
    bg[y0:y1,x0:x1]=np.clip(r*(1-v[...,3:]*al)+v[...,:3]*255*al*(1-dark),0,255).astype(np.uint8);return bg
def soft(bg,x,y,a,b,k,bl=.10):                                    # мягкая тень
    m=int(a*1.4)+4;n=int(b*1.9)+4;x0,x1,y0,y1=int(max(0,x-m)),int(min(W,x+m)),int(max(0,y-n)),int(min(H,y+n))
    if x1<=x0 or y1<=y0 or a<2: return bg
    s=np.zeros((y1-y0,x1-x0),np.float32);cv2.ellipse(s,(int(x-x0),int(y-y0)),(max(1,int(a)),max(1,int(b))),0,0,360,k,-1);s=cv2.GaussianBlur(s,(0,0),max(1,a*bl));bg[y0:y1,x0:x1]=(bg[y0:y1,x0:x1]*(1-s[...,None])).astype(np.uint8);return bg
def ballat(bg,n,g,fr,X,Y,r,h=0,sq=0.,rot=0.,dark=0.,shade=.55,sx=None):
    """X,Y — точка касания пола, r — радиус в точках, h — высота над полом (в точках), sq>0 — сплющен"""
    im,R_,S_=sprite(n,g,fr,r>300);k=r/R_;wy=1-sq;wx=1/max(.45,wy)**.6 if sx is None else sx
    if shade: bg=soft(bg,X,Y-r*.02,r*.92*wx*(1-cl(h/(r*9),0,.6)),r*.17,shade*(1-cl(h/(r*7),0,.8)))
    c,s_=math.cos(rot),math.sin(rot);A=np.array([[k*wx,0],[0,k*wy]])@np.array([[c,-s_],[s_,c]]);cy=Y-h-r*wy;return paste(bg,im,np.c_[A,np.array([X,cy])-A@[S_/2,S_/2]],dark=dark)
# ---------- выражения
SCARE=dict(U=.26,D=.25,ps=.055,lid=0,tilt=0,mc=0,by=-.47,ba=.09,bt=-.10,bw=.07,te=.07,to=.42,es=1.08,cu=-.09,cl=.42,mw=.18,my=.27,vn=.25)
WIDE=dict(SCARE,cu=-.06,cl=.32,mw=.33,my=.29,mt=-.07); ARC=dict(SCARE,cu=-.12,cl=.13,mw=.30,my=.40,mc=-.16,to=.35)
CALM=dict(U=.19,D=.20,tilt=0,ps=.12,by=-.33,bt=-.03,ba=.06,bw=.07,lid=0,mw=.15,mc=-.03,my=.34)
DIZZY=dict(U=.10,D=.16,tilt=.1,ps=.10,by=-.28,bt=-.10,ba=.03,bw=.07,lid=1,mw=.20,mc=-.10,my=.36)
WORRY=dict(U=.22,D=.21,tilt=0,ps=.085,by=-.40,bt=-.16,ba=.05,bw=.07,lid=0,mw=.20,mc=-.09,my=.38)
GRIN=dict(U=.21,D=.19,ps=.13,tilt=0,lid=0,bw=.07,mw=.38,mc=.10,cu=0,cl=.32,te=.10,to=.42,my=.12,by=-.42,ba=.09,bt=-.05)
def mix(a,b,u): 
    k=set(a)|set(b);f=lambda d,q:d.get(q,F0.get(q,0));return {q:f(a,q)+(f(b,q)-f(a,q))*u if isinstance(f(a,q),(int,float)) and isinstance(f(b,q),(int,float)) else f(b,q) for q in k}
def fseq(t,*k):                                                   # [(t0,длит,лицо)]
    g=k[0][2]
    for a,d,f in k[1:]:
        if t>=a: g=mix(g,f,ease((t-a)/d))
    return dict(g)
def talk(g,t,a,b,amp=.16):                                        # рот открывается, будто говорит
    if a<t<b: v=abs(math.sin(t*13))*.7+.3*abs(math.sin(t*21));g=dict(g);g['cl']=.05+amp*v*1.5;g['cu']=-.05-amp*.2*v;g['te']=.05;g['to']=.4;g['mc']=0
    return g
def blinks(g,t,*T):
    k=max([0]+[1-abs(t-c)/.09 for c in T])
    if k>0: g=dict(g);g['U']=g['U']*(1-k)-g['D']*.85*k
    return g
# ---------- Тень
def surf(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);return s,cairo.Context(s)
def lay(bg,s,al=1.,bl=0):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
    ys=np.where(a[...,3].any(1))[0]
    if len(ys)==0: return bg
    y0,y1=ys[0],ys[-1]+1;a=a[y0:y1]
    if bl: a=cv2.GaussianBlur(a,(0,0),bl)
    A=cv2.merge([255-cv2.convertScaleAbs(a[...,3],alpha=al)]*3);bg[y0:y1]=cv2.add(cv2.multiply(bg[y0:y1],A,scale=1/255.),cv2.convertScaleAbs(a[...,[2,1,0]],alpha=al));return bg
def bez(p,u):
    n=len(p)-1;c=[math.comb(n,i)*u**i*(1-u)**(n-i) for i in range(n+1)];return sum(a*q[0] for a,q in zip(c,p)),sum(a*q[1] for a,q in zip(c,p))
INKC=(.012,.011,.016)
def tubec(c,P,w0,w1,n=44,rim=1):
    for k in range(2 if rim else 1):
        for i in range(n+1):
            u=i/n;x,y=bez(P,u);w=w0+(w1-w0)*u
            if k: x-=w*.36;y-=w*.40;w*=.30;c.set_source_rgba(.24,.21,.16,.16)
            else: c.set_source_rgb(*INKC)
            c.arc(x,y,max(.6,w),0,7);c.fill()
def handc(c,x,y,a,r,curl=0.,t=0.):                                # a — куда смотрят пальцы, curl 0 раскрыта … 1 сжата
    c.set_source_rgb(*INKC);c.arc(x,y,r*.62,0,7);c.fill()
    for i in range(5):
        th=(i==0);d=a+(-1.25 if th else (i-2.5)*.40*(1-curl*.35))+.05*math.sin(t*7+i);L=r*(1.35 if th else (1.9,2.15,2.05,1.7)[i-1]);b=curl*1.9*(1 if i>0 else -1)
        p=[(x+math.cos(d)*r*.35,y+math.sin(d)*r*.35),(x+math.cos(d)*L*.75,y+math.sin(d)*L*.75)];p.append((p[1][0]+math.cos(d+b)*L*.62*(1-curl*.25),p[1][1]+math.sin(d+b)*L*.62*(1-curl*.25)));tubec(c,p,r*.25,r*.085,18)
def shadow(c,x,y,m,t,op=.0,eye=1.,grin=1.,look=(0,0),body=1.):    # m — точек в метре; центр тела x,y
    r=1.85*m
    if body:
        c.set_source_rgb(*INKC);rn=random.Random(4)
        for i in range(54):
            a=rn.uniform(-3.5,.36);q=rn.uniform(.10,.42)*r*(1+.25*math.sin(t*2.3+i));w=rn.uniform(.04,.11)*r;d=a+.45*math.sin(t*1.7+i*1.3);X=x+math.cos(a)*r*1.12;Y=y+math.sin(a)*r*.98
            tubec(c,[(X,Y),(X+math.cos(d)*q*.6,Y+math.sin(d)*q*.6),(X+math.cos(d+.8*math.sin(t*2+i))*q*1.2,Y+math.sin(d+.8*math.sin(t*2+i))*q*1.2)],w,w*.12,40,0)
        c.save();c.translate(x,y);c.scale(1.18,1.02);c.arc(0,0,r,0,7);c.restore();c.set_source_rgb(*INKC);c.fill()
    if eye>.02:
        for sg,k in ((-1,.95),(1,1.08)):
            ex=x+sg*.42*r;ey=y-.32*r;a,b=.285*r*k,.30*r*k*eye
            g=cairo.RadialGradient(ex,ey,a*.4,ex,ey,a*2.3);g.add_color_stop_rgba(0,1,.97,.80,.34*eye);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.arc(ex,ey,a*2.3,0,7);c.fill()
            c.save();c.move_to(ex-sg*a*1.5,ey-b*.12);c.line_to(ex+sg*a*1.6,ey-b*1.0);c.line_to(ex+sg*a*1.6,ey+b*2);c.line_to(ex-sg*a*1.5,ey+b*2);c.close_path();c.clip()
            c.save();c.translate(ex,ey);c.scale(a,b);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.99,.98,.93);c.fill();c.restore()
            if eye>.4: c.set_source_rgb(.02,.02,.03);c.arc(ex-sg*a*.12+look[0]*a*.4,ey+b*.20+look[1]*b*.3,a*.15,0,7);c.fill()
    if grin>.02:
        n=13;w=.62*r*grin;h0=.12*r+op*.42*r
        f=lambda u:(x+w*u,y+.16*r+(-.17*r)*(u*u-.35)*1.6)
        if op>.05:
            c.set_source_rgb(.22,.015,.03);c.move_to(*f(-1));[c.line_to(*f(-1+2*i/20)) for i in range(21)];[c.line_to(f(1-2*i/20)[0],f(1-2*i/20)[1]+h0*1.5*(1-(1-2*i/20)**2)) for i in range(21)];c.fill()
        c.set_source_rgb(.97,.95,.87)
        for i in range(n):
            u=-1+2*(i+.5)/n;X,Y=f(u);q=w/n*.92;L=(.16 if i%2 else .115)*r*(1-.35*abs(u))*(1+op*.35);c.move_to(X-q,Y);c.line_to(X+q,Y);c.line_to(X,Y+L);c.close_path();c.fill()
            if op>.05: B=Y+h0*1.5*(1-u*u);c.move_to(X-q,B);c.line_to(X+q,B);c.line_to(X,B-L*.8*min(1,op*2));c.close_path();c.fill()
def vign(bg,k): return (bg*(1-VG*k)).astype(np.uint8) if k>0 else bg
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=(np.clip(np.sqrt(((xx-960)/1180)**2+((yy-540)/760)**2)-.42,0,1)**1.25)[...,None]
sh=lambda t,a,k=26,d=6: (k*math.exp(-(t-a)*d)*math.sin((t-a)*71),k*math.exp(-(t-a)*d)*math.cos((t-a)*59)) if t>=a else (0,0)
def bounce(t,t0,z0,k=.34,g=15.):                                  # падение с z0 в момент t0: высота и сплющивание
    T=math.sqrt(2*z0/g);u=t-t0
    if u<0: return None
    if u<T: return z0-.5*g*u*u,-.10*cl(u/T)
    v=g*T*k;u-=T;q=.42*math.exp(-u*9)*math.cos(u*17)
    while v>.7:
        d=2*v/g
        if u<d: return v*u-.5*g*u*u,q*.7
        u-=d;v*=k
    return 0,.10*math.exp(-u*7)*math.cos(u*15)
hop=lambda t,f,ph,a:(a*abs(math.sin(math.pi*(t*f+ph))),.15*max(0,1-abs(math.sin(math.pi*(t*f+ph)))*3.2))
HC=lambda:Cam((0,-4.4,1.25),(0,12,1.75),1333.3)
# ---------- 1. падение
S2,S3,S4,S5,S6=7.0,14.0,20.0,31.0,36.5
def quad(bg,P,col,al=1.):
    s,c=surf();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgb(*col);c.fill();return lay(bg,s,al)
def sc1(t,fr):
    a=[sh(t,q,k) for q,k in((1.05,10),(2.0,30),(2.45,30),(2.95,24))];C=HC().view(key(t,(0,1.),(1.1,1.03),(2.0,1.06),(4.2,1.10),(6.9,1.42)),960,key(t,(0,540),(3,570),(6.9,700)),sum(q[0] for q in a),sum(q[1] for q in a))
    fl=1-.16*max(0,1-abs(t-.35)/.08)-.22*max(0,1-abs(t-.8)/.10);bg=C.bg(img('hall3.jpg'));bg=cv2.convertScaleAbs(bg,alpha=fl) if fl<1 else bg
    ox,hx,hy=1.75,.6,2.75;j=.03*math.sin(t*60)*(t>.55)
    if t>1.05:                                                     # дыра в потолке и упавшая плита
        q=[C.P(ox+x,y,3.72)[:2] for x,y in((-hx,hy-.6),(hx,hy-.6),(hx,hy+.6),(-hx,hy+.6))];bg=quad(bg,q,(.02,.016,.01));u=t-1.05;zz=max(.04,3.7-7.5*u*u);an=2.6*min(u,.70);c_,s_=math.cos(an),math.sin(an)
        if zz>.04: c_,s_=math.cos(an),math.sin(an)
        else: c_,s_=1,0
        P=[C.P(ox+x,hy+y*c_,max(.02,zz+y*s_))[:2] for x,y in((-.58,-.58),(.58,-.58),(.58,.58),(-.58,.58))]
        if zz<=.04: bg=soft(bg,*C.P(ox,hy,.0)[:2],.7*C.P(0,hy,0)[2],.2*C.P(0,hy,0)[2],.5)
        bg=quad(bg,P,(.80,.68,.36) if zz>.04 else (.70,.58,.28))
    elif t>.5: q=[C.P(ox+x,y,3.70+j)[:2] for x,y in((-hx,hy-.6),(hx,hy-.6),(hx,hy+.6),(-hx,hy+.6))];bg=quad(bg,q,(.55,.45,.20),.35)
    L=[('us',1.30,-1.55,1.6,.62),('br',1.75,1.65,1.4,.62),('jp',2.25,.05,.5,.52)]
    for n,t0,x,y,r in L:
        b=bounce(t,t0,3.7)
        if b is None: continue
        T=t0+math.sqrt(2*3.7/15);u=ease((t-t0)/(T-t0+.35));X=ox+(x-ox)*u;Y=hy+(y-hy)*u;X_,Y_,m=C.P(X,Y,0);h,q=b
        g={'us':fseq(t,(0,0,SCARE),(T+.1,.15,DIZZY),(4.1,.35,CALM),(5.6,.3,WORRY)),'br':fseq(t,(0,0,WIDE),(T+.1,.15,DIZZY),(4.4,.35,WORRY)),'jp':fseq(t,(0,0,ARC),(T+.1,.15,DIZZY),(4.7,.35,WORRY))}[n]
        ph={'us':0,'br':1.7,'jp':3.1}[n];w=cl((t-4.2)/.5)
        g['px']=w*.85*math.sin(t*1.9+ph);g['py']=.2-w*.8*max(0,math.sin(t*1.3+ph));g['yaw']=w*.38*math.sin(t*1.9+ph);g['roll']=(1-u)*1.6*(1 if x<0 else -1)+.10*math.exp(-max(0,t-T)*2)*math.sin(t*14);g=blinks(g,t,4.0+ph*.1,5.4+ph*.2)
        if n=='us': g=talk(g,t,4.7,5.6)
        bg=ballat(bg,n,g,fr,X_,Y_,r*m,h*m,q+.015*math.sin(t*3+ph)*w)
    return vign(bg,.5)
# ---------- 2. вид сбоку вдоль стены
LET={'D':[[(0,0),(0,1)],[(0,0),(.55,.18),(.6,.7),(0,1)]],'O':[[(.3,0),(.02,.35),(.08,.85),(.35,1),(.6,.7),(.55,.2),(.3,0)]],'N':[[(0,1),(.02,0)],[(.02,0),(.55,1)],[(.55,1),(.58,0)]],"'":[[(.1,-.05),(.06,.2)]],'T':[[(-.05,.02),(.65,0)],[(.3,0),(.28,1)]],'L':[[(.02,0),(0,1)],[(0,1),(.5,.97)]],'K':[[(0,0),(.02,1)],[(.52,0),(.02,.52)],[(.05,.5),(.58,1)]],'B':[[(0,0),(.02,1)],[(0,0),(.5,.15),(.42,.42),(.03,.48)],[(.03,.48),(.6,.62),(.5,.95),(.02,1)]],'A':[[(0,1),(.28,0)],[(.28,0),(.6,1)],[(.1,.62),(.5,.6)]],'C':[[(.58,.15),(.3,0),(.02,.4),(.15,.9),(.58,.95)]]}
def scrawl(c,s,x,y,k,rn):
    for q in s:
        if q in LET:
            for P in LET[q]:
                for v in range(4):
                    c.set_source_rgba(.20,.045,.02,.75 if v<2 else .45);c.set_line_width(k*(.085-.016*v));o=lambda:rn.uniform(-.03,.03)*k*(v>0);c.move_to(x+P[0][0]*k+o(),y+P[0][1]*k+o());[c.line_to(x+a*k+o(),y+b*k+o()) for a,b in P[1:]];c.stroke()
        x+=k*(.82 if q not in " '" else .42)
_wall=[None]
def wall():
    if _wall[0] is None:
        I=img('side.jpg',5760).copy();s=cairo.ImageSurface(cairo.FORMAT_ARGB32,5760,1080);c=cairo.Context(s);c.set_line_cap(cairo.LINE_CAP_ROUND);rn=random.Random(3);Q=lambda x,z:(2880+192*x,540-192*(z-1.42)*.969-192*.95*.248)
        x,y=Q(-2.35,3.15);scrawl(c,"DON'T",x,y,150,rn);scrawl(c,"LOOK BACK",Q(-2.35,2.2)[0],Q(0,2.2)[1],150,rn)
        for i in range(17):                                        # зарубки: кто-то считал дни
            x,y=Q(-7.6+(i%6)*.2+(i//6)*0,2.7-(i//6)*.5);c.set_source_rgba(.20,.06,.02,.7);c.set_line_width(9);c.move_to(x,y);c.line_to(x+rn.uniform(-6,6),y+62);c.stroke()
        a=np.frombuffer(s.get_data(),np.uint8).reshape(1080,5760,4).astype(np.float32);I=np.clip(I*(1-a[...,3:]/255)+a[...,[2,1,0]],0,255).astype(np.uint8);_wall[0]=I
    return _wall[0]
def sc2(t,fr):
    u=t-S2;I=wall();z=key(u,(0,1.30),(3.6,1.30),(5.0,1.12),(7,1.16));xl=key(u,(0,-9.8),(1.5,-7.4),(3.9,-.6),(7,-.5));V=lambda x,y,zz:(2880+192*x,540-192*((zz-1.42)*.969+y*.248))
    cx=2880+192*(key(u,(0,-8.5),(1.5,-7.5),(3.9,-.35),(7,-.15)));cy=key(u,(0,625),(3.6,625),(5,560));cx=cl(cx,960/z,5760-960/z);cy=cl(cy,540/z,1080-540/z);T=lambda X,Y:((X-cx)*z+960,(Y-cy)*z+540)
    x0=int(cx-960/z)-2;x1=int(cx+960/z)+3;a,b=T(x0,0);bg=cv2.warpAffine(I[:,x0:x1],np.float32([[z,0,a],[0,z,b]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    # в проёме, который уже прошли, открываются глаза
    e=ease((u-.8)/.25)*(1-ease((u-2.1)/.2))
    if u>.4 and u<3.2:
        X,Y=T(*V(-9.75,3.,1.35));s,c=surf();q0=T(*V(-11,1.2,3.7));q1=T(*V(-8.6,1.2,0));c.rectangle(q0[0],q0[1],q1[0]-q0[0],q1[1]-q0[1]);c.clip();k=ease((u-.4)/.4);c.set_source_rgba(.01,.01,.012,.86*k);c.paint();shadow(c,X,Y,88*z,t,0,e,e,(.8,0),body=0);bg=lay(bg,s)
    for n,dx,yy_,r,ph in (('br',-1.75,-.55,.60,.33),('jp',1.72,-1.0,.52,.66),('us',0,-1.7,.64,0)):
        st=ease((u-3.5)/.5);x=xl+dx;h,q=hop(u,2.1,ph,.34);h*=1-st;q*=1-st;X,Y=T(*V(x,yy_,0));m=192*z
        up=ease((u-3.9)/.4);g={'us':fseq(u,(0,0,CALM),(4.1,.3,dict(CALM,U=.24,ps=.09,by=-.42)),(5.5,.3,SCARE)),'br':fseq(u,(0,0,WORRY),(4.3,.3,dict(WORRY,U=.25,by=-.45)),(5.7,.3,WORRY)),'jp':fseq(u,(0,0,WORRY),(4.0,.3,dict(WORRY,U=.25,by=-.45)),(5.9,.3,ARC))}[n]
        dn=ease((u-5.4)/.35);g['yaw']=.62*(1-up)+(.10 if n=='br' else -.10 if n=='jp' else 0)*up;g['pitch']=.02-.42*up*(1-dn);g['px']=.75*(1-up);g['py']=.2-1.1*up*(1-dn);g['roll']=.13*math.sin((u*2.1+ph)*math.pi)*(1-st);g=blinks(g,u,.9+ph,2.7+ph,5.3)
        if n=='us': g=talk(g,u,4.45,5.45)
        bg=ballat(bg,n,g,fr,X,Y,r*m,h*m,q+.02*math.sin(u*3+ph)*st,rot=.08*(1-st))
    return vign(bg,.45)
# ---------- 3. лампы гаснут, открываются глаза
def sc3(t,fr):
    u=t-S3;a=[sh(u,q,k,8) for q,k in((.7,7),(1.7,9),(5.0,18))];C=HC().view(key(u,(0,1.08),(2.6,1.12),(4.4,1.24),(6,1.30)),960,key(u,(0,560),(6,600)),sum(q[0] for q in a),sum(q[1] for q in a))
    A,B,D=img('hall3.jpg'),img('hall2.jpg'),img('hall1.jpg');fk=lambda q:1. if u<q else (0. if u>q+.45 else float(math.sin((u-q)*70)>.2))
    k1,k2=fk(.7),fk(1.7);I=A if k1>.5 else (B if k2>.5 else D);k3=1-.14*(.5+.5*math.sin(u*8))*(u>2.6);bg=C.bg(I)
    if k3<1: bg=cv2.convertScaleAbs(bg,alpha=k3)
    ey=ease((u-2.7)/.35)*(1-max(0,1-abs(u-3.5)/.09));gr=ease((u-3.6)/.4)
    if u>2.5:
        s,c=surf();d=key(u,(2.5,13.),(6,10.2));X,Y,m=C.P(0,d,1.8);g=cairo.RadialGradient(X,Y,m*1.2,X,Y,m*4.2);g.add_color_stop_rgba(0,0,0,0,1.*ease((u-2.5)/.4));g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(X,Y,m*4.2,0,7);c.fill();shadow(c,X,Y,m,t,.25*ease((u-5.)/.2),ey,gr)
        if u>4.3:
            w=ease((u-4.3)/.8)
            for sg in(-1,1): p0=(X+sg*1.6*m,Y);p2=C.P(sg*3.2,d-1.5-3.2*w,2.5)[:2];p1=((p0[0]+p2[0])/2,p0[1]-1.6*m);tubec(c,[p0,p1,p2],m*.17,m*.13);handc(c,*p2,-1.57+sg*.35,m*.42,.15,t)
        bg=lay(bg,s)
    for n,x,y,r,ph in (('br',1.62,1.5,.62,.4),('us',-1.62,1.3,.64,0),('jp',.0,.3,.52,.8)):
        X,Y,m=C.P(x,y,0);tr=ease((u-2.2)/.5);run=ease((u-5.35)/.65)
        lookb=ease((u-3.95)/.35)*(1-ease((u-4.75)/.22)) if n=='jp' else 0
        g={'us':fseq(u,(0,0,WORRY),(.8,.2,dict(WORRY,U=.25,ps=.075)),(4.95,.15,SCARE)),'br':fseq(u,(0,0,WORRY),(1.8,.2,dict(WORRY,U=.25,ps=.07)),(5.0,.15,WIDE)),'jp':fseq(u,(0,0,WORRY),(1.0,.2,dict(WORRY,U=.25,ps=.07)),(4.85,.12,ARC))}[n]
        g['px']=key(u,(0,0),(.9,0),(1.1,.9 if n!='us' else -.9),(2.4,.9 if n!='us' else -.9),(2.7,0));g['yaw']=-2.55*lookb+(.2*math.sin(u*2+ph)*(1-tr));g=blinks(g,u,.75,1.8+ph*.1,3.0)
        shk=.012*math.sin(u*48+ph*9)*tr;hj,qj=0,0
        if u>4.95: v=u-4.95-ph*.08;hj=max(0,3.0*v-9*v*v) if v>0 else 0;qj=.12*math.exp(-max(0,v)*8)
        X,Y,m=C.P(x*(1+.25*run),y-3.1*run,0);bg=ballat(bg,n,g,fr,X+shk*m,Y,r*m,hj*m,qj,dark=.10*(k2<.5))
    return vign(bg,.6+.25*(k2<.5))
# ---------- 4. погоня
_D=[None]
def depth():
    if _D[0] is None:
        dx=(xx-960)/1333.3;dz=-(yy-540)/1333.3;p=.0305;ry=np.cos(p)-dz*np.sin(p);rz=dz*np.cos(p)+np.sin(p);q=np.minimum(np.where(rz<0,1.25/np.maximum(-rz,1e-4),2.45/np.maximum(rz,1e-4)),3.3/np.maximum(np.abs(dx),1e-4));_D[0]=np.minimum(q*ry,60)
    return _D[0]
GR,PULL=4.75,5.75                                                 # рука хватает Бразилию / утаскивает
def sc4(t,fr):
    u=t-S4;sk=4+5*(u<GR);a=[sh(u,q,k,5) for q,k in((2.6,16),(GR,30),(6.55,26))];sx=sk*math.sin(u*31)+sum(q[0] for q in a);sy=sk*math.sin(u*37+1)+sum(q[1] for q in a)
    C=HC().view(key(u,(0,1.06),(4,1.05),(GR+.3,1.22),(6.5,1.16),(7.4,1.05),(11,1.10)),key(u,(0,960),(4.2,960),(GR+.3,1010),(6.6,960),(11,960)),key(u,(0,570),(11,570)),sx,sy)
    I=img(f'run{int(u*30*1.05)%18:02d}.jpg');d=key(u,(0,13.),(2.3,10.),(3.4,11.5),(GR,9.6),(7,9.6),(9,12.),(11,9.));m_=np.clip(1-(depth()-(d-3.8))/3.4,0,1)[...,None];I=(I*m_).astype(np.uint8);bg=C.bg(I)
    s,c=surf();X,Y,m=C.P(0,d-4.4,1.85+.12*math.sin(u*9));op=key(u,(0,.35),(2.2,.9),(3,.3),(GR,.5),(PULL,.6),(6.3,1.),(6.55,0),(8,.3),(11,1.));shadow(c,X,Y,m,t,op,1 if not 6.6<u<7.3 else .5,1)
    for sg in(-1,1):                                               # руки перебирают по стенам
        if sg>0 and GR-.7<u<6.7: continue
        ph=(u*1.6+(.5 if sg>0 else 0))%1;yy_=d-4.4-1.2-3.2*(1-ph);p0=(X+sg*1.6*m,Y);p2=C.P(sg*3.15,max(-2.5,yy_),1.6+1.1*math.sin(ph*3.14))[:2];mm=C.P(0,max(-2.5,yy_),1)[2];p1=((p0[0]+p2[0])/2,min(p0[1],p2[1])-.9*m);tubec(c,[p0,p1,p2],m*.17,mm*.10);handc(c,*p2,-1.57+sg*.4,mm*.30,.1,t)
    bg=lay(bg,s)
    L=[('br',.15,1.9,.62,.4),('us',-1.7,.95,.64,0),('jp',1.62,.55,.52,.75)]
    hs=None
    for n,x,y,r,ph in L:
        if u>2 and n=='us': x+=.0;
        h,q=hop(u,2.7,ph,.55);x+=.18*math.sin(u*2.3+ph*5);dark=0;sx_=None;rot=.10*math.sin((u*2.7+ph)*math.pi)
        g={'us':fseq(u,(0,0,SCARE),(3.3,.3,WORRY),(GR+.2,.2,SCARE),(7.5,.4,WIDE)),'br':fseq(u,(0,0,WIDE),(3.3,.3,WORRY),(GR-.1,.12,SCARE)),'jp':fseq(u,(0,0,ARC),(4,.3,WORRY),(GR+.2,.2,ARC))}[n]
        g['yaw']=.16*math.sin(u*3+ph*4);g['px']=.3*math.sin(u*2.5+ph*3)
        if n=='us' and 2.0<u<3.1: v=(u-2.0)/1.1;h+=1.15*4*v*(1-v);q*=.3     # перепрыгивает руку
        if n=='jp' and u>6.8: g['px']=-.8;g['yaw']=-.35*ease((u-6.8)/.3)*(1-ease((u-8.2)/.3))
        if n=='us' and u>6.8: g['px']=.8;g['yaw']=.35*ease((u-6.8)/.3)*(1-ease((u-8.2)/.3))
        if n!='br' and u>8: x*=1-.35*ease((u-8)/1.)
        if n=='br' and u>GR:
            w=ease((u-GR)/.25);pl=cl((u-PULL)/.72)**1.8;st=math.sin(min(1,(u-GR)/(PULL-GR))*1.57);h=h*(1-w)+(.55+.10*math.sin(u*30))*w;y_=y+(d-4.4-.9-y)*pl;x=x*(1-pl)+0*pl;h=h*(1-pl)+1.5*pl;q=-.20*st*(1-pl);rot=.12*math.sin(u*34)*(1-pl)+2.2*pl;y=y_;dark=.75*pl;g['yaw']=.12*math.sin(u*30);g['px']=0
            if u>6.52: continue
        if n=='us' and 1.95<u<3.0:                                # первая рука промахивается под США
            s,c=surf();v=ease((u-1.95)/.42)*(1-ease((u-2.62)/.35));p0=C.P(-1.2,d-5.4,.5)[:2];e=C.P(x,(d-5.4)+(y-(d-5.4))*v,.16);tubec(c,[p0,((p0[0]*.5+e[0]*.5)-60,(p0[1]+e[1])/2+20),e[:2]],m*.15,e[2]*.12);handc(c,e[0],e[1],1.35,e[2]*.36,ease((u-2.45)/.12)*.9,t);bg=lay(bg,s)
        X_,Y_,mm=C.P(x,y,0);bg=ballat(bg,n,g,fr,X_,Y_,r*mm,h*mm,q,rot,dark,.5)
        if n=='br' and u>GR-.62:                                   # рука тянется, хватает и утаскивает
            v=ease((u-GR+.62)/.60);p0=C.P(1.9,d-4.6,2.3)[:2];tx,ty,tm=C.P(x+.10,y-.05,h+r*1.55);w0=C.P(1.2,d-6,2.2)
            ex=p0[0]+(tx-p0[0])*v;ey=p0[1]+(ty-p0[1])*v;em=m+(tm-m)*v;s,c=surf();p1=((p0[0]+ex)/2+40*(1-cl((u-PULL)/.3)),min(p0[1],ey)-110*(1-cl((u-PULL)/.3)));cu=ease((u-GR+.03)/.14);tubec(c,[p0,p1,(ex,ey-em*.10)],m*.18,em*.15);handc(c,ex,ey,1.57,em*.44,.12+.52*cu,t);bg=lay(bg,s)
    # счётчик
    k=ease((u-7.0)/.3);bg=hud(bg,3 if u<7.0 else 2,u-7.0,fr)
    return vign(bg,.62)
_H={}
def hud(bg,n,dt,fr):
    for i,nm in enumerate(('us','jp','br')):
        if nm not in _H: setres(1.);F=Face(0,.02,0,5);_H[nm]=(ballimg(nm,0,.02,0,0,face(F,dict(F0,t=0,**CALM) if 0 else {**F0,**CALM,'t':0},*BR[nm])),R,S)
        im,R_,S_=_H[nm];r=46;out=nm=='br' and dt>=0;p=1+.35*math.exp(-max(0,dt)*6)*(nm=='br' and dt>=0);k=r*p/R_;x,y=90+i*112,86
        if out: im=np.dstack([np.repeat(im[...,:3].mean(2,keepdims=True)*.45,3,2),im[...,3:]])
        bg=paste(bg,im,np.float64([[k,0,x-k*S_/2],[0,k,y-k*S_/2]]))
        if out:
            s,c=surf();c.set_line_cap(cairo.LINE_CAP_ROUND);v=cl(dt/.22)
            for wd,cc in((20,(.05,.02,.02)),(12,(.93,.10,.08))):
                c.set_line_width(wd);c.set_source_rgb(*cc);a=min(1,v*2);c.move_to(x-38,y-38);c.line_to(x-38+76*a,y-38+76*a);c.stroke()
                if v>.5: b=v*2-1;c.move_to(x+38,y-38);c.line_to(x+38-76*b,y-38+76*b);c.stroke()
            bg=lay(bg,s)
    return bg
# ---------- 5. лабиринт сверху
MZ=[l for l in open(Z+'maze.txt').read().split('\n') if l];H0,W0=len(MZ),len(MZ[0])
def route(a,b):
    from collections import deque
    Q=deque([a]);P={a:None}
    while Q:
        q=Q.popleft()
        if q==b: break
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            n=(q[0]+d[0],q[1]+d[1])
            if n not in P and MZ[n[1]][n[0]]!='#': P[n]=q;Q.append(n)
    r=[];q=b
    while q: r.append(q);q=P[q]
    return [((i-W0/2+.5)*2-(.4 if i<9 else 0),(H0/2-j-.5)*2+.62) for i,j in r[::-1]]
RT=route((7,9),(20,3))
def along(s):
    s=cl(s,0,(len(RT)-1)*2-.001);i=int(s/2);f=s/2-i;a,b=RT[i],RT[i+1];return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
def alongs(s): p=[along(s+q) for q in(-.7,-.35,0,.35,.7)];return sum(q[0] for q in p)/5,sum(q[1] for q in p)/5
def sc5(t,fr):
    u=t-S5;LN=(len(RT)-1)*2;v=(LN-5)/5.1;s0=5+u*v;C=Cam((0,-7.,27),(0,-.4,0),1333.3);C.p=math.atan2(-27,6.6)
    x,y=alongs(s0-1);C.z=1;q=C.P(x,y,0);C.view(key(u,(0,2.75),(5.5,3.0)),q[0],q[1]-20);bg=C.bg(img('top.jpg'))
    # выход: зелёный свет в конце
    ex=along(LN);E=C.P(*ex,0);ov=np.zeros((H,W),np.float32)
    s,c=surf();g=cairo.RadialGradient(E[0],E[1],2,E[0],E[1],E[2]*2.4);p=.75+.2*math.sin(u*6);g.add_color_stop_rgba(0,.55,1,.6,.95*p);g.add_color_stop_rgba(.4,.15,.95,.35,.55*p);g.add_color_stop_rgba(1,.1,.9,.3,0);c.set_source(g);c.arc(E[0],E[1],E[2]*2.4,0,7);c.fill();bg=lay(bg,s)
    # темнота ползёт следом
    s,c=surf();sd=s0-6.2-1.6*(1-ease(u/1.5))+1.6*ease((u-3.2)/1.8)
    q=-6.
    while q<sd:
        a=alongs(max(0,q)) if q>=0 else (RT[0][0],RT[0][1]);X,Y,m=C.P(*a,0);r=m*(2.1+.35*math.sin(q*2+t*5));g=cairo.RadialGradient(X,Y,r*.45,X,Y,r);g.add_color_stop_rgba(0,.008,.008,.012,1);g.add_color_stop_rgba(1,.008,.008,.012,0);c.set_source(g);c.arc(X,Y,r,0,7);c.fill();q+=.5
    hx,hy=alongs(max(0,sd));X,Y,m=C.P(hx,hy,.6);tg=C.P(*alongs(s0-2.6),.3)
    for i in range(3): a=(i-1)*.5;w=.75+.25*math.sin(t*8+i*2);p2=(X+(tg[0]-X)*w+a*m,Y+(tg[1]-Y)*w+abs(a)*m*.5);tubec(c,[(X,Y),((X+p2[0])/2+a*m*1.5,(Y+p2[1])/2),p2],m*.22,m*.10);handc(c,*p2,math.atan2(tg[1]-Y,tg[0]-X),m*.26,.2,t)
    shadow(c,X,Y,m*.62,t,.5,1,1,((tg[0]-X)/300,0));bg=lay(bg,s)
    for n,ds,r,ph in(('jp',-2.0,.60,.5),('us',0,.70,0)):
        a=alongs(s0+ds);b=alongs(s0+ds+.5);X,Y,m=C.P(*a,0);h,q=hop(u,3.,ph,.40);g=dict({'us':SCARE,'jp':ARC}[n]);dx=b[0]-a[0];g['yaw']=cl(dx*1.3,-.6,.6);g['px']=cl(dx*2,-.9,.9);g['pitch']=-.25*cl((b[1]-a[1])*2,-1,1);g['py']=-.6*cl((b[1]-a[1])*2,-1,1)
        k=1-ease((s0+ds-(LN-1.6))/1.6);bg=ballat(bg,n,g,fr,X,Y+r*m*.42,r*m*max(.02,k),h*m,q,.1*math.sin(u*9+ph)) if k>.05 else bg
    bg=hud(bg,2,9,fr);w=ease((u-5.05)/.45)
    if w>0: bg=cv2.addWeighted(bg,1-w,np.full_like(bg,255),w,0)
    return vign(bg,.55*(1-w))
# ---------- 6. этаж второй: супермаркет
def sc6(t,fr):
    u=t-S6;C=Cam((0,-4.6,1.55),(0,14,2.15),1173.3);a=[sh(u,q,k,6) for q,k in((.75,16),(1.0,14),(6.0,10))];C.view(key(u,(0,1.75),(1.4,1.70),(3.6,1.0),(5.4,1.0),(8.5,1.16)),key(u,(0,960),(8.5,940)),key(u,(0,760),(1.4,760),(3.6,540),(8.5,570)),sum(q[0] for q in a),sum(q[1] for q in a));bg=C.bg(grade_shop())
    # дальние ряды гаснут
    off=ease((u-5.6)/.2);fl=float(math.sin(u*60)>-.2) if 5.4<u<6.1 else 1
    if u>5.4:
        X,Y=C.T(960,500);d=key(u,(5.6,60),(6.1,34),(7.0,20),(8.4,13.));m=C.P(0,d,1)[2];s,c=surf();rr=m*13.;g=cairo.RadialGradient(X,Y,rr*.12,X,Y,rr);[g.add_color_stop_rgba(q,.01,.01,.014,off*(1-q)**1.35) for q in(0,.15,.3,.45,.6,.75,.9,1)];c.set_source(g);c.save();c.translate(X,Y);c.scale(1.5,.85);c.translate(-X,-Y);c.arc(X,Y,rr,0,7);c.restore();c.fill();c.set_source_rgba(.01,.01,.014,.30*off);c.paint();e=ease((u-6.5)/.3)
        PX,PY,pm=C.P(0,d,2.0);shadow(c,PX,PY,pm*1.15,t,.3+.4*ease((u-7.6)/.3),e,ease((u-6.9)/.3));bg=lay(bg,s)
        if u<6.2: bg=cv2.convertScaleAbs(bg,alpha=.72+.28*fl)
    # рука выползает из-за полки слева
    if u>4.3:
        s,c=surf();w=ease((u-4.3)/.9);w2=ease((u-7.7)/.5);p0=C.P(-7.,1.9,2.4);p2=C.P(-3.72+.45*w-.5*(1-w)+w2*1.6,1.75-w2*1.0,2.2-.15*w);m=p2[2];cx=C.P(-3.72,1.9,0)[0];c.rectangle(-50,-50,W+100,H+100);c.new_path();tubec(c,[p0[:2],((p0[0]+p2[0])/2,p2[1]-m*.7),p2[:2]],m*.14,m*.12);handc(c,p2[0],p2[1],.55+.12*math.sin(t*3),m*.38,.30-.25*w2,t);bg=lay(bg,s)
    for n,x,y,r,ph,t0 in(('us',-1.05,.6,.66,0,.0),('jp',1.05,.35,.54,.6,.25)):
        v=u-t0
        if v<0: continue
        k=ease(v/.75);px_=x-(1-k)*(4.5 if n=='us' else -4.5);h=abs(math.sin(v*6.5))*.8*math.exp(-v*2.2)*(v<1.45);X,Y,m=C.P(px_,y,0);q=.16*math.exp(-max(0,v-.72)*7)*(v>.72)
        if n=='us':
            g=fseq(u,(0,0,SCARE),(1.0,.2,DIZZY),(1.7,.25,dict(CALM,U=.25,ps=.10,by=-.45)),(2.3,.3,GRIN));g['spk']=ease((u-2.2)/.3);g['py']=-.9*ease((u-1.6)/.3)*(1-ease((u-5)/.4))+.1;g['pitch']=-.25*ease((u-1.6)/.3)*(1-ease((u-5)/.4))
            if u>2.5: h+=.38*abs(math.sin((u-2.5)*5.6))*(1-ease((u-7.0)/.3));q+=.10*(abs(math.sin((u-2.5)*5.6))<.2)*(u<7)
            if u>7.4: g=mix(g,dict(SCARE,spk=0),ease((u-7.4)/.15));g['spk']=0
            g['yaw']=.25*math.sin(u*2.2)*(u<7.2)
        else:
            g=fseq(u,(0,0,ARC),(1.2,.2,DIZZY),(1.9,.3,WORRY),(5.1,.15,dict(WORRY,U=.26,D=.25,ps=.055,by=-.47)),(5.7,.15,ARC));lk=ease((u-4.9)/.25);g['px']=-.95*lk+.4*math.sin(u*2)*(1-lk);g['yaw']=-.30*lk
            if 5.6<u<7.3: px_-=.42*ease((u-5.6)/.2);px_+=.10*math.sin(u*26);X,Y,m=C.P(px_,y,0)     # толкает США в бок
        g['roll']=(1-k)*(-5.5 if n=='us' else 5.5);g=blinks(g,u,1.55+ph*.2,3.6+ph);bg=ballat(bg,n,g,fr,X,Y,r*m,h*m,q+.015*math.sin(u*3+ph),shade=.42)
    bg=hud(bg,2,9,fr);w=1-ease(u/.5)
    if w>0: bg=cv2.addWeighted(bg,1-w,np.full_like(bg,255),w,0)
    k=ease((u-8.25)/.12)
    return vign(cv2.convertScaleAbs(bg,alpha=1-k),.35+.4*off)
def grade_shop():
    if 'gs' not in _I:_I['gs']=cv2.convertScaleAbs(img('shop.jpg'),alpha=.97)
    return _I['gs']
def frame(i):
    t=i/FPS
    for a,f in((S6,sc6),(S5,sc5),(S4,sc4),(S3,sc3),(S2,sc2),(0,sc1)):
        if t>=a: return f(t,i)
if __name__=='__main__':
    import time
    if sys.argv[1]=='s':
        T=time.time();R_=[cv2.resize(frame(int(float(x)*FPS)),(640,360),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T)/len(R_),2));R_+=[R_[0]*0]*(-len(R_)%3);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R_[k:k+3]) for k in range(0,len(R_),3)])[...,::-1])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);os.makedirs(Z+'fr',exist_ok=True)
        for i in range(a,min(b,NF)):
            f=f'{Z}fr/{i:05d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',frame(i)[...,::-1],[1,95]);os.rename(f+'.t.jpg',f)
