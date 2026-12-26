"""LONG-015 N1 film: RBI hiked to 6% - what happens to a Rs 30 lakh home loan EMI.
python3 film.py sheet OUT.png [step] | python3 film.py video OUT.mp4 [audio] | python3 film.py scenes OUT.png"""
import os,sys,json,math,random; os.environ['FULLFRAME_WIDE']='1'
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ.get('SKILL','/root/work/skill'))
from engine.fullframe import *
from engine import fullframe as ff
NAVY=[hexc(v) for v in PALETTES['navy']]
_g=ff.grad
def grad(c,cols,**k):            # one palette: every full-screen ground is the navy ground
    if k or len(cols)<2: return _g(c,cols,**k)
    return _g(c,NAVY)
FLOOR=hexc('0A1530'); FLOOR2=hexc('163A5C')
TLF=os.environ.get('TIMING',os.path.join(HERE,'voice','lines.json'))
TL=json.load(open(TLF)); LN,WD,END=TL['lines'],TL['words'],TL['total']; L=[l[0] for l in LN]; E=[l[1] for l in LN]
def w(l,k): return WD[l][k][1]
exec(open(os.path.join(HERE,'opening_body.py')).read())
GRN=hexc('4E9C5B'); GRN2=hexc('8FCB8A'); STEEL=hexc('C9D3DA'); MID=hexc('1B3F73')
def nav(c,k=0,flo=True,stars=False):
    grad(c,[]) if False else _g(c,NAVY)
    if stars:
        r=random.Random(9)
        for q in range(40): c.new_path(); c.arc(r.random()*W,r.random()*520,1.5+r.random()*2.5,0,TAU); fill(c,(1,1,1),.25+.2*math.sin(k*2+q))
    if flo: c.rectangle(0,900,W,180); fill(c,FLOOR)
def emibox(c,x,y,s,label='ONE EMI',amt='₹24,168',lid=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-480,-95,960,190,AM,24); txt(c,f'{label}   {amt}',0,30,88,DK,'Anton',False)
    c.save(); c.translate(-480,-140); c.rotate(-1.9*lid); box(c,0,-50,960,110,hexc('E0A012'),24); c.restore(); c.restore()
def coin(c,x,y,r=34,a=1): c.new_path(); c.arc(x,y,r,0,TAU); fill(c,AM,a); c.new_path(); c.arc(x,y,r*.72,0,TAU); c.set_source_rgba(*hexc('C9851A'),a); c.set_line_width(4); c.stroke(); txt(c,'₹',x,y+r*.36,r,DK,'Inter Display',True,a=a)
def doc(c,x,y,s,title,lines=6,rot=0,hl=-1,hp=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-260,-340,520,680,PAP,14); box(c,-260,-340,520,96,MID,14); txt(c,title,0,-278,40,(1,1,1),'Inter Display',True)
    for q in range(lines):
        yy=-200+q*72; ww=(420,380,440,300,410,360,430,320)[q%8]
        if q==hl and hp>0: box(c,-216,yy-10,ww*hp+16,40,AM,6,.85)
        box(c,-210,yy,ww,18,(.62,.62,.58),6)
    c.restore()
