"""
glossy.py - the look Sharath approved on 23 Dec 2026 ("this looks good, create videos like this for shorts").
One hero object, solid and shiny, moved by real-feeling physics on a dark lit background.

    from glossy import *          # needs pycairo; font: Poppins Bold (Noto Sans if missing)
    bg = make_bg('dark_blueprint')
    c = cairo.Context(surface); c.set_source_surface(bg,0,0); c.paint()
    solid(c, lambda c: rr(c,-150,-100,300,200,40), 540, 700, ORG, depth=14)   # ANY new object: give it a path
    captions(c, t, lines, dark=True)        # lines = [{"a":start,"b":end,"text":...}]

These are ingredients. Draw a NEW hero object for each topic with solid(); do not reuse the key ring.
glossy_example/film.py is the whole approved video, for quality reference only.
"""
import cairo, math
W,H=1080,1920
TAU=2*math.pi
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
sg=lambda t,a,b:cl((t-a)/(b-a))            # progress of t from a to b, 0..1
io=lambda p:p*p*(3-2*p)                    # ease in and out
eo=lambda p:1-(1-p)**3                     # ease out
ob=lambda p,s=1.7:1+(s+1)*(p-1)**3+s*(p-1)**2   # overshoot, for things that land or pop
lp=lambda a,b,p:a+(b-a)*p
INK=(.95,.98,.95); DARK=(.06,.12,.18); MUT=(.66,.80,.73)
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
# ---------- backgrounds (the 3 allowed for Shorts)
THEMES={
 'dark_green_honeycomb':dict(base=(.047,.18,.137),line=(.085,.25,.194),glow=(.12,.42,.31),edge=(0,.05,.035),dark=True,kind='hex'),
 'dark_blueprint':dict(base=(.05,.13,.25),line=(.10,.22,.37),glow=(.16,.36,.62),edge=(.01,.03,.08),dark=True,kind='grid'),
 'light_blueprint':dict(base=(.95,.968,.988),line=(.84,.885,.94),glow=(1,1,1),edge=(.70,.78,.88),dark=False,kind='grid')}
def make_bg(theme='dark_green_honeycomb'):
    """Draw once, then paint this surface under every frame."""
    T=THEMES[theme]; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    c.set_source_rgb(*T['base']); c.paint(); c.set_source_rgb(*T['line']); c.set_line_width(2)
    if T['kind']=='hex':
        r=54
        for i in range(-1,16):
            for j in range(-1,24):
                x=i*r*1.5; y=j*r*math.sqrt(3)+(r*math.sqrt(3)/2 if i%2 else 0)
                for k in range(6): (c.move_to if k==0 else c.line_to)(x+r*math.cos(k*TAU/6),y+r*math.sin(k*TAU/6))
                c.close_path(); c.stroke()
    else:
        for x in range(0,W+1,72): c.move_to(x,0); c.line_to(x,H); c.stroke()
        for y in range(0,H+1,72): c.move_to(0,y); c.line_to(W,y); c.stroke()
    g=cairo.RadialGradient(540,820,200,540,900,1250); g.add_color_stop_rgba(0,*T['glow'],.55); g.add_color_stop_rgba(.5,*T['glow'],.05); g.add_color_stop_rgba(1,*T['edge'],.8 if T['dark'] else .45)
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
def fob(c,x,y,ang,sc,label="LABEL"):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc)
    c.set_line_width(9); c.set_source_rgb(.55,.6,.64); c.move_to(0,0); c.line_to(0,46); c.stroke()
    c.save(); c.translate(12,18); rr(c,-215,44,430,132,40); c.set_source_rgba(0,.04,.03,.35); c.fill(); c.restore()
    rr(c,-209,50,430,132,40); c.set_source_rgb(.55,.62,.58); c.fill()
    rr(c,-215,44,430,132,40); c.set_source(lin(-215,44,215,176,(0,(1,1,1)),(1,(.86,.93,.89)))); c.fill()
    c.arc(0,62,8,0,TAU); c.set_source_rgb(.3,.36,.34); c.fill()
    text(c,label,0,137,min(74,74*8/max(1,len(label))),(.03,.22,.15),sh=0); c.restore()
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

