"""SF71 - I Gave AI a ₹10,000 Monthly Budget. Can It Find Savings? Full Frame look, skill v6.8, palette plum + cream.
Main object: the paper budget slip (seven lines, ₹10,000) and the scissors that cut a third off it.
python3 scenes.py sheet OUT.png [timing.json] | video OUT.mp4 timing.json audio.wav | thumb OUT.png"""
import sys, os, json, math
sys.path.insert(0, '/root/work/kit/premium-explainer-video')
from engine.fullframe import *

HERE = os.path.dirname(os.path.abspath(__file__))
TLF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'timing.json')
if os.path.exists(TLF):
    TL = json.load(open(TLF)); LN = TL['lines']; END = TL['total'] + .35
else:
    d = [4.2, 4.6, 5.0, 6.0, 3.2, 2.9, 4.6, 3.6, 2.2, 5.6, 3.4]; LN = []; t = .15
    for x in d: LN.append([t, t + x]); t += x + .3
    END = t + .4
def wl(i, f): a, b = LN[i]; return a + f * (b - a)

PL = [hexc(v) for v in PALETTES['plum']]
def gpl(c): grad(c, PL)
def gdeep(c): grad(c, [PL[1], PL[2], hexc('1A1230')])
RD, RDS = (1, .42, .34), (.25, .04, .05)
PAPR, PAPR2, INKC = hexc('F7F1E3'), hexc('DCCFB4'), hexc('2B2433')
STEEL, STEEL2 = hexc('C9CED3'), hexc('8A9098')
MUST, MUST2 = hexc('E0A526'), hexc('A8741A')
LILAC = hexc('B9A3D6')
ITEMS = [('Food delivery', 3200), ('Groceries', 1800), ('Streaming apps', 1150), ('Cab rides', 1600),
         ('Mobile', 350), ('Gym', 1200), ('Eating out', 700)]

def tag(c, s, x, y, size=46, col=(1, 1, 1), fillc=DK, a=1):
    font(c, 'Inter Display', size, True); q = tw(c, s) + 44
    box(c, x - q / 2, y - size * 1.05, q, size * 1.5, fillc, 18, a); txt(c, s, x, y, size, col, 'Inter Display', True, a=a)

