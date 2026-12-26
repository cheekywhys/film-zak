from body import *
import body
def P(x,y):  # видимая спереди плоскость -> развёртка
    y=max(-.999,min(.999,y));lat=math.asin(y);c=math.cos(lat);lon=math.asin(max(-1,min(1,x/max(c,.05)))) if abs(x)<c else math.copysign(math.pi/2,x);return SW/2+lon*K,SH/2+lat*K
def inside(p,x,y):
    r=False
    for (a,b),(c,d) in zip(p,p[1:]+p[:1]):
        if (b<=y)!=(d<=y) and x<a+(y-b)/(d-b)*(c-a): r=not r
    return r
def fillp(L,p,col,w=.018,n=120,ang=0):
    """полигон: плотная заливка, потом живые мазки, потом чёткий край"""
    ys=[b for a,b in p];y=min(ys)+w*.6
    while y<max(ys)-w*.3:
        xs=sorted(a+(y-b)/(d-b)*(c-a) for (a,b),(c,d) in zip(p,p[1:]+p[:1]) if (b<=y)!=(d<=y))
        for u,v in zip(xs[::2],xs[1::2]):
            if v-u>w*1.3:
                m=max(3,int((v-u)/.06));L.stroke(LIN,col,K*w,[(*P(u+w*.7+(v-u-w*1.4)*i/m,y),.6) for i in range(m+1)],speed=9000)
        y+=w*.9
    c=un(col);x0,x1=min(a for a,b in p),max(a for a,b in p);y0,y1=min(ys),max(ys)
    for i in range(n):
        x,y=x0+(x1-x0)*rnd.random(),y0+(y1-y0)*rnd.random();l=.06+.10*rnd.random();a=ang+J(.25);q=[(x+l*k*math.cos(a),y+l*k*math.sin(a)) for k in(-1,-.3,.4,1)]
        if not all(inside(p,*u) for u in q): continue
        e=c*(1+J(.10))+np.array([J(9),J(7),J(9)])
        if rnd.random()<.25: e=e*.85+un('#ffd9a0' if rnd.random()<.6 else '#7a86c8')*.15
        L.stroke(RIG if i%3 else OIL,hx(e),(4.5 if i%3 else 3.6),[(*P(*u),pr) for u,pr in zip(q,(.35,.7,.7,.25))],speed=6000,opaque=.75)
    pts=p+[p[0]];o=[]
    for (a,b),(c_,d) in zip(pts,pts[1:]):
        m=max(1,int(math.hypot(c_-a,d-b)/.05));o+=[(a+(c_-a)*i/m,b+(d-b)*i/m) for i in range(m)]
    for i in range(0,len(o),24): L.stroke(LIN,col,K*.007,[(*P(*u),.6) for u in (o+o[:1])[i:i+26]],speed=9000)
def circ(x,y,r,n=44,ry=None): return [(x+r*math.cos(i*6.28318/n),y+(ry or r)*math.sin(i*6.28318/n)) for i in range(n)]
def star(x,y,r,n=5,k=.40,a0=-math.pi/2): return [(x+(r if i%2==0 else r*k)*math.cos(a0+i*math.pi/n),y+(r if i%2==0 else r*k)*math.sin(a0+i*math.pi/n)) for i in range(2*n)]
def merge(name,L):
    a=np.array(Image.open(name+'.png')).astype(float);b=rgba(L,SW,SH).astype(float);al=b[...,3:]/255;a[...,:3]=a[...,:3]*(1-al)+b[...,:3]*al;Image.fromarray((a+.5).clip(0,255).astype('uint8')).save(name+'.png')
def lon_rect(L,la0,la1,x0,x1,col,n=60):   # прямоугольник в развёртке (для кантона, заходит за край)
    y=la0*K+SH/2+6
    c=un(col)
    while y<SH/2+la1*K-3: L.stroke(LIN,col,8,[(SW/2+x0*K+8+(x1-x0)*K*i/12*.985,y,.6) for i in range(13)],speed=9000);y+=10
    for yy in(la0*K+SH/2+4,la1*K+SH/2-4): L.stroke(LIN,col,4,[(SW/2+x0*K+4+((x1-x0)*K-8)*i/12,yy,.6) for i in range(13)],speed=9000)
    for i in range(n*3):
        x=SW/2+(x0+.03+(x1-x0-.06)*rnd.random())*K;y=SH/2+(la0+.03+(la1-la0-.06)*rnd.random())*K;l=20+30*rnd.random();e=c*(1+J(.12))+np.array([J(8),J(8),J(12)])
        q=[(max(SW/2+x0*K+6,min(SW/2+x1*K-6,x+l*k)),y+J(1.5),p) for k,p in((-1,.35),(-.3,.7),(.4,.7),(1,.3))];L.stroke(RIG if i%3 else OIL,hx(e),6,q,speed=6000,opaque=.75)
