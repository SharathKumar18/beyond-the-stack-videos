"""LONG-016 LF19 film: Gold Prices Fell Sharply - causes, risks and scenarios. Format: myth on trial. Main object: one 10 g gold bar and its 3-floor price tower.
python3 film.py sheet OUT.png [step] | python3 film.py scenes OUT.png [a b] | python3 film.py video OUT.mp4 [audio]"""
import os,sys,json,math,random; os.environ['FULLFRAME_WIDE']='1'
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ.get('SKILL','/root/work/skill'))
from engine.fullframe import *
from engine import fullframe as ff
PL=[hexc(v) for v in PALETTES['plum']]
TLF=os.environ.get('TIMING',os.path.join(HERE,'voice','lines.json'))
TL=json.load(open(TLF)); LN,WD,END=TL['lines'],TL['words'],TL['total']; L=[l[0] for l in LN]; E=[l[1] for l in LN]
def w(l,k): return WD[l][max(-len(WD[l]),min(k,len(WD[l])-1))][1]
CX=W/2; RD,RDD=(1,.42,.34),(.25,.04,.05)
GOLD1,GOLD2,GOLD3=hexc('FFE08A'),hexc('E3A92B'),hexc('9C6A12'); FLOOR=hexc('1E1533'); MID=hexc('463266'); LIL=hexc('B9A6D6'); SKY=hexc('8E7BB0')
GRN=hexc('4E9C5B'); STEEL=hexc('CFC8DA'); USD=hexc('5E9C76'); TAXC=hexc('D9774A'); RUPC=hexc('7E6BB8')
def cap(c,s,x,y,size=56,a=1,col=(1,1,1)): txt(c,s,x,y,size,col,'Inter Display',True,sh=4 if col[0]>.5 else 0,a=a)
def tag(c,s,x,y,size=44,col=(1,1,1),fc=DK): font(c,'Inter Display',size,True); q=tw(c,s)+44; box(c,x-q/2,y-size*1.05,q,size*1.5,fc,16); txt(c,s,x,y,size,col,'Inter Display',True)
def word(c,s,x,y,size,t,at,col=AM,side=DK,rot=0): big(c,s,x,y,size,col,side,p=seg(t,at-.05,at+.2),rot=rot)
_stars=[(random.Random(5).random(),) for _ in range(1)]
R=random.Random(11); STARS=[(R.random()*W,R.random()*560,1.2+R.random()*2.6,R.random()*6) for _ in range(46)]
def bg(c,k=0,floor=True,stars=False,fy=880):
    grad(c,PL)
    if stars:
        for x,y,r,ph in STARS: c.new_path(); c.arc(x,y,r,0,TAU); fill(c,(1,1,1),.18+.14*math.sin(k*1.7+ph))
    if floor: c.rectangle(0,fy,W,H-fy); fill(c,FLOOR)