def slip(c, x, y, s, hi=-1, gone=0.0, total=True, rot=0, lines=7, amt=None):
    """paper budget slip, centred top at x,y. hi = highlighted row; gone = how far row 0 has been pulled out (0..1)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    h = 150 + 92 * 7 + 120
    zig = [(300 - i * 30, h + (16 if i % 2 else 0)) for i in range(21)]
    poly(c, [(-300 + 10, 14), (300 + 10, 14)] + [(px + 10, py + 14) for px, py in zig], (0, 0, 0), .25)
    poly(c, [(-300, 0), (300, 0)] + zig, PAPR)
    txt(c, 'MY MONTH', 0, 92, 52, INKC, 'Anton', False)
    line(c, [(-250, 124), (250, 124)], PAPR2, 4, 1, [10, 8])
    for i, (nm, v) in enumerate(ITEMS[:lines]):
        yy = 190 + i * 92
        if i == 0 and gone > 0: continue
        if i == hi: box(c, -280, yy - 58, 560, 84, MUST, 10, .9)
        vv = v if (amt is None or i != 0) else amt
        txt(c, nm, -250, yy, 44, INKC, 'Inter Display', True, al=0)
        txt(c, '₹' + inr(vv), 250, yy, 44, INKC, 'Inter Display', True, al=1)
    if total:
        line(c, [(-250, 190 + 7 * 92 - 50), (250, 190 + 7 * 92 - 50)], INKC, 4)
        txt(c, 'TOTAL', -250, 190 + 7 * 92 + 10, 48, INKC, 'Anton', False, al=0)
        txt(c, '₹10,000', 250, 190 + 7 * 92 + 10, 48, INKC, 'Anton', False, al=1)
    c.restore()

def scissors(c, x, y, s, open_, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for sg in (1, -1):
        c.save(); c.rotate(sg * open_ * .35)
        poly(c, [(0, -14 * sg), (330, -4 * sg), (330, 4 * sg), (0, 16 * sg)], STEEL, 1, STEEL2, 4)
        c.new_path(); c.arc(-95, 46 * sg, 52, 0, TAU); c.set_source_rgb(*MUST); c.set_line_width(26); c.stroke()
        line(c, [(-50, 30 * sg), (0, 0)], MUST, 24)
        c.restore()
    c.new_path(); c.arc(0, 0, 12, 0, TAU); fill(c, STEEL2); c.restore()

def phone(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -260, -500, 520, 1000, hexc('1B1724'), 56); box(c, -232, -452, 464, 900, hexc('F4F0FA'), 30)
    box(c, -60, -480, 120, 16, hexc('3A3446'), 8); c.restore()

def bubble(c, x, y, w, h, col, a=1):
    box(c, x, y, w, h, col, 28, a); poly(c, [(x + w - 60, y + h - 4), (x + w - 10, y + h + 30), (x + w - 110, y + h - 4)], col, a)

def dbag(c, x, y, s, lid=0.0, rot=0):
    """insulated food-delivery bag (mustard cube)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-230, -200), (230, -200), (290, -250), (-170, -250)], hexc('F0C04E'))
    poly(c, [(230, -200), (290, -250), (290, 190), (230, 240)], MUST2)
    box(c, -230, -200, 460, 440, MUST, 14)
    box(c, -150, -120, 300, 190, hexc('F6D77A'), 20); txt(c, '₹', 0, 20, 140, MUST2, 'Anton', False)
    box(c, -100, -330, 200, 40, INKC, 18, 1); line(c, [(-100, -310), (-160, -250)], INKC, 18); line(c, [(100, -310), (160, -250)], INKC, 18)
    if lid > 0:
        c.save(); c.translate(0, -250); c.rotate(-lid * .9); poly(c, [(-230, 0), (290, 0), (290, -40), (-230, -40)], hexc('F0C04E'), 1, MUST2, 4); c.restore()
    c.restore()

def note(c, x, y, s, rot, val='100'):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -120, -55, 240, 110, hexc('B9A3D6'), 8, 1, hexc('6A4C86'), 5); box(c, -104, -40, 208, 80, hexc('D8CBEA'), 6)
    txt(c, '₹' + val, 0, 14, 40, hexc('463266'), 'Inter Display', True); c.restore()

def bell(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, -30, 34, math.pi, TAU); c.line_to(44, 34); c.line_to(-44, 34); c.close_path(); fill(c, (1, 1, 1)); c.new_path(); c.arc(0, 42, 13, 0, TAU); fill(c, (1, 1, 1)); c.restore()

def table(c, y=1420, col='3A2A4A'):
    box(c, -20, y, W + 40, H - y + 20, hexc(col), 0); box(c, -20, y, W + 40, 18, hexc('5A4470'), 0)

# ---------------------------------------------------------------- pictures
def P_hook(c, t, k, t0=0):       # slip on a table, scissors snip a third off
    u = t - t0; gpl(c); glow(c, W / 2, 900, 900, (1, .9, .7), .16); table(c, 1500)
    c.save(); camera(c, 1.02 + .05 * k, cy=1000)
    slip(c, W / 2, 500, 1.1, hi=0, total=True, rot=-.02)
    o = abs(math.sin(u * 5.5)) if u < 2.2 else .05
    scissors(c, W / 2 + 330 - 60 * eo(seg(u, 0, 1.2)), 705, 1.5, o, rot=math.pi)
    c.restore()
    big(c, 'A THIRD.', W / 2, 330, fit(c, 'A THIRD.', 190), AM, DK, p=seg(u, 0, .3) if t0 > 0 else 1)
    big(c, 'NO BILLS?', W / 2, 1720, fit(c, 'NO BILLS?', 170), AM, DK, p=1)

