import cairo, math, json, sys, subprocess, random
W,H,FPS=1080,1920,30
D=json.load(open('time.json')); L=D['lines']; DUR=D['dur']; NF=round(DUR*FPS)
TAU=2*math.pi
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
sg=lambda t,a,b:cl((t-a)/(b-a))
io=lambda p:p*p*(3-2*p)
eo=lambda p:1-(1-p)**3
ob=lambda p,s=1.7:1+(s+1)*(p-1)**3+s*(p-1)**2
lp=lambda a,b,p:a+(b-a)*p
INK=(.95,.98,.95); MUT=(.66,.80,.73)
BRASS=(.96,.74,.28); BLUE=(.30,.62,.98); TEAL=(.16,.80,.66); CORAL=(.98,.42,.38); VIO=(.66,.50,.98); ORG=(1.,.58,.22); SIL=(.78,.83,.88)
def mul(c,k): return tuple(cl(v*k) for v in c)
def mix(a,b,p): return tuple(lp(x,y,p) for x,y in zip(a,b))
def font(c,s,b=True,fam="Poppins"):
    c.select_font_face(fam,0,1 if b else 0); c.set_font_size(s)
def text(c,s,x,y,size,col=INK,a=1,al='c',b=True,sh=.45):
    font(c,size,b); e=c.text_extents(s); X=x-(e.x_advance/2 if al=='c' else 0)
    if sh: c.move_to(X,y+size*.06); c.set_source_rgba(0,.06,.04,sh*a); c.show_text(s)
    c.move_to(X,y); c.set_source_rgba(*col,a); c.show_text(s); return e.x_advance
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def glow(c,x,y,r,col,a):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()
def lin(x0,y0,x1,y1,*st):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,col in st: g.add_color_stop_rgb(o,*col)
    return g
# ---------- background
def make_bg():
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    c.set_source_rgb(.047,.18,.137); c.paint(); c.set_source_rgb(.085,.25,.194); c.set_line_width(2); r=54
    for i in range(-1,16):
        for j in range(-1,24):
            x=i*r*1.5; y=j*r*math.sqrt(3)+(r*math.sqrt(3)/2 if i%2 else 0)
            for k in range(6): (c.move_to if k==0 else c.line_to)(x+r*math.cos(k*TAU/6),y+r*math.sin(k*TAU/6))
            c.close_path(); c.stroke()
    g=cairo.RadialGradient(540,820,200,540,900,1250); g.add_color_stop_rgba(0,.12,.42,.31,.55); g.add_color_stop_rgba(.5,.05,.2,.15,.1); g.add_color_stop_rgba(1,0,.05,.035,.8)
    c.set_source(g); c.paint(); return s
# ---------- icons, unit box about +-30
def icon(c,k,col):
    c.set_source_rgb(*col); c.set_line_width(6); c.set_line_cap(1); c.set_line_join(1)
    if k=='bank':
        c.move_to(-30,-8); c.line_to(0,-28); c.line_to(30,-8); c.close_path(); c.fill()
        for x in(-20,0,20): c.rectangle(x-4,-3,8,20)
        c.rectangle(-30,20,60,8); c.fill()
    elif k=='fund':
        c.move_to(0,0); c.arc(0,0,27,0,1.5*math.pi); c.close_path(); c.fill(); c.move_to(6,-6); c.arc(6,-6,27,-math.pi/2,0); c.close_path(); c.fill()
    elif k=='stock':
        for x,a,b,lo,hi in((-20,2,20,-6,28),(0,-12,10,-22,18),(20,-24,-4,-32,6)):
            c.rectangle(x-6,a,12,b-a); c.fill(); c.move_to(x,lo); c.line_to(x,hi); c.set_line_width(4); c.stroke()
    elif k=='epf':
        rr(c,-28,-14,56,38,7); c.fill(); c.set_line_width(6); rr(c,-11,-26,22,14,5); c.stroke()
        c.set_source_rgb(*mul(col,.0) if sum(col)>1.5 else (1,1,1)); c.rectangle(-28,1,56,4); c.fill()
    elif k=='home':
        c.move_to(-32,0); c.line_to(0,-30); c.line_to(32,0); c.close_path(); c.fill(); c.rectangle(-21,-2,42,28); c.fill()
        c.set_source_rgb(1,1,1) if sum(col)<1.5 else c.set_source_rgb(.4,.05,.05); c.rectangle(-6,8,12,18); c.fill()
    elif k=='gold':
        c.move_to(-28,18); c.line_to(-18,-14); c.line_to(18,-14); c.line_to(28,18); c.close_path(); c.fill()
