"""LONG-019 / LF03: Can Claude identify undervalued Indian stocks? 16:9 full-frame film, all scenes drawn new.
python3 film.py sheet OUT.png [lines.json]   |   python3 film.py video OUT.mp4 lines.json narration.wav [start end]"""
import os,sys,json,math,random
os.environ['FULLFRAME_WIDE']='1'
KIT=os.environ.get('KIT',os.path.expanduser('~/work/kit/premium-explainer-video')); sys.path.insert(0,KIT)
from engine.fullframe import *
HERE=os.path.dirname(os.path.abspath(__file__))
# ---------- palette: dusk grounds + cream number screens ----------
P1,P2,P3=[hexc(v) for v in PALETTES['dusk']]
def bg(c,k=0): grad(c,[P1,P2,P3])
def bgd(c): grad(c,[P2,P3,[v*.7 for v in P3]])
INKD=hexc('2B1B17'); PAPR=hexc('FBF4E6'); LINE=hexc('CDBFA6'); HL=hexc('FFD95A'); GRN=hexc('3F8F5A'); BLUE=hexc('3C6E8F'); SOFT=hexc('F3D9B8')
# ---------- timing ----------
def load_timing(p):
    d=json.load(open(p)); return d['lines'],d['total']
def fake_timing():
    S=json.load(open(os.path.join(HERE,'script.json'))); t=.15; out=[]
    for l in S:
        d=len(l['tts'])*.062; ws=l['text'].split(); ln=[len(v)+2 for v in ws]; q=0; wd=[]
        for v,cc in zip(ws,ln): wd.append([v,round(t+q,3)]); q+=d*cc/sum(ln)
        out.append(dict(start=t,end=t+d,words=wd)); t+=d+l['gap']
    return out,t+.6
LINES,TOTAL=None,None
def st(i): return LINES[i]['start']
def wt(i,j):
    w=LINES[i]['words']; j=max(-len(w),min(len(w)-1,j)); return w[j][1]
def en(i): return LINES[i]['end']
# ---------- drawing helpers ----------
def cap(c,s,y=1000,size=54,a=1,col=(1,1,1),x=None):
    x=W/2 if x is None else x; font(c,'Inter Display',size,True); pw=tw(c,s)+56
    box(c,x-pw/2,y-size*1.02,pw,size*1.45,INKD,22,.78*a); txt(c,s,x,y,size,col,'Inter Display',True,a=a)
def lab(c,s,x,y,size=40,col=INKD,a=1,al=.5): txt(c,s,x,y,size,col,'Inter Display',True,al=al,a=a)
def pop(c,s,x,y,size,t,at,col=AM,side=DK,rot=0,maxw=900): big(c,s,x,y,fit(c,s,size,'Anton',maxw),col,side,p=seg(t,at-.05,at+.22),rot=rot)
def drop(t,at,h=1200): u=seg(t,at-.32,at); return -max(h,1200)*(1-u*u)
def dot(c,x,y,r,col,a=1): c.new_path(); c.arc(x,y,max(.1,r),0,TAU); fill(c,col,a)
def ring(c,x,y,r,col,w,a0=0,a1=TAU,a=1): c.new_path(); c.arc(x,y,r,a0,a1); c.set_source_rgba(*col[:3],a); c.set_line_width(w); c.stroke()
def tick(c,x,y,s,col=GRN,p=1):
    if p<=0: return
    pts=[(x-.5*s,y),(x-.15*s,y+.35*s),(x+.55*s,y-.45*s)]; n=1+int(p*2); q=[pts[0]]
    seglen=p*2
    for i in range(2):
        u=cl(seglen-i); a,b=pts[i],pts[i+1]; q.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))
        if u<1: break
    line(c,q,col,s*.18)
def cross(c,x,y,s,col=RED,p=1):
    if p<=0: return
    u=cl(p*2); line(c,[(x-s/2,y-s/2),(x-s/2+s*u,y-s/2+s*u)],col,s*.17)
    if p>.5: v=cl(p*2-1); line(c,[(x+s/2,y-s/2),(x+s/2-s*v,y-s/2+s*v)],col,s*.17)
def note(c,x,y,w,rot=0,val='500'):
    cols={'500':('B9B6A4','8E8B79'),'100':('B7A6D6','8A78AF'),'200':('F0B45A','C38A33'),'50':('7FCBD0','4E9EA3'),'20':('C9DB86','98AA58'),'10':('C59A6E','97714C')}
    a,b=[hexc(v) for v in cols[val]]; h=w*.45; c.save(); c.translate(x,y); c.rotate(rot); box(c,-w/2,-h/2,w,h,a,6,1,b,3); box(c,-w/2+w*.08,-h/2+h*.15,w*.84,h*.7,b,4,.25)
    dot(c,w*.18,0,h*.26,b,.55); txt(c,'₹'+val,-w*.18,h*.14,h*.36,[v*.55 for v in b],'Inter Display',True); c.restore()
def page(c,x,y,s,rows,title='RESULTS · YEAR TO MARCH 2026',hl=None,hp=1,rot=0,name='COMPANY',sample=True,reveal=1,head=None,hole=None):
    """the main object: a results page (simplified sample layout). rows=[(label,value),...]"""
    s*=1.3; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); w,h=620,170+len(rows)*70
    box(c,-w/2+10,-h/2+14,w,h,(0,0,0),10,.22); box(c,-w/2,-h/2,w,h,PAPR,10)
    box(c,-w/2,-h/2,w,96,head or BLUE,10); box(c,-w/2,-h/2+60,w,36,head or BLUE,0)
    txt(c,name,-w/2+30,-h/2+46,34,(1,1,1),'Inter Display',True,al=0); txt(c,title,-w/2+30,-h/2+82,20,(1,1,1),'Inter Display',True,al=0,a=.85)
    for i,(l,v) in enumerate(rows):
        yy=-h/2+150+i*70; u=cl(reveal*len(rows)-i)
        if u<=0: continue
        if hl is not None and i==hl: box(c,-w/2+16,yy-44,(w-32)*eo(hp),60,HL,6,.85)
        if hole is not None and i==hole: box(c,-w/2+20,yy-46,w-40,64,P3,4); continue
        txt(c,l,-w/2+34,yy,27,INKD,'Inter Display',True,al=0,a=u); txt(c,v,w/2-34,yy,30,INKD,'Inter Display',True,al=1,a=u)
        line(c,[(-w/2+30,yy+18),(w/2-30,yy+18)],LINE,2,a=u)
    if sample:
        c.save(); c.translate(-w/2+120,h/2-32); c.rotate(-.04); c.rectangle(-86,-24,172,44); c.set_source_rgba(*RED,.85); c.set_line_width(4); c.stroke(); txt(c,'SAMPLE LAYOUT',0,7,19,RED,'Inter Display',True,a=.9); c.restore()
    c.restore()
