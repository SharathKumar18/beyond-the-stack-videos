"""SF25 - Why Your Savings Account Is Losing Money to Inflation. Full Frame look v6.0, palette teal+dusk+cream.
Main object: a blue savings passbook (and the family's cloth grocery bag it pays for).
python3 scenes.py sheet OUT.png [timing.json] | video OUT.mp4 timing.json audio.wav | thumb OUT.png"""
import sys, os, json, math, random
sys.path.insert(0, os.path.expanduser('~/work/skill'))
from engine.fullframe import *
from engine.looks import draw_character, cast

HERE = os.path.dirname(os.path.abspath(__file__))
TLF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'timing.json')
if os.path.exists(TLF):
    TL = json.load(open(TLF)); LN = TL['lines']; END = TL['total']
else:
    d = [5.2, 3.0, 6.2, 1.6, 1.6, 2.2, 5.0, 3.6, 4.2, 2.6, 5.0, 2.8]; LN = []; t = .15
    for x in d: LN.append([t, t + x]); t += x + .3
    END = t + .5
def wl(i, f): a, b = LN[i]; return a + f * (b - a)

TE = [hexc(v) for v in PALETTES['teal']]; DU = [hexc(v) for v in PALETTES['dusk']]
def gteal(c): grad(c, TE)
def gdusk(c): grad(c, DU)
TITLE = 'Why Your Savings Account Is Losing Money to Inflation'
SHOP = cast(TITLE, 1)
PB, PB2, PBD = hexc('2F6DB5'), hexc('1F4E8A'), hexc('12305A')       # passbook blue
JU, JU2, JUD = hexc('E8D3A6'), hexc('CDB07A'), hexc('8A6A3A')       # jute bag
RD, RDS = (1, .42, .34), (.25, .04, .05)
GRN = hexc('7FC48A')
INKD = hexc('1E2A2E')

def tag(c, s, x, y, size=46, col=(1, 1, 1), fillc=DK, a=1):
    font(c, 'Inter Display', size, True); q = tw(c, s) + 44
    box(c, x - q / 2, y - size * 1.05, q, size * 1.5, fillc, 18, a); txt(c, s, x, y, size, col, 'Inter Display', True, a=a)

