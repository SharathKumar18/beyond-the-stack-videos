from glossy import *
import json,sys,subprocess,random,re
FPS=30; D=json.load(open('time70.json')); L=D['lines']; DUR=D['dur']
KEYS=[(BLUE,'stock',"STOCKS"),(VIO,'fund',"MUTUAL FUNDS"),(TEAL,'bank',"BANK ACCOUNTS"),(ORG,'epf',"EPF"),(CORAL,'home',"HOME LOAN")]
def wt(i,frag):
    l=L[i]; s=l['text']; k=s.lower().index(frag.lower()); return lp(l['a'],l['b'],k/len(s))
CUT=[0]+[L[i]['a']-.16 for i in range(1,15)]+[DUR+1]
src=open('film.py').read()
def grab(n,rep):
    m=re.search(r'def s%d\(c,.*?(?=\ndef |\nSC=)'%n,src,re.S).group(0)
    for a,b in rep: assert a in m,a; m=m.replace(a,b)
    exec(m,globals())
grab(0,[]); grab(1,[])
grab(5,[('def s5','def fam'),('CUT[5]','CUT[13]'),('wt(5,','wt(13,')])
grab(6,[('def s6','def fin'),('CUT[6]','CUT[14]'),('wt(6,','wt(14,'),('L[6]','L[14]'),(',1.55)',',1.55,"INDmoney")'),('540,1262+i*46,37','540,1300+i*42,34'),('540,1406,31','540,1420,28'),('for i,l in enumerate(ls)','text(c,"This is my experience, not a recommendation.",540,1240,38,BRASS,a)\n        for i,l in enumerate(ls)')])
GREEN=(.22,.78,.50)
def pop(c,s,x,y,size,col,p,**k):
    if p<=0: return
    z=ob(cl(p)); c.save(); c.translate(x,y); c.scale(z,z); text(c,s,0,0,size,col,**k); c.restore()
def tile(c,x,y,ic,col,sc=1,ang=0):
    solid(c,lambda c:rr(c,-75,-75,150,150,34),x,y,col,16,ang,sc,90)
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc); c.arc(0,0,52,0,TAU); c.set_source_rgb(1,.995,.97); c.fill(); icon(c,ic,mul(col,.6)); c.restore()
def house(c,x,y,sc=1,roof=(.86,.38,.28),wall=(.97,.92,.80),fillp=0):
    """base centre at x,y; fillp = part of the wall covered by the loan"""
    solid(c,lambda c:c.rectangle(-150,-230,300,230),x,y,wall,16,0,sc,200)
    c.save(); c.translate(x,y); c.scale(sc,sc)
    if fillp>0: h=230*fillp; c.rectangle(-150,-h,300,h); c.set_source_rgba(*CORAL,.85); c.fill()
    for wx in(-105,45): rr(c,wx,-190,60,60,8); c.set_source_rgb(.45,.70,.86); c.fill(); c.set_source_rgba(1,1,1,.6); c.rectangle(wx+27,-190,5,60); c.fill()
    rr(c,-32,-110,64,110,8); c.set_source_rgb(.48,.30,.19); c.fill(); c.arc(18,-55,5,0,TAU); c.set_source_rgb(*BRASS); c.fill(); c.restore()
    solid(c,lambda c:(c.move_to(-195,-225),c.line_to(0,-375),c.line_to(195,-225),c.close_path()),x,y,roof,16,0,sc,220)
def wheel(c,x,y,v,w=128,h=210,col=(.96,.97,.94)):
    """odometer digit; v may be fractional"""
    solid(c,lambda c:rr(c,-w/2,-h/2,w,h,26),x,y,(.16,.20,.24),16,0,1,120); c.save(); rr(c,x-w/2+9,y-h/2+9,w-18,h-18,18); c.set_source(lin(0,y-h/2,0,y+h/2,(0,(.55,.6,.6)),(.3,col),(.7,col),(1,(.5,.55,.55)))); c.fill_preserve(); c.clip()
    b=math.floor(v); f=v-b
    for k in(0,1): font(c,150); s=str((b+k)%10); e=c.text_extents(s); c.move_to(x-e.x_advance/2,y+54+(k-f)*190); c.set_source_rgb(.07,.16,.13); c.show_text(s)
    c.restore()
