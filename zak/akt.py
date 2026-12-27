# akt.py — общий набор для этажей 4–10: ходы, прыжки, взгляды и лица списками. Сцена = фон + камера + G (места) + act(...) + fac(...)
import et3 as E3
from et3 import *
def act(G,mv={},jp=(),yw={},shk=(),ro_={},look_on=1,X_=None):
    # mv {кто:[(когда,сколько,x,y,прыжков,высота)]}; jp [(кто|'все',когда,сила)]; yw {кто:[(t,поворот|None)]}; shk [(кто|'все',от,до)] дрожь; ro_ {кто:[(t,наклон)]}
    def M(n,t):
        x,y=G[n][:2];h=G[n][2] if len(G[n])>2 else 0.;k=ALL.index(n);ro,s=idle(n,t);v=0.;L_=X_ or {q:w[0] for q,w in G.items()};c=cur(t)
        for m_ in mv.get(n,()):
            t0,d,x1,y1,hp,hh=m_[:6];h1=m_[6] if len(m_)>6 else 0.;a=ease((t-t0)/d)
            if a>0: dx=x1-x;x+=dx*a;y+=(y1-y)*a;h+=(h1-h)*a+hh*abs(math.sin(a*math.pi*hp))*(0<a<1);ro+=.10*max(-1,min(1,dx))*math.sin(math.pi*a);v=.5*max(-1,min(1,dx))*math.sin(math.pi*a)
        Lx=dict(L_)
        if c and WHO[c] in G and WHO[c]!=n and mv.get(WHO[c]): Lx[WHO[c]]=M.pos(WHO[c],t)
        yy=look(n,t,Lx) if look_on else 0.
        if n in yw:
            K=yw[n];j=[q for q in K if q[0]<=t]
            if j: a=ease((t-j[-1][0])/.3);p=j[-2][1] if len(j)>1 else None;b=j[-1][1];yy=(yy if p is None else p)*(1-a)+(yy if b is None else b)*a
        yy=max(-.8,min(.8,yy+v))
        for q,a,p in jp:
            if q==n or q=='все': a+=.05*(k%4)*(q=='все');h+=jmp(t,a,p);s+=sqj(t,a,p)
        for q,a,b in shk:
            if (q==n or q=='все') and a<t<b: ro+=.012*math.sin(t*50+k)
        if n in ro_: ro+=key(t,*ro_[n])
        return x,y,h,s,ro,yy
    def pos(n,t):
        x=G[n][0]
        for m_ in mv.get(n,()): x+=(m_[2]-x)*ease((t-m_[0])/m_[1])
        return x
    M.pos=pos;return M
FR=lambda n:(SCARE,WIDE,ARC)[ALL.index(n)%3]                        # испуг, у каждого свой
def fac(D={},all_=()):                                              # D {кто:[(t,переход,лицо)]}; all_ [(t,переход,лицо|'!')] — для всех, у кого своё не позже
    def Fc(n,t):
        L=[(0,0,BASE[n])]+[(a,b,FR(n) if g=='!' else g or BASE[n]) for a,b,g in all_]+[(a,b,FR(n) if g=='!' else g or BASE[n]) for a,b,g in D.get(n,())]
        L=[L[0]]+sorted(L[1:],key=lambda q:q[0]);return fseq(t,*[(a,max(b,.01),g) for a,b,g in L])
    return Fc
def ppl(bg,C,t,i,M,Fc,key_,T0,T,names=None,dk=0.,cap=.6,vis={},rk=1.,shade=.55,front=None,gz=lambda x,y:0.):   # все по дальности; front(bg,y,y2) — вставки между рядами
    for n in sorted(names,key=lambda q:-M(q,t)[1]):
        a,b=vis.get(n,(-1,999))
        if a<=t<b: bg=bodm(bg,C,n,t,i,M,Fc,key_,T0,T,dk(n) if callable(dk) else dk,cap=cap,rk=rk,shade=shade,gz=gz)
    return bg
def pic_(f,a=1.):                                                   # картинка из tex/ как предмет
    k='tx/'+f
    if k not in F._I:
        q=cv2.imread(Z+'tex/'+f+'.png',-1);q=q if q.ndim==3 and q.shape[2]==4 else np.dstack([q[...,:3],np.full(q.shape[:2],255,np.uint8)]);r=q[...,:3][...,::-1].astype(np.float32)/255;l=q[...,3:].astype(np.float32)/255;F._I[k]=np.dstack([r*l,l])
    return F._I[k]
def eyes(bg,C,x,y,h,t,m_=1.,op=1.,e=1.,g=0.,lk=(0,0),body=1.,al=1.):   # Тень в точке места
    X,Y,m=C.P(x,y,h);s,c=surf();shadow(c,X,Y,m*m_,t,op*0 if not op else op-1.,e,g,lk,body=body);return lay(bg,s,al)
def panicked(L,t0): return [(n,t0+.04*k,1.6) for k,n in enumerate(L)]
# ---------- общий снимок: тот же луг; sm = {кто: лицо}, gone = кого на снимке нет
RAD=dict(LAUGH,cl=.0,U=.24,D=.17,ps=.15,mw=.36,mc=.17,bt=-.12,by=-.42,py=0,px=0)   # счастливая улыбка (теперь тёплая)
def fotogr(C,sm):
    o=E0.fB;ls,wd,dd=dict(E0.LS),dict(E0.WHO),dict(E0.DUR_);[q.clear() for q in(E0.LS,E0.WHO,E0.DUR_)];E0.LS[7]=20.2;E0.WHO[7]='nar';E0.DUR_[7]=0.;E0.fB=lambda n,t:sm[n] if n in sm else o(n,t)
    try: b=E0.group(22.40,672,C)
    finally: E0.fB=o;[(q.clear(),q.update(a)) for q,a in((E0.LS,ls),(E0.WHO,wd),(E0.DUR_,dd))]
    return grd(b)
_FT={}
def foto(sm,key_):                                                  # снимок в белой рамке как предмет
    if key_ not in _FT:
        f=FC+f'foto_{key_}.png'
        if not os.path.exists(f):
            b=fotogr(HC().view(1.13,985,620),sm)[60:1050];w=1500;b=cv2.resize(b,(w,int(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA);p=np.full((b.shape[0]+190,w+90,3),(250,247,236),np.uint8);p[45:45+b.shape[0],45:45+w]=b;g=f'{f}.{os.getpid()}.png';cv2.imwrite(g,p[...,::-1]);os.replace(g,f)
        p=cv2.imread(f)[...,::-1].astype(np.float32)/255;_FT[key_]=np.dstack([p,np.ones(p.shape[:2],np.float32)])
    return _FT[key_]
def fotopos(n):                                                     # где лицо n на лугу при виде 1:1
    X,Y,m=HC().P(*PB[n],.47);return X,Y