def P_nobills(c, t, k, t0):      # empty bill spike, a paper clip swings on it
    u = t - t0; gdeep(c); table(c, 1380)
    c.save(); camera(c, 1 + .05 * k, cy=1100)
    box(c, 340, 1300, 400, 80, hexc('6F5A86'), 14); line(c, [(540, 1300), (540, 640)], STEEL, 16)
    poly(c, [(528, 650), (552, 650), (540, 600)], STEEL)
    c.save(); c.translate(540, 760); c.rotate(.5 * math.sin(u * 3.5) * math.exp(-u * .4))
    c.new_path(); c.arc(0, 90, 60, 0, math.pi); c.line_to(-60, 0); c.arc(-30, 0, 30, math.pi, TAU); c.line_to(0, 110)
    c.set_source_rgb(*STEEL); c.set_line_width(12); c.stroke(); c.restore()
    c.restore(); capB(c, 'not a single bill', 1560, seg(u, 0, .2), 70)
    big(c, '0 BILLS', W / 2, 420, fit(c, '0 BILLS', 200), AM, DK, p=seg(u, 0, .3))

def P_rent(c, t, k, t0):         # front door, RENT PAID tag swings
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .05 * k, cy=900)
    box(c, 250, 300, 580, 1150, hexc('2B1F45'), 14); box(c, 290, 340, 500, 1110, hexc('8C6B4E'), 8)
    for yy in (400, 860):
        for xx in (340, 560): box(c, xx, yy, 180, 380, hexc('7A5C42'), 10)
    c.new_path(); c.arc(740, 900, 24, 0, TAU); fill(c, AM)
    c.save(); c.translate(740, 930); c.rotate(.35 * math.sin(u * 4) * math.exp(-u * .5))
    line(c, [(0, 0), (0, 120)], PAPR2, 5); box(c, -140, 120, 280, 130, PAPR, 12); txt(c, 'RENT PAID', 0, 205, 48, hexc('2E7D5B'), 'Anton', False); c.restore()
    box(c, -20, 1450, W + 40, 500, hexc('2B1F45'), 0); c.restore()
    capB(c, 'after rent', 1640, seg(u, 0, .2), 72)

def P_ten(c, t, k, t0):          # cream: bundle of notes lands, ₹10,000
    u = t - t0; blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1100)
    for j in range(10):
        p = eo(seg(u, .05 + j * .06, .35 + j * .06));
        if p > 0: bundle(c, W / 2 - 230 + (j % 2) * 10, 1250 - j * 44 - 500 * (1 - p), 460, 40, LILAC, hexc('6A4C86'), PAPR)
    c.restore(); big(c, '₹' + inr(int(10000 * eo(seg(u, .05, .8)) / 100) * 100), W / 2, 560, 220, hexc('463266'), PAPR, p=1)
    txt(c, 'example budget', W / 2, 1480, 52, hexc('6A4C86'), 'Inter Display', True)

def P_spent(c, t, k, t0):        # notes fly out to seven tags, counter runs to ₹0
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    pos = [(200, 700), (540, 600), (880, 700), (180, 1150), (900, 1150), (340, 1480), (740, 1480)]
    labs = ['FOOD', 'GROCERY', 'APPS', 'CABS', 'MOBILE', 'GYM', 'FRIENDS']
    for i, ((x, y), l) in enumerate(zip(pos, labs)):
        tag(c, l, x, y, 48, (1, 1, 1), hexc('2B1F45'))
    for j in range(14):
        p = eo(seg(u, .1 + j * .09, .6 + j * .09)); tx, ty = pos[j % 7]
        if 0 < p < 1: note(c, W / 2 + (tx - W / 2) * p, 1000 + (ty - 60 - 1000) * p, 1.1, p * 3 + j)
    for j in range(max(0, 8 - int(8 * seg(u, .1, 1.5)))): bundle(c, W / 2 - 170, 1060 - j * 40, 340, 36, LILAC, hexc('6A4C86'), PAPR)
    c.restore(); v = 10000 * (1 - eo(seg(u, .1, 1.6)))
    if u < 1.6: big(c, '₹' + inr(int(v / 50) * 50), W / 2, 330, 190, AM, DK)
    else: big(c, '₹0 LEFT', W / 2, 330, 190, RD, RDS, p=seg(u, 1.6, 1.85))