def key_shape(c):
    c.new_path(); rr(c,-62,-24,124,150,56); c.new_sub_path(); c.arc_negative(0,6,17,TAU,0)
    c.new_sub_path(); rr(c,-17,120,34,190,9)
    for y,w,h in((222,34,20),(256,24,18),(286,38,20)): c.rectangle(14,y,w,h)
SPR={}
def key_sprite(col,ic):
    if (col,ic) in SPR: return SPR[(col,ic)]
    q=1.6; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(220*q),int(380*q)); c=cairo.Context(s); c.scale(q,q); c.translate(110,40)
    for i in range(9,0,-1):
        c.save(); c.translate(i*.8,i*.9); key_shape(c); c.set_source_rgb(*mul(col,.42+.012*(9-i))); c.fill(); c.restore()
    key_shape(c); c.set_source(lin(-62,-24,70,300,(0,mix(col,(1,1,1),.45)),(.3,col),(.62,mul(col,.82)),(.8,mix(col,(1,1,1),.18)),(1,mul(col,.7)))); c.fill_preserve(); c.set_source_rgba(1,1,1,.45); c.set_line_width(2); c.stroke()
    c.rectangle(-5,132,6,170); c.set_source_rgba(1,1,1,.4); c.fill()
    if ic:
        c.arc(0,72,41,0,TAU); c.set_source_rgb(1,.995,.97); c.fill(); c.arc(0,72,41,0,TAU); c.set_source_rgba(*mul(col,.5),.6); c.set_line_width(3); c.stroke()
        c.save(); c.translate(0,73); c.scale(.82,.82); icon(c,ic,mul(col,.62)); c.restore()
    s.flush(); SPR[(col,ic)]=(s,q); return SPR[(col,ic)]
def key(c,x,y,ang,sc,col,ic=None,a=1,shadow=True):
    s,q=key_sprite(col,ic)
    c.save(); c.translate(x,y); 
    c.rotate(ang); c.scale(sc,sc); c.translate(0,-6)
    if shadow:
        c.save(); c.translate(16,24); c.scale(1/q,1/q); c.set_source_rgba(0,.04,.03,.30*a); c.mask_surface(s,-110*q,-40*q); c.restore()
    c.scale(1/q,1/q); c.set_source_surface(s,-110*q,-40*q); c.paint_with_alpha(a) if a<1 else c.paint(); c.restore()
def ring(c,x,y,r,w=26,a0=0,a1=TAU,col=SIL):
    c.set_line_cap(1 if a1-a0<TAU-.01 else 0)
    for lw,cc in((w+6,mul(col,.28)),(w,None)):
        c.new_path(); c.arc(x,y,r,a0,a1); c.set_line_width(lw)
        c.set_source(lin(x-r,y-r,x+r,y+r,(0,(1,1,1)),(.3,col),(.55,mul(col,.6)),(.75,mix(col,(1,1,1),.6)),(1,mul(col,.5)))) if cc is None else c.set_source_rgb(*cc); c.stroke()
    c.new_path(); c.arc(x,y,r-w*.0+w*.22,a0,a1); c.set_line_width(3); c.set_source_rgba(1,1,1,.35); c.stroke()
def on_ring(c,x,y,r,ang,sw,sc,col,ic,w=26,a=1):
    """ang: position on ring (0=right, pi/2=bottom). key hangs from it, front arc drawn over"""
    kx,ky=x+r*math.cos(ang),y+r*math.sin(ang); key(c,kx,ky,sw,sc,col,ic,a)
    d=(17*sc+w*.45)/r; ring(c,x,y,r,w,ang-d,ang) if a>.6 else None
def fob(c,x,y,ang,sc,p=1):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc)
    c.set_line_width(9); c.set_source_rgb(.55,.6,.64); c.move_to(0,0); c.line_to(0,46); c.stroke()
    c.save(); c.translate(12,18); rr(c,-215,44,430,132,40); c.set_source_rgba(0,.04,.03,.35); c.fill(); c.restore()
    rr(c,-209,50,430,132,40); c.set_source_rgb(.55,.62,.58); c.fill()
    rr(c,-215,44,430,132,40); c.set_source(lin(-215,44,215,176,(0,(1,1,1)),(1,(.86,.93,.89)))); c.fill()
    c.arc(0,62,8,0,TAU); c.set_source_rgb(.3,.36,.34); c.fill()
    text(c,"INDmoney",0,137,74,(.03,.22,.15),sh=0); c.restore()
