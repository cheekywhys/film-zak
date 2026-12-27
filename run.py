# run.py — кусок съёмки: python3 run.py <часть> <всего частей> <план et0:2385,et1:2460> [кадры для сверки et0:1500,…]
import sys,os,subprocess,shutil,time
k,n=int(sys.argv[1]),int(sys.argv[2]);plan=[(m,int(c)) for m,c in (x.split(':') for x in sys.argv[3].split(','))];still=[x.split(':') for x in (sys.argv[4] if len(sys.argv)>4 else '').split(',') if x]
Z='/home/claude/zak/';OUT=os.environ.get('OUT','out');os.makedirs(OUT,exist_ok=True);CPU=os.cpu_count() or 2;env=dict(os.environ,OMP_NUM_THREADS='1');T=sum(c for _,c in plan);a0,b0=T*k//n,T*(k+1)//n;g=0;t0=time.time()
def shoot(m,a,b):
    w=min(CPU,b-a);P=[subprocess.Popen(['/usr/bin/python3.12','-W','ignore',m+'.py','r',str(a),str(b),str(w),str(o)],cwd=Z,env=env) for o in range(w)]
    for o,p in enumerate(P):                                            # упавший поток поднять ещё до 4 раз: готовые кадры он пропускает
        r=p.wait();q=0
        while r and q<4: q+=1;print(f'поток {o} упал ({r}), повтор {q}',flush=True);r=subprocess.run(['/usr/bin/python3.12','-W','ignore',m+'.py','r',str(a),str(b),str(w),str(o)],cwd=Z,env=env).returncode
        if r: sys.exit(f'ошибка съёмки {m} {a}-{b}')
if k==0:
    for m,i in still: shoot(m,int(i),int(i)+1);shutil.move(f'{Z}f{m[2:]}/{int(i):05d}.jpg',f'{OUT}/still_{m}_{int(i):05d}.jpg')
for m,c in plan:
    a,b=max(a0,g)-g,min(b0,g+c)-g
    if a<b:
        shoot(m,a,b);F=[f'{Z}f{m[2:]}/{i:05d}.jpg' for i in range(a,b)];miss=[f for f in F if not os.path.exists(f)]
        if miss: sys.exit(f'нет кадров: {miss[:3]}')
        f=f'{OUT}/seg_{g+a:06d}.mp4';subprocess.run(['ffmpeg','-y','-v','error','-framerate','30','-start_number',str(a),'-i',f'{Z}f{m[2:]}/%05d.jpg','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','19','-g','60','-bf','0','-video_track_timescale','30000',f],check=True);print(f,b-a,'кадров',round(time.time()-t0),'с',flush=True)
    g+=c
