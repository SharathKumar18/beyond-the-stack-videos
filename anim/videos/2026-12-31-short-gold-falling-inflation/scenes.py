"""SF35 - Why Is Gold Falling Even When Inflation Is High? Full Frame look v6.0, palette forest + cream.
Main object: a 10-gram gold coin in a red velvet box (the family's locker gold).
python3 scenes.py sheet OUT.png [timing.json] | video OUT.mp4 timing.json audio.wav | thumb OUT.png"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/work/skill'))
from engine.fullframe import *
from engine.looks import draw_character, cast

HERE = os.path.dirname(os.path.abspath(__file__))
TLF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'timing.json')
if os.path.exists(TLF):
    TL = json.load(open(TLF)); LN = TL['lines']; END = TL['total']
else:
    d = [6.0, 6.0, 3.4, 2.2, 1.6, 5.0, 7.0, 3.0, 5.4, 2.8]; LN = []; t = .15
    for x in d: LN.append([t, t + x]); t += x + .3
    END = t + .5
def wl(i, f): a, b = LN[i]; return a + f * (b - a)

FO = [hexc(v) for v in PALETTES['forest']]
def gfor(c): grad(c, FO)
def gdeep(c): grad(c, [FO[1], FO[2], hexc('06201A')])
TITLE = 'Why Is Gold Falling Even When Inflation Is High?'
JEW = cast(TITLE, 1)
GO, GO2, GOD = hexc('F2C443'), hexc('D49A22'), hexc('7A5410')
VE, VE2 = hexc('9B1F33'), hexc('5E0F1E')
RD, RDS = (1, .42, .34), (.25, .04, .05)
GRN = hexc('7FD3A0'); INK = hexc('1E2A2E'); STEEL, STEEL2 = hexc('B9C3C6'), hexc('7E8A8E')

def tag(c, s, x, y, size=46, col=(1, 1, 1), fillc=DK, a=1):
    font(c, 'Inter Display', size, True); q = tw(c, s) + 44
    box(c, x - q / 2, y - size * 1.05, q, size * 1.5, fillc, 18, a); txt(c, s, x, y, size, col, 'Inter Display', True, a=a)

def gcoin(c, x, y, r, a=1, spin=1.0, label='10 g'):
    """gold coin; spin = horizontal squash (cos of angle)"""
    c.save(); c.translate(x, y); c.scale(max(.06, abs(spin)), 1)
    c.new_path(); c.arc(0, 0, r, 0, TAU); g = cairo.RadialGradient(-r * .35, -r * .35, r * .1, 0, 0, r)
    g.add_color_stop_rgb(0, 1, .95, .62); g.add_color_stop_rgb(.7, *GO); g.add_color_stop_rgb(1, *GO2)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*GOD, a); c.set_line_width(max(3, r * .07)); c.stroke()
    c.new_path(); c.arc(0, 0, r * .8, 0, TAU); c.set_source_rgba(*GOD, .5 * a); c.set_line_width(max(2, r * .03)); c.stroke()
    if r > 40 and abs(spin) > .5: txt(c, label, 0, r * .16, r * .42, GOD, 'Anton', False, a=a)
    c.restore()

def vbox(c, x, y, s, lid=1.0, coin=True, a=1, glint=0):
    """red velvet box, base centre x,y; open lid stands behind; gold coin sits in the cushion"""
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-200, -150), (200, -150), (185, -330), (-185, -330)], VE2, a)          # open lid (behind)
    box(c, -170, -315, 340, 150, hexc('C8384E'), 24, a * .9)                          # lid lining
    box(c, -200, -150, 400, 150, VE2, 22, a); box(c, -185, -140, 370, 125, VE, 16, a)
    box(c, -150, -128, 300, 70, hexc('C8384E'), 30, a)
    if coin: gcoin(c, 0, -175, 95, a)
    if glint > 0:
        for j in range(4):
            ang = j * TAU / 4 + glint * 2 + .4; line(c, [(math.cos(ang) * 115, -175 + math.sin(ang) * 115), (math.cos(ang) * 150, -175 + math.sin(ang) * 150)], (1, .95, .7), 6, a * .8)
    c.restore()

def note(c, x, y, s, val='500', rot=0, a=1):
    col = {'500': ('D3CFC4', 'B7B3A8', '4A473F'), '200': ('F2C87A', 'D9A04A', '6A4410'), '100': ('C9B8E0', 'A08CC0', '3E2E60')}[val]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -130, -60, 260, 120, hexc(col[1]), 8, a, hexc('6E6A60'), 4); box(c, -114, -44, 228, 88, hexc(col[0]), 6, a)
    c.new_path(); c.arc(-50, 0, 30, 0, TAU); fill(c, hexc(col[1]), a); txt(c, '₹' + val, 45, 16, 44, hexc(col[2]), 'Anton', False, a=a); c.restore()

def pulley(c, x, y, s, d, t):
    """wheel at x,y; d = 0..1 how far the gold side has dropped. Left rope: tomato basket (prices). Right: velvet box."""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -18, -260, 36, 200, hexc('5B3A22'), 8); box(c, -260, -280, 520, 40, hexc('6E4A2C'), 10)
    c.save(); c.rotate(d * 6); c.new_path(); c.arc(0, 0, 110, 0, TAU); fill(c, hexc('8A6A48')); c.new_path(); c.arc(0, 0, 110, 0, TAU)
    c.set_source_rgb(*hexc('3E2A18')); c.set_line_width(12); c.stroke()
    for j in range(6): a_ = j * TAU / 6; line(c, [(0, 0), (100 * math.cos(a_), 100 * math.sin(a_))], hexc('3E2A18'), 8)
    c.restore(); c.new_path(); c.arc(0, 0, 22, 0, TAU); fill(c, hexc('3E2A18'))
    ly = 380 - 330 * d; ry = 380 + 330 * d
    line(c, [(-110, 0), (-110, ly)], hexc('E8DCC0'), 8); line(c, [(110, 0), (110, ry)], hexc('E8DCC0'), 8)
    # basket of groceries with price tags (left, rising)
    c.save(); c.translate(-110, ly + 20)
    poly(c, [(-150, 0), (150, 0), (120, 190), (-120, 190)], hexc('C99A5B'), 1, hexc('6B4A24'), 6)
    for j in range(4): line(c, [(-140 + j * 4, 40 + j * 40), (140 - j * 4, 40 + j * 40)], hexc('8A6A3A'), 4, .6)
    for j, (dx, col) in enumerate([(-80, 'E0483A'), (0, 'F2C14E'), (80, 'B5577A')]):
        c.new_path(); c.arc(dx, -30, 52, 0, TAU); fill(c, hexc(col))
    box(c, 40, -150, 150, 70, (1, .97, .9), 12, 1, hexc('7D3B34'), 4); txt(c, '+₹', 115, -100, 44, hexc('7D3B34'), 'Anton', False)
    c.restore()
    vbox(c, 110, ry + 200, .8, 1, True, glint=0)
    c.restore()

def chalkboard(c, x, y, s, l1, l2, wipe=0.0, wipe_x=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -380, -260, 760, 520, hexc('6B4A2C'), 20); box(c, -350, -232, 700, 464, hexc('23352E'), 10)
    txt(c, 'GOLD 24K · 10 g', 0, -130, 52, (1, 1, 1), 'Inter Display', True, a=.9)
    txt(c, l1, 0, 0, 58, hexc('F6E7B0'), 'Inter Display', True, a=.95)
    txt(c, l2, 0, 140, fit(c, l2, 96, 'Anton', 640), hexc('F6E7B0'), 'Anton', False)
    if wipe_x is not None:
        box(c, wipe_x - 90, -40, 180, 260, hexc('2E4A40'), 10, .9)
        box(c, wipe_x - 80, 210, 160, 50, hexc('C9A46A'), 10); box(c, wipe_x - 80, 240, 160, 30, hexc('3A3A3A'), 8)
    c.restore()

def dial(c, x, y, r, val, lo, hi, label, col=GO):
    c.new_path(); c.arc(x, y, r, math.pi, TAU); c.close_path(); fill(c, hexc('F4EEDF'))
    c.new_path(); c.arc(x, y, r, math.pi, TAU); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    for j in range(11):
        a_ = math.pi + j * math.pi / 10; line(c, [(x + math.cos(a_) * r * .82, y + math.sin(a_) * r * .82), (x + math.cos(a_) * r * .95, y + math.sin(a_) * r * .95)], INK, 6)
    f = (val - lo) / (hi - lo); a_ = math.pi + cl(f) * math.pi
    line(c, [(x, y), (x + math.cos(a_) * r * .78, y + math.sin(a_) * r * .78)], hexc('C0392B'), 14)
    c.new_path(); c.arc(x, y, 22, 0, TAU); fill(c, INK)
    txt(c, label, x, y + 80, 48, (1, 1, 1), 'Inter Display', True)

def building(c, x, y, s, sign, a=1):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-260, -420), (0, -540), (260, -420)], hexc('EDE4D0'), a, hexc('8E8470'), 5)
    box(c, -250, -420, 500, 50, hexc('D8CDB5'), 4, a); box(c, -280, -20, 560, 40, hexc('D8CDB5'), 4, a)
    for k in range(5): box(c, -215 + k * 95, -370, 44, 350, hexc('F6EFDF'), 6, a, hexc('B9AE96'), 3)
    txt(c, sign, 0, -455, fit(c, sign, 42, 'Inter Display', 420), hexc('5E5440'), 'Inter Display', True, a=a)
    c.restore()

def certificate(c, x, y, s, rot=0, rate='6.5%'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -330, -230, 660, 460, hexc('FBF6E6'), 16, 1, hexc('2F8F6B'), 10); box(c, -300, -200, 600, 400, hexc('FBF6E6'), 10, 1, hexc('9CC9B4'), 4)
    txt(c, 'FIXED DEPOSIT', 0, -120, 56, hexc('176049'), 'Anton', False)
    txt(c, 'SAMPLE', 0, -60, 34, hexc('9A9A9A'), 'Inter Display', True)
    txt(c, rate + ' A YEAR', 0, 60, 84, INK, 'Anton', False)
    txt(c, '1 YEAR', 0, 140, 40, hexc('6B6353'), 'Inter Display', True)
    c.restore()

def almirah(c, x, y, s, open_=1.0):
    """steel home locker cupboard, centre x,y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -300, -420, 600, 840, STEEL2, 20); box(c, -280, -400, 560, 800, hexc('3A4448'), 12)
    box(c, -260, -60, 520, 24, STEEL, 4)
    vbox(c, 0, 40, .9, 1, True)
    w = 280 * (1 - .85 * open_)
    box(c, -280, -400, w, 800, STEEL, 12, 1, STEEL2, 4); box(c, 280 - w, -400, w, 800, STEEL, 12, 1, STEEL2, 4)
    box(c, -280 + w - 30, -40, 14, 90, STEEL2, 6); box(c, 280 - w + 16, -40, 14, 90, STEEL2, 6)
    c.restore()