def passbook(c, x, y, s, bal='₹1,00,000', rows=None, rot=0, pen=None, a=1):
    """open passbook, centre x,y. rows=[(text, colour)] printed lines; bal = big balance on the last row"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -420, -290, 840, 600, PBD, 26, a)                      # cover edge
    box(c, -405, -280, 400, 575, PAP, 12, a, hexc('C9C1AE'), 3)   # left page
    box(c, 5, -280, 400, 575, PAP, 12, a, hexc('C9C1AE'), 3)      # right page
    line(c, [(0, -280), (0, 295)], hexc('B8AF98'), 6, a)
    box(c, -375, -250, 340, 70, PB, 10, a); txt(c, 'SAVINGS', -205, -202, 40, (1, 1, 1), 'Inter Display', True, a=a)
    for k in range(6):
        line(c, [(-370, -140 + k * 70), (-40, -140 + k * 70)], hexc('D8D0BC'), 3, a)
        line(c, [(40, -140 + k * 70), (370, -140 + k * 70)], hexc('D8D0BC'), 3, a)
    txt(c, 'BALANCE', 205, -205, 36, hexc('6B6353'), 'Inter Display', True, a=a)
    for i, (r, col) in enumerate(rows or []):
        txt(c, r, -205, -105 + i * 70, 40, col, 'Inter Display', True, a=a)
    if bal: txt(c, bal, 205, 30, fit(c, bal, 78, 'Anton', 330), INKD, 'Anton', False, a=a)
    if pen is not None:
        px, py = pen; c.save(); c.translate(px, py); c.rotate(-.6)
        box(c, -14, -230, 28, 210, hexc('F2B632'), 6, a, hexc('8A5A12'), 4); poly(c, [(-14, -20), (14, -20), (0, 20)], hexc('3A2A10'), a); c.restore()
    c.restore()

def item(c, kind, x, y, s, a=1, rot=0):
    """grocery items: rice sack, oil bottle, milk packet, tomato, onion, dal box"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if kind == 'rice':
        poly(c, [(-70, 90), (70, 90), (80, -50), (50, -95), (-50, -95), (-80, -50)], hexc('F3EEDC'), a, hexc('9C8F6E'), 5)
        box(c, -50, -20, 100, 60, hexc('D9534A'), 8, a); txt(c, 'RICE', 0, 20, 34, (1, 1, 1), 'Inter Display', True, a=a)
    elif kind == 'oil':
        box(c, -45, -80, 90, 170, hexc('F2C14E'), 22, a, hexc('9C7420'), 5); box(c, -22, -120, 44, 44, hexc('2E8B57'), 8, a, hexc('1C5536'), 4)
        box(c, -38, -20, 76, 54, (1, 1, 1), 6, a); txt(c, 'OIL', 0, 16, 30, hexc('9C7420'), 'Inter Display', True, a=a)
    elif kind == 'milk':
        poly(c, [(-55, 80), (55, 80), (60, -60), (0, -95), (-60, -60)], hexc('EAF4FB'), a, hexc('5C8DB0'), 5)
        txt(c, 'MILK', 0, 20, 32, hexc('2F6DB5'), 'Inter Display', True, a=a)
    elif kind == 'tomato':
        c.new_path(); c.arc(0, 0, 55, 0, TAU); fill(c, hexc('E0483A'), a); c.new_path(); c.arc(-18, -18, 14, 0, TAU); fill(c, (1, .7, .65), a * .7)
        poly(c, [(0, -52), (-22, -70), (0, -62), (22, -70)], hexc('3E8E3E'), a)
    elif kind == 'onion':
        c.new_path(); c.move_to(0, -80); c.curve_to(50, -40, 70, 40, 0, 60); c.curve_to(-70, 40, -50, -40, 0, -80); fill(c, hexc('B5577A'), a)
        line(c, [(0, -70), (0, 50)], hexc('E9A7C0'), 4, a * .7)
    elif kind == 'dal':
        box(c, -60, -70, 120, 150, hexc('F0A93B'), 10, a, hexc('9C6A1E'), 5); txt(c, 'DAL', 0, 20, 36, (1, 1, 1), 'Inter Display', True, a=a)
    c.restore()

