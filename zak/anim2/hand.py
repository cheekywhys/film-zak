import os;os.environ["OMP_NUM_THREADS"]="1"
import sys,math,os,json,random
sys.path.insert(0,'/usr/lib/mypaint')
import numpy as np
from lib import mypaintlib,tiledsurface,brush as B
BR='/usr/share/mypaint-data/2.0/brushes/'
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def smooth(P,step=4.0):
    P=[(p[0],p[1],p[2] if len(p)>2 else .5) for p in P]
    if len(P)==1:P=P*2
    Q=[P[0]]+P+[P[-1]];out=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=map(np.array,Q[i-1:i+3]);n=max(2,int(math.hypot(*(c-b)[:2])/step))
        for k in range(n):
            t=k/n;out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    out.append(P[-1]);return out
STAT=[0,0];_b=[None]
def brush(new=False):
    if _b[0] is None or new:
        _b[0]=B.Brush(B.BrushInfo(open(BR+'deevad/liner.myb').read()))
    return _b[0]
_keep=[]
class Layer:
    def __init__(s): s.s=tiledsurface.MyPaintSurface()
    def stroke(s,name,col,size,P,lock=False,erase=False,speed=900,**kw):
        bi=B.BrushInfo(open(BR+name+'.myb').read())
        bi.set_color_rgb(rgb(col)); bi.set_base_value('radius_logarithmic',math.log(size))
        if lock: bi.set_base_value('lock_alpha',1.0)
        if erase: bi.set_base_value('eraser',1.0)
        for k,v in kw.items(): bi.set_base_value(k,v)
        pts=smooth(P)
        for att in range(6):
            b=brush(att>0); b.brushinfo.load_from_brushinfo(bi); x,y,_=pts[0]
            s.s.begin_atomic(); b.reset()
            def go(x,y,p,dt): b.stroke_to(s.s.backend,float(x),float(y),float(max(0,min(1,p))),0.0,0.0,dt,1.0,0.0,0.0)
            go(x,y,0,10.0); go(x,y,0,.01)
            px,py=x,y
            for x,y,p in pts:
                d=math.hypot(x-px,y-py); go(x,y,p,max(.004,d/speed)); px,py=x,y
            go(px,py,0,.02)
            bb=[1 for q in s.s._backend.end_atomic() if q[2]>0 and q[3]>0]
            STAT[0]+=1
            if not bb:
                STAT[1]+=1; continue
            break
    def arr(s,W,H):
        out=np.zeros((H,W,4),np.float32);N=64
        for ty in range(H//N+1):
            for tx in range(W//N+1):
                if (tx,ty) not in s.s.get_tiles(): continue
                with s.s.tile_request(tx,ty,readonly=True) as t:
                    h=min(N,H-ty*N);w=min(N,W-tx*N)
                    if h>0 and w>0: out[ty*N:ty*N+h,tx*N:tx*N+w]=t[:h,:w].astype(np.float32)/32768
        return out
def comp(layers,W,H,bg=(244,236,220)):
    im=np.ones((H,W,3),np.float32)*(np.array(bg)/255)
    for l in layers:
        a=l.arr(W,H); im=a[...,:3]+im*(1-a[...,3:])
    return im
def save(im,f):
    from PIL import Image
    Image.fromarray((np.clip(im,0,1)*255+.5).astype('uint8')).save(f)
