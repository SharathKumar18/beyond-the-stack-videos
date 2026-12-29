"""LONG-017 LF29 film: Why Everything Feels Expensive. Format: one family's month (Kavya and Rohan, Pune, track every rupee in December).
Main object: their cloth shopping bag (and Kavya's notebook). Lead metaphor: prices climb a staircase; inflation is only the step height.
python3 film.py sheet OUT.png [step] | python3 film.py scenes OUT.png [a b] | python3 film.py video OUT.mp4 [audio]"""
import os,sys,json,math,random; os.environ['FULLFRAME_WIDE']='1'
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ.get('SKILL','/root/work/skill'))
from engine.fullframe import *
from engine.looks import cast,draw_character
PL=[hexc(v) for v in PALETTES['clay']]
TLF=os.environ.get('TIMING',os.path.join(HERE,'voice','lines.json'))
TL=json.load(open(TLF)); LN,WD,END=TL['lines'],TL['words'],TL['total']; L=[l[0] for l in LN]; E=[l[1] for l in LN]
def w(l,k): return WD[l][max(-len(WD[l]),min(k,len(WD[l])-1))][1]
CX=W/2; RD,RDD=(1,.42,.34),(.25,.04,.05)
FLOOR=hexc('3B1C1F'); DEEP=hexc('4A2528'); SAND=hexc('F2D9B8'); JUTE=hexc('D9B98A'); JUTE2=hexc('B8935E'); JUTE3=hexc('8F6C3E')
OFF=hexc('5FB3A6'); OFFD=hexc('1E4F49'); GRN=hexc('8FCB8A'); ONI=hexc('B5476B'); LEAF=hexc('5E9C4E'); STEEL=hexc('E6D6C6'); INKB=hexc('2B3A55')
KAVYA=cast('LF29',6); ROHAN=cast('LF29',4)
def cap(c,s,x,y,size=56,a=1,col=(1,1,1)): txt(c,s,x,y,size,col,'Inter Display',True,sh=4 if col[0]>.5 else 0,a=a)
def tag(c,s,x,y,size=44,col=(1,1,1),fc=DK,a=1): font(c,'Inter Display',size,True); q=tw(c,s)+44; box(c,x-q/2,y-size*1.05,q,size*1.5,fc,16,a); txt(c,s,x,y,size,col,'Inter Display',True,a=a)
def word(c,s,x,y,size,t,at,col=AM,side=DK,rot=0): big(c,s,x,y,size,col,side,p=seg(t,at-.05,at+.2),rot=rot)
def bg(c,k=0,floor=True,fy=880):
    grad(c,PL)
    if floor: c.rectangle(0,fy,W,H-fy); fill(c,FLOOR)
def cream(c): blit(c,CREAM)
def drop(t,at,h=700): u=seg(t,at-.3,at); return -h*(1-u*u)
# ---------- objects ----------
def onion(c,x,y,r,a=1):
    c.new_path(); c.move_to(x,y-r*1.25); c.curve_to(x+r*1.25,y-r*.6,x+r*1.1,y+r*.9,x,y+r); c.curve_to(x-r*1.1,y+r*.9,x-r*1.25,y-r*.6,x,y-r*1.25); fill(c,ONI,a)
    for q in (-.45,0,.45): line(c,[(x+q*r*.3,y-r*1.0),(x+q*r,y+r*.1),(x+q*r*.5,y+r*.9)],hexc('D987A3'),max(2,r*.06),a=.8*a)
    line(c,[(x,y-r*1.25),(x-r*.1,y-r*1.55)],LEAF,max(3,r*.1),a=a)
def tomato(c,x,y,r,a=1): c.new_path(); c.arc(x,y,r,0,TAU); fill(c,hexc('D9472F'),a); poly(c,[(x-r*.4,y-r*.85),(x,y-r*1.15),(x+r*.4,y-r*.85),(x,y-r*.7)],LEAF,a)
def greens(c,x,y,s,a=1):
    for q in range(5): c.save(); c.translate(x+(q-2)*14*s,y); c.rotate((q-2)*.22); c.new_path(); c.scale(s,s); c.arc(0,-60,22,0,TAU); c.restore(); fill(c,LEAF if q%2 else hexc('7DB85F'),a)
def milk(c,x,y,s,a=1): c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-38,0),(38,0),(38,-90),(0,-115),(-38,-90)],hexc('EEF3F6'),a); box(c,-38,-70,76,34,hexc('3E7CB8'),2,a); c.restore()
def shopbag(c,x,base,s=1,full=1,k=0,tagtxt=None,tagcol=AM,rot=0,a=1):
    """cloth (jute) bag, base centre x,base, ~420 px tall at s=1"""
    c.save(); c.translate(x,base); c.rotate(rot); c.scale(s,s)
    if full>0:
        u=eo(full); greens(c,-70,-300-40*u+40,1.3,a); milk(c,40,-270-50*u+50,1.1,a); onion(c,-10,-300-30*u+30,40,a); tomato(c,95,-285-30*u+30,32,a)
    c.new_path(); c.arc(-60,-330,70,math.pi,TAU); c.set_source_rgba(*JUTE3,a); c.set_line_width(16); c.stroke()
    c.new_path(); c.arc(60,-330,70,math.pi,TAU); c.set_source_rgba(*JUTE3,a); c.set_line_width(16); c.stroke()
    poly(c,[(-170,-320),(170,-320),(150,0),(-150,0)],JUTE,a); poly(c,[(-170,-320),(170,-320),(166,-290),(-166,-290)],JUTE2,a)
    for q in range(6): line(c,[(-150+q*60,-280),(-140+q*56,-10)],JUTE2,3,a=.5*a)
    if tagtxt:
        line(c,[(130,-300),(190,-200)],DK,4,a=a); c.save(); c.translate(200,-170); c.rotate(.15); font(c,'Inter Display',46,True); q=tw(c,tagtxt)+40; box(c,-q/2,-40,q,80,tagcol,14,a); txt(c,tagtxt,0,16,46,DK,'Inter Display',True,a=a); c.restore()
    c.restore()
def notebook(c,x,y,s,rows,p=1,hl=-1,hp=0,title=None,tags=None,tp=0,a=1,strike=-1,sp=0):
    """open spiral notebook, rows=[(label,amount)], written in one by one with p (0..1)"""
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-380,-300,760,600,hexc('7A3E36'),24,a); box(c,-360,-285,720,570,PAP,14,a)
    for q in range(11): line(c,[(-330,-200+q*44),(330,-200+q*44)],hexc('B8C6D8'),2,a=.7*a)
    line(c,[(-250,-280),(-250,280)],hexc('E08A8A'),3,a=.8*a)
    for q in range(9): c.new_path(); c.arc(-360,-250+q*62,14,0,TAU); c.set_source_rgba(*STEEL,a); c.set_line_width(6); c.stroke()
    if title: txt(c,title,40,-225,46,INKB,'Inter Display',True,a=a)
    n=len(rows)
    for i,(lab,amt) in enumerate(rows):
        u=cl(p*n-i)
        if u<=0: continue
        yy=-150+i*min(60,420/max(1,n))
        if i==hl: box(c,-240,yy-40,560,54,AM,6,.55*hp*a)
        txt(c,lab,-230,yy,40,INKB,'Inter Display',True,al=0,a=a*cl(u*2))
        if amt: txt(c,amt,300,yy,40,INKB,'Inter Display',True,al=1,a=a*cl(u*2-.6))
        if tags and i<len(tags) and tags[i]:
            v=cl(tp*n-i)
            if v>0: tag(c,tags[i],440,yy-2,34,DK,AM if i!=strike else STEEL,a=a*v)
        if i==strike and sp>0: line(c,[(-240,yy-14),(-240+560*eo(sp),yy-14)],RED,6,a=a)
    c.restore()
