# et2.py — ЭТАЖ 2, очередь (85,5 с). python3.12 et2.py s лист.jpg t… | r от до [шаг сдвиг] → f2/
from et1 import *
import et1 as E1
_LS2={45:1.95,46:5.4,47:12.0,48:14.1,49:18.8,50:22.2,51:25.5,52:34.2,53:35.4,54:37.2,55:41.3,56:43.4,57:46.9,58:49.0,59:54.7,60:57.4,61:61.5,62:71.0,63:75.0,64:78.2,65:81.9}
rep(_LS2)
TEND2=85.5;C1,C2_,C3,C4,C5=15.95,18.45,39.05,41.1,81.0               # часы, снова улица, кольцо сверху, улица, снимок
class CamY(Cam):                                                    # камера с небольшим поворотом вбок
    def __init__(s,loc,tgt,f): super().__init__(loc,(loc[0],loc[1]+math.hypot(tgt[0]-loc[0],tgt[1]-loc[1]),tgt[2]),f);s.th=math.atan2(tgt[0]-loc[0],tgt[1]-loc[1])
    def P(s,x,y,z): a,b=x-s.l[0],y-s.l[1];c_,s_=math.cos(s.th),math.sin(s.th);return super().P(s.l[0]+a*c_-b*s_,s.l[1]+b*c_+a*s_,z)
STR=lambda:CamY((.55,-4.9,1.62),(-.25,12,1.95),1226.7);KRG=lambda:CamY((0,1.5,11.6),(0,17.,0),1600.)
AN.update(ch=(450,856,300.),zo=(450,856,300.))
def hudx(bg,t,dead):                                                # dead = {страна: когда погасла}
    bg=hud(bg,99)
    for n,out in dead.items():
        a=t-out
        if a>0 and (a>.45 or math.sin(a*70)>0):
            X,Y=74+ALL.index(n)*78,66;s,c=surf();c.set_source_rgba(.03,.03,.05,.86);c.arc(X,Y,34,0,7);c.fill();c.rectangle(X-10,Y-47,20,16);c.fill();c.set_source_rgba(.8,.8,.85,.75);c.set_line_width(3);c.move_to(X-12,Y-14);c.line_to(X-2,Y-2);c.line_to(X-9,Y+6);c.line_to(X+6,Y+18);c.stroke();bg=lay(bg,s)
    return bg
def sloy(bg,C,f,dark=0.):                                           # слой во весь кадр (верёвки, будка) той же камеры
    im=spr(f);k=1920/im.shape[1]*C.z;a,b=C.T(0,0);return paste(bg,im,np.array([[k,0,a],[0,k,b]]),dark=dark)
def rain(bg,t,k=1.,gy=560):
    s,c=surf();c.set_line_cap(1);rn=random.Random(7)
    for i in range(int(170*k)):
        x,sp,ph,l=rn.random(),1.5+rn.random(),rn.random(),40+70*rn.random();u=(t*sp+ph)%1.;X=(x*2300-150+(int(t*sp+ph)*377)%500)%2100-90;Y=-120+u*1320;c.set_line_width(1.3+1.2*rn.random());c.set_source_rgba(.84,.91,1,.34+.20*rn.random());c.move_to(X,Y);c.line_to(X-l*.10,Y+l);c.stroke()
    for i in range(int(46*k)):                                      # круги на мостовой
        p=t*1.7+rn.random();u=p%1;q=random.Random(int(p)*97+i);Y=gy+(1080-gy)*q.random()**.8;X=q.random()*1920;r=(6+26*u)*(.3+(Y-gy)/(1080-gy));c.save();c.translate(X,Y);c.scale(1,.34);c.arc(0,0,r,0,7);c.restore();c.set_line_width(1.6);c.set_source_rgba(.85,.92,1,.34*(1-u));c.stroke()
    return lay(bg,s)