def bar(c, x, y, w=150, h=56, a=1):
    poly(c, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 22, y - h), (x - w / 2 + 22, y - h)], GO, a, GOD, 4)
    poly(c, [(x - w / 2 + 22, y - h), (x + w / 2 - 22, y - h), (x + w / 2 - 34, y - h - 10), (x - w / 2 + 34, y - h - 10)], hexc('FFE39A'), a)

def stamp(c, x, y, s, down, word):
    c.save(); c.translate(x, y - 260 * (1 - down)); c.scale(s, s)
    box(c, -60, -330, 120, 200, hexc('6B3E1E'), 30); box(c, -150, -140, 300, 70, hexc('4A2A14'), 14); box(c, -170, -70, 340, 60, hexc('2F2F2F'), 10)
    c.restore()

def bell(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, -30, 34, math.pi, TAU); c.line_to(44, 34); c.line_to(-44, 34); c.close_path(); fill(c, (1, 1, 1)); c.new_path(); c.arc(0, 42, 13, 0, TAU); fill(c, (1, 1, 1)); c.restore()

def arrow(c, x, y, h, w, col, up=True, a=1):
    sgn = -1 if up else 1
    poly(c, [(x - w * .3, y), (x + w * .3, y), (x + w * .3, y + sgn * (h - w)), (x + w * .6, y + sgn * (h - w)), (x, y + sgn * h), (x - w * .6, y + sgn * (h - w)), (x - w * .3, y + sgn * (h - w))], col, a, DK, 5)

