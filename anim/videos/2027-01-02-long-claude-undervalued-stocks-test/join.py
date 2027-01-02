"""join chosen takes -> narration.wav (mastered, -13 LUFS) + lines.json; then sfx mix -> final.wav
usage: join.py script.json VODIR OUTDIR"""
import sys,os,json,re,subprocess
import numpy as np,soundfile as sf
from scipy import signal
script,vo,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True); SR=48000
T=json.load(open(script)); log=json.load(open(vo+'/log.json'))
CHAIN="highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-3.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=1800:t=q:w=1.0:g=1.5,equalizer=f=3400:t=q:w=0.9:g=0.5,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=150:knee=6,acompressor=threshold=-16dB:ratio=4:attack=3:release=60:knee=4,aexciter=amount=0.6:drive=3:freq=5000:ceil=12000,deesser=i=0.35:m=0.5:f=0.5:s=o,equalizer=f=3500:t=q:w=0.9:g=3,highshelf=f=6000:g=4"
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
def level(src,dst,target=-13.0):
    g=target-lufs(src)
    for _ in range(8):
        ff('-i',src,'-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000',dst); v=lufs(dst)
        if abs(v-target)<.05: break
        g+=target-v
    return v
parts=[np.zeros(int(.15*SR),np.float32)]; t=.15; lines=[]
for l in T:
    b=log[str(l['id'])]['best']; x,sr=sf.read(b['file'],dtype='float32'); x=signal.resample_poly(x,SR,sr).astype(np.float32)
    e=np.convolve(np.abs(x),np.ones(480)/480,'same'); on=np.where(e>.01)[0]; x=x[max(0,on[0]-int(.02*SR)):min(len(x),on[-1]+int(.05*SR))].copy()
    f=int(.01*SR); x[:f]*=np.linspace(0,1,f); f=int(.04*SR); x[-f:]*=np.linspace(1,0,f)
    x*=.13/np.sqrt((x[np.abs(x)>.03]**2).mean()); d=len(x)/SR
    ws=l['text'].split(); ln=[len(v)+1.5 for v in ws]; q=0; wd=[]
    for v,c in zip(ws,ln): wd.append([v,round(t+q,3)]); q+=d*c/sum(ln)
    lines.append(dict(start=round(t,3),end=round(t+d,3),words=wd)); parts+=[x,np.zeros(int(l['gap']*SR),np.float32)]; t+=d+l['gap']
a=np.concatenate(parts+[np.zeros(int(.8*SR),np.float32)])
r=np.fft.rfft(np.random.default_rng(4).normal(size=len(a))); r/=np.sqrt(np.maximum(1,np.arange(len(r)))); r=np.fft.irfft(r,len(a)); a=a+(r/np.sqrt((r**2).mean())*10**(-60/20)).astype(np.float32)
sf.write(out+'/raw.wav',a,SR); ff('-i',out+'/raw.wav','-af',CHAIN,'-ac','2','-ar','48000',out+'/mastered.wav'); v=level(out+'/mastered.wav',out+'/narration.wav')
total=round(len(a)/SR,3); json.dump(dict(lines=lines,total=total),open(out+'/lines.json','w'),ensure_ascii=False)
print('narration',total,'s',v,'LUFS')
