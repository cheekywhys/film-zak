# flags2.py — флаги RU GB EG IN AU NZ FR CA маслом (развёртка). python3.12 flags2.py [коды]
import sys
exec(open('flags.py').read().split('\nA=math.asin')[0])
from shapely.geometry import Polygon,box,Point
from shapely.affinity import rotate,translate
W_=sys.argv[1:]; need=lambda n:not W_ or n in W_
DISC=Point(0,0).buffer(.995,64)
def geo(L,g,col,w=.014,n=60,ang=0):
    for q in getattr(g,'geoms',[g]):
        if q.area<4e-4 or q.geom_type!='Polygon': continue
        fillp(L,list(q.exterior.coords)[:-1],col,w=w,n=int(n*min(1,q.area*4)+3),ang=ang)
def mirror(n,ends=(-1,1)):                                                    # сзади — зеркало переда, чтобы при повороте не было пустого места
    a=np.array(Image.open(n+'.png'));q=int(math.pi/2*K);c=SW//2
    d1=int(1.17*K)
    for s in ends:
        for d in range(d1,q+1): a[:,c+s*d]=a[:,c+s*d1]
    for s in(-1,1):
        for d in range(q,c):
            x=c+s*d;x0=c+s*(2*q-d)
            if 0<=x<SW: a[:,x]=a[:,x0]
    Image.fromarray(a).save(n+'.png')