# ---- 2: how much do you really have
def q2(c,t):
    u=t-CUT[2]; n=wt(2,"net worth"); glow(c,540,640,640,(.4,1,.7),.2)
    y=lp(-300,640,ob(sg(u,0,.45),1.2)); solid(c,lambda c:rr(c,-480,-170,960,340,60),540,y,(.20,.62,.46),26,0,1,420)
    stop=sg(t,n-.5,n+.15)
    for i in range(6):
        x=540+(i-2.5)*147
        if t<n-.05+i*.05: wheel(c,x,y,(t*(9+i*1.7)+i*3)%10)
        else:
            wheel(c,x,y,0,col=(1,.93,.70)); c.save(); rr(c,x-52,y-90,104,180,16); c.set_source_rgb(1,.93,.70); c.fill(); c.restore(); pop(c,"?",x,y+54,150,(.55,.33,.02),sg(t,n-.05+i*.05,n+.25+i*.05),sh=0)
    if t<n: text(c,"HOW MUCH?",540,1130,112,INK,sg(u,.3,.5))
    else: pop(c,"NET WORTH",540,1140,136,BRASS,sg(t,n,n+.35))
# ---- 3: the sum
def q3(c,t):
    a=wt(3,"What you own")+.1; m=wt(3,"minus"); o=wt(3,"what you owe")+.1; glow(c,540,700,640,(.4,1,.7),.16)
    def slab(st,y,col,s,ic):
        p=sg(t,st-.25,st+.1)
        if p<=0: return
        yy=lp(-250,y,ob(p,1.1)); solid(c,lambda c:rr(c,-400,-120,800,240,60),540,yy,col,28,.02*math.exp(-3*max(0,t-st))*math.sin(t*20),1,380); text(c,s,600,yy+36,104,(1,1,1)); c.save(); c.arc(265,yy,72,0,TAU); c.set_source_rgb(1,1,.97); c.fill(); c.translate(265,yy); c.scale(1.45,1.45); icon(c,ic,mul(col,.6)); c.restore()
    if t<a-.2: 
        for i,ch in enumerate("+-=" ): pop(c,"−" if ch=="-" else ch,300+i*240,760+30*math.sin(t*5+i),260,(TEAL,CORAL,BRASS)[i],sg(t,CUT[3]+.05+i*.15,CUT[3]+.4+i*.15))
    slab(a,440,(.14,.66,.46),"YOU OWN",'gold'); slab(o,860,CORAL,"YOU OWE",'home')
    p=sg(t,m-.1,m+.2)
    if p>0: solid(c,lambda c:rr(c,-85,-20,170,40,16),540,650,INK,14,(1-eo(p))*3,ob(p),90)
    e=sg(t,L[3]['b']-.25,L[3]['b']+.1)
    if e>0: solid(c,lambda c:rr(c,-420,-9,840,18,9),540,1040,INK,8,0,eo(e),400); pop(c,"NET WORTH",540,1210,120,BRASS,e)
# ---- 4,5: the scale
OWN=[("Fifty",'bank',TEAL,50000,-105,0),("Two lakh",'fund',VIO,200000,55,0),("Three lakh",'epf',ORG,300000,-105,1),("a house",'home',None,4000000,0,0)]
def scale(c,t,part):
    base=1120; 
    solid(c,lambda c:rr(c,-190,-26,380,52,26),540,base,(.62,.68,.72),18,0,1,190); solid(c,lambda c:rr(c,-22,-650,44,650,18),540,base-20,(.72,.78,.82),12,0,1,320)
    w=[wt(4,x[0]) for x in OWN]; land=[a+.30 for a in w]; lo=wt(5,"Thirty"); cd=wt(5,"a fifty")
    if part==4: tl=sum(k*eo(sg(t,land[i],land[i]+.5)) for i,k in enumerate((.05,.05,.05,.14)))
    else: tl=.29-.16*eo(sg(t,lo+.35,lo+.9))-.02*eo(sg(t,cd+.35,cd+.7))
    ang=-tl+.012*math.sin(t*4); px,py=540,470; A=318
    c.save(); c.translate(px,py); c.rotate(ang); solid(c,lambda c:rr(c,-A-20,-17,2*A+40,34,17),0,0,BRASS,12,0,1,360); c.restore()
    pans=[]
    for sd in(-1,1):
        ex=px+sd*A*math.cos(ang); ey=py+sd*A*math.sin(ang); y=ey+330
        c.set_line_width(6); c.set_source_rgb(.75,.80,.84)
        for dx in(-140,140): c.move_to(ex,ey); c.line_to(ex+dx,y); c.stroke()
        pans.append((ex,y))
    lx,ly=pans[0]; rx,ry=pans[1]; sm=.72
    for i,(wd,ic,col,am,dx,row) in enumerate(OWN):
        st=w[i]-.05
        if part==4 and t<st: continue
        q=1 if part==5 else sg(t,st,land[i]); fall=q*q
        if ic=='home' and col is None: yy=lp(-60,ly-8,fall); xx=lx+60; house(c,xx,yy,.54)
        else:
            tx,ty=[(-98,-46),(-98,-46-112),(-98,-46-224)][i]; tile(c,lx+tx,lp(-120,ly+ty,fall),ic,col,.68,(1-fall)*.6)
    if part==5:
        for st,kind in((lo,'loan'),(cd,'card')):
            q=sg(t,st-.05,st+.35)
            if q<=0: continue
            if kind=='loan': solid(c,lambda c:rr(c,-105,-190,210,190,26),rx-38,lp(-60,ry-8,q*q),CORAL,18,0,1,140); text(c,"LOAN",rx-38,lp(-60,ry-8,q*q)-78,58,(1,1,1))
            else:
                yy=lp(-60,ry-60,q*q); solid(c,lambda c:rr(c,-42,-58,84,116,12),rx+108,yy,(.42,.36,.80),10,.12,1,60); c.save(); c.translate(rx+108,yy); c.rotate(.12); c.rectangle(-42,-34,84,18); c.set_source_rgb(.12,.1,.25); c.fill(); rr(c,-30,8,24,18,4); c.set_source_rgb(*BRASS); c.fill(); c.restore()
    for (x,y),col in zip(pans,((.14,.66,.46),CORAL)):
        solid(c,lambda c:(c.move_to(-165,0),c.line_to(165,0),c.curve_to(140,75,-140,75,-165,0),c.close_path()),x,y,col,12,0,1,150)
    if part==4: v=sum(o[3]*eo(sg(t,land[i],land[i]+.4)) for i,o in enumerate(OWN)); lab,col="YOU OWN",(.55,1,.76)
    else: v=3000000*eo(sg(t,lo+.35,lo+.8))+50000*eo(sg(t,cd+.35,cd+.7)); lab,col="YOU OWE",(1,.66,.62)
    text(c,"Example",540,226,40,MUT); text(c,lab,540,312,70,col); text(c,inr(v),540,1330,132,col)
