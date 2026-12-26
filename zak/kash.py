# kash.py — быстрые лица: кисти в памяти, лицо пишется один раз на округлённую позу и лежит на диске (fc/). import kash ПОСЛЕ teni
import hashlib,json,pickle
from teni import *
import odet as OD_,hand,film as _f
_BI={}
def _stroke(s,name,col,size,P,lock=False,erase=False,speed=900,**kw):
    k=(name,col,round(size,2),lock,erase,tuple(sorted(kw.items())))
    if k not in _BI:
        bi=hand.B.BrushInfo(open(hand.BR+name+'.myb').read());bi.set_color_rgb(hand.rgb(col));bi.set_base_value('radius_logarithmic',math.log(size))
        if lock: bi.set_base_value('lock_alpha',1.0)
        if erase: bi.set_base_value('eraser',1.0)
        for a,v in kw.items(): bi.set_base_value(a,v)
        _BI[k]=bi
    bi=_BI[k];pts=hand.smooth(P)
    for att in range(6):
        b=hand.brush(att>0);b.brushinfo.load_from_brushinfo(bi);x,y,_=pts[0];s.s.begin_atomic();b.reset();be=s.s.backend
        go=lambda x,y,p,dt:b.stroke_to(be,float(x),float(y),float(max(0,min(1,p))),0.,0.,dt,1.,0.,0.)
        go(x,y,0,10.);go(x,y,0,.01);px,py=x,y
        for x,y,p in pts: d=math.hypot(x-px,y-py);go(x,y,p,max(.004,d/speed));px,py=x,y
        go(px,py,0,.02)
        if any(q[2]>0 and q[3]>0 for q in s.s._backend.end_atomic()): break
hand.Layer.stroke=_stroke
FC=Z+'fc/';os.makedirs(FC,exist_ok=True)
STEP=dict(yaw=.05,pitch=.06,roll=.05,U=.03,D=.03,px=.12,py=.12,ps=.01,by=.03,bt=.04,ba=.03,bw=.02,lid=.2,mw=.03,mc=.03,my=.03,cu=.03,cl=.045,te=.03,to=.15,tilt=.05,es=.04,vn=.12,mt=.03,mx=.02)
MEM={};STAT_=[0,0]
def qz(g):
    o={}
    for k,v in g.items():
        if isinstance(v,(int,float)) and k in STEP: v=round(round(v/STEP[k])*STEP[k],3)
        o[k]=v
    return o
def fsprite(n,g,fr,big=0,half=None):
    g=qz({k:v for k,v in g.items() if k not in('sq','rot','kn')});var=(fr//7)%2;half=(big==0) if half is None else half
    key=json.dumps([n,sorted((k,v if not isinstance(v,(int,float)) else round(float(v),3)) for k,v in g.items() if isinstance(v,(int,float,str,type(None)))),var,int(big),int(half)]);h=hashlib.md5(key.encode()).hexdigest()
    if h in MEM: a=MEM.pop(h);MEM[h]=a
    else:
        f=FC+h+'.npy'
        if os.path.exists(f):
            try: a=np.load(f)
            except Exception: a=None
        else: a=None
        if a is None:
            STAT_[0]+=1;setres(1.35 if big else 1.);p=dict(F0);p.update(t=0.,vn=0);p.update(g);y,pi,r=p.pop('yaw',0),p.pop('pitch',.02),p.pop('roll',0)
            F_=Face(y,pi,r,var*7+ord(n[0])*13+ord(n[1]));im=F.ballimg(n,y,pi,r,var,face(F_,p,*BR[n]))
            if half: im=cv2.resize(im,(core.S//2,core.S//2),interpolation=cv2.INTER_AREA)
            a=(np.clip(im,0,1)*255+.5).astype(np.uint8);np.save(f+f'.{os.getpid()}.npy',a);os.replace(f+f'.{os.getpid()}.npy',f)
        MEM[h]=a
        if len(MEM)>500: MEM.pop(next(iter(MEM)))
    S_=a.shape[0];return a.astype(np.float32)*(1/255.),(280*(1.35 if big else 1.))*(.5 if half else 1.),S_
OD_.sprite=fsprite
# одежда в половинном размере для мелких шаров не нужна: paste сам берёт INTER_AREA