def padlock(c,x,y,ang,sc,col,ic,op=0,dust=0):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc)
    for lw,cc in((40,(.18,.22,.25)),(30,SIL)):
        c.set_line_width(lw); c.set_source_rgb(*cc); c.new_path(); c.move_to(-68,170); c.line_to(-68,70); c.arc(0,70,68,math.pi,0); c.line_to(68,170); c.stroke()
    for i in range(12,0,-2): rr(c,-130+i,150+i,260,220,36); c.set_source_rgb(*mul(col,.42)); c.fill()
    rr(c,-130,150,260,220,36); c.set_source(lin(-130,150,130,370,(0,mix(col,(1,1,1),.4)),(.45,col),(1,mul(col,.65)))); c.fill()
    c.arc(0,260,66,0,TAU); c.set_source_rgb(1,.995,.97); c.fill(); c.translate(0,262); c.scale(1.35,1.35); icon(c,ic,mul(col,.6)); c.restore()
def coin(c,x,y,r,sq=1,col=BRASS):
    c.save(); c.translate(x,y); c.save(); c.scale(max(.12,abs(sq)),1)
    c.arc(5,6,r,0,TAU); c.set_source_rgb(*mul(col,.5)); c.fill(); c.arc(0,0,r,0,TAU); c.set_source(lin(-r,-r,r,r,(0,mix(col,(1,1,1),.55)),(.5,col),(1,mul(col,.7)))); c.fill()
    c.arc(0,0,r*.77,0,TAU); c.set_source_rgba(*mul(col,.5),.8); c.set_line_width(3); c.stroke()
    font(c,r*1.15); e=c.text_extents("₹"); c.move_to(-e.x_advance/2,r*.4); c.set_source_rgb(*mul(col,.42)); c.show_text("₹"); c.restore(); c.restore()
def inr(n):
    s=str(int(round(n))); 
    if len(s)<=3: return "₹"+s
    h,t=s[:-3],s[-3:]; o=[]
    while h: o.insert(0,h[-2:]); h=h[:-2]
    return "₹"+",".join(o)+","+t
KEYS=[(BLUE,'stock',"STOCKS"),(VIO,'fund',"MUTUAL FUNDS"),(TEAL,'bank',"BANK ACCOUNTS"),(ORG,'epf',"EPF"),(CORAL,'home',"HOME LOAN")]
# word times
def wt(i,frag):
    l=L[i]; s=l['text']; k=s.lower().index(frag.lower()); return lp(l['a'],l['b'],k/len(s))
CUT=[0]+[L[i]['a']-.14 for i in range(1,7)]+[DUR+1]
def swing(t,f=1.1,d=.9,amp=.3): return amp*math.exp(-d*t)*math.cos(TAU*f*t)
# ---------- scenes
def s0(c,t):
    b=wt(0,"Your money"); u=t-b; cx,cy=540,470; z=1+.03*t
    c.save(); c.translate(540,800); c.scale(z,z); c.translate(-540,-800)
    cols=[BLUE,VIO,TEAL,ORG,CORAL]; sw=.10*math.sin(t*5.2)*math.exp(-.35*t)
    glow(c,cx,cy+120,620,(.4,.9,.6),.16)
    if u<0: # hook hanging the ring
        c.set_line_width(16); c.set_source_rgb(.5,.56,.6); c.move_to(cx,-100); c.line_to(cx,cy-245); c.stroke()
    c.save(); c.translate(cx,cy-230); c.rotate(sw*.6); c.translate(-cx,-cy+230)
    if u<0:
        ring(c,cx,cy,230,34)
        for i in (0,4,1,3,2):
            a=math.pi/2+(2-i)*.36; on_ring(c,cx,cy,230,a,(i-2)*.24*-1*-1*-1+sw*(1+.4*math.sin(i*2))+.05*math.sin(t*7+i),1.5,BRASS if i!=9 else 0,None,34)
    else:
        o=eo(sg(u,0,.35))*.55; ring(c,cx,cy,230,34,math.pi/2+o,math.pi/2+TAU-o)
        for i in range(5):
            a=math.pi/2+(2-i)*.36; vx=(i-2)*-430*-1; vx=-(2-i)*620+(300 if i==2 else 0); vy=-1050-150*(i%3)
            x=cx+230*math.cos(a)+vx*u; y=cy+230*math.sin(a)+vy*u+700*u*u
            key(c,x,y,(2-i)*.24+(2.3-i)*3.4*u,1.5+.35*u,mix(BRASS,cols[i],sg(u,0,.4)) if u>.4 else cols[i] if u>.2 else BRASS,KEYS[i][1] if u>.2 else None)
    c.restore(); c.restore()
    if u<0: 
        text(c,"HOUSE KEYS",540,1265,96); text(c,"1 key ring",540,1350,60,BRASS)
    else:
        p=ob(sg(u,0,.35)); c.save(); c.translate(540,1270); c.scale(p,p); text(c,"YOUR MONEY?",0,0,118,BRASS); c.restore()