def q4(c,t): glow(c,300,800,560,GREEN,.18); scale(c,t,4)
def q5(c,t): glow(c,800,800,560,CORAL,.18); scale(c,t,5)
# ---- 6: jar
def q6(c,t):
    st=CUT[6]; n=wt(6,"Net worth"); f=wt(6,"fifteen"); m=st+.45; jx,jy,jw,jh=250,430,580,700
    glow(c,540,800,640,BRASS,.12+.22*sg(t,n,f+.3)); jar(c,jx,jy,jw,jh)
    for k in range(48):
        row,cc=divmod(k,8); x=jx+58+cc*66+(row%2)*8; y=jy+jh-52-row*62; col=BRASS; sq=1; yy=y+(1-ob(sg(t,st-.2,st+.25)))*-60
        if k>=16:
            s_=m+(47-k)*.030; g=sg(t,s_,s_+.5); col=mix(BRASS,CORAL,sg(t,st+.15,st+.4))
            if g>=1: continue
            if g>0: G=io(g); x=lp(x,1180,G); yy=lp(y,900,G)-420*math.sin(G*math.pi); sq=math.cos(G*7)
        coin(c,x,yy,33,sq,col)
    jar(c,jx,jy,jw,jh,False)
    v=4550000-3050000*io(sg(t,m,n)); on=t>=n; pp=1+.13*math.sin(sg(t,f,f+.4)*math.pi)
    text(c,"Example",540,235,40,MUT); text(c,"NET WORTH" if on else "OWN − OWE",540,325,74,BRASS if on else INK)
    c.save(); c.translate(540,1300); c.scale(pp,pp); text(c,inr(v),0,0,140,BRASS if on else INK); c.restore()
# ---- 7: house is not the number
def q7(c,t):
    st=CUT[7]; d=wt(7,"does not"); u=t-st; glow(c,540,800,640,(1,.85,.5),.18)
    y=lp(2200,1080,ob(sg(u,0,.45),1.1)); fp=.75*io(sg(t,d-.1,d+.9)); house(c,540,y,1.75,fillp=fp)
    if fp>.3: solid(c,lambda c:rr(c,-205,-50,410,100,36),540,y-75,(.80,.22,.20),12,0,ob(sg(fp,.3,.5)),200); pop(c,"BANK LOAN",540,y-54,60,(1,1,1),sg(fp,.3,.5))
    k=sg(t,d,d+.45); s=abs(math.cos(k*math.pi)); s=max(.05,s)
    c.save(); c.translate(540,250); c.rotate(swing(u,1.0,1.1,.16)); c.scale(1,s if 0<k<1 else 1); solid(c,lambda c:rr(c,-330,-20,660,170,46),0,0,(BRASS if k<.5 else GREEN),18,0,1,300); text(c,inr(4000000 if k<.5 else 1500000),0,100,104,(.10,.13,.06),sh=0); c.restore()
    if k>=1: spark(c,540,320,sg(t,d+.45,d+.8))
    text(c,"HOUSE PRICE" if k<.5 else "NET WORTH",540,1270,88,INK if k<.5 else (.55,1,.76))