QP=[(-2.55+(0 if t<.35 else 4.6*math.sin(min(1.57,(t-.35)*2.4))),2.9+t*29) for t in [i/20 for i in range(21)]];KV=(0,1,4,2,3,0,1,2)
def queue(bg,C,t,dk):                                               # незнакомцы переминаются волной от головы к хвосту
    for i in range(20,-1,-1):
        x,y=QP[i];u=(t*.45-(20-i)*.05)%1.9;h=.10*math.sin(math.pi*cl(u/.16)) if u<.16 else 0;ro=.035*math.sin(t*1.3+i*2.1)+.05*math.sin(t*2.3+i)*(.5+.5*math.sin(t*.3+i))
        X,Y,m=C.P(x,y,0)
        if X<-200 or X>2120: continue
        s,c=surf();c.translate(X,Y-.02*m);c.scale(1,.2);g=cairo.RadialGradient(0,0,m*.1,0,0,m*.62);g.add_color_stop_rgba(0,0,0,0,.6);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*.62,0,7);c.fill();bg=lay(bg,s);bg=prop(bg,'chel%d'%KV[i%8],X,Y-h*m,m,1.,ro,min(.8,dk+.012*i))
    return bg
# ---------- кто где
Q1={'gb':(-2.35,.95),'us':(-.94,.15),'br':(.10,-.30),'jp':(.95,1.35),'de':(1.60,.25),'eg':(2.71,1.60),'au':(2.75,-.20),'it':(3.90,.25),'in':(-3.05,-.25)}
Q2={'us':(4.55,3.35),'br':(2.75,1.75),'de':(3.75,3.55),'it':(3.80,1.95),'in':(4.75,2.05),'eg':(2.95,3.45),'jp':(5.55,2.75),'au':(5.75,1.85)}
GO,BIN=47.45,79.35;ALL2=[n for n in ALL if n!='ru']
def mq(n,t):
    x,y=Q1[n];k=ALL.index(n);ro,s=idle(n,t);h=0.;P_=Q1 if t<GO+.6 else dict(Q2,gb=Q1['gb']);yw=look(n,t,{q:v[0] for q,v in P_.items()})
    u=ease((t-2.0-.13*(k%6))/1.15);x+=(9.+.5*(k%3))*(1-u);y+=.6*(1-u);h+=.32*abs(math.sin(u*math.pi*3))*(0<u<1);yw-=.4*(1-u)    # вбежали справа
    if n=='gb':
        if t<13.3: x+=1.45*(1-ease((t-11.35)/.5));y-=1.2*(1-ease((t-11.35)/.5));h+=.55*math.sin(math.pi*cl((t-11.35)/.5));yw=key(t,(5.2,-.1),(5.5,.0),(9.2,0),(9.6,-.55),(11.3,-.5),(11.9,.1),(13,.3)) if t>5 else yw
        if 22<t<25.3: ro+=.09*math.sin(t*3.2)
        if t>48.9: yw=-.30*ease((t-48.9)/.3) if t<61.2 else key(t,(61.2,-.30),(62.6,.45),(70.6,.5));ro+=.012*math.sin(t*50)*ease((t-54.5)/.5)*(1-ease((t-63)/.6))
        for q in(49.2,51.9): h+=jmp(t,q,1.6);s+=sqj(t,q,1.6)
        if t>68.4: a=ease((t-68.5)/.6);x-=.95*a;y-=.55*a;h+=.28*abs(math.sin(a*math.pi*2))*(0<a<1);ro+=.20*math.sin(math.pi*cl((t-69.2)/1.3))*-1
    else:
        if n=='us': a=ease((t-11.05)/.45);x-=1.45*(1-a);y+=.75*(1-a);h+=.35*math.sin(math.pi*cl((t-11.05)/.45))+jmp(t,12.0,1.5);s+=sqj(t,12.,1.5)
        if n=='br': x+=.42*(1-ease((t-11.2)/.5))
        if n=='de':
            g=ease((t-25.2)/.35)*(t<29.2);h+=jmp(t,25.4,1.3)+jmp(t,27.3,1.3);s+=sqj(t,25.4,1.3)+sqj(t,27.3,1.3)
            if 29.2<t<32.7: a=(t-29.2)/3.2;x+=(-.75-x)*cl(a*4);y+=30*a**1.35;h+=.30*abs(math.sin(a*math.pi*9));yw=-.2;x+=2.9*ease((a-.45)/.5)
            if t>=32.7: a=ease((t-33.55)/.6);x+=4.2*(1-a);y-=.35*(1-a);h+=.3*abs(math.sin(a*math.pi*2))*(0<a<1);yw=-.45*(1-a)+yw*a
        if 34.35<t<36: q=34.45+.04*(k%4);h+=jmp(t,q,2.0)*(n!='de');s+=sqj(t,q,2.)*(n!='de')
        if 45.7<t<46.6: q=45.85+.04*(k%4);h+=jmp(t,q,1.3);s+=sqj(t,q,1.3)
        if n=='us': h+=jmp(t,46.95,1.6);s+=sqj(t,46.95,1.6)
        if t>GO:
            a=ease((t-GO-.09*(k%4))/1.25);x1,y1=Q2[n];x+=(x1-x)*a;y+=(y1-y)*a;h+=.32*abs(math.sin(a*math.pi*4))*(0<a<1);yw=yw*(1-a)+(-.45+.1*math.sin(t+k))*a if a<1 or t<72 else yw;ro+=.010*math.sin(t*46+PH[n]*5)*a
        if n=='br': h+=jmp(t,54.75,2.1)+jmp(t,55.8,2.1);s+=sqj(t,54.75,2.1)+sqj(t,55.8,2.1)
        if n=='it': h+=jmp(t,71.05,2.4);s+=sqj(t,71.05,2.4)
        if n=='us' and t>77.6: a=ease((t-77.65)/.4);x+=(3.72-x)*a;y+=(.95-y)*a;h+=.4*math.sin(math.pi*cl((t-77.65)/.4))
        if n=='us' and t>78: h+=jmp(t,78.25,1.9);s+=sqj(t,78.25,1.9)
        if t>BIN: i=('us','de','in','eg','au','it','br','jp').index(n);a=cl((t-BIN-.05*i)/.40);x+=(5.35+.17*(-1)**i-x)*a;y+=(4.2-y)*a;h+=(.52*(i//2))*a+.7*math.sin(math.pi*a);s+=.22*a;ro+=a*(.5*(-1)**i*(1+.2*math.sin(t*30+i)))
    return x,y,h,s,ro,yw
def fq(n,t):
    k=ALL.index(n);g=fseq(t,(0,0,(WORRY,SURP)[k%2]),(5.0+.1*k,.3,BASE[n]))
    if n=='gb': g=fseq(t,(0,0,WORRY),(5.2,.2,dict(SURP,py=-.6)),(7.6,.2,dict(CALM,mc=.05,mw=.2,py=.6)),(9.0,.25,dict(SURP,U=.28,D=.25,ps=.13,mw=.16)),(10.6,.3,dict(CALM,U=.25,D=.23,ps=.155,bt=-.12,mc=.12,mw=.26)),(14.0,.15,dict(SURP,bt=.10,mc=-.07,mw=.18)),(15.7,.2,SMILE),(21.9,.3,dict(CALM,U=.10,D=-.02,mc=.13,mw=.28,by=-.36)),(25.0,.3,dict(SMILE,mc=.09)),(34.4,.1,SURP),(36,.4,SMILE),(45.8,.1,SURP),(48.9,.2,dict(WORRY,U=.26,mc=-.12,bt=-.22)),(54.4,.2,dict(WORRY,U=.27,ps=.07,mc=-.10)),(57.2,.3,dict(FLAT,bt=-.04,by=-.38,mc=-.06,mw=.2,U=.12)),(61.3,.3,dict(CALM,mc=.0)),(63.0,.25,dict(SURP,U=.26,D=.24,ps=.10)),(65.2,.5,dict(CALM,U=.17,ps=.14,mc=.12,mw=.27)),(68.2,.3,dict(LAUGH,cl=.10,mw=.28,mc=.12)))
    if n!='gb':
        if 18.4<t<25.2: g=dict(FLAT,U=.10,lid=1.,mc=-.07,bt=-.10) if n not in('jp','eg') else dict(FLAT,lid=.8,mc=-.02)
        if n=='us': g=fseq(t,(0,0,g),(11.9,.2,dict(FLAT,bt=-.12,by=-.42,mc=-.03,U=.23))) if t<15.9 else g
        if n=='de': g=fseq(t,(0,0,g),(25.2,.2,dict(FLAT,bt=.13,by=-.27,mc=.03)),(33.4,.1,dict(FLAT,bt=.05,mc=-.02)),(34.2,.15,dict(SURP,mw=.14)),(36.9,.3,dict(WORRY,U=.27,D=.25,ps=.06)))
        elif 25.2<t<34.4: g=mix(g,dict(CALM,mc=-.02),.7)
        if 34.4<t<36.6 and n!='de': g=mix(g,(SCARE,WIDE,ARC)[k%3],ease((t-34.42)/.1)*(1-ease((t-35.3)/.5)*(n!='us')))
        if 36.6<t<45.7 and n!='de': g=dict(WORRY,mc=-.04,U=.21)
        if n=='au' and 41<t<43.2: g=dict(GRIN,cl=.12,mw=.28,te=.06)
        if n=='eg' and 43.2<t<45.7: g=dict(FLAT,lid=.7,mc=-.04)
        if t>45.8: g=mix(g,dict(WORRY,U=.26,D=.23,ps=.075,mc=-.09),ease((t-45.85)/.15))
        if GO<t<GO+1.6: g=(SCARE,WIDE,ARC)[k%3]
        if n=='it' and 70.7<t<72.8: g=dict(SURP,bt=.16,by=-.34,U=.27,D=.25,ps=.07,mc=-.08)
        if t>78.6: g=(SCARE,WIDE,ARC)[k%3]
    return g
def bod(bg,C,n,t,i,dk=0.,up=0.):
    x,y,h,s,ro,yw=mq(n,t);X,Y,m=C.P(x,y,0);r=RB[n];f=lambda v,n=n,r=r:(lambda w:(w[0]/r,w[2]/r,w[4],w[5]))(mq(n,v));S=st('Q',n,f,81.2,cap=.6)(t);g=fq(n,t);px=g.get('px',0) or cl(yw*1.1,-.8,.8)
    if up: S=dict(S);S['up']=S['up']+up;S['ur']=S['ur']+up*.35
    if n=='gb' and t>C2_: z=ease((t-C2_)/.01);bg=prop(bg,'zont',X+.02*m,Y-h*m,m,1.02,ro*.6+.03*math.sin(t*1.7),dk) if t<68.2 else bg
    return ball(bg,n,dict(g,yaw=yw,px=px),i,X,Y,r*m,(h+bob(n,t)*.4)*m,s+bob(n,t)*.3,ro,S,dark=dk)
D1,D2,D3=45.6,46.35,73.0
def kivi2(bg,C,t,dk):                                               # птичка на крыше красного почтового ящика слева
    a=(t%8.)-6;h=.10*abs(math.sin(a*8)) if 0<a<.8 else 0;X,Y,m=C.P(5.15,4.0,2.92+h);k=m*.36/250;sd=-1 if (t//4)%2 else 1;return paste(bg,OD['kivi'],np.array([[k*sd,0,X-k*sd*172],[0,k,Y-k*250]]),dark=dk)
def ten2(bg,C,t):                                                   # Тень: нависает сзади, потом вежливо встаёт в очередь
    if t<50.6 or t>D3+.3: return bg
    a=ease((t-59.95)/1.1);f=ease((t-69.3)/.9);q=ease((t-50.6)/3.2)
    x=key(t,(50.6,2.2),(54.2,-.55),(59.9,-.62),(61.0,-.62),(69.3,-.62),(70.2,-1.95));y=key(t,(50.6,16.),(54.2,1.9),(59.9,1.7),(61.,.55),(69.3,.55),(70.2,1.0));k=.86+(.35-.86)*a;z=1.95+(.70-1.95)*a+.04*math.sin(t*2)-.16*sum(math.sin(math.pi*cl((t-q)/.7)) for q in(62.3,65.4,70.4));X,Y,m=C.P(x,y,0)
    op=.25*(1-a)*ease((t-54.3)/.3);bl=1-max(0,1-abs(t-53.2)/.08)-max(0,1-abs(t-61.6)/.09)-max(0,1-abs(t-66.9)/.09);e=ease((t-50.7)/.4)*max(0,bl)*(1-.22*a)
    if a>.5: bg=prop(bg,'zont',X+.10*m,Y-.20*m,m,1.16*ease((t-60.7)/.35),.04*math.sin(t*1.4),.12)
    s,c=surf();c.save();c.translate(X,Y);c.scale(1,.18);g=cairo.RadialGradient(0,0,m*.2,0,0,m*1.5*k);g.add_color_stop_rgba(0,0,0,0,.7);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*1.5*k,0,7);c.fill();c.restore()
    shadow(c,X,Y-z*m,m*k,t,op,e,(1-a*.42) if t>52.6 else 0,(-.7,.35) if t<62 else (-.8,.1),body=1.)
    for sg in(-1,1):                                                # лапы: сперва тянутся, потом чинно сложены
        r_=1.85*m*k;p0=(X+sg*r_*.80,Y-z*m+r_*.15);w=.5+.5*math.sin(t*3+sg);p2=(X+sg*r_*(1.05 if sg>0 else 1.15)*(1-a)+sg*r_*.20*a,Y-z*m-r_*(.55+.12*w)*(1-a)+r_*.62*a);tubec(c,[p0,((p0[0]+p2[0])/2+sg*r_*.35,(p0[1]+p2[1])/2+r_*.1*a-r_*.4*(1-a)),p2],r_*.09,r_*.07);handc(c,*p2,(-1.57-sg*.5)*(1-a)+(1.57+sg*1.2)*a,r_*.21,.15+.75*a,t)
    return lay(bg,s,ease((t-50.6)/.4)*(1-ease((t-D3)/.25)))
def scQ(t,i):
    fk=lambda q:1. if t<q else(0. if t>q+.42 else float(math.sin((t-q)*72)>.2));I='ochered.jpg' if fk(D1)>.5 else('ochered_t1.jpg' if fk(D2)>.5 else('ochered_t2.jpg' if fk(D3)>.5 else 'ochered_t3.jpg'))
    a=[sh(t,D1,5,8),sh(t,D2,7,8),sh(t,D3,12,7),sh(t,54.3,9,6)]
    z=key(t,(1.9,1.0),(3.6,1.06),(4.9,1.22),(5.3,1.75),(8.9,1.85),(9.3,1.45),(11.3,1.5),(11.7,1.30),(13.8,1.34),(14.1,1.60),(15.95,1.66),(18.45,1.10),(18.8,1.32),(21.9,1.38),(22.2,1.70),(25.1,1.82),(25.5,1.45),(29.1,1.50),(29.5,1.05),(33.4,1.12),(34.0,1.18),(34.4,1.12),(36.9,1.16),(37.3,1.6),(39.0,1.72),(41.1,1.45),(43.2,1.5),(43.5,1.5),(45.4,1.55),(45.6,1.05),(46.8,1.08),(47.3,1.04),(48.9,1.0),(49.2,1.5),(54.1,1.62),(54.7,1.0),(56.9,1.0),(57.4,1.5),(59.8,1.55),(60.9,1.5),(70.3,1.62),(70.7,1.62),(70.95,2.3),(72.6,2.35),(73.0,1.05),(74.7,1.04),(77.8,1.22),(78.1,1.6),(79.3,1.6),(79.8,2.1),(81,2.25))
    cx=key(t,(0,960),(3.7,930),(5.0,930),(5.35,900),(8.9,880),(9.3,700),(11.3,620),(11.7,640),(13.8,650),(14.1,470),(15.95,460),(18.45,960),(18.8,870),(21.9,870),(22.2,480),(25.1,450),(25.5,1205),(29.1,1205),(29.5,900),(33.4,960),(34.4,1000),(36.9,1000),(37.3,1205),(39.,1205),(41.1,1258),(43.2,1258),(43.5,1290),(45.4,1290),(45.6,960),(49.0,960),(49.2,480),(54.1,480),(54.7,960),(56.9,960),(57.4,480),(59.8,480),(60.9,560),(70.3,540),(70.7,540),(70.95,1390),(72.6,1390),(73.,960),(74.7,960),(77.8,860),(78.1,1480),(79.3,1500),(79.8,1660),(81,1665))
    cy=key(t,(0,540),(5.0,560),(5.35,800),(8.9,800),(9.3,700),(11.3,690),(11.7,680),(13.8,680),(14.1,720),(15.95,720),(18.45,580),(18.8,680),(21.9,690),(22.2,700),(25.1,690),(25.5,740),(29.1,740),(29.5,560),(33.4,580),(36.9,590),(37.3,760),(39,760),(41.1,720),(45.4,720),(45.6,560),(49,560),(49.2,680),(54.1,670),(54.7,540),(56.9,540),(57.4,660),(59.8,660),(60.9,650),(70.3,670),(70.7,670),(70.95,700),(72.6,700),(73.,560),(77.8,560),(78.1,690),(79.3,680),(79.8,600),(81,590))
    C=STR().view(z,cx,cy,sum(q[0] for q in a),sum(q[1] for q in a));bg=C.bg(im_(I));dk=0 if t<D1+.4 else(.10 if t<D2+.4 else(.24 if t<D3+.4 else .36))
    bg=kivi2(bg,C,t,min(.75,dk*2));bg=queue(bg,C,t,dk*1.9);L_=sorted([n for n in ALL2 if not(n=='gb' and t>D3+.25)],key=lambda q:-mq(q,t)[1]);dn=db=dt=0;gone=t>80.35
    for n in L_:
        x,y=mq(n,t)[:2]
        if n=='de' and t>32.55 and t<33.3: continue
        if gone: continue
        if y<4.0 and not db: bg=sloy(bg,C,'budka',dk);db=1
        if y<1.7 and not dn: bg=sloy(bg,C,'ver',dk);dn=1
        ty=key(t,(50.6,16.),(54.2,1.9),(59.9,1.7),(61.,.55),(69.3,.55),(70.2,1.0))
        if not dt and y<ty: bg=ten2(bg,C,t);dt=1
        up=1.05*ease((t-69.15)/.25)*(1-ease((t-70.35)/.3)) if n=='gb' else 0
        bg=bod(bg,C,n,t,i,dk,up)
    if not dn: bg=sloy(bg,C,'ver',dk)
    if not dt: bg=ten2(bg,C,t)
    if t>BIN+.1:                                                    # будка набита битком, трясётся, вспышка
        b=C;C_=STR().view(z,cx,cy,sum(q[0] for q in a)+(5*math.sin(t*70) if not gone else 0),sum(q[1] for q in a));bg=sloy(bg,C_,'budka',dk);f=ease((t-80.05)/.25)*(1-ease((t-80.4)/.5))
        if f>0: X,Y,m=C.P(5.35,4.2,1.4);s,c=surf();g=cairo.RadialGradient(X,Y,m*.3,X,Y,m*4.5);g.add_color_stop_rgba(0,1,.97,.85,f);g.add_color_stop_rgba(.3,1,.93,.70,.75*f);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.paint();bg=lay(bg,s)
    if t>74.9 and t<77.9:                                           # из темноты — тёплый огонёк, там пьют чай
        e=ease((t-75.)/.5)*(1-ease((t-77.5)/.3));X,Y,m=C.P(-.6,21,1.3);s,c=surf();g=cairo.RadialGradient(X,Y,2,X,Y,m*2.6);g.add_color_stop_rgba(0,1,.80,.42,.75*e);g.add_color_stop_rgba(1,1,.6,.2,0);c.set_source(g);c.arc(X,Y,m*2.6,0,7);c.fill();bg=lay(bg,s)
    bg=rain(bg,t,1.,int(max(300,C.T(0,610)[1])));return fade(vign(bg,.35+.35*(t>D2)),max(1-ease((t-1.80)/.25),ease((t-80.75)/.2)))
# ---------- прошёл час
def scK(t,i):
    u=t-C1;bg=scQ(C1-.01 if u<1.2 else C2_+.05,i);bg=cv2.GaussianBlur(cv2.resize(bg,(480,270)),(0,0),5);bg=light(cv2.resize(bg,(W,H)),.45);bg=rain(bg,t*3.2,1.6);s,c=surf();k=ease(u/.25)*(1-ease((u-2.25)/.2));q=1+.10*math.sin(math.pi*cl(u/.35));R=285*k*q
    if R>2:
        c.translate(960,540);c.arc(8,14,R*1.10,0,7);c.set_source_rgba(0,0,0,.5);c.fill();c.arc(0,0,R*1.10,0,7);c.set_source_rgb(.10,.09,.10);c.fill();c.arc(0,0,R*1.05,0,7);c.set_source_rgb(.80,.60,.22);c.fill();c.arc(0,0,R,0,7);g=cairo.RadialGradient(-R*.3,-R*.3,R*.1,0,0,R);g.add_color_stop_rgb(0,1,.99,.93);g.add_color_stop_rgb(1,.90,.86,.74);c.set_source(g);c.fill();c.set_line_cap(1)
        for j in range(60): an=j*math.pi/30;l=.86 if j%5==0 else .93;c.set_line_width(R*(.030 if j%5==0 else .010));c.set_source_rgb(.10,.09,.10);c.move_to(math.sin(an)*R*l,-math.cos(an)*R*l);c.line_to(math.sin(an)*R*.96,-math.cos(an)*R*.96);c.stroke()
        c.select_font_face('DejaVu Serif',0,1);c.set_font_size(R*.17)
        for j,x_ in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')): e_=c.text_extents(x_);an=j*math.pi/6;c.move_to(math.sin(an)*R*.70-e_[2]/2-e_[0],-math.cos(an)*R*.70+R*.06);c.show_text(x_)
        v=ease((u-.35)/1.65);mm=v*2*math.pi;hh=(5+v)*math.pi/6
        for an,l,w,col in((hh,.45,.050,(.10,.09,.10)),(mm,.78,.032,(.60,.05,.05))): c.set_line_width(R*w);c.set_source_rgb(*col);c.move_to(-math.sin(an)*R*.12,math.cos(an)*R*.12);c.line_to(math.sin(an)*R*l,-math.cos(an)*R*l);c.stroke()
        c.arc(0,0,R*.055,0,7);c.set_source_rgb(.80,.60,.22);c.fill()
    return hudx(lay(bg,s),t,{'ru':-1})
# ---------- вид сверху: очередь — это круг
def scO(t,i):
    u=t-C3;C=KRG().view(1.22+.10*ease(u/2.),960,500);bg=cv2.convertScaleAbs(C.bg(im_('krug.jpg')),alpha=1.55,beta=6);N_=26;our=['gb','us','br','jp','de','eg','it','au','in'];P=[]
    for j in range(N_): an=j*2*math.pi/N_+u*.16-1.9;P.append((18+5.0*math.sin(an),6.3*math.cos(an),j,an))
    for y,x,j,an in sorted(P,reverse=True):
        X,Y,m=C.P(x,y,0);h=.13*abs(math.sin(t*5+j*1.3));s,c=surf();c.translate(X,Y);c.scale(1,.55);g=cairo.RadialGradient(0,0,m*.1,0,0,m*.65);g.add_color_stop_rgba(0,0,0,0,.6);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.arc(0,0,m*.65,0,7);c.fill();bg=lay(bg,s)
        if j<9: n=our[j];bg=ball(bg,n,dict(SURP if j%2 else WORRY,yaw=.5*math.sin(t*3+j),py=-.2),i,X,Y,.52*m,h*m,0,.06*math.sin(t*4+j),None,shade=0)
        else: bg=prop(bg,'chel%d'%KV[j%8],X,Y-h*m,m,1.05,.05*math.sin(t*2+j))
    return hudx(fade(vign(rain(bg,t,.8,0),.35),max(1-ease(u/.12),0)),t,{'ru':-1})
# ---------- и Британия на снимке улыбается
_P3=[None]
def grp3(C):
    o=E0.fB;ls,wd,dd=dict(E0.LS),dict(E0.WHO),dict(E0.DUR_);[q.clear() for q in(E0.LS,E0.WHO,E0.DUR_)];E0.LS[7]=20.2;E0.WHO[7]='nar';E0.DUR_[7]=0.;E0.fB=lambda n,t:fRU(1) if n in('ru','gb') else o(n,t);b=E0.group(22.40,672,C);E0.fB=o;[(q.clear(),q.update(a)) for q,a in((E0.LS,ls),(E0.WHO,wd),(E0.DUR_,dd))];return b
def snimok3():
    if _P3[0] is None:
        f=FC+'snimok3.png'
        if not os.path.exists(f):
            b=grp3(HC().view(1.13,985,620))[60:1050];w=1500;b=grd(cv2.resize(b,(w,int(b.shape[0]*w/b.shape[1])),interpolation=cv2.INTER_AREA));p=np.full((b.shape[0]+190,w+90,3),(250,247,236),np.uint8);p[45:45+b.shape[0],45:45+w]=b;cv2.imwrite(f+f'.{os.getpid()}.png',p[...,::-1]);os.replace(f+f'.{os.getpid()}.png',f)
        p=cv2.imread(f)[...,::-1].astype(np.float32)/255;_P3[0]=np.dstack([p,np.ones(p.shape[:2],np.float32)])
    return _P3[0]
def scV(t,i):
    u=t-C5;b=cv2.GaussianBlur(cv2.resize(im_('pustynya.jpg'),(480,270)),(0,0),9);bg=light(cv2.resize(b,(W,H)),.55);p=snimok3();k=1+.03*u;ro=.03*math.sin(t*1.8);v=ease((t-83.25)/1.0)
    X,Y=640-900*v,900+10*math.sin(t*1.9);g=dict(WORRY,mw=.14,U=.24,mc=-.05);bg=ball(bg,'jp',dict(g,yaw=.32,px=.85,py=.25),i,X,Y,300*k,0,bob('jp',t)*.3,ro,UPS(0,t*2,.05),shade=0)
    w=800*k+2300*v;K=w/p.shape[1];C2=HC().view(1.13,985,620);gx,gy=C2.P(-2.10,1.6,.62)[:2];gx=45+gx*1500/1920;gy=45+(gy-60)*1500/1920;cx=1390+(960-1390)*v-(gx-p.shape[1]/2)*K*v;cy=590+(540-590)*v-(gy-p.shape[0]/2)*K*v+8*math.sin(t*1.9)*(1-v)
    bg=stick(bg,p,cx,cy,w,(.05+.03*math.sin(t*1.5))*(1-v))
    if v<.98: bg=hands(bg,cx,cy+30,w*.5+500*v,1.0*k)
    if v>.4: s,c=surf();g=cairo.RadialGradient(960,540,380,960,540,1000);g.add_color_stop_rgba(0,0,0,.02,0);g.add_color_stop_rgba(1,0,0,.02,.8*ease((v-.4)/.6));c.set_source(g);c.paint();bg=lay(bg,s)
    return fade(vign(bg,.5),max(1-ease(u/.25),ease((t-85.25)/.2)))
T0_=1.9                                                              # начинаем сразу с людей на улице, без пустого плана
def frame(i):
    t=i/30+T0_
    if t<C1: b=scQ(t,i)
    elif t<C2_: return scK(t,i)
    elif C3<=t<C4: return scO(t,i)
    elif t<C5: b=scQ(t,i)
    else: b=scV(t,i)
    return hudx(b,t,{'ru':-1,'gb':73.7})
NF=int(round((TEND2-T0_)*30))
def main(mod,frame,NF):                                             # общий запуск этажей: s — лист, r — кадры
    import time
    if sys.argv[1]=='s':
        T0=time.time();R_=[cv2.resize(frame(int(round(float(x)*30))),(960,540),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];print('с/кадр',round((time.time()-T0)/len(R_),2),'новых лиц',STAT_[0]);k=2 if len(R_)<=8 else 3
        while len(R_)%k: R_.append(np.zeros_like(R_[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R_[q:q+k]) for q in range(0,len(R_),k)])[...,::-1],[1,88])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);st_,of=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (1,0);D_=f'{Z}f{mod}/';os.makedirs(D_,exist_ok=True)
        for i in range(a+of,min(b,NF),st_):
            f=f'{D_}{i:05d}.jpg'
            if not os.path.exists(f): cv2.imwrite(f+'.t.jpg',frame(i)[...,::-1],[1,95]);os.replace(f+'.t.jpg',f)
if __name__=='__main__': main('2',frame,NF)
