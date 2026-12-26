import re,core
from core import *
src=open('who.py').read(); exec(re.search(r'^BR=.*$',src,re.M).group(0))
exec([l for l in open('seqs.py').read().split('\n') if l.startswith('F0=')][0])
setres(1.35)
def mk(n,seed,v,**g):
    p=dict(F0);p.update(t=0,vn=.25);p.update(g);F=Face(p.pop('yaw',0),p.pop('pitch',0),p.pop('roll',0),seed);r=(F.y,F.p,F.r)
    return ballimg(n,*r,v,face(F,p,*BR[n]))
FE=dict(U=.27,D=.25,ps=.055,lid=0,tilt=0,mc=0,by=-.47,ba=.09,bt=-.10,bw=.07,te=.07,to=.42,es=1.08)
A=dict(us=mk('us',11,0,**FE|dict(cu=-.10,cl=.44,mw=.17,my=.27,px=.2,yaw=.12,roll=-.05)),
 br=mk('br',12,1,**FE|dict(cu=-.05,cl=.30,mw=.33,my=.30,mt=-.10,mc=-.04,px=-.2,yaw=-.12,roll=.06)),
 jp=mk('jp',13,2,**FE|dict(cu=-.13,cl=.13,mw=.30,my=.40,mc=-.16,px=0,to=.35)))
bg=cv2.resize(cv2.cvtColor(cv2.imread('/home/claude/can/w/b_summit.jpg'),cv2.COLOR_BGR2RGB),(1920,1080),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def put(bg,im,x,y,r):
    k=r/R;n=int(S*k);q=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA);sh=np.zeros((1080,1920),np.float32);cv2.ellipse(sh,(int(x),int(y+r*.97)),(int(r*.92),int(r*.17)),0,0,360,.62,-1);sh=cv2.GaussianBlur(sh,(0,0),r*.07);bg=bg*(1-sh[...,None])
    x0=int(x-n/2);y0=int(y-n/2);a0,b0=max(0,-x0),max(0,-y0);x1=min(1920,x0+n);y1=min(1080,y0+n);q=q[b0:y1-y0,a0:x1-x0];t=bg[max(0,y0):y1,max(0,x0):x1];bg[max(0,y0):y1,max(0,x0):x1]=q[...,:3]+t*(1-q[...,3:]);return bg
bg=put(bg,A['us'],330,690,228);bg=put(bg,A['br'],1590,690,228);bg=put(bg,A['jp'],964,815,185)
Image.fromarray((np.clip(bg,0,1)*255).astype(np.uint8)).save('/tmp/mas.png')