# ---- 8: by hand
def q8(c,t):
    st=CUT[8]; u=t-st; mon=["JAN","FEB","MAR","APR","MAY","JUN"]; glow(c,540,700,620,(.6,.9,1),.13)
    for i,mn in enumerate(mon):
        s_=.02+i*.36; p=sg(u,s_,s_+.32)
        if p<=0: continue
        x=lp(-500 if i%2 else 1500,400+(i%3-1)*16,eo(p)); y=lp(300,700-i*10,eo(p)); a=(1-eo(p))*1.2+(-.10,.07,-.03,.09,-.07,.03)[i]
        solid(c,lambda c:rr(c,-240,-330,480,660,18),x,y,(.985,.98,.95),6,a,1,300)
        c.save(); c.translate(x,y); c.rotate(a); text(c,mn,0,-225,82,(.80,.25,.22),sh=0)
        q=sg(u,s_+.2,s_+.6)
        for r in range(5):
            w=cl(q*5-r); c.set_line_width(12); c.set_line_cap(1); c.set_source_rgb(.55,.63,.66); 
            if w>0: c.move_to(-190,-140+r*82); c.line_to(-190+210*w,-140+r*82); c.stroke(); text(c,"₹ ?",140,-122+r*82,46,(.25,.35,.38),w,sh=0)
        c.restore()
    # calculator
    solid(c,lambda c:rr(c,-150,-230,300,460,40),800,900,(.24,.30,.36),24,.08,1,220); c.save(); c.translate(800,900); c.rotate(.08); rr(c,-118,-196,236,90,14); c.set_source_rgb(.72,.86,.74); c.fill(); text(c,str((int(t*11)*7919)%900000+100000),0,-132,56,(.1,.2,.12),sh=0)
    hit=int(t*8)
    for k in range(12): xx=-84+(k%3)*84; yy=-62+(k//3)*76; dn=k==(hit*5)%12; rr(c,xx-32,yy-26+(5 if dn else 0),64,54,14); c.set_source_rgb(*(BRASS if dn else (.86,.90,.92))); c.fill()
    c.restore(); text(c,"BY HAND, EVERY MONTH",540,1290,78,INK,sg(u,.3,.5))
# ---- 9,10: keys fly on to the ring
def q9(c,t):
    st=CUT[9]; u=t-st; cx,r=540,235; cy=lp(-500,430,ob(sg(u,0,.4),1.3)); sw=.05*math.sin(u*4); glow(c,540,520,680,(.4,1,.7),.12+.14*sg(t,CUT[10],L[10]['b']))
    ring(c,cx,cy,r,36); when=[wt(9,"does")+.1,wt(9,"sum"),wt(9,"app")]; hit=[wt(10,"demat"),wt(10,"mutual"),wt(10,"bank")]
    src_=[(-300,300),(-300,1300),(540,2150),(1400,1250),(1400,200)]; idx=[0,1,2,3,4]
    show=[0,1,2]
    for i in (0,1,2):
        i2=i; a=math.pi/2+(1-i)*.62; rest=(1-i)*.34; col,ic,_=KEYS[i]; s_=when[i]; tx,ty=cx+r*math.cos(a),cy+r*math.sin(a); q=t-s_
        order={0:0,1:2,2:1}; 
        if q<0:
            k=io(sg(t,s_-.45,s_))
            if k>0: sx,sy=[(-300,300),(1400,1250),(1400,200)][i]; key(c,lp(sx,tx,k),lp(sy,ty,k)-160*math.sin(k*math.pi),rest+(1-k)*5,lp(2.2,1.6,k),col,ic)
        else:
            h=t-hit[i]; z=1.6*(1+.22*math.sin(sg(h,0,.45)*math.pi)); on_ring(c,cx,cy,r,a,rest+swing(q,1.8,3,.25)+sw+(swing(h,2,3,.16) if h>0 else 0),z,col,ic,36); spark(c,tx,ty,q/.35); spark(c,tx,ty,h/.4)
    b=wt(10,"balances")
    if t>b:
        for i in range(3):
            a=math.pi/2+(1-i)*.62; x0=cx+r*math.cos(a)-(1-i)*170; y0=cy+r*math.sin(a)+330
            for m in range(4):
                p=((t-b)*1.1+m*.25+i*.08)%1; 
                if (t-b)*1.1+m*.25>m*.25+p-.001: coin(c,lp(x0,540,p),lp(y0,1130,p*p),24*(1-.3*p),math.cos(p*9),BRASS)
    q=ob(sg(u,.1,.5)); c.save(); c.translate(540,1130); c.scale(q,q); fob(c,0,0,.02*math.sin(u*5),1.35,"INDmoney"); c.restore()
# ---- 11: carousel gold, property, loans
K11=[((.98,.78,.24),'gold',"GOLD"),(TEAL,'home',"PROPERTY"),(CORAL,'bank',"LOANS")]
def q11(c,t):
    ts=[CUT[11],wt(11,"property")-.12,wt(11,"loans")-.12]; pos=sum(io(sg(t,x-.12,x+.22)) for x in ts[1:]); cx,cy,r=540,95,430
    glow(c,540,900,640,mix(K11[int(pos)][0],K11[min(2,int(pos)+1)][0],pos%1),.28); ring(c,cx,cy,r,44)
    for i in sorted(range(3),key=lambda i:-abs(i-pos)):
        d=i-pos; a=math.pi/2-d*.62; sc=lp(1.25,2.05,io(max(0,1-abs(d)))); q=t-ts[i]; on_ring(c,cx,cy,r,a,-d*.42+(swing(q-.2,1.5,2.5,.12) if q>.2 else 0),sc,*K11[i][:2],44)
    i=round(pos); al=cl((1-abs(pos-i)*2)*1.3); text(c,K11[i][2],540,1290,112,mix(K11[i][0],(1,1,1),.35),al); text(c,"added by hand" if i<2 else "on the other side",540,1370,52,INK,al)
# ---- 12: one screen
def q12(c,t):
    st=CUT[12]; u=t-st; n=wt(12,"one number"); w=wt(12,"your net"); y=lp(2300,690,ob(sg(u,0,.5),1.0)); glow(c,540,690,660,(.4,1,.7),.24)
    def scr(c):
        text(c,"Net worth",0,-215,44,(.25,.38,.36),sh=0); parts=[(TEAL,.02),(VIO,.05),(ORG,.07),(BRASS,.86)]; a0=-math.pi/2; g=eo(sg(t,st+.35,n+.2)); 
        c.set_line_cap(0)
        for col,f in ((TEAL,.12),(VIO,.18),(ORG,.2),(BRASS,.5)): a1=a0+TAU*f*g; c.new_path(); c.arc(0,-35,96,a0,max(a0,a1-.04)); c.set_line_width(38); c.set_source_rgb(*col); c.stroke(); a0=a1
        z=1+.12*math.sin(sg(t,w,w+.4)*math.pi); c.save(); c.translate(0,165); c.scale(z,z); text(c,inr(1500000*eo(sg(t,n-.2,n+.5))),0,0,42,(.05,.30,.20),sh=0); c.restore(); text(c,"own − owe",0,222,32,(.40,.52,.50),sh=0)
    phone(c,540,y,1.45,.03*math.sin(t*1.6),scr); text(c,"ONE NUMBER",540,1310,104,BRASS,sg(t,n,n+.2)); text(c,"Illustration, not the real app screen",540,1385,36,MUT)
SC=[s0,s1,q2,q3,q4,q5,q6,q7,q8,q9,q9,q11,q12,fam,fin]
BG=make_bg('dark_green_honeycomb')
def frame(t,surf):
    c=cairo.Context(surf); c.set_source_surface(BG,0,0); c.paint(); i=max(k for k in range(15) if t>=CUT[k]); SC[i](c,min(t,DUR))
    q=1-sg(t,CUT[i],CUT[i]+.13)
    if i not in(0,5,10) and q>0: c.set_source_rgba(.85,1,.92,.28*q); c.paint()
    rr(c,40,96,330,58,29); c.set_source_rgba(0,.06,.04,.6); c.fill(); text(c,"Promotional video",205,136,32,INK,.95,b=False,sh=0)
    captions(c,t,L); surf.flush()
if __name__=='__main__':
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]: frame(float(a),s); s.write_to_png(f's7_{float(a):05.2f}.png')
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-tune','animation','-crf','17','-profile:v','high','-pix_fmt','yuv420p','-g','60','-threads','1',out],stdin=subprocess.PIPE)
        for f in range(a,b): frame(f/FPS,s); p.stdin.write(s.get_data())
        p.stdin.close(); sys.exit(p.wait())