A=math.asin
# Бразилия
sheet('br',[-1,-.2,.2,1],['#109648']*3,False);L=Layer();fillp(L,[(-.84,0),(0,-.60),(.84,0),(0,.60)],'#ffd21a',n=260,ang=-.2);fillp(L,circ(0,0,.35),'#1c3f94',n=110)
arc=[(-.35+.70*i/14,.02-.16*math.sin(math.pi*i/14*.55+.25)+.12*(i/14)) for i in range(15)];band=[(x,y-.035) for x,y in arc if x*x+(y-.035)**2<.352**2]+[(x,y+.035) for x,y in arc[::-1] if x*x+(y+.035)**2<.352**2];fillp(L,band,'#f8f6ee',w=.012,n=20)
for x,y,r in((-.2,.12,.022),(-.1,.2,.026),(.02,.15,.02),(.08,.26,.026),(.16,.17,.022),(-.02,.29,.02),(.2,.08,.016),(-.24,.03,.016),(.1,-.2,.024),(-.13,.09,.015)): L.stroke(LIN,'#fffdf4',K*r*.55,[(*P(x,y),.6),(*P(x+.004,y+.002),.6)]);
merge('br',L)
# Бангладеш
sheet('bd',[-1,-.2,.2,1],['#0b6e4f']*3,False);L=Layer();fillp(L,circ(-.02,-.01,.52),'#e8263a',n=230);merge('bd',L)
# Корея
sheet('kr',[-1,-.2,.2,1],['#f8f4ea']*3,False);L=Layer();R0=.42;a0=math.radians(33)
rot=lambda p,a=a0,cx=0,cy=0:[(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)) for x,y in p]
red=[(R0*math.cos(t),R0*math.sin(t)) for t in [math.pi+math.pi*i/24 for i in range(25)]]+[(R0/2+R0/2*math.cos(t),R0/2*math.sin(t)) for t in [-math.pi*i/14 for i in range(1,15)]][:0]
lo=[(R0/2+R0/2*math.cos(math.pi*i/14),-R0/2*math.sin(math.pi*i/14)) for i in range(15)];lf=[(-R0/2+R0/2*math.cos(math.pi*i/14),R0/2*math.sin(math.pi*i/14)) for i in range(15)]
top=[(R0*math.cos(math.pi+math.pi*i/24),R0*math.sin(math.pi+math.pi*i/24)) for i in range(25)]
fillp(L,circ(0,0,R0),'#1450a0',n=160,ang=.5);fillp(L,rot(top+lo[1:]+lf[1:-1]),'#d8283c',n=170,ang=.5)
def tri(cx,cy,a,br):
    for j,b in enumerate(br):
        o=(j-1)*.085
        for u,v in(((-.16,.16),) if b else ((-.16,-.02),(.02,.16))): fillp(L,rot([(u,o-.026),(v,o-.026),(v,o+.026),(u,o+.026)],a,cx,cy),'#1b1b22',w=.012,n=6)
h=math.radians(90-34);tri(-.60,-.47,-h,(1,1,1));tri(.60,.47,-h,(0,0,0));tri(.60,-.47,h,(0,1,0));tri(-.60,.47,h,(1,0,1));merge('kr',L)
# Малайзия: 14 полос, синий кантон, полумесяц и звезда
sheet('my',[-1+2*i/14 for i in range(15)],['#d3202c' if i%2==0 else '#f7f3e8' for i in range(14)],False)
L=Layer();lon_rect(L,-1.5,.142,-2.25,.10,'#15307c',150);cr=[(-.50+.27*math.cos(t),-.37+.27*math.sin(t)) for t in [math.radians(48+264*i/30) for i in range(31)]]+[(-.435+.215*math.cos(t),-.37+.215*math.sin(t)) for t in [math.radians(300-240*i/24) for i in range(25)]];fillp(L,cr,'#ffcf1f',w=.014,n=60);fillp(L,star(-.27,-.37,.165,14,.55),'#ffcf1f',w=.013,n=30);merge('my',L)
# США
sheet('us',[-1+2*i/13 for i in range(14)],['#bf2136' if i%2==0 else '#f7f3e8' for i in range(13)],False)
L=Layer();lon_rect(L,-1.5,A(1/13),-2.25,.10,'#243a73',150)
for r in range(6):
    for c_ in range(5): fillp(L,star(-.80+c_*.20+(r%2)*.10,-.80+r*.15,.052),'#fbf8ee',w=.010,n=0) if (-.80+c_*.20+(r%2)*.10)<.03 and (-.80+c_*.20+(r%2)*.10)**2+(-.80+r*.15)**2<.93 else None
merge('us',L)
