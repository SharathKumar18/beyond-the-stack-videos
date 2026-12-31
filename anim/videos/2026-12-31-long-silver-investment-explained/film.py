"""LONG-018 LF20 film: Silver Investment Explained: Industrial Demand, Price Volatility and Key Risks.
Format: 7. Live calculation (start with one number, ₹1,00,000 of silver, and test what changes it).
Main object: a glass jar of silver coins (430 g, what ₹1 lakh bought on 30 Dec 2025).
Lead metaphor: one rope, two teams: factories pull one end, savers and traders the other; the price is the knot.
python3 film.py sheet OUT.png [step] | python3 film.py scenes OUT.png [a b] | python3 film.py video OUT.mp4 [audio]"""
import os,sys,json,math,random; os.environ['FULLFRAME_WIDE']='1'
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ.get('SKILL','/root/work/skill'))
from engine.fullframe import *
PL=[hexc(v) for v in PALETTES['teal']]
TLF=os.environ.get('TIMING',os.path.join(HERE,'voice','lines.json'))
TL=json.load(open(TLF)); LN,WD,END=TL['lines'],TL['words'],TL['total']; L=[l[0] for l in LN]; E=[l[1] for l in LN]
def w(l,k): return WD[l][max(-len(WD[l]),min(k,len(WD[l])-1))][1]
CX=W/2; RD,RDD=(1,.42,.36),(.30,.05,.06)
FLOOR=hexc('06222A'); SEA=hexc('2A7F78'); SEAD=hexc('134A4B'); NIGHT=hexc('0A2A30')
SIL=hexc('D9E1E6'); SIL2=hexc('B4C0C8'); SIL3=hexc('7D8B95'); SILD=hexc('4E5A63')
GLS=(.85,.95,1.0); GRN=hexc('8FCB8A'); GOLD=hexc('E8B84A'); GOLD2=hexc('B98A2A'); CELL=hexc('1F3B66'); CELL2=hexc('2D5590')
ROPE=hexc('C9A46A'); ROPE2=hexc('9A7A45'); COP=hexc('C8743F'); STEEL=hexc('E6E9EA')
def cap(c,s,x,y,size=56,a=1,col=(1,1,1)): txt(c,s,x,y,size,col,'Inter Display',True,sh=4 if col[0]>.5 else 0,a=a)
def tag(c,s,x,y,size=44,col=DK,fc=AM,a=1): font(c,'Inter Display',size,True); q=tw(c,s)+44; box(c,x-q/2,y-size*1.05,q,size*1.5,fc,16,a); txt(c,s,x,y,size,col,'Inter Display',True,a=a)
def word(c,s,x,y,size,t,at,col=AM,side=DK,rot=0): big(c,s,x,y,size,col,side,p=seg(t,at-.05,at+.2),rot=rot)
def bg(c,k=0,floor=True,fy=900):
    grad(c,PL)
    if floor: c.rectangle(0,fy,W,H-fy); fill(c,FLOOR)
def cream(c): blit(c,CREAM)
def drop(t,at,h=700): u=seg(t,at-.3,at); return -h*(1-u*u)
# ---------------- objects ----------------
def scoin(c,x,y,r,a=1,tilt=1.0,mark=True):
    """silver coin, tilt<1 squashes vertically (seen at an angle)"""
    c.save(); c.translate(x,y); c.scale(1,tilt)
    if tilt<.9: c.new_path(); c.arc(0,r*.18/tilt,r,0,TAU); fill(c,SIL3,a)
    c.new_path(); c.arc(0,0,r,0,TAU); fill(c,SIL2,a); c.new_path(); c.arc(0,0,r*.86,0,TAU); fill(c,SIL,a)
    c.new_path(); c.arc(-r*.25,-r*.25,r*.45,0,TAU); fill(c,(1,1,1),.25*a)
    if mark: c.new_path(); c.arc(0,0,r*.62,0,TAU); c.set_source_rgba(*SIL3,a*.8); c.set_line_width(max(2,r*.06)); c.stroke()
    c.restore()
def coinstack(c,x,base,n,r,a=1):
    for i in range(n): scoin(c,x,base-i*r*.22,r,a,tilt=.32,mark=False)
def silverjar(c,x,base,s=1,fillp=1,k=0,lab=None,a=1,crack=0):
    """glass jar with silver coins; ~520 px tall at s=1, base centre at x,base"""
    c.save(); c.translate(x,base); s=s*1.25; c.scale(s,s)
    rr(c,-170,-470,340,470,46); c.set_source_rgba(*GLS,.14*a); c.fill()
    n=int(26*cl(fillp)); rnd=random.Random(5)
    for i in range(n):
        row,col=divmod(i,4); xx=-105+col*70+(row%2)*18+rnd.uniform(-6,6); yy=-50-row*58
        scoin(c,xx,yy,40,a,tilt=.45+.1*rnd.random(),mark=False)
    rr(c,-170,-470,340,470,46); c.set_source_rgba(*GLS,.75*a); c.set_line_width(8); c.stroke()
    line(c,[(-120,-420),(-120,-120)],(1,1,1),10,a=.35*a)
    box(c,-150,-540,300,70,SILD,14,a); box(c,-150,-540,300,22,SIL3,10,a)
    if lab: box(c,-110,-300,220,96,PAP,10,.95*a); txt(c,lab,0,-232,58,DK,'Anton',False,a=a)
    if crack>0: line(c,[(60,-470),(20,-380),(70,-300),(30,-210)][:max(2,int(2+2*crack))],(1,1,1),6,a=a)
    c.restore()
def kilobar(c,x,y,s,lab=None,a=1):
    c.save(); c.translate(x,y); c.scale(s*1.5,s*1.5)
    poly(c,[(-170,40),(170,40),(130,-40),(-130,-40)],SIL2,a); poly(c,[(-130,-40),(130,-40),(110,-70),(-110,-70)],SIL,a)
    line(c,[(-90,-55),(60,-55)],(1,1,1),6,a=.5*a)
    if lab: txt(c,lab,0,22,40,SILD,'Anton',False,a=a)
    c.restore()
def factory(c,x,base,s,k=0,a=1,col=None):
    col=col or hexc('C9D6D8'); c.save(); c.translate(x,base); c.scale(s,s)
    box(c,-200,-220,400,220,col,6,a); poly(c,[(-200,-220),(-200,-320),(-100,-220)],col,a); poly(c,[(-100,-220),(-100,-320),(0,-220)],col,a); poly(c,[(0,-220),(0,-320),(100,-220)],col,a)
    box(c,120,-400,50,200,SIL3,4,a)
    for q in range(3):
        u=(k*.5+q/3)%1; c.new_path(); c.arc(145+20*u,-420-140*u,26+30*u,0,TAU); fill(c,(1,1,1),.35*(1-u)*a)
    for q in range(3): box(c,-160+q*110,-150,70,60,hexc('FFD27A'),4,a)
    box(c,-40,-90,80,90,SILD,4,a); c.restore()
