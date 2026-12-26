# golos.py — громкость реплик по кадрам (рот) без самих записей: v/env.json. Пересобрать: python3 golos.py
import json,wave,numpy as np
Z='/home/claude/zak/'
if __name__=='__main__':
    L=json.load(open(Z+'v/lines.json',encoding='utf8'))['lines'];O={}
    for l in L:
        w_=wave.open(Z+'v/'+l['file']);a_=np.frombuffer(w_.readframes(w_.getnframes()),np.int16).astype(np.float32)/32768;k_=w_.getframerate()//30;m_=len(a_)//k_;e_=np.sqrt((a_[:m_*k_].reshape(m_,k_)**2).mean(1));e_=np.convolve(e_,[.25,.5,.25],'same');O[l['n']]=dict(w=l['who'].lower(),d=m_/30,e=[round(float(x),3) for x in np.clip(e_/(np.percentile(e_,92)+1e-6),0,1)])
    json.dump(O,open(Z+'v/env.json','w'));print(len(O))
else: VOICE={int(k):v for k,v in json.load(open(Z+'v/env.json')).items()}
def voice(n): v=VOICE[n];return v['w'],np.array(v['e']),v['d']