def P_chat(c, t, k, t0):         # phone: the seven lines typed into Claude
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    phone(c, W / 2, 980, 1.25, -.03)
    c.save(); c.translate(W / 2, 980); c.rotate(-.03); c.scale(1.25, 1.25)
    txt(c, 'Claude', 0, -390, 40, hexc('463266'), 'Inter Display', True)
    n = int(cl(u / 1.6) * 7 + .999)
    bubble(c, -190, -340, 380, 80 + 56 * n, LILAC)
    for i in range(n): txt(c, ITEMS[i][0] + '  ₹' + inr(ITEMS[i][1]), -170, -270 + i * 56, 30, hexc('2B1F45'), 'Inter Display', True, al=0)
    c.restore(); c.restore()
    big(c, '7 LINES', W / 2, 300, fit(c, '7 LINES', 190), AM, DK, p=seg(u, 0, .3))
    capB(c, 'example budget', 1700, 1, 60)

def P_statement(c, t, k, t0):    # a bank statement slides away, stamped NOT SENT
    u = t - t0; gdeep(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    x = W / 2 + 900 * eo(seg(u, 1.0, 1.8)) ** 2
    c.save(); c.translate(x, 980); c.rotate(.04)
    box(c, -330, -460, 660, 920, PAPR, 10); box(c, -330, -460, 660, 110, hexc('6A4C86'), 10)
    txt(c, 'STATEMENT', 0, -385, 50, (1, 1, 1), 'Anton', False)
    for i in range(10): box(c, -280, -300 + i * 70, 300 + (i * 53) % 200, 22, PAPR2, 6); box(c, 150, -300 + i * 70, 130, 22, PAPR2, 6)
    s = eb(seg(u, .2, .5)); c.save(); c.rotate(-.18); c.scale(1.6 - .6 * s, 1.6 - .6 * s)
    if u > .2: box(c, -250, -70, 500, 140, RD, 16, .0); c.new_path(); rr(c, -250, -70, 500, 140, 16); c.set_source_rgb(*RD); c.set_line_width(12); c.stroke(); txt(c, 'NOT SENT', 0, 35, 96, RD, 'Anton', False)
    c.restore(); c.restore(); c.restore()
    capB(c, 'no statement', 1700, seg(u, 0, .2), 70)

def P_bag(c, t, k, t0):          # delivery bag swings in, ₹3,200
    u = t - t0; gpl(c); glow(c, W / 2, 950, 700, (1, .85, .5), .2); c.save(); camera(c, 1 + .05 * k, cy=1000)
    dbag(c, W / 2, 1000 - 600 * (1 - eb(seg(u, 0, .5))), 1.5, lid=.0, rot=.06 * math.sin(u * 5) * math.exp(-u))
    c.restore(); big(c, '₹3,200', W / 2, 360, 230, AM, DK, p=seg(u, .15, .45)); capB(c, 'food delivery', 1620, seg(u, 0, .2), 72)

def P_cab(c, t, k, t0):          # auto rickshaw drives across, ₹1,600
    u = t - t0; gdeep(c); box(c, -20, 1300, W + 40, 700, hexc('2B2433'), 0)
    for j in range(6): box(c, (j * 240 - u * 700) % 1440 - 180, 1420, 120, 16, PAPR2, 6)
    x = -300 + 1500 * eio(seg(u, 0, 2.2)) if u < 2.2 else 1200
    x = min(x, W / 2 + 40 * u) if u < 1.6 else x
    c.save(); c.translate(x, 1120); c.scale(1.5, 1.5)
    poly(c, [(-200, 60), (-200, -140), (-40, -200), (160, -200), (200, -60), (200, 60)], hexc('2E7D5B'))
    poly(c, [(-180, -130), (-40, -190), (150, -190), (170, -130)], MUST)
    box(c, -150, -120, 140, 110, hexc('BFDDDA'), 10); box(c, 20, -120, 150, 110, hexc('1B1724'), 10)
    for wx in (-130, 140): c.new_path(); c.arc(wx, 70, 46, 0, TAU); fill(c, INKC); c.new_path(); c.arc(wx, 70, 18, 0, TAU); fill(c, STEEL)
    c.restore(); big(c, '₹1,600', W / 2, 400, 230, AM, DK, p=seg(u, .15, .45)); capB(c, 'cab rides', 1640, seg(u, 0, .2), 72)

def P_total(c, t, k, t0):        # cream: slip totals, counter runs to ₹10,000
    u = t - t0; blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=900)
    slip(c, W / 2, 330, 1.0, hi=-1, total=u > 1.2)
    c.restore(); v = 10000 * eo(seg(u, .1, 1.2))
    box(c, 0, 1390, W, 330, hexc('F1E8CF'), 0, .9)
    big(c, '₹' + inr(int(v / 10) * 10), W / 2, 1560, 220, hexc('463266'), PAPR)
    if u > 1.2: txt(c, 'EXACTLY', W / 2, 1380, 70, hexc('6A4C86'), 'Anton', False, a=seg(u, 1.2, 1.4))

