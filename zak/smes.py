# smes.py — смесь: край своим цветом + сочнее краски. import smes после belee
from belee import *
import film as F, belee, core
def holes(n):
    a=np.array(Image.open(A2+n+'.png')).astype(np.float32)/255;w=a[...,3:];b=cv2.GaussianBlur(a[...,:3]*w,(0,0),14)/np.maximum(cv2.GaussianBlur(w[...,0],(0,0),14)[...,None],1e-3);return a[...,:3]*w+np.clip(b,0,1)*(1-w)
F.BR['de']=(['#23212b','#4b4752','#14121a'],('#2f86d0','#9fe0ff','#123f70'),('#1d1a22','#6a5a4c'));F.BR['it']=(['#e9e2d2']*3,('#5a3a1c','#b98a4a','#2a1a0c'),('#2a1a12','#7a5434'))
_w='#f2ede0';F.BR.update({'ru':(['#efeae0']*3,('#4a7fa8','#a9d6ea','#1e3d5c'),('#4a3020','#9a6f48')),'gb':(['#2a47a0','#4a68bc','#182c6e'],('#4f8f8a','#b5e6d8','#1f4a48'),('#6a4326','#b07a48')),'eg':(['#c9303a','#e0585a','#8e1a26'],('#7a4a1c','#d8a050','#3a200c'),('#1a141c','#4c4250')),'in':(['#f0861c','#ffac4e','#b8600e'],('#5a3418','#c08848','#2a160a'),('#1a141c','#4c4250')),'au':(['#2a47a0','#4a68bc','#182c6e'],('#3f9a4e','#b4e88a','#1a4c26'),('#b07a34','#e8bc70')),'nz':(['#2a47a0','#4a68bc','#182c6e'],('#8a6a2a','#e2c070','#4a3410'),('#4a3020','#8a6040')),'fr':([_w]*3,('#5a7fae','#b8d8f0','#2a4468'),('#2a1c18','#6a5040')),'ca':([_w]*3,('#3f7fa0','#a8dcf0','#1a4058'),('#8a4a22','#c88450'))})
NEW=('ru','gb','eg','in','au','nz','fr','ca')
for n in('de','it')+NEW: core.SHEET[n]=(np.clip(white(holes(n)),0,1)*255+.5).astype(np.uint8)
def juicy(a,s=1.17,v=1.05):
    m=a.max(2,keepdims=True);g=a.mean(2,keepdims=True);sat=(m-a.min(2,keepdims=True));k=1+(s-1)*np.clip(sat*3,0,1);return np.clip((g+(a-g)*k)*(1+(v-1)*np.clip(sat*3,0,1)),0,1)
def own(rgb,al,sig=9,dk=.36,strict=.30):                          # тушь → тёмный оттенок соседнего цвета
    mx=rgb.max(2);sat=mx-rgb.min(2);ink=np.clip((strict-mx)/.08,0,1)*np.clip((.13-sat)/.04,0,1)*(al>.02);w=(1-np.clip(ink*3,0,1))*al;w=(w>.9)*1.*np.clip((mx-.16)/.1,0,1)
    num=cv2.GaussianBlur(rgb*w[...,None],(0,0),sig);den=cv2.GaussianBlur(w.astype(np.float32),(0,0),sig);far=cv2.GaussianBlur(rgb*w[...,None],(0,0),sig*4)/np.maximum(cv2.GaussianBlur(w.astype(np.float32),(0,0),sig*4),1e-4)[...,None];q=np.where(den[...,None]>.01,num/np.maximum(den,1e-4)[...,None],far);q=np.clip(edge(q,dk),0,1);return rgb*(1-ink[...,None])+q*ink[...,None]
def edge(q,dk):                                                   # белое → серо-синее, цветное → глубокий свой
    m=q.max(2,keepdims=True);s=(m-q.min(2,keepdims=True))/np.maximum(m,1e-3);g=q.mean(2,keepdims=True);c=np.clip(g+(q-g)*1.35,0,1)*dk;w=np.clip((.25-s)/.2,0,1);return c*(1-w)+np.array([.33,.33,.43],np.float32)*m*w
