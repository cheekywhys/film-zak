from hand import *
from PIL import Image
import numpy as np
RIG='deevad/rigger_brush';OIL='tanda/oil-01-paint';ACR='tanda/acrylic-04-paint';PEN='deevad/soft-dip-pen';LIN='deevad/liner'
rnd=random.Random(5);J=lambda a:(rnd.random()*2-1)*a
def hx(c): return '#%02x%02x%02x'%tuple(int(max(0,min(255,round(v)))) for v in c)
def un(h): h=h.lstrip('#');return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def rgba(L,W,H):
    a=L.arr(W,H);al=np.clip(a[...,3:],0,1);c=np.where(al>1e-4,a[...,:3]/np.maximum(al,1e-4),0)
    return (np.concatenate([np.clip(c,0,1)**(1/2.2),al],2)*255+.5).astype('uint8')
K=330;SW=int(K*4.6);SH=int(K*math.pi)   # развёртка краски
def sheet(name,edges,cols,vert):
    L=Layer()
    def pt(b,s):  # b — поперёк полос (-1..1), s — вдоль
        if vert: # полосы сверху вниз
            lat=s*1.5; v=b/max(.35,math.cos(lat)); lon=math.asin(max(-1,min(1,v))) if abs(b)<.8 else math.copysign(1.1+(abs(b)-.8)*6,b)
        else: lat=math.asin(max(-1,min(1,b)));lon=s*2.3
        return (SW/2+lon*K,SH/2+lat*K)
    for i,c in enumerate(cols):
        lo,hi=edges[i],edges[i+1];c=un(c)
        for lay,(sz,n,ln,jt,op,br) in enumerate(((17,60,2.2,.0,1.6,LIN),(13,330,.55,.075,1.0,RIG),(6,300,.36,.10,.8,RIG),(5,150,.26,.13,.6,OIL))):
            pad=sz/K*1.02
            for k in range(n):
                b=lo+pad+(hi-lo-2*pad)*((k+.5)/n if lay==0 else rnd.random())
                if lay==1 and k<70: b=(lo+pad) if k%2 else (hi-pad)
                s=0 if lay==0 else J(1.0); q=[(-.5,.5),(-.15,.75),(.2,.75),(.5,.35)]
                col=c*(1+J(jt))+np.array([J(9),J(7),J(9)])*(lay>0)
                if lay and rnd.random()<.25: col=col*.86+un('#ffd9a0' if rnd.random()<.6 else '#7a86c8')*.14
                L.stroke(br,hx(col),sz,[(*pt(max(lo+pad*.9,min(hi-pad*.9,b+J(.012))),max(-1.05,min(1.05,s+ln*u))),p) for u,p in q],speed=5000,opaque=op)
    im=rgba(L,SW,SH); im=np.array(im); print(name,'дыр:',(im[SH//5:SH*4//5,300:-300,3]<250).sum()); Image.fromarray(im).save(name+'.png')
R=280;S=704;C=352
LT=np.array([-.52,-.64,.57])
def shade(v):
    M=Layer();G=Layer();I=Layer()
    m=lambda x,y,p=.5:(C+R*x,C+R*y,p)
    def mul(x,y):
        z=math.sqrt(max(0,1-x*x-y*y));k=x*LT[0]+y*LT[1]+z*LT[2]; t=max(0,min(1,(k+.22)/.72));t=t*t*(3-2*t)
        c=un('#5b4a86')*(1-t)+un('#fffdf6')*t; r=max(0,x*.45+y*.8)*(1-z)**1.6
        return c*(1-min(.6,r*1.3))+un('#c98a5e')*min(.6,r*1.3)
    rr=0
    while rr<1.0: M.stroke(LIN,'#d0c8d8',R*.05,[m(rr*math.cos(i*.3),rr*math.sin(i*.3),.6) for i in range(23)],speed=6000);rr+=.045
    for sz,n,ln in ((.085,380,.42),(.045,520,.30),(.024,260,.2)):
        for i in range(n):
            r=math.sqrt(rnd.random());a=rnd.random()*6.283;x=r*math.cos(a);y=r*math.sin(a)
            tx,ty=-(y+.5),(x+.45);d=math.hypot(tx,ty)+1e-6;tx/=d;ty/=d
            q=[(x+tx*ln*k-x*k*k*.6*ln,y+ty*ln*k-y*k*k*.6*ln) for k in (-.5,-.15,.2,.5)]
            M.stroke(RIG if sz>.03 else OIL,hx(mul(x,y)*(1+J(.03))),R*sz,[m(*u,p) for u,p in zip(q,(.4,.75,.7,.3))],lock=True,speed=6000,opaque=.9)
    for i in range(150):
        r=.42*math.sqrt(rnd.random());a=rnd.random()*6.283;x=-.42+r*math.cos(a);y=-.50+r*math.sin(a)
        if x*x+y*y>.86: continue
        tx,ty=-(y+.5),(x+.42);d=math.hypot(tx,ty)+1e-6
        G.stroke(RIG,'#fff0c4',R*.05,[m(x-tx/d*.1,y-ty/d*.1,.2),m(x,y,.6),m(x+tx/d*.1,y+ty/d*.1,.1)],speed=5000,opaque=.22*(1-r/.5))
    G.stroke(PEN,'#fffdf4',R*.052,[m(-.67+J(.006),-.47,.05),m(-.61,-.565+J(.006),.5),m(-.52,-.655,.62),m(-.42,-.72+J(.006),.45),m(-.34,-.76,.04)])
    G.stroke(PEN,'#fffdf4',R*.03,[m(-.715,-.385,.45),m(-.728,-.35,.5),m(-.735,-.325,.2)])
    INK='#1d1a2b'
    for off,w in ((0,.017),(.012,.0065)):
        P=[];a0=-2.3+J(.25)
        for i in range(34):
            a=a0+i*.196;X,Y=math.cos(a),math.sin(a);wob=1-.006+off+J(.0045)
            P.append(m(wob*X,wob*Y,(.32+.5*max(0,X*.55+Y*.75)) if 0<i<33 else .05))
        I.stroke(PEN,INK,R*w,P,speed=2000)
    for i in range(44):
        a=.06+i*.034+J(.006);L=.08+.16*math.sin(math.pi*i/44)+J(.025);x,y=math.cos(a),math.sin(a)
        I.stroke(PEN,'#231c3a',R*.0055,[m(x*.985,y*.985,.6),m(x*(.985-L*.5)-y*.03,y*(.985-L*.5)+x*.03,.42),m(x*(.985-L)-y*.085,y*(.985-L)+x*.085,.05)])
    for n,l in (('M',M),('G',G),('I',I)): Image.fromarray(rgba(l,S,S)).save(f'{n}{v}.png')
if __name__=='__main__':
    sheet('de',[-1,-.335,.335,1],['#2d2b36','#d21f28','#f7bf1e'],False)
    sheet('it',[-1.02,-.35,.35,1.02],['#15954e','#f6f1e6','#d8262f'],True)
    for v in range(3): shade(v)