def P_ask(c, t, k, t0):          # magnifier sweeps over the slip, ₹3,350?
    u = t - t0; gdeep(c); c.save(); camera(c, 1 + .05 * k, cy=1000)
    slip(c, W / 2, 420, 1.05, rot=.02)
    mx, my = W / 2 + 230 * math.sin(u * 2.2), 900 + 260 * math.cos(u * 1.6)
    c.new_path(); c.arc(mx, my, 150, 0, TAU); c.set_source_rgba(1, 1, 1, .18); c.fill_preserve(); c.set_source_rgb(*hexc('2B1F45')); c.set_line_width(26); c.stroke()
    line(c, [(mx + 110, my + 110), (mx + 260, my + 260)], hexc('2B1F45'), 40)
    c.restore(); big(c, '₹3,350?', W / 2, 330, 230, AM, DK, p=seg(u, .1, .4))

def P_answer(c, t, k, t0):       # the delivery row lights up and is pulled out of the slip
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .05 * k, cy=1000)
    g = eo(seg(u, .5, 1.3))
    slip(c, W / 2, 470, 1.05, hi=0, gone=1 if g > 0 else 0)
    if g > 0:
        c.save(); c.translate(W / 2, 470 + 1.05 * 190 - 380 * g); c.rotate(-.06 * g); c.scale(1.05 + .35 * g, 1.05 + .35 * g)
        box(c, -300, -68, 600, 100, MUST, 12); txt(c, 'Food delivery', -260, 0, 44, INKC, 'Inter Display', True, al=0); txt(c, '₹3,200', 260, 0, 44, INKC, 'Inter Display', True, al=1); c.restore()
    c.restore(); big(c, 'ONE LINE', W / 2, 1660, fit(c, 'ONE LINE', 200), AM, DK, p=seg(u, 0, .3))

def P_third(c, t, k, t0):        # cream: tall paper bar, the delivery part fills a third
    u = t - t0; blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1000)
    box(c, 340, 560, 400, 900, hexc('E7DCC6'), 14, 1, hexc('B8A888'), 5)
    f = .32 * eo(seg(u, .1, 1.0)); box(c, 340, 1460 - 900 * f, 400, 900 * f, MUST, 14)
    for q in (1, 2): line(c, [(320, 1460 - 300 * q), (760, 1460 - 300 * q)], hexc('8A7A5C'), 3, 1, [12, 10])
    c.restore(); big(c, '%d%%' % round(100 * f), W / 2, 420, 240, hexc('463266'), PAPR, p=1)
    txt(c, 'of the budget', W / 2, 1620, 58, hexc('6A4C86'), 'Inter Display', True)

def P_cut(c, t, k, t0):          # scissors trim the delivery strip: ₹3,200 -> ₹1,200
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    p = eo(seg(u, .3, 1.4)); wlen = 860 - 540 * p
    box(c, W / 2 - 430, 900, wlen, 130, MUST, 12)
    if 0 < p < 1: box(c, W / 2 - 430 + wlen, 900 + 900 * p * p, 860 - wlen, 130, MUST, 12)
    scissors(c, W / 2 - 430 + wlen + 10, 965, 1.4, abs(math.sin(u * 7)) if u < 1.5 else .1)
    c.restore(); v = 3200 - 2000 * p
    big(c, '₹' + inr(int(v / 10) * 10), W / 2, 450, 230, AM, DK); capB(c, "Claude's cut", 1540, 1, 72)

