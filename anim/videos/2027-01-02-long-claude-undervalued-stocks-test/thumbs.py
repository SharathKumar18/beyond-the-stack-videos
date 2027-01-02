"""Three thumbnail ideas for LF03 (paper-cut). python3 thumbs.py OUTDIR"""
import os,sys,math,random
KIT=os.environ.get('KIT',os.path.expanduser('~/work/kit/premium-explainer-video')); sys.path.insert(0,KIT)
from engine.thumb import *
def at(c,x,y,r=0,s=1): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
def rows(c,x0,y0,n,gap,seed,skip=None,wl=(260,330,210,290),col='B9B1A0'):
    r=random.Random(seed)
    for i in range(n):
        y=y0+i*gap
        if i==skip: continue
        w=r.choice(wl); cut(c,[(x0,y),(x0+w,y),(x0+w,y+22),(x0,y+22)],col,0,1,seed=i+seed)
        v=r.choice((90,120,150)); cut(c,[(x0+560-v,y),(x0+560,y),(x0+560,y+22),(x0+560-v,y+22)],'6E665A',0,1,seed=i+seed+40)
def sheet_hole(c):                 # a results page with the price slot cut out
    paper(c,'pine'); at(c,520,380,-.07,1.0)
    cut(c,[(-330,-470),(330,-470),(330,470),(-330,470)],'F7F1E3',20,1.6,seed=2)
    cut(c,[(-330,-470),(330,-470),(330,-330),(-330,-330)],'3C6E8F',0,1.4,seed=3)
    rows(c,-280,-260,8,70,5,skip=3)
    cut(c,[(-290,-60),(290,-60),(290,40),(-290,40)],'1F4D43',0,2.5,seed=9)   # the hole: ground shows through
    cut(c,[(-300,-68),(300,-68),(300,-58),(-300,-58)],'D8CDB4',0,1,seed=11)
    c.restore(); word(c,'NO PRICE',1075,300,230,'F6EFDF',maxw=360)
def blank_tag(c):                  # a huge blank price tag on its string
    paper(c,'mustard'); at(c,600,380,.18,1.15)
    cut(c,[(-120,-220),(380,-220),(380,220),(-120,220),(-300,0)],'F7F1E3',24,1.5,seed=4)
    disc(c,-190,0,40,'E0A526',0); cut(c,[(-60,-120),(300,-120),(300,-96),(-60,-96)],'D8CDB4',0,1,seed=6)
    cut(c,[(-60,90),(200,90),(200,114),(-60,114)],'D8CDB4',0,1,seed=7); c.restore()
    c.save(); c.set_source_rgb(*hexc('5B3A22')); c.set_line_width(6); c.move_to(0,0); c.curve_to(160,140,260,260,382,376); c.stroke(); c.restore()
    word(c,'₹ ?',740,410,260,'3A2A1E',rot=.18,maxw=360,lift=0)
def cone_sheet(c):                 # an ice cream cone stuck on the profit line
    paper(c,'sky'); at(c,430,380,-.05,1.0)
    cut(c,[(-330,-470),(330,-470),(330,470),(-330,470)],'F7F1E3',20,1.6,seed=2)
    cut(c,[(-330,-470),(330,-470),(330,-330),(-330,-330)],'3C6E8F',0,1.4,seed=3); rows(c,-280,-260,8,70,8)
    cut(c,[(-300,-10),(300,-10),(300,40),(-300,40)],'FFD95A',0,1.5,seed=13); c.restore()
    at(c,760,400,.25,1.5); cut(c,[(-70,0),(70,0),(0,230)],'D79A52',14,1.5,seed=20); disc(c,-40,-20,58,'F4C2C9',10); disc(c,40,-20,58,'F8E7C9',10); disc(c,0,-80,62,'9C5B3A',12); c.restore()
    word(c,'+45%?',1040,200,200,'1F3A4A',maxw=380,lift=0)
if __name__=='__main__':
    o=sys.argv[1]; os.makedirs(o,exist_ok=True)
    for f,w in ((sheet_hole,['NO PRICE']),(blank_tag,['₹ ?']),(cone_sheet,['+45%?'])): print(thumb(f,w,f'{o}/{f.__name__}.png'))