def counter(c,y=880):
    box(c,0,y-40,W,40,hexc('8A5A3A'),0); c.rectangle(0,y,W,H-y); fill(c,hexc('5C3A26'))
def till(c,x,y,s,total,k=0,paper=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-200,-120,400,240,hexc('2E2A2C'),22); box(c,-170,-95,340,90,hexc('0F2A22'),10)
    txt(c,total,150,-30,58,hexc('8FF2B0'),'Anton',False,al=1)
    for q in range(3):
        for r in range(4): box(c,-160+r*82,20+q*30,64,22,hexc('4A4446'),5)
    if paper>0: box(c,-110,-120-300*paper,220,300*paper,PAP,4)
    c.restore()
def receipt(c,x,y,s,lines,p,total=None,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); h=90+len(lines)*56+(110 if total else 0); hh=h*eo(p)
    c.rectangle(-190,0,380,hh); fill(c,PAP,a)
    for i,(l,v) in enumerate(lines):
        yy=80+i*56
        if yy<hh: txt(c,l,-160,yy,36,DK,'Inter Display',True,al=0,a=a); txt(c,v,160,yy,36,DK,'Inter Display',True,al=1,a=a)
    if total and hh>=h-5: line(c,[(-160,h-100),(160,h-100)],DK,3,a=a,dash=[10,8]); txt(c,'TOTAL',-160,h-40,44,DK,'Inter Display',True,al=0,a=a); txt(c,total,160,h-40,44,DK,'Anton',False,al=1,a=a)
    for q in range(10): poly(c,[(-190+q*38,hh),(-171+q*38,hh+16),(-152+q*38,hh)],PAP,a)
    c.restore()
def calendar(c,x,y,s,top,big_,col=RED,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-150,-170,300,340,PAP,18,a); box(c,-150,-170,300,90,col,18,a); box(c,-150,-110,300,30,col,0,a); txt(c,top,0,-112,44,(1,1,1),'Inter Display',True,a=a); txt(c,big_,0,80,130,DK,'Anton',False,a=a)
    for q in (-90,90): box(c,q-10,-196,20,52,DK,8,a)
    c.restore()
def monthgrid(c,x,y,s,marks,mp=1,col=AM,title='DECEMBER'):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-330,-300,660,600,PAP,20); box(c,-330,-300,660,90,DEEP,20); box(c,-330,-240,660,30,DEEP,0); txt(c,title,0,-240,46,(1,1,1),'Inter Display',True)
    for d in range(31):
        r,q=divmod(d,7); xx=-270+q*90; yy=-150+r*90; box(c,xx-38,yy-38,76,76,hexc('EFE4D2'),10); txt(c,str(d+1),xx,yy+12,32,DK,'Inter Display',True)
        if d in marks:
            i=marks.index(d); u=cl(mp*len(marks)-i)
            if u>0: c.new_path(); c.arc(xx,yy,34*eb(u),0,TAU); c.set_source_rgba(*col,.9); c.set_line_width(7); c.stroke()
    c.restore()
def flatblock(c,x,base,s,k=0,lit=1):
    c.save(); c.translate(x,base); c.scale(s,s); box(c,-200,-620,400,620,hexc('E8C9A6'),6); box(c,120,-620,80,620,hexc('C9A47E'),2); box(c,-220,-650,440,40,hexc('7A3E36'),6)
    for r in range(7):
        for q in range(3):
            on=(r*3+q)%5!=1 and lit; box(c,-160+q*100,-580+r*80,60,50,hexc('FFD27A') if on else hexc('6F7F96'),4)
    box(c,-40,-90,80,90,hexc('5C2F30'),4); c.restore()
def phone(c,x,y,s,title,body,col=OFF,a=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-150,-290,300,580,(.06,.06,.09),40,a); box(c,-132,-268,264,536,hexc('F4F1EA'),28,a)
    box(c,-132,-268,264,90,col,28,a); box(c,-132,-208,264,30,col,0,a); txt(c,title,0,-210,34,(1,1,1),'Inter Display',True,a=a)
    for i,b in enumerate(body): txt(c,b,0,-60+i*80,(52 if i==0 else 34),DK,'Anton' if i==0 else 'Inter Display',i>0,a=a)
    c.restore()
def stairs(c,x0,base,hts,p=1,col=None,wd=200,ol=True,labels=None):
    """staircase built step by step; returns top (x,y) of each step"""
    col=col or SAND; y=base; tops=[]; n=len(hts)
    for i,h in enumerate(hts):
        u=eo(cl(p*n-i))
        if u<=0: break
        y2=y-h*u; box(c,x0+i*wd,y2,wd+2,base-y2,col if i%2 else [v*.92 for v in col],2); line(c,[(x0+i*wd,y2),(x0+i*wd+wd,y2)],hexc('FFF4DE'),6)
        if labels and labels[i] and u>.9: txt(c,labels[i],x0+i*wd+wd/2,y2+60,40,DK,'Inter Display',True)
        tops.append((x0+i*wd+wd/2,y2)); y=y2
    return tops
def arrow(c,x0,y0,x1,y1,col,wd=14,a=1,head=34):
    line(c,[(x0,y0),(x1,y1)],col,wd,a); an=math.atan2(y1-y0,x1-x0)
    poly(c,[(x1+head*math.cos(an),y1+head*math.sin(an)),(x1+head*.8*math.cos(an+2.2),y1+head*.8*math.sin(an+2.2)),(x1+head*.8*math.cos(an-2.2),y1+head*.8*math.sin(an-2.2))],col,a)
def coin(c,x,y,r=30,a=1,col=None):
    col=col or AM; c.new_path(); c.arc(x,y,r,0,TAU); fill(c,col,a); c.new_path(); c.arc(x,y,r*.72,0,TAU); c.set_source_rgba(*[v*.7 for v in col],a); c.set_line_width(4); c.stroke(); txt(c,'₹',x,y+r*.36,r,DK,'Inter Display',True,a=a)
def note(c,x,y,s,val='500',rot=0,a=1):
    cols={'500':('B9B6A4','A3A08C'),'100':('B7A8D0','9C8DBA'),'200':('F2C46B','DCA84E'),'50':('8FD0D6','6DB6BE')}[val]
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-120,-55,240,110,hexc(cols[0]),8,a); box(c,-104,-41,208,82,hexc(cols[1]),6,a); c.new_path(); c.arc(-50,0,26,0,TAU); fill(c,(1,1,1),.4*a); txt(c,'₹'+val,40,14,38,hexc('3C3A30'),'Anton',False,a=a); c.restore()
def jar(c,x,base,wd,h,fillp,col,lab=None,amt=None):
    box(c,x-wd/2,base-h,wd,h,(1,1,1),18,.18); fh=(h-16)*cl(fillp); box(c,x-wd/2+8,base-8-fh,wd-16,fh,col,12); line(c,[(x-wd/2,base-h),(x-wd/2,base),(x+wd/2,base),(x+wd/2,base-h)],(1,1,1),5,a=.6)
    if lab: cap(c,lab,x,base+60,40)
    if amt: txt(c,amt,x,base-h-24,50,(1,1,1),'Anton',False)