def table(c, y=1380):
    box(c, -20, y, W + 40, H - y + 20, hexc('5A3A24'), 0); box(c, -20, y, W + 40, 22, hexc('7A5234'), 0)

# ---------------------------------------------------------------- pictures
def P_hook1(c, t, k):            # pulley: groceries rise, gold box drops
    gfor(c); glow(c, W / 2, 1000, 900, (1, .9, .6), .18); c.save(); camera(c, 1 + .04 * k, cy=1000)
    d = .1 + .9 * eo(seg(t, .3, 2.6)) + .01 * math.sin(t * 4)
    pulley(c, W / 2, 600, 1.45, d * .8, t)
    arrow(c, 120, 1150, 60 + 220 * eo(seg(t, .3, 1.2)), 110, GRN, True)
    arrow(c, 970, 700, 60 + 220 * eo(seg(t, 1.0, 1.9)), 110, RD, False)
    c.restore()
    big(c, 'PRICES UP.', W / 2, 330, fit(c, 'PRICES UP.', 180), AM, DK, p=1)
    if t > 1.0: big(c, 'GOLD DOWN?', W / 2, 1600, fit(c, 'GOLD DOWN?', 180), AM, DK, p=seg(t, 1.0, 1.35))
def P_hook2(c, t, k, t0):        # velvet box, notes fly away, -55,000 counter
    gfor(c); c.save(); camera(c, 1 + .05 * k, cy=1100); u = t - t0
    table(c, 1420); vbox(c, W / 2, 1420, 1.6, 1, True)
    for j in range(7):
        p = seg(u, .1 + j * .15, 1.1 + j * .15)
        if 0 < p < 1: note(c, W / 2 + (j - 3) * 60 + (j - 3) * 220 * eo(p), 1050 - 650 * eo(p), .9, '500', (j - 3) * .5 * p, 1 - p * .7)
    v = 55700 * eo(seg(u, 0, 1.0))
    c.restore(); big(c, '-₹' + inr(v), W / 2, 420, fit(c, '-₹55,700', 200), RD, RDS, p=1); capB(c, '10 GRAMS OF GOLD', 640, seg(u, .1, .4), 62)