def road(c,x0,x1,y,h=140,extra=0,col=hexc('3B4250')):
    box(c,x0,y,x1-x0,h,col,10); [box(c,x0+30+q*90,y+h/2-6,46,12,(1,1,1),4,.8) for q in range(int((x1-x0-40)//90))]
    if extra>0: box(c,x1-extra,y,extra,h,RED,0,.55)
def flag(c,x,y): line(c,[(x,y),(x,y-300)],(1,1,1),10); [box(c,x+4+(q%4)*30,y-300+(q//4)*30,30,30,(1,1,1) if (q+q//4)%2 else (.05,.05,.08),0) for q in range(12)]
def car(c,cx,y): box(c,cx-80,y-64,170,64,AM,18); box(c,cx-44,y-102,96,50,AM,16); box(c,cx-30,y-92,66,34,hexc('CFE5F0'),8); [ (c.new_path(),c.arc(cx+q,y+4,20,0,TAU),fill(c,(.05,.05,.08))) for q in (-42,50)]
def bars(c,x,y,parts,full=900,h=150):
    xx=x
    for v,col,lab in parts:
        ww=full*v; box(c,xx,y,ww,h,col,10)
        if lab and ww>150: txt(c,lab,xx+ww/2,y+h/2+18,48,(1,1,1),'Inter Display',True)
        xx+=ww
def thermo(c,x,y,v,lim=6.0):
    box(c,x-46,y-560,92,560,PAP,46); c.new_path(); c.arc(x,y+30,80,0,TAU); fill(c,RED); hh=560*(v/8); box(c,x-26,y-hh,52,hh+20,RED,26)
    ly=y-560*(lim/8); line(c,[(x-120,ly),(x+120,ly)],AM,8,dash=[22,14]); txt(c,'6% limit',x+150,ly+16,44,AM,'Inter Display',True,al=0)
def pin(c,x,y): c.new_path(); c.arc(x,y,14,0,TAU); fill(c,RED)

# ---------------- new scenes, one per line (some lines share) ----------------
def s_promise(c,t,k):          # 6: quiet vs loud, weighed
    nav(c,k); glow(c,CX,520,900,(.75,.85,1),.25); u=eio(seg(k,.3,1.6)); th=.16*u+.02*math.sin(k*3)*u
    c.save(); c.translate(CX,560); box(c,-30,0,60,340,STEEL,8); c.rotate(th); box(c,-560,-20,1120,40,STEEL,16)
    for sx,lab,col,sz in ((-480,'LOUD',RED,.8),(480,'QUIET',hexc('3E7CB8'),1.25)):
        line(c,[(sx,0),(sx-120,220)],STEEL,6); line(c,[(sx,0),(sx+120,220)],STEEL,6); box(c,sx-170,220,340,30,STEEL,12)
        c.save(); c.translate(sx,220); c.scale(sz,sz); bundle(c,0,0,200,70,G1,G2,PAP); bundle(c,10,-73,200,70,G1,G2,PAP) if sz>1 else None; c.restore()
        txt(c,lab,sx,330,64,(1,1,1),'Anton',False)
    c.restore(); word(c,'WHICH COSTS MORE?',CX,170,140,t,w(6,3))
def s_interest(c,t,k):         # 16: first month's interest
    nav(c,k); glow(c,560,560,800,(.75,.85,1),.3); o=eio(seg(k,.1,.9)); emibox(c,560,700,.62,lid=o)
    if o>.3:
        g=seg(o,.3,1); hh=320*g; box(c,560-260,560-hh,520*20000/25093,hh,RED,12); box(c,560-260+520*20000/25093,560-hh,520*5093/25093,hh,GRN,12)
        txt(c,'interest',560-260+260*20000/25093,560-hh-30,48,(1,1,1),'Inter Display',True,a=g)
    cap(c,'month one, at 8%',1400,330,56); word(c,'₹20,000',1400,560,220,t,w(16,-1),RD,RDD); cap(c,'goes to interest',1400,790,56,seg(t,w(16,-1)+.2,w(16,-1)+.4))
def s_rent(c,t,k):             # 17: rent on the money owed
    nav(c,k,stars=True); bank(c,1500,900,1.05,hexc('5C8FB8'),None); pile(c,430,900,8,380,46,1)
    txt(c,'still owed',430,420,52,(1,1,1),'Inter Display',True)
    for q in range(6):
        u=(k*.55+q/6)%1
        if k*.6>q/6: x=620+u*720; y=600-220*math.sin(u*math.pi); coin(c,x,y,32)
    word(c,'RENT',CX,180,190,t,w(17,3)); cap(c,'on the money still owed',CX,1010,56,seg(t,w(17,-4),w(17,-3)))
def split_scene(c,t,k,li,emi,lab,col,sub):
    blit(c,CREAM); c.save(); camera(c,1+.01*k); tag(c,lab,CX,120,44,(1,1,1),col); u=eo(seg(k,.2,1.0))
    bars(c,260,300,[(20000/25093*u,RED,'interest ₹20,000'),((emi-20000)/25093*u,GRN,'')],full=1400,h=170)
    txt(c,'EMI ₹'+inr(emi),260,270,48,DK,'Inter Display',True,al=0)
    pile(c,560,990,7,520,56,1); sl=seg(k,1.2,2.2)
    if sl>0: c.save(); c.translate(560+5+620*eo(sl),990-7*59-10-200*math.sin(sl*math.pi)); bundle(c,0,0,520*(emi-20000)/5093*.8,56,G1,G2,PAP); c.restore()
    word(c,'₹'+inr(emi-20000),1480,680,200,t,w(li,sub),GRN,DK); cap(c,'cuts the loan',1480,870,56,1,DK); c.restore()
def s_loud(c,t,k): split_scene(c,t,k,18,25093,'LOUD WAY',RED,3)
def s_silent(c,t,k): split_scene(c,t,k,19,24168,'SILENT WAY',hexc('3E7CB8'),5)
def s_gap(c,t,k):              # 20: small gap
    blit(c,CREAM); u=eo(seg(k,.2,1)); box(c,360,340,1000*5093/5093*u,150,GRN,12); box(c,360,560,1000*4168/5093*u,150,GRN,12,.75)
    txt(c,'loud',330,440,48,DK,'Inter Display',True,al=1); txt(c,'silent',330,660,48,DK,'Inter Display',True,al=1)
    g=seg(k,1.1,1.6)
    if g>0: x0=360+1000*4168/5093; box(c,x0,560,(1000-1000*4168/5093)*g,150,RED,0,.35); line(c,[(x0,740),(x0,770),(1360,770),(1360,740)],RED,6)
    cap(c,'left over to cut the loan',CX,200,56,1,DK); word(c,'₹925',1110,900,150,t,w(20,-3),RD,RDD); cap(c,'a month',1460,900,52,g,DK)
def s_shrink(c,t,k):           # 21: piles shrink at different speeds
    nav(c,k); m=int(1+min(36,k*9)); txt(c,f'month {m}',CX,150,72,(1,1,1),'Anton',False)
    for x,lab,E_ in ((520,'LOUD',25093.2),(1400,'SILENT',24167.8)):
        B=3000000; paid=0
        for _ in range(m): pr=E_-B*.08/12; B-=pr; paid+=pr
        n=max(1,int(paid/22000)); pile(c,x,880,n,400,46,1); tag(c,lab,x,990,44); txt(c,'₹'+inr(round(paid,-2)),x,880-n*49-60,72,AM,'Anton',False)
    cap(c,'loan paid off so far',CX,250,54,seg(k,.6,.9))
def s_snow(c,t,k):             # 22: snowball rolling the wrong way
    nav(c,k,flo=False,stars=True); poly(c,[(0,380),(W,980),(0,980)],hexc('9FB4C8')); u=seg(k,.2,4.0); x=200+u*1350; y=380+600*(x/W)-40; r=50+150*u
    c.save(); c.translate(x,y-r); c.rotate(u*14); c.new_path(); c.arc(0,0,r,0,TAU); fill(c,(1,1,1)); line(c,[(-r*.6,0),(r*.6,0)],(.8,.86,.92),6); c.restore()
    txt(c,'interest',x,y-2*r-24,48,(1,1,1),'Inter Display',True); word(c,'SNOWBALL',1350,220,170,t,w(22,-5))
def chart(c,k,show_silent=0,dot=0,extra=0):
    blit(c,CREAM); x0,y0,x1,y1=220,860,1700,220; line(c,[(x0,y1-20),(x0,y0),(x1+60,y0)],DK,6)
    for yr in (0,5,10,15,20,22): xx=x0+(x1-x0)*yr/22; txt(c,str(yr),xx,y0+56,40,DK,'Inter Display',True)
    txt(c,'years',x1+40,y0+110,40,DK,'Inter Display',True); txt(c,'₹30 lakh',x0+20,y1-30,44,DK,'Inter Display',True,al=0)
    def curve(r,E_,n,col,p):
        i=r/1200; pts=[]; B=3000000; m=0
        while B>0 and m<=n*p: pts.append((x0+(x1-x0)*m/12/22,y0-(y0-y1)*B/3000000)); B=B*(1+i)-E_; m+=1
        if len(pts)>1: line(c,pts,col,12)
        return pts
    a=curve(8,25093.2,240,GRN,seg(k,.1,1.6))
    if show_silent: b=curve(8,24167.8,265,RED,show_silent)
    return a
def s_slope(c,t,k): chart(c,k); cap(c,'amount owed, example loan',CX,130,54,1,DK)
def s_slope2(c,t,k):
    a=chart(c,k+2);
    if a: p=a[min(len(a)-1,int(seg(k,.2,2.4)*(len(a)-1)))]; c.new_path(); c.arc(*p,22,0,TAU); fill(c,AM)
    word(c,'20 YEARS',1240,320,140,t,w(24,-3),GRN,DK); cap(c,'loud way',1240,450,52,1,DK)
def s_slope3(c,t,k):
    chart(c,9,show_silent=seg(k,.2,2.5)); g=seg(k,2.3,2.8); xa=220+1480*20/22; xb=220+1480*22.04/22
    if g>0: line(c,[(xa,900),(xa,930),(xb,930),(xb,900)],RED,6)
    word(c,'+25 MONTHS',1180,420,150,t,w(25,-3),RD,RDD); cap(c,'silent way: flatter, longer',1180,580,52,1,DK)
def s_months(c,t,k):           # 26: each extra month
    nav(c,k); n=int(min(25,k*7));
    for q in range(n):
        x=200+(q%9)*190; y=330+(q//9)*200; box(c,x,y,160,170,PAP,10); box(c,x,y,160,44,RED,10); txt(c,str(q+1),x+80,y+128,64,DK,'Anton',False)
    cap(c,'month 241, 242, 243 ...',CX,140,56); word(c,'₹24,168',CX,1000,120,t,w(26,-1)) if k>1 else None
def s_sixlakh(c,t,k):          # 27: they add up
    blit(c,CREAM); u=seg(k,.1,2.2); pile(c,560,880,12,440,44,u); v=592664*eo(u); word(c,'₹'+inr(round(v,-3)),1350,480,190,t,w(27,1),RD,RDD)
    cap(c,'25 extra payments',1350,680,54,1,DK); tag(c,'= the whole gap',1350,820,46) if t>w(27,-4) else None
def s_forever(c,t,k):          # 28: stretch forever?
    nav(c,k); u=seg(k,.1,2.5); road(c,100,600+1200*eio(u),640); flag(c,600+1200*eio(u)-10,640)
    word(c,'FOREVER?',CX,260,200,t,w(28,4));
    if t>w(28,-3): doc(c,1640,420,.5,'IN WRITING',rot=.1*(1-seg(t,w(28,-3),w(28,-3)+.3)))
def s_circular(c,t,k):         # 29: the circular
    nav(c,k); y=560+drop(t,L[29]+.2,900)*0.6; doc(c,560,y,1.25,'RBI CIRCULAR',lines=7)
    word(c,'18 AUG 2023',1380,420,150,t,w(29,2)); cap(c,'resetting floating rates',1380,600,54,seg(k,1.2,1.5)); cap(c,'(simplified drawing)',1380,700,44,seg(k,1.2,1.5))
def s_options(c,t,k):          # 30: three choices
    nav(c,k); labs=['HIGHER EMI','LONGER LOAN','A MIX']; ats=[w(30,6),w(30,9),w(30,-1)]
    for q,(lab,at) in enumerate(zip(labs,ats)):
        x=380+q*580; on=t>at-.1; y=drop(t,at,800)
        if t>at-.35: box(c,x-240,330+y,480,420,PAP if on else MID,24); txt(c,lab,x,540+y,78,DK,'Anton',False); c.new_path(); c.arc(x,690+y,30,0,TAU); fill(c,GRN if on else (.5,.5,.5))
    cap(c,'at a reset, the borrower picks',CX,170,58)
def s_prepay(c,t,k):           # 31: prepay part or all
    nav(c,k); pile(c,700,890,9,420,46,1); u=eio(seg(k,.6,2.2));
    c.save(); c.translate(700,890-9*49+60-500*u); bundle(c,0,0,420,46,G1,G2,PAP); bundle(c,8,-49,420,46,G1,G2,PAP); bundle(c,0,-98,420,46,G1,G2,PAP); c.restore()
    line(c,[(700,0),(700,890-9*49-60-500*u-40)],STEEL,8)
    word(c,'PREPAY',1450,480,190,t,w(31,1)); cap(c,'part or all, any time',1450,660,54,seg(k,1,1.3))
def s_statement(c,t,k):        # 32: quarterly statement
    nav(c,k); q=min(3,int(k*1.2));
    for i in range(q+1): x=180+i*250; box(c,x-120,640,240,200,PAP,14); txt(c,f'Q{i+1}',x,770,72,DK,'Anton',False)
    doc(c,1460,560,.95,'STATEMENT',lines=5)
    txt(c,f'payments left: {238-3*q}',1460,760,48,DK,'Inter Display',True)
    cap(c,'every quarter',560,300,58)
def s_stopline(c,t,k):         # 33: one line, hard stop
    nav(c,k); doc(c,560,560,1.2,'RBI CIRCULAR',lines=7,hl=4,hp=eo(seg(k,.2,1.4)))
    u=eb(seg(t,w(33,5)-.1,w(33,5)+.4)); c.save(); c.translate(1380,800); line(c,[(-260,0),(-260,-300)],STEEL,14); c.rotate(-math.pi/2*(1-u)); box(c,-260,-330,620,70,RED,12); [box(c,-200+q*130,-330,60,70,(1,1,1),0) for q in range(4)]; c.restore()
    word(c,'HARD STOP',1380,300,150,t,w(33,5))
def s_negam(c,t,k):            # 34: negative amortisation
    nav(c,k); g=seg(k,.3,2.4); r=150+120*math.sin(min(g,1)*math.pi/2)*(1 if k<1.6 else 1-seg(k,1.6,2.2)*.5)
    c.new_path(); c.arc(520,560,r,0,TAU); fill(c,RED,.85); txt(c,'owed',520,580,56,(1,1,1),'Inter Display',True); line(c,[(520,560+r),(520,900)],STEEL,4)
    if k>1.4: box(c,300,560-r-40,440,30,STEEL,10)
    cap(c,'must not cause',1380,330,56); word(c,'NEGATIVE',1380,500,150,t,w(34,-2)); word(c,'AMORTISATION',1380,690,110,t,w(34,-1))
def s_cantgrow(c,t,k):         # 35: owed can't grow even when paid
    nav(c,k); pile(c,560,880,6,400,46,1);
    for q in range(5):
        u=seg(k,.3+q*.45,.6+q*.45)
        if u>0: x=1080+q*150; line(c,[(x,520),(x+30,555),(x+90,470)],GRN2,16,a=u)
    cap(c,'every payment made',1380,400,54); word(c,'CAN\'T GROW',1380,740,170,t,w(35,6))
def s_test(c,t,k):             # 36: how far? test it
    nav(c,k); road(c,100,1820,640); flag(c,1700,640); car(c,200+(k*160)%1300,690)
    word(c,'HOW FAR?',CX,240,200,t,w(36,4)); cap(c,'a test with the example loan',CX,960,54,seg(t,w(36,-4),w(36,-3)))
def s_lock(c,t,k):             # 37: payment locked, rate dial up
    nav(c,k); x,y,R=1320,700,330; u=eio(seg(k,1.2,3.2)); c.new_path(); c.arc(x,y,R,math.pi,TAU); c.close_path(); fill(c,PAP)
    a=math.pi+u*.8*math.pi; line(c,[(x,y),(x+(R-60)*math.cos(a),y+(R-60)*math.sin(a))],RED,18); c.new_path(); c.arc(x,y,36,0,TAU); fill(c,DK); txt(c,'RATE',x,y+90,64,(1,1,1),'Anton',False)
    box(c,220,400,560,240,AM,24); txt(c,'₹24,168',500,560,110,DK,'Anton',False); box(c,450,300,100,120,STEEL,40); box(c,420,360,160,120,hexc('7C8896'),14)
    cap(c,'payment locked',500,740,54)
STRETCH=[(8.0,24.52,38),(8.5,59.53,39),(9.0,117.8,40),(9.5,274.6,41)]
def s_stretch(c,t,k):          # 38-41: the road grows
    nav(c,k,stars=True); c.rectangle(0,560,W,520); fill(c,FLOOR2); cur=0
    for i,(r,m,li) in enumerate(STRETCH):
        if t>=L[li]-.1: cur=i
    r,m,li=STRETCH[cur]; prev=STRETCH[cur-1][1] if cur else 0; u=eio(seg(t,L[li],L[li]+.8)); mm=prev+(m-prev)*u
    full=1800; base=full*240/(240+280); x1=60+base+(full-base)*mm/280
    road(c,60,x1,660,extra=x1-60-base); flag(c,x1-10,660); line(c,[(60+base,660),(60+base,610)],(1,1,1),8); tag(c,'year 20',60+base,580,38)
    word(c,f'{r:g}%',420,300,190,t,L[li]+.05); word(c,f'+{mm/12:.0f} YEARS' if cur else '+2 YEARS',1340,300,150,t,L[li]+.3,RD if cur==3 else AM,RDD if cur==3 else DK)
    cap(c,'same payment, longer road',CX,960,52)
def s_never(c,t,k):            # 42: only interest, never ends
    nav(c,k); x=560; box(c,x-220,360,440,460,(.75,.85,.95),20,.25); lev=.55+.02*math.sin(k*4); box(c,x-210,820-450*lev,420,450*lev,hexc('3E7CB8'),14)
    for q in range(6): u=(k*1.4+q/6)%1; c.new_path(); c.arc(x-120+30*math.sin(q),300+u*220,10,0,TAU); fill(c,RED,.9)
    for q in range(6): u=(k*1.4+q/6)%1; c.new_path(); c.arc(x+120,860+u*120,10,0,TAU); fill(c,hexc('8FC3D8'),.9)
    txt(c,'interest in',x-120,270,44,(1,1,1),'Inter Display',True); txt(c,'payment out',x+150,1040,44,(1,1,1),'Inter Display',True)
    word(c,'9.67%',1380,380,230,t,w(42,2)); word(c,'NEVER ENDS',1380,700,150,t,w(42,-1),RD,RDD)
def s_oneway(c,t,k):           # 43: only a higher payment
    nav(c,k); road(c,100,1100,660); box(c,1060,520,60,300,RED,10); u=eb(seg(t,w(43,-2)-.1,w(43,-2)+.4));
    c.save(); c.translate(1500,820); c.scale(1,max(.01,u)); box(c,-90,-380,180,380,AM,14); poly(c,[(-170,-380),(0,-560),(170,-380)],AM); c.restore()
    word(c,'HIGHER PAYMENT',CX,200,150,t,w(43,-2))
def s_pipes(c,t,k):            # 44: does repo reach the loan
    nav(c,k); bank(c,340,880,.9,hexc('D8C9A0'),'RBI')
    for q in range(4):
        x=880+q*290; bank(c,x,880,.5,hexc('5C8FB8'),None); line(c,[(560,520),(x,520),(x,620)],STEEL,14)
        u=(k*.6+q*.2)%1; px=560+(x-560)*u; c.new_path(); c.arc(px,520,18,0,TAU); fill(c,AM)
    word(c,'DOES IT REACH?',CX,200,150,t,w(44,2)); cap(c,"the banks' own notices",CX,1010,54,seg(t,w(44,-5),w(44,-4)))
def s_sbi(c,t,k):              # 45: SBI 8.15 -> 8.65
    blit(c,CREAM); bank(c,500,820,1.0,hexc('5C8FB8'),'SBI'); u=eio(seg(t,w(45,-3),w(45,-1)+.3)); v=8.15+.5*u
    cap(c,'external benchmark rate',1360,300,54,1,DK); big(c,f'{v:.2f}%',1360,560,250,AM,DK,p=1); cap(c,'was 8.15%',1360,800,52,seg(u,.8,1),DK)
def s_banks(c,t,k):            # 46: four banks, +0.50 each (chart 1)
    blit(c,CREAM); B=[('SBI',8.15,8.65),('Bank of Baroda',8.15,8.65),('ICICI Bank',8.65,9.15),('Union Bank',8.25,8.75)]
    for q,(n,a,b) in enumerate(B):
        x=330+q*420; u=eio(seg(k,.6+q*.35,1.2+q*.35)); h1=(a-7)*200; h2=(b-a)*200*u
        box(c,x-110,860-h1,220,h1,hexc('7C8896'),8); box(c,x-110,860-h1-h2,220,h2,RED,8)
        txt(c,f'{a+(b-a)*u:.2f}%',x,860-h1-h2-30,52,DK,'Anton',False); txt(c,n,x,920,40,DK,'Inter Display',True)
    line(c,[(150,860),(1780,860)],DK,6); cap(c,'benchmark rates, Dec 2026',CX,110,54,1,DK); word(c,'+0.50 EACH',CX,240,110,t,w(46,-3),RD,RDD)
def blocks(c,k,lift=0):
    blit(c,CREAM); x=560; b0=960; hb=500+90*lift; hs=170
    box(c,x-300,b0-hb,600,hb,hexc('3E7CB8'),12); txt(c,'benchmark',x,b0-hb/2+20,72,(1,1,1),'Inter Display',True)
    box(c,x-300,b0-hb-hs-8,600,hs,AM,12); txt(c,'spread',x,b0-hb-hs/2+14,72,DK,'Inter Display',True)
    line(c,[(x+330,b0-hb-hs-8),(x+450,b0-hb-hs-8)],DK,6); txt(c,'loan rate',x+470,b0-hb-hs+10,56,DK,'Inter Display',True,al=0)
    if lift>0: box(c,x-300,b0-500-90*lift,600,90*lift,RED,0,.5)
def s_spread(c,t,k): blocks(c,k); word(c,'BENCHMARK',1400,560,130,t,w(47,4)); word(c,'+ SPREAD',1400,740,130,t,w(47,-1)); cap(c,'a fixed extra on top',1400,900,52,seg(t,w(47,-1),w(47,-1)+.3),DK)
def s_lands(c,t,k): u=eio(seg(t,w(48,-6),w(48,-1)+.4)); blocks(c,k,u); word(c,'+0.5',1450,460,200,t,w(48,-4),RD,RDD); cap(c,'the spread stays put',1450,680,56,1,DK)
def s_reset(c,t,k):            # 49: reset at least once every 3 months
    nav(c,k); mo=['JAN','FEB','MAR','APR','MAY','JUN']
    for q,m in enumerate(mo):
        x=250+q*285; hi=q in (2,5); box(c,x-120,420,240,260,PAP,14); box(c,x-120,420,240,70,RED if hi else MID,14); txt(c,m,x,475,48,(1,1,1),'Inter Display',True)
        if hi: txt(c,'reset',x,610,56,DK,'Anton',False)
    u=(k*.5)%1; c.new_path(); c.arc(250+u*1425,760,20,0,TAU); fill(c,AM)
    word(c,'EVERY 3 MONTHS',CX,230,140,t,w(49,-3)); cap(c,'at least once',CX,880,54,seg(t,w(49,-6),w(49,-5)))
def s_fixed(c,t,k):            # 50: fixed loan doesn't move
    nav(c,k); pts=[(150+q*20,620-60*math.sin(q*.35+k*2)-q*2*seg(k,0,2)) for q in range(80)]; line(c,pts,AM,12); line(c,[(150,820),(1750,820)],STEEL,16)
    txt(c,'floating',1760,560,52,AM,'Inter Display',True,al=1); txt(c,'fixed',1760,900,52,STEEL,'Inter Display',True,al=1)
    word(c,'FIXED: NO CHANGE',CX,210,140,t,w(50,1))
def s_prices(c,t,k):           # 51: prices
    nav(c,k);
    for q in range(5):
        x=300+q*330; y=760-((k*120+q*90)%420); box(c,x-110,y-60,220,120,PAP,16); txt(c,'₹'+str(40+q*15+int(k*3)),x,y+20,64,DK,'Anton',False)
    word(c,'PRICES',CX,240,200,t,w(51,-1))
def s_infl(c,t,k):             # 52: inflation 6.1% Oct
    nav(c,k); v=5.2+0.9*eio(seg(k,.3,2.2)); thermo(c,520,820,v)
    word(c,'6.1%',1380,440,240,t,w(52,3),RD,RDD); cap(c,'retail inflation, October 2026',1380,680,52,seg(k,.5,.8))
def s_spend(c,t,k):            # 53: borrow and spend less
    nav(c,k); sp=1-seg(k,.4,2.6)*.7; x=300+(k*260*sp)%1200; box(c,x-220,560,440,260,STEEL,18); line(c,[(x-220,560),(x-300,470)],STEEL,14); [ (c.new_path(),c.arc(x+q,860,44,0,TAU),fill(c,DK)) for q in (-140,140)]
    for q in range(int(8*sp)): coin(c,x-170+q*48,520-(q%2)*36,40)
    word(c,'A LITTLE LESS',CX,240,150,t,w(53,-3)); cap(c,'dearer loans',CX,960,54)
def s_pipe2(c,t,k):            # 54: cools prices; loan is a pipe
    nav(c,k); bank(c,330,880,.85,hexc('D8C9A0'),'RBI');
    for q in range(3):
        x=900+q*380; house(c,x,880,.7,GR,RF,TEAL); line(c,[(560,480),(x,480),(x,600)],hexc('8FC3D8'),18)
        u=(k*.5+q*.3)%1; c.new_path(); c.arc(560+(x-560)*u,480,16,0,TAU); fill(c,(1,1,1))
    word(c,'COOL PRICES',CX,200,150,t,w(54,4)); cap(c,'the home loan is one pipe',CX,1010,54,seg(t,w(54,-6),w(54,-5)))
def s_fiveyr(c,t,k):           # 55: after five years
    nav(c,k); y=min(5,int(k*2.2)); txt(c,str(y),520,640,380,AM,'Anton',False); txt(c,'years paid',520,800,56,(1,1,1),'Inter Display',True)
    pile(c,1380,880,10-int(y*.3),420,46,1); word(c,'NOT NEW',1380,260,160,t,w(55,3))
def s_mid(c,t,k):              # 56: 26 lakh owed, +747
    blit(c,CREAM); pile(c,480,860,8,420,46,1); word(c,'₹26 LAKH',480,960,130,t,w(56,1)); cap(c,'still owed (example)',480,200,52,1,DK)
    word(c,'+₹747',1380,500,230,t,w(56,-4)); cap(c,'loud way, a month',1380,720,52,seg(t,w(56,-3),w(56,-2)),DK)
def s_mid2(c,t,k):             # 57: +11 months
    nav(c,k); u=eio(seg(k,.4,1.6)); road(c,100,1400+260*u,640,extra=260*u); flag(c,1390+260*u,640)
    word(c,'+11 MONTHS',CX,260,190,t,w(57,4)); cap(c,'silent way',CX,960,54)
def s_mid3(c,t,k):             # 58: 1.3 vs 2.7 lakh (chart)
    blit(c,CREAM); line(c,[(220,860),(1700,860)],DK,8); pile(c,560,856,4,420,40,seg(k,.2,1.2)); pile(c,1360,856,8,420,40,seg(t,w(58,-4),w(58,-1)))
    word(c,'₹1.3 LAKH',560,480,140,t,w(58,-8)); word(c,'₹2.7 LAKH',1360,340,140,t,w(58,-3),RD,RDD)
    tag(c,'LOUD WAY',560,945); tag(c,'SILENT WAY',1360,945,42,(1,1,1),hexc('3E7CB8')); cap(c,'extra paid, loan reset after 5 years (example)',CX,1040,38,1,DK)
def s_board(c,t,k):            # 59: put the clues together
    nav(c,k,flo=False); box(c,160,140,1600,800,hexc('9A6238'),20); box(c,190,170,1540,740,hexc('C9A46A'),12)
    P=[(450,360,'EMI split'),(1450,360,'the slope'),(450,700,'the rule'),(1450,700,'bank notices')]
    for q,(x,y,l) in enumerate(P):
        u=seg(k,.1+q*.25,.4+q*.25)
        if u>0: box(c,x-200,y-110,400,220,PAP,8,u); txt(c,l,x,y+16,52,DK,'Inter Display',True,a=u); pin(c,x,y-100)
    g=seg(k,1.2,2.0)
    if g>0:
        for a,b in ((0,3),(1,2)): line(c,[P[a][:2],(P[a][0]+(P[b][0]-P[a][0])*g,P[a][1]+(P[b][1]-P[a][1])*g)],RED,5)
def s_moves(c,t,k):            # 60: moves cost to the end, where it grows
    nav(c,k); line(c,[(120,720),(1800,720)],STEEL,10); u=eio(seg(k,.3,3.0)); x=200+1450*u; s=1+1.6*u
    c.save(); c.translate(x,720); c.scale(s,s); box(c,-50,-100,100,100,RED,10); c.restore(); txt(c,'cost',x,700-100*s-20,48,(1,1,1),'Inter Display',True)
    txt(c,'now',200,800,48,(1,1,1),'Inter Display',True); txt(c,'the end',1650,800,48,(1,1,1),'Inter Display',True)
    word(c,'NOT FREE',CX,220,170,t,w(60,4))
def s_compare(c,t,k):          # 61: half point 2 yrs, full point 5
    nav(c,k);
    for y,lab,ext,at,txt_ in ((420,'+0.5 point',.11,w(61,-9),'+2 YEARS'),(760,'+1 point',.26,w(61,-1),'+5 YEARS')):
        u=eio(seg(t,at-.4,at+.4)); x1=1100+700*ext*u; road(c,420,x1,y-60,h=120,extra=700*ext*u); txt(c,lab,380,y+16,52,(1,1,1),'Inter Display',True,al=1)
        if t>at-.1: txt(c,txt_,x1+30,y+20,72,AM,'Anton',False,al=0)
    cap(c,'same payment, example loan',CX,200,56)
def s_switches(c,t,k):         # 62: when it works out differently
    nav(c,k); labs=['older loan','rates fall','part paid early']; ats=[w(62,-14),w(62,-10),w(62,-4)]
    for q,(l,at) in enumerate(zip(labs,ats)):
        x=380+q*580; on=t>at; box(c,x-120,420,240,360,MID,60); c.new_path(); c.arc(x,(500 if on else 700),90,0,TAU); fill(c,AM if on else (.6,.6,.6)); txt(c,l,x,880,52,(1,1,1),'Inter Display',True)
    word(c,'IT CHANGES IF',CX,230,140,t,w(62,1))
def s_recap(c,t,k):            # 63: one rate, two ways
    nav(c,k); bank(c,CX,640,1.0,hexc('D8C9A0'),None); u=eio(seg(k,.5,1.8))
    line(c,[(CX,640),(CX-560*u,860)],AM,16); line(c,[(CX,640),(CX+560*u,860)],hexc('8FC3D8'),16)
    if t>w(63,-8): tag(c,'bigger payment now',CX-560,950,50)
    if t>w(63,-4): tag(c,'more of them later',CX+560,950,50,(1,1,1),hexc('3E7CB8'))
    word(c,'TWO WAYS TO PAY',CX,180,140,t,w(63,2))
def s_question(c,t,k):         # 64: the question
    nav(c,k,stars=True); glow(c,600,640,520,(1,.9,.6),.3); house(c,600,900,1.75+.01*k,GR,RF,TEAL)
    big(c,'?',1350,520,360,AM,DK,p=seg(k,.2,.5),rot=.06*math.sin(k*3)); tag(c,'higher payment',1130,880,48); tag(c,'extra months',1560,880,48,(1,1,1),hexc('3E7CB8'))
def s_end(c,t,k):              # 65: close
    nav(c,k,stars=True); house(c,700,900,1.5+.02*k,GR,RF,TEAL); emibox(c,1380,620,.55,amt='₹24,168'); cap(c,'one loan, two ways to pay',1380,420,56,seg(k,.3,.8))
SC=[(6,s_promise),(16,s_interest),(17,s_rent),(18,s_loud),(19,s_silent),(20,s_gap),(21,s_shrink),(22,s_snow),(23,s_slope),(24,s_slope2),(25,s_slope3),(26,s_months),(27,s_sixlakh),
(28,s_forever),(29,s_circular),(30,s_options),(31,s_prepay),(32,s_statement),(33,s_stopline),(34,s_negam),(35,s_cantgrow),(36,s_test),(37,s_lock),(38,s_stretch),(42,s_never),(43,s_oneway),
(44,s_pipes),(45,s_sbi),(46,s_banks),(47,s_spread),(48,s_lands),(49,s_reset),(50,s_fixed),(51,s_prices),(52,s_infl),(53,s_spend),(54,s_pipe2),(55,s_fiveyr),(56,s_mid),(57,s_mid2),(58,s_mid3),
(59,s_board),(60,s_moves),(61,s_compare),(62,s_switches),(63,s_recap),(64,s_question),(65,s_end)]
def draw(c,t):
    if t<L[6]-.1 or (L[7]-.1<=t<L[16]-.1): return OPEN(c,t)
    cur=None
    for li,f in SC:
        if t>=L[li]-.1: cur=(li,f)
    li,f=cur; f(c,t,t-(L[li]-.1))
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        st=float(sys.argv[3]) if len(sys.argv)>3 else 1.5; ts=[]; x=.6
        while x<END: ts.append(x); x+=st
        sheet(draw,ts,sys.argv[2],n=6)
    elif sys.argv[1]=='scenes':        # start, middle and end of every picture
        starts=sorted(set([0]+[L[i] for i in range(len(L))])); ts=[]
        cuts=[0,L[1],w(1,5),L[2],L[3],L[4],L[5],L[6],L[7],L[9],L[10],L[11],L[12],L[15]]+[L[li] for li,_ in SC]+[L[39],L[40],L[41],END]
        cuts=sorted(set(cuts))
        for a,b in zip(cuts,cuts[1:]): ts+=[a+.25,(a+b)/2,b-.25]
        a=int(sys.argv[3]) if len(sys.argv)>3 else 0; bnum=int(sys.argv[4]) if len(sys.argv)>4 else 999
        sheet(draw,ts[a*3:bnum*3],sys.argv[2],n=6)
    else: render(draw,END,sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