HUL_ROWS=[('Revenue from operations','₹61,975 cr'),('Profit, continuing business','₹11,020 cr'),('Profit, discontinued business','₹4,407 cr'),('Profit for the year','₹15,427 cr')]
INF_ROWS=[('Revenues','₹1,78,650 cr'),('One-time labour cost','₹1,289 cr'),('Net profit','₹29,440 cr'),('Free cash flow','₹33,097 cr')]
def chat(c,x,y,w,h,lines_,p=1,title='Claude',size=38,ask=None):
    w*=1.15; h*=1.2; size*=1.25
    """a plain chat window: question bubble (optional) + reply typed out"""
    box(c,x-w/2+10,y-h/2+14,w,h,(0,0,0),28,.25); box(c,x-w/2,y-h/2,w,h,hexc('2A2420'),28); box(c,x-w/2,y-h/2,w,70,hexc('3A312B'),28); box(c,x-w/2,y-h/2+40,w,30,hexc('3A312B'),0)
    dot(c,x-w/2+40,y-h/2+36,12,AM); txt(c,title,x-w/2+64,y-h/2+48,30,(1,1,1),'Inter Display',True,al=0,a=.9)
    yy=y-h/2+130
    if ask:
        font(c,'Inter Display',size-4,True); q=tw(c,ask)+48; box(c,x+w/2-30-q,yy-size,q,size*1.55,hexc('C96F45'),22); txt(c,ask,x+w/2-30-q/2,yy+4,size-4,(1,1,1),'Inter Display',True); yy+=size*2.1
    tot=sum(len(s) for s in lines_); n=int(tot*cl(p));
    for s in lines_:
        k=min(len(s),max(0,n)); n-=len(s)
        if k>0: txt(c,s[:k],x-w/2+40,yy,size,hexc('F3E7D7'),'Inter Display',True,al=0)
        yy+=size*1.45
def car(c,x,y,s,col=hexc('D8752A'),spin=0):
    c.save(); c.translate(x,y); c.scale(s,s); dk=[v*.72 for v in col]
    poly(c,[(-300,-60),(-250,-150),(-120,-230),(120,-230),(210,-150),(310,-120),(320,-20),(-310,-20)],col); poly(c,[(-100,-210),(100,-210),(170,-150),(-200,-150)],hexc('BFE0EA'))
    line(c,[(0,-210),(0,-150)],col,12); box(c,-310,-40,630,40,dk,10)
    for wx in (-180,190):
        dot(c,wx,0,74,INKD); dot(c,wx,0,36,hexc('BDB6A8'))
        for q in range(5): a=spin+q*TAU/5; line(c,[(wx,0),(wx+32*math.cos(a),32*math.sin(a))],INKD,5)
    c.restore()
def clip(c,x,y,s,p=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-170,-230,340,460,hexc('9A6238'),18); box(c,-150,-200,300,410,PAPR,8); box(c,-60,-250,120,50,hexc('7D7D7D'),10)
    txt(c,'INSPECTION',0,-150,34,INKD,'Inter Display',True)
    for i,l in enumerate(('Engine','Brakes','Tyres','Fuel use')):
        yy=-80+i*70; txt(c,l,-120,yy,30,INKD,'Inter Display',True,al=0); tick(c,100,yy-10,40,GRN,cl(p*4-i))
    c.restore()
def tag_price(c,x,y,s,text='₹ ?',rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-40,-70),(160,-70),(160,70),(-40,70),(-110,0)],hexc('F6EFDF'),a,hexc('9A6238'),6)
    dot(c,-55,0,14,P3,a); txt(c,text,60,22,70,INKD,'Anton',False,a=a); c.restore()
def cone(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-70,0),(70,0),(0,210)],hexc('D79A52'));
    for q in range(-2,3): line(c,[(q*28-40,10),(q*28+30,150)],hexc('B07534'),5,a=.7)
    dot(c,-38,-24,52,hexc('F4C2C9')); dot(c,38,-24,52,hexc('F8E7C9')); dot(c,0,-74,56,hexc('9C5B3A')); c.restore()
def bar(c,x,base,w,h,col,p=1,label=None,val=None,vc=INKD,lc=INKD):
    hh=h*eo(p); box(c,x-w/2,base-hh,w,hh,col,8)
    if label: lab(c,label,x,base+52,38,lc)
    if val and p>.05: txt(c,val,x,base-hh-22,52,vc,'Anton',False,a=cl(p*3))
def magnifier(c,x,y,r,rot=.7):
    ring(c,x,y,r,hexc('5B4636'),r*.16); dot(c,x,y,r*.92,(1,1,1),.18); c.save(); c.translate(x,y); c.rotate(rot); box(c,r*.95,-r*.11,r*1.2,r*.22,hexc('5B4636'),r*.1); c.restore()
def highlighter(c,x,y,s,rot=-.5):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-24,-150,48,200,HL,10); box(c,-24,-150,48,60,hexc('E0A526'),10); poly(c,[(-24,50),(24,50),(10,90),(-10,90)],hexc('E0A526')); c.restore()
def vault(c,x,y,s,level,lab_=None,col=hexc('8C8276')):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-200,-300,400,320,col,26); box(c,-170,-270,340,260,hexc('2B2420'),14)
    hh=250*cl(level); box(c,-160,-20-hh,320,hh,G1,8)
    for q in range(int(hh/34)): line(c,[(-150,-30-q*34),(150,-30-q*34)],G2,4)
    c.restore()
def factory(c,x,y,s,col=hexc('9C5B3A')):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-200,0),(-200,-160),(-120,-210),(-120,-160),(-40,-210),(-40,-160),(40,-210),(40,-160),(200,-160),(200,0)],col)
    box(c,120,-320,50,170,[v*.8 for v in col],4); [box(c,-170+q*80,-110,50,50,hexc('FFD87A'),4) for q in range(4)]; c.restore()