def vault(c,x,base,s,a=1,openp=0):
    c.save(); c.translate(x,base); c.scale(s,s); box(c,-190,-360,380,360,SIL3,20,a); box(c,-160,-330,320,300,SILD,14,a)
    for q in range(3):
        for r in range(2): kilobar(c,-90+q*90,-80-r*70,.3,a=a)
    if openp<1:
        c.save(); c.translate(-160,0); c.scale(1-openp*.85,1); box(c,0,-330,320,300,SIL2,14,a); c.new_path(); c.arc(160,-180,60,0,TAU); c.set_source_rgba(*SILD,a); c.set_line_width(12); c.stroke()
        for q in range(4): an=q*TAU/4+openp*3; line(c,[(160,-180),(160+60*math.cos(an),-180+60*math.sin(an))],SILD,8,a=a)
        c.restore()
    c.restore()
def screen(c,x,y,s,pts,p=1,a=1,col=None):
    """trading screen with a jagged line"""
    col=col or AM; c.save(); c.translate(x,y); c.scale(s,s); box(c,-180,-130,360,240,hexc('0E1A20'),14,a); box(c,-20,110,40,50,SIL3,0,a); box(c,-90,155,180,20,SIL3,6,a)
    n=len(pts); m=max(2,int(n*cl(p)))
    line(c,[(-150+300*i/(n-1),60-160*v) for i,v in enumerate(pts[:m])],col,8,a=a); c.restore()
def solarpanel(c,x,y,s,silverp=1,k=0,a=1,thin=1.0,copper=0,tilt=0):
    """solar panel 3x4 cells with silver finger lines"""
    c.save(); c.translate(x,y); c.rotate(tilt); c.scale(s,s); box(c,-330,-230,660,460,SIL3,14,a)
    for r in range(3):
        for q in range(4):
            cx_=-315+q*160; cy_=-215+r*148; box(c,cx_,cy_,150,138,CELL if (r+q)%2 else CELL2,4,a)
            for f in range(6):
                fy=cy_+14+f*22; u=cl(silverp*24-(r*4+q))
                if u>0: line(c,[(cx_+6,fy),(cx_+6+138*u,fy)],COP if (copper and f%2==0) else SIL,max(1.5,4*thin),a=a)
            line(c,[(cx_+50,cy_+4),(cx_+50,cy_+134)],SIL,6*thin,a=a*cl(silverp*2)); line(c,[(cx_+100,cy_+4),(cx_+100,cy_+134)],SIL,6*thin,a=a*cl(silverp*2))
    c.new_path(); c.move_to(-330+((k*260)%900)-200,-230); c.rel_line_to(120,0); c.rel_line_to(-140,460); c.rel_line_to(-120,0); c.close_path(); fill(c,(1,1,1),.08*a)
    c.restore()
def car(c,x,base,s,a=1,col=None):
    col=col or hexc('E07A5F'); c.save(); c.translate(x,base); c.scale(s,s)
    poly(c,[(-200,-50),(-170,-110),(-80,-120),(-40,-180),(90,-180),(140,-120),(200,-105),(210,-50)],col,a)
    box(c,-30,-170,60,48,hexc('BFE3EA'),6,a); box(c,40,-170,80,48,hexc('BFE3EA'),6,a)
    for q in (-120,130): c.new_path(); c.arc(q,-40,44,0,TAU); fill(c,hexc('20262B'),a); c.new_path(); c.arc(q,-40,18,0,TAU); fill(c,SIL,a)
    c.restore()
def phonedev(c,x,y,s,a=1,glowp=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-90,-170,180,340,hexc('1B2329'),26,a); box(c,-76,-150,152,300,hexc('4FB3B0'),16,a*glowp)
    for q in range(3): box(c,-50,-110+q*70,100,40,(1,1,1),8,.35*a*glowp)
    c.restore()
def chip(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-80,-80,160,160,hexc('20303A'),10,a)
    for q in range(5):
        for sd in (-1,1): line(c,[(-60+q*30,sd*80),(-60+q*30,sd*110)],SIL,8,a=a); line(c,[(sd*80,-60+q*30),(sd*110,-60+q*30)],SIL,8,a=a)
    box(c,-40,-40,80,80,SIL3,6,a); c.restore()
def rope(c,x0,x1,y,knot,k=0,a=1,sag=12,teams=True,lf=1,rf=1,labs=True):
    """tug of war rope from x0 to x1; knot in 0..1 is the price marker"""
    lf=max(lf,.001); rf=max(rf,.001)
    pts=[(x0+(x1-x0)*i/40,y+sag*math.sin(math.pi*i/40)+3*math.sin(k*6+i*.5)) for i in range(41)]
    line(c,pts,ROPE2,34,a=a); line(c,pts,ROPE,24,a=a)
    for i in range(0,41,2): line(c,[(pts[i][0]-6,pts[i][1]-6),(pts[i][0]+6,pts[i][1]+6)],ROPE2,3,a=.6*a)
    kx=x0+(x1-x0)*knot; ky=y+sag*math.sin(math.pi*knot)
    c.new_path(); c.arc(kx,ky,50,0,TAU); fill(c,AM,a); txt(c,'₹',kx,ky+20,58,DK,'Inter Display',True,a=a)
    if teams:
        factory(c,x0-130,y+260,.95*lf,k,a)
        c.save(); c.translate(x1+150,y+260); c.scale(rf,rf); vault(c,0,0,.75,a); screen(c,10,-430,.75,[.2,.6,.3,.9,.1,.7,.4],1,a); c.restore()
        if labs: cap(c,'factories',x0-130,y+330,48,a); cap(c,'savers and traders',x1+110,y+330,48,a)
def pool(c,x,base,wd,depth,splash=0,a=1):
    c.new_path(); c.save(); c.translate(x,base); c.scale(wd/2,depth); c.arc(0,0,1,0,math.pi); c.restore(); fill(c,hexc('7FC8D8'),a)
    c.save(); c.translate(x,base); c.scale(wd/2,depth*.25); c.new_path(); c.arc(0,0,1,0,TAU); c.restore(); fill(c,hexc('A9E0EA'),a)
    if splash>0:
        h=splash
        for q in range(-4,5): c.new_path(); c.arc(x+q*wd*.06*h*1.6,base-h*(180-abs(q)*30)*(1-abs(q)/6),12+6*(4-abs(q))/4,0,TAU); fill(c,hexc('CFF0F5'),a*min(1,h*1.5))
def gate(c,x,base,s,up=0,a=1,lab='15%'):
    c.save(); c.translate(x,base); c.scale(s,s); box(c,-220,-260,60,260,SIL3,6,a); box(c,-230,-280,80,40,RD,6,a)
    c.save(); c.translate(-190,-200); c.rotate(-1.2*up)
    for q in range(8): box(c,q*55,-20,55,40,RD if q%2==0 else (1,1,1),2,a)
    c.restore()
    if lab: tag(c,lab,-190,-310,52,a=a)
    c.restore()
def pendulum(c,x,y,ln,ang,a=1):
    bx=x+ln*math.sin(ang); by=y+ln*math.cos(ang); line(c,[(x,y),(bx,by)],SIL3,8,a=a); c.new_path(); c.arc(x,y,14,0,TAU); fill(c,SILD,a); silverjar(c,bx,by+330,.62,1,0,a=a)
def calendar(c,x,y,s,top,big_,col=RD,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-150,-170,300,340,PAP,18,a); box(c,-150,-170,300,90,col,18,a); box(c,-150,-110,300,30,col,0,a); txt(c,top,0,-112,40,(1,1,1),'Inter Display',True,a=a); txt(c,big_,0,80,130,DK,'Anton',False,a=a)
    for q in (-90,90): box(c,q-10,-196,20,52,DK,8,a)
    c.restore()