def housei(c,x,base,s,lit=1): house(c,x,base,s,hexc('F2D9B8'),hexc('7A3E36'),hexc('5C2F30'))
def needle_dial(c,x,y,r,v,band=None,lab=None,ticks=None):
    c.new_path(); c.arc(x,y,r,math.pi,TAU); c.set_source_rgb(*STEEL); c.set_line_width(40); c.stroke()
    if band: c.new_path(); c.arc(x,y,r,math.pi*(1+band[0]),math.pi*(1+band[1])); c.set_source_rgb(*OFF); c.set_line_width(40); c.stroke()
    a=math.pi*(1+cl(v)); line(c,[(x,y),(x+(r-50)*math.cos(a),y+(r-50)*math.sin(a))],DK,12); c.new_path(); c.arc(x,y,22,0,TAU); fill(c,DK)
    for tv,tl in (ticks or []):
        aa=math.pi*(1+tv); txt(c,tl,x+(r+64)*math.cos(aa),y+(r+64)*math.sin(aa)+14,38,DK,'Inter Display',True)
    if lab: txt(c,lab,x,y+80,46,DK,'Inter Display',True)
def bars(c,x0,base,vals,cols,labs,p,maxv,hmax=560,wd=200,gap=120,fmt='{:.2f}%',dark=False):
    tc=DK if not dark else (1,1,1)
    for i,(v,cl_,lb) in enumerate(zip(vals,cols,labs)):
        u=eo(cl(p*len(vals)-i)); h=hmax*v/maxv*u; x=x0+i*(wd+gap)
        box(c,x,base-h,wd,h,cl_,10)
        if u>0: txt(c,fmt.format(v*u),x+wd/2,base-h-24,58,tc,'Anton',False)
        txt(c,lb,x+wd/2,base+56,40,tc,'Inter Display',True)
def kitchen(c,k=0):
    bg(c,k,fy=760); box(c,0,700,W,60,hexc('8A5A3A'),0); box(c,120,140,520,300,hexc('E8C9A6'),12); box(c,140,160,480,260,hexc('9FC7D8'),8); line(c,[(380,160),(380,420)],hexc('E8C9A6'),12); line(c,[(140,290),(620,290)],hexc('E8C9A6'),12)
def cooker(c,x,base,s,k,steam=0):
    c.save(); c.translate(x,base); c.scale(s,s); box(c,-150,-200,300,200,STEEL,40); box(c,-170,-230,340,50,hexc('BFB2A4'),20); box(c,150,-225,190,30,DK,12); box(c,-20,-280,40,60,DK,10)
    for q in range(int(2+6*steam)):
        ph=(k*1.3+q*.37)%1; c.new_path(); c.arc(math.sin(q*2.1+k*2)*30*ph,-300-ph*380*(.5+steam),20+50*ph*steam+10,0,TAU); fill(c,(1,1,1),.35*(1-ph))
    c.restore()
def person_table(c,k,mood_k='calm',mood_r='calm'):
    box(c,560,690,800,40,hexc('8A5A3A'),10); box(c,600,730,40,200,hexc('6E4426'),6); box(c,1280,730,40,200,hexc('6E4426'),6)
    draw_character(c,470,900,1.25,k,KAVYA,'sit',mood_k,1); draw_character(c,1450,900,1.25,k+.7,ROHAN,'sit',mood_r,-1)
# ---------- scenes (one per spoken line) ----------
def s0(c,t,k):   # same list, same shop, same month
    bg(c,k,floor=False); counter(c); c.save(); camera(c,1+.02*k,cy=600)
    box(c,1180,150,560,260,DEEP,14); txt(c,'KIRANA',1460,250,60,AM,'Anton',False); [box(c,1220+q*130,300,100,80,(JUTE,GRN,ONI,AM)[q],8) for q in range(4)]
    shopbag(c,560,860,1.5,1,k); c.restore()
    for q,(s,at) in enumerate((('SAME LIST',w(0,1)),('SAME SHOP',w(0,3)),('SAME MONTH',w(0,5)))): word(c,s,1460 if q!=2 else 1460,560+q*120,96,t,at,col=(1,1,1) if q<2 else AM)
    if t>w(0,6): calendar(c,1000,330,.7*eb(seg(t,w(0,6),w(0,6)+.3)),'DEC','2026',col=RED)
def s1(c,t,k):   # bill is 1,113 higher
    bg(c,k,floor=False); counter(c); till(c,560,700,1.4,'₹'+inr(12887+1113*eo(seg(k,.6,2.6))),k,paper=0)
    receipt(c,560,90,.9,[('Atta 10 kg','✓'),('Rice 5 kg','✓'),('Oil 2 L','✓'),('Onions','✓'),('Milk ×30','✓')],seg(k,.2,1.6))
    word(c,'+₹1,113',1380,420,200,t,w(1,4),RD,RDD); cap(c,'nothing new in the bag',1380,640,56,seg(t,w(1,-4),w(1,-3)))
def s2(c,t,k):   # official ~6% vs kitchen louder
    kitchen(c,k); cooker(c,1300,700,1.5,k,steam=eo(seg(k,1.2,3.5)))
    box(c,240,500,400,150,OFFD,16); txt(c,'OFFICIAL',440,560,44,OFF,'Inter Display',True); txt(c,'≈ 6%',440,630,70,(1,1,1),'Anton',False)
    word(c,'LOUDER',1300,200,130,t,w(2,-2),AM)
def s3(c,t,k):   # Kavya, Rohan, Pune flat
    bg(c,k,fy=900); flatblock(c,CX,900,1.15,k)
    u=eo(seg(k,.2,2.2)); draw_character(c,200+400*u,960,1.15,k,KAVYA,'walk' if u<1 else 'idle','happy',1); draw_character(c,1720-380*u,960,1.15,k+.4,ROHAN,'walk' if u<1 else 'idle','calm',-1)
    if t>w(3,1): tag(c,'Kavya · tests software',560,240,42)
    if t>w(3,5): tag(c,'Rohan · insurance office',1360,240,42)
    if t>w(3,-1)-.1: tag(c,'PUNE',CX,140,46,DK,AM)
def s4(c,t,k):   # bring home 90,000
    bg(c,k)
    for q in range(2):
        x=330+q*1260; phone(c,x,540,1.15,'SALARY CREDITED',['₹'+inr((48000,42000)[q]),('Kavya','Rohan')[q]],col=OFFD,rot=(-.05,.05)[q])
    u=eo(seg(k,1.2,2.2)); word(c,'₹90,000',CX,560-0*u,150,t,w(4,3)-.1,AM); cap(c,'take-home, every month',CX,700,50,u)
def s5(c,t,k):   # one decision: track every rupee
    bg(c,k); notebook(c,700,560,1.0,[('Dec 1','Rent'),('Dec 2','Milk'),('Dec 3','Bus'),('Dec 4','Vegetables'),('Dec 5','Dinner out')],seg(k,.3,2.5),title='EVERY RUPEE')
    u=eo(seg(t,w(5,-5),w(5,-4)))
    if u>0: c.save(); c.translate(1500,560+300*(1-u)); box(c,-260,-300,520,600,PAP,12,u); box(c,-260,-300,520,80,OFFD,12,u); txt(c,'OFFICIAL PRICES',0,-246,38,(1,1,1),'Inter Display',True,a=u); [txt(c,s,-220,-150+q*70,40,DK,'Inter Display',True,al=0,a=u) for q,s in enumerate(('food  +','rent  +','travel +','bills  +'))]; c.restore()
    word(c,'ONE DECISION',CX,120,90,t,w(5,4))
def s6(c,t,k):   # narrator line, plain numbers
    bg(c,k); box(c,360,250,900,560,(.06,.06,.09),26); box(c,390,280,840,500,hexc('1A1D2A'),12); box(c,280,810,1060,40,hexc('8A8A96'),12)
    for q in range(8):
        u=seg(k,q*.25,q*.25+.25); s=('price = total / count','  for item in bag:','    old = item / (1+rate)','    extra += item - old','₹14,000 → ₹12,887','₹7,000  → ₹6,322','₹22,000 → ₹21,461','= plain numbers')[q]
        txt(c,s[:int(len(s)*u)],420,330+q*58,36,(AM if q>=4 else hexc('8FD0D6')),'Inter Display',True,al=0)
    cap(c,'plain numbers',1600,540,62,seg(t,w(6,-2),w(6,-1)))