def s1(c,t0):
    t=t0; g=wt(1,"And the EPF"); pan=io(sg(t,g-.18,g+.3))
    c.save(); c.translate(-1180*pan,0)
    # wire
    c.set_line_width(12); c.set_source_rgb(.5,.57,.6); c.move_to(-200,330); c.curve_to(300,390,700,390,1400,330); c.stroke()
    spec=[("bank",TEAL,'bank',215,330,"BANK"),("funds",VIO,'fund',540,640,"FUNDS"),("stocks",BLUE,'stock',865,330,"STOCKS")]
    starts=[L[1]['a']-.05,wt(1,"One app for funds")+.05,wt(1,"One app for stocks")+.05]
    for (w,col,ic,x,dy,lab),st in zip(spec,starts):
        u=t-st
        if u<0: continue
        p=ob(sg(u,0,.4),1.2); y=lp(-600,372+(dy-330),p); 
        if dy>330: c.set_line_width(8); c.set_source_rgb(.6,.66,.7); c.move_to(x,374); c.line_to(x,y+10); c.stroke()
        padlock(c,x,y,swing(u,1.3,1.4,.22),1.2,col,ic); text(c,lab,x,y+515,56,mix(col,(1,1,1),.35),sg(u,.1,.3))
    # EPF
    u=t-g; ex=1720
    if u>-.3:
        gone=wt(1,"Gone"); sh=18*math.sin(t*55)*(1-sg(t,gone+.0,gone+.45))*(t>gone)
        glow(c,ex,650,560,CORAL,.22*sg(t,gone,gone+.2)); padlock(c,ex+sh,235,.03*math.sin(t*3),1.75,ORG,'epf')
        text(c,"EPF",ex,1010,96,mix(ORG,(1,1,1),.25))
        rr(c,ex-370,1070,740,150,36); c.set_source_rgb(.97,.99,.97); c.fill(); bad=t>gone
        c.set_line_width(9); c.set_source_rgb(*(CORAL if bad else (.4,.55,.5))); rr(c,ex-370+sh,1070,740,150,36); c.stroke()
        n=int(sg(t,g+.1,gone-.1)*8)
        if not bad:
            for i in range(n): c.arc(ex-280+i*72,1145,17,0,TAU); c.set_source_rgb(.08,.25,.19); c.fill()
            if int(t*4)%2: c.rectangle(ex-300+n*72,1108,7,74); c.set_source_rgb(.08,.25,.19); c.fill()
        else: text(c,"Password?",ex+sh,1170,78,(.8,.2,.18),sh=0)
    c.restore()
