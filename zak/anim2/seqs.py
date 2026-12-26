def lerp(a,b,u): return a+(b-a)*u
def seq(base,ev,q):
    """события (доля, длительность в долях, {что меняется}, 'o' — с перелётом)"""
    st=dict(base)
    for e in ev:
        if q<=e[0]: continue
        u=min(1,(q-e[0])/max(1e-6,e[1]))
        u=1+2.7*(u-1)**3+1.7*(u-1)**2 if len(e)>3 else u*u*(3-2*u)
        for k,v in e[2].items():
            if v is None or st[k] is None: st[k]=v
            else: st[k]=lerp(st[k],v,u)
    return st
F0=dict(U=.10,D=.205,tilt=.30,px=0,py=.2,ps=.118,by=-.225,basym=1,bt=.10,ba=.02,bw=.10,lid=1,mx=.02,my=.36,mw=.22,mc=-.08,cu=0,cl=0,e=.7,mt=-.01,te=0,to=0,bl=.8,es=1,ey=0,tw=0,vn=0,spk=0,pt=None,gr=0,bub=0)
B0=dict(x=0,h=0,sy=1,wx=1,sk=0,yaw=0,pitch=.04,roll=0,tr=0,red=0,sc=1,fl=1500)
