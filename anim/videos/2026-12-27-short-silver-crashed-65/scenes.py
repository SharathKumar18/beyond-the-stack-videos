"""SF32 - Silver Crashed 65%: What Went Wrong? Full Frame look v6.0, palette plum+navy+cream. Main object: a 1 kg silver bar + the aunt's silver coins.
python3 scenes.py sheet OUT.png [timing.json] | video OUT.mp4 timing.json audio.wav | thumb OUT.png"""
import sys, os, json, math, random
sys.path.insert(0, os.path.expanduser('~/work/skill'))
from engine.fullframe import *
from engine.looks import draw_character, cast

HERE = os.path.dirname(os.path.abspath(__file__))
TLF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'timing.json')
if os.path.exists(TLF): TL = json.load(open(TLF)); LN = TL['lines']; END = TL['total']
else:
    d = [6.4, 1.8, 3.9, 2.4, 5.6, 3.3, 3.5, 5.6, 3.0, 3.6, 5.6, 3.0]; LN = []; t = .15
    for x in d: LN.append([t, t + x]); t += x + .3
    END = t + .8
S = [l[0] for l in LN]
def wl(i, f): a, b = LN[i]; return a + f * (b - a)

PL = [hexc(v) for v in PALETTES['plum']]; NV = [hexc(v) for v in PALETTES['navy']]
def gplum(c): grad(c, PL)
def gnavy(c): grad(c, NV)
TITLE = 'Silver Crashed 65%: What Went Wrong?'
AUNT = cast(TITLE, 0); JEW = cast(TITLE, 1)
SL1, SL2, SL3, SLD = hexc('F4F6FA'), hexc('C9CFDA'), hexc('9AA3B3'), hexc('5E6678')
VEL, VEL2 = hexc('8E2D45'), hexc('5C1A2D')
RD, RDS = (1, .42, .34), (.25, .04, .05)
GR = hexc('7FC48A')

def tag(c, s, x, y, size=46, col=(1, 1, 1), fillc=DK, a=1):
    font(c, 'Inter Display', size, True); q = tw(c, s) + 44
    box(c, x - q / 2, y - size * 1.05, q, size * 1.5, fillc, 18, a); txt(c, s, x, y, size, col, 'Inter Display', True, a=a)
