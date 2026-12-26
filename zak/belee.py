# belee.py — белый чище, мазки остаются. import belee после odet
from odet import *
import core
def white(a,al=None,k=.62):                                       # a — RGB 0…1
    mx=a.max(2);mn=a.min(2);s=(mx-mn)/np.maximum(mx,1e-3);w=np.clip((.30-s)/.14,0,1)*np.clip((mx-.50)/.16,0,1);w=w*w*(3-2*w)
    l=a.mean(2);d=np.clip((l-.90)*.42,-.10,.06);T=np.clip(np.dstack([.985+d,.980+d,.970+d]),0,1);return a+(T-a)*(w*k)[...,None]
for n in('us','br','jp'): core.SHEET[n]=(np.clip(white(core.SHEET[n].astype(np.float32)/255),0,1)*255+.5).astype(np.uint8)
for q in('hat','star','konec0','konec1','uzel','hvat'):
    A=OD[q][...,3:];c=OD[q][...,:3]/np.maximum(A,1e-3);OD[q]=np.concatenate([white(np.clip(c,0,1))*A,A],2)
def lighter():                                                    # тень на белом чуть мягче и не такая сиреневая
    pass
if __name__=='__main__':
    b=img('hall3.jpg').copy()
    for (n,g,x) in (('us',dict(CALM,mc=.05,mw=.2),430),('br',GRIN,960),('jp',WORRY,1490)): b=odet(b,n,g,{'us':0,'br':40,'jp':80}[n],x,950,212)
    cv2.imwrite('/tmp/be1.jpg',b[...,::-1],[1,95])
    import od_film as OF
    for i,f in enumerate((2.55,6.3,11.6)): cv2.imwrite(f'/tmp/be_{i}.jpg',OF.fr_(int(f*30))[...,::-1],[1,95])
