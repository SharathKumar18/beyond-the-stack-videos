"""Small made-in-code sounds for glossy.py: ting (metal click), thud (landing), whoosh (fast move).
    tr = Track(seconds); tr.add(1.2, ting(), .6); tr.save('sfx.wav')      # mix under the voice at volume 0.12"""
import numpy as np, soundfile as sf
SR=48000; R=np.random.default_rng(3)
def ting(d=.45,f0=2600):
    t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f0*m*t+m)*np.exp(-t*(9+6*i))/(i+1.3) for i,m in enumerate((1,1.51,2.13,2.77)))
def thud(d=.25,f=130):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+30*np.exp(-t*30)/30))*np.exp(-t*18)
def whoosh(d=.4):
    m=int(d*SR); x=np.convolve(R.standard_normal(m),np.ones(30)/30,'same')*3; return x*np.sin(np.linspace(0,np.pi,m))**2
class Track:
    def __init__(s,dur): s.n=int(dur*SR); s.o=np.zeros(s.n+SR*3)
    def add(s,t,x,g=.5):
        k=max(0,int(t*SR)); x=x[:len(s.o)-k]; s.o[k:k+len(x)]+=x*g
    def save(s,path): sf.write(path,s.o[:s.n]/max(1e-6,np.abs(s.o).max())*.8,SR)