def P_fee(c, t, k, t0):          # bag lid opens, a fee tag swings out
    u = t - t0; gdeep(c); table(c, 1450); c.save(); camera(c, 1 + .05 * k, cy=1000)
    dbag(c, W / 2 - 170, 1230, 1.0, lid=eo(seg(u, .1, .6)))
    q = eo(seg(u, .4, 1.0))
    c.save(); c.translate(W / 2 + 230, 640 + 80 * q); c.rotate(.25 * math.sin(u * 3) * math.exp(-u * .5))
    line(c, [(0, -200), (0, 0)], PAPR2, 5)
    poly(c, [(-70, 0), (70, 0), (190, 60), (190, 230), (-190, 230), (-190, 60)], PAPR, 1, hexc('7D3B34'), 6)
    txt(c, '₹17.58', 0, 150, 84, hexc('7D3B34'), 'Anton', False); txt(c, 'PER ORDER', 0, 205, 34, hexc('7D3B34'), 'Inter Display', True); c.restore()
    c.restore(); capB(c, 'platform fee', 1620, seg(u, 0, .2), 72); txt(c, 'March 2026', W / 2, 1710, 44, PAPR2, 'Inter Display', True)
    big(c, '+₹18', W / 2, 330, 200, AM, DK, p=seg(u, .5, .8))

def P_sub(c, t, k, t0):          # subscribe: delivery scooter rides through a lane of shops
    u = t - t0; gpl(c)
    for j in range(5):
        x = (j * 300 - u * 300) % 1500 - 200
        box(c, x, 700, 240, 620, [PL[1], PL[2], hexc('5A4470')][j % 3], 10)
        box(c, x + 30, 640, 180, 56, PAPR, 8); box(c, x + 40, 900, 160, 200, hexc('F6D77A'), 6, .5)
    box(c, -20, 1320, W + 40, 700, hexc('1B1724'), 0)
    c.save(); c.translate(W / 2, 1230 + 6 * math.sin(u * 14)); c.scale(1.2, 1.2)
    for wx in (-150, 150): c.new_path(); c.arc(wx, 60, 50, 0, TAU); fill(c, INKC); c.new_path(); c.arc(wx, 60, 20, 0, TAU); fill(c, STEEL)
    poly(c, [(-190, 40), (190, 40), (150, -40), (-40, -40), (-120, -20)], hexc('2E7D5B')); line(c, [(150, -40), (120, -160)], STEEL, 12)
    c.restore(); dbag(c, W / 2 - 110, 1100 + 6 * math.sin(u * 14), .45)
    bell(c, 960, 330, .8); txt(c, 'subscribe', W / 2, 1560, 48, (1, 1, 1), 'Inter Display', True, a=.9)

def P_twothirds(c, t, k, t0):    # phone bubble: "two-thirds of the way", bar fills to 2/3
    u = t - t0; gpl(c); c.save(); camera(c, 1 + .04 * k, cy=1000)
    phone(c, W / 2, 1000, 1.2)
    c.save(); c.translate(W / 2, 1000); c.scale(1.2, 1.2)
    bubble(c, -200, -330, 400, 200, LILAC); txt(c, '"about two-thirds', -175, -250, 34, hexc('2B1F45'), 'Inter Display', True, al=0); txt(c, 'of the way"', -175, -200, 34, hexc('2B1F45'), 'Inter Display', True, al=0)
    box(c, -200, 0, 400, 70, hexc('DCD3E8'), 35); box(c, -200, 0, 400 * .667 * eo(seg(u, .3, 1.2)), 70, MUST, 35)
    txt(c, 'Claude said', 0, 160, 34, hexc('6A4C86'), 'Inter Display', True)
    c.restore(); c.restore(); big(c, '2/3?', W / 2, 330, 230, AM, DK, p=seg(u, .1, .4))