def s7(c,t,k):   # promise: feel faster than official
    cream(c)
    for q,(lab,col,sp) in enumerate((('OFFICIAL',OFF,.55),('HOW IT FEELS',RED,.85))):
        x=600+q*720; needle_dial(c,x,640,260,sp*eo(seg(k,.3+q*.6,1.8+q*.6))+.01*math.sin(k*9)*q,lab=lab,band=None);
    word(c,'WHY?',CX,240,140,t,w(7,6),RED,RDD)
def s8(c,t,k):   # first, the official number
    bg(c,k); u=eo(seg(k,.1,.9)); box(c,160,480,1600*u,130,AM,10); [line(c,[(170+q*80,480),(170+q*80,520+(q%5==0)*40)],DK,5) for q in range(int(20*u))]
    word(c,'THE OFFICIAL NUMBER',CX,320,120,t,w(8,1))
def s9(c,t,k):   # 1,400 markets, 1,400 villages
    bg(c,k,fy=940); n1=int(140*eo(seg(k,.3,3.0)))
    for q in range(n1):
        x=110+(q%28)*62; y=430+(q//28)*70; box(c,x-22,y-30,44,30,(AM,ONI,GRN,JUTE)[q%4],4); poly(c,[(x-28,y-30),(x,y-48),(x+28,y-30)],hexc('7A3E36'))
    for q in range(int(140*eo(seg(k,1.2,3.6)))):
        x=110+(q%28)*62; y=800+(q//28)*30; poly(c,[(x-14,y),(x,y-20),(x+14,y)],SAND);
    cap(c,'1,407 markets',520,300,64,seg(t,w(9,7),w(9,8))); cap(c,'1,465 villages',1400,300,64,seg(t,w(9,-2),w(9,-1)))
def s10(c,t,k):  # one basket, average family's bag
    bg(c,k); shopbag(c,CX,900,1.35,eo(seg(k,1.6,2.4)),k,tagtxt='AVERAGE BAG' if k>2.2 else None)
    for q in range(8):
        u=seg(k,.1+q*.18,.7+q*.18); x=(200,1720,300,1600,150,1760,420,1500)[q]; y=(300,260,620,640,460,460,200,180)[q]
        xx=x+(CX-x)*eo(u); yy=y+(560-y)*eo(u)
        if u<1: (onion,tomato)[q%2](c,xx,yy,34) if q<6 else milk(c,xx,yy+40,1)
    cap(c,'consumer price index',CX,130,58,seg(t,w(10,5),w(10,6)))
def s11(c,t,k):  # bag cost 6.17% more
    cream(c); calendar(c,330,380,.8,'NOV','2026'); shopbag(c,900,880,1.1,1,k,tagtxt='+6.17%' if t>w(11,-6) else None,tagcol=AM)
    u=eo(seg(t,w(11,-6),w(11,-6)+1.2)); word(c,f'{6.17*u:.2f}%',1550,500,190,t,w(11,-6),DK,(.6,.5,.4)); cap(c,'more than a year before',1550,680,50,u,DK)
def s12(c,t,k):  # food 9.04, onions doubled
    bg(c,k); u=eb(seg(t,w(12,-3),w(12,-3)+.6)); onion(c,480,640,120,.55); onion(c,1080,600,120*(1+.8*u),1)
    txt(c,'last year',480,860,48,(1,1,1),'Inter Display',True); txt(c,'now',1080,860+40*u,48,(1,1,1),'Inter Display',True)
    word(c,'FOOD +9.04%',CX,180,110,t,w(12,1)); word(c,'×2',1600,560,180,t,w(12,-1),RD,RDD); cap(c,'onions +118%',1600,740,50,seg(t,w(12,-1),w(12,-1)+.3))
def s13(c,t,k):  # crept up every month from 2.74 (chart 1)
    cream(c); V=[2.74,3.21,3.40,3.48,3.93,4.38,4.45,4.83,5.54,6.09,6.17]; M='JFMAMJJASON'; u=seg(k,.3,E[13]-L[13]); x0,x1,yb=220,1700,880
    pts=[(x0+(x1-x0)*i/10,yb-V[i]*95) for i in range(11)]; n=1+int(u*10); f=u*10-int(u*10)
    pp=pts[:n]+([(pts[n-1][0]+(pts[min(n,10)][0]-pts[n-1][0])*f,pts[n-1][1]+(pts[min(n,10)][1]-pts[n-1][1])*f)] if n<11 else [])
    line(c,[(x0,yb),(x1+40,yb)],DK,4); line(c,pp,RED,10)
    for i in range(n): c.new_path(); c.arc(*pts[i],12,0,TAU); fill(c,RED); txt(c,M[i],pts[i][0],yb+50,38,DK,'Inter Display',True)
    txt(c,'2.74%',pts[0][0],pts[0][1]-30,44,DK,'Anton',False)
    if n>=11: txt(c,'6.17%',pts[10][0],pts[10][1]-30,52,RED,'Anton',False)
    cap(c,'every month, 2026',CX,160,56,1,DK)
def s14(c,t,k):  # above 6, top of comfort band
    cream(c); v=eo(seg(k,.2,1.6))*(6.17/10); needle_dial(c,CX,760,420,v,band=(.2,.6),ticks=[(.2,'2%'),(.6,'6%'),(0,'0'),(1,'10%')])
    cap(c,'comfort band',CX,830,44,seg(t,w(14,-3),w(14,-2)),OFFD); word(c,'ABOVE 6%',CX,220,130,t,w(14,1),RED,RDD)
def s15(c,t,k):  # now, Kavya's notebook
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0); u=eo(seg(k,.1,1.2))
    c.save(); camera(c,.8+.45*u,cy=560); notebook(c,CX-120,560,1.2,[],1,title="KAVYA'S DECEMBER"); c.restore()
    c.save(); c.translate(1600,620); c.rotate(.4); box(c,-14,-200,28,400,INKB,10); poly(c,[(-14,200),(14,200),(0,250)],DK); c.restore()
def s16(c,t,k):  # groceries 14k, eating out 7k, rent 22k
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0); R=[('Groceries','₹14,000'),('Eating out','₹7,000'),('Rent','₹22,000')]
    p=max(seg(t,w(16,0),w(16,1))/3, seg(t,w(16,2),w(16,5))*.34+.33 if t>w(16,2) else 0, (seg(t,w(16,6),w(16,7))*.34+.66) if t>w(16,6) else 0)
    notebook(c,700,560,1.45,R,p,title="KAVYA'S DECEMBER")
    if t>w(16,0): shopbag(c,1560,420,.6,1,k)
    if t>w(16,2): box(c,1460,560,200,150,hexc('C9823E'),14); box(c,1440,530,240,50,hexc('A86A2E'),10)
    if t>w(16,6): housei(c,1560,1000,.75)
def s17(c,t,k):  # month comes to 68,000
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0)
    R=[('Groceries','14,000'),('Eating out','7,000'),('Rent','22,000'),('Bills','3,000'),('Travel','6,000'),('Phone','1,500'),('Clothes','3,000'),('Health','2,000'),('The rest','9,500')]
    notebook(c,640,560,1.4,R,.33+.67*seg(k,.1,2.4)); u=eo(seg(t,w(17,-2),w(17,-1)))
    word(c,'₹68,000',1540,460,150,t,w(17,-1)); cap(c,'one month',1540,620,54,u)
