"""Thumbnail SF71: a budget slip taller than the frame, its top line (food delivery) cut off and falling. One number."""
import sys, random; sys.path.insert(0, '/root/work/kit/premium-explainer-video')
from engine.thumb import *
def at(c,x,y,r=0,s=1): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
def pic(c):
    paper(c,'plum')
    at(c,560,1150,-.05)                       # the slip, running off the bottom
    z=[(-360+i*36,1000+(20 if i%2 else 0)) for i in range(21)]
    cut(c,[(-360,-380),(360,-380)]+z[::-1][::-1][::-1],'F7F1E3',24,1.6)
    r=random.Random(3)
    for i,y in enumerate(range(-300,720,120)):
        w=r.choice((230,300,260,200)); cut(c,[(-300,y),(-300+w,y),(-300+w,y+26),(-300,y+26)],'B9B1A0',0,1,seed=i)
        v=r.choice((90,120,140)); cut(c,[(300-v,y),(300,y),(300,y+26),(300-v,y+26)],'B9B1A0',0,1,seed=i+40)
    c.restore()
    at(c,600,640,.16,1.0)                      # the cut-off top line, mustard, lifting away
    cut(c,[(-400,-80),(400,-80),(400,80),(-400,80)],'E0A526',30,2.2,seed=9)
    import math; cut(c,[(-330+60+56*math.cos(a*math.pi/12),-10+56*math.sin(a*math.pi/12)) for a in range(13)],'8A5A12',0,1,seed=10); cut(c,[(-300,-40),(-200,-40),(-200,-28),(-300,-28)],'8A5A12',0,1,seed=12); cut(c,[(-230,-16),(-60,-16),(-60,16),(-230,16)],'8A5A12',0,1,seed=13); cut(c,[(170,-16),(330,-16),(330,16),(170,16)],'8A5A12',0,1,seed=11)
    c.restore()
    word(c,'₹3,350',540,330,260,'F6EFDF',maxw=860)
thumb(pic,['₹3,350'],sys.argv[1],upright=True)