def s2(c,t):
    st=L[2]['a']-.14; u=t-st; cx,cy=540,430; r=235
    d=L[2]['b']-st; p=ob(sg(u,0,.4),1.3); cyy=lp(-500,cy,p)
    snap=[.45+i*(d-.85)/4 for i in range(5)]
    glow(c,cx,cyy+80,680,(.4,1,.7),.10+.16*sg(u,.4,d)); sw=.05*math.sin(u*4)
    c.save(); z=1+.04*u; c.translate(540,700); c.scale(z,z); c.translate(-540,-700)
    ring(c,cx,cyy,r,36)
    order=(0,4,1,3,2); src=[(-300,300),(1400,200),(-300,1300),(1400,1250),(540,2150)]
    for n,i in enumerate(order):
        a=math.pi/2+(2-i)*.46; q=u-snap[n]; col,ic,_=KEYS[i]; rest=(i-2)*.36*-1*-1
        rest=(2-i)*.27
        tx,ty=cx+r*math.cos(a),cyy+r*math.sin(a)
        if q<0:
            k=io(sg(u,snap[n]-.42,snap[n]))
            if k>0: sx,sy=src[n]; key(c,lp(sx,tx,k),lp(sy,ty,k)-160*math.sin(k*math.pi),rest+(1-k)*5,lp(2.2,1.42,k),col,ic)
        else:
            on_ring(c,cx,cyy,r,a,rest+swing(q,1.8,3,.25)+sw,1.42,col,ic,36)
            if q<.28:
                for m in range(8):
                    an=m*TAU/8+.2; f=q/.28; c.set_line_width(7*(1-f)+1); c.set_line_cap(1); c.set_source_rgba(1,.95,.7,1-f); c.move_to(tx+lp(30,80,f)*math.cos(an),ty+lp(30,80,f)*math.sin(an)); c.line_to(tx+lp(50,150,f)*math.cos(an),ty+lp(50,150,f)*math.sin(an)); c.stroke()
    c.restore()
    q=ob(sg(u,.1,.5)); c.save(); c.translate(540,1130); c.scale(q,q); fob(c,0,0,.02*math.sin(u*5),1.35); c.restore()
def s3(c,t):
    f=["Stocks","mutual","bank","EPF","even"]; ts=[wt(3,x)-.12 for x in f]; st=CUT[3]; cx,cy=540,95; r=430
    pos=0
    for i in range(1,5): pos+=io(sg(t,ts[i]-.12,ts[i]+.2))
    glow(c,540,900,640,mix(KEYS[int(pos)][0],KEYS[min(4,int(pos)+1)][0],pos%1),.30)
    ring(c,cx,cy,r,44)
    idx=sorted(range(5),key=lambda i:-abs(i-pos))
    for i in idx:
        d=i-pos
        if abs(d)>2.4: continue
        a=math.pi/2-d*.62; f1=max(0,1-abs(d)); sc=lp(1.25,2.05,io(f1)); col,ic,lab=KEYS[i]
        q=t-ts[i]; on_ring(c,cx,cy,r,a,-d*.42+(swing(q-.2,1.5,2.5,.12) if q>.2 else 0),sc,col,ic,44)
    i=round(pos); q=1-abs(pos-i)*2; col=KEYS[i][0]; lab=KEYS[i][2]
    text(c,lab,540,1330,100 if len(lab)<13 else 92,mix(col,(1,1,1),.4),cl(q*1.3))
def s4(c,t):
    st=CUT[4]; m=wt(4,"minus"); n=wt(4,"That one"); nw=wt(4,"your net"); u=t-st
    # scale-like glass jar
    jx,jy,jw,jh=250,430,580,700
    rng=random.Random(4); cols=8; coins=[]
    for k in range(48): row,cc=divmod(k,cols); coins.append((jx+58+cc*66+(row%2)*8,jy+jh-52-row*62))
    out=set(range(32,48)); e=sg(t,m-.05,n-.1)
    glow(c,540,800,640,BRASS,.12+.22*sg(t,n,nw+.3))
    rr(c,jx,jy,jw,jh,70); c.set_source_rgba(.75,1,.9,.10); c.fill()
    for k,(x,y) in enumerate(coins):
        t0=st+.0+k*.021; q=sg(t,t0,t0+.34)
        if q<=0: continue
        yy=lp(-120,y,q*q); 
        if q>=1: yy=y-14*abs(math.sin(sg(t,t0+.34,t0+.55)*math.pi))
        xx=x; col=BRASS; sq=math.cos((1-q)*6)
        if k in out:
            s0_=m+.1+(47-k)*.028; g=sg(t,s0_,s0_+.5); col=mix(BRASS,CORAL,sg(t,m-.1,m+.1))
            if g>=1: continue
            if g>0: G=io(g); xx=lp(x,935,G); yy=lp(y,820,G)-420*math.sin(G*math.pi)*(1-.3*G); sq=math.cos(G*7)
        coin(c,xx,yy,33,sq,col)
    rr(c,jx,jy,jw,jh,70); c.set_line_width(12); c.set_source_rgba(.85,1,.94,.75); c.stroke()
    rr(c,jx-24,jy-34,jw+48,52,24); c.set_source_rgba(.85,1,.94,.32); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(.85,1,.94,.8); c.stroke()
    c.set_line_width(16); c.set_line_cap(1); c.set_source_rgba(1,1,1,.35); c.move_to(jx+42,jy+110); c.line_to(jx+42,jy+440); c.stroke()
    # home-loan key takes its share
    k=eo(sg(t,m-.15,m+.2))
    if k>0: key(c,lp(1300,935,k),730,.10*math.sin(t*6),1.25,CORAL,'home')
    v=1850000*eo(sg(t,st+.1,m-.25)); v-=610000*io(sg(t,m+.1,n)); 
    text(c,"Example",540,235,40,MUT); lab="WHAT YOU OWN" if t<m-.05 else "MINUS WHAT YOU OWE" if t<n else "NET WORTH"
    col=INK if t<m-.05 else mix(CORAL,(1,1,1),.35) if t<n else BRASS
    text(c,lab,540,320,64,col); pp=1+.12*math.sin(sg(t,nw,nw+.35)*math.pi)
    c.save(); c.translate(540,1290); c.scale(pp,pp); text(c,inr(v),0,0,132,col); c.restore()