def uj(L,x0,y0,x1,y1,clip,w=.013,n=60):                            # британский флаг в прямоугольнике
    cx,cy=(x0+x1)/2,(y0+y1)/2;hw,hh=(x1-x0)/2,(y1-y0)/2;B=box(x0,y0,x1,y1).intersection(clip);u=hh
    def dg(sx,wd,off=0.,half=None):
        d=np.array([hw*sx,hh]);l=np.hypot(*d);d/=l;m=np.array([-d[1],d[0]]);a,b=(-l,l) if half is None else ((0,l) if half>0 else (-l,0));P_=[np.array([cx,cy])+d*t+m*(off+s*wd/2) for t,s in((a,-1),(b,-1),(b,1),(a,1))];return Polygon(P_).intersection(B)
    for s in(-1,1): geo(L,dg(s,u*.40),'#f8f3e6',w,n)
    for s in(-1,1):
        for h in(-1,1): geo(L,dg(s,u*.135,u*.075*(h*s if s>0 else -h*s)*1,h),'#cf2338',w*.8,n//2)
    geo(L,box(cx-u*.34,y0,cx+u*.34,y1).intersection(B),'#f8f3e6',w,n);geo(L,box(x0,cy-u*.34,x1,cy+u*.34).intersection(B),'#f8f3e6',w,n)
    geo(L,box(cx-u*.20,y0,cx+u*.20,y1).intersection(B),'#cf2338',w,n,1.5);geo(L,box(x0,cy-u*.20,x1,cy+u*.20).intersection(B),'#cf2338',w,n)
if need('ru'): sheet('ru',[-1,-.335,.335,1],['#f8f4ea','#1f49b0','#d6242f'],False)
if need('gb'): sheet('gb',[-1,-.2,.2,1],['#1f3a93']*3,False);L=Layer();uj(L,-1.0,-.86,1.0,.86,DISC,.016,200);[geo(L,box(-.292,a,.292,b).intersection(DISC),'#f8f3e6',.016,60,1.5) for a,b in((-1,-.60),(.60,1))];geo(L,box(-.172,-1,.172,1).intersection(DISC),'#cf2338',.016,150,1.5);merge('gb',L);mirror('gb')
if need('eg'):
    sheet('eg',[-1,-.335,.335,1],['#d6242f','#f8f4ea','#2b2933'],False);L=Layer();g='#e0a21c'
    wing=[(.04,-.20),(.13,-.25),(.22,-.22),(.235,.10),(.19,.05),(.18,.13),(.14,.08),(.125,.16),(.09,.10),(.06,.14)]
    fillp(L,[(-.06,-.22),(0,-.29),(.05,-.27),(.09,-.25),(.05,-.235),(.06,-.18),(.07,.12),(.05,.22),(-.05,.22),(-.07,.12)],g,w=.012,n=30)
    for s in(-1,1): fillp(L,[(s*x,y) for x,y in wing],g,w=.012,n=26,ang=1.4)
    fillp(L,[(-.13,.23),(.13,.23),(.11,.30),(-.11,.30)],g,w=.012,n=10);fillp(L,[(-.05,-.12),(.05,-.12),(.045,.05),(0,.11),(-.045,.05)],'#f8f4ea',w=.01,n=4)
    fillp(L,[(-.05,-.12),(-.017,-.12),(-.017,.09),(-.045,.05)],'#d6242f',w=.008,n=2);fillp(L,[(.017,-.12),(.05,-.12),(.045,.05),(.017,.09)],'#2b2933',w=.008,n=2);merge('eg',L)
if need('in'):
    sheet('in',[-1,-.335,.335,1],['#ff8f1f','#f8f4ea','#149a3f'],False);L=Layer();n_='#1b2f93';R0=.27
    rg=lambda r,a=0,n=60:[(r*math.cos(a+i*6.2832/n),r*math.sin(a+i*6.2832/n)) for i in range(n)]
    for r in(.262,.245): L.stroke(LIN,n_,6,[(*P(x,y),.7) for x,y in rg(r)+rg(r)[:1]],speed=9000)
    for i in range(24): a=i*math.pi/12;L.stroke(LIN,n_,3.6,[(*P(r*math.cos(a),r*math.sin(a)),.7) for r in(.04,.14,.24)],speed=9000)
    fillp(L,circ(0,0,.05),n_,w=.012,n=3);merge('in',L)
if need('au') or need('nz'):
    for c in('au','nz'):
        if not need(c): continue
        sheet(c,[-1,-.2,.2,1],['#1c3a9a']*3,False);L=Layer();P0=P;P=lambda x,y:(SW/2+x*K,SH/2+y*K);uj(L,-1.42,-.98,.0,-.02,box(-9,-9,9,9),.016,150);P=P0
        if c=='au':
            fillp(L,star(-.47,.44,.20,7,.46),'#fbf8ee',w=.012,n=16)
            for x,y,r in((.42,-.66,.10),(.27,-.16,.105),(.74,-.24,.105),(.50,.50,.115)): fillp(L,star(x,y,r,7,.46),'#fbf8ee',w=.010,n=6)
            fillp(L,star(.62,.10,.065),'#fbf8ee',w=.009,n=0)
        else:
            for x,y,r in((.42,-.62,.115),(.24,-.12,.115),(.75,-.20,.105),(.50,.50,.135)): fillp(L,star(x,y,r*1.42,5,.44),'#fbf8ee',w=.010,n=5);fillp(L,star(x,y,r,5,.42),'#d6242f',w=.009,n=5)
        merge(c,L)
if need('fr'): sheet('fr',[-1.02,-.335,.335,1.02],['#1f49b0','#f8f4ea','#d6242f'],True)
if need('ca'):
    sheet('ca',[-1.02,-.52,.52,1.02],['#d6242f','#f8f4ea','#d6242f'],True);L=Layer()
    h=[(0,-1),(.10,-.76),(.17,-.70),(.36,-.80),(.27,-.33),(.34,-.30),(.56,-.52),(.62,-.38),(.67,-.36),(.92,-.40),(.83,-.14),(.86,-.06),(.98,.0),(.55,.33),(.60,.52),(.05,.44),(.06,.95)]
    m=[(x*.40,y*.42+.02) for x,y in h]+[(-x*.40,y*.42+.02) for x,y in h[::-1][:-1]];fillp(L,m,'#d6242f',w=.012,n=110,ang=.6);merge('ca',L)