ITEMS = [('rice', -150, -40), ('oil', 0, -70), ('milk', 140, -40), ('tomato', -80, 30), ('onion', 90, 25), ('dal', 10, 10)]
def bag(c, x, y, s, n=6, pop=None, a=1):
    """jute grocery bag, base centre x,y; first n items shown; pop(k)->(dx,dy,alpha,rot) to fly items out"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (kind, ix, iy) in enumerate(ITEMS):
        if k >= n: continue
        dx, dy, al, r = pop(k) if pop else (0, 0, 1, 0)
        if al > 0: item(c, kind, ix + dx, -260 + iy + dy, 1.0, al * a, r)
    poly(c, [(-230, -250), (230, -250), (200, 0), (-200, 0)], JU, a, JUD, 6)
    for k in range(1, 6): line(c, [(-225 + k * 4, -250 + k * 42), (225 - k * 4, -250 + k * 42)], JU2, 3, a * .6)
    c.new_path(); c.arc(-90, -250, 70, math.pi, TAU); c.set_source_rgba(*JUD, a); c.set_line_width(14); c.stroke()
    c.new_path(); c.arc(90, -250, 70, math.pi, TAU); c.stroke()
    box(c, -110, -170, 220, 90, hexc('2A7F78'), 14, a); txt(c, 'HOME', 0, -110, 44, (1, 1, 1), 'Inter Display', True, a=a)
    c.restore()

def note500(c, x, y, s, rot=0, a=1):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -130, -60, 260, 120, hexc('B7B3A8'), 8, a, hexc('6E6A60'), 4); box(c, -114, -44, 228, 88, hexc('D3CFC4'), 6, a)
    c.new_path(); c.arc(-50, 0, 30, 0, TAU); fill(c, hexc('9A968B'), a); txt(c, '₹500', 45, 16, 44, hexc('4A473F'), 'Anton', False, a=a); c.restore()
def stack500(c, x, y, n, p, w=300, h=40):
    for k in range(n):
        u = cl(p * n - k)
        if u > 0: bundle(c, x + (k % 2) * 8 - 4, y - k * (h + 3) - 520 * (1 - eo(u)), w, h, hexc('D3CFC4'), hexc('B7B3A8'), hexc('F2B632'))
def coin(c, x, y, r, a=1):
    c.new_path(); c.arc(x, y, r, 0, TAU); g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, 1, .9, .5); g.add_color_stop_rgb(1, .8, .58, .12)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(.45, .3, .05, a); c.set_line_width(max(2, r * .09)); c.stroke()
    if r > 20: txt(c, '₹', x, y + r * .33, r * .95, hexc('7A5410'), 'Inter Display', True, a=a)
def bank(c, x, y, s, sign='2.5%', flip=1, a=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-190, -300), (0, -400), (190, -300)], hexc('EDE4D0'), a, hexc('8E8470'), 5)
    box(c, -180, -300, 360, 40, hexc('D8CDB5'), 4, a); box(c, -200, -20, 400, 30, hexc('D8CDB5'), 4, a)
    for k in range(4): box(c, -150 + k * 92, -260, 36, 240, hexc('F6EFDF'), 6, a, hexc('B9AE96'), 3)
    txt(c, 'BANK', 0, -335, 40, hexc('5E5440'), 'Inter Display', True, a=a)
    if flip > 0:
        c.save(); c.translate(0, -470); c.scale(1, eb(flip)); box(c, -130, -55, 260, 110, DK, 18, a); txt(c, sign, 0, 28, 76, AM, 'Anton', False, a=a); c.restore()
    c.restore()
def ptag(c, x, y, s, label, rot=0, col=None, a=1):
    """price tag with hole + string"""
    col = col or hexc('F6EBCF'); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-60, -110), (150, -110), (150, 110), (-60, 110), (-140, 0)], col, a, hexc('7D3B34'), 6)
    c.new_path(); c.arc(-80, 0, 16, 0, TAU); fill(c, hexc('7D3B34'), a)
    txt(c, label, 40, 24, fit(c, label, 76, 'Anton', 180), hexc('7D3B34'), 'Anton', False, a=a); c.restore()
def bell(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, -30, 34, math.pi, TAU); c.line_to(44, 34); c.line_to(-44, 34); c.close_path(); fill(c, (1, 1, 1)); c.new_path(); c.arc(0, 42, 13, 0, TAU); fill(c, (1, 1, 1)); c.restore()
def arrow_up(c, x, y, h, w, col, a=1):
    poly(c, [(x - w * .3, y), (x + w * .3, y), (x + w * .3, y - h + w), (x + w * .6, y - h + w), (x, y - h), (x - w * .6, y - h + w), (x - w * .3, y - h + w)], col, a, DK, 6)
def magnifier(c, x, y, s, a=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, 0, 120, 0, TAU); c.set_source_rgba(.85, .95, 1, .25 * a); c.fill_preserve(); c.set_source_rgba(*hexc('3A3A3A'), a); c.set_line_width(22); c.stroke()
    c.save(); c.rotate(.75); box(c, 120, -22, 190, 44, hexc('6B3E1E'), 14, a); c.restore(); c.restore()
def counter_floor(c, y=1330, col=None):
    box(c, -20, y, W + 40, H - y + 20, col or hexc('7D4A2C'), 0); box(c, -20, y, W + 40, 26, hexc('A0663E'), 0)
def snail(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-160, 0); c.curve_to(-120, -40, 120, -40, 170, 0); c.close_path(); fill(c, hexc('A9C77A'));
    c.new_path(); c.arc(0, -95, 95, 0, TAU); fill(c, hexc('C98A4B')); c.new_path(); c.arc(0, -95, 95, 0, TAU); c.set_source_rgb(*hexc('7A4F22')); c.set_line_width(8); c.stroke()
    c.new_path()
    for k in range(60): r = 80 * (1 - k / 60); a = k * .32; c.line_to(r * math.cos(a), -95 + r * math.sin(a))
    c.set_line_width(7); c.stroke()
    line(c, [(150, -10), (175, -70 + 4 * math.sin(t * 3))], hexc('A9C77A'), 10); line(c, [(130, -10), (140, -75)], hexc('A9C77A'), 10)
    c.restore()
def rickshaw(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-200, -40), (-200, -250), (-40, -290), (120, -250), (190, -120), (190, -40)], hexc('F2C230'), 1, hexc('4A3A10'), 6)
    poly(c, [(-210, -250), (-40, -300), (130, -255), (120, -230), (-40, -275), (-200, -232)], hexc('1F3B2D'), 1)
    box(c, -150, -220, 150, 120, hexc('CFE7EF'), 10, 1, hexc('4A3A10'), 5); box(c, 30, -220, 120, 100, hexc('CFE7EF'), 10, 1, hexc('4A3A10'), 5)
    box(c, -200, -60, 390, 34, hexc('1F3B2D'), 6)
    for wx in (-140, 140):
        c.new_path(); c.arc(wx, -20, 46, 0, TAU); fill(c, hexc('222222')); c.new_path(); c.arc(wx, -20, 18, 0, TAU); fill(c, hexc('BBBBBB'))
    c.restore()

# ---------------------------------------------------------------- pictures
def P_hook1(c, t, k):            # passbook balance rolls up
    gteal(c); glow(c, W / 2, 1000, 900, (.6, 1, .9), .22); c.save(); camera(c, 1 + .04 * k, cy=1000)
    v = 100000 + 2500 * eo(seg(t, .3, 2.2))
    passbook(c, W / 2, 1130, 1.2, '₹' + inr(v), [('DEPOSIT ₹1,00,000', INKD), ('INTEREST +₹2,500', hexc('2E8B57'))][:int(1 + 1.99 * seg(t, .3, 1.6))])
    arrow_up(c, 930, 820, 200 * eo(seg(t, .2, 1)), 110, GRN)
    for j in range(4):
        u = t - .4 - j * .45
        if u > 0: coin(c, 760 + j * 40, 560 + min(1, u / .5) ** 2 * 380, 40)
    c.restore(); big(c, 'EARNS MORE.', W / 2, 400, fit(c, 'EARNS MORE.', 190), AM, DK, p=1)
def P_hook2(c, t, k, t0):        # the bag loses items
    gteal(c); c.save(); camera(c, 1 + .04 * k, cy=1100)
    def pop(j):
        u = seg(t - t0, .2 + j * .22, .9 + j * .22)
        if j < 3: return (0, 0, 1, 0)
        return ((j - 4) * 260 * eo(u), -700 * eo(u), 1 - u, (j - 4) * 1.2 * u)
    bag(c, W / 2, 1560, 1.7, 6, pop)
    passbook(c, 260, 780, .5, '₹1,02,500', rot=-.12)
    c.restore(); big(c, 'BUYS LESS?', W / 2, 400, fit(c, 'BUYS LESS?', 200), AM, DK, p=seg(t - t0, 0, .35))
def P_locker(c, t, k, t0):       # never touched; coins drip in
    gteal(c); c.save(); camera(c, 1 + .05 * k, cy=1000)
    box(c, 140, 520, 800, 900, hexc('3C4A4E'), 30, 1, hexc('1C2629'), 10); box(c, 190, 570, 700, 800, hexc('22302F'), 20)
    passbook(c, W / 2, 1060, .78, '₹1,00,000')
    for j in range(6):           # cobwebs
        line(c, [(190, 570 + j * 22), (190 + j * 22, 570)], (1, 1, 1), 2, .18)
    for j in range(5):
        u = (t - t0 - j * .55)
        if u > 0: coin(c, W / 2 + (j % 2) * 60 - 30, 520 + min(1, u / .6) ** 2 * 470, 34, 1)
    c.new_path(); c.arc(870, 980, 60, 0, TAU); fill(c, hexc('B8C2C4')); box(c, 836, 960, 68, 90, hexc('8C979A'), 8)
    c.restore(); capB(c, 'NEVER TOUCHED', 1540, seg(t - t0, 0, .3), 72)
def P_banks(c, t, k, t0):
    gteal(c); c.save(); camera(c, 1 + .04 * k, cy=1100)
    for j, x in enumerate((180, 540, 900)):
        bank(c, x, 1520, .9, '2.5%', eb(seg(t - t0, .2 + j * .3, .6 + j * .3)))
    box(c, -20, 1520, W + 40, 600, hexc('0A2A30'), 0)
    c.restore(); big(c, '2.5%', W / 2, 430, 230, AM, DK, p=seg(t - t0, 0, .35)); capB(c, 'A YEAR', 620, 1, 70)
def P_stack(c, t, k, t0):        # cream: 1 lakh stack + 2,500 drops
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100)
    stack500(c, W / 2, 1420, 10, 1, 380, 44)
    for j in range(5):
        u = seg(t - t0, .5 + j * .18, .9 + j * .18)
        if u > 0: note500(c, W / 2 + (j - 2) * 30, 900 - 120 * j * 0 - 10 * j - 600 * (1 - eo(u)), .9, (j - 2) * .1)
    v = 100000 + 2500 * eo(seg(t - t0, .5, 1.6))
    c.restore(); big(c, '₹' + inr(v), W / 2, 420, fit(c, '₹1,02,500', 200), DK, CR2, p=1)
    tag(c, '+₹2,500 INTEREST', W / 2, 640, 50, (1, 1, 1), TEAL, a=cl(seg(t - t0, 1.2, 1.5)))
def P_magnify(c, t, k, t0):      # not one rupee lost
    blit(c, CREAM); c.save(); camera(c, 1 + .05 * k, cy=1100)
    stack500(c, W / 2, 1420, 10, 1, 380, 44); [note500(c, W / 2 + (j - 2) * 30, 890 - 10 * j, .9, (j - 2) * .1) for j in range(5)]
    u = t - t0; magnifier(c, 540 + 260 * math.sin(u * 2.4), 1050 + 120 * math.cos(u * 1.7), 1.3)
    if u > .8:
        c.save(); c.translate(820, 640); c.rotate(-.18); c.scale(eb(seg(u, .8, 1.1)), eb(seg(u, .8, 1.1)))
        rr(c, -210, -70, 420, 140, 20); c.set_source_rgba(*TEAL, .9); c.set_line_width(10); c.stroke(); txt(c, 'ALL THERE', 0, 26, 70, TEAL, 'Anton', False); c.restore()
    c.restore(); txt(c, 'NOTHING LOST', W / 2, 420, 110, DK, 'Anton', False)
def P_why(c, t, k, t0):          # shop counter, bag half empty, question mark
    gdusk(c); c.save(); camera(c, 1 + .05 * k, cy=1100)
    counter_floor(c, 1340)
    draw_character(c, 820, 1340, 1.6, t, SHOP, 'idle', 'calm', -1)
    bag(c, 380, 1350, 1.05, 3)
    sw = math.sin((t - t0) * 3) * .25
    c.save(); c.translate(380, 560); c.rotate(sw); txt(c, '?', 0, 120, 260, (1, 1, 1), 'Anton', False); c.restore()
    c.restore(); big(c, 'SO WHY?', W / 2, 400, 210, AM, DK, p=seg(t - t0, 0, .3))
def P_inflate(c, t, k, t0):      # price tags inflate like balloons
    gdusk(c); c.save(); camera(c, 1 + .05 * k, cy=1000)
    u = t - t0
    for j, (x, y) in enumerate([(260, 1000), (560, 880), (840, 1060), (400, 1260), (720, 1300)]):
        s = .7 + .55 * eo(seg(u, .1 + j * .12, 1.2 + j * .12)) + .03 * math.sin(u * 4 + j)
        line(c, [(x, y + 110 * s), (x + 10 * math.sin(u * 2 + j), 1560)], (1, 1, 1), 3, .7)
        ptag(c, x, y - 60 * eo(seg(u, .1, 1.5)), s, '₹₹', rot=.25 * math.sin(u * 2 + j))
    c.restore(); big(c, 'INFLATION', W / 2, 430, fit(c, 'INFLATION', 220), AM, DK, p=seg(u, .35, .7))
def P_shelf(c, t, k, t0):        # kirana shelf, tags flip up
    gdusk(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    box(c, 60, 560, 960, 980, hexc('6B3A2A'), 16); u = t - t0
    for r, y in enumerate((900, 1200, 1500)):
        box(c, 80, y, 920, 26, hexc('A0663E'), 4)
        for j, kind in enumerate(['rice', 'oil', 'milk', 'dal'] if r != 1 else ['tomato', 'onion', 'rice', 'oil']):
            x = 200 + j * 230; item(c, kind, x, y - 95, .95)
            fl = seg(u, .2 + (r * 4 + j) * .1, .5 + (r * 4 + j) * .1)
            c.save(); c.translate(x + 70, y + 60); c.scale(1, abs(math.cos(fl * math.pi)) or .01)
            box(c, -46, -30, 92, 60, (1, 1, 1) if fl < .5 else hexc('FCE3C2'), 8); txt(c, '₹' if fl < .5 else '+₹', 0, 20, 46, hexc('7D3B34'), 'Inter Display', True); c.restore()
    c.restore(); tag(c, 'NOVEMBER 2026', W / 2, 420, 64, (1, 1, 1), hexc('7D3B34'))
def P_pump(c, t, k, t0):         # cream: pump inflates a tag to 6.17%
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    h = 90 * math.sin(u * 7) ** 2
    box(c, 170, 900 + h, 120, 420 - h, hexc('5C6670'), 10); box(c, 90, 870 + h, 280, 46, hexc('3A3F45'), 12); box(c, 140, 1300, 180, 260, hexc('7A8590'), 16)
    line(c, [(320, 1500), (470, 1540), (560, 1280)], hexc('3A3F45'), 20)
    v = 6.17 * eo(seg(u, .2, 2.0)); s = 1.2 + 1.0 * eo(seg(u, .2, 2.0))
    ptag(c, 720, 1130, s, '+%.2f%%' % v, rot=-.15)
    c.restore(); big(c, '6.17%', W / 2, 430, 240, DK, CR2, p=seg(u, 0, .4)); capB(c, '', 0)
    txt(c, 'PRICES IN A YEAR', W / 2, 620, 56, hexc('7D3B34'), 'Inter Display', True)
def P_costs(c, t, k, t0):        # bag price tag 1,00,000 -> 1,06,170
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    bag(c, 400, 1580, 1.45, 6)
    v = 100000 + 6170 * eo(seg(u, .5, 2.2))
    line(c, [(600, 1150), (720, 1000)], hexc('7D3B34'), 4)
    ptag(c, 800, 940, 1.35 + .1 * eo(seg(u, .5, 2.2)), '₹' + inr(v), rot=.18 + .05 * math.sin(u * 3))
    c.restore(); capB(c, '', 0); txt(c, 'SAME THINGS', W / 2, 400, 80, DK, 'Anton', False)
    big(c, '₹' + inr(v), W / 2, 560, fit(c, '₹1,06,170', 150), RD if v > 103000 else DK, RDS if v > 103000 else CR2, p=1)
def P_race(c, t, k, t0):         # two stacks: bank +2,500 vs prices +6,170
    gteal(c); c.save(); camera(c, 1 + .04 * k, cy=1150); u = t - t0
    box(c, -20, 1560, W + 40, 600, hexc('0A2A30'), 0)
    nb = int(5 * eo(seg(u, .1, 1.0))); npz = int(12 * eo(seg(u, .8, 2.3)))
    for j in range(nb): bundle(c, 270, 1560 - j * 64, 340, 58, G1, G2, PAP)
    for j in range(npz): bundle(c, 760, 1560 - j * 64, 340, 58, hexc('F2B88A'), hexc('E9A15B'), PAP)
    c.restore()
    tag(c, 'BANK +₹2,500', 290, 1180, 50, (1, 1, 1), TEAL, a=cl(seg(u, .1, .4)))
    tag(c, 'PRICES +₹6,170', 760, 680, 50, (1, 1, 1), hexc('C96F45'), a=cl(seg(u, .8, 1.1)))
    txt(c, 'IN ONE YEAR', W / 2, 400, 90, (1, 1, 1), 'Anton', False)
def P_gap(c, t, k, t0):          # plank falls short across the gap
    gdusk(c); c.save(); camera(c, 1 + .05 * k, cy=1100); u = t - t0
    poly(c, [(-20, 1250), (380, 1250), (360, H + 20), (-20, H + 20)], hexc('5C2F30'))
    poly(c, [(720, 1250), (W + 20, 1250), (W + 20, H + 20), (740, H + 20)], hexc('5C2F30'))
    bag(c, 900, 1250, .78, 6)
    ext = 270 * eo(seg(u, .1, .9)); tip = -.35 * eo(seg(u, 1.0, 1.6))
    c.save(); c.translate(370, 1250); c.rotate(tip); box(c, -60, -50, 60 + ext, 50, hexc('2F6DB5'), 8, 1, PBD, 5); txt(c, '₹1,02,500', (ext) / 2, -8, 30, (1, 1, 1), 'Inter Display', True); c.restore()
    passbook(c, 180, 1080, .4, '₹1,02,500')
    c.restore()
    big(c, '₹3,670', W / 2, 460, 210, RD, RDS, p=seg(u, .9, 1.3)); capB(c, 'SHORT', 660, seg(u, 1.0, 1.3), 76)
def P_street(c, t, k, t0):       # subscribe: bag rolls through the market lane
    gteal(c); u = t - t0
    for j in range(5):
        x = (j * 300 - u * 260) % 1500 - 200
        box(c, x, 760, 230, 600, [hexc('2A7F78'), hexc('C96F45'), hexc('E9A15B')][j % 3], 10); poly(c, [(x - 20, 760), (x + 250, 760), (x + 220, 700), (x + 10, 700)], hexc('F1E8CF'))
        box(c, x + 40, 900, 150, 140, hexc('0A2A30'), 8)
    box(c, -20, 1360, W + 40, 600, hexc('134A4B'), 0)
    for j in range(8): box(c, (j * 180 - u * 400) % 1300 - 100, 1440, 100, 16, (1, 1, 1), 4, .35)
    bag(c, W / 2, 1420 - 20 * abs(math.sin(u * 6)), 1.25, 6)
    bell(c, 960, 330, .8); txt(c, 'subscribe', W / 2, 1560, 48, (1, 1, 1), 'Inter Display', True, a=.9)
def P_food(c, t, k, t0):         # vegetable cart, FOOD +9.04%
    gdusk(c); c.save(); camera(c, 1 + .05 * k, cy=1150); u = t - t0
    box(c, -20, 1500, W + 40, 600, hexc('5C2F30'), 0)
    box(c, 80, 1120, 920, 270, hexc('8A5A32'), 14, 1, hexc('4A2E18'), 6)
    for j in range(8):
        item(c, 'tomato' if j % 2 else 'onion', 150 + j * 112, 1080 - 30 * (j % 3), 1.15)
    for j in range(7):
        item(c, 'onion' if j % 2 else 'tomato', 200 + j * 115, 990 - 25 * (j % 2), 1.0)
    for wx in (260, 820): c.new_path(); c.arc(wx, 1420, 90, 0, TAU); fill(c, hexc('3A2A1A')); c.new_path(); c.arc(wx, 1420, 28, 0, TAU); fill(c, hexc('BBA080'))
    for j, x in enumerate((320, 760)):
        sc = eb(seg(u, .4 + j * .3, .8 + j * .3)); c.save(); c.translate(x, 760); c.scale(sc, sc); ptag(c, 0, 0, 1.2, '+9%', rot=.2 * math.sin(u * 3 + j)); c.restore()
    c.restore(); big(c, 'FOOD +9.04%', W / 2, 430, fit(c, 'FOOD +9.04%', 200), RD, RDS, p=seg(u, 0, .35))
def P_snail(c, t, k, t0):        # snail (savings 2.5%) vs auto-rickshaw (food 9.04%)
    gteal(c); u = t - t0
    box(c, -20, 1420, W + 40, 700, hexc('0A2A30'), 0); box(c, -20, 1410, W + 40, 18, hexc('F1E8CF'), 0)
    for j in range(7): box(c, (j * 190 - u * 50) % 1300 - 100, 1580, 110, 14, (1, 1, 1), 4, .3)
    snail(c, 230 + 40 * u, 1410, 1.4, u); tag(c, 'SAVINGS 2.5%', 260 + 40 * u, 1060, 50, (1, 1, 1), TEAL)
    rx = -300 + 620 * eo(seg(u, .3, 2.0)) * 1.4; rickshaw(c, rx, 1640, 1.5); tag(c, 'FOOD 9.04%', min(max(rx, 200), 780), 880, 50, (1, 1, 1), hexc('C96F45'), a=cl((rx + 150) / 250))
    big(c, '3.6x', W / 2, 470, 230, AM, DK, p=seg(u, .9, 1.3)); capB(c, 'FASTER', 680, seg(u, 1.0, 1.3), 70)
def P_close(c, t, k, t0):        # back to the passbook, rate line blank, pen hovers
    gteal(c); glow(c, W / 2, 1000, 900, (.6, 1, .9), .22); c.save(); camera(c, 1 + .04 * k, cy=1000); u = t - t0
    blink = '_' if int(u * 3) % 2 == 0 else ' '
    passbook(c, W / 2, 1130, 1.2, '₹1,02,500', [('RATE:  ' + blink + ' %', hexc('7D3B34'))], pen=(-120 + 30 * math.sin(u * 2), -110 + 10 * math.cos(u * 3)))
    c.restore(); big(c, 'YOUR RATE?', W / 2, 400, fit(c, 'YOUR RATE?', 200), AM, DK, p=seg(u, 0, .35))

# cut list: (start, function)
CUTS = [(0, 'hook1'), (wl(0, .52), 'hook2'), (LN[1][0] - .1, 'locker'), (LN[2][0] - .1, 'banks'), (wl(2, .46), 'stack'),
        (LN[3][0] - .1, 'magnify'), (LN[4][0] - .1, 'why'), (LN[5][0] - .1, 'inflate'), (LN[6][0] - .1, 'shelf'), (wl(6, .45), 'pump'),
        (LN[7][0] - .1, 'costs'), (LN[8][0] - .1, 'race'), (wl(8, .52), 'gap'), (LN[9][0] - .1, 'street'), (LN[10][0] - .1, 'food'),
        (wl(10, .45), 'snail'), (LN[11][0] - .1, 'close')]
FN = dict(hook1=lambda c, t, t0: P_hook1(c, t, t), hook2=P_hook2, locker=P_locker, banks=P_banks, stack=P_stack, magnify=P_magnify,
          why=P_why, inflate=P_inflate, shelf=P_shelf, pump=P_pump, costs=P_costs, race=P_race, gap=P_gap, street=P_street,
          food=P_food, snail=P_snail, close=P_close)
def frame(c, t):
    i = max(j for j, (s, _) in enumerate(CUTS) if s <= t or j == 0); t0, name = CUTS[i]
    t1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else END; k = cl((t - t0) / max(.5, t1 - t0))
    c.save(); f = FN[name]
    if name == 'hook1': P_hook1(c, t, k)
    elif name == 'street': P_street(c, t, k, t0)
    else: f(c, t, k, t0)
    c.restore()

def thumb(out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    gteal(c); glow(c, W / 2, 1150, 900, (.6, 1, .9), .25)
    passbook(c, 360, 1180, .7, '₹1,02,500', rot=-.14)
    bag(c, 770, 1560, .95, 3)
    for j in range(3): item(c, ['rice', 'oil', 'milk'][j], 640 + j * 170, 900 - j * 120, 1.0, .85, j * .6)
    box(c, 0, 210, W, 330, hexc('0A2A30'), 0)
    big(c, 'YOUR SAVINGS', W / 2, 330, fit(c, 'YOUR SAVINGS', 150), (1, 1, 1), DK, p=1)
    big(c, 'BUY LESS', W / 2, 480, fit(c, 'BUY LESS', 150), AM, DK, p=1)
    big(c, '-₹3,670', W / 2, 1720, 190, RD, RDS, p=1)
    s.write_to_png(out)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sheet':
        ts = [0.05]
        for i, (s0, _) in enumerate(CUTS):
            s1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else END
            ts += [s0 + .05, (s0 + s1) / 2, s1 - .06]
        sheet(frame, ts, sys.argv[2], 6)
    elif mode == 'video': render(frame, END, sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else None)
    elif mode == 'thumb': thumb(sys.argv[2])