def s18(c,t,k):  # each line has official price change
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0)
    R=[('Groceries','14,000'),('Eating out','7,000'),('Rent','22,000'),('Bills','3,000'),('Travel','6,000'),('Phone','1,500'),('Clothes','3,000'),('Health','2,000'),('The rest','9,500')]
    notebook(c,640,560,1.4,R,1,tags=['+8.64%','+10.73%','+2.51%','+4.36%','+5.98%','+3.42%','+5.70%','+2.47%','+5.6%'],tp=seg(k,.4,2.6))
def s19(c,t,k):  # rebuild last December
    bg(c,k); a=-TAU*eo(seg(k,.2,2.0)); c.save(); c.translate(600,540); c.scale(1.35,1.35); c.new_path(); c.arc(0,0,240,0,TAU); fill(c,PAP); c.new_path(); c.arc(0,0,240,0,TAU); c.set_source_rgb(*DK); c.set_line_width(14); c.stroke()
    for q in range(12): aa=q*TAU/12; line(c,[(200*math.cos(aa),200*math.sin(aa)),(225*math.cos(aa),225*math.sin(aa))],DK,6)
    line(c,[(0,0),(150*math.cos(a-TAU/4),150*math.sin(a-TAU/4))],DK,12); line(c,[(0,0),(100*math.cos(a*.3),100*math.sin(a*.3))],RED,10); c.restore()
    calendar(c,1400,500,1.25*eb(seg(k,1.2,1.6)),'DEC','2025',col=OFFD); cap(c,'same month, last year',1400,860,54,seg(k,1.6,2.0))
def s20(c,t,k):  # groceries 8.64, eating out 10.73
    cream(c); shopbag(c,560,820,1.25,1,k); u=eo(seg(t,w(20,2),w(20,3)))
    box(c,1120,460,440,300,hexc('C9823E'),20); box(c,1090,420,500,80,hexc('A86A2E'),12); poly(c,[(1230,420),(1340,330),(1450,420)],hexc('F2D9B8'))
    word(c,'+8.64%',560,240,130,t,w(20,3),DK,(.6,.5,.4)); word(c,'+10.73%',1340,240,130,t,w(20,-1),RED,RDD); cap(c,'groceries',560,900,50,1,DK); cap(c,'eating out',1340,860,50,1,DK)
def s21(c,t,k):  # rent biggest line, only 2.51
    bg(c,k); housei(c,620,860,1.6); u=eo(seg(k,.2,1.2)); box(c,1000,860-480*u,240,480*u,SAND,10); txt(c,'₹22,000',1120,820,48,DK,'Anton',False,a=u)
    for q,(h,lab) in enumerate(((190,'groceries'),(95,'eating out'))): box(c,1420+q*190,860-h*u,140,h*u,JUTE2,8)
    word(c,'+2.51%',1580,330,150,t,w(21,-1),OFF,OFFD); cap(c,'biggest line, slowest rise',1580,520,50,seg(t,w(21,-1),w(21,-1)+.4))
def s22(c,t,k):  # same month cost 64,477 a year ago
    cream(c); u=eo(seg(t,w(22,4),w(22,4)+1.6)); v=68000-3523*u
    txt(c,'DEC 2026',600,340,54,DK,'Inter Display',True); big(c,'₹68,000',600,560,160,DK,(.6,.5,.4))
    txt(c,'DEC 2025',1320,340,54,DK,'Inter Display',True); big(c,'₹'+inr(v),1320,560,160,OFFD if u>=1 else DK,(.6,.5,.4),p=seg(t,w(22,3),w(22,4)))
    arrow(c,820,700,1100,700,DK,10); cap(c,'same notebook, last year\'s prices',CX,860,50,u,DK)
def s23(c,t,k):  # 3,523 more, same life
    cream(c); h1,h0=600,600*64477/68000; u=eo(seg(k,.2,1.2))
    box(c,500,900-h0*u,300,h0*u,OFFD,10); box(c,1100,900-h0*u,300,h0*u,DK,10)
    v=seg(t,w(23,1),w(23,1)+.6); box(c,1100,900-h0-(h1-h0)*v,300,(h1-h0)*v,RED,6); txt(c,'last year',650,960,44,DK,'Inter Display',True); txt(c,'this year',1250,960,44,DK,'Inter Display',True)
    word(c,'+₹3,523',1250,220,130,t,w(23,1),RED,RDD); cap(c,'exactly the same life',650,220,54,seg(t,w(23,-3),w(23,-2)),DK)
def s24(c,t,k):  # their own inflation 5.46
    cream(c); u=eo(seg(t,w(24,-1),w(24,-1)+.6)); shopbag(c,820,760,1.2,1,k,a=1-u) if u<1 else None; c.save(); c.translate(1000,420); c.rotate(.3); c.new_path(); c.arc(0,0,110,0,TAU); c.set_source_rgba(*DK,1-u); c.set_line_width(18); c.stroke(); line(c,[(80,80),(200,200)],DK,26,a=1-u); c.restore(); word(c,f'{5.46*u:.2f}%',820,560,320,t,w(24,-1),DK,(.6,.5,.4))
    txt(c,'their own inflation',820,800,54,DK,'Inter Display',True,a=seg(k,.2,.6)); tag(c,'official 6.17%',1560,560,48,(1,1,1),OFFD,a=seg(t,w(24,-1)+.6,w(24,-1)+1))
def s25(c,t,k):  # lower, so why worse
    bg(c,k); bars(c,560,820,[5.46,6.17],[AM,OFF],['their month','official'],seg(k,.1,1.0),7,hmax=460,dark=True)
    big(c,'?',1500,560,380,RED,RDD,p=seg(t,w(25,-3),w(25,-2)),rot=.08*math.sin(k*3)); cap(c,'so why does it feel worse?',1500,860,50,seg(t,w(25,-3),w(25,-2)))
def s26(c,t,k):  # where the extra rupees came from
    bg(c,k,fy=900); notebook(c,480,520,1.0,[('Extra','₹3,523')],1,title='WHERE FROM?')
    for q in range(18):
        u=seg(k,.2+q*.08,1.0+q*.08); x=820+(1450-820)*eo(u)+math.sin(q)*80*(1-u); y=500-300*math.sin(math.pi*u)+((q%3)*40)*u+260*u
        if u>0: coin(c,x,y,26)
    for q,lab in enumerate(('food','eating out','rent','rest')): jar(c,1050+q*230,880,180,360,seg(k,1.0,2.4)*(.6,.38,.3,.45)[q],AM,lab)
def s27(c,t,k):  # food+eating out under a third of spending (chart 2a)
    cream(c); u=eo(seg(k,.2,1.4)); x0,wd=200,1520; seg_=[(30.9,AM,'food + eating out'),(32.4,OFF,'rent'),(36.7,STEEL,'everything else')]; x=x0
    txt(c,'WHERE ₹68,000 GOES',CX,280,56,DK,'Inter Display',True)
    for v,col,lab in seg_:
        ww=wd*v/100*u; box(c,x,460,ww,180,col,6)
        if u>.9: txt(c,f'{v:.0f}%',x+ww/2,570,64,DK,'Anton',False); txt(c,lab,x+ww/2,720,38,DK,'Inter Display',True)
        x+=ww
    word(c,'UNDER A THIRD',CX,900,90,t,w(27,-6),DK,(.6,.5,.4))
