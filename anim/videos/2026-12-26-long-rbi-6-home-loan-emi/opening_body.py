# adapted from the approved 64 s sample (N1 exception), re-timed, one palette
CX=W/2; GR=hexc('F3E3C3'); RF=hexc('D9553F'); RD,RDD=(1,.42,.34),(.25,.04,.05); BL=hexc('3E7CB8')
def bg(c,*h): grad(c,[hexc(x) for x in h])
def cap(c,s,x,y,size=58,a=1,col=(1,1,1)): txt(c,s,x,y,size,col,'Inter Display',True,sh=4 if col[0]>.5 else 0,a=a)
def tag(c,s,x,y,size=42,col=(1,1,1),fc=DK): font(c,'Inter Display',size,True); q=tw(c,s)+44; box(c,x-q/2,y-size*1.05,q,size*1.5,fc,16); txt(c,s,x,y,size,col,'Inter Display',True)
def word(c,s,x,y,size,t,at,col=AM,side=DK,rot=0): big(c,s,x,y,size,col,side,p=seg(t,at-.05,at+.2),rot=rot)
def drop(t,at,h=700): u=seg(t,at-.3,at); return -h*(1-u*u)
def bank(c,x,base,s,col,name):
    c.save(); c.translate(x,base); c.scale(s,s); dk=[v*.72 for v in col]
    poly(c,[(-260,-330),(0,-470),(260,-330)],col); box(c,-270,-335,540,46,dk,6)
    for q in range(5): box(c,-226+q*104,-290,44,230,(.97,.95,.88),6); box(c,-226+q*104+30,-290,14,230,(.84,.81,.72),4)
    box(c,-250,-62,500,34,dk,4); box(c,-285,-30,570,34,col,4); c.new_path(); c.arc(0,-388,36,0,TAU); fill(c,AM); txt(c,'₹',0,-368,54,DK,'Inter Display',True); c.restore()
    if name: tag(c,name,x,base+72*s+16)
def flat(c,x,base,s):
    c.save(); c.translate(x,base); c.scale(s,s); box(c,-130,-460,260,460,GR,4); box(c,66,-460,64,460,hexc('CDBB9B'),2); box(c,-146,-484,292,36,hexc('B4563F'),4)
    for r in range(6):
        for q in range(3): box(c,-108+q*62,-425+r*66,42,40,hexc('F2B843') if (r+q*2)%4 else hexc('6F8AA3'),4)
    c.restore()
def paper(c,x,y,s,rot=0,title='HOME LOAN'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-150,-200,300,400,PAP,12); box(c,-150,-200,300,76,BL,12); txt(c,title,0,-147,38,(1,1,1),'Inter Display',True)
    for q in range(5): box(c,-116,-88+q*44,(232,200,220,160,190)[q],14,(.72,.70,.64),6)
    c.new_path(); c.arc(84,140,34,0,TAU); c.set_source_rgb(*RED); c.set_line_width(7); c.stroke(); c.restore()
def brief(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); box(c,-60,-150,120,70,hexc('5B3A22'),20); box(c,-38,-128,76,60,hexc('3E8199'),10); box(c,-180,-105,360,240,hexc('9A6238'),24); box(c,-180,-105,360,100,hexc('B4794A'),24); box(c,-26,-26,52,54,AM,8); c.restore()
def cloud(c,x,y,s): [ (c.new_path(),c.arc(x+a*s,y+b*s,r*s,0,TAU),fill(c,(1,1,1),.55)) for a,b,r in ((0,0,46),(56,-20,58),(116,0,42)) ]
def pile(c,x,base,n,wd,h,p):
    for q in range(n):
        u=cl(p*n-q)
        if u>0: bundle(c,x-wd*.1+(q%2)*8,base-q*(h+3)-420*(1-eo(u)),wd,h,G1,G2,PAP)
def meter(c,k,shake=0):
    """the EMI phone"""
    x,y=CX-430,560+shake; box(c,x-190,y-370,380,740,(.06,.08,.13),50); box(c,x-168,y-346,336,692,hexc('EAF2F7'),34); txt(c,'HOME LOAN',x,y-240,40,DK,'Inter Display',True); txt(c,'EMI',x,y-110,64,BL,'Inter Display',True); txt(c,'₹24,168',x,y+10,84,DK,'Anton',False); box(c,x-120,y+80,240,76,hexc('2E9E6B'),38); txt(c,'no change',x,y+130,40,(1,1,1),'Inter Display',True)