def P_jan(c, t, k, t0):          # jeweller's chalkboard, January
    gfor(c); c.save(); camera(c, 1 + .04 * k, cy=1050); u = t - t0
    table(c, 1450); draw_character(c, 900, 1450, 1.45, t, JEW, 'idle', 'calm', -1)
    chalkboard(c, 470, 930, 1.18, 'JANUARY 2026', '₹1,83,000' if u > .3 else '')
    vbox(c, 420, 1450, 1.0, 1, True)
    c.restore(); tag(c, 'JANUARY PEAK', W / 2, 360, 60, (1, 1, 1), hexc('0B3329'))
def P_now(c, t, k, t0):          # duster wipes; new price chalked
    gfor(c); c.save(); camera(c, 1 + .04 * k, cy=1050); u = t - t0
    table(c, 1450); draw_character(c, 900, 1450, 1.45, t, JEW, 'idle', 'calm', -1)
    wx = -300 + 600 * eo(seg(u, 0, .8))
    l2 = '₹1,83,000' if u < .45 else ('' if u < .9 else '₹1,27,300')
    chalkboard(c, 470, 930, 1.18, '29 DEC 2026' if u > .45 else 'JANUARY 2026', l2, wipe_x=wx if u < 1.0 else None)
    vbox(c, 420, 1450, 1.0, 1, True)
    c.restore(); tag(c, 'NOW', W / 2, 360, 64, (1, 1, 1), hexc('0B3329'))
def P_drop(c, t, k, t0):         # cream: stack of notes shrinks 1,83,000 -> 1,27,300
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    p = eo(seg(u, .1, 1.1)); n = int(round(18 - 6 * p))
    for j in range(n): bundle(c, W / 2 + (j % 2) * 8 - 4, 1500 - j * 46, 380, 42, hexc('D3CFC4'), hexc('B7B3A8'), GO)
    for j in range(6):
        if 18 - j - 1 >= n:
            q = seg(u, .3 + j * .2, .9 + j * .2); note(c, W / 2 + 380 * eo(q) * (1 if j % 2 else -1), 1500 - (17 - j) * 46 - 200 * q, .9, '500', q, 1 - q)
    v = 183000 - 55700 * p if p < .999 else 127300
    gcoin(c, 880, 1500 - n * 46 - 60, 70)
    c.restore(); big(c, '₹' + inr(v), W / 2, 430, fit(c, '₹1,83,000', 200), DK if p < .5 else RD, CR2 if p < .5 else RDS, p=1)
    txt(c, 'ABOUT 30% DOWN', W / 2, 620, 62, hexc('176049'), 'Inter Display', True, a=cl(seg(u, 1.2, 1.5)))