def s5(c,t):
    st=CUT[5]; u=t-st; g=wt(5,"your whole"); d=wt(5,"adds")
    # house
    q=eo(sg(u,.0,.5)); hy=lp(1500,0,q); c.save(); c.translate(0,hy); 
    glow(c,540,760,600,(1,.85,.45),.10+.2*sg(t,g,d+.2))
    c.save(); c.translate(14,18); c.set_source_rgba(0,.04,.03,.4); c.move_to(80,610); c.line_to(540,290); c.line_to(1000,610); c.line_to(900,610); c.line_to(900,1200); c.line_to(180,1200); c.line_to(180,610); c.close_path(); c.fill(); c.restore()
    c.rectangle(180,590,720,610); c.set_source(lin(180,590,900,1200,(0,(.98,.95,.86)),(1,(.90,.83,.68)))); c.fill()
    c.move_to(60,620); c.line_to(540,280); c.line_to(1020,620); c.close_path(); c.set_source(lin(60,300,1020,620,(0,(.93,.46,.32)),(1,(.74,.28,.22)))); c.fill()
    c.rectangle(130,1200,820,26); c.set_source_rgb(.35,.5,.42); c.fill(); c.restore()
    c.save(); c.translate(0,hy)
    rail=700; c.set_line_width(20); c.set_line_cap(1); c.set_source_rgb(.42,.28,.18); c.move_to(240,rail); c.line_to(840,rail); c.stroke()
    fam=[(540,BLUE,VIO,0,"You"),(320,TEAL,ORG,1,"Partner"),(760,BRASS,CORAL,2,"Parents")]
    for x,c1,c2,k,nm in fam:
        q=u-.35 if k==0 else t-g-.05-(k-1)*.3
        if q<0: continue
        y=lp(-700,rail+70,ob(sg(q,0,.4),1.2)); sw=swing(q,1.4,1.6,.2)
        c.save(); c.translate(x,y-70); c.rotate(sw*.6); c.translate(-x,-y+70); ring(c,x,y,70,18)
        for a,col,rs in((.55,c1,-.24),(-.55,c2,.24)): on_ring(c,x,y,70,math.pi/2+a*.7,-rs,.82,col,None,18)
        c.restore(); text(c,nm,x,1165,50,(.20,.24,.18),sg(q,.2,.4),sh=0)
    c.restore()
    # toggle
    k=io(sg(t,g-.35,g-.05)); rr(c,240,1262,600,110,55); c.set_source_rgb(.03,.12,.09); c.fill()
    rr(c,lp(250,540,k),1272,290,90,45); c.set_source_rgb(*mix(INK,(.35,.92,.62),k)); c.fill()
    text(c,"Personal",395,1332,46,mix((.05,.2,.14),MUT,k),sh=0); text(c,"Family",685,1332,46,mix(MUT,(.05,.2,.14),k),sh=0)