def pricetag(c,x,y,s,txt_,col=AM,rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); font(c,'Anton',70); q=tw(c,txt_)+90
    poly(c,[(-q/2,-60),(q/2-40,-60),(q/2+20,0),(q/2-40,60),(-q/2,60)],col,a); c.new_path(); c.arc(q/2-30,0,12,0,TAU); fill(c,DK,a); txt(c,txt_,-20,26,70,DK,'Anton',False,a=a); c.restore()
def arrow(c,x0,y0,x1,y1,col,wd=14,a=1,head=34):
    line(c,[(x0,y0),(x1,y1)],col,wd,a); an=math.atan2(y1-y0,x1-x0)
    poly(c,[(x1+head*math.cos(an),y1+head*math.sin(an)),(x1+head*.8*math.cos(an+2.2),y1+head*.8*math.sin(an+2.2)),(x1+head*.8*math.cos(an-2.2),y1+head*.8*math.sin(an-2.2))],col,a)
def coin(c,x,y,r=30,a=1,col=None):
    col=col or AM; c.new_path(); c.arc(x,y,r,0,TAU); fill(c,col,a); c.new_path(); c.arc(x,y,r*.72,0,TAU); c.set_source_rgba(*[v*.7 for v in col],a); c.set_line_width(4); c.stroke(); txt(c,'₹',x,y+r*.36,r,DK,'Inter Display',True,a=a)
def note(c,x,y,s,val='500',rot=0,a=1):
    cols={'500':('B9B6A4','A3A08C'),'100':('B7A8D0','9C8DBA'),'200':('F2C46B','DCA84E'),'50':('8FD0D6','6DB6BE')}[val]
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-120,-55,240,110,hexc(cols[0]),8,a); box(c,-104,-41,208,82,hexc(cols[1]),6,a); c.new_path(); c.arc(-50,0,26,0,TAU); fill(c,(1,1,1),.4*a); txt(c,'₹'+val,40,14,38,hexc('3C3A30'),'Anton',False,a=a); c.restore()
def goldbar(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-170,40),(170,40),(130,-40),(-130,-40)],GOLD2,a); poly(c,[(-130,-40),(130,-40),(110,-70),(-110,-70)],GOLD,a); c.restore()
def wallet(c,x,y,s,a=1): c.save(); c.translate(x,y); c.scale(s,s); box(c,-150,-100,300,200,hexc('6B4B3A'),22,a); box(c,40,-40,130,80,hexc('8A6A55'),16,a); c.new_path(); c.arc(90,0,14,0,TAU); fill(c,AM,a); c.restore()
def ringbox(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-110,-30,220,120,hexc('7A2E3A'),16,a); box(c,-110,-110,220,80,hexc('9A3E4A'),16,a); c.new_path(); c.arc(0,-60,44,0,TAU); c.set_source_rgba(*GOLD,a); c.set_line_width(14); c.stroke(); c.restore()
# MCX path, only published points: 30 Dec 2025, Jan 2026 record, 5 Nov 2026 retail ~2.10L (shown faint), 23 Dec 2026
PATH=[(0,2.32486),(1,4.20048),(10.2,2.10),(11.75,1.4559)]
def pathchart(c,x0,y0,wd,ht,p,lo=1.0,hi=4.5,col=AM,dots=True,a=1,labels=True):
    line(c,[(x0,y0),(x0+wd,y0)],(1,1,1),3,a=.5*a); line(c,[(x0,y0),(x0,y0-ht)],(1,1,1),3,a=.5*a)
    pts=[(x0+wd*m/12,y0-ht*(v-lo)/(hi-lo)) for m,v in PATH]
    if labels:
        for m,lb in ((0,'DEC 2025'),(6,'JUN'),(11.75,'DEC 2026')): txt(c,lb,x0+wd*m/12,y0+56,38,(1,1,1),'Inter Display',True,a=.85*a)
    tot=sum(math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)); d=tot*cl(p); out=[pts[0]]
    for i in range(len(pts)-1):
        sd=math.dist(pts[i],pts[i+1])
        if d>=sd: out.append(pts[i+1]); d-=sd
        else: f=d/sd; out.append((pts[i][0]+(pts[i+1][0]-pts[i][0])*f,pts[i][1]+(pts[i+1][1]-pts[i][1])*f)); break
    line(c,out,col,10,a=a)
    if dots:
        for q in out[:-1]+([out[-1]] if p>=1 else []): c.new_path(); c.arc(*q,14,0,TAU); fill(c,(1,1,1),a)
    return pts,out
# ---------------- scenes ----------------
def s0(c,t,k):  # one lakh of silver, last December
    bg(c,k); u=eb(seg(k,.0,.5)); c.save(); camera(c,1.0+.03*k,700,820)
    silverjar(c,640,940,1.05*u+.001,seg(k,.1,1.6),k,lab='₹1 LAKH')
    calendar(c,1380,470,1.1,'DECEMBER','2025',SEAD); c.restore()
    big(c,'₹1,00,000',1380,860,96,AM,DK,p=seg(t,w(0,1)-.1,w(0,2)+.2))
def s1(c,t,k):  # worth 1.8 lakh, today 62,600
    bg(c,k); a1=w(1,6); a2=w(1,-2); u2=seg(t,a2-.2,a2+.4)
    s=.95+.25*eo(seg(t,a1-.2,a1+.3))-.5*eo(u2); silverjar(c,520,960,s,1,k)
    if t<a2-.1: big(c,'₹1,80,000',1300,480,150,GRN,DK,p=seg(t,a1-.1,a1+.2)); cap(c,'a month later',1300,640,54,seg(t,w(1,0),w(1,3)))
    else: big(c,'₹62,600',1300,480,170,RD,RDD,p=seg(t,a2-.1,a2+.2)); cap(c,'today',1300,660,58,seg(t,a2,a2+.3))
def s2(c,t,k):  # same coins, same jar, nobody touched
    bg(c,k); silverjar(c,CX,960,1.0,1,k)
    for i,(s_,x) in enumerate((('SAME COINS',420),('SAME JAR',1500))): cap(c,s_,x,420,64,seg(t,w(2,i*2),w(2,i*2)+.3))
    u=seg(t,w(2,4),w(2,5)+.3); c.save(); c.translate(1480,700); c.scale(.6+.4*eb(u),.6+.4*eb(u))
    if u>0: c.new_path(); c.arc(0,0,110,0,TAU); c.set_source_rgba(*RD,u); c.set_line_width(18); c.stroke(); line(c,[(-78,-78),(78,78)],RD,18,a=u); cap(c,'untouched',0,190,48,u)
    c.restore()
def s3(c,t,k):  # what moves a metal this much, this fast
    bg(c,k); sw=.5*math.sin(k*3.2)*eo(seg(k,.2,1.0)); pendulum(c,CX,130,420,sw)
    word(c,'THIS MUCH?',430,520,104,t,w(3,5),AM,DK,rot=-.04); word(c,'THIS FAST?',1490,520,104,t,w(3,-2),AM,DK,rot=.04)
