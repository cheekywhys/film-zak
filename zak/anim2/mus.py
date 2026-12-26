import glob,subprocess,numpy as np
from scipy.signal import butter,sosfilt
f=glob.glob('/mnt/user-data/uploads/2b4316d0*')[0];sr=48000
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','80','-i',f,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
b=.667;T3=46.041;T0=T3-3*b;N=1161;n=int(round(N/60*sr));at=lambda q:int(round(q*b*sr));X=int(.03*sr)
out=np.zeros((n+X,2),np.float32)
def lay(t,q0,q1):   # кусок с короткими склейками по долям
    i,j=at(q0),min(n+X,at(q1)+X) if q1<29 else n+X;p0=int(round(t*sr)) if q1<29 else int(round(T0*sr))-(n-i);s=y[p0:p0+j-i].copy();r=np.linspace(0,1,X)[:,None]
    if q0>0: s[:X]*=r
    if q1<29: s[-X:]*=r[::-1]
    out[i:j]+=s
lay(T0,0,24.4);lay(50.71+b,25,28);lay(T0-b,28,29);out=out[:n]
pad=y[int(round((T0-1)*sr)):int(round(T0*sr))];lp=sosfilt(butter(3,650,'low',fs=sr,output='sos'),np.vstack([pad,out]),axis=0)[-n:]
q=np.arange(n)/sr/b
mx=np.interp(q,[0,2.9,3,22,24,24.4,24.95,25,28,28.6,29],[.75,.75,0,0,.9,1,1,0,0,.75,.75]);v=np.interp(q,[0,2.9,3,22.5,24,24.4,24.98,25,28,29],[1,1,1,1,.8,0,0,1.05,1,1])
o=(out*(1-mx[:,None])+lp*mx[:,None])*v[:,None];o/=np.abs(o).max()/.84;o.astype('<f4').tofile('m.raw');subprocess.run(f'ffmpeg -y -v error -f f32le -ar {sr} -ac 2 -i m.raw mus.wav',shell=True)
k=int(sr*b);print(np.round([np.sqrt((o[j*k:(j+1)*k]**2).mean())*100 for j in range(29)]).astype(int),'шов',np.abs(o[-1]-o[0]).max())