def slab(c,x,base,years,t):
    for q in range(years): box(c,x-150+(q%2)*6,base-(q+1)*24,300,21,RED if q>=20 else PAP,4,1,DK,3)

def OPEN(c,t):
    if t<L[1]-.1:                                   # three things that stayed the same
        k=t; bg(c,'F7B267','F4845F','9C4A55'); [cloud(c,(q*640+k*26)%2200-150,150+q%2*90,1.1) for q in range(4)]; c.rectangle(0,820,W,300); fill(c,FLOOR); c.save(); camera(c,1+.018*k,cy=700)
        a=[w(0,5),w(0,7),w(0,9)]
        if t<w(0,4)-.1:
            box(c,CX-330,330,660,490,GR,8); poly(c,[(CX-420,345),(CX,90),(CX+420,345)],RF); box(c,CX-60,600,120,220,TEAL,8); [box(c,CX+q,430,150,130,hexc('FFD87A'),8,1,hexc('8A5A3A'),12) for q in (-260,110)]
        else:
            for q,(at,s) in enumerate(zip(a,('SAME JOB','SAME FLAT','SAME LOAN'))):
                x=400+q*560; y=drop(t,at)
                if t>at-.3: [lambda:brief(c,x,680+y,1.05),lambda:flat(c,x,820+y,1.12),lambda:paper(c,x,610+y,1.02,.03)][q](); big(c,s,x,925,104,(1,1,1),DK,depth=10,p=seg(t,at-.05,at+.2))
        c.restore()
        if t<w(0,4)-.1: cap(c,'At home',CX,890,62); word(c,'NOTHING CHANGED',CX,985,150,t,w(0,0)+.1)
        return
    if t<w(1,5)-.1:                                 # the lever in Mumbai
        k=t-L[1]; bg(c,'24406B','1A2A4E','0E1730'); glow(c,CX-300,520,800,(.6,.8,1),.3); c.rectangle(0,880,W,200); fill(c,FLOOR); c.save(); camera(c,1+.03*k,cy=600); bank(c,CX-330,880,1.5,hexc('D8C9A0'),None); u=eio(seg(t,w(1,2)-.1,w(1,2)+.35)); th=-.75+1.5*u; bx,by=CX+470,850
        box(c,bx-130,by-30,260,66,hexc('7C8896'),14); line(c,[(bx,by-20),(bx+430*math.sin(th),by-20-430*math.cos(th))],hexc('C9D3DA'),30); c.new_path(); c.arc(bx+430*math.sin(th),by-20-430*math.cos(th),50,0,TAU); fill(c,RED); c.restore()
        cap(c,'in Mumbai',CX,1010,56,seg(t,w(1,4)-.05,w(1,4)+.1)); word(c,'ONE DECISION',CX,190,170,t,w(1,1)); return
    if t<L[2]-.1:                                   # the loan gets heavy
        k=t-w(1,5); at=w(1,-1); bg(c,'B5533F','7D2F3B','35152B'); glow(c,CX,520,850,(1,.75,.5),.35); hit=seg(t,at,at+.06); sh=12*math.sin(k*75)*hit*(1-seg(t,at+.1,at+.5)); sq=1-.14*hit; c.rectangle(0,900,W,200); fill(c,FLOOR); c.save(); c.translate(CX+sh,900); c.scale(1.25+(1-sq)*.5,sq*1.15); house(c,0,0,1.25,GR,RF,TEAL); c.restore()
        y=drop(t,at,800)+900-475*sq
        if t>at-.35: c.save(); c.translate(CX+sh,y); poly(c,[(-190,0),(-130,-220),(130,-220),(190,0)],hexc('3B4654')); c.new_path(); c.arc(0,-245,44,math.pi,TAU); c.set_source_rgb(*hexc('3B4654')); c.set_line_width(24); c.stroke(); txt(c,'LOAN',0,-80,100,(1,1,1),'Anton',False); c.restore()
        cap(c,'made that loan',420,385,54); word(c,'MORE',420,540,190,t,w(1,-2),RD,RDD); word(c,'EXPENSIVE',1500,540,170,t,at,RD,RDD); return
    if t<L[3]-.5:                                   # the quiet way
        k=t-L[2]; bg(c,'1E3A5F','14243F','0A1226'); c.new_path(); c.arc(1650,190,80,0,TAU); fill(c,(1,.95,.8)); r=random.Random(5); [ (c.new_path(),c.arc(r.random()*W,r.random()*500,2+r.random()*3,0,TAU),fill(c,(1,1,1),.4+.3*math.sin(k*3+q))) for q in range(50)]; c.rectangle(0,930,W,150); fill(c,FLOOR); c.save(); camera(c,1+.02*k,cy=560); meter(c,k)
        u=seg(t,w(2,6),w(2,-1)+.4); n=int(20+4*u); slab(c,CX+430,930,min(24,int(24*eo(seg(k,.2,2.6)))),t); c.restore(); cap(c,'the loan',CX+430,300,50,seg(k,.8,1.1)); cap(c,'your EMI',CX-430,150,50)
        for q in range(3): u=(k*.45+q/3)%1; txt(c,'z',CX+10+u*110,520-u*260,60+60*u,(1,1,1),'Anton',False,a=.8*(1-u))
        word(c,'THE QUIET WAY',CX,1000,130,t,w(2,-7)); return
    if t<L[4]-.1:                                   # repo dial
        k=t-L[3]; bg(c,'0F6B62','0B4A48','062A2E'); glow(c,CX-380,600,800,(.7,1,.85),.3); x,y=CX-380,760; R=430; u=eio(seg(t,w(3,5)-.1,w(3,-1)+.1)); v=5.5+.5*u
        c.save(); camera(c,1+.02*k,x,y); c.new_path(); c.arc(x,y,R+50,math.pi,TAU); c.close_path(); fill(c,PAP); 
        for q in range(9):
            a=math.pi+q/8*math.pi; line(c,[(x+R*math.cos(a),y+R*math.sin(a)),(x+(R-(60 if q%2==0 else 34))*math.cos(a),y+(R-(60 if q%2==0 else 34))*math.sin(a))],DK,9)
            if q%2==0: txt(c,'%.1f'%(5+q*.25)+'%',x+(R-120)*math.cos(a),y+(R-120)*math.sin(a)+16-(46 if q in (0,8) else 0),46,DK,'Inter Display',True)
        c.new_path(); c.arc(x,y,R-14,math.pi*1.25,math.pi*(1.25+.25*u)); c.set_source_rgba(*RED,.55); c.set_line_width(28); c.stroke()
        a=math.pi+(v-5)/2*math.pi*2 if False else math.pi+(v-5)/2*math.pi; line(c,[(x,y),(x+(R-160)*math.cos(a),y+(R-160)*math.sin(a))],RED,22); c.new_path(); c.arc(x,y,44,0,TAU); fill(c,DK); c.restore()
        txt(c,'REPO RATE',x,y+110,72,(1,1,1),'Inter Display',True); tag(c,'4 December 2026',1440,300,52); word(c,'6%',1440,610,420,t,w(3,-1)); cap(c,'was 5.5%',1440,880,54,seg(t,w(3,-1)+.4,w(3,-1)+.6)); return
    if t<L[5]-.1:                                   # banks borrow
        k=t-L[4]; bg(c,'8FC3D8','CFE5DC','F5EBCB'); [cloud(c,(q*600+k*30)%2200-150,140+q%2*70,1) for q in range(4)]; c.rectangle(0,800,W,300); fill(c,FLOOR); bank(c,380,800,1.15,hexc('C9B27A'),'RBI'); bank(c,1540,800,1.15,hexc('5C8FB8'),'YOUR BANK'); 
        for q in range(7):
            u=(k*.42+q/7)%1
            if u<k*.9: x=640+u*640; y=640-190*math.sin(u*math.pi); c.save(); c.translate(x,y); c.rotate(.25*math.sin(q+u*6)); box(c,-62,-30,124,60,G2,6,1,(.2,.42,.26),4); box(c,-50,-20,100,40,G1,4); txt(c,'₹',0,12,34,(1,1,1),'Inter Display',True); c.restore()
        word(c,'6%',CX,290,230,t,w(4,2)); cap(c,'what banks pay to borrow',CX,1000,60,1); return
    if t<L[7]-.3:                                   # tied together, both climb
        k=t-L[5]; e=w(5,-1)-.5; u=eio(seg(t,w(5,-5)-.1,e+.4)); bg(c,'F6C667','EE9B5B','A34E45'); c.rectangle(0,900,W,200); fill(c,FLOOR); y=780-260*u; bob=6*math.sin(k*5)
        for x,lab in ((560,'repo rate'),(1360,'home loans')):
            box(c,x-20,y,40,920-y,hexc('7C8896'),4); box(c,x-230,y,460,46,hexc('C9D3DA'),12)
        c.save(); c.translate(560,y); txt(c,'%.1f%%'%(5.5+.5*u),0,-50,190,AM,'Anton',False); c.restore(); house(c,1360,y,.95,GR,RF,TEAL)
        c.new_path(); c.move_to(790,y+22); c.curve_to(900,y+110+bob,1020,y+110+bob,1130,y+22); c.set_source_rgb(*hexc('7A4A24')); c.set_line_width(20); c.stroke(); tag(c,'tied',CX,y+140+bob,46); tag(c,'REPO RATE',560,985); tag(c,'HOME LOANS',1360,985); word(c,'BOTH CLIMB',CX,150,160,t,w(5,-1)); return
    if t<L[9]-.1:                                   # the example loan
        blit(c,CREAM); k=t-L[7]; second=t>=L[8]-.1; c.save(); camera(c,1+.008*k); tag(c,'example loan',CX,120,40); pile(c,480,820,10,470,54,seg(t,w(7,4)-.2,w(7,5)+.5)); word(c,'₹30 LAKH',480,930,160,t,w(7,4)); 
        x=1420
        if not second:
            u=seg(t,w(7,-2)-.2,w(7,-1)+.35); n=max(1,int(20*u)); 
            if u>0: box(c,x-230,330,460,430,PAP,22,1,DK,6); box(c,x-230,330,460,110,RED,22); txt(c,'YEARS',x,412,76,(1,1,1),'Anton',False); txt(c,str(n),x,700,250,DK,'Anton',False)
            word(c,'20 YEARS',x,930,160,t,w(7,-2))
        else:
            e=w(8,-1)-.3; pile(c,x,700,3,400,60,seg(t,w(8,6)-.1,e+.3)); cap(c,'EMI, every month',x,400,52,1,DK); word(c,'₹24,168',x,835,170,t,e); tag(c,'at 7.5%',x,1005,46)
        c.restore(); return
    if t<L[10]-.1:                                   # two doors
        k=t-L[9]; bg(c,'4B3F72','2D2550','171233'); glow(c,CX,560,900,(.8,.7,1),.3); c.rectangle(0,930,W,150); fill(c,FLOOR); at=w(9,6)
        for x,col,lab,d in ((560,RED,'LOUD',0),(1360,BL,'SILENT',.18)):
            y=drop(t,at-.1+d,1000)
            if t>at-.4+d: box(c,x-190,270+y,380,660,GR,10); box(c,x-164,296+y,328,634,col,6); [box(c,x-126,330+q*290+y,252,240,[v*.8 for v in col],8) for q in (0,1)]; c.new_path(); c.arc(x+130,630+y,20,0,TAU); fill(c,AM); txt(c,lab,x,480+y,84,(1,1,1),'Anton',False)
        word(c,'8%' if t<at-.4 else 'TWO WAYS',CX,540 if t<at-.4 else 150,400 if t<at-.4 else 150,t,w(9,1) if t<at-.4 else at); 
        if t<at-.4: cap(c,'the new rate',CX,860,60)
        return
    if t<L[11]-.1:                                  # loud
        k=t-L[10]; at=w(10,-1); bg(c,'E8553F','A82F3A','4E1530'); 
        for q in range(5): u=(k*.55+q/5)%1; c.new_path(); c.arc(650,520,180+u*1300,-.55,.55); c.set_source_rgba(1,.9,.7,.5*(1-u)); c.set_line_width(26); c.stroke()
        c.save(); c.translate(420,540); c.rotate(-.05+.05*math.sin(k*18)*(1-seg(k,1.6,2.2)*.6)); poly(c,[(-90,-70),(230,-230),(230,230),(-90,70)],AM); box(c,-210,-86,140,172,PAP,18); c.save(); c.translate(230,0); c.scale(.28,1); c.new_path(); c.arc(0,0,232,0,TAU); c.restore(); fill(c,hexc('C9851A')); box(c,-150,80,60,190,PAP,18); c.restore()
        if t<w(10,5)-.1: cap(c,'The first way is',1330,340,64); word(c,'LOUD',1330,590,320,t,w(10,4))
        else: cap(c,'EMI goes up by',1330,270,64); word(c,'+₹925',1330,520,330,t,at-.2); cap(c,'₹24,168 becomes ₹25,093 a month',1330,800,50,seg(t,at+.2,at+.45))
        return
    if t<L[12]-.1:                                  # silent: the road gets longer
        k=t-L[11]; at=w(11,-3); bg(c,'20456E','16294C','0B1429'); c.new_path(); c.arc(1600,170,70,0,TAU); fill(c,(1,.95,.8)); [cloud(c,(q*700+k*14)%2300-150,210+q%2*60,.8) for q in range(3)]
        c.rectangle(0,560,W,520); fill(c,FLOOR2); u=eio(seg(t,at-.2,at+1.0)); x0,x1=140,1420+360*u; box(c,x0,640,x1-x0,150,hexc('3B4250'),10); [box(c,x0+30+q*90,708,46,12,(1,1,1),4,.8) for q in range(int((x1-x0-40)//90))]
        if u>0: box(c,1420,640,360*u,150,RED,0,.55)
        for y,x in ((5,x0+320),(10,x0+640),(15,x0+960),(20,1420)): line(c,[(x,640),(x,590)],(1,1,1),8); tag(c,'year %d'%y,x-(70 if y==20 else 0),570,36)
        fx=x1; line(c,[(fx,790),(fx,430)],(1,1,1),12); [box(c,fx+4+(q%4)*32,430+(q//4)*32,32,32,(1,1,1) if (q+q//4)%2 else (.05,.05,.08),0) for q in range(12)]
        cx=x0+120+(k*150)%(x1-x0-300); box(c,cx-80,660,170,64,AM,18); box(c,cx-44,622,96,50,AM,16); box(c,cx-30,632,66,34,hexc('CFE5F0'),8); [ (c.new_path(),c.arc(cx+q,728,20,0,TAU),fill(c,(.05,.05,.08))) for q in (-42,50)]
        if t<w(11,5)-.1: cap(c,'The second way is',CX,110,58); word(c,'SILENT',CX,280,230,t,w(11,4))
        elif t<at-.1: cap(c,'EMI stays at',CX,110,58); word(c,'₹24,168',CX,280,210,t,w(11,8))
        else: word(c,'+2 YEARS',CX,250,240,t,at)
        cap(c,'about 25 more EMIs',CX,930,56,seg(t,at+.6,at+.9)); return
    if t<L[15]-.1:                                  # what each way costs
        k=t-L[12]; blit(c,CREAM); c.save(); camera(c,1+.006*k); q3=t>=L[14]-.1; line(c,[(220,860),(1700,860)],DK,8)
        pile(c,560,856,4,420,40,seg(t,L[12],w(12,5)+.5)); word(c,'₹2.2 LAKH',560,505,150,t,w(12,5)) if not q3 else None
        if t>=L[13]-.1: pile(c,1360,856,11,420,40,seg(t,L[13]-.1,w(13,-1)+.4))
        if t>=L[13]-.1 and not q3: word(c,'₹5.9 LAKH',1360,240,150,t,w(13,-2),RD,RDD)
        tag(c,'LOUD WAY',560,945); tag(c,'SILENT WAY',1360,945,42,(1,1,1),BL); cap(c,'extra interest over the whole loan (example)',CX,1040,38,1,DK)
        if q3: big(c,'?',1360,250,250,RD,RDD,p=seg(k-(L[14]-L[12]),0,.25),rot=.08*math.sin(k*5)); word(c,'MORE THAN',640,250,150,t,w(14,-3)); word(c,'DOUBLE',640,440,200,t,w(14,-1))
        c.restore(); return
    k=t-L[15]; bg(c,'17786A','0E5049','07302F'); glow(c,CX,600,900,(1,.95,.7),.4)      # open the EMI
    o=eio(seg(t,w(15,1)-.1,w(15,4)+.2)); c.save(); camera(c,1+.03*k,cy=600); x=CX; 
    fz=eo(seg(t,w(15,-2)-.1,w(15,-1)+.5)); full=880; a=full*20000/24168
    box(c,x-460,470,920,330,hexc('0B3B38'),20); 
    if o>.4: g=seg(o,.4,1); y=560-90*fz; box(c,x-440,y,a*g,220,RED,12); box(c,x-440+full*g-(full-a)*g,y,(full-a)*g,220,hexc('4E9C5B'),12)
    box(c,x-480,640,960,190,AM,24); txt(c,'ONE EMI   ₹24,168',x,765,92,DK,'Anton',False); c.save(); c.translate(x-480,500); c.rotate(-1.9*o); box(c,0,-50,960,110,hexc('E0A012'),24); c.restore(); c.restore()
    if fz>.5: cap(c,'interest ₹20,000',x-90,428,54,seg(fz,.5,.9)); cap(c,'loan ₹4,168',x+395,428,46,seg(fz,.5,.9))
    word(c,'LOOK INSIDE',CX+80,190,170,t,w(15,-2)); cap(c,'first month at 8%',CX,930,54,seg(fz,.5,.9))