def s28(c,t,k):  # but half the extra: 1,791 (chart 2b)
    cream(c); u=eo(seg(k,.2,1.4)); x0,wd=200,1520; x=x0
    txt(c,'WHERE THE EXTRA ₹3,523 CAME FROM',CX,280,56,DK,'Inter Display',True)
    for v,col,lab in ((50.8,AM,'food + eating out'),(15.3,OFF,'rent'),(33.9,STEEL,'rest')):
        ww=wd*v/100*u; box(c,x,460,ww,180,col,6)
        if u>.9: txt(c,f'{v:.0f}%',x+ww/2,570,64,DK,'Anton',False); txt(c,lab,x+ww/2,720,38,DK,'Inter Display',True)
        x+=ww
    word(c,'HALF · ₹1,791',CX,900,100,t,w(28,-4),RED,RDD)
def s29(c,t,k):  # rent a third, only 539
    bg(c,k); housei(c,520,880,1.4); jar(c,1120,860,220,440,.32*eo(seg(k,.3,1.2)),SAND,'share of spending','32%'); jar(c,1620,860,220,440,.15*eo(seg(t,w(29,-4),w(29,-3))),OFF,'share of the rise','₹539')
def s30(c,t,k):  # rent once a month by transfer
    bg(c,k); monthgrid(c,560,540,1.05,[0],seg(k,.3,.8),OFF); phone(c,1400,540,1.2,'TRANSFER',['₹22,000','to landlord · 1st'],col=OFFD)
    u=seg(k,1.0,1.8);
    if 0<u<1: note(c,1400+500*eo(u),540-200*math.sin(math.pi*u),.6)
    cap(c,'once a month',560,1000,52,seg(t,w(30,2),w(30,3)))
def s31(c,t,k):  # groceries every few days at a counter
    bg(c,k,floor=False); counter(c,930); monthgrid(c,420,500,.7,[1,3,5,6,9,11,13,15,17,19,20,23,25,27,29],seg(k,.2,2.4),AM)
    box(c,1060,260,640,240,(.06,.06,.09),16); txt(c,'ONIONS 1 kg',1380,340,44,(1,1,1),'Inter Display',True); txt(c,'PRICE ▲',1380,450,72,RD,'Anton',False,a=.6+.4*math.sin(k*6))
    shopbag(c,1380,920,.8,1,k); cap(c,'every few days',420,960,52,seg(t,w(31,1),w(31,3)))
def s32(c,t,k):  # fastest rising = seen most often
    bg(c,k); c.save(); c.translate(CX-420,520); c.scale(1,.6+.4*abs(math.cos(k*1.1))); c.new_path(); c.arc(0,0,200,0,TAU); fill(c,(1,1,1)); c.restore(); c.new_path(); c.arc(CX-420,520,90,0,TAU); fill(c,OFFD); c.new_path(); c.arc(CX-420,520,40,0,TAU); fill(c,DK)
    for q,(lab,v,col) in enumerate((('weekly food','+9%',RD),('eating out','+11%',RD),('rent','+2.5%',OFF))):
        u=eo(seg(k,.3+q*.4,.8+q*.4)); tag(c,f'{lab}  {v}',1360,360+q*170,50,(1,1,1),[x*.5 for x in col],a=u)
    word(c,'SEEN MOST',CX-420,880,90,t,w(32,-3))
def s33(c,t,k):  # second clue: bag never gets cheaper
    bg(c,k); tops=stairs(c,160,940,[85]*7,seg(k,.1,1.4),wd=160)
    if tops: x,y=tops[-1]; shopbag(c,x,y,.5,1,k)
    word(c,'CLUE 2',1580,300,120,t,w(33,0)); cap(c,'never gets cheaper',1580,460,56,seg(t,w(33,-2),w(33,-1)))
def s34(c,t,k):  # 6% doesn't mean up then back
    cream(c); u=seg(k,.2,1.6); x=300+700*u; y=800-400*eo(min(1,u*1.4)); c.new_path(); c.arc(x,y,50,0,TAU); fill(c,AM)
    line(c,[(300,800),(650,400),(1000,400)],DK,6,a=.5,dash=[16,12]); v=seg(t,w(34,-3),w(34,-1))
    if v>0: line(c,[(1050,420),(1450,800)],RED,10,a=v,dash=[20,14]); line(c,[(1150,520),(1350,720)],RED,16,a=v); line(c,[(1350,520),(1150,720)],RED,16,a=v)
    word(c,'UP 6%...',650,260,100,t,w(34,4),DK,(.6,.5,.4)); cap(c,'...then back? no',1250,960,52,v,DK)
def s35(c,t,k):  # staircase: inflation = step height
    bg(c,k); tops=stairs(c,300,940,[110]*6,seg(k,.1,1.0));
    if len(tops)>=3: x,y=tops[2]; line(c,[(x+130,y),(x+130,y+110)],AM,8); line(c,[(x+110,y),(x+150,y)],AM,6); line(c,[(x+110,y+110),(x+150,y+110)],AM,6); tag(c,'inflation = step height',x+430,y+70,44,DK,AM,a=seg(t,w(35,3),w(35,4)))
    if tops: shopbag(c,tops[min(len(tops)-1,int(seg(k,.8,3)*5))][0],tops[min(len(tops)-1,int(seg(k,.8,3)*5))][1],.42,1,k)
def s36(c,t,k):  # falls to 3%: shorter steps, still climb
    bg(c,k); hts=[110]*3+[55]*6; tops=stairs(c,160,940,hts,1 if k>0 else 0,wd=180)
    i=min(len(tops)-1,3+int(seg(k,.6,3.0)*6)); shopbag(c,tops[i][0],tops[i][1],.4,1,k)
    word(c,'3%: SHORTER',560,220,100,t,w(36,4)); cap(c,'you still climb',560,370,54,seg(t,w(36,-3),w(36,-1)))
def s37(c,t,k):  # zero: stay on top step
    bg(c,k); hts=[110]*3+[55]*3+[0.01]*3; tops=stairs(c,160,940,hts,1,wd=180)
    i=min(len(tops)-1,6+int(seg(k,.4,2)*2)); shopbag(c,tops[i][0],tops[i][1],.4,1,k); v=seg(t,w(37,-4),w(37,-2))
    if v>0: x,y=tops[-2]; arrow(c,x,y-160,x-520,y+200,RED,10,a=v); line(c,[(x-340,y-80),(x-180,y+80)],RED,16,a=v); line(c,[(x-180,y-80),(x-340,y+80)],RED,16,a=v)
    word(c,'0%: FLAT',650,250,110,t,w(37,1),OFF,OFFD)
def s38(c,t,k):  # 1,000 in 2024 -> 1,104 now
    cream(c); note(c,520,520,2.0,'500',-.06); note(c,560,640,2.0,'500',.04); txt(c,'2024',540,880,60,DK,'Anton',False)
    u=eo(seg(t,w(38,-2),w(38,-1)+.6)); note(c,1280,520,2.0,'500',-.06,a=u); note(c,1320,640,2.0,'500',.04,a=u); note(c,1560,760,1.3,'100',.1,a=u); txt(c,'NOW',1340,960,60,DK,'Anton',False,a=u)
    for q in range(2): coin(c,1700+q*70,860,32,a=u)
    word(c,'₹1,000',540,260,120,t,w(38,4),DK,(.6,.5,.4)); word(c,'₹1,104',1340,260,120,t,w(38,-1),RED,RDD)
def s39(c,t,k):  # calm year starts from higher step
    bg(c,k); tops=stairs(c,160,940,[110]*5,1,wd=180); x,y=tops[-1]; u=eo(seg(k,.4,1.6))
    stairs(c,x+90,y,[30*u,30*u,30*u],1,col=STEEL,wd=180); shopbag(c,x+90+180*2+90,y-90*u,.38,1,k)
    word(c,'HIGHER START',1300,230,110,t,w(39,-3)); cap(c,'a calm year',CX-500,240,54,seg(t,w(39,2),w(39,4)))
