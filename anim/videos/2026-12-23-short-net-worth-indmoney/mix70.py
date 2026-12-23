import json,subprocess,sys,soundfile as sf,numpy as np,os
exec(open('texts70.py').read()); SR=48000; DUR=70.0
raw=[]
for i in range(len(T)):
    p=f'n70/l{i}.wav'; raw.append(sf.info(p).duration if os.path.exists(p) else len(T[i])*.0735)
G=[.42,.5,.42,.5,.45,.45,.6,.5,.42,.35,.35,.45,.5,.42]
AT=sum(raw)/(DUR-.12-1.15-sum(G)); print('raw',sum(raw),'atempo',AT)
t=.12; L=[]; v=np.zeros(int(DUR*SR))
for i,s in enumerate(T):
    p=f'n70/l{i}.wav'; d=raw[i]/AT
    if os.path.exists(p):
        subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-af',f'atempo={AT}','-ar','48000','-ac','1','/tmp/m.wav'],check=True); x,_=sf.read('/tmp/m.wav'); d=len(x)/SR; k=int(t*SR); x=x[:len(v)-k]; v[k:k+len(x)]+=x
    L.append(dict(a=round(t,3),b=round(t+d,3),text=s)); t+=d+(G[i] if i<len(G) else 0)
print('end',t); json.dump(dict(dur=DUR,lines=L),open('time70.json','w')); sf.write('voice70.wav',v,SR)