def s4(c,t,k):  # I build software
    bg(c,k); c.save(); camera(c,1+.02*k); box(c,380,300,760,470,hexc('1C2B33'),24); box(c,410,330,700,410,hexc('0E1A20'),12)
    code=['jar = 430  # grams','price = 2_32_486 / 1000','value = jar * price','print(value)']
    for i,s_ in enumerate(code):
        u=cl((k-.3)*1.6-i)
        if u>0: font(c,'DejaVu Sans Mono',36); txt(c,s_[:int(len(s_)*u)],450,410+i*70,36,GRN if i<3 else AM,'DejaVu Sans Mono',False,al=0)
    box(c,300,770,920,40,SIL3,10); c.restore()
    scoin(c,1500,420,120,1,1); scoin(c,1640,620,90,1,1); scoin(c,1440,700,70,1,1)
    cap(c,'plain numbers',1540,900,58,seg(t,w(4,-2),w(4,-1)))
def s5(c,t,k):  # start with one number and test what changes it
    cream(c); big(c,'₹1,00,000',CX,430,210,DK,(.6,.5,.4),p=seg(k,.0,.4))
    for q,lab in enumerate(('who uses it','the calendar','the wrapper')):
        u=eb(seg(t,w(5,9)+q*.35,w(5,9)+q*.35+.4)); x=460+q*500
        if u>0: c.save(); c.translate(x,760); c.scale(1.15*u,1.15*u); box(c,-200,-70,400,140,SEAD,22); txt(c,f'TEST {q+1}',0,-10,40,AM,'Inter Display',True); txt(c,lab,0,44,40,(1,1,1),'Inter Display',True); c.restore()
def s6(c,t,k):  # silver swings harder than gold
    bg(c,k); a=.55*math.sin(k*2.6)*eo(seg(k,.2,.8)); b=.16*math.sin(k*2.6)
    for x,ang,sv in ((620,a,1),(1300,b,0)):
        bx=x+380*math.sin(ang); by=150+380*math.cos(ang); line(c,[(x,150),(bx,by)],SIL3,8); c.new_path(); c.arc(x,150,14,0,TAU); fill(c,SILD)
        if sv: kilobar(c,bx,by+40,.9)
        else: goldbar(c,bx,by+40,.9)
    cap(c,'silver',620,820,58,seg(t,w(6,-5),w(6,-4))); cap(c,'gold',1300,820,58,seg(t,w(6,-1),w(6,-1)+.3))
    word(c,'?',CX+520,330,200,t,w(6,5),AM)
def s7(c,t,k):  # 30 Dec 2025 exchange price of a kilo
    bg(c,k); calendar(c,430,480,1.15,'DECEMBER','30',SEAD); cap(c,'2025',430,740,50)
    y=drop(t,w(7,10)+.2,500); kilobar(c,1250,700+y,1.5,'1 KG')
    big(c,'₹2,32,486',1250,400,130,AM,DK,p=seg(t,w(7,-3),w(7,-1)))
def s8(c,t,k):  # an exchange is a market for contracts
    bg(c,k); c.save(); camera(c,1+.02*k)
    for q in range(5):
        x=300+q*330; screen(c,x,470+(q%2)*120,.85,[.3+.4*math.sin(q+v*1.3+k*.6) for v in range(7)],seg(k,.1+q*.12,.8+q*.12),col=GRN if q%2 else AM)
    c.restore(); cap(c,'traders buy and sell',CX,830,58,seg(t,w(8,6),w(8,9)))
    for q in range(3):
        u=seg(k,.8+q*.4,1.6+q*.4); x=300+u*1300; y=700-120*math.sin(u*math.pi)
        if 0<u<1: box(c,x-50,y-34,100,68,PAP,6); line(c,[(x-30,y-10),(x+30,y-10)],SIL3,4); line(c,[(x-30,y+8),(x+20,y+8)],SIL3,4)
def s9(c,t,k):  # one lakh bought 430 g, our jar
    bg(c,k); u=seg(t,w(9,3),w(9,6))
    for q in range(10):
        v=cl(u*10-q); x=360+(1-v)*0+q*0; y=260+ (q%3)*40
        if v>0 and v<1: note(c,420+120*v*6*(.4+.06*q),y+380*v,.8,'500',rot=q*.3)
    silverjar(c,1250,920,1.0,seg(t,w(9,3),w(9,-4)),k,lab='430 g' if t>w(9,-4) else None)
    big(c,'430 g',560,520,170,AM,DK,p=seg(t,w(9,5),w(9,6)+.2)); cap(c,'our jar',560,700,56,seg(t,w(9,-3),w(9,-1)))
def s10(c,t,k):  # price only, no making, tax, fees
    cream(c); silverjar(c,CX,880,.9,1,k)
    for q,(lab,at) in enumerate((('MAKING CHARGES',w(10,5)),('TAX',w(10,8)),('FEES',w(10,10)))):
        x=(330,1590,330)[q]; y=(330,450,640)[q]; x=330 if q!=1 else 1590; y=(330,420,640)[q]
        u=seg(t,at-.1,at+.2); s_=seg(t,at+.25,at+.5)
        if u>0: tag(c,lab,x,y,56,(1,1,1),SILD,a=u); line(c,[(x-240,y-18),(x-240+480*eo(s_),y-18)],RD,9,a=u)
    cap(c,'just the metal',1590,780,56,seg(t,w(10,-3),w(10,-1)),DK)
def s11(c,t,k):  # first test: who uses silver
    bg(c,k); tag(c,'TEST 1',CX,240,60,a=seg(k,.1,.4))
    scoin(c,CX,580,250+8*math.sin(k*2),1,1)
    for q in range(5):
        an=q*TAU/5+k*.5; u=seg(t,w(11,3)+q*.12,w(11,3)+q*.12+.3); cap(c,'?',CX+330*math.cos(an),560+230*math.sin(an),90*u+1,u,AM)
def s12(c,t,k):  # world used 1.13 billion ounces
    bg(c,k); g=cl(seg(k,.2,2.6))
    rnd=random.Random(2)
    for i in range(int(130*g)):
        x=150+rnd.random()*1620; y=900-rnd.random()*rnd.random()*460; scoin(c,x,y,44,1,tilt=.4,mark=False)
    big(c,'1.13 BILLION',CX,260,140,AM,DK,p=seg(t,w(12,5),w(12,7))); cap(c,'ounces used in 2025',CX,400,54,seg(t,w(12,-3),w(12,-1)))
def s13(c,t,k):  # 58% into factories
    cream(c); u=eo(seg(t,w(13,0),w(13,2)+.4)); x0,y0=420,520
    c.new_path(); c.move_to(x0,y0); c.arc(x0,y0,280,-TAU/4,-TAU/4+TAU*.582*u); c.close_path(); fill(c,SEAD)
    c.new_path(); c.move_to(x0,y0); c.arc(x0,y0,280,-TAU/4+TAU*.582*u,-TAU/4+TAU); c.close_path(); fill(c,SIL2)
    big(c,'58%',x0,530,130,AM,DK,p=seg(t,w(13,0),w(13,1)+.2)); txt(c,'into factories',x0,880,48,DK,'Inter Display',True,a=u)
    for q,(fn,at) in enumerate(((lambda: phonedev(c,980,560,1.35),w(13,-5)),(lambda: car(c,1380,720,1.2),w(13,-4)),(lambda: solarpanel(c,1700,560,.5,1,k),w(13,-2)))):
        a_=seg(t,at-.15,at+.15)
        if a_>0: c.save(); c.translate(0,(1-eo(a_))*60); fn(); c.restore()
    for q,lab in enumerate(('electronics','cars','solar')): txt(c,lab,(1000,1360,1650)[q],880,44,DK,'Inter Display',True,a=seg(t,(w(13,-5),w(13,-4),w(13,-2))[q],(w(13,-5),w(13,-4),w(13,-2))[q]+.3))