def P_half(c, t, k, t0):         # cream: grocery bag drops +₹200, the bar slides back to 54%
    u = t - t0; blit(c, CREAM); c.save(); camera(c, 1 + .04 * k, cy=1000)
    box(c, 140, 800, 800, 110, hexc('E7DCC6'), 55, 1, hexc('B8A888'), 5)
    f = .667 - (.667 - .537) * eo(seg(u, .8, 1.8)); box(c, 140, 800, 800 * f, 110, MUST, 55)
    line(c, [(540, 770), (540, 940)], hexc('463266'), 5, 1, [10, 8]); txt(c, 'HALF', 540, 1000, 44, hexc('463266'), 'Inter Display', True)
    p = eb(seg(u, .2, .8)); y = 1180; xo = 700 * (1 - p)
    c.save(); c.translate(xo, 0)
    poly(c, [(420, y), (660, y), (700, y + 300), (380, y + 300)], hexc('C9A46B'), 1, hexc('8A6A3A'), 5)
    for j, col in enumerate(('2E7D5B', 'E0A526', 'C4482E')): c.new_path(); c.arc(470 + j * 70, y - 10, 38, 0, TAU); fill(c, hexc(col))
    txt(c, '+₹200 groceries', 540, y + 380, 52, hexc('6A4C86'), 'Inter Display', True); c.restore()
    c.restore(); big(c, '%d%%' % round(100 * f), W / 2, 450, 240, hexc('463266') if u < 1.8 else hexc('A83A2C'), PAPR, p=1)

def P_close(c, t, k, t0):        # back to the slip and the scissors, hovering
    u = t - t0; gpl(c); glow(c, W / 2, 900, 900, (1, .9, .7), .16); table(c, 1500)
    c.save(); camera(c, 1.02 + .04 * k, cy=1000)
    slip(c, W / 2, 500, 1.1, hi=int(u * 2.4) % 7, total=True, rot=-.02)
    scissors(c, W / 2 + 280 + 30 * math.sin(u * 2), 705, 1.5, .3 + .2 * math.sin(u * 4), rot=math.pi)
    c.restore(); big(c, 'YOUR LINE?', W / 2, 330, fit(c, 'YOUR LINE?', 190), AM, DK, p=seg(u, 0, .3))

CUTS = [(0, 'hook'), (wl(0, .62), 'nobills'), (LN[1][0] - .1, 'rent'), (wl(1, .38), 'ten'), (wl(1, .72), 'spent'),
        (LN[2][0] - .1, 'chat'), (wl(2, .62), 'statement'), (LN[3][0] - .1, 'bag'), (wl(3, .36), 'cab'), (wl(3, .68), 'total'),
        (LN[4][0] - .1, 'ask'), (LN[5][0] - .1, 'answer'), (LN[6][0] - .1, 'third'), (wl(6, .5), 'cut'),
        (LN[7][0] - .1, 'fee'), (LN[8][0] - .1, 'sub'), (LN[9][0] - .1, 'twothirds'), (wl(9, .5), 'half'), (LN[10][0] - .1, 'close')]
FN = dict(nobills=P_nobills, rent=P_rent, ten=P_ten, spent=P_spent, chat=P_chat, statement=P_statement, bag=P_bag, cab=P_cab,
          total=P_total, ask=P_ask, answer=P_answer, third=P_third, cut=P_cut, fee=P_fee, sub=P_sub, twothirds=P_twothirds,
          half=P_half, close=P_close)
def frame(c, t):
    i = max(j for j, (s, _) in enumerate(CUTS) if s <= t or j == 0); t0, name = CUTS[i]
    t1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else END; k = cl((t - t0) / max(.5, t1 - t0))
    c.save()
    if name == 'hook': P_hook(c, t, k)
    else: FN[name](c, t, k, t0)
    c.restore()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'sheet':
        ts = [0.05]
        for i, (s0, _) in enumerate(CUTS):
            s1 = CUTS[i + 1][0] if i + 1 < len(CUTS) else END
            ts += [s0 + .05, (s0 + s1) / 2, s1 - .06]
        sheet(frame, ts, sys.argv[2], 6)
    elif mode == 'video': render(frame, END, sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else None)