def share_cert(c,x,y,s,rot=0,col=hexc('EADFC6')):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-110,-70,220,140,col,6,1,hexc('A8875A'),4); ring(c,0,0,30,hexc('A8875A'),4); txt(c,'SHARE',0,-36,20,hexc('7A5A33'),'Inter Display',True); c.restore()
def puzzle(c,x,y,s,col,missing=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.new_path(); c.move_to(-60,-60); c.line_to(-15,-60); c.arc(0,-60,15,math.pi,0); c.line_to(60,-60); c.line_to(60,-15); c.arc(60,0,15,-math.pi/2,math.pi/2); c.line_to(60,60); c.line_to(-60,60); c.close_path()
    if missing: c.set_source_rgba(1,1,1,.35); c.set_dash([10,8]); c.set_line_width(5); c.stroke(); c.set_dash([])
    else: fill(c,col)
    c.restore()
def calendar(c,x,y,s,crossed):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-260,-230,520,460,PAPR,16); box(c,-260,-230,520,80,RED,16); box(c,-260,-180,520,30,RED,0); txt(c,'30 DAYS',0,-175,46,(1,1,1),'Anton',False)
    for i in range(30):
        cx_=-215+(i%7)*72; cy_=-105+(i//7)*68; box(c,cx_-26,cy_-26,52,52,SOFT,6)
        if i<crossed: cross(c,cx_,cy_,34,RED,1)
    c.restore()
def gauge(c,x,y,r,v,lo,hi,col=AM):
    ring(c,x,y,r,(1,1,1),30,math.pi,TAU,.25); u=cl((v-lo)/(hi-lo)); ring(c,x,y,r,col,30,math.pi,math.pi+math.pi*u)
    a=math.pi+math.pi*u; line(c,[(x,y),(x+(r-50)*math.cos(a),y+(r-50)*math.sin(a))],(1,1,1),14); dot(c,x,y,24,(1,1,1))
def people_q(c,x,y,s,n=5,t=0):
    for q in range(n):
        xx=x+(q-(n-1)/2)*130*s; b=6*math.sin(t*3+q); dot(c,xx,y-150*s+b,34*s,hexc('F1D3B0')); box(c,xx-44*s,y-110*s+b,88*s,120*s,[hexc('3C6E8F'),hexc('7D3B34'),hexc('2F7D5B'),hexc('C96F45'),hexc('5B4636')][q%5],30*s)
# ---------- scenes (one per line, some with a cut inside) ----------
def S0(c,t,k):  # hook: page + chat, "IT REFUSED"
    bg(c); c.save(); camera(c,1+.02*k,cy=560)
    a=wt(0,2)
    page(c,560,500,1.0,HUL_ROWS+[('Share price','')],name='Hindustan Unilever',rot=-.05,hole=4)
    page(c,760,600,0.82,INF_ROWS,name='Infosys',rot=.06,head=hexc('2F7D5B')) if t>wt(0,3)-.1 else None
    c.restore()
    chat(c,1430,440,740,440,['I can\'t tell you that','from these pages.'],seg(t,wt(0,12)-.3,en(0)+.2),ask='Are these shares cheap?' if t>wt(0,9)-.2 else None,size=40)
    pop(c,'IT REFUSED',1430,950,150,t,wt(0,-3),col=hexc('FFF1DA'),side=P3)
def S1(c,t,k):
    bgd(c); c.save(); camera(c,1+.03*k,cy=540)
    magnifier(c,520+60*math.sin(k*1.5),520,200)
    page(c,520,560,.9,HUL_ROWS,name='Hindustan Unilever',hl=2,hp=seg(t,wt(1,10),wt(1,14)))
    c.restore()
    pop(c,'UNDERVALUED?',1390,380,170,t,wt(1,6),col=AM)
    if t>wt(1,9)-.1: people_q(c,1390,900,1.3,5,k); cap(c,'what a beginner misses',y=1010,size=50,a=seg(t,wt(1,12),wt(1,13)))
def S2(c,t,k):
    bg(c); # phone pasting into chat, then a share bubble
    x=620; box(c,x-190,170,380,760,INKD,50); box(c,x-168,196,336,708,hexc('2A2420'),34)
    for q in range(5):
        u=seg(k,.2+q*.35,.6+q*.35)
        if u>0: box(c,x-140+(q%2)*40,240+q*110,240,80,hexc('C96F45') if q%2==0 else hexc('3A312B'),18,u)
    pg=seg(k,.3,1.3); page(c,1280,560-60*(1-eo(pg)),.78,INF_ROWS,name='Infosys',head=hexc('2F7D5B'),rot=.04)
    if t>wt(2,10): note(c,1280+200*math.sin(k),260+80*math.cos(k*1.3),220,.2*math.sin(k*2),'500')
    cap(c,'results into a chatbot',y=1010)
def S3(c,t,k):
    blit(c,CREAM); c.save(); camera(c,1+.015*k)
    page(c,620,560,1.15,HUL_ROWS,name='Hindustan Unilever',hl=3,hp=seg(t,wt(3,-4),wt(3,-1)),reveal=seg(k,0,.9))
    c.restore(); lab(c,'soap and tea',1420,300,54,P3)
    pop(c,'₹15,427 cr',1420,560,170,t,wt(3,-2),col=GRN,side=DK)
    lab(c,'profit for the year',1420,720,44,INKD,a=seg(t,wt(3,-4),wt(3,-3)))
def S4(c,t,k):
    blit(c,CREAM); a=wt(4,3); b=wt(4,-1)
    bar(c,560,900,300,420,LINE,seg(k,0,.6),'last year','₹10,644 cr',lc=INKD)
    bar(c,980,900,300,420*15427/10644,GRN,seg(t,wt(4,6),wt(4,8)+.4),'this year','₹15,427 cr',lc=INKD)
    pop(c,'+45%',1500,520,300,t,b,col=GRN,side=DK)
    if t>b+.2: line(c,[(560,480),(980,290)],AM,10,dash=[24,16])
def S5(c,t,k):
    bg(c); c.save(); camera(c,1+.02*k,cy=560)
    yy=-300*eio(seg(k,.6,2.2))
    page(c,640,640+yy*.4,1.2,HUL_ROWS,name='Hindustan Unilever',hl=2,hp=seg(k,1.9,2.6))
    magnifier(c,640+40*math.sin(k*2),620,150)
    c.restore(); pop(c,'LOWER DOWN',1420,460,160,t,wt(5,-3),col=AM); cap(c,'the next line',x=1420,y=640,size=50,a=seg(k,.8,1))
def S6(c,t,k):
    bg(c); a=wt(6,1)
    page(c,560,560,1.0,HUL_ROWS,name='Hindustan Unilever',hl=2,hp=1)
    fl=seg(t,wt(6,-2),wt(6,-1)+.6); cone(c,1380+30*math.sin(k*2),520-120*eo(fl),1.5,.1*math.sin(k*3))
    pop(c,'₹4,407 cr',1380,880,130,t,a,col=AM)
    if t>wt(6,-2): cap(c,'no longer part of it',x=1380,y=1010,size=48)
def S7(c,t,k):
    blit(c,CREAM); cut_=seg(t,wt(7,0),wt(7,3))
    bar(c,520,900,300,400,LINE,1,'last year',None); bar(c,900,900,300,400*11020/10653,GRN,1,'still here',None)
    hh=400*15427/10644; box(c,900-150,900-hh-140*cut_,300,hh-400*11020/10653,hexc('F4C2C9'),8,1-cut_)
    if cut_<1: cone(c,900,900-hh+40-140*cut_,.8)
    pop(c,'+3%',1480,520,300,t,wt(7,-2),col=DK,side=AM)
    lab(c,'profit that stayed',1480,760,48,INKD,a=seg(t,wt(7,-5),wt(7,-4)))
def S8(c,t,k):
    bgd(c); # laptop with code checking a page
    x,y=760,600; box(c,x-380,y-300,760,480,INKD,24); box(c,x-350,y-270,700,420,hexc('1E1A17'),10); poly(c,[(x-460,y+180),(x+460,y+180),(x+520,y+230),(x-520,y+230)],hexc('5B4636'))
    code=['numbers = read(page)','for n in numbers:','    check(n)','print("done")']
    for i,s in enumerate(code):
        u=seg(k,.2+i*.5,.7+i*.5); txt(c,s[:int(len(s)*u)],x-320,y-200+i*70,38,hexc('9FD7A8') if i<3 else AM,'DejaVu Sans Mono',False,al=0)
    page(c,1500,560,.7,HUL_ROWS,name='Hindustan Unilever',rot=.08)
    cap(c,'checked properly',y=1010,a=seg(t,wt(8,-2),wt(8,-1)))
def S9(c,t,k):
    bg(c); y1=drop(t,wt(9,2),800); y2=drop(t,wt(9,4),800)
    page(c,620,580+y1,.95,HUL_ROWS,name='Hindustan Unilever',rot=-.05)
    if t>wt(9,4)-.35: page(c,1300,580+y2,.95,INF_ROWS,name='Infosys',head=hexc('2F7D5B'),rot=.05)
    cap(c,'year to March 2026',y=1010,a=seg(t,wt(9,-4),wt(9,-3)))
def S10(c,t,k):
    bg(c); a=wt(10,4)
    page(c,560,560,1.0,HUL_ROWS,name='Hindustan Unilever')
    if t>a-.3: page(c,1360,560+drop(t,a,600),1.0,INF_ROWS,name='Infosys',head=hexc('2F7D5B'))
    if t>wt(10,-4): c.save(); c.translate(960,140); c.rotate(-.04); box(c,-330,-50,660,90,PAPR,10); txt(c,'SIMPLIFIED SAMPLE LAYOUT',0,14,40,RED,'Inter Display',True); c.restore()
def S11(c,t,k):
    bgd(c); # price board with a big cross, then chat with 7 bubbles
    box(c,260,260,700,420,INKD,20); [box(c,300,300+q*70,620,46,hexc('3A312B'),8) for q in range(5)]; txt(c,'SHARE PRICE',610,240,46,(1,1,1),'Inter Display',True)
    cross(c,610,470,300,RED,seg(t,wt(11,1),wt(11,4)))
    n=int(7*seg(t,wt(11,-3),wt(11,-1)+.5))
    for q in range(n): box(c,1120+(q%2)*60,200+q*100,520,72,hexc('C96F45'),20); txt(c,'Q'+str(q+1),1170+(q%2)*60,250+q*100,40,(1,1,1),'Anton',False,al=0)
    pop(c,'7',1700,560,260,t,wt(11,-2),col=AM)
def S12(c,t,k):
    blit(c,CREAM); items=['growth','margin','return','cash','debt','anything odd','?']
    for i,s in enumerate(items):
        at=wt(12,min(i*2 if i<5 else 10+(i-5)*3,len(LINES[12]['words'])-1)); x=200+i*253; y=520+drop(t,at,600)
        if t>at-.32: box(c,x-118,y-170,236,340,PAPR if i<6 else AM,18,1,LINE,4); lab(c,s,x,y+30,44 if len(s)<8 else 36,INKD); lab(c,'Q'+str(i+1),x,y-90,48,P2)
    cap(c,'seven questions',y=1000)
def S13(c,t,k):
    bg(c); c.save(); camera(c,1+.04*k,cy=540)
    chat(c,W/2,470,1100,380,[],0,ask='Based on these pages, is either share undervalued?',size=42)
    c.restore(); pop(c,'THE BIG ONE',W/2,860,160,t,wt(13,-1),col=AM)
def S14(c,t,k):
    blit(c,CREAM); # balance: price vs worth
    u=eio(seg(t,wt(14,4),wt(14,6)+.4)); ang=-.18*u; x,y=W/2,420
    line(c,[(x,y),(x,860)],INKD,18); poly(c,[(x-140,880),(x+140,880),(x+90,840),(x-90,840)],INKD)
    c.save(); c.translate(x,y); c.rotate(ang); line(c,[(-520,0),(520,0)],INKD,16)
    for sx,s,col in ((-520,'PRICE',hexc('C96F45')),(520,'WORTH',GRN)):
        line(c,[(sx,0),(sx-120,220)],INKD,5); line(c,[(sx,0),(sx+120,220)],INKD,5); c.save(); c.translate(sx,220); c.rotate(-ang); box(c,-170,0,340,40,INKD,10); box(c,-130,-150,260,150,col,16); txt(c,s,0,-55,54,(1,1,1),'Anton',False); c.restore()
    c.restore(); cap(c,'lower than it\'s worth',y=1010,a=seg(t,wt(14,4),wt(14,5)))
def S15(c,t,k):
    bg(c); a=wt(15,6); b=wt(15,10)
    if t>a-.3: tag_price(c,560,520+drop(t,a,600),1.6,'₹ ?',-.08)
    if t>b-.3:
        y=drop(t,b,600); box(c,1180,300+y,520,420,PAPR,20); txt(c,'FUTURE',1440,400+y,70,INKD,'Anton',False)
        line(c,[(1230,640+y),(1330,600+y),(1430,620+y),(1530,540+y)],GRN,10); line(c,[(1530,540+y),(1650,470+y)],GRN,10,dash=[16,14]); line(c,[(1530,540+y),(1650,620+y)],RED,10,dash=[16,14])
    pop(c,'TWO THINGS',W/2,150,140,t,wt(15,5),col=AM)
def S16(c,t,k):
    bg(c); c.rectangle(0,820,W,260); fill(c,P3); car(c,640,820,1.2,spin=k*0)
    if t>wt(16,8)-.2: clip(c,1380,520+drop(t,wt(16,8),500),1.05,seg(t,wt(16,10),en(16)+.6),.05)
    cap(c,'how the engine runs',y=1010,a=seg(t,wt(16,-5),wt(16,-4)))
def S17(c,t,k):
    bg(c); c.rectangle(0,820,W,260); fill(c,P3); car(c,640,820,1.2); clip(c,1380,520,1.05,1,.05)
    u=seg(k,.3,1.1); tag_price(c,980,380-20*math.sin(k*3),1.2,'₹ ?',.2*math.sin(k*2),a=.35+.65*(1-u))
    cross(c,980,380,200,RED,seg(k,.9,1.5)); pop(c,'NO PRICE',W/2,140,150,t,wt(17,-2),col=AM)
def S18(c,t,k):
    bgd(c); chat(c,680,520,980,520,['Good profit and no debt','describe a good business.','A great company can be','overpriced.'],seg(k,.2,en(18)-st(18)+.6),size=44)
    pop(c,'GREAT ≠ CHEAP',1520,520,120,t,wt(18,-4),col=AM,maxw=680)
def S19(c,t,k):
    blit(c,CREAM); a=wt(19,5)
    factory(c,560,780,2.0); cap(c,'a good business',x=560,y=900,size=48,col=(1,1,1))
    tag_price(c,1400,500,2.2,'₹ ?',-.1+.05*math.sin(k*2)); cap(c,'not a cheap stock',x=1380,y=900,size=48,a=seg(t,wt(19,-4),wt(19,-3)))
def S20(c,t,k):
    bg(c); calendar(c,600,540,1.55,int(30*seg(t,wt(20,10),en(20))))
    pop(c,'30 DAYS',1400,460,200,t,wt(20,-3),col=AM)
    lab(c,'price data age',1400,640,48,(1,1,1),a=seg(t,wt(20,-2),wt(20,-1)))
    cap(c,'market regulator rule',y=1010,a=seg(t,wt(20,5),wt(20,6)))
def S21(c,t,k):
    bgd(c); # numbers flying from Claude's reply into a checker box
    chat(c,520,520,720,560,['+44.9%','17.8%','22.4%','9,325','35,151','+10.2%'],seg(k,0,1.2),size=44)
    x,y=1420,540; box(c,x-240,y-220,480,440,INKD,30); txt(c,'MY CODE',x,y-150,48,AM,'Inter Display',True)
    line(c,[(1000,540),(1160,540)],AM,14,dash=[22,16])
    tick(c,x,y+40,150,GRN,seg(t,wt(21,-4),wt(21,-1)))
def S22(c,t,k):
    blit(c,CREAM); n=21; ok=int(20*seg(t,wt(22,3),wt(22,-1)+.2))
    for i in range(n):
        x=330+(i%7)*200; y=250+(i//7)*200; box(c,x-80,y-80,160,160,PAPR,18,1,LINE,4)
        if i<20 and i<ok: tick(c,x,y,90,GRN,1)
        if i==20 and t>wt(22,-1)+.3: cross(c,x,y,80,RED,seg(t,wt(22,-1)+.3,wt(22,-1)+.8))
    pop(c,'20 / 21',W/2,930,150,t,wt(22,-2),col=GRN,side=DK)
def S23(c,t,k):
    bg(c); # ₹100 note splitting into costs and profit
    u=eio(seg(t,wt(23,8),wt(23,12)))
    note(c,W/2,500,1000*(1-.3*u),0,'100') if u<1 else None
    if u>0:
        box(c,W/2-600,380,1000*u,260,hexc('BFB2A3'),14,u); box(c,W/2+430,380,220*u,260,GRN,14,u)
        lab(c,'costs',W/2-100,530,64,INKD,a=u); lab(c,'profit',W/2+540,530,56,(1,1,1),a=u)
    cap(c,'margin',y=900,size=70)
def S24(c,t,k):
    blit(c,CREAM); a=wt(24,3); b=wt(24,-2)
    for x,v,lbl,at,col in ((620,18,'Hindustan Unilever',a,BLUE),(1300,16.5,'Infosys',b,hexc('2F7D5B'))):
        note(c,x,470,560,0,'100'); p=seg(t,at,at+.6); box(c,x+280-560*v/100,470-126,560*v/100,252,col,8,.85*eo(p))
        txt(c,'₹%s'%('18' if v==18 else '16.50'),x,880,120,col,'Anton',False,a=p); lab(c,lbl,x,960,40,INKD)
    lab(c,'kept as profit, of every ₹100 of sales',W/2,200,46,INKD)
def S25(c,t,k):
    bg(c); # profit coins on top of owners' money block
    x=W/2; box(c,x-560,520,1120,380,SOFT,20); lab(c,"owners' money",x,740,80,INKD)
    for q in range(8):
        u=seg(k,.3+q*.18,.7+q*.18)
        if u>0: dot(c,x-420+q*120,460-600*(1-eo(u)),54,AM); txt(c,'₹',x-420+q*120,480-600*(1-eo(u)),56,DK,'Inter Display',True)
    cap(c,'return on equity',y=1000,size=64)
def S26(c,t,k):
    blit(c,CREAM); a=wt(26,5); b=wt(26,-2)
    bar(c,700,900,320,31.1*19,hexc('2F7D5B'),seg(t,a-.3,a+.4),'Infosys','31%'); bar(c,1220,900,320,22.4*19,BLUE,seg(t,b-.3,b+.4),'Hindustan Unilever','22%')
    lab(c,'return on equity, year to March 2026',W/2,110,48,INKD)
def S27(c,t,k):
    bgd(c); c.save(); camera(c,1+.05*k,cy=540); page(c,W/2,560,1.1,[('Total equity','₹49,223 cr'),('Goodwill','₹17,281 cr'),('Other intangible assets','₹27,947 cr'),('Borrowings','none shown')],name='Hindustan Unilever',hl=1,hp=seg(k,.6,1.4)); c.restore()
    magnifier(c,W/2+300,460+30*math.sin(k*2),140); cap(c,'most beginners skip this',y=1010)
def S28(c,t,k):
    blit(c,CREAM); u=eio(seg(t,wt(28,8),wt(28,12)))
    x0=260; wd=1400; box(c,x0,340,wd,380,SOFT,16)
    box(c,x0,340,wd*.92*u,380,hexc('E8C27A'),16); box(c,x0+wd*.92*u,340,wd*(1-.92*u) if u>0 else 0,380,hexc('9C5B3A'),0,1 if u>0 else 0)
    lab(c,"owners' money ₹49,223 cr",W/2,280,56,INKD)
    if u>.5: lab(c,'goodwill + brand value',x0+wd*.46,550,64,INKD); lab(c,'8%',x0+wd*.96,550,40,(1,1,1))
    pop(c,'92%',W/2,860,220,t,wt(28,-5),col=DK,side=AM)
def S29(c,t,k):
    bg(c); c.rectangle(0,820,W,260); fill(c,P3)
    # shopping bags with brand labels vs a small factory
    for q in range(3):
        y=drop(t,wt(29,3)+q*.25,700); bx=330+q*320; box(c,bx-130,500+y,260,320,hexc('F6EFDF'),14); ring(c,bx,500+y,70,hexc('9A6238'),12,math.pi,TAU); lab(c,'BRAND',bx,690+y,48,P3)
    factory(c,1500,820,1.5,hexc('8C8276')); cross(c,1500,600,260,RED,seg(t,wt(29,-4),wt(29,-2)))
    cap(c,'paid for brands it bought',y=1010)
def S30(c,t,k):
    bgd(c); # a wobbly ruler
    c.save(); c.translate(W/2,520); c.rotate(.08*math.sin(k*4)*seg(k,.3,1)); box(c,-600,-70,1200,140,HL,14)
    for q in range(25): line(c,[(-570+q*47.5,-70),(-570+q*47.5,-70+(50 if q%5==0 else 28))],INKD,4)
    txt(c,'RETURN ON EQUITY',0,40,52,INKD,'Inter Display',True); c.restore()
    pop(c,'CAN MISLEAD',W/2,840,160,t,wt(30,-5),col=AM)
def S31(c,t,k):
    bg(c); a=wt(31,2); b=wt(31,8)
    c.save(); c.translate(560,560); c.rotate(-.06); box(c,-300,-220,600,440,PAPR,14); txt(c,'PROFIT',0,-50,110,INKD,'Anton',False); txt(c,'on paper',0,70,60,P2,'Inter Display',True); c.restore()
    if t>b-.4:
        vault(c,1380,900,1.5,seg(t,b,en(31)+.5))
        for q in range(4):
            u=seg(t,b+q*.2,b+.5+q*.2)
            if 0<u<1: note(c,1380,300+u*300,240,.3*q,'500')
    pop(c,'CASH',1380,180,170,t,b,col=AM)
def S32(c,t,k):
    blit(c,CREAM); u=seg(t,wt(32,4),wt(32,6)+.5)
    x,y=700,560; ring(c,x,y,230,LINE,56); ring(c,x,y,230,GRN,56,-math.pi/2,-math.pi/2+TAU*.95*eo(u))
    txt(c,'95%',x,y+40,130,GRN,'Anton',False,a=u); lab(c,'Hindustan Unilever',x,880,44,INKD)
    lab(c,'of ongoing profit',1380,480,52,INKD); lab(c,'became cash',1380,560,52,INKD); lab(c,'from operations',1380,640,52,INKD)
def S33(c,t,k):
    blit(c,CREAM); u=seg(t,wt(33,4),wt(33,6)+.5)
    bar(c,700,900,340,520,LINE,1,'profit','₹29,440 cr'); bar(c,1140,900,340,520*1.124,hexc('2F7D5B'),u,'free cash flow','₹33,097 cr')
    pop(c,'112%',1620,480,180,t,wt(33,-4),col=DK,side=AM); lab(c,'Infosys, as reported',W/2,150,44,INKD)
def S34(c,t,k):
    bg(c); # cash bucket pays for building+machine, rest stays
    vault(c,W/2,900,1.6,1-.35*eo(seg(k,.4,1.6)))
    for q,(x,s) in enumerate(((430,'building'),(1490,'equipment'))):
        u=seg(k,.3+q*.4,1.1+q*.4); box(c,x-170,400,340,300,PAPR,14,u); lab(c,s,x,570,52,INKD,a=u)
    cap(c,'what\'s left is free cash flow',y=200,size=52)
def S35(c,t,k):
    bgd(c); # two lines side by side: dividends pipe out
    a=wt(35,-5)
    page(c,560,540,1.0,[('Dividends paid','₹10,103 cr'),('Cash from operations','₹10,496 cr'),('Spent on equipment','₹1,171 cr')],name='Hindustan Unilever',hl=0,hp=seg(t,a,a+.6))
    for q in range(6):
        u=(k*.6+q/6)%1
        if t>a: note(c,1050+u*700,420+140*math.sin(u*math.pi),170,.4*u,'500')
    pop(c,'₹10,103 cr',1400,820,130,t,a,col=AM); lab(c,'dividends',1400,940,44,(1,1,1),a=seg(t,a,a+.3))
def S36(c,t,k):
    blit(c,CREAM); a=wt(36,4); b=wt(36,-2)
    bar(c,700,880,340,540,GRN,seg(t,a-.2,a+.4),'free cash flow','₹9,325 cr'); bar(c,1220,880,340,540*10103/9325,hexc('C96F45'),seg(t,b-.6,b),'dividends','₹10,103 cr')
    if t>b: line(c,[(500,880-540),(1420,880-540)],RED,6,dash=[20,14]); lab(c,'paid out more',W/2,150,64,RED)
def S37(c,t,k):
    bg(c); u=eio(seg(t,wt(37,6),wt(37,-1)+.4)); lvl=1-(1-6966/10907)*u
    vault(c,600,900,1.9,lvl*.95); v=int(10907-(10907-6966)*u)
    txt(c,'₹'+inr(v)+' cr',1380,560,150,(1,1,1),'Anton',False); lab(c,'cash and short-term investments',1380,680,44,(1,1,1))
    if u>.95: lab(c,'was ₹10,907 cr',1380,760,44,SOFT)
def S38(c,t,k):
    bgd(c); # empty hook where a loan weight would hang, for both
    for x,nm,col in ((620,'Hindustan Unilever',BLUE),(1300,'Infosys',hexc('2F7D5B'))):
        line(c,[(x,120),(x,420)],hexc('8C8276'),8); ring(c,x,440,24,hexc('8C8276'),8)
        box(c,x-260,560,520,260,col,20); lab(c,nm,x,710,48 if len(nm)>10 else 64,(1,1,1))
        u=seg(k,.3,1.2); poly(c,[(x-90,560),(x-60,470),(x+60,470),(x+90,560)],(1,1,1),.0)
        lab(c,'no borrowing shown',x,880,40,(1,1,1),a=seg(t,wt(38,-5),wt(38,-4)))
    pop(c,'DEBT',W/2,260,170,t,wt(38,0),col=AM)
def S39(c,t,k):
    blit(c,CREAM); u=seg(k,.2,1.6)
    for q in range(12):
        v=cl(u*12-q)
        if v>0: bundle(c,300+(q%4)*200,900-(q//4)*130-400*(1-eo(v)),180,80,G1,G2,PAPR)
    pop(c,'₹35,151 cr',1380,480,150,t,wt(39,3),col=GRN,side=DK); lab(c,'Infosys, cash + short-term investments',1380,640,38,INKD)
def S40(c,t,k):
    bg(c); c.save(); camera(c,1+.03*k,cy=540); page(c,700,560,1.0,HUL_ROWS,name='Hindustan Unilever',rot=-.03); c.restore()
    if t>wt(40,-5): magnifier(c,700+40*math.sin(k*3),520,170)
    pop(c,'MY MISTAKE',1450,500,150,t,wt(40,-4),col=AM,maxw=700)
def S41(c,t,k):
    blit(c,CREAM); # puzzle of tax lines with one missing
    for i in range(4):
        x=420+i*300; puzzle(c,x,500,2.2,[BLUE,GRN,hexc('C96F45'),AM][i],missing=(i==2))
    pop(c,'₹274 cr',W/2,760,170,t,wt(41,-3),col=RED,side=DK,maxw=700); lab(c,'2025 tax lines',W/2,260,50,INKD); lab(c,"didn't add up",W/2,930,54,RED,a=seg(t,wt(41,7),wt(41,9)))
def S42(c,t,k):
    bgd(c); page(c,500,560,.9,[('Profit before tax, 2025','₹14,313 cr'),('Tax lines copied','₹3,386 cr'),('Profit, continuing','₹10,653 cr'),('Line left out','?')],name='My copy',hl=3,hp=seg(k,.4,1.2))
    chat(c,1440,520,640,400,['Probably a','prior-year tax item.'],seg(t,wt(42,-9),en(42)+.3),size=42)
def S43(c,t,k):
    blit(c,CREAM); a=wt(43,5); b=wt(43,-1)
    bar(c,720,880,340,10.2*48,LINE,seg(t,b-.4,b+.2),'profit','+10.2%'); bar(c,1200,880,340,11.0*48,hexc('2F7D5B'),seg(t,a-.3,a+.4),'profit per share','+11.0%')
    lab(c,'Infosys',W/2,160,52,INKD)
def S44(c,t,k):
    bg(c); n=14; gone=int(3*seg(t,wt(44,-5),wt(44,-1)+.4))
    for q in range(n):
        x=240+(q%7)*240; y=340+(q//7)*300; off=q>=n-gone
        share_cert(c,x+ (900 if off else 0)*seg(t,wt(44,-3),wt(44,-1)), y-(500 if off else 0)*seg(t,wt(44,-3),wt(44,-1)),1.0,.05*math.sin(q))
    pop(c,'10 CRORE SHARES',W/2,880,120,t,wt(44,-3),col=AM); cap(c,'bought back',y=1010,a=seg(t,wt(44,-4),wt(44,-3)))
def S45(c,t,k):
    bgd(c); chat(c,W/2,440,980,380,['+44.9%   right','17.8%   right','13–14%   ?'],seg(k,.1,1.2),size=52)
    pop(c,'ONE MISS',W/2,860,170,t,wt(45,-5),col=AM)
def S46(c,t,k):
    bg(c); page(c,620,560,1.0,INF_ROWS,name='Infosys',head=hexc('2F7D5B'),hl=1,hp=seg(t,wt(46,3),wt(46,6)))
    pop(c,'₹1,289 cr',1420,480,150,t,wt(46,6),col=AM); lab(c,'one-time cost, labour rules',1420,640,40,(1,1,1))
def S47(c,t,k):
    bgd(c); gauge(c,W/2,700,380,13.5*eo(seg(t,wt(47,5),wt(47,-3)+.4)),0,20)
    pop(c,'13–14%',W/2,880,150,t,wt(47,-3),col=AM); cap(c,"Claude's estimate",y=200,size=54)
def S48(c,t,k):
    blit(c,CREAM); a=wt(48,-2)
    bar(c,720,900,340,13.5*40,hexc('C96F45'),1,"Claude",'13–14%'); bar(c,1200,900,340,12.1*40,hexc('2F7D5B'),seg(t,a-.4,a+.3),"Infosys's own",'12.1%')
    lab(c,'adjusted growth, per share',W/2,110,50,INKD); cross(c,720,260,90,RED,seg(t,a+.3,a+.8))
def S49(c,t,k):
    bg(c); # folder of old tax cases sitting outside the page frame
    page(c,640,560,.95,INF_ROWS,name='Infosys',head=hexc('2F7D5B'))
    x=1600+30*math.sin(k*1.5); box(c,x-260,340,520,400,hexc('D79A52'),16); box(c,x-260,300,200,60,hexc('D79A52'),10); lab(c,'old tax cases',x,560,52,INKD)
    line(c,[(1290,200),(1290,920)],(1,1,1),6,dash=[20,16]); cap(c,'not on my page',y=1010,a=seg(t,wt(49,-5),wt(49,-4)))
def S50(c,t,k):
    bgd(c); # torn page edge: only pasted part visible
    c.save(); c.rectangle(0,0,1100,H); c.clip(); page(c,900,560,1.3,INF_ROWS,name='Infosys',head=hexc('2F7D5B')); c.restore()
    pts=[(1100,0)]+[(1100+(18 if q%2 else -18),q*54) for q in range(21)]+[(1100,H)]; line(c,pts,PAPR,8)
    pop(c,'ONLY WHAT',1500,420,150,t,wt(50,3),col=AM,maxw=700); pop(c,'YOU PASTE',1500,600,150,t,wt(50,5),col=AM,maxw=700)
def S51(c,t,k):
    bg(c); c.save(); camera(c,1+.05*k,cy=540); page(c,W/2,640,1.0,HUL_ROWS,name='Hindustan Unilever'); c.restore(); pop(c,'SO?',W/2,140,150,t,wt(51,0),col=AM)
def S52(c,t,k):
    blit(c,CREAM); tick(c,600,460,260,GRN,seg(t,wt(52,5),wt(52,7)+.3)); lab(c,'arithmetic',600,760,60,INKD)
    cone(c,1320,560,1.3); tick(c,1320,420,180,GRN,seg(t,wt(52,-3),wt(52,-1)+.3)); lab(c,'ice cream trap',1320,860,56,INKD,a=seg(t,wt(52,-4),wt(52,-3)))
def S53(c,t,k):
    bg(c); page(c,600,560,1.0,HUL_ROWS,name='Hindustan Unilever',rot=-.04)
    tag_price(c,1380,420,1.4,'₹ ?',.1*math.sin(k*2)); box(c,1180,600,420,260,PAPR,20); txt(c,'FUTURE',1390,700,64,INKD,'Anton',False); txt(c,'?',1390,820,90,P2,'Anton',False)
    cap(c,'not on any page',y=1010,a=seg(t,wt(53,1),wt(53,3)))
def S54(c,t,k):
    bgd(c); chat(c,W/2,460,1100,380,["I can't answer that","from these figures."],seg(k,.2,1.4),size=52)
    pop(c,'NO GUESS',W/2,860,170,t,wt(54,-4),col=AM)
def S55(c,t,k):
    bg(c); tag_price(c,W/2,300,1.2,'price',0)
    for q in range(5):
        x=340+q*310; u=seg(t,wt(55,6)+q*.2,wt(55,6)+.5+q*.2); people_q(c,x,880,1.5,1,k+q)
        if u>0: box(c,x-110,500,220,100,[GRN,RED,AM,GRN,RED][q],18,u); txt(c,['cheap','dear','fair','cheap','dear'][q],x,566,48,(1,1,1),'Inter Display',True,a=u)
    cap(c,'a judgement',y=1010,a=seg(t,wt(55,6),wt(55,7)))
def S56(c,t,k):
    blit(c,CREAM); page(c,680,560,1.0,INF_ROWS,name='Infosys',head=hexc('2F7D5B')); tick(c,680,200,120,GRN,seg(t,wt(56,4),wt(56,6)))
    y=drop(t,wt(56,-4),500); tag_price(c,1440,520+y+20*math.sin(k*2),1.3,'₹ ?',-.1); lab(c,'never in the report',1440,820,46,INKD,a=seg(t,wt(56,-3),wt(56,-1)))
def S57(c,t,k):
    bg(c); ws=[('SALES',wt(57,-3)),('PROFIT',wt(57,-2)),('CASH',wt(57,-1))]
    for q,(s,at) in enumerate(ws):
        x=420+q*540; box(c,x-220,360,440,340,PAPR,20,1,LINE,5); big(c,s,x,540,110,INKD,SOFT,depth=4,p=seg(t,at-.05,at+.2))
    cap(c,'which line first?',y=200,size=58)
def S58(c,t,k):
    bgd(c); c.save(); camera(c,1+.02*k,cy=540); page(c,W/2-260,560,1.0,HUL_ROWS,name='Hindustan Unilever',rot=-.05); page(c,W/2+260,580,1.0,INF_ROWS,name='Infosys',head=hexc('2F7D5B'),rot=.05); c.restore()
SC=[globals()['S%d'%i] for i in range(59)]
# cuts inside long lines for pace (line -> (word index, alt scene)) handled inside scenes; scene i runs from start of line i to start of line i+1
def draw(c,t):
    i=0
    while i+1<len(LINES) and t>=LINES[i+1]['start']-.08: i+=1
    SC[i](c,t,t-max(0,LINES[i]['start']-.08))
if __name__=='__main__':
    mode=sys.argv[1]
    if len(sys.argv)>3 and os.path.exists(sys.argv[3]): LINES,TOTAL=load_timing(sys.argv[3])
    else: LINES,TOTAL=fake_timing()
    if mode=='sheet':
        ts=[]
        for i,l in enumerate(LINES): ts+= [l['start']+.05, (l['start']+l['end'])/2, l['end']-.05]
        sheet(draw,ts,sys.argv[2],n=6)
    elif mode=='sheetpart':
        a,b=int(sys.argv[4]),int(sys.argv[5]); ts=[]
        for i in range(a,b): l=LINES[i]; ts+=[l['start']+.05,(l['start']+l['end'])/2,l['end']-.05]
        sheet(draw,ts,sys.argv[2],n=6)
    else:
        aud=sys.argv[4] if len(sys.argv)>4 and sys.argv[4]!='-' else None
        if len(sys.argv)>6:
            a,b=float(sys.argv[5]),float(sys.argv[6]); d=lambda c,t: draw(c,t+a); render(d,b-a,sys.argv[2],None)
        else: render(draw,TOTAL,sys.argv[2],aud)