def s14(c,t,k):  # gold: under 7%, jewellery coins vaults
    cream(c); u=eo(seg(k,.1,1.2)); x0,y0=420,520
    c.new_path(); c.move_to(x0,y0); c.arc(x0,y0,280,-TAU/4,-TAU/4+TAU*.065*u); c.close_path(); fill(c,SEAD)
    c.new_path(); c.move_to(x0,y0); c.arc(x0,y0,280,-TAU/4+TAU*.065*u,-TAU/4+TAU); c.close_path(); fill(c,GOLD)
    big(c,'6.5%',x0,530,120,DK,(.6,.5,.4),p=seg(k,.6,1.0)); txt(c,'gold used by industry',x0,880,46,DK,'Inter Display',True,a=u)
    for q,(fn,at) in enumerate(((lambda: ringbox(c,1050,600,1.3),w(14,-4)),(lambda: [scoin(c,1380,640-i*14,70,1,.35,False) for i in range(5)],w(14,-3)),(lambda: vault(c,1680,760,.6),w(14,-1)))):
        a_=seg(t,at-.15,at+.15)
        if a_>0: c.save(); c.translate(0,(1-eo(a_))*60); fn(); c.restore()
def s15(c,t,k):  # two jobs
    bg(c,k); split=eo(seg(t,w(15,3),w(15,4)+.3))
    scoin(c,CX-420*split,420,150,1,1); scoin(c,CX+420*split,420,150,1,1)
    if split>.3:
        factory(c,CX-420,900,.9*split,k); vault(c,CX+420,920,.85*split)
    cap(c,'factory metal',CX-420,200,60,seg(t,w(15,-6),w(15,-4))); cap(c,'savings metal',CX+420,200,60,seg(t,w(15,-2),w(15,-1)))
def s16(c,t,k):  # picture a rope
    bg(c,k); u=eo(seg(t,w(16,1),w(16,2)+.4)); x0=CX-560*u; x1=CX+560*u
    rope(c,x0,x1,520,.5+.03*math.sin(k*3),k,lf=seg(t,w(16,3),w(16,5)),rf=seg(t,w(16,-6),w(16,-3)),labs=k>1.2)
def s17(c,t,k):  # price is wherever the rope ends up
    bg(c,k); kn=.5+.22*math.sin(k*1.7); rope(c,430,1490,520,kn,k,labs=False)
    kx=320+1280*kn; arrow(c,kx,300,kx,450,AM,10); cap(c,'price',kx,270,58)
def s18(c,t,k):  # solar panels, thin silver lines
    bg(c,k); z=1+.45*eo(seg(t,w(18,7),w(18,10))); c.save(); camera(c,z,1000,560); solarpanel(c,1000,560,1.15,seg(t,w(18,6),w(18,9)),k,tilt=-.04); c.restore()
    for q in range(6):
        u=(k*.9+q/6)%1
        if k>2: c.new_path(); c.arc(300+u*1300,560+(q-2.5)*30*z,9,0,TAU); fill(c,AM,.8)
    cap(c,'thin silver lines',CX,960,56,seg(t,w(18,7),w(18,10)))