def P_rupee(c, t, k, t0):        # magnifier over a rupee coin: not the rupee
    gdeep(c); c.save(); camera(c, 1 + .05 * k, cy=1050); u = t - t0
    c.new_path(); c.arc(W / 2, 1050, 330, 0, TAU); fill(c, STEEL); c.new_path(); c.arc(W / 2, 1050, 330, 0, TAU); c.set_source_rgb(*STEEL2); c.set_line_width(14); c.stroke()
    txt(c, '₹1', W / 2, 1130, 250, hexc('4A5458'), 'Anton', False)
    mx = W / 2 + 160 * math.sin(u * 2.5); c.new_path(); c.arc(mx, 980, 190, 0, TAU); c.set_source_rgba(.85, .95, 1, .2); c.fill_preserve(); c.set_source_rgb(*hexc('2A2A2A')); c.set_line_width(24); c.stroke()
    c.save(); c.translate(mx, 980); c.rotate(.75); box(c, 190, -26, 240, 52, hexc('6B3E1E'), 14); c.restore()
    c.restore(); big(c, 'NOT THE RUPEE', W / 2, 420, fit(c, 'NOT THE RUPEE', 160), AM, DK, p=seg(u, 0, .35))
def P_dollar(c, t, k, t0):       # dollar price tag slides down a ramp further than India's
    gdeep(c); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    poly(c, [(60, 820), (1020, 1500), (1020, 1560), (60, 880)], hexc('2F8F6B'))
    p1 = eo(seg(u, .1, 1.3)); p2 = eo(seg(u, .3, 1.6))
    for (p, lab, off, col) in [(p1 * .30 / .36, 'INDIA -30%', -60, hexc('F6EBCF')), (p2, 'DOLLARS -36%', 60, GO)]:
        x = 200 + 560 * p; y = 820 + (1500 - 820) * (x - 60) / 960 - 120 + off * 2.4
        gcoin(c, x, y + 40, 80, spin=math.cos(u * 3 + off)); tag(c, lab, min(x, 700), y - 90, 54, INK if col != GO else INK, col)
    c.restore(); big(c, 'IN DOLLARS', W / 2, 400, fit(c, 'IN DOLLARS', 190), AM, DK, p=seg(u, 0, .35)); capB(c, 'EVEN MORE', 600, seg(u, .8, 1.1), 66)
def P_why(c, t, k, t0):          # coin spinning on the table
    gfor(c); c.save(); camera(c, 1 + .06 * k, cy=1100); u = t - t0
    table(c, 1380); gcoin(c, W / 2, 1180, 190, spin=math.cos(u * 7))
    c.restore(); big(c, 'SO WHY?', W / 2, 430, 220, AM, DK, p=seg(u, 0, .3))
def P_interest(c, t, k, t0):     # cream: stamp slams INTEREST
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    dn = eo(seg(u, .05, .35)) if u < .9 else 1 - eo(seg(u, .9, 1.3))
    box(c, 190, 1050, 700, 420, hexc('FBF6E6'), 14, 1, hexc('C9C1AE'), 4)
    if u > .35:
        c.save(); c.translate(W / 2, 1270); c.rotate(-.12); rr(c, -300, -90, 600, 180, 24); c.set_source_rgba(*hexc('176049'), .9); c.set_line_width(12); c.stroke(); txt(c, '%', 0, 50, 140, hexc('176049'), 'Anton', False); c.restore()
    stamp(c, W / 2, 1240, 1.4, dn, '%')
    c.restore(); big(c, 'INTEREST', W / 2, 460, fit(c, 'INTEREST', 220), hexc('176049'), CR2, p=seg(u, .3, .6))
def P_rbi(c, t, k, t0):          # central bank, dial pushed 5.5 -> 6%
    gfor(c); c.save(); camera(c, 1 + .04 * k, cy=1050); u = t - t0
    building(c, W / 2, 1660, 1.25, 'CENTRAL BANK')
    v = 5.5 + .5 * eo(seg(u, .4, 1.4)); dial(c, W / 2, 900, 210, v, 4, 7, '')
    c.restore(); big(c, '%.1f%%' % v if v < 5.99 else '6%', W / 2, 390, 230, AM, DK, p=1); txt(c, 'RBI RATE', W / 2, 600, 66, (1, 1, 1), 'Inter Display', True)