def bar(c, x, y, s, rot=0, crack=0, a=1):
    """1 kg silver ingot, centre x,y"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-210, 60), (210, 60), (170, -40), (-170, -40)], SL3, a, SLD, 6)
    g = cairo.LinearGradient(0, -110, 0, -40); g.add_color_stop_rgb(0, *SL1); g.add_color_stop_rgb(1, *SL2)
    c.new_path(); [c.line_to(*p) for p in [(-170, -40), (170, -40), (140, -110), (-140, -110)]]; c.close_path(); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*SLD, a); c.set_line_width(6); c.stroke()
    poly(c, [(-210, 60), (-170, -40), (-140, -110), (-150, 60)], SL2, a * .6)
    txt(c, '999 SILVER', 0, -62, 30, SLD, 'Inter Display', True, a=a); txt(c, '1 KG', 0, 30, 40, hexc('414857'), 'Anton', False, a=a)
    line(c, [(-120, -100), (-60, -100)], (1, 1, 1), 6, a * .8)
    if crack > 0:
        pts = [(-20, -110), (10, -70), (-15, -30), (20, 10), (0, 60)]; k = max(2, int(len(pts) * crack + .99))
        line(c, pts[:k], hexc('2E3440'), 7, a)
    c.restore()
def coin(c, x, y, r, a=1, rot=0, mark='999'):
    c.save(); c.translate(x, y); c.scale(1, .98)
    c.new_path(); c.arc(0, 0, r, 0, TAU); g = cairo.RadialGradient(-r * .3, -r * .3, r * .1, 0, 0, r); g.add_color_stop_rgb(0, *SL1); g.add_color_stop_rgb(1, *SL3); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*SLD, a); c.set_line_width(max(2, r * .08)); c.stroke()
    c.new_path(); c.arc(0, 0, r * .78, 0, TAU); c.set_source_rgba(*SLD, .5 * a); c.set_line_width(max(1.5, r * .04)); c.stroke()
    if r > 26: c.rotate(rot); txt(c, mark, 0, r * .17, r * .42, SLD, 'Inter Display', True, a=a)
    c.restore()
def coin_side(c, x, y, w, h=16):
    box(c, x - w / 2, y - h, w, h, SL2, 6, 1, SLD, 3); line(c, [(x - w / 2 + 10, y - h + 4), (x + w / 2 - 10, y - h + 4)], SL1, 3)
def vbox(c, x, y, s, n_coins, lift=None, t=0):
    """velvet coin box, base centre x,y; n_coins rows of coin stacks, lift(k)->(dx,dy,alpha) for flying coins"""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -330, -230, 660, 230, VEL2, 26, 1, hexc('3A0F1C'), 6); box(c, -300, -205, 600, 180, VEL, 18)
    c.restore()
    k = 0
    for row in range(2):
        for col in range(5):
            cx = x + (-240 + col * 120) * s; cy = y + (-130 + row * 70) * s - 40 * s
            dx, dy, al = lift(k) if lift else (0, 0, 1)
            if al > 0: coin(c, cx + dx, cy + dy, 52 * s, al)
            k += 1
def bell(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.arc(0, -30, 34, math.pi, TAU); c.line_to(44, 34); c.line_to(-44, 34); c.close_path(); fill(c, (1, 1, 1)); c.new_path(); c.arc(0, 42, 13, 0, TAU); fill(c, (1, 1, 1)); c.restore()
def arrow_up(c, x, y, h, w, col):
    poly(c, [(x - w * .3, y), (x + w * .3, y), (x + w * .3, y - h + w), (x + w * .6, y - h + w), (x, y - h), (x - w * .6, y - h + w), (x - w * .3, y - h + w)], col, 1, DK, 6)
def stars(c, t, n=40, a=.5):
    r = random.Random(5)
    for _ in range(n):
        x, y, p = r.random() * W, r.random() * 900, r.random() * TAU
        c.new_path(); c.arc(x, y, 3 + 2 * r.random(), 0, TAU); fill(c, (1, 1, 1), a * (.5 + .5 * math.sin(t * 2 + p)))
def sparkle(c, x, y, s, a=1):
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(0, -40), (8, -8), (40, 0), (8, 8), (0, 40), (-8, 8), (-40, 0), (-8, -8)], (1, 1, 1), a); c.restore()
def dollar(c, x, y, r, a=1):
    c.new_path(); c.arc(x, y, r, 0, TAU); fill(c, hexc('3F8F5A'), a); c.new_path(); c.arc(x, y, r * .86, 0, TAU); c.set_source_rgba(*hexc('B9E3B0'), a); c.set_line_width(r * .05); c.stroke()
    txt(c, '$', x, y + r * .36, r * 1.05, hexc('E9F7E1'), 'Anton', False, a=a)
def chest(c, x, y, s, lid=0, glowa=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glowa: g = cairo.RadialGradient(0, -170, 20, 0, -170, 520); g.add_color_stop_rgba(0, 1, .93, .6, .8 * glowa); g.add_color_stop_rgba(1, 1, .93, .6, 0); c.set_source(g); c.paint()
    box(c, -220, -160, 440, 180, hexc('8A5A2E'), 14, 1, hexc('4A2E14'), 7)
    for xx in (-150, 150): box(c, xx - 18, -160, 36, 180, hexc('D9A441'), 4, 1, hexc('4A2E14'), 4)
    c.save(); c.translate(0, -160); c.rotate(-1.1 * lid)
    c.new_path(); c.move_to(-220, 0); c.curve_to(-220, -110, 220, -110, 220, 0); c.close_path(); c.set_source_rgb(*hexc('A06A36')); c.fill_preserve(); c.set_source_rgb(*hexc('4A2E14')); c.set_line_width(7); c.stroke(); c.restore()
    box(c, -30, -175, 60, 64, hexc('D9A441'), 8, 1, hexc('4A2E14'), 5); c.restore()

# ------------------------------------------------------------------ pictures
def p_hook(c, t, k):
    gplum(c); stars(c, t); glow(c, 560, 1000, 700, (.85, .9, 1), .25)
    c.save(); camera(c, 1 + .05 * k, cy=1000)
    poly(c, [(-50, 1160), (640, 1160), (700, 1920), (-50, 1920)], hexc('2B1F45')); poly(c, [(640, 1160), (700, 1920), (760, 1920), (700, 1160)], hexc('1D1530'))
    bob = 6 * math.sin(t * 3); bar(c, 420, 1000 + bob, 2.0)
    for q in range(3): sparkle(c, 150 + q * 260, 760 - (q % 2) * 90, .5 + .4 * abs(math.sin(t * 4 + q)))
    c.restore()
    big(c, 'SILVER', W / 2, 400, 200, AM, DK, p=1); big(c, '-65%', W / 2, 640, 250, RD, RDS, p=1)
    tag(c, 'JAN 2026: ₹4,20,048 / KG', W / 2, 1400, 52)
def p_fall(c, t, t0, t1):
    u = eio(seg(t, t0, t1 - .3)); gplum(c); stars(c, t, 30, .3)
    c.save(); camera(c, 1.03, cy=900)
    poly(c, [(-50, 520), (420, 520), (520, 1920), (-50, 1920)], hexc('2B1F45'))
    bx = 300 + 420 * u; by = 880 + 680 * u * u
    if u < 1:
        for q in range(4): line(c, [(bx - 40 + q * 30, by - 160 - q * 20), (bx - 40 + q * 30, by - 300 - q * 30)], (1, 1, 1), 5, .35)
    bar(c, bx, by, 1.5, rot=.5 * u, crack=seg(t, t1 - .4, t1 - .1))
    if u >= 1:
        for q in range(8): a = q / 8 * math.pi; r = 120 + 200 * seg(t, t1 - .3, t1); line(c, [(bx + math.cos(a) * 140, by + 60 - math.sin(a) * 30), (bx + math.cos(a) * r * 1.6, by + 60 - math.sin(a) * r * .5)], SL2, 6, .6)
    c.restore()
    v = 420048 + (145590 - 420048) * u
    capB(c, 'SILVER, PER KG', 330); big(c, '₹' + inr(v), W / 2, 520, 200, RD if u > .3 else AM, RDS if u > .3 else DK)
    if u >= 1: tag(c, '23 DEC 2026', W / 2, 1720 - 60, 48)
def p_wrong(c, t, k):
    gplum(c); glow(c, W / 2, 1200, 800, (.8, .85, 1), .2)
    c.save(); camera(c, 1 + .06 * k, cy=1200)
    box(c, -20, 1350, W + 40, 600, hexc('2B1F45'), 0)
    bar(c, W / 2, 1220, 2.2, rot=-.05, crack=1)
    for q in range(5): coin(c, 200 + q * 170, 1460 + (q % 2) * 40, 34, .9)
    c.restore()
    big(c, 'WHAT WENT', W / 2, 520, 190, (1, 1, 1), hexc('2B1F45'), p=seg(t, S[0] + .1, S[0] + .3) if False else 1)
    big(c, 'WRONG?', W / 2, 760, 230, AM, DK)
def p_chest(c, t, t0, t1):
    u = eo(seg(t, t0, t1 - .2)); gnavy(c)
    c.save(); camera(c, 1.02 + .03 * u, cy=1100)
    line(c, [(60, 1330), (1020, 1330)], hexc('8FB4D9'), 10); line(c, [(60, 1360), (1020, 1360)], hexc('8FB4D9'), 10)
    for q in range(12): box(c, 70 + q * 82, 1318, 30, 56, hexc('5A7FA8'), 3)
    line(c, [(960, 1320), (960, 900)], (1, 1, 1), 10); poly(c, [(960, 900), (1060, 945), (960, 990)], RD, 1, DK, 4)
    txt(c, 'END', 960, 1460, 70, (1, 1, 1), 'Anton', False)
    chest(c, 260 + 420 * u, 1300, 1.5)
    c.restore()
    big(c, 'THE ANSWER', W / 2, 520, 180, AM, DK); capB(c, 'COMES AT THE END', 740)
def p_counter(c, t, t0, t1):
    k = seg(t, t0, t1); gplum(c)
    c.save(); camera(c, 1 + .05 * k, cy=1100)
    for q in range(9):   # marigold bunting
        x0 = q * 135; line(c, [(x0, 300), (x0 + 67, 360), (x0 + 135, 300)], hexc('3A2A55'), 4)
        for z in range(5): c.new_path(); c.arc(x0 + 14 + z * 27, 300 + 60 * math.sin(math.pi * (z + .5) / 5), 13, 0, TAU); fill(c, hexc('F2A33A') if (q + z) % 2 else hexc('E8742C'))
    box(c, 0, 1240, W, 700, hexc('5A3C7A'), 0); box(c, 0, 1240, W, 40, hexc('8D6FB0'), 0)
    box(c, 520, 1040, 460, 200, hexc('E9E2F2'), 18, 1, hexc('3A2A55'), 6)   # glass counter
    vbox(c, 750, 1210, .55, 10, lift=lambda q: (0, -400 * (1 - eo(seg(t, t0 + .15 * q, t0 + .15 * q + .5))), cl(seg(t, t0 + .15 * q, t0 + .15 * q + .2) * 3)))
    draw_character(c, 290, 1560, 2.3, t, AUNT, pose='point', mood='happy', facing=1)
    draw_character(c, 860, 1040, 1.45, t, JEW, pose='idle', mood='calm', facing=-1)
    c.restore()
    capB(c, "JANUARY PEAK", 520); tag(c, 'EXAMPLE', W / 2, 650, 44)
def p_lakh(c, t, t0, t1):
    k = seg(t, t0, t1); blit(c, CREAM)
    c.save(); camera(c, 1 + .04 * k, cy=1200)
    vbox(c, W / 2, 1400, 1.2, 10, lift=lambda q: (0, 0, 1)); c.restore()
    txt(c, 'COINS WORTH', W / 2, 380, 66, DK, 'Inter Display', True)
    big(c, '₹1,00,000', W / 2, 640, 220, AM, DK, p=seg(t, t0 + .05, t0 + .3)); tag(c, 'EXAMPLE', W / 2, 1600, 44)
def p_fade(c, t, t0, t1):
    u = eio(seg(t, t0 + .2, t1 - .3)); blit(c, CREAM)
    gone = [1, 3, 4, 6, 7, 8, 9]   # 7 of 10 leave (65% of the value)
    def lift(q):
        if q not in gone: return (0, 0, 1)
        j = gone.index(q); p = seg(u, j * .1, j * .1 + .4); return (120 * p * (1 if q % 2 else -1), -700 * eo(p), 1 - p)
    c.save(); camera(c, 1.04, cy=1200); vbox(c, W / 2, 1400, 1.2, 10, lift); c.restore()
    v = 100000 + (34660 - 100000) * u
    txt(c, 'SAME COINS, TODAY', W / 2, 380, 66, DK, 'Inter Display', True)
    big(c, '₹' + inr(v), W / 2, 640, 220, RD if u > .5 else AM, RDS if u > .5 else DK); tag(c, 'EXAMPLE', W / 2, 1600, 44)
def p_rates(c, t, t0, t1):
    u = eo(seg(t, t0, t1)); gnavy(c); glow(c, 540, 700, 700, (.7, .85, 1), .2)
    c.save(); camera(c, 1 + .05 * u, cy=1200)
    box(c, 0, 1500, W, 500, hexc('101F42'), 0)
    box(c, 170, 1060, 740, 440, hexc('E7ECF4'), 6, 1, hexc('22324F'), 6); poly(c, [(130, 1070), (540, 860), (950, 1070)], hexc('C9D3E3'), 1, hexc('22324F'), 6)
    for q in range(5): box(c, 225 + q * 140, 1110, 60, 340, hexc('C9D3E3'), 4, 1, hexc('22324F'), 4)
    tag(c, 'BANKS IN AMERICA', 540, 1010, 40, (1, 1, 1), hexc('22324F'))
    arrow_up(c, 900, 1050, 120 + 460 * u, 150, AM)
    c.restore()
    big(c, 'US RATES', W / 2, 420, 170, (1, 1, 1), hexc('101F42')); big(c, 'UP', W / 2, 640, 230, AM, DK, p=seg(t, t0 + .2, t0 + .45))
def p_earns(c, t, t0, t1):
    k = seg(t, t0, t1); gnavy(c)
    c.save(); camera(c, 1 + .05 * k, cy=1200)
    box(c, 0, 1400, W, 600, hexc('101F42'), 0)
    for q in range(6):
        p = seg(t, t0 + .1 + q * .2, t0 + .4 + q * .2)
        if p > 0: coin_side(c, 540 + (q % 2) * 14, 1500 - q * 60 - 500 * (1 - eo(p)), 520, 54)
    dollar(c, 540, 1000, 200)
    c.restore()
    capB(c, 'CASH THERE', 420); big(c, 'EARNS MORE', W / 2, 640, 190, AM, DK)
def p_zero(c, t, t0, t1):
    k = seg(t, t0, t1); gplum(c)
    c.save(); camera(c, 1 + .06 * k, cy=1150)
    for q in range(6): a = q / 6 * TAU; line(c, [(540, 1100), (540 + math.cos(a) * 420, 1100 + math.sin(a) * 420)], (1, 1, 1), 2, .35)
    for r in (140, 260, 380): c.new_path(); c.arc(540, 1100, r, 0, TAU); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(2); c.stroke()
    coin(c, 540, 1100, 200, 1, rot=.05 * math.sin(t * 2))
    sw = .35 * math.sin(t * 3.2); c.save(); c.translate(700, 950); c.rotate(sw); line(c, [(0, 0), (0, 160)], (1, 1, 1), 4); c.restore()
    tx, ty = 700 - 160 * math.sin(sw), 950 + 160 * math.cos(sw); box(c, tx - 90, ty, 180, 100, AM, 14, 1, DK, 5); txt(c, '0%', tx, ty + 75, 66, DK, 'Anton', False)
    c.restore()
    capB(c, 'SILVER', 420); big(c, 'EARNS NOTHING', W / 2, 640, 170, AM, DK)
def p_dollar(c, t, t0, t1):
    u = eo(seg(t, t0, t1 - .2)); gnavy(c)
    c.save(); camera(c, 1 + .04 * u, cy=1100)
    box(c, 0, 1480, W, 500, hexc('101F42'), 0)
    dollar(c, 540, 920, 120 + 140 * u)
    for q, sym in enumerate(['₹', '€', '¥']):
        x = 190 + q * 350; box(c, x - 160, 1200, 320, 300, hexc('E7ECF4'), 12, 1, hexc('22324F'), 5); bar(c, x, 1290, .62)
        h = seg(u, .2 + q * .2, .5 + q * .2); ty = 1420 - 30 * h
        box(c, x - 150, ty - 60, 300, 100, AM if h < .5 else RD, 14, 1, DK, 4); txt(c, sym + (' UP' if h >= .5 else ' PRICE'), x, ty + 10, 52, DK if h < .5 else (1, 1, 1), 'Inter Display', True)
    c.restore()
    capB(c, 'STRONGER DOLLAR', 380)
    if u > .55: big(c, 'PRICIER', W / 2, 600, 210, AM, DK, p=seg(t, t0 + .55 * (t1 - t0), t0 + .55 * (t1 - t0) + .25))
def p_road(c, t, t0, t1):
    k = seg(t, t0, t1); grad(c, [hexc('6A4C86'), hexc('463266'), hexc('2B1F45')])
    c.save(); camera(c, 1 + .04 * k, cy=1200)
    c.new_path(); c.arc(540, 1050, 150, math.pi, TAU); fill(c, hexc('F2C9A0'), .8)
    poly(c, [(-60, 1920), (1140, 1920), (620, 1060), (460, 1060)], hexc('2B1F45')); poly(c, [(0, 1060), (1080, 1060), (1080, 1100), (0, 1100)], hexc('3A2A55'))
    for q in range(6):
        p = ((q / 6) + t * .35) % 1; y = 1080 + 840 * p * p; wd = 8 + 40 * p * p; box(c, 540 - wd / 2, y, wd, 30 + 60 * p * p, hexc('E9E2F2'), 4, .8)
    rx = 540 + 30 * math.sin(t * 1.2); ry = 1560 - 360 * (k % 1) * 0
    coin(c, rx, 1500, 150, 1, rot=-t * 3, mark='999')
    c.restore()
    bell(c, 860, 1250, .9); txt(c, 'subscribe', 860, 1350, 44, (1, 1, 1), 'Inter Display', True)
    capB(c, 'MONEY SERIES', 470)
def p_tube(c, t, t0, t1):
    u = eo(seg(t, t0, t1 - .2)); gplum(c)
    c.save(); camera(c, 1 + .05 * u, cy=1100)
    box(c, 390, 760, 300, 840, hexc('E9E2F2'), 150, .25, (1, 1, 1), 6)
    lvl = 1560 - 680 * u; box(c, 420, lvl, 240, 1580 - lvl, SL2, 110, 1); box(c, 440, lvl + 10, 40, 1560 - lvl - 20, SL1, 18, .8)
    for q in range(9): line(c, [(700, 1560 - q * 80), (740, 1560 - q * 80)], (1, 1, 1), 4, .6)
    c.new_path(); c.arc(540, 1640, 140, 0, TAU); fill(c, SL2); c.new_path(); c.arc(540, 1640, 140, 0, TAU); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    tag(c, 'JANUARY 2026', 540, 1700, 40)
    c.restore()
    capB(c, 'JANUARY ALONE', 380); big(c, '+' + str(int(74 * u)) + '%' if u < .999 else '+74%', W / 2, 600, 230, AM, DK)
def crane(c, t, y_load, snap=0, k=0):
    line(c, [(980, 260), (980, 1800)], hexc('E0B341'), 26); line(c, [(980, 280), (420, 280)], hexc('E0B341'), 26)
    for q in range(8): line(c, [(940 - q * 70, 270), (900 - q * 70, 300)], hexc('8A6A1A'), 5)
    if snap <= 0: line(c, [(470, 290), (470, y_load - 260)], (.1, .1, .1), 6)
    else: line(c, [(470, 290), (470, 290 + 400 * (1 - snap))], (.1, .1, .1), 6)
def p_crane(c, t, t0, t1):
    u = eo(seg(t, t0, t1)); gnavy(c)
    c.save(); camera(c, 1 + .04 * u, cy=1100)
    box(c, 0, 1650, W, 400, hexc('101F42'), 0)
    yl = 1640 - 620 * u; crane(c, t, yl)
    line(c, [(470, yl - 260), (250, yl - 60)], (.1, .1, .1), 5); line(c, [(470, yl - 260), (690, yl - 60)], (.1, .1, .1), 5)
    for q in range(3): bar(c, 470 + (q - 1) * 190, yl - (q == 1) * 130 - 20, .9)
    sw = .25 * math.sin(t * 3); bx, by = 470 + 260 * math.sin(sw), yl - 200 + 60
    tag(c, 'BORROWED', 640, yl - 300, 56, (1, 1, 1), hexc('8E2D45'))
    c.restore()
    capB(c, 'FAST BUYING', 400)
def p_snap(c, t, t0, t1):
    u = seg(t, t0 + .3, t1); gnavy(c)
    c.save(); camera(c, 1.04, cy=1100)
    box(c, 0, 1650, W, 400, hexc('101F42'), 0)
    crane(c, t, 1020, snap=1)
    for q in range(3):
        fy = 1000 + 650 * eo(min(1, u * (1.3 + .2 * q))) * 1; rot = u * (q - 1) * 1.4
        bar(c, 470 + (q - 1) * 220 + u * (q - 1) * 90, min(1560, fy), .9, rot=rot)
    if u > .6:
        for q in range(10): a = q / 10 * math.pi; line(c, [(480 + math.cos(a) * 300, 1640 - math.sin(a) * 60), (480 + math.cos(a) * 420, 1640 - math.sin(a) * 140)], SL2, 5, .5)
    c.restore()
    big(c, 'FORCED', W / 2, 430, 190, RD, RDS, p=seg(t, t0 + .2, t0 + .45)); capB(c, 'TO SELL, FAST', 600)
def p_open(c, t, t0, t1):
    u = eo(seg(t, t0, t1)); gplum(c)
    c.save(); camera(c, 1 + .05 * u, cy=1200)
    box(c, 0, 1450, W, 500, hexc('2B1F45'), 0)
    chest(c, 540, 1500, 2.1, lid=u, glowa=u)
    c.restore()
    big(c, 'THE ANSWER', W / 2, 520, 200, AM, DK)
def p_band(c, t, t0, t1):
    u = seg(t, t0, t1); gplum(c)
    c.save(); camera(c, 1.03, cy=1150)
    box(c, 0, 1400, W, 700, hexc('3A2A55'), 0); line(c, [(0, 1400), (W, 1400)], hexc('8D6FB0'), 6)
    line(c, [(60, 1320), (1020, 1320)], (1, 1, 1), 5, .6, dash=[20, 18]); txt(c, 'steady pace', 300, 1480, 56, (1, 1, 1), 'Inter Display', True, a=.75)
    p = eo(seg(u, 0, .6)); back = eb(seg(u, .72, 1)); x = 380 + 400 * p - 260 * back * (p > 0)
    post = 90; line(c, [(post, 1400), (post, 1000)], hexc('C9A46A'), 24)
    line(c, [(post, 1080), (x - 230, 1120)], hexc('E8742C'), 14 - 7 * p * (1 - back))
    bar(c, x, 1150, 1.3, rot=-.08 * p * (1 - back))
    c.restore()
    capB(c, 'THE JANUARY PRICE', 400); big(c, 'RAN FAR AHEAD', W / 2, 600, 170, AM, DK)
def p_mount(c, t, t0, t1):
    u = eo(seg(t, t0, t1)); gnavy(c); stars(c, t, 30, .4)
    c.save(); camera(c, 1 + .05 * u, cy=1100)
    poly(c, [(-80, 1920), (540, 760), (1160, 1920)], hexc('2C4D7E'), 1, hexc('101F42'), 6); poly(c, [(440, 948), (540, 760), (640, 948), (590, 910), (540, 960), (490, 910)], (1, 1, 1))
    pts = [(160, 1820), (760, 1600), (300, 1380), (680, 1170), (540, 800)]
    line(c, pts, (1, 1, 1), 6, .7, dash=[18, 16])
    line(c, [(540, 790), (540, 650)], (1, 1, 1), 6); poly(c, [(540, 650), (660, 685), (540, 720)], AM, 1, DK, 4)
    s = u * .25; i = min(3, int(s * 4)); f = s * 4 - i; px = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; py = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
    coin(c, px, py - 80, 85, 1, rot=-t * 2)
    c.restore()
    tag(c, 'TOP: ₹4,20,048', 540, 560, 52)
    capB(c, 'THE CLIMB BACK', 380)
def p_triple(c, t, t0, t1):
    k = seg(t, t0, t1); blit(c, CREAM)
    c.save(); camera(c, 1 + .04 * k, cy=1300)
    hs = [6, 12, 17]
    for j, n in enumerate(hs):
        x = 250 + j * 290; p = seg(t, t0 + .1 + j * .45, t0 + .7 + j * .45)
        for q in range(int(n * p + .999)):
            coin_side(c, x + (q % 2) * 6, 1560 - q * 40, 210, 34)
        txt(c, ['TODAY', 'x2', 'x2.9'][j], x, 1630, 52, DK, 'Inter Display', True, a=cl(p * 3))
    c.restore()
    txt(c, 'TO GET BACK', W / 2, 380, 66, DK, 'Inter Display', True)
    big(c, '+189%', W / 2, 620, 240, AM, DK, p=seg(t, t0 + 1.1, t0 + 1.4)); txt(c, 'ALMOST TRIPLE', W / 2, 820, 60, DK, 'Inter Display', True, a=cl(seg(t, t0 + 1.4, t0 + 1.7) * 2))
def p_home(c, t, t0, t1):
    u = eo(seg(t, t0, t0 + 1.2)); grad(c, [hexc('6A4C86'), hexc('463266')])
    c.save(); camera(c, 1 + .05 * seg(t, t0, t1), cy=1200)
    box(c, 140, 700, 800, 1050, hexc('9B6B43'), 18, 1, hexc('4A2E14'), 8); box(c, 180, 740, 720, 420, hexc('B07E52'), 10, 1, hexc('4A2E14'), 5)
    dy = 260 * u
    box(c, 180, 1220, 720, 240, hexc('7A4F2C'), 10, 1, hexc('4A2E14'), 5)
    box(c, 160, 1200 + dy, 760, 260, hexc('B07E52'), 10, 1, hexc('4A2E14'), 6); box(c, 490, 1310 + dy, 100, 30, hexc('D9A441'), 12, 1, hexc('4A2E14'), 4)
    c.save(); c.rectangle(160, 1180, 760, 30 + dy); c.clip()
    for q in range(5): coin(c, 260 + q * 120, 1190 + dy - 10, 46)
    c.new_path(); c.arc(820, 1190 + dy - 10, 60, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*SL2); c.set_line_width(14); c.stroke()
    c.restore()
    c.restore()
    capB(c, 'ANY SILVER', 330); big(c, 'AT HOME?', W / 2, 520, 200, AM, DK)

def draw(c, t):
    if t < wl(0, .45): return p_hook(c, t, seg(t, 0, wl(0, .45)))
    if t < wl(0, .8): return p_fall(c, t, wl(0, .45), wl(0, .8))
    if t < S[1] - .05: return p_wrong(c, t, seg(t, wl(0, .8), S[1]))
    if t < S[2] - .05: return p_chest(c, t, S[1] - .05, S[2] - .05)
    if t < wl(2, .62): return p_counter(c, t, S[2] - .05, wl(2, .62))
    if t < S[3] - .05: return p_lakh(c, t, wl(2, .62), S[3] - .05)
    if t < S[4] - .05: return p_fade(c, t, S[3] - .05, S[4] - .05)
    if t < wl(4, .38): return p_rates(c, t, S[4] - .05, wl(4, .38))
    if t < wl(4, .7): return p_earns(c, t, wl(4, .38), wl(4, .7))
    if t < S[5] - .05: return p_zero(c, t, wl(4, .7), S[5] - .05)
    if t < S[6] - .05: return p_dollar(c, t, S[5] - .05, S[6] - .05)
    if t < S[7] - .05: return p_road(c, t, S[6] - .05, S[7] - .05)
    if t < wl(7, .45): return p_tube(c, t, S[7] - .05, wl(7, .45))
    if t < S[8] - .05: return p_crane(c, t, wl(7, .45), S[8] - .05)
    if t < S[9] - .05: return p_snap(c, t, S[8] - .05, S[9] - .05)
    if t < wl(9, .42): return p_open(c, t, S[9] - .05, wl(9, .42))
    if t < S[10] - .05: return p_band(c, t, wl(9, .42), S[10] - .05)
    if t < wl(10, .4): return p_mount(c, t, S[10] - .05, wl(10, .4))
    if t < S[11] - .05: return p_triple(c, t, wl(10, .4), S[11] - .05)
    return p_home(c, t, S[11] - .05, END)

CUTS = lambda: [0, wl(0, .45), wl(0, .8), S[1] - .05, S[2] - .05, wl(2, .62), S[3] - .05, S[4] - .05, wl(4, .38), wl(4, .7), S[5] - .05, S[6] - .05, S[7] - .05, wl(7, .45), S[8] - .05, S[9] - .05, wl(9, .42), S[10] - .05, wl(10, .4), S[11] - .05, END]

def thumb(out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    gplum(c); stars(c, 1); glow(c, 540, 1150, 800, (.85, .9, 1), .3)
    box(c, 0, 0, W, 330, hexc('2B1F45'), 0); big(c, 'SILVER CRASHED', W / 2, 200, fit(c, 'SILVER CRASHED', 150), (1, 1, 1), hexc('101020'))
    bar(c, 470, 1150, 2.0, rot=-.35, crack=1)
    for q in range(4): line(c, [(780 + q * 40, 700 + q * 60), (900 + q * 40, 520 + q * 60)], (1, 1, 1), 6, .4)
    big(c, '-65%', W / 2, 1600, 300, RD, RDS)
    tag(c, 'WHAT WENT WRONG?', W / 2, 520, 64, DK, AM)
    s.write_to_png(out)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'sheet':
        cs = CUTS(); ts = [.05]
        for a, b in zip(cs[:-1], cs[1:]): ts += [a + .08, (a + b) / 2, b - .1]
        sheet(draw, ts, sys.argv[2], n=6)
    elif m == 'video': render(draw, END, sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else None)
    elif m == 'thumb': thumb(sys.argv[2])