def s19(c,t,k):  # 186 million ounces, one in six
    cream(c); solarpanel(c,1420,800,.0001+.0,1,k) if False else None; big(c,'186 MILLION',600,330,110,DK,(.6,.5,.4),p=seg(k,.1,.5)); txt(c,'ounces for solar, 2025',600,450,46,DK,'Inter Display',True,a=seg(k,.4,.8))
    at=w(19,-6)
    for i in range(6):
        u=eb(seg(t,at+i*.1,at+i*.1+.3)); x=1100+(i%3)*230; y=440+(i//3)*240
        if u>0: scoin(c,x,y,95*u,1,1)
        if i==0 and u>0: c.new_path(); c.arc(x,y,110,0,TAU); c.set_source_rgb(*AM); c.set_line_width(12); c.stroke()
    big(c,'1 IN 6',600,700,140,AM,DK,p=seg(t,w(19,-3),w(19,-1)))
def s20(c,t,k):  # factories pulled harder, right?
    bg(c,k); kn=.5-.18*eo(seg(k,.4,1.6)); rope(c,430,1490,520,kn,k,labs=False,lf=1.1)
    cap(c,'pulled harder?',CX,250,64,seg(t,w(20,5),w(20,7))); word(c,'?',CX,140,1,t,99)
def s21(c,t,k):  # less silver per cell, copper
    bg(c,k); a1=w(21,4); a2=w(21,-2)
    thin=1-.65*eo(seg(t,a1,a1+.8)); cop=t>a2
    c.save(); camera(c,1.4,CX,520); solarpanel(c,CX,520,1.0,1,k,thin=thin,copper=cop); c.restore()
    cap(c,'less silver per cell',CX,880,56,seg(t,a1,a1+.4)); tag(c,'COPPER',1500,180,50,(1,1,1),COP,a=seg(t,a2,a2+.3))
def s22(c,t,k):  # solar demand drop 19% in 2026
    cream(c); u=eo(seg(t,w(22,6),w(22,10)))
    for i,(lab,v,col) in enumerate((('2025',186.6,SEAD),('2026 forecast',151,SIL3))):
        h=500*v/200*(1 if i==0 else u); x=620+i*420; box(c,x-120,850-h,240,h,col,10); txt(c,lab,x,910,44,DK,'Inter Display',True); txt(c,f'{v:g}',x,850-h-24,52,DK,'Anton',False,a=1 if i==0 else u)
    big(c,'−19%',1500,450,170,RD,RDD,p=seg(t,w(22,8),w(22,10))); txt(c,'World Silver Survey 2026',1500,640,40,DK,'Inter Display',True,a=seg(t,w(22,1),w(22,4)))
    txt(c,'million ounces for solar',830,190,44,DK,'Inter Display',True)
def s23(c,t,k):  # high price shrinks demand
    bg(c,k); u=eo(seg(t,w(23,1),w(23,3)+.4)); v=eo(seg(t,w(23,4),w(23,7)+.3))
    pricetag(c,520,420-120*u,1+.5*u,'PRICE',AM,-.08); arrow(c,520,700,520,600-150*u,AM,14,a=u)
    solarpanel(c,1350,560,.8-.35*v,1,k,thin=1-.5*v); arrow(c,1350,820,1350,900,RD,14,a=v)
    cap(c,'demand shrinks',1350,980,52,v)
def s24(c,t,k):  # second test: the calendar
    bg(c,k); tag(c,'TEST 2',CX,240,60,a=seg(k,.1,.4))
    for q in range(12):
        u=eb(seg(k,.2+q*.06,.5+q*.06)); x=270+(q%6)*275; y=470+(q//6)*280
        if u>0: calendar(c,x,y,.62*u,['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'][q],str(q+1),SEAD)
def s25(c,t,k):  # Jan 2026 record 4.2 lakh
    bg(c,k); p=seg(t,w(25,0),w(25,4)); pts,out=pathchart(c,240,860,1440,560,p*.33,a=1)
    big(c,'₹4.2 LAKH',1200,300,140,AM,DK,p=seg(t,w(25,-4),w(25,-2))); cap(c,'record, January 2026',1200,430,50,seg(t,w(25,-3),w(25,-1)))
def s26(c,t,k):  # jar worth 1,80,700, +81%
    cream(c); u=eo(seg(t,w(26,2),w(26,7))); silverjar(c,520,900,.9+.25*u,1,k)
    big(c,'₹1,80,677',1300,400,150,hexc('2E7D4F'),(.6,.5,.4),p=seg(t,w(26,5),w(26,7))); big(c,'+81%',1300,660,130,AM,DK,p=seg(t,w(26,-6),w(26,-4)))
    txt(c,'in about a month',1300,800,46,DK,'Inter Display',True,a=seg(t,w(26,-3),w(26,-1)))
def s27(c,t,k):  # rope swung the other way
    bg(c,k); kn=.25+.6*eio(seg(k,.3,1.6)); rope(c,430,1490,520,kn,k,labs=False,rf=1.15)
    cap(c,'the other way',CX,250,60,seg(t,w(27,3),w(27,6)))
def s28(c,t,k):  # by 23 Dec 1,45,600
    bg(c,k); pts,out=pathchart(c,240,860,1440,560,.33+.67*seg(k,.1,2.0))
    calendar(c,1550,250,.6,'DEC','23',SEAD)
    big(c,'₹1.46 LAKH',1000,250,120,RD,RDD,p=seg(t,w(28,-2)-.1,w(28,-1)+.1))
def s29(c,t,k):  # jar never touched now 62,600
    bg(c,k); s=1.0-.38*eo(seg(t,w(29,-2),w(29,-1)+.4)); silverjar(c,560,920,s,1,k)
    tag(c,'bought Dec 2025',560,250,44,(1,1,1),SEAD,a=seg(t,w(29,2),w(29,4))); big(c,'₹62,623',1320,520,170,RD,RDD,p=seg(t,w(29,-2),w(29,-1)+.2))
def s30(c,t,k):  # bought at January's top: 34,700
    bg(c,k); pts,out=pathchart(c,240,860,1440,560,1,dots=False,labels=False)
    u=eb(seg(t,w(30,4),w(30,6))); c.new_path(); c.arc(*pts[1],40*u+1,0,TAU); c.set_source_rgb(*AM); c.set_line_width(10); c.stroke()
    silverjar(c,pts[1][0]+260,pts[1][1]+420,.38*u+.01,1,k)
    big(c,'₹34,660',1250,320,150,RD,RDD,p=seg(t,w(30,-2),w(30,-1)+.2))
def s31(c,t,k):  # fall of 65% from record
    cream(c); u=eo(seg(t,w(31,2),w(31,6)))
    box(c,480,250,260,600,SIL2,10); box(c,480,250,260,600*u*.653,RD,10,.85); box(c,480,250+600*.653*u,260,600*(1-.653*u),SIL3,10) if u>0 else None
    big(c,'−65%',1250,500,220,RD,RDD,p=seg(t,w(31,3),w(31,5))); txt(c,'from the record',1250,700,50,DK,'Inter Display',True,a=seg(t,w(31,-3),w(31,-1)))
def s32(c,t,k):  # gold 29% not 65
    cream(c); u=eo(seg(t,w(32,1),w(32,6)))
    for i,(lab,v,col) in enumerate((('silver',65.3,SIL3),('gold',28.6,GOLD))):
        h=640*v/70*u; x=620+i*680; box(c,x-190,250,380,h,col,12); txt(c,lab,x,200,52,DK,'Inter Display',True); txt(c,f'−{v:.0f}%',x,250+h+70,72,RD if i==0 else DK,'Anton',False,a=u)
    txt(c,'fall from January peak',CX,1000,44,DK,'Inter Display',True)
def s33(c,t,k):  # same year, different ride
    bg(c,k); x=(k*260)%1700-100
    for i,(amp,yy) in enumerate(((220,450),(70,820))):
        pts=[(xx,yy-amp*math.sin(xx/170)) for xx in range(0,W+20,20)]; line(c,pts,SIL2 if i==0 else GOLD,14)
        rx=min(W-100,max(100,x)); ry=yy-amp*math.sin(rx/170)
        if i==0: kilobar(c,rx,ry-50,.55)
        else: goldbar(c,rx,ry-50,.8)
    cap(c,'a very different ride',CX,170,58,seg(t,w(33,-4),w(33,-1)))
def s34(c,t,k):  # volatility: how far and how fast
    bg(c,k); word(c,'VOLATILITY',CX,220,130,t,w(34,3),AM)
    amp=eo(seg(t,w(34,4),w(34,6)))*.6; ang=amp*math.sin(k*(2.4+3*seg(t,w(34,-3),w(34,-1)))); pendulum(c,CX,330,300,ang)
    cap(c,'how far',CX-560,700,60,seg(t,w(34,4),w(34,6))); cap(c,'how fast',CX+560,700,60,seg(t,w(34,-3),w(34,-1)))
    arrow(c,CX-380,820,CX-700,820,AM,10,a=seg(t,w(34,4),w(34,6))); arrow(c,CX+380,820,CX+700,820,AM,10,a=seg(t,w(34,-3),w(34,-1)))
def s35(c,t,k):  # who pulled that hard
    bg(c,k); kn=.5+.35*math.sin(k*4.5)*eo(seg(k,.2,.8)); rope(c,430,1490,560,kn,k,labs=False)
    word(c,'WHO?',CX,240,150,t,w(35,1),AM)
def s36(c,t,k):  # mostly savers and traders
    bg(c,k); kn=.5+.3*eo(seg(t,w(36,1),w(36,4))); rope(c,430,1490,520,kn,k,labs=True,rf=1+.35*eo(seg(t,w(36,1),w(36,4))),lf=.85)
def s37(c,t,k):  # rates, dollar, money leaving funds
    bg(c,k); ats=[w(37,3),w(37,7),w(37,-4)]
    u=eb(seg(t,ats[0]-.1,ats[0]+.3))
    if u>0: c.save(); c.translate(380,560); c.scale(u,u); box(c,-170,-200,340,400,PAP,18); txt(c,'RATES',0,-120,48,DK,'Inter Display',True); arrow(c,0,140,0,-60,RD,20); c.restore()
    u=eb(seg(t,ats[1]-.1,ats[1]+.3))
    if u>0: c.save(); c.translate(CX,560); c.scale(u*(1+.08*math.sin(k*3)),u*(1+.08*math.sin(k*3))); c.new_path(); c.arc(0,0,190,0,TAU); fill(c,hexc('6FB38A')); txt(c,'$',0,80,240,DK,'Anton',False); c.restore()
    u=seg(t,ats[2]-.1,ats[2]+.5)
    if u>0:
        vault(c,1540,760,.7,openp=1)
        for q in range(5):
            v=cl(u*1.6-q*.15);
            if v>0: kilobar(c,1540+v*360,600-v*200+q*30,.4,a=1-v*.6)
    for q,lab in enumerate(('American rates','stronger dollar','money leaving')): cap(c,lab,(380,CX,1540)[q],900,46,seg(t,ats[q],ats[q]+.3))
def s38(c,t,k):  # pays no interest; bonds pay more
    cream(c); silverjar(c,520,850,.85,1,k); txt(c,'interest: ₹0',520,940,48,DK,'Inter Display',True,a=seg(t,w(38,0),w(38,3)))
    u=seg(t,w(38,4),w(38,8)); box(c,1150,330,420,520,PAP,14,ol=SEAD,lw=6); txt(c,'BOND',1360,420,64,SEAD,'Anton',False)
    for q in range(int(6*u)): coin(c,1260+(q%3)*100,560+(q//3)*110,40)
    txt(c,'pays more',1360,940,48,DK,'Inter Display',True,a=u)
def s39(c,t,k):  # silver market a twelfth of gold
    cream(c); u=eo(seg(t,w(39,6),w(39,-2)))
    box(c,1060,880-560*u,620,560*u,GOLD,12); txt(c,'gold: $586 bn',1370,940,46,DK,'Inter Display',True,a=u)
    box(c,470,880-560*u/12.6,260,560*u/12.6,SIL3,8); txt(c,'silver: $47 bn',600,940,46,DK,'Inter Display',True,a=u)
    big(c,'≈ 1/12',600,450,150,DK,(.6,.5,.4),p=seg(t,w(39,-6),w(39,-4))); txt(c,'one year of demand, at Dec 2026 prices',CX,180,40,DK,'Inter Display',True,a=u)
def s40(c,t,k):  # small pool splashes more
    bg(c,k); at=w(40,7); u=seg(t,at,at+.9)
    pool(c,500,640,640,260,splash=math.sin(math.pi*u)*2.2); pool(c,1380,640,1000,330,splash=math.sin(math.pi*u)*.5)
    for x in (520,1350):
        y=200+400*eo(seg(t,at-.5,at));
        if t<at+.1: box(c,x-90,y-200,180,140,SIL3,16)
    cap(c,'small pool',520,900,50); cap(c,'big pool',1350,900,50)
def s41(c,t,k):  # dollars: $122 to $38
    bg(c,k); u=eo(seg(t,w(41,4),w(41,-1)))
    v=121.785-(121.785-38.2)*u; big(c,f'${v:.0f}',600,500,190,AM if u<.5 else RD,DK if u<.5 else RDD)
    cap(c,'an ounce of silver',600,700,50); h=560*(v/122); box(c,1250,880-h,280,h,SIL2,10); txt(c,'JAN',1250,940,44,(1,1,1),'Inter Display',True,a=1-u); txt(c,'NOV',1390,940,44,(1,1,1),'Inter Display',True,a=u)
    txt(c,'−69%',1390,880-h-30,64,RD,'Anton',False,a=seg(u,.9,1))
def s42(c,t,k):  # India fell less: rupee weakened, duty 15%
    bg(c,k); a1=w(42,7); a2=w(42,-6)
    u=eo(seg(t,a1,a1+.5)); box(c,260,380,560,320,hexc('6FB38A'),20); txt(c,'$1 = ₹',460,580,64,DK,'Anton',False); txt(c,'92.7',680,580,64,DK,'Anton',False,a=u); cap(c,'rupee weaker',540,780,50,u)
    gate(c,1450,860,1.4,up=.5+.5*math.sin(k*1.5)*0,a=seg(t,a2-.2,a2+.2),lab='15%'); cap(c,'import duty, May 2026',1360,960,46,seg(t,a2,a2+.3))
    kilobar(c,1020+700*seg(t,a2,a2+2.0),780,.8)
def s43(c,t,k):  # third test: the wrapper
    bg(c,k); tag(c,'TEST 3',CX,240,60,a=seg(k,.1,.4)); u=eo(seg(k,.6,1.8))
    kilobar(c,CX,640,1.2); c.save(); c.translate(CX,600)
    if u>0: box(c,-360*u,-200*u,720*u,400*u,hexc('2E6F9E'),18,.85); line(c,[(0,-200*u),(0,200*u)],AM,18); line(c,[(-360*u,0),(360*u,0)],AM,18)
    c.restore(); cap(c,'the wrapper',CX,920,56,seg(t,w(43,3),w(43,-1)))
def s44(c,t,k):  # coins at home; fund holds metal
    bg(c,k); house(c,520,880,1.8,hexc('F2E6D2'),SEAD,SILD); coinstack(c,520,860,int(8*seg(t,w(44,0),w(44,3))),50)
    cap(c,'at home',520,960,50,seg(t,w(44,3),w(44,5))); vault(c,1380,880,1.45,openp=seg(t,w(44,-5),w(44,-3)))
    tag(c,'SILVER ETF',1380,330,52,a=seg(t,w(44,6),w(44,9))); cap(c,'fund holds the metal',1380,960,50,seg(t,w(44,-4),w(44,-1)))
def s45(c,t,k):  # units traded like shares
    bg(c,k); screen(c,CX,520,2.2,[.3,.4,.35,.5,.45,.6,.55],seg(k,.2,1.4),col=SIL)
    for q in range(4):
        u=(k*.6+q/4)%1; x=300+u*1320; y=880; box(c,x-60,y-40,120,80,PAP,10); txt(c,'UNIT',x,y+14,34,DK,'Inter Display',True)
    cap(c,'like shares',CX,180,58,seg(t,w(45,-2),w(45,-1)+.3))
def s46(c,t,k):  # 95% in silver
    cream(c); u=eo(seg(k,.1,1.0))
    c.new_path(); c.move_to(520,540); c.arc(520,540,280,-TAU/4,-TAU/4+TAU*.95*u); c.close_path(); fill(c,SIL3)
    big(c,'95%',520,550,140,DK,(.6,.5,.4),p=seg(t,w(46,6),w(46,8))); txt(c,'at least, in silver',520,900,46,DK,'Inter Display',True,a=u)
    for q in range(3):
        for r in range(2): kilobar(c,1180+q*230+(r*110),760-r*90,.5)
    txt(c,'market regulator rules',1400,330,46,DK,'Inter Display',True,a=seg(t,w(46,0),w(46,3)))
def s47(c,t,k):  # Oct 2025 ran short
    bg(c,k); calendar(c,380,420,1.0,'OCTOBER','2025',SEAD); vault(c,1240,880,1.6,openp=1)
    n=max(0,6-int(6*seg(t,w(47,5),w(47,9))))
    for q in range(n): kilobar(c,1110+(q%3)*130,690-(q//3)*100,.45)
    cap(c,'short of real silver',1240,960,52,seg(t,w(47,-6),w(47,-3)))
def s48(c,t,k):  # traded 10% above
    cream(c); u=eo(seg(t,w(48,2),w(48,6)))
    box(c,500,880-500,260,500,SIL3,10); txt(c,'silver inside',630,940,44,DK,'Inter Display',True)
    box(c,1060,880-500-50*u,260,500+50*u,SEAD,10); txt(c,'unit price',1190,940,44,DK,'Inter Display',True)
    big(c,'+10%',1450,330,150,RD,RDD,p=seg(t,w(48,3),w(48,5)))
def s49(c,t,k):  # premium closes -> 90,900
    cream(c); u=eo(seg(t,w(49,6),w(49,9)))
    box(c,420,880-550,260,550,SIL3,10); box(c,420,880-550-55*(1-u),260,55*(1-u),RD,6,.8); txt(c,'₹1,00,000 paid',550,940,40,DK,'Inter Display',True)
    big(c,'₹90,909',1300,420,170,RD,RDD,p=seg(t,w(49,-8),w(49,-6))); txt(c,"silver price unchanged",1300,620,46,DK,'Inter Display',True,a=seg(t,w(49,-4),w(49,-1)))
def s50(c,t,k):  # price drifts from metal
    bg(c,k); d=180*eo(seg(k,.3,2.0)); kilobar(c,CX-80,700,1.3); line(c,[(CX-80,640),(CX+120+d,420-d*.4)],SIL2,4,dash=[12,10])
    pricetag(c,CX+220+d,400-d*.4,.9,'PRICE',AM,.1*math.sin(k*2)); cap(c,'drifts from the metal',CX,940,54,seg(t,w(50,3),w(50,-1)))
def s51(c,t,k):  # so what does the calculation show
    cream(c); notebook_lines=['30 Dec 2025: ₹1,00,000 → 430 g','Jan 2026 top: ₹1,80,677','23 Dec 2026: ₹62,623','bought at top: ₹34,660','10% premium gone: ₹90,909']
    box(c,360,170,1200,760,PAP,18,ol=SIL3,lw=4)
    for i,s_ in enumerate(notebook_lines):
        u=cl((k-.2)*2.2-i)
        if u>0: txt(c,s_[:int(len(s_)*u)],420,310+i*135,62,DK,'Inter Display',True,al=0)
def s52(c,t,k):  # worth from 1,80,700 to 62,600
    bg(c,k); x0,x1=320,1600; y=520; u=eo(seg(t,w(52,6),w(52,-4)))
    line(c,[(x0,y),(x0+(x1-x0)*u,y)],SIL2,18)
    txt(c,'₹62,623',x0,y+110,64,RD,'Anton',False,a=seg(t,w(52,-6),w(52,-4))); txt(c,'₹1,80,677',x1,y+110,64,GRN,'Anton',False,a=seg(t,w(52,-8),w(52,-6)))
    jx=x0+(x1-x0)*(.5+.5*math.sin(k*1.8)); silverjar(c,jx,y-30,.75,1,k)
    cap(c,'same 430 g, one year',CX,880,56,seg(t,w(52,0),w(52,4)))
def s53(c,t,k):  # the silver didn't change; the rope did
    bg(c,k); a2=w(53,-3); silverjar(c,520,880,.9,1,k); cap(c,"didn't change",520,950,50,seg(t,w(53,1),w(53,3)))
    kn=.5+.3*math.sin(k*3)*seg(t,a2,a2+.4); rope(c,1000,1800,480,kn,k,teams=False); cap(c,'the rope did',1375,600,56,seg(t,a2,a2+.3))
def s54(c,t,k):  # used by factories, price moved with investors
    cream(c); u=eo(seg(t,w(54,0),w(54,4))); v=eo(seg(t,w(54,-6),w(54,-1)))
    box(c,320,300,620,90,SIL2,12); box(c,320,300,620*.582*u,90,SEAD,12); txt(c,'who uses silver',630,270,44,DK,'Inter Display',True); txt(c,'factories: 58%',630,450,44,DK,'Inter Display',True,a=u)
    box(c,980,300,620,90,SIL2,12); box(c,980,300,620*.8*v,90,AM,12); txt(c,'what moved the price in 2026',1290,270,44,DK,'Inter Display',True); txt(c,"investors' money",1290,450,44,DK,'Inter Display',True,a=v)
    factory(c,630,840,.8,k); screen(c,1290,640,1.2,[.2,.9,.4,.1,.5,.2,.3],v)
def s55(c,t,k):  # useful sounds steady
    bg(c,k); a1=w(55,6); u=seg(t,a1,a1+.8)
    kilobar(c,CX,640+60*math.sin(k*5)*u,1.6); txt(c,'useful',CX-450,420,70,(1,1,1),'Inter Display',True,a=seg(t,w(55,5),w(55,7)))
    s_='steady?' if t<w(55,-1) else 'steady?'; txt(c,s_,CX+450,420,70,AM,'Inter Display',True,a=seg(t,w(55,-2),w(55,-1)))
def s56(c,t,k):  # longer stretches / bought before 2025
    bg(c,k); u=eo(seg(t,w(56,3),w(56,7)))
    line(c,[(200,640),(200+1520*u,640)],SIL2,10); [line(c,[(200+q*1520/10,620),(200+q*1520/10,660)],SIL2,6,a=u) for q in range(11)]
    cap(c,'longer stretches',CX,450,56,u)
    v=seg(t,w(56,-6),w(56,-3)); silverjar(c,520,900,.5,1,k,a=v); cap(c,'bought before 2025',520,990,44,v)
def s57(c,t,k):  # no number says where next
    bg(c,k); pts,out=pathchart(c,240,860,1200,560,1,dots=False,labels=False)
    lx,ly=pts[-1]
    for q in range(3):
        u=seg(k,.3+q*.2,1.0+q*.2); line(c,[(lx,ly),(lx+260*u,ly-(q-1)*180*u)],SIL2,6,a=.6,dash=[10,10])
    big(c,'?',1660,ly,180,AM,DK,p=seg(t,w(57,-3),w(57,-1)))
def s58(c,t,k):  # recap: two jobs, one rope, small market
    bg(c,k); ats=[w(58,0),w(58,3),w(58,-5)]
    for q in range(3):
        u=eb(seg(t,ats[q]-.1,ats[q]+.3)); x=380+q*580
        if u<=0: continue
        c.save(); c.translate(x,560); c.scale(2*u,2*u)
        if q==0: factory(c,-90,120,.35,k); vault(c,100,120,.3)
        elif q==1: rope(c,-140,140,0,.5,k,teams=False,sag=6)
        else: pool(c,0,60,260,90,splash=.6+.3*math.sin(k*4))
        c.restore(); cap(c,('two jobs','one rope','a small market')[q],x,900,52,u)
def s59(c,t,k):  # question to viewer
    bg(c,k)
    for q,(fn,lab,at) in enumerate(((lambda x: coinstack(c,x,700,7,110),'coins',w(59,7)),(lambda x: ringbox(c,x,620,1.8),'jewellery',w(59,8)),(lambda x: screen(c,x,600,1.3,[.3,.5,.4,.6,.5],1),'a fund',w(59,11)))):
        u=eb(seg(t,at-.1,at+.3)); x=400+q*560
        if u>0: c.save(); c.translate(x,560); c.scale(u,u); c.translate(-x,-560); fn(x); c.restore(); cap(c,lab,x,880,52,u)
    cap(c,'and the price?',CX,200,60,seg(t,w(59,-4),w(59,-1)))
def s60(c,t,k):  # close
    bg(c,k); silverjar(c,CX,960,1.1+.01*k,1,k); cap(c,'Beyond The Stack',CX,170,56,seg(k,.3,.8))
NS=61
SC=[(i,globals()[f's{i}']) for i in range(NS)]
def draw(c,t):
    li=0
    for i in range(len(L)):
        if t>=L[i]-.1: li=i
    li=min(li,NS-1); SC[li][1](c,t,t-(L[li]-.1) if li else t)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        st=float(sys.argv[3]) if len(sys.argv)>3 else 1.5; ts=[]; x=.6
        while x<END: ts.append(x); x+=st
        sheet(draw,ts,sys.argv[2],n=6)
    elif sys.argv[1]=='scenes':
        a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else NS; ts=[]
        for i in range(a,min(b,NS)):
            s=L[i]; e=L[i+1]-.1 if i+1<len(L) else END
            ts+=[s+.35,(s+e)/2,e-.2]
        sheet(draw,ts,sys.argv[2],n=6)
    elif sys.argv[1]=='none': pass
    else: render(draw,END,sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