def s40(c,t,k):  # third clue: the raise
    bg(c,k); c.save(); c.translate(CX,600); c.rotate(-.05+.05*math.sin(k)); box(c,-340,-220,680,440,PAP,14); poly(c,[(-340,-220),(0,40),(340,-220)],hexc('E8D9C0')); c.restore()
    u=eo(seg(k,.5,1.5)); arrow(c,CX+380,780,CX+380,780-340*u,GRN,22,head=50); word(c,'CLUE 3: THE RAISE',CX,180,100,t,w(40,1))
def s41(c,t,k):  # Aon: average salary +9% in 2026
    bg(c,k); c.save(); c.translate(620,560); box(c,-260,-340,520,680,hexc('8A5A3A'),18); box(c,-230,-300,460,620,PAP,10); box(c,-80,-360,160,60,STEEL,10)
    txt(c,'PAY SURVEY 2026',0,-220,40,DK,'Inter Display',True); txt(c,'Aon',0,-150,52,OFFD,'Anton',False)
    for q in range(4): box(c,-180,-60+q*70,360*seg(k,.3+q*.2,.6+q*.2),20,STEEL,8)
    c.restore(); word(c,'+9%',1350,520,280,t,w(41,-4),GRN,OFFD); cap(c,'average salary rise',1350,720,54,seg(t,w(41,-4),w(41,-3)))
def s42(c,t,k):  # 9 beats 5.46 on paper
    cream(c); bars(c,560,840,[9,5.46],[GRN,AM],['average raise','their prices'],seg(k,.2,1.4),10,hmax=520)
    word(c,'ON PAPER',1500,400,120,t,w(42,-3),OFFD,(.6,.5,.4)); cap(c,'they\'re ahead',1500,560,54,seg(t,w(42,-2),w(42,-1)),DK)
def s43(c,t,k):  # average across companies: some more, some less
    bg(c,k); R2=random.Random(4); hs=[R2.uniform(.2,1.6) for _ in range(16)]; u=eo(seg(k,.2,1.5))
    for q,h in enumerate(hs): box(c,180+q*100,880-280*h*u,70,280*h*u,GRN if h>=1 else hexc('C9A47E'),8)
    line(c,[(150,880-280*u),(1800,880-280*u)],AM,6,dash=[18,12]); tag(c,'average 9%',1650,880-280*u-40,40,DK,AM,a=u)
    cap(c,'some more, some less',CX,180,60,seg(t,w(43,6),w(43,-1)))
def s44(c,t,k):  # raise once a year, prices every month
    cream(c); x0,x1=200,1720; M='AMJJASONDJFM'
    for q in range(12): txt(c,M[q],x0+(x1-x0)*q/11,980,38,DK,'Inter Display',True)
    u=seg(k,.2,1.0); line(c,[(x0,880),(x0,880-380*eo(u)),(x1,880-380*eo(u))],GRN,14); txt(c,'raise: once',x0+40,440,56,hexc('3C7A44'),'Inter Display',True,al=0,a=u)
    v=seg(t,w(44,-5),E[44]); n=int(12*v); pts=[(x0,880)]
    for q in range(n): x=x0+(x1-x0)*q/11; y=880-33*(q+1); pts+=[(x,pts[-1][1]),(x,y)]
    if n: line(c,pts,RED,12); txt(c,'prices: every month',x1-260,pts[-1][1]-40,56,RED,'Inter Display',True,a=v)
