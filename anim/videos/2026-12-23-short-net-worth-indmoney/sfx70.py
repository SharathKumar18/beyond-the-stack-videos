import sys; sys.argv=['x']
import film70 as F; from glossy_sfx import *
w=F.wt; L=F.L; C=F.CUT; T=Track(F.DUR); A=T.add
for i in range(4): A(.05+i*.16,ting(.4,2300+170*i),.35)
b=w(0,"Your money"); A(b,ting(.6,1900),.8); A(b,whoosh(.6),.6)
for s in(L[1]['a'],w(1,"One app for funds")+.05,w(1,"One app for stocks")+.05): A(s+.18,thud(),.9); A(s+.2,ting(.2,1500),.3)
A(w(1,"And the EPF")-.18,whoosh(),.6); go=w(1,"Gone"); [A(go+j*.12,thud(.12,170),.9) for j in(0,1)]
A(C[2]+.25,thud(),.7); n=w(2,"net worth"); [A(C[2]+.4+k*.12,ting(.08,1300),.18) for k in range(int((n-C[2]-.4)/.12))]; A(n,ting(.8,1760),.7)
for f,x in((3,"What you own"),(3,"what you owe")): A(w(f,x)+.15,thud(),.9)
A(L[3]['b'],ting(.7,1760),.6)
for x in("Fifty","Two lakh","Three lakh"): A(w(4,x)+.3,thud(.2,170),.8)
A(w(4,"a house")+.3,thud(.4,85),1.1); A(w(5,"Thirty")+.35,thud(.4,85),1.1); A(w(5,"a fifty")+.35,thud(.2,190),.6)
for k in range(0,32,3): A(C[6]+.6+k*.03,ting(.18,3200-30*k),.25)
A(w(6,"fifteen"),ting(.9,1760),.8); A(C[7]+.2,thud(.4,85),1); d=w(7,"does not"); A(d,whoosh(),.5); A(d+.45,ting(.6,2100),.6)
for i in range(6): A(C[8]+.1+i*.36,whoosh(.25),.5)
for x in("does","sum","app"): A(w(9,x),ting(.45,2300),.7)
for x in("bank","demat","mutual"): A(w(10,x),ting(.35,2700),.5)
for k in range(8): A(w(10,"balances")+.3+k*.12,ting(.15,3500),.2)
for x in("property","loans"): A(w(11,x)-.2,whoosh(.25),.45); A(w(11,x),ting(.25,2500),.35)
A(C[12]+.3,thud(),.6); A(w(12,"one number"),ting(.9,1760),.7)
g=w(13,"your whole"); A(C[13],whoosh(),.5); [A((C[13]+.55) if j==0 else g+.25+(j-1)*.3,ting(.4,2300+j*150),.5) for j in range(3)]
A(L[14]['a']+.4,thud(),.7); b=w(14,"IND"); A(b-.2,whoosh(),.5); A(b+.1,ting(1.1,1760),.8); A(b+.22,ting(1.1,2349),.6)
T.save('sfx70.wav')