def cream(c): blit(c,CREAM)
def goldbar(c,x,y,s=1,rot=0,shine=0,label=True,cut=0,a=1):
    """10 g bar in 3/4 view, base centre x,y. cut: 0..1 fraction sliced off the right end"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); wd=300*(1-cut); x0=-150
    poly(c,[(x0,0),(x0+wd,0),(x0+wd-22,-70),(x0+22,-70)],GOLD2,a)
    poly(c,[(x0+22,-70),(x0+wd-22,-70),(x0+wd-50,-104),(x0+50,-104)],GOLD1,a)
    poly(c,[(x0+wd,0),(x0+wd+34,-26),(x0+wd+8,-96),(x0+wd-22,-70)],GOLD3,a)
    g=cairo.LinearGradient(x0,-104,x0+wd,0); g.add_color_stop_rgba(0,1,1,1,0); g.add_color_stop_rgba(max(.01,min(.99,(shine%1.6)/1.6)),1,1,1,.55*a); g.add_color_stop_rgba(1,1,1,1,0)
    c.new_path(); [c.line_to(*p) for p in [(x0+22,-70),(x0+wd-22,-70),(x0+wd-50,-104),(x0+50,-104)]]; c.close_path(); c.set_source(g); c.fill()
    if label and cut<.4: txt(c,'10 g',x0+wd/2,-24,34,GOLD3,'Inter Display',True,a=a); txt(c,'999.9',x0+wd/2,-80,22,GOLD3,'Inter Display',True,a=a)
    c.restore()
def slice_(c,x,y,s,wd,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(0,0),(wd,0),(wd-14,-70),(0,-70)],GOLD2); poly(c,[(0,-70),(wd-14,-70),(wd-30,-104),(0,-104)],GOLD1); c.restore()
def coin(c,x,y,r=34,a=1,sym='₹',col=None):
    col=col or AM; c.new_path(); c.arc(x,y,r,0,TAU); fill(c,col,a); c.new_path(); c.arc(x,y,r*.72,0,TAU); c.set_source_rgba(*GOLD3,a); c.set_line_width(4); c.stroke(); txt(c,sym,x,y+r*.36,r,DK,'Inter Display',True,a=a)
def note500(c,x,y,s=1,rot=0,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-120,-55,240,110,hexc('B9B6A4'),8,a); box(c,-104,-41,208,82,hexc('A3A08C'),6,a); c.new_path(); c.arc(-50,0,26,0,TAU); fill(c,hexc('D9D6C4'),a); txt(c,'₹500',40,14,38,hexc('3C3A30'),'Anton',False,a=a); c.restore()
def block(c,x,base,wd,h,col,lab,sub=None,a=1,icon=None):
    d=36; poly(c,[(x-wd/2,base-h),(x-wd/2+d,base-h-d*.6),(x+wd/2+d,base-h-d*.6),(x+wd/2,base-h)],[min(1,v*1.18) for v in col],a)
    poly(c,[(x+wd/2,base-h),(x+wd/2+d,base-h-d*.6),(x+wd/2+d,base-d*.6),(x+wd/2,base)],[v*.7 for v in col],a)
    box(c,x-wd/2,base-h,wd,h,col,4,a)
    if lab and h>70: txt(c,lab,x,base-h/2+(18 if not sub else 0),50,(1,1,1),'Inter Display',True,a=a)
    if sub and h>110: txt(c,sub,x,base-h/2+52,38,(1,1,1),'Inter Display',False,a=.85*a)
def tower(c,x,base,hs=(220,150,120),p=(1,1,1),wd=520,labs=('world price','rupee','tax'),subs=('$ per ounce','₹ per $','duty + GST'),bar=True,k=0,a=1):
    cols=(USD,RUPC,TAXC); y=base
    for i in range(3):
        u=eo(cl(p[i]));
        if u<=0: continue
        yy=y-(1-u)*500; block(c,x,yy,wd,hs[i],cols[i],labs[i],subs[i],a=a*cl(u*3)); y-=hs[i]*(1 if u>=1 else u)
    if bar and min(p)>=1: goldbar(c,x,y-22,1.0,shine=k)
    return y
def scale(c,x,y,th,lw=STEEL,left=None,right=None,arm=520):
    box(c,x-24,y,48,360,lw,8); box(c,x-160,y+340,320,40,lw,12); c.save(); c.translate(x,y); c.rotate(th); box(c,-arm-40,-16,2*arm+80,32,lw,14)
    for sx,obj in ((-arm,left),(arm,right)):
        c.save(); c.translate(sx,0); c.rotate(-th); line(c,[(0,0),(-120,210)],lw,6); line(c,[(0,0),(120,210)],lw,6); box(c,-170,210,340,26,lw,12)
        if obj: c.translate(0,210); obj(c)
        c.restore()
    c.restore(); c.new_path(); c.arc(x,y,26,0,TAU); fill(c,AM)
def gavel(c,x,y,ang,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(ang); box(c,-14,-20,28,300,hexc('8A5A3A'),10); c.translate(0,-20); box(c,-110,-60,220,110,hexc('6E4426'),20); box(c,-130,-60,30,110,hexc('5A361E'),8); box(c,100,-60,30,110,hexc('5A361E'),8); c.restore()
def calendar(c,x,y,s,top,big_,col=RED):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-150,-170,300,340,PAP,18); box(c,-150,-170,300,90,col,18); box(c,-150,-110,300,30,col,0); txt(c,top,0,-112,44,(1,1,1),'Inter Display',True); txt(c,big_,0,80,130,DK,'Anton',False)
    for q in (-90,90): box(c,q-10,-196,20,52,DK,8)
    c.restore()
def dial(c,x,y,r,v,lab,lo='',hi='',col=AM):
    c.new_path(); c.arc(x,y,r,math.pi,TAU); c.set_source_rgb(*STEEL); c.set_line_width(36); c.stroke()
    c.new_path(); c.arc(x,y,r,math.pi,math.pi*(1+cl(v))); c.set_source_rgb(*col); c.set_line_width(36); c.stroke()
    a=math.pi*(1+cl(v)); line(c,[(x,y),(x+(r-50)*math.cos(a),y+(r-50)*math.sin(a))],(1,1,1),12); c.new_path(); c.arc(x,y,22,0,TAU); fill(c,(1,1,1))
    if lab: cap(c,lab,x,y+80,50)
    if lo: txt(c,lo,x-r,y+64,40,(1,1,1),'Inter Display',True)
    if hi: txt(c,hi,x+r,y+64,40,(1,1,1),'Inter Display',True)
def gate(c,x,base,open_=0,lab='CUSTOMS'):
    box(c,x-30,base-300,60,300,STEEL,6); c.save(); c.translate(x,base-250); c.rotate(-1.3*open_)
    for q in range(8): box(c,q*80,-18,80,36,RED if q%2 else (1,1,1),0)
    c.restore(); tag(c,lab,x,base-330,40)
def ship(c,x,y,s=1,cargo=3,k=0):
    c.save(); c.translate(x,y+6*math.sin(k*2)); c.scale(s,s); poly(c,[(-240,0),(240,0),(190,80),(-190,80)],hexc('3A2D55')); box(c,-60,-120,140,120,STEEL,8)
    for q in range(cargo): goldbar(c,-170+q*0,-0-q*0,.0001)
    for q in range(cargo): c.save(); c.translate(-190+q*120 if q<1 else 100+(q-1)*0, 0); c.restore()
    goldbar(c,-150,-4,.5); goldbar(c,170,-4,.5); c.restore()
    c.rectangle(0,y+70,W,40); fill(c,hexc('2B2050'),.6)
def magn(c,x,y,r=90): c.new_path(); c.arc(x,y,r,0,TAU); fill(c,(1,1,1),.18); c.new_path(); c.arc(x,y,r,0,TAU); c.set_source_rgb(*STEEL); c.set_line_width(14); c.stroke(); line(c,[(x+r*.7,y+r*.7),(x+r*1.6,y+r*1.6)],STEEL,26)
def dots_crowd(c,pts,col=LIL,r=26):
    for x,y in pts: box(c,x-r,y-r*1.6,2*r,r*2.4,col,r); c.new_path(); c.arc(x,y-r*2.4,r*.8,0,TAU); fill(c,col)
def laptop(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-300,-380,600,370,hexc('231A3A'),18); box(c,-276,-356,552,322,hexc('120D20'),8); poly(c,[(-350,0),(350,0),(310,-14),(-310,-14)],STEEL); box(c,-360,0,720,22,STEEL,8); c.restore()
def doc(c,x,y,s,title,lines=6,rot=0,hl=-1,hp=0,head=MID):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-260,-340,520,680,PAP,14); box(c,-260,-340,520,96,head,14); txt(c,title,0,-278,38,(1,1,1),'Inter Display',True)
    for q in range(lines):
        yy=-200+q*72; ww=(420,380,440,300,410,360,430,320)[q%8]
        if q==hl and hp>0: box(c,-216,yy-10,ww*hp+16,40,AM,6,.85)
        box(c,-210,yy,ww,18,(.62,.62,.58),6)
    c.restore()
def stamp(c,s,x,y,p,col=RED,rot=-.12):
    if p<=0: return
    c.save(); c.translate(x,y); k=1+1.2*(1-eo(p)); c.scale(k,k); c.rotate(rot); font(c,'Anton',96); q=tw(c,s)+60
    rr(c,-q/2,-80,q,130,16); c.set_source_rgba(*col,cl(p*2)); c.set_line_width(10); c.stroke(); txt(c,s,0,18,96,col,'Anton',False,a=cl(p*2)); c.restore()
def counter(c,a,b,u,x,y,size,col=DK,pre='₹',fmt=inr,side=None):
    v=a+(b-a)*eo(u); s=pre+fmt(round(v)); big(c,s,x,y,size,col,side or (.82,.72,.5),depth=6) if side is not None else txt(c,s,x,y,size,col,'Anton',False)
dfmt=lambda v:f'{int(v):,}'
def road(c,pts,col=hexc('3B3150'),wdt=90): line(c,pts,col,wdt)
def lantern(c,x,y,on,lab):
    line(c,[(x,y-200),(x,y-130)],STEEL,6); box(c,x-60,y-130,120,170,hexc('2A2040'),20); g=AM if on else (.35,.3,.45)
    box(c,x-40,y-110,80,130,g,14,.95 if on else .6)
    if on: glow(c,x,y-45,300,(1,.85,.4),.25)
    cap(c,lab,x,y+110,50)
def wave(c,x0,x1,y,amp,k,col=AM,lw=10,n=6):
    pts=[(x,y+amp*math.sin((x-x0)/(x1-x0)*TAU*n+k*3)*(.4+.6*abs(math.sin((x-x0)/(x1-x0)*7)))) for x in range(int(x0),int(x1),8)]; line(c,pts,col,lw)
# ======================= scenes (one per line, li = line index) =======================
def s0(c,t,k):     # January price
    bg(c,k,stars=True); glow(c,560,600,700,(1,.9,.6),.35); c.save(); camera(c,1+.02*k,560,700)
    yb=700+drop(t,.12,300); goldbar(c,520,yb,2.2,shine=k*1.2); c.restore()
    tag(c,'JANUARY 2026',1380,330,48)
    word(c,'₹1.81 LAKH',1380,520,170,t,.05); cap(c,'ten grams of gold',1380,700,54,seg(t,w(0,0),w(0,0)+.3))
def drop(t,at,h=700): u=seg(t,at-.3,at); return -h*(1-u*u)
def s1(c,t,k):     # Christmas Eve, a slice gone
    bg(c,k,stars=True); x=520; g=seg(t,w(1,8)-.2,w(1,8)+.6)
    goldbar(c,x,720,2.2,shine=k,cut=.29*eo(g))
    if g>0: slice_(c,x-330+660*.71+40+260*eo(g),720+340*g*g,2.2,300*.29,rot=.5*g)
    tag(c,'24 DECEMBER',1380,330,48); word(c,'₹1.29 LAKH',1380,520,170,t,w(1,3)); word(c,'−₹50,000+',1380,760,120,t,w(1,8),RD,RDD)
def s2(c,t,k):     # 29% in 11 months: calendar flip
    bg(c,k); n=int(cl(seg(k,.1,2.6))*11); mo=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'][n]
    calendar(c,560,560,1.4,mo,'2026',MID); fl=(k*4.2)%1
    if n<11: c.save(); c.translate(560,322); c.scale(1,1-fl); box(c,-210,0,420,330,PAP,18,.6); c.restore()
    word(c,'−29%',1360,520,260,t,w(2,5),RD,RDD); cap(c,'in eleven months',1360,760,58,seg(t,w(2,-3),w(2,-2)))
def s3(c,t,k):     # family locker: "gold never really falls"
    bg(c,k); x=620; o=eo(seg(k,.4,1.6)); box(c,x-260,260,520,620,hexc('8E8AA0'),20); box(c,x-240,280,480,580,hexc('6E6A84'),14)
    glow(c,x,600,500*o+1,(1,.85,.4),.5*o)
    for q in range(3): goldbar(c,x-90+q*90,800-q*0,.55,shine=k)
    c.save(); c.translate(x-240,280); c.scale(max(.05,1-o*.92),1); box(c,0,0,480,580,hexc('9C98AE'),14); c.new_path(); c.arc(400,290,34,0,TAU); fill(c,STEEL); c.restore()
    cap(c,'what many homes say',1400,330,52,seg(t,w(3,2),w(3,3)))
    word(c,'“GOLD NEVER',1400,520,130,t,w(3,-4)); word(c,'FALLS”',1400,700,150,t,w(3,-1))
def s4(c,t,k):     # on trial
    bg(c,k,stars=True); th=.08*math.sin(k*2.2)*(1-seg(k,1.5,2.2)); scale(c,640,330,th,left=lambda c:goldbar(c,0,0,.7,shine=k),right=lambda c:tag(c,'FACTS',0,-30,46),arm=420)
    a=-1.1+1.0*eo(seg(t,w(4,-2)-.4,w(4,-2))); gavel(c,1500,560,a,1.2)
    if t>w(4,-2): box(c,1300,690,380,50,hexc('6E4426'),10)
    word(c,'ON TRIAL',1400,240,150,t,w(4,-2))
def s5(c,t,k):     # software -> money
    bg(c,k); laptop(c,700,800,1.25); r=random.Random(2)
    for q in range(9):
        yy=480+q*34-1.25*0; s='def price(world, rupee, tax):' if q==0 else ('    return world * rupee * tax' if q==1 else '')
    txt(c,'price = world × rupee × tax',700,560,40,hexc('8FE3A8'),'Inter Display',True,al=.5,a=seg(k,.3,.8))
    for q in range(6):
        u=(k*.5+q/6)%1
        if k>q*.3: coin(c,700+(q-2.5)*90,520-u*260,26,a=1-u)
    cap(c,'learning money with numbers',1450,520,54,seg(t,w(5,6),w(5,7))); word(c,'ONE QUESTION',1450,700,96,t,w(5,-4))
def s6(c,t,k):     # promise: three things
    bg(c,k); ats=[w(6,6),w(6,7),w(6,8)]
    for q,at in enumerate(ats):
        u=seg(t,at-.2,at+.3); x=420+q*520; block(c,x,820,380,260,(USD,RUPC,TAXC)[q],'?',a=max(.25,u))
    word(c,'3 THINGS',CX,230,150,t,w(6,7)); cap(c,'and which one moved',CX,960,56,seg(t,w(6,-3),w(6,-2)))
def s7(c,t,k):     # case for
    bg(c,k); u=eo(seg(k,.3,1.2)); scale(c,CX,360,-.14*u,left=lambda c:goldbar(c,0,0,.8,shine=k),right=None)
    word(c,'THE CASE FOR',CX,200,140,t,w(7,2)); cap(c,'it isn’t silly',CX,1000,56,seg(t,w(7,-3),w(7,-2)))
def s8(c,t,k):     # centuries; can't print more
    bg(c,k); x0=180; u=seg(k,.1,1.8); line(c,[(x0,420),(x0+760*u,420)],STEEL,8)
    for q in range(5):
        if u>q/5: coin(c,x0+30+q*170,420,40,sym='')
    txt(c,'centuries',560,350,50,(1,1,1),'Inter Display',True,a=seg(k,.5,1))
    # press prints notes, gold stays one
    g=seg(t,w(8,-6),w(8,-6)+.4); box(c,1220,560,420,60,STEEL,8); box(c,1260,470-30*abs(math.sin(k*4))*g,340,90,hexc('8E8AA0'),10)
    for q in range(int(cl(seg(k,1.6,4))*6)): note500(c,1430+q*12,760-q*26,.9,.05*q)
    goldbar(c,700,820,1.2,shine=k); cap(c,'can be printed',1430,960,50,g); cap(c,'can’t',700,960,50,g)
def s9(c,t,k):     # central banks 675 t
    bg(c,k); box(c,260,300,760,560,hexc('2E2346'),24); box(c,290,330,700,500,hexc('1A1430'),16); n=int(cl(seg(k,.3,3.2))*24)
    for q in range(n): goldbar(c,370+(q%6)*112,800-(q//6)*80,.33,label=False)
    doc(c,1460,560,.7,'CENTRAL BANKS',5); word(c,'675 TONNES',1460,250,110,t,w(9,7)); cap(c,'added by September 2026',1460,930,48,seg(t,w(9,-6),w(9,-5)))
def s10(c,t,k):    # crossed $5,500
    cream(c); x0,y0,x1=220,860,1500; line(c,[(x0,300),(x0,y0),(x1+100,y0)],DK,6); yl=430; line(c,[(x0,yl),(x1+60,yl)],RED,5,dash=[20,14]); txt(c,'$5,500',x1+90,yl+14,44,RED,'Inter Display',True,al=0)
    u=seg(k,.2,2.4); pts=[]
    for i in range(int(u*80)+1): xx=x0+(x1-x0)*i/80; pts.append((xx,y0-40-520*(i/80)**2.2-12*math.sin(i*.9)))
    if len(pts)>1: line(c,pts,GOLD2,12); c.new_path(); c.arc(*pts[-1],18,0,TAU); fill(c,GOLD3)
    cap(c,'world price, $ per ounce',800,200,52,1,DK); word(c,'RECORD',1180,300,120,t,w(10,-3),GOLD2,GOLD3)
def s11(c,t,k):    # safe place to keep value
    bg(c,k); o=1-eo(seg(k,.6,1.8)); x=CX; box(c,x-330,240,660,620,hexc('8E8AA0'),26); box(c,x-300,270,600,560,hexc('251C3E'),18); goldbar(c,x,640,1.4,shine=k)
    c.save(); c.translate(x-300,270); c.scale(max(.02,o),1); box(c,0,0,600,560,hexc('A6A2B8'),18); c.new_path(); c.arc(480,280,60,0,TAU); fill(c,STEEL); c.restore()
    cap(c,'a safe place to keep value',CX,960,56,seg(t,w(11,-6),w(11,-5)))
def s12(c,t,k):    # case against, rebuild
    bg(c,k); u=eo(seg(k,.2,1.0)); scale(c,560,360,.14*u,left=None,right=lambda c:tag(c,'FACTS',0,-30,44),arm=380)
    g=seg(t,w(12,-5)-.2,w(12,-5)+.8)
    for q in range(3): c.save(); c.translate(1420,820-q*170*g); block(c,0,0,420,150,(USD,RUPC,TAXC)[q],'',a=cl(g*3-q)); c.restore()
    word(c,'THE CASE AGAINST',CX,180,130,t,w(12,3)); cap(c,'rebuilt from scratch',1420,960,52,seg(t,w(12,-2),w(12,-1)))
def s13(c,t,k):    # tower of three floors
    bg(c,k); p=[seg(k,.2,.7),seg(k,.6,1.1),seg(k,1.0,1.5)]; tower(c,CX,880,p=p,labs=('','',''),subs=(None,None,None),k=k)
    word(c,'3 FLOORS',CX,200,140,t,w(13,-2))
def s14(c,t,k):    # ground floor: world price per ounce
    bg(c,k); tower(c,560,880,p=(1,.0,.0),hs=(260,0,0),bar=False); glow(c,560,560,300,(.7,1,.8),.2)
    c.new_path(); c.arc(560,470,120,0,TAU); fill(c,hexc('3E8EA8')); [line(c,[(560-120,470+q*40),(560+120,470+q*40)],hexc('5AB0C4'),4) for q in (-2,-1,0,1,2)]
    g=seg(t,w(14,-4),w(14,-4)+.5); scale(c,1400,420,.0,left=lambda c:(txt(c,'1 ounce',0,-30,46,(1,1,1),'Inter Display',True)),right=lambda c:[goldbar(c,-80+q*80,0,.25,label=False) for q in range(3)] if g>0 else None,arm=300)
    word(c,'31 GRAMS',1400,250,110,t,w(14,-2)); cap(c,'world price, in dollars',560,980,52)
def s15(c,t,k):    # rupee floor
    bg(c,k); tower(c,560,880,p=(1,1,0),hs=(200,200,0),bar=False); a=.12*math.sin(k*2.5)
    c.save(); c.translate(1380,600); c.rotate(a); box(c,-380,-14,760,28,STEEL,12); coin(c,-300,-70,60,sym='$',col=USD); coin(c,300,-70,60,sym='₹'); c.restore(); poly(c,[(1380,614),(1330,720),(1430,720)],STEEL)
    word(c,'₹ PER $',1380,300,130,t,w(15,4)); cap(c,'rupees for one dollar',1380,860,52,seg(t,w(15,-5),w(15,-4)))
def s16(c,t,k):    # tax floor
    bg(c,k); tower(c,560,880,p=(1,1,1),hs=(180,160,160),bar=True,k=k); o=eo(seg(t,w(16,5)-.2,w(16,5)+.6)); gate(c,1180,880,o)
    goldbar(c,1180+600*seg(k,1.0,2.6),860,.6,shine=k); stamp(c,'3% GST',1500,380,seg(t,w(16,-1)-.1,w(16,-1)+.3))
    word(c,'DUTY',1500,560,110,t,w(16,5),TAXC,RDD)
def s17(c,t,k):    # multiply
    bg(c,k); u=eo(seg(k,.3,1.4)); xs=[360,860,1360]
    for q in range(3): block(c,xs[q]+(860-xs[q])*u*.0,640,300,180,(USD,RUPC,TAXC)[q],('world','rupee','tax')[q])
    for q in range(2): txt(c,'×',610+q*500,600,110,AM,'Anton',False)
    txt(c,'=',1600,600,110,AM,'Anton',False); c.save(); c.translate(1760,560); c.rotate(.1*math.sin(k*2)); box(c,-120,-80,240,160,AM,20); txt(c,"INDIA'S",0,-10,36,DK,'Inter Display',True); txt(c,'PRICE',0,40,44,DK,'Inter Display',True); c.restore()
    cap(c,'multiply the floors',CX,920,56,seg(t,w(17,0),w(17,1)))
def s18(c,t,k):    # Jan check
    cream(c); tag(c,'MY TOWER, JANUARY',560,180,46); txt(c,'$5,595 × ₹92 × duty 6% × GST 3%',560,300,42,DK,'Inter Display',True)
    counter(c,0,180686,seg(t,w(18,5)-.3,w(18,5)+.9),560,560,170,DK); tag(c,'REPORTED',1460,380,44); txt(c,'about ₹1.81 lakh',1460,520,72,DK,'Anton',False,a=seg(t,w(18,-4),w(18,-3)))
    if t>w(18,-1): c.new_path(); c.move_to(1380,700); c.line_to(1440,760); c.line_to(1560,630); c.set_source_rgb(*GRN); c.set_line_width(24); c.stroke()
    goldbar(c,560,900,1.0)
def s19(c,t,k):    # Dec check
    cream(c); tag(c,'MY TOWER, 24 DECEMBER',560,180,46); txt(c,'$3,643 × ₹93 × duty 15% × GST 3%',560,300,42,DK,'Inter Display',True)
    counter(c,0,129022,seg(t,w(19,5)-.3,w(19,5)+.9),560,560,170,DK); tag(c,'DELHI, REPORTED',1460,380,44); txt(c,'₹1,28,800',1460,520,96,DK,'Anton',False,a=seg(t,w(19,-3),w(19,-2)))
    if t>E[19]-.6: c.new_path(); c.move_to(1380,700); c.line_to(1440,760); c.line_to(1560,630); c.set_source_rgb(*GRN); c.set_line_width(24); c.stroke()
    goldbar(c,560,900,1.0,cut=.0)
def s20(c,t,k):    # which floor fell?
    bg(c,k); c.save(); c.translate(CX,880); c.rotate(.025*math.sin(k*3)); c.translate(-CX,-880); tower(c,CX-300,880,k=k); c.restore()
    yy=760-200*abs(math.sin(k*1.2)); magn(c,CX+80,yy,100); word(c,'WHICH FLOOR',1450,380,110,t,w(20,-3)); word(c,'FELL?',1450,560,150,t,w(20,-1))
def s21(c,t,k):    # ground floor crashed
    bg(c,k); g=eo(seg(t,w(21,2),w(21,3)+.4)); hs=(260*(1-.35*g),170,140); tower(c,620,880,hs=hs,k=k)
    for q in range(10):
        if g>0 and g<1: box(c,620-260+q*50,880-260*.65+((q*37)%60)*g*3+200*g*g,24,24,USD,4,1-g)
    word(c,'−35%',1450,480,260,t,w(21,-1),RD,RDD); cap(c,'world price',1450,720,58,seg(t,w(21,-4),w(21,-3)))
def s22(c,t,k):    # $5,595 -> $3,643
    cream(c); u=seg(t,w(22,8),E[22]-.3); counter(c,5595,3643,u,CX+300,520,190,DK,pre='$',fmt=dfmt); goldbar(c,520,640,2.0-0.7*eo(u),shine=k)
    cap(c,'per ounce',CX+300,700,56,1,DK); txt(c,'Jan 29',CX+300,300,50,DK,'Inter Display',True,a=1-u); txt(c,'Dec 24',CX+300,300,50,RED,'Inter Display',True,a=u)
def s23(c,t,k):    # interest rates in America
    bg(c,k); doc(c,560,560,.85,'US BOND',5); txt(c,'%',560,640,180,AM,'Anton',False); u=seg(k,.4,2.4)
    dial(c,1400,640,240,.3+.45*eo(u),'interest rates','low','high'); word(c,'WHY?',CX,170,140,t,w(23,0))
def s24(c,t,k):    # bonds pay, gold doesn't
    bg(c,k); th=-.16*eo(seg(k,.8,2.4))
    scale(c,CX,340,th,left=lambda c:(doc(c,0,-110,.3,'BOND',3)),right=lambda c:goldbar(c,0,0,.7,shine=k))
    for q in range(5):
        u=(k*.7+q/5)%1
        if k>.8: coin(c,CX-520+math.cos(th)*0,200+u*300,24,a=1-u)
    cap(c,'pays interest',CX-560,980,52); cap(c,'pays nothing',CX+560,980,52,seg(t,w(24,-5),w(24,-4)))
def s25(c,t,k):    # opportunity cost: fork
    bg(c,k); road(c,[(CX,1080),(CX,760),(520,420)]); road(c,[(CX,760),(1400,420)]); goldbar(c,1440,420,.8,shine=k)
    a=1-.7*seg(k,1.2,2.4)
    for q in range(4): coin(c,500-q*60,380-q*40,30,a=a)
    tag(c,'bond',520,560,42); tag(c,'gold',1400,560,42); word(c,'OPPORTUNITY COST',CX,200,110,t,w(25,2)); cap(c,'what you give up',CX,1010,52,seg(t,w(25,-5),w(25,-4)))
def s26(c,t,k):    # yields up, dollar stronger
    bg(c,k); u=eo(seg(t,w(26,4)-.4,w(26,4)+.6)); box(c,420,300,90,560,PAP,45); box(c,440,860-480*(.3+.5*u),50,480*(.3+.5*u),RED,25); cap(c,'US bond yields',465,960,50)
    g=eo(seg(t,w(26,-2)-.5,w(26,-2)+.5)); s=.9+.45*g; c.save(); c.translate(1300,820); c.scale(s,s); block(c,0,0,320,320,USD,'$'); c.restore()
    word(c,'STRONGER $',1300,220,120,t,w(26,-1))
def s27(c,t,k):    # dollar makes gold dearer for others, buyers leave
    bg(c,k); goldbar(c,520,780,1.3,shine=k); g=eo(seg(k,.3,1.8)); c.save(); c.translate(820,520); c.scale(1+.5*g,1+.5*g); box(c,-100,-60,200,120,AM,16); txt(c,'price',0,14,40,DK,'Inter Display',True); c.restore()
    pts=[(1250+q*90+300*seg(k,1.6,3.6)*(q%2+1),840+(q%3)*30) for q in range(6)]; dots_crowd(c,pts); cap(c,'fewer buyers',1450,980,52,seg(t,w(27,-3),w(27,-2)))
    word(c,'COSTS MORE',1450,330,120,t,w(27,6))
def s28(c,t,k):    # mood
    bg(c,k); v=.75-.55*eo(seg(k,1.0,2.6))+.04*math.sin(k*6); dial(c,CX,700,320,v,'',col=AM if v>.45 else RED)
    txt(c,'fear',CX-320,780,52,(1,1,1),'Inter Display',True); txt(c,'excitement',CX+320,780,52,(1,1,1),'Inter Display',True)
    word(c,'MOOD',CX,230,190,t,w(28,-3)); cap(c,'biggest driver, says WGC',CX,960,50,seg(t,w(28,4),w(28,5)))
def s29(c,t,k):    # crowd in then out
    bg(c,k); box(c,1500,380,200,500,hexc('2A2040'),10); box(c,1520,400,160,480,AM,6,.25+.5*seg(t,w(29,6),w(29,8))); goldbar(c,700,860,1.2,shine=k)
    t1=w(29,6); n=14
    for q in range(n):
        ph=(q*.37)%1; ins=seg(t,L[29]+ph*.6,L[29]+ph*.6+1.2); out=seg(t,t1+ph*.5,t1+ph*.5+1.0)
        x=200+520*eo(ins)+(q%5)*40+900*eo(out); y=820-(q//5)*50; dots_crowd(c,[(x,y)])
    cap(c,'piled in',520,300,54,seg(t,L[29]+.2,L[29]+.5)); cap(c,'sold together',1300,300,54,seg(t,t1,t1+.3))
def s30(c,t,k):    # fast climb, profit to cash in
    bg(c,k); pts=[(200+q*40,860-560*(q/25)**2) for q in range(int(1+cl(seg(k,.1,1.6))*26))]; line(c,pts,GOLD2,14)
    if len(pts)>20:
        for q in range(6): u=(k*.8+q/6)%1; coin(c,pts[-1][0]+40+q*30,pts[-1][1]+u*400,30,a=1-u)
    word(c,'CASH IN',1560,640,140,t,w(30,-3)); cap(c,'after a very fast climb',1560,820,52,seg(t,w(30,3),w(30,4)))
def s31(c,t,k):    # recap three causes
    bg(c,k); ats=[w(31,0),w(31,2),w(31,4)]; ic=['%','$','door']
    for q,at in enumerate(ats):
        u=1.4*eb(seg(t,at-.1,at+.3)); x=420+q*540
        if u<=0: continue
        c.save(); c.translate(x,560); c.scale(u,u)
        if q==0: dial(c,0,60,170,.8,'')
        elif q==1: block(c,0,140,240,240,USD,'$')
        else: box(c,-90,-140,180,280,hexc('2A2040'),8); box(c,-70,-120,140,260,AM,6,.6); dots_crowd(c,[(-130,120),(-180,110)])
        c.restore(); cap(c,('rates','dollar','the crowd')[q],x,860,56)
def s32(c,t,k):    # India's fall smaller
    cream(c); u=eo(seg(k,.4,1.6)); x0=360
    for q,(v,lab,col) in enumerate(((35,'world price, $',USD),(29,'India, ₹',TAXC))):
        y=380+q*260; box(c,x0,y,1100*v/35*u,150,col,14); txt(c,lab,x0,y-24,46,DK,'Inter Display',True,al=0); txt(c,f'−{v}%',x0+1100*v/35*u+30,y+100,90,RED,'Anton',False,al=0,a=u)
    cap(c,'fall since January',CX,200,54,1,DK); word(c,'SMALLER',CX,970,100,t,w(32,-4),GRN,DK)
def s33(c,t,k):    # rupee floor rose a little
    bg(c,k); u=eo(seg(t,w(33,-1)-.5,w(33,-1)+.3)); tower(c,560,880,hs=(170,150+20*u,140),k=k)
    coin(c,1250,500,80,sym='$',col=USD); txt(c,'=',1400,530,110,AM,'Anton',False); counter(c,92,93,u,1600,560,170,AM,pre='₹',side=DK)
    cap(c,'a little higher',1450,780,54,u)
def s34(c,t,k):    # tax floor jumped
    bg(c,k); u=eo(seg(t,w(34,-1)-.6,w(34,-1)+.2)); tower(c,520,880,hs=(170,150,90+110*u),k=k)
    calendar(c,1120,520,.9,'MAY','13',TAXC); dial(c,1560,640,200,.06+.09*u*4,'import duty','','',col=TAXC)
    word(c,'6% → 15%',1450,220,120,t,w(34,-3),TAXC,RDD)
def s35(c,t,k):    # why: cut imports, protect reserves
    bg(c,k,fy=900); ship(c,440+200*seg(k,.2,1.8),820,1.5,k=k); gate(c,1050,900,0); box(c,1320,420,420,420,hexc('2E2346'),20)
    for q in range(int(cl(seg(k,1.4,3))*9)): coin(c,1400+(q%3)*130,520+(q//3)*130,48,sym='$',col=USD)
    cap(c,'dollar reserves',1530,940,50); word(c,'FEWER IMPORTS',CX,200,110,t,w(35,5))
def s36(c,t,k):    # reveal: tax softened the fall
    bg(c,k); yb=500+260*eo(seg(k,.2,1.4)); box(c,340,820,560,90,LIL,45); goldbar(c,620,min(yb,800),1.4,shine=k); txt(c,'duty cushion',620,880,42,DK,'Inter Display',True)
    tag(c,'without the duty change',1450,380,44); word(c,'₹1.19 LAKH',1450,560,150,t,w(36,-3)); cap(c,'instead of ₹1.29 lakh',1450,760,54,seg(t,w(36,-1),w(36,-1)+.3))
def taxslice(c,t,k,frac,amt,li,lab,arrow=False):
    cream(c); goldbar(c,700,720,2.6,shine=k,label=False); g=seg(k,.3,1.2); x=700-390+780*(1-frac)
    c.save(); c.rectangle(x,300,780*frac+120,500); c.clip(); goldbar(c,700,720,2.6,label=False); c.restore()
    box(c,x,420,780*frac+40,320,TAXC,0,.55*g); tag(c,lab,700,250,46); word(c,amt,1520,560,150,t,w(li,-2) if not arrow else w(li,3),TAXC,RDD); cap(c,'duty on ten grams',1520,720,52,g,DK)
    if arrow and t>w(li,-2): line(c,[(1520,980),(1520,830)],RED,16); poly(c,[(1480,840),(1520,790),(1560,840)],RED)
def s37(c,t,k): taxslice(c,t,k,.06,'₹9,900',37,'AT THE PEAK')
def s38(c,t,k): taxslice(c,t,k,.15,'₹16,300',38,'TODAY',True)
def s39(c,t,k):    # three risks
    bg(c,k,stars=True); ats=[w(39,-6),w(39,-5),w(39,-4)]
    for q in range(3):
        c.save(); c.translate(460+q*500,560); c.scale(1.6,1.6); lantern(c,0,0,t>ats[q]-.1+q*.25,''); c.restore(); cap(c,('risk 1','risk 2','risk 3')[q],460+q*500,800,54)
    word(c,'3 RISKS',CX,200,140,t,w(39,-5))
def s40(c,t,k):    # a fall needs a bigger rise: stairs
    bg(c,k); x0=260
    for q in range(6): box(c,x0+q*110,420+q*60,110,600,hexc('3B3150'),0)
    for q in range(8): box(c,1000+q*110,780-q*60,110,600,hexc('4A3D66'),0)
    u=seg(k,.2,1.5); v=seg(k,1.5,3.6)
    bx=x0+660*u+880*v; by=420+360*u-480*v; goldbar(c,bx,by,.6,shine=k)
    txt(c,'down 29%',600,360,54,RD,'Inter Display',True); txt(c,'up 40%',1440,260,54,GRN,'Inter Display',True,a=seg(k,1.4,1.8))
def s41(c,t,k):    # 1 lakh -> 71,400
    cream(c); u=seg(t,w(41,-3)-.4,w(41,-3)+1.2); n=int(round(20-6*eo(u)))
    for q in range(n): note500(c,520+(q%5)*14,860-q*24,1.4,.02*(q%3))
    counter(c,100000,71400,u,1380,520,170,DK); cap(c,'bought at January’s top',1380,300,52,1,DK); cap(c,'worth now',1380,720,54,u,DK)
def s42(c,t,k):    # +40% to get back
    bg(c,k); u=eo(seg(k,.3,2.2)); box(c,620,880-560,160,560,STEEL,12,.25); box(c,620,880-400*(1+.4*u)/1.4,160,400*(1+.4*u)/1.4,AM,12)
    line(c,[(560,880-400/1.4),(840,880-400/1.4)],RED,6,dash=[16,10]); txt(c,'today',540,880-400/1.4+14,40,(1,1,1),'Inter Display',True,al=1); txt(c,'₹1 lakh',540,880-560+14,40,(1,1,1),'Inter Display',True,al=1)
    word(c,'+40%',1380,480,260,t,w(42,-4),GRN,DK); cap(c,'not 29',1380,700,58,seg(t,w(42,-2),w(42,-1)))
def s43(c,t,k):    # swings near 2008 record
    bg(c,k); x=CX-300; a=.55*math.sin(k*2.4)*(.4+.6*seg(k,0,1.5)); line(c,[(x,200),(x+560*math.sin(a),200+560*math.cos(a))],STEEL,8); goldbar(c,x+560*math.sin(a),200+560*math.cos(a)+60,.9,rot=a)
    wave(c,1100,1800,620,120,k,AM,8); line(c,[(1100,480),(1800,480)],RED,4,dash=[14,10]); txt(c,'2008 record',1800,450,40,RED,'Inter Display',True,al=1)
    word(c,'SWINGS',1450,250,130,t,w(43,4)); cap(c,'how hard prices moved',1450,860,48)
def s44(c,t,k):    # forecasts miss: dartboard
    bg(c,k); x,y=CX-200,560
    for q,col in enumerate((RED,PAP,RED,PAP,RED)): c.new_path(); c.arc(x,y,300-q*60,0,TAU); fill(c,col)
    for q,(dx,dy,at) in enumerate(((330,-260,.4),(-360,200,.9),(260,310,1.4))):
        u=eo(seg(k,at,at+.3)); xx=x+dx+600*(1-u); line(c,[(xx,y+dy),(xx+120,y+dy-40)],STEEL,10); poly(c,[(xx,y+dy),(xx+24,y+dy-22),(xx+30,y+dy)],DK)
    word(c,'MISS',1500,560,200,t,w(44,-3),RD,RDD)
def s45(c,t,k):    # JPM forecast $6,300
    cream(c); x0,y0=220,860; line(c,[(x0,260),(x0,y0),(1700,y0)],DK,6); u=seg(k,.3,2.2); yA=860-(5100-3000)/3600*560; yT=860-(6300-3000)/3600*560
    line(c,[(x0,yA),(x0+300,yA)],GOLD2,12); line(c,[(x0+300,yA),(x0+300+1100*u,yA+(yT-yA)*u)],GOLD2,10,dash=[24,16])
    if u>.95: coin(c,x0+1400,yT,40,sym='$')
    tag(c,'J.P. MORGAN, FEB 2026',800,200,44); word(c,'$6,300',1400,yT-110,110,t,w(45,-6),GOLD2,GOLD3); cap(c,'by end of 2026',1400,yT+130 if yT<600 else 300,48,1,DK)
def s46(c,t,k):    # actual vs call
    cream(c); x0,y0=220,860; line(c,[(x0,260),(x0,y0),(1700,y0)],DK,6); yA=860-(5100-3000)/3600*560; yT=860-(6300-3000)/3600*560; yN=860-(3643-3000)/3600*560
    line(c,[(x0,yA),(x0+300,yA),(x0+1400,yT)],GOLD2,8,dash=[24,16]); u=seg(k,.2,1.8); pts=[(x0+300+1100*i/40,yA+(yN-yA)*(i/40)**.7+20*math.sin(i)) for i in range(int(u*40)+1)]
    if len(pts)>1: line(c,pts,RED,12)
    g=seg(t,w(46,-6),w(46,-5));
    if g>0: line(c,[(x0+1470,yT),(x0+1500,yT),(x0+1500,yN),(x0+1470,yN)],RED,6)
    word(c,'42% BELOW',1150,200,110,t,w(46,-5),RD,RDD); txt(c,'$3,643',x0+1460,yN+70,50,RED,'Anton',False,a=u)
def s47(c,t,k):    # taxes move both ways (2024 cut)
    bg(c,k); u=eo(seg(t,w(47,9)-.3,w(47,9)+.6)); tower(c,520,880,hs=(200,150,200-110*u),k=k)
    calendar(c,1150,520,.9,'2024','CUT',MID); dial(c,1560,640,200,.6-.36*u,'import duty','','',col=TAXC); word(c,'15% → 6%',1450,220,120,t,w(47,9),TAXC,RDD)
def s48(c,t,k):    # what next: report drops in
    bg(c,k,stars=True); y=560+drop(t,w(48,-6),700); doc(c,CX,y,.95,'GOLD OUTLOOK 2027',6); cap(c,'World Gold Council',CX,1010,52,seg(t,w(48,-4),w(48,-3)))
    word(c,'WHAT NEXT?',CX,170,130,t,w(48,2))
def s49(c,t,k):    # three scenarios, not forecasts
    bg(c,k);
    for q in range(3): doc(c,560+q*400,620,.78,('BASELINE','DOWNSIDE','UPSIDE')[q],4,rot=(-.06,0,.06)[q])
    stamp(c,'NOT FORECASTS',1150,560,seg(t,w(49,-3),w(49,-1)+.2)); tag(c,'10 DECEMBER 2026',CX,170,46)
def scen(c,t,k,li,shape,lab,rng,col):
    bg(c,k); x0=160; pts=[]; u=seg(k,.2,2.6)
    for i in range(int(u*60)+1):
        x=x0+i*26; f=i/60; y={'flat':700+14*math.sin(i*.5),'down':700+260*f**1.3,'up':700-300*f**1.3}[shape]; pts.append((x,y))
    if shape=='flat': box(c,x0,640,1560,120,AM,0,.18)
    road(c,pts,hexc('8E7BB0'),50) if len(pts)>1 else None
    if pts: goldbar(c,pts[-1][0],pts[-1][1]-26,1.0,shine=k)
    if shape=='down':
        for q,wl in enumerate(('inflation','rates','dollar')):
            g=seg(k,.6+q*.5,1.0+q*.5); c.save(); c.translate(560+q*380,330+drop(k,1.0+q*.5,400)); box(c,-120,-60,240,120,hexc('2A2040'),14,g); txt(c,wl,0,14,40,(1,1,1),'Inter Display',True,a=g); c.restore()
    tag(c,lab,CX,150,48); word(c,rng,{'flat':1500,'down':1500,'up':560}[shape],{'flat':400,'down':360,'up':360}[shape],130,t,w(li,-3),col,RDD if col==RD else DK)
def s50(c,t,k): scen(c,t,k,50,'flat','BASELINE','±5%',AM)
def s51(c,t,k): scen(c,t,k,51,'down','DOWNSIDE','−10 TO 15%',RD)
def s52(c,t,k): scen(c,t,k,52,'up','UPSIDE','+10 TO 20%',hexc('8FCB8A'))
def rangebar(c,t,k,li,show):
    cream(c); x0,x1,y=260,1660,600; lo,hi=100000,160000; X=lambda v:x0+(x1-x0)*(v-lo)/(hi-lo)
    line(c,[(x0,y),(x1,y)],DK,6)
    for v in range(100000,160001,10000): line(c,[(X(v),y-14),(X(v),y+14)],DK,4); txt(c,f'{v/1e5:.1f}L',X(v),y+70,36,DK,'Inter Display',True)
    u=eo(seg(k,.3,1.6)) if show else eo(seg(k,.3,1.2))
    box(c,X(109668),y-140,(X(116119)-X(109668))*u,100,RED,10,.85); box(c,X(122570),y-140,(X(135473)-X(122570))*u,100,AM,10,.85); box(c,X(141924),y-140,(X(154826)-X(141924))*u,100,GRN,10,.85)
    line(c,[(X(129022),y-200),(X(129022),y+20)],DK,6); tag(c,'today ₹1.29L',X(129022),y-230,40)
    cap(c,'rupee and tax unchanged · not a forecast',CX,940,46,1,DK)
    if show: word(c,'₹1.10L',X(109668),330,110,t,w(li,3),RD,RDD); word(c,'₹1.55L',X(154826),330,110,t,w(li,-5),GRN,DK)
    else: cap(c,'WGC scenarios on India’s price',CX,200,52,1,DK)
def s53(c,t,k): rangebar(c,t,k,53,False)
def s54(c,t,k): rangebar(c,t,k,54,True)
def s55(c,t,k):    # central banks keep buying, 700 t average
    bg(c,k); box(c,260,300,760,560,hexc('2E2346'),24); box(c,290,330,700,500,hexc('1A1430'),16)
    for q in range(int(cl(seg(k,0,2.8))*30)): goldbar(c,370+(q%6)*112,800-(q//6)*80,.33,label=False)
    line(c,[(270,500),(1010,500)],AM,6,dash=[18,12]); txt(c,'10-year average',640,480,40,AM,'Inter Display',True)
    word(c,'~700 T',1460,500,170,t,w(55,-3)); cap(c,'a year, on average',1460,700,52,seg(t,w(55,-3),w(55,-2)))
def s56(c,t,k):    # India's rules shape demand
    bg(c,k); doc(c,560,560,.85,'IMPORT RULES',6,hl=2,hp=seg(k,.4,1.4)); gate(c,860,880,.5+.5*math.sin(k*1.5)*.5)
    goldbar(c,860+300*((k*.4)%1),860,.5); word(c,'DEMAND',1600,300,130,t,w(56,-2)); cap(c,'here in India',1600,480,52)
def s57(c,t,k):    # the verdict
    bg(c,k,stars=True); a=-1.1+1.0*eo(seg(k,.6,1.0)); gavel(c,CX+300,560,a,1.3)
    if k>1.0: box(c,CX+100,690,400,50,hexc('6E4426'),10)
    word(c,'THE VERDICT',CX-300,420,140,t,w(57,3)); cap(c,'gold never really falls?',CX-300,600,52)
def s58(c,t,k):    # it does fall
    cream(c); word(c,'IT FALLS',CX,220,170,t,w(58,4),RD,RDD); u=eo(seg(t,w(58,6),w(58,8)))
    for q,(v,lab) in enumerate(((29,'India'),(35,'world'))):
        x=640+q*640; box(c,x-140,380,280,500*v/35*u,RED,12,.8); txt(c,f'−{v}%',x,380+500*v/35*u+80,80,RED,'Anton',False,a=u); txt(c,lab,x,350,50,DK,'Inter Display',True)
def s59(c,t,k):    # gold price here is a stack
    bg(c,k); p=[seg(k,.1,.6),seg(k,.9,1.4),seg(k,1.8,2.3)]
    tower(c,CX,900,hs=(210,170,150),p=p,wd=600,labs=('world price','currency','tax'),subs=(None,None,None),k=k); word(c,'STACKED',CX,170,130,t,w(59,-1))
def s60(c,t,k):    # bottom fell, top rose
    bg(c,k); u=eo(seg(t,w(60,6)-.3,w(60,6)+.5)); v=eo(seg(t,w(60,-4)-.3,w(60,-4)+.5)); tower(c,700,900,hs=(260-90*u,170,90+80*v),k=k)
    cap(c,'bottom fell',1450,480,56,u); cap(c,'top softened it',1450,640,56,v); word(c,'ANY FLOOR',1450,250,110,t,w(60,0))
def s61(c,t,k):    # day of buying
    bg(c,k); x0,x1=200,1720; line(c,[(x0,640),(x1,640)],STEEL,8)
    for q,yr in enumerate(range(2019,2027)):
        x=x0+(x1-x0)*q/7; line(c,[(x,620),(x,660)],STEEL,6); txt(c,str(yr),x,720,40,(1,1,1),'Inter Display',True)
    for q in range(5):
        at=.4+q*.5; u=seg(k,at,at+.3)
        if u>0: x=x0+(x1-x0)*[.1,.35,.6,.85,.98][q]; coin(c,x,560-40*eb(u)+40,34*eb(u),sym='')
    word(c,'DAY OF BUYING',CX,250,120,t,w(61,-11)); cap(c,'changes the picture',CX,880,54,seg(t,w(61,2),w(61,3)))
def s62(c,t,k):    # recap
    bg(c,k); tower(c,700,900,hs=(150,170,170),k=k); box(c,700-260,900-150,520,150,RED,4,.35+.15*math.sin(k*4))
    word(c,'3 FLOORS',1450,380,140,t,w(62,4)); cap(c,'world floor fell hardest',1450,580,54,seg(t,w(62,-3),w(62,-2)))
def s63(c,t,k):    # question
    bg(c,k,stars=True); box(c,300,280,560,520,hexc('2A2040'),18); box(c,320,300,520,480,PAP,10); txt(c,"TODAY'S RATE",580,370,46,DK,'Inter Display',True)
    for q,(lab,v) in enumerate((('24K','₹ ••••••'),('22K','₹ ••••••'),('18K','₹ ••••••'))): txt(c,lab,400,480+q*100,48,DK,'Anton',False,al=0); txt(c,v,780,480+q*100,48,DK,'Anton',False,al=1)
    c.new_path(); c.arc(1300,500,150,0,TAU); fill(c,hexc('3E8EA8')); [line(c,[(1150,500+q*50),(1450,500+q*50)],hexc('5AB0C4'),4) for q in (-2,-1,0,1,2)]
    big(c,'?',1600,560,320,AM,DK,p=seg(k,.3,.6),rot=.06*math.sin(k*3)); cap(c,'world price, or shop board?',CX,960,52,seg(t,w(63,-8),w(63,-7)))
def s64(c,t,k):    # close
    bg(c,k,stars=True); glow(c,CX,640,600,(1,.9,.6),.3); goldbar(c,CX,760,2.0+.02*k,shine=k); cap(c,'Beyond The Stack',CX,940,52,seg(k,.4,.9))
SC=[(i,globals()[f's{i}']) for i in range(65)]
def draw(c,t):
    li=0
    for i in range(len(L)):
        if t>=L[i]-.1: li=i
    li=min(li,64); SC[li][1](c,t,t-(L[li]-.1) if li else t)
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        st=float(sys.argv[3]) if len(sys.argv)>3 else 1.5; ts=[]; x=.6
        while x<END: ts.append(x); x+=st
        sheet(draw,ts,sys.argv[2],n=6)
    elif sys.argv[1]=='scenes':
        a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else 65; ts=[]
        for i in range(a,min(b,65)):
            s=L[i]; e=L[i+1]-.1 if i+1<len(L) else END
            ts+=[s+.35,(s+e)/2,e-.2]
        sheet(draw,ts,sys.argv[2],n=6)
    else: render(draw,END,sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