def P_usa(c, t, k, t0):          # second building: America too
    gdeep(c); c.save(); camera(c, 1 + .04 * k, cy=1050); u = t - t0
    building(c, W / 2, 1560, 1.25, 'US CENTRAL BANK')
    for j in range(3):
        q = seg(u, .2 + j * .3, .7 + j * .3); arrow(c, 300 + j * 240, 900, 200 * eo(q), 100, GRN, True, a=cl(q * 3))
    c.restore(); big(c, 'AMERICA TOO', W / 2, 400, fit(c, 'AMERICA TOO', 190), AM, DK, p=seg(u, 0, .35)); txt(c, 'RATES UP', W / 2, 600, 66, (1, 1, 1), 'Inter Display', True)
def P_fd(c, t, k, t0):           # FD certificate, coins pop out
    blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    certificate(c, W / 2, 1050, 1.25, -.04)
    for j in range(5):
        q = u - .5 - j * .35
        if q > 0: gcoin(c, 250 + j * 145, 1400 + 40 * math.sin(j) - 260 * math.sin(min(q, 1) * math.pi) * (1 - min(q, 1) * .4), 44, spin=math.cos(q * 6), label='')
    c.restore(); big(c, '6.5%', W / 2, 420, 230, hexc('176049'), CR2, p=seg(u, 0, .35)); txt(c, 'FD PAYS', W / 2, 600, 70, hexc('0B3329'), 'Inter Display', True)
def P_locker(c, t, k, t0):       # home locker: gold pays 0
    gfor(c); c.save(); camera(c, 1 + .05 * k, cy=1050); u = t - t0
    almirah(c, W / 2, 1100, 1.15, eo(seg(u, .1, .9)))
    c.restore(); big(c, '₹0', W / 2, 400, 240, AM, DK, p=seg(u, .5, .8)); capB(c, 'GOLD PAYS NOTHING', 1640, seg(u, .6, .9), 62)
def P_move(c, t, k, t0):         # follow the money: notes walk from the gold box to the FD
    gdeep(c); c.save(); camera(c, 1 + .04 * k, cy=1100); u = t - t0
    box(c, -20, 1400, W + 40, 600, hexc('0B3329'), 0)
    vbox(c, 250, 1400, 1.2, 1, True); certificate(c, 800, 1180, .72, .05)
    for j in range(8):
        q = ((u * .55 + j / 8) % 1)
        x = 330 + 420 * q; y = 1150 - 380 * math.sin(q * math.pi); note(c, x, y, .75, '500', .3 * math.sin(q * 6))
    v = 1 - .25 * eo(seg(u, .3, 2.0))
    arrow(c, 250, 800, 60 + 240 * eo(seg(u, .6, 1.4)), 120, RD, False)
    c.restore(); big(c, 'MONEY MOVES', W / 2, 400, fit(c, 'MONEY MOVES', 190), AM, DK, p=seg(u, 0, .35))
def P_sub(c, t, k, t0):          # subscribe: coin rolls along a lane of jewellers' shutters
    gfor(c); u = t - t0
    for j in range(5):
        x = (j * 300 - u * 260) % 1500 - 200
        box(c, x, 760, 240, 560, [hexc('2F8F6B'), hexc('176049'), hexc('5A3A24')][j % 3], 10)
        for r in range(7): line(c, [(x + 20, 820 + r * 50), (x + 220, 820 + r * 50)], (1, 1, 1), 3, .25)
        box(c, x + 30, 700, 180, 56, hexc('F1E8CF'), 8)
    box(c, -20, 1360, W + 40, 600, hexc('0B3329'), 0)
    gcoin(c, W / 2, 1270, 90, spin=1.0); c.save(); c.translate(W / 2, 1270); c.rotate(u * 4); line(c, [(0, -70), (0, 70)], GOD, 5, .5); c.restore()
    bell(c, 960, 330, .8); txt(c, 'subscribe', W / 2, 1560, 48, (1, 1, 1), 'Inter Display', True, a=.9)
def P_buy(c, t, k, t0):          # vault: bars stack up to 675 tonnes
    gdeep(c); c.save(); camera(c, 1 + .04 * k, cy=1150); u = t - t0
    box(c, -20, 1500, W + 40, 600, hexc('3A4448'), 0)
    n = int(48 * eo(seg(u, .1, 2.2)))
    for j in range(n):
        row = j // 6; col = j % 6; bar(c, 150 + col * 155 + (row % 2) * 30, 1500 - row * 74, 160, 66)
    v = 675 * eo(seg(u, .1, 2.2))
    c.restore(); big(c, '%d TONNES' % round(v), W / 2, 430, fit(c, '675 TONNES', 200), AM, DK, p=1); capB(c, 'CENTRAL BANKS BOUGHT', 640, seg(u, .1, .4), 58)