MIX=True
OD0={k:v.copy() for k,v in OD.items()};SH0={k:v.copy() for k,v in core.SHEET.items()};OD1={};SH1={}
for k,v in OD0.items():
    A=v[...,3:];c=np.clip(v[...,:3]/np.maximum(A,1e-3),0,1)
    if k in('tirol',): pass
    c=juicy(c); 
    if k not in('puchok','kotelok','beret','nonna'): c=own(c.astype(np.float32),A[...,0].astype(np.float32),dk=.42 if k=='usy' else .36)
    OD1[k]=np.concatenate([c*A,A],2).astype(np.float32)
for n in('us','br','jp','de','it')+NEW:
    c=juicy(SH0[n].astype(np.float32)/255)
    if n in('jp','br','nz'): c=own(c.astype(np.float32),np.ones(c.shape[:2],np.float32))
    SH1[n]=(np.clip(c,0,1)*255+.5).astype(np.uint8)
def mild():                                                       # тень светлее и без сиреневой грязи
    for k,q in list(core._RES.items()):
        if len(q)==9: continue
        for v in range(3):
            m=q[3][0][v];u=m[...,:3]*m[...,3:]+(1-m[...,3:])*.6;g=u.mean(2,keepdims=True);u=g+(u-g)*.40;u=np.clip(.17+.86*u,0,1.15);q[3][0][v]=np.dstack([u,np.ones(u.shape[:2],np.float32)]).astype(np.float32)
        core._RES[k]=tuple(q)+(1,)
MM0={}
for k in(1.35,1.): setres(k)
RES0={k:(q[:3]+([[i.copy() for i in g] for g in q[3]],)+q[4:]) for k,q in core._RES.items()}
mild();RES1={k:q[:8] for k,q in core._RES.items()}
def useres(on): core._RES.clear();core._RES.update(RES1 if on else RES0);setres(1.35);setres(1.)
_bi=core.ballimg
def ball2(name,yaw,pitch,roll,v,fc,red=0):
    if not MIX: return _bi(name,yaw,pitch,roll,v,fc,red)
    II=core.II;z=[np.zeros_like(i) for i in II];core.II=z
    try: im=_bi(name,yaw,pitch,roll,v,fc,red); base=_bi(name,yaw,pitch,roll,v,np.zeros_like(fc),red)
    finally: core.II=II
    i=II[v];al=i[...,3:];b=base[...,:3];w=(base[...,3]>.97).astype(np.float32);q=cv2.GaussianBlur(b*w[...,None],(0,0),core.R*.035)/np.maximum(cv2.GaussianBlur(w,(0,0),core.R*.035),1e-4)[...,None]
    q=np.clip(edge(np.clip(q,0,1),.34),0,1);r=np.sqrt(core.X0**2+core.Y0**2)[...,None];hatch=np.clip((.955-r)/.02,0,1);al=al*(1-.45*hatch)   # штриховка мягче
    return core.over(im,np.concatenate([q*al,al],2).astype(np.float32))
F.ballimg=ball2
def setmix(on):
    global MIX
    MIX=on;useres(on)
    for k in OD: OD[k]=(OD1 if on else OD0)[k]
    for n in SH1: core.SHEET[n]=(SH1 if on else SH0)[n]
    F._F.clear()
setmix(True)
SM=dict(U=.15,D=.19,tilt=.10,ps=.13,by=-.33,bt=.05,ba=.05,bw=.08,lid=.8,mw=.24,mc=.07,mt=-.04,my=.36,px=.5)
LAUGH=dict(GRIN,U=.13,D=-.115,by=-.40,mw=.36,cl=.34,my=.17)
if __name__=='__main__':
    import od_film as OF
    L3=(('us',dict(CALM,mc=.05,mw=.2),430,0),('br',GRIN,960,40),('jp',WORRY,1490,80));L2=(('de',SM,610,20),('it',LAUGH,1310,60))
    for on in(0,1):
        setmix(bool(on))
        for j,L in enumerate((L3,L2)):
            b=img('hall3.jpg').copy()
            for n,g,x,fr in L: b=odet(b,n,g,fr,x,950,212 if j==0 else 232)
            cv2.imwrite(f'/tmp/sm{on}{j}.jpg',b[...,::-1],[1,95])
        cv2.imwrite(f'/tmp/sm{on}2.jpg',OF.fr_(348)[...,::-1],[1,95])
