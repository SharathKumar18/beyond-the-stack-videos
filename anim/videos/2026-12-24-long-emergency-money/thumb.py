import cairo, math, sys
from lib import *
W,H=1280,720
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
g=cairo.LinearGradient(0,0,W,H); g.add_color_stop_rgb(0,.10,.13,.22); g.add_color_stop_rgb(1,.16,.20,.32); c.set_source(g); c.paint()
rg=cairo.RadialGradient(900,380,40,900,380,420); rg.add_color_stop_rgba(0,1,.85,.5,.35); rg.add_color_stop_rgba(1,1,.85,.5,0); c.set_source(rg); c.paint()
moon(c,1180,90,40)
fdbox(c,880,430,1.05,ring=200/365,lock=1,crack=1.0)
coin_stack(c,1150,660,12,r=58)
c.save(); c.translate(110,0)
text(c,"FD",0,170,150,(1,1,1),align='l')
text(c,"BROKEN",0,320,150,(1,1,1),align='l')
box(c,-10,390,520,150,(1,.78,.28),20)
text(c,"STILL 2×?",20,466,104,(.12,.12,.16),align='l')
text(c,"₹50,000 · cash vs savings vs FD",0,610,40,(.85,.88,.95),align='l')
c.restore()
s.write_to_png('thumbnail.png'); print('ok')
