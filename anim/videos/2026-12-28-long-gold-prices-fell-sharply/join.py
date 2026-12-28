import json,os,re,subprocess,numpy as np,soundfile as sf
from scipy import signal
V='/root/work/lf19/voice'; SR=48000; T=json.load(open(V+'/script.json'))
CHAIN="highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-3.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=1800:t=q:w=1.0:g=1.5,equalizer=f=3400:t=q:w=0.9:g=0.5,highshelf=f=8000:g=-1,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=150:knee=6,acompressor=threshold=-16dB:ratio=4:attack=3:release=60:knee=4,aexciter=amount=0.6:drive=3:freq=5000:ceil=12000,deesser=i=0.35:m=0.5:f=0.5:s=o"
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
def level(src,dst,target=-13.0):
    g=target-lufs(src)
    for _ in range(8):
        ff('-i',src,'-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000','-ar','48000',dst); v=lufs(dst)
        if abs(v-target)<.05: break
        g+=target-v
    return v
if __name__=='__main__':
    parts=[np.zeros(int(.15*SR))]; t=.15; lines=[]; words=[]
    for i,l in enumerate(T):
        ch=json.load(open(f'{V}/takes/{i:02d}_choice.json')); x,sr=sf.read(f"{V}/takes/{i:02d}_{ch['choice']}.wav",dtype='float32')
        x=signal.resample_poly(x,SR,sr).astype(np.float32); e=np.convolve(np.abs(x),np.ones(480)/480,'same'); on=np.where(e>.02*e.max())[0]
        x=x[max(0,on[0]-int(.02*SR)):on[-1]+int(.05*SR)]
        f=int(.01*SR); x[:f]*=np.linspace(0,1,f); f=int(.04*SR); x[-f:]*=np.linspace(1,0,f)
        x=x*.13/np.sqrt((x[np.abs(x)>.03]**2).mean()); d=len(x)/SR
        ws=l['text'].split(); ln=[len(re.sub(r'[^\w]','',v))+1.2 for v in ws]; q=0; W1=[]
        for v,c in zip(ws,ln): W1.append([v,round(t+q,3)]); q+=d*c/sum(ln)
        lines.append([round(t,3),round(t+d,3)]); words.append(W1); parts+=[x,np.zeros(int(l['gap']*SR))]; t+=d+l['gap']
    a=np.concatenate(parts+[np.zeros(int(1.2*SR))]); r=np.fft.rfft(np.random.default_rng(4).normal(size=len(a))); r/=np.sqrt(np.maximum(1,np.arange(len(r)))); r=np.fft.irfft(r,len(a))
    a=a+r/np.sqrt((r**2).mean())*10**(-60/20)
    a=np.clip(a,-1,1); sf.write(V+'/raw.wav',a,SR)
    ff('-i',V+'/raw.wav','-af',CHAIN,'-ac','2','-ar','48000',V+'/mastered.wav'); v=level(V+'/mastered.wav',V+'/narration.wav')
    json.dump(dict(lines=lines,words=words,total=round(len(a)/SR,3)),open(V+'/lines.json','w'),ensure_ascii=False)
    print('narration',round(len(a)/SR,1),'s',v,'LUFS')