# ---------- the main tool: any path becomes a thick glossy object
def solid(c,path,x,y,col,depth=12,ang=0,sc=1,box=200,shadow=.35,a=1):
    """path(c) draws a closed path around 0,0. box = about half its size, for the light direction."""
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc)
    if a<1: c.push_group()
    if shadow: c.save(); c.translate(depth+10,depth+16); c.new_path(); path(c); c.set_source_rgba(0,.03,.04,shadow); c.fill(); c.restore()
    for i in range(depth,0,-1): c.save(); c.translate(i*.9,i); c.new_path(); path(c); c.set_source_rgb(*mul(col,.40+.012*(depth-i))); c.fill(); c.restore()
    c.new_path(); path(c); c.set_source(lin(-box,-box,box,box,(0,mix(col,(1,1,1),.45)),(.35,col),(1,mul(col,.66)))); c.fill_preserve()
    c.set_source_rgba(1,1,1,.38); c.set_line_width(2.5); c.stroke()
    if a<1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def swing(t,f=1.1,d=.9,amp=.3): return amp*math.exp(-d*t)*math.cos(TAU*f*t)   # hanging thing settling
def spark(c,x,y,p,col=(1,.95,.7)):
    """small burst when something clicks into place, p 0..1"""
    if not 0<p<1: return
    c.set_line_cap(1); c.set_line_width(7*(1-p)+1); c.set_source_rgba(*col,1-p)
    for m in range(8):
        n=m*TAU/8+.2; c.move_to(x+lp(30,80,p)*math.cos(n),y+lp(30,80,p)*math.sin(n)); c.line_to(x+lp(50,150,p)*math.cos(n),y+lp(50,150,p)*math.sin(n)); c.stroke()
def note(c,x,y,value="500",ang=0,sc=1,col=(.62,.70,.62)):
    """simple rupee note, on purpose not a copy of a real one"""
    solid(c,lambda c:rr(c,-150,-68,300,136,12),x,y,col,5,ang,sc,150)
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc); c.set_source_rgba(1,1,1,.45); c.set_line_width(4); rr(c,-134,-53,268,106,8); c.stroke(); text(c,"\u20b9"+value,0,24,68,(1,1,1),sh=.25); c.restore()
def phone(c,x,y,sc=1,ang=0,screen=None,col=(.20,.24,.30)):
    """screen(c) draws inside -140..140 by -290..290"""
    solid(c,lambda c:rr(c,-165,-325,330,650,52),x,y,col,14,ang,sc,320)
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(sc,sc); rr(c,-147,-305,294,610,36); c.set_source(lin(0,-305,0,305,(0,(.97,.99,1)),(1,(.86,.91,.96)))); c.fill_preserve(); c.clip()
    if screen: screen(c)
    c.restore()
def jar(c,x,y,w,h,back=True,dark=True):
    """call with back=True, draw the contents, then call with back=False for the glass in front"""
    G=(.85,1,.94) if dark else (.36,.52,.62); rr(c,x,y,w,h,70)
    if back: c.set_source_rgba(*G,.10); c.fill(); return
    c.set_line_width(12); c.set_source_rgba(*G,.75); c.stroke(); rr(c,x-24,y-34,w+48,52,24); c.set_source_rgba(*G,.32); c.fill_preserve(); c.set_line_width(6); c.set_source_rgba(*G,.8); c.stroke()
    c.set_line_width(16); c.set_line_cap(1); c.set_source_rgba(1,1,1,.35 if dark else .8); c.move_to(x+42,y+110); c.line_to(x+42,y+h*.62); c.stroke()
def captions(c,t,lines,dark=True,y=1505):
    """2-5 words at a time, words light up as they are spoken"""
    for l in lines:
        if not(l['a']-.05<=t<=l['b']+.22): continue
        s=l['text']; groups=[]; cur=[]; k=0
        for w in s.split():
            cur.append((w,lp(l['a'],l['b'],k/len(s)))); k+=len(w)+1
            if w[-1] in '.?,' and len(cur)>=2 or len(' '.join(q[0] for q in cur))>=20: groups.append(cur); cur=[]
        if cur:
            if len(cur)>1 or not groups: groups.append(cur)
            else: groups[-1].append(cur[0])
        g=([g for g in groups if g[0][1]<=t+.05] or groups[:1])[-1]; font(c,62)
        ws=[c.text_extents(w).x_advance for w,_ in g]; tot=sum(ws)+17*(len(g)-1); z=min(1,930/tot); x=540-tot*z/2
        for (w,st),wd in zip(g,ws):
            font(c,62*z); c.move_to(x,y); c.text_path(w); c.set_source_rgba(*((0,.05,.05,.95) if dark else (1,1,1,.95))); c.set_line_width(13); c.set_line_join(1); c.stroke_preserve()
            on=t>=st-.03; c.set_source_rgb(*(((1,1,1) if on else (.55,.66,.64)) if dark else ((.05,.10,.17) if on else (.55,.62,.70)))); c.fill(); x+=(wd+17)*z