def s6(c,t):
    st=CUT[6]; u=t-st; b=wt(6,"IND"); cx=540; k=io(sg(t,b-.25,b+.15)); cy=lp(520,400,k); r=lp(250,200,k)
    glow(c,540,560,700,(.45,1,.7),.24)
    for i in range(12):
        an=i*TAU/12+t*.12; c.move_to(540,560); c.line_to(540+1300*math.cos(an),560+1300*math.sin(an)); c.line_to(540+1300*math.cos(an+.2),560+1300*math.sin(an+.2)); c.close_path(); c.set_source_rgba(.6,1,.8,.035); c.fill()
    ring(c,cx,cy,r,32); sw=.09*math.sin(t*3.6)*math.exp(-.15*u)+swing(u,1.2,1.5,.16); s=lp(1.42,1.05,k)
    for i in (0,4,1,3,2):
        a=math.pi/2+(2-i)*.46; on_ring(c,cx,cy,r,a,(2-i)*.27+sw*(1+.2*math.sin(i*3)),s,*KEYS[i][:2],32)
    if t<b-.1:
        p=ob(sg(t,L[6]['a']+.35,L[6]['a']+.75)) if t>L[6]['a']+.35 else 0
        if p>0: c.save(); c.translate(540,1270); c.rotate(-.05); c.scale(p,p); rr(c,-400,-95,800,160,40); c.set_source_rgb(*BRASS); c.fill(); text(c,"TRACKING: ₹0",0,14,92,(.12,.14,.05),sh=0); c.restore()
    else:
        p=ob(sg(t,b-.1,b+.3)); c.save(); c.translate(540,905); c.scale(p,p); fob(c,0,0,.015*math.sin(t*4),1.55); c.restore()
        a=sg(t,b+.2,b+.5)
        ls=["Investments in the securities market are","subject to market risks. Read all the related","documents carefully before investing."]
        for i,l in enumerate(ls): text(c,l,540,1262+i*46,37,INK,a,b=False)
        text(c,"INDstocks Pvt Ltd · SEBI Reg. No. INZ000305337",540,1406,31,MUT,a,b=False)
SC=[s0,s1,s2,s3,s4,s5,s6]
def captions(c,t):
    for i,l in enumerate(L):
        if not(l['a']-.05<=t<=l['b']+.22): continue
        s=l['text']; words=s.split(); groups=[]; cur=[]; k=0
        for w in words:
            cur.append((w,lp(l['a'],l['b'],k/len(s)))); k+=len(w)+1
            if w[-1] in '.?,' and len(cur)>=2 or len(' '.join(x[0] for x in cur))>=20: groups.append(cur); cur=[]
        if cur: groups.append(cur) if len(cur)>1 or not groups else groups[-1].append(cur[0])
        g=[g for g in groups if g[0][1]<=t+.05]
        g=(g or groups[:1])[-1]; font(c,62); sp=17
        ws=[c.text_extents(w).x_advance for w,_ in g]; tot=sum(ws)+sp*(len(g)-1); z=min(1,930/tot); size=62*z; x=540-tot*z/2; y=1505
        for (w,s0_),wd in zip(g,ws):
            font(c,size); c.move_to(x,y); c.text_path(w); c.set_source_rgba(0,.07,.05,.95); c.set_line_width(13); c.set_line_join(1); c.stroke_preserve()
            on=t>=s0_-.03; c.set_source_rgb(*((1,1,1) if on else (.55,.68,.61))); c.fill(); x+=(wd+sp)*z
        return
BG=make_bg()
def frame(t,surf):
    c=cairo.Context(surf); c.set_source_surface(BG,0,0); c.paint()
    i=max(k for k in range(7) if t>=CUT[k]); SC[i](c,min(t,DUR))
    q=1-sg(t,CUT[i],CUT[i]+.13)
    if i and q>0: c.set_source_rgba(.85,1,.92,.30*q); c.paint()
    rr(c,40,96,330,58,29); c.set_source_rgba(0,.06,.04,.6); c.fill(); text(c,"Promotional video",205,136,32,INK,.95,b=False,sh=0)
    captions(c,t); surf.flush()
if __name__=='__main__':
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H)
    if sys.argv[1]=='still':
        for a in sys.argv[2:]:
            frame(float(a),s); s.write_to_png(f'st_{float(a):05.2f}.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-tune','animation','-crf','17','-profile:v','high','-pix_fmt','yuv420p','-g','60','-threads','1',out],stdin=subprocess.PIPE)
        for f in range(a,b): frame(f/FPS,s); p.stdin.write(s.get_data())
        p.stdin.close(); sys.exit(p.wait())
