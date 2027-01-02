"""synth SFX at 0.12 on scene events, mix with narration, final level -13 LUFS. usage: sfx.py OUTDIR"""
import sys,json,re,subprocess,numpy as np,soundfile as sf
out=sys.argv[1]; SR=48000; L=json.load(open(out+'/lines.json'))['lines']
def wt(i,j): w=L[i]['words']; return w[max(-len(w),min(len(w)-1,j))][1]
R=np.random.default_rng(1)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def click(): n=int(.06*SR); return (R.normal(size=n)*env(n,.001,.008)+np.sin(2*np.pi*1800*np.arange(n)/SR)*env(n,.001,.01)*.6)
def thud(): n=int(.35*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(90-40*t)*t)*env(n,.003,.09)*1.2
def whoosh(): n=int(.5*SR); x=R.normal(size=n); b,a=__import__('scipy.signal',fromlist=['x']).butter(2,[400/(SR/2),3000/(SR/2)],'band'); x=__import__('scipy.signal',fromlist=['x']).lfilter(b,a,x); return x*np.sin(np.pi*np.arange(n)/n)**2*.8
def paper(): n=int(.25*SR); x=R.normal(size=n); b,a=__import__('scipy.signal',fromlist=['x']).butter(2,2500/(SR/2),'high'); return __import__('scipy.signal',fromlist=['x']).lfilter(b,a,x)*env(n,.005,.06)*.9
def coin(): n=int(.4*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*2600*t)+.5*np.sin(2*np.pi*3900*t))*env(n,.001,.08)*.5
EV=[(wt(0,-3),thud),(wt(4,8),whoosh),(wt(7,0),paper),(wt(11,1),thud),(wt(17,-2),thud),(wt(22,3),click),(wt(22,-1),click),(wt(35,-5),coin),(wt(37,6),whoosh),(wt(41,-3),click),(wt(44,-3),paper),(wt(48,-2),thud)]
nar,sr=sf.read(out+'/narration.wav',dtype='float32'); fx=np.zeros(len(nar),np.float32)
for t,f in EV:
    s=f().astype(np.float32); s/=np.abs(s).max()+1e-9; i=int(t*SR); s=s[:max(0,len(fx)-i)]; fx[i:i+len(s)]+=s*.12
mix=nar+fx[:,None]; sf.write(out+'/mix_raw.wav',mix,SR)
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
g=-13-lufs(out+'/mix_raw.wav')
for _ in range(8):
    ff('-i',out+'/mix_raw.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000',out+'/final.wav'); v=lufs(out+'/final.wav')
    if abs(v+13)<.05: break
    g+=-13-v
print('final',v,len(EV),'sfx')