def P_fell(c, t, k, t0):         # price tag on top of the stack still slides down
    gdeep(c); c.save(); camera(c, 1 + .05 * k, cy=1150); u = t - t0
    box(c, -20, 1500, W + 40, 600, hexc('3A4448'), 0)
    for j in range(48):
        row = j // 6; col = j % 6; bar(c, 150 + col * 155 + (row % 2) * 30, 1500 - row * 74, 160, 66)
    q = eo(seg(u, .2, 1.6)); y = 900 + 350 * q
    line(c, [(W / 2, 640), (W / 2, y - 100)], hexc('E8DCC0'), 5)
    c.save(); c.translate(W / 2, y); c.rotate(.1 * math.sin(u * 3))
    poly(c, [(-60, -110), (200, -110), (200, 110), (-60, 110), (-140, 0)], hexc('F6EBCF'), 1, hexc('7D3B34'), 6); txt(c, 'PRICE', 60, 24, 64, hexc('7D3B34'), 'Anton', False); c.restore()
    arrow(c, 880, 900, 300 * q, 100, RD, False)
    c.restore(); big(c, 'STILL FELL', W / 2, 430, fit(c, 'STILL FELL', 200), RD, RDS, p=seg(u, .3, .6))
def P_close(c, t, k, t0):        # back to the velvet box on the pulley rope, at home
    gfor(c); glow(c, W / 2, 1000, 900, (1, .9, .6), .18); c.save(); camera(c, 1 + .04 * k, cy=1000); u = t - t0
    pulley(c, W / 2, 600, 1.45, .08 + .02 * math.sin(u * 3), t)
    c.restore(); big(c, 'YOUR GOLD?', W / 2, 330, fit(c, 'YOUR GOLD?', 200), AM, DK, p=seg(u, 0, .35))

CUTS = [(0, 'hook1'), (wl(0, .5), 'hook2'), (LN[1][0] - .1, 'jan'), (wl(1, .45), 'now'), (wl(1, .78), 'drop'),
        (LN[2][0] - .1, 'rupee'), (wl(2, .45), 'dollar'), (LN[3][0] - .1, 'why'), (LN[4][0] - .1, 'interest'),
        (LN[5][0] - .1, 'rbi'), (wl(5, .62), 'usa'), (LN[6][0] - .1, 'fd'), (wl(6, .42), 'locker'), (wl(6, .72), 'move'),
        (LN[7][0] - .1, 'sub'), (LN[8][0] - .1, 'buy'), (wl(8, .62), 'fell'), (LN[9][0] - .1, 'close')]
FN = dict(hook2=P_hook2, jan=P_jan, now=P_now, drop=P_drop, rupee=P_rupee, dollar=P_dollar, why=P_why, interest=P_interest,
          rbi=P_rbi, usa=P_usa, fd=P_fd, locker=P_locker, move=P_move, sub=P_sub, buy=P_buy, fell=P_fell, close=P_close)
def frame(c, t):
    i = max(j for j, (s, _) in enumerate(CUTS) if s <= t or j == 0); t0, name = CUTS[i]
    t1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else END; k = cl((t - t0) / max(.5, t1 - t0))
    c.save()
    if name == 'hook1': P_hook1(c, t, k)
    else: FN[name](c, t, k, t0)
    c.restore()

def thumb(out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    gfor(c); glow(c, W / 2, 1150, 900, (1, .9, .6), .25)
    table(c, 1500); vbox(c, W / 2, 1500, 1.9, 1, True, glint=.4)
    arrow(c, 900, 760, 330, 150, RD, False); arrow(c, 180, 1090, 330, 150, GRN, True)
    box(c, 0, 200, W, 360, hexc('0B3329'), 0)
    big(c, 'PRICES UP', W / 2, 330, fit(c, 'PRICES UP', 150), (1, 1, 1), DK, p=1)
    big(c, 'GOLD DOWN?', W / 2, 490, fit(c, 'GOLD DOWN?', 150), AM, DK, p=1)
    big(c, '-₹55,700', W / 2, 1760, 180, RD, RDS, p=1)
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
