import numpy as np, soundfile as sf, subprocess, sys
sys.argv=['x']; import film as F
SR=48000; n=int(F.DUR*SR); o=np.zeros(n+SR*2); R=np.random.default_rng(3)
def add(t,x,g): k=int(t*SR); o[k:k+len(x)]+=x*g if k+len(x)<len(o) else 0
def ting(d=.45,f0=2600):
    t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f0*m*t+m)*np.exp(-t*(9+6*i))/(i+1.3) for i,m in enumerate((1,1.51,2.13,2.77)))
def thud(d=.25,f=130):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+30*np.exp(-t*30)/30))*np.exp(-t*18)
def whoosh(d=.4):
    m=int(d*SR); x=np.convolve(R.standard_normal(m),np.ones(30)/30,'same')*3; return x*np.sin(np.linspace(0,np.pi,m))**2
C=F.CUT; L=F.L; w=F.wt
for i in range(4): add(.05+i*.16,ting(.4,2300+170*i),.35)
b=w(0,"Your money"); add(b,ting(.6,1900),.8); add(b,whoosh(.6),.6)
for s in (L[1]['a'],w(1,"One app for funds")+.05,w(1,"One app for stocks")+.05): add(s+.18,thud(),.9); add(s+.2,ting(.2,1500),.3)
g=w(1,"And the EPF"); add(g-.18,whoosh(),.6)
go=w(1,"Gone"); [add(go+j*.12,thud(.12,170),.9) for j in(0,1)]
st=C[2]; d=L[2]['b']-st
for i in range(5): add(st+.45+i*(d-.85)/4,ting(.45,2200+200*i),.7)
for x in ["mutual","bank","EPF","even"]: add(w(3,x)-.2,whoosh(.25),.45); add(w(3,x),ting(.25,2500),.3)
for k in range(0,48,3): add(C[4]+.34+k*.021,ting(.18,3400+R.integers(500)),.28)
m=w(4,"minus"); 
for k in range(0,16,2): add(m+.5+k*.028,ting(.18,2900-60*k),.25)
add(w(4,"your net"),ting(.9,1760),.7)
g=w(5,"your whole"); add(C[5],whoosh(),.5)
for j in range(3): add((C[5]+.55) if j==0 else g+.05+(j-1)*.3+.2,ting(.4,2300+j*150),.5)
add(L[6]['a']+.4,thud(),.7); b=w(6,"IND"); add(b-.2,whoosh(),.5); add(b+.1,ting(1.1,1760),.8); add(b+.22,ting(1.1,2349),.6)
sf.write('sfx.wav',o[:n]/np.abs(o).max()*.8,SR)
