import json,numpy as np,soundfile as sf
SR=48000; rng=np.random.default_rng(7)
def env(n,a=.005,r=.2): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def click(): n=int(.08*SR); return (rng.normal(size=n)*env(n,.001,.01)+np.sin(2*np.pi*1800*np.arange(n)/SR)*env(n,.001,.02))*.6
def thud(): n=int(.5*SR); t=np.arange(n)/SR; f=90*np.exp(-t*4)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.15)
def whoosh():
    n=int(.6*SR); x=rng.normal(size=n); from scipy import signal; b,a=signal.butter(2,[300/(SR/2),3000/(SR/2)],'band'); x=signal.lfilter(b,a,x); return x*np.sin(np.pi*np.arange(n)/n)**2*.8
def coin(): n=int(.35*SR); t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*t) for f in (2400,3700,5100))/3*env(n,.001,.08)
def paper():
    n=int(.4*SR); from scipy import signal; x=rng.normal(size=n); b,a=signal.butter(2,1500/(SR/2),'high'); return signal.lfilter(b,a,x)*env(n,.02,.12)*.7
def clack(): return np.concatenate([thud()[:int(.2*SR)]*.6+click()[:1]*0, np.zeros(1)])+0
S={'click':click,'thud':thud,'whoosh':whoosh,'coin':coin,'paper':paper,'clack':lambda: thud()*.5+np.pad(click(),(0,int(.5*SR)-int(.08*SR)))}
TL=json.load(open('/root/work/lf29/voice/lines.json')); L=[l[0] for l in TL['lines']]; Wd=TL['words']
def w(l,k): return Wd[l][k][1]
ev=[('coin',w(1,4)),('click',L[5]+.4),('paper',L[15]+.15),('thud',w(11,-6)),('whoosh',L[19]+.3),('clack',w(22,4)),('thud',w(24,-1)),('coin',L[26]+.5),('whoosh',L[30]+1.1),('thud',L[35]+.2),('paper',L[46]+.7),('click',L[61]+.4)]
n=int((TL['total']+1)*SR); out=np.zeros(n)
for name,t0 in ev:
    x=S[name](); x=x/np.max(np.abs(x)); i=int(t0*SR); out[i:i+len(x)]+=x[:n-i]*.12
sf.write('/root/work/lf29/voice/sfx.wav',np.stack([out,out],1),SR); print(len(ev),'sfx')