def s45(c,t,k):  # raise is old news, every bill fresh
    bg(c,k); u=seg(k,.2,2.5); box(c,200,300,420,260,GRN,16,1-.75*u); txt(c,'+9% RAISE',410,450,64,DK,'Anton',False,a=1-.7*u); txt(c,'April',410,520,40,DK,'Inter Display',True,a=1-.7*u)
    for q in range(6):
        v=eb(seg(k,.4+q*.35,.7+q*.35));
        if v>0: c.save(); c.translate(940+(q%3)*330,330+(q//3)*380); c.scale(v,v); c.rotate((q%2-.5)*.1); box(c,-140,-160,280,320,PAP,12); box(c,-140,-160,280,64,(AM,RD,OFF,SAND,STEEL,AM)[q],12); txt(c,('GROCERY','DINNER','POWER','MILK','AUTO','GROCERY')[q],0,-116,34,DK,'Inter Display',True); txt(c,'₹'+inr((2400,1800,1300,1500,600,2600)[q]),0,40,64,DK,'Anton',False); txt(c,'NEW',0,120,34,RED,'Inter Display',True); c.restore()
    cap(c,'every bill is fresh',1350,1000,52,seg(t,w(45,-4),w(45,-1)))
def s46(c,t,k):  # fourth clue: a home
    bg(c,k); housei(c,700,880,2.0); u=eo(seg(k,.6,1.4)); c.save(); c.translate(1400,560+400*(1-u)); c.rotate(.06); box(c,-220,-280,440,560,PAP,10); txt(c,'AGREEMENT',0,-200,40,DK,'Inter Display',True); [box(c,-170,-120+q*50,340,16,STEEL,6) for q in range(6)]; line(c,[(-120,200),(-40,170),(20,210),(120,180)],INKB,5); c.restore()
    word(c,'CLUE 4: A HOME',CX,170,100,t,w(46,0))
def s47(c,t,k):  # in the index, housing is mostly rent
    cream(c); u=eo(seg(k,.2,1.4)); x0=300; wd=1320
    txt(c,'HOUSING IN THE PRICE INDEX',CX,300,56,DK,'Inter Display',True)
    box(c,x0,440,wd*10.88/17.66*u,200,OFF,8); box(c,x0+wd*10.88/17.66*u,440,wd*6.78/17.66*u,200,STEEL,8)
    if u>.9: txt(c,'rent',x0+wd*.31,560,64,DK,'Anton',False); txt(c,'bills, fuel',x0+wd*.81,560,48,DK,'Inter Display',True)
    word(c,'RENT +2.51%',CX,840,110,t,w(47,-3),OFFD,(.6,.5,.4))
def s48(c,t,k):  # home loan rate 8.5 -> 9.25
    cream(c); v=8.5+.75*eo(seg(t,w(48,-4),w(48,-2))); needle_dial(c,700,780,380,(v-7)/3,ticks=[(0,'7%'),(.5,'8.5%'),(.75,'9.25%'),(1,'10%')])
    word(c,f'{v:.2f}%',1450,520,200,t,w(48,1),RED,RDD); cap(c,'average home loan rate, 2026',1450,700,46,1,DK); txt(c,'Knight Frank',1450,780,40,OFFD,'Inter Display',True)
def s49(c,t,k):  # 1 crore loan: 86,800 -> 91,600
    bg(c,k); stack(c,520,900,10,300,56,seg(k,.1,1.2)); tag(c,'₹1 crore · 20 years',520,240,44,DK,AM)
    u=eo(seg(t,w(49,-3),w(49,-1)+.4)); phone(c,1350,540,1.0,'MONTHLY PAYMENT',['₹'+inr(86782+(91587-86782)*u),'+₹4,805' if u>=1 else ''],col=hexc('7A3E36'))
def s50(c,t,k):  # Mumbai 70%, Pune 28% (chart 3)
    cream(c); bars(c,620,880,[70,28],[RED,OFF],['Mumbai','Pune'],seg(t,w(50,1),w(50,-1)),80,hmax=600,wd=260,gap=240,fmt='{:.0f}%')
    line(c,[(520,880-600*50/80),(1480,880-600*50/80)],DK,4,dash=[16,10]); txt(c,'50% line',1560,880-600*50/80+14,38,DK,'Inter Display',True,al=0)
    cap(c,'loan payment / household income',CX,140,50,1,DK)
def s51(c,t,k):  # renting vs buying families: different years
    bg(c,k,fy=900); u=seg(k,.2,3.5)
    line(c,[(CX,900),(CX-300,600),(CX-800,520)],SAND,40); line(c,[(CX,900),(CX+300,600),(CX+800,420)],SAND,40)
    housei(c,CX-800,520,.5); tag(c,'renting',CX-800,300,44); flatblock(c,CX+800,430,.4); tag(c,'buying',CX+800,120,44)
    draw_character(c,CX-200*u,900-220*u,.8,k,cast('LF29',2),'walk','calm',-1); draw_character(c,CX+260*u,900-260*u,.8,k,cast('LF29',5),'walk','worried',1)
    cap(c,'very different years',CX,1010,52,seg(t,w(51,-3),w(51,-1)))
def s52(c,t,k):  # back at Kavya's table, notebook full
    bg(c,k,fy=930); c.save(); camera(c,1.25+.03*k,cy=760); person_table(c,k,'calm','calm'); c.save(); c.translate(CX,660); c.scale(1,.35); box(c,-180,-160,360,320,PAP,10); [box(c,-150,-120+r*36,300,14,INKB,5,.6) for r in range(7)]; c.restore(); c.restore(); cap(c,'the notebook is full',CX,170,56,seg(t,w(52,-4),w(52,-1)))
def s53(c,t,k):  # take rent out: 6.94
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0); R=[('Groceries','14,000'),('Eating out','7,000'),('Rent','22,000'),('Bills','3,000'),('Travel','6,000'),('The rest','16,000')]
    notebook(c,640,560,1.0,R,1,strike=2,sp=seg(k,.3,1.0)); u=eo(seg(t,w(53,-2),w(53,-1)+.6)); word(c,f'{5.46+(6.94-5.46)*u:.2f}%',1520,520,190,t,w(53,0)-.2,AM); cap(c,'without rent',1520,700,54,u)
def s54(c,t,k):  # every home has its own inflation
    bg(c,k); S=[(.7,.8,'+5.5%'),(1.0,.6,'+6.9%'),(.85,1.0,'+7.4%'),(.6,.5,'+4.8%')]
    for q,(s,f,tg) in enumerate(S):
        shopbag(c,260+q*470,900,s*.9,f*eo(seg(k,.2+q*.3,.8+q*.3)),k)
        if k>.8+q*.3: tag(c,tg,260+q*470,900-s*.9*420-90,52,DK,(AM,OFF,RD,GRN)[q])
    cap(c,'what fills the bag',CX,150,60,seg(t,w(54,-5),w(54,-1)))
def s55(c,t,k):  # what the notebook shows
    bg(c,k,fy=760); box(c,0,760,W,320,hexc('8A5A3A'),0); notebook(c,CX,560,1.3,[('5.46%',''),('half: food',''),('steps',''),('',''),('','')],seg(k,.2,1.6))
    u=seg(k,.8,1.2);
    if u>0: c.save(); c.translate(CX+300,330); c.rotate(-.2); c.scale(1.6-.6*eo(u),1.6-.6*eo(u)); box(c,-200,-60,400,120,(0,0,0),12,0); rr(c,-200,-60,400,120,12); c.set_source_rgba(*RED,eo(u)); c.set_line_width(8); c.stroke(); txt(c,'FINDINGS',0,20,56,RED,'Anton',False,a=eo(u)); c.restore()
def s56(c,t,k):  # month rose 5.46, food half
    cream(c); word(c,'5.46%',520,420,200,t,w(56,3),DK,(.6,.5,.4)); cap(c,'less than the headline',520,600,50,seg(t,w(56,4),w(56,6)),DK)
    u=eo(seg(t,w(56,-6),w(56,-4))); c.new_path(); c.move_to(1350,520); c.arc(1350,520,250,-TAU/4,-TAU/4+TAU*.508*u); c.close_path(); fill(c,AM); c.new_path(); c.move_to(1350,520); c.arc(1350,520,250,-TAU/4+TAU*.508*u,-TAU/4+TAU); c.close_path(); fill(c,STEEL)
    cap(c,'food = half the increase',1350,880,50,u,DK)
def s57(c,t,k):  # weekly things fastest, rent slowest
    bg(c,k); x0=260; ua=seg(k,.1,2.5); ub=seg(k,.1,2.5)*.3
    line(c,[(x0,470),(1700,470)],SAND,6,dash=[14,10]); line(c,[(x0,860),(1700,860)],SAND,6,dash=[14,10])
    shopbag(c,x0+1250*eo(ua),470,.62,1,k); housei(c,x0+1250*ub,860,.8)
    cap(c,'every week: fastest',1450,150,52,seg(t,w(57,0),w(57,3))); cap(c,'rent: slowest',1450,980,52,seg(t,w(57,-3),w(57,-1)))
def s58(c,t,k):  # prices climb steps, don't come back
    bg(c,k); tops=stairs(c,200,940,[85]*8,seg(k,.1,1.6),wd=170)
    if tops: shopbag(c,tops[-1][0],tops[-1][1],.36,1,k)
    word(c,'NO WAY DOWN',600,220,110,t,w(58,-3),RD,RDD)
def s59(c,t,k):  # different for buyers or big food spenders
    bg(c,k,fy=900); housei(c,560,900,1.2); stack(c,780,900,6,160,34,seg(k,.2,1.0)); shopbag(c,1300,900,1.1,1,k); shopbag(c,1680,900,.85,1,k+.5)
    cap(c,'buying a home',600,240,54,seg(t,w(59,4),w(59,7))); cap(c,'more spent on food',1450,240,54,seg(t,w(59,-5),w(59,-1)))
def s60(c,t,k):  # recap: bag grows, raise once, weekly lead
    bg(c,k); at=[w(60,1),w(60,6),w(60,11)]
    for q in range(3):
        u=eb(seg(t,at[q]-.1,at[q]+.3)); x=380+q*580
        if u<=0: continue
        c.save(); c.translate(x,600); c.scale(1.4*u,1.4*u)
        if q==0: shopbag(c,0,200,.75,1,k)
        elif q==1: box(c,-170,-110,340,220,GRN,16); txt(c,'+9%',0,30,90,DK,'Anton',False)
        else: tops=stairs(c,-200,200,[70]*4,1,wd=100); shopbag(c,tops[-1][0],tops[-1][1],.25,1,k)
        c.restore(); cap(c,('bag grows monthly','raise comes once','weekly things lead')[q],x,960,46,u)
def s61(c,t,k):  # question: which bill grew most
    bg(c,k)
    for q,(lab,col) in enumerate((('GROCERIES',AM),('RENT',OFF),('ELECTRICITY',SAND),('EATING OUT',RD),('PHONE',STEEL))):
        u=eb(seg(k,.1+q*.2,.5+q*.2)); x=260+q*350; y=640+12*math.sin(k*2+q)
        if u>0: c.save(); c.translate(x,y); c.scale(1.2*u,1.2*u); box(c,-140,-170,280,340,PAP,12); box(c,-140,-170,280,70,col,12); txt(c,lab,0,-122,30,DK,'Inter Display',True); [box(c,-100,-60+r*50,200,14,STEEL,6) for r in range(4)]; c.restore()
    big(c,'?',CX,280,240,AM,DK,p=seg(t,w(61,3),w(61,4)),rot=.06*math.sin(k*3)); cap(c,'which one grew most?',CX,960,54,seg(t,w(61,3),w(61,6)))
def s62(c,t,k):  # close
    bg(c,k); tops=stairs(c,560,940,[90]*5,1,wd=160); shopbag(c,tops[-1][0],tops[-1][1],.55+.01*k,1,k); cap(c,'Beyond The Stack',CX,170,56,seg(k,.3,.8))
NS=63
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
