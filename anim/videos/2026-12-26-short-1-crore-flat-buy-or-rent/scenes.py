"""S12 - Rs 1 Crore Flat: Buy It, or Rent It and Invest the Rest? Full Frame look v6.0, palette clay+sky+cream.
python3 scenes.py sheet OUT.png [timing.json] | video OUT.mp4 timing.json audio.wav | thumb OUT.png"""
import sys, os, json, math
sys.path.insert(0, os.path.expanduser('~/work/skill'))
from engine.fullframe import *
from engine.looks import draw_character, cast

TLF = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timing.json')
if os.path.exists(TLF): TL = json.load(open(TLF)); LN = TL['lines']; END = TL['total']
else:
    d = [4.2, 1.6, 2.6, 2.7, 3.6, 3.4, 3.7, 4.6, 5.8, 2.8, 4.6, 4.4, 3.8, 2.3]; LN = []; t = .1
    for x in d: LN.append([t, t + x]); t += x + .35
    END = t + .8
S = [l[0] for l in LN]
def wl(i, f): a, b = LN[i]; return a + f * (b - a)
def nxt(i): return S[i + 1] - .06 if i + 1 < len(S) else END

CLAY = [hexc(v) for v in PALETTES['clay']]; SKY = [hexc(v) for v in PALETTES['sky']]
def gclay(c): grad(c, CLAY)
def gsky(c): grad(c, SKY)
TITLE = 'Rs 1 Crore Flat: Buy It, or Rent It and Invest the Rest?'
MOM, DAD, FR, SIS = cast(TITLE, 0), cast(TITLE, 1), cast(TITLE, 2), cast(TITLE, 3)
BRICK, CREAMW, TERR = hexc('E7C9A9'), hexc('F6E7CF'), hexc('B65E45')
LEAF, LEAF2, POT = hexc('5FA05A'), hexc('3C7A43'), hexc('C46A44')
RD, RDS = (1, .42, .34), (.25, .04, .05)

def tag(c, s, x, y, size=46, col=(1, 1, 1), fillc=DK, a=1):
    font(c, 'Inter Display', size, True); q = tw(c, s) + 44
    box(c, x - q / 2, y - size * 1.05, q, size * 1.5, fillc, 18, a); txt(c, s, x, y, size, col, 'Inter Display', True, a=a)
def note(c, x, y, s, rot, a=1):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    box(c, -120, -55, 240, 110, G2, 8, a, (.2, .42, .26), 5); box(c, -104, -40, 208, 80, G1, 6, a)
    c.new_path(); c.arc(0, 0, 28, 0, TAU); fill(c, G2, a); txt(c, '₹', 0, 15, 42, (1, 1, 1), 'Inter Display', True, a=a); c.restore()
def block(c, x, base, s, lit=None, t=0):
    """low apartment block, 4 floors x 3 balconies, base centre at x"""
    c.save(); c.translate(x, base); c.scale(s, s)
    box(c, -300, -760, 600, 760, CREAMW, 6, 1, hexc('8A5A44'), 6); box(c, -320, -790, 640, 42, TERR, 6)
    for fl in range(4):
        for b in range(3):
            bx, by = -250 + b * 180, -720 + fl * 180
            on = lit is not None and (fl, b) == lit
            box(c, bx, by, 140, 110, hexc('FFD87A') if on or (fl + b) % 3 == 0 else hexc('9FC6D3'), 4, 1, hexc('8A5A44'), 4)
            box(c, bx - 10, by + 96, 160, 46, hexc('D79A6E'), 4, 1, hexc('8A5A44'), 4)
            for q in range(5): line(c, [(bx + 6 + q * 32, by + 100), (bx + 6 + q * 32, by + 138)], hexc('8A5A44'), 3)
    box(c, -60, -110, 120, 110, hexc('6B3F2E'), 6); c.restore()
def pot(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-150, -170), (150, -170), (110, 60), (-110, 60)], POT, 1, hexc('7E3B25'), 6); box(c, -170, -200, 340, 50, hexc('D9805A'), 10, 1, hexc('7E3B25'), 6); c.restore()
def leafnote(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(0, 0); c.curve_to(40, -40, 120, -40, 160, 0); c.curve_to(120, 40, 40, 40, 0, 0); c.set_source_rgb(*G1); c.fill_preserve(); c.set_source_rgb(*G2); c.set_line_width(5); c.stroke()
    line(c, [(10, 0), (150, 0)], G2, 3); txt(c, '₹', 80, 12, 30, G2, 'Inter Display', True); c.restore()
def plant(c, x, y, g, t, s=1):
    """money plant on a pot at (x,y) pot rim, g = growth 0..1"""
    n = int(3 + g * 26); h = 120 + g * 900
    for k in range(3):
        sw = .06 * math.sin(t * 1.6 + k)
        c.save(); c.translate(x + (k - 1) * 40 * s, y); c.rotate((k - 1) * .25 + sw)
        line(c, [(0, 0), (10 * math.sin(k), -h * .5 * s), (0, -h * s)], LEAF2, 12 * s); c.restore()
    for q in range(n):
        u = q / max(1, n - 1); k = q % 3; ang = (k - 1) * .25 + .06 * math.sin(t * 1.6 + k)
        px = x + (k - 1) * 40 * s + math.sin(ang) * -h * u * s; py = y - math.cos(ang) * h * u * s
        leafnote(c, px, py, (.75 + .35 * g) * s, (-.6 if q % 2 else -2.5) + .15 * math.sin(t * 2 + q))
def balloon(c, x, y, col, col2, load, t, label):
    sw = 6 * math.sin(t * 1.3 + x)
    c.save(); c.translate(x + sw, y)
    c.new_path(); c.move_to(0, 120); c.curve_to(-190, -20, -190, -330, 0, -330); c.curve_to(190, -330, 190, -20, 0, 120); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*[v * .6 for v in col]); c.set_line_width(6); c.stroke()
    for q in (-1, 1): c.new_path(); c.move_to(0, 120); c.curve_to(q * 95, -20, q * 95, -300, 0, -330); c.set_source_rgb(*col2); c.set_line_width(14); c.stroke()
    for q in (-1, 1): line(c, [(q * 40, 130), (q * 60, 230)], hexc('5A3A22'), 4)
    box(c, -75, 225, 150, 95, hexc('A8743E'), 10, 1, hexc('5A3A22'), 5)
    if load == 'plant':
        for q in range(6): leafnote(c, -20 + (q % 3 - 1) * 30, 220 - q * 14, .55, -2.6 + q * .7)
    else:
        box(c, -45, 150, 90, 78, CREAMW, 4, 1, hexc('8A5A44'), 4); poly(c, [(-58, 155), (0, 108), (58, 155)], TERR, 1, hexc('8A5A44'), 4); box(c, -14, 192, 28, 36, hexc('6B3F2E'), 2)
    c.restore(); tag(c, label, x + sw, y + 390, 44)
def bell(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.new_path(); c.arc(0, -30, 34, math.pi, TAU); c.line_to(44, 34); c.line_to(-44, 34); c.close_path(); fill(c, (1, 1, 1)); c.new_path(); c.arc(0, 42, 13, 0, TAU); fill(c, (1, 1, 1)); c.restore()
def calc(c, x, y, val, pressed, t):
    box(c, x - 230, y - 330, 460, 640, hexc('2E3A3A'), 36, 1, hexc('1A2222'), 8); box(c, x - 190, y - 290, 380, 130, hexc('C8D9B8'), 14)
    s = '₹' + inr(val); txt(c, s, x + 170, y - 195, fit(c, s, 86, 'Anton', 340), DK, 'Anton', False, al=1)
    keys = '789456123C0='
    for i, k in enumerate(keys):
        kx, ky = x - 150 + (i % 3) * 150, y - 90 + (i // 3) * 100; on = i == pressed
        box(c, kx - 58, ky - 40 + (6 if on else 0), 116, 80, hexc('FFC24A') if on else hexc('E8E2D2'), 16, 1, hexc('1A2222'), 4)
        txt(c, k, kx, ky + 18 + (6 if on else 0), 46, DK, 'Inter Display', True)

def F(c, t):
    # P1 hook: block with swinging price tag
    if t < wl(0, .5):
        k = t; gsky(c); glow(c, W / 2, 700, 900); c.save(); camera(c, 1 + .03 * k, cy=1000)
        c.rectangle(-60, 1260, W + 120, 800); fill(c, hexc('9DBF8E')); block(c, W / 2, 1300, 1.45)
        c.save(); c.translate(W / 2 + 250, 330); c.rotate(.22 * math.sin(k * 3.2)); line(c, [(0, 0), (0, 150)], hexc('5A3A22'), 7)
        box(c, -190, 150, 380, 170, AM, 22, 1, DK, 7); c.new_path(); c.arc(0, 180, 12, 0, TAU); fill(c, DK); txt(c, '₹1 CRORE', 0, 285, 78, DK, 'Anton', False); c.restore(); c.restore()
        scrim(c, 1150, 1900, .7); big(c, 'BUY OR RENT?', W / 2, 1450, fit(c, 'BUY OR RENT?', 200), AM, DK, p=1); return
    # P2 coin flip
    if t < S[1] - .06:
        k = t - wl(0, .5); gclay(c); glow(c, W / 2, 760, 800, (1, .85, .6), .4)
        ang = k * 9; sx = math.cos(ang); face = 'BUY' if sx > 0 else 'RENT'; yy = 760 - 260 * math.sin(min(1, k / 1.4) * math.pi)
        c.save(); c.translate(W / 2, yy); c.scale(max(.05, abs(sx)), 1); c.new_path(); c.arc(0, 0, 340, 0, TAU); fill(c, hexc('E9B44C')); c.new_path(); c.arc(0, 0, 295, 0, TAU); c.set_source_rgb(*hexc('B9832A')); c.set_line_width(10); c.stroke()
        txt(c, face, 0, 55, 170, hexc('7A4E12'), 'Anton', False); c.restore()
        c.save(); c.scale(1, .25); c.new_path(); c.arc(W / 2, 1180 * 4, 200 * (1 - .4 * (760 - yy) / 260), 0, TAU); fill(c, (0, 0, 0), .25); c.restore()
        capB(c, 'Which one leaves you', 1300, 1, 70); big(c, 'RICHER?', W / 2, 1480, 240, AM, DK, p=seg(t, wl(0, .85), wl(0, .85) + .2)); return
    # P3 promise: shaking gift box
    if t < S[2] - .06:
        k = t - S[1]; gclay(c); glow(c, W / 2, 700, 850, (1, .8, .5), .45); c.save(); c.translate(W / 2, 960); c.scale(1.4, 1.4); c.rotate(.05 * math.sin(k * 18) * math.exp(-k * .8))
        box(c, -280, -260, 560, 400, hexc('2F8F6B'), 16, 1, hexc('0B3329'), 7); box(c, -40, -260, 80, 400, AM, 0)
        lid = -30 * abs(math.sin(k * 6)) * math.exp(-k)
        box(c, -310, -330 + lid, 620, 90, hexc('3FA27E'), 16, 1, hexc('0B3329'), 7); box(c, -40, -330 + lid, 80, 90, AM, 0)
        for q in (-1, 1): c.save(); c.translate(0, -330 + lid); c.scale(q, 1); c.new_path(); c.move_to(0, 0); c.curve_to(60, -110, 170, -60, 0, 0); c.set_source_rgb(*AM); c.fill(); c.restore()
        c.save(); c.translate(230, -150); c.rotate(.3 + .2 * math.sin(k * 4)); box(c, -60, 0, 120, 140, PAP, 12, 1, DK, 5); txt(c, '?', 0, 115, 110, RED, 'Anton', False); c.restore(); c.restore()
        capB(c, 'I’ll tell you', 1300, 1, 72); big(c, 'AT THE END', W / 2, 1470, 220, AM, DK, p=seg(t, wl(1, .55), wl(1, .55) + .2)); return
    # P4 parents on sofa
    if t < wl(2, .5):
        k = t - S[2]; gclay(c); c.save(); camera(c, 1.04 + .04 * k, cy=1200)
        box(c, 140, 300, 340, 420, hexc('9FC6D3'), 10, 1, hexc('5C2F30'), 18); line(c, [(310, 300), (310, 720)], hexc('5C2F30'), 12); line(c, [(140, 510), (480, 510)], hexc('5C2F30'), 12)
        box(c, 640, 360, 280, 200, hexc('F1E8CF'), 6, 1, hexc('5C2F30'), 12); txt(c, 'HOME', 780, 485, 60, TERR, 'Anton', False)
        c.rectangle(-60, 1500, W + 120, 600); fill(c, hexc('4A2526'))
        box(c, 120, 1180, 840, 220, hexc('7D8F5A'), 40); box(c, 90, 1120, 140, 330, hexc('6C7D4C'), 40); box(c, 850, 1120, 140, 330, hexc('6C7D4C'), 40)
        draw_character(c, 330, 1500, 3.0, t, DAD, 'sit', 'worried', 1); draw_character(c, 790, 1500, 2.9, t + 1, MOM, 'idle', 'calm', -1); c.restore()
        scrim(c, 1150, 1800, .75); capB(c, 'Your parents say', 1560, 1, 84); return
    # P5 rent notes fly out of a window
    if t < S[3] - .06:
        k = t - wl(2, .5); gsky(c); glow(c, W / 2, 500, 900)
        for q in range(10):
            u = k * .9 - q * .12
            if 0 < u < 1.4: note(c, 540 + 520 * u * (1 if q % 2 else .6) + math.sin(q) * 60, 880 - 640 * u + 60 * math.sin(u * 9 + q), .9 - .45 * min(1, u), math.sin(q + u * 6) * .6)
        c.save(); camera(c, 1.3, cx=330, cy=900); box(c, 60, 560, 520, 700, hexc('5C2F30'), 10); box(c, 100, 600, 440, 620, hexc('BFDDDA'), 4); c.save(); c.translate(100, 600); c.scale(.55 + .45 * math.cos(min(1, k * 2)), 1); box(c, 0, 0, 220, 620, hexc('8A5A44'), 4, .85); c.restore()
        box(c, 30, 1250, 580, 50, hexc('5C2F30'), 8); c.restore(); scrim(c, 1150, 1850, .6)
        capB(c, 'rent is', 1340, 1, 72); big(c, 'MONEY WASTED', W / 2, 1490, fit(c, 'MONEY WASTED', 175), RD, RDS, p=seg(t, wl(2, .7), wl(2, .7) + .2), rot=-.03); return
    # P6 friend at a cafe
    if t < wl(3, .4):
        k = t - S[3]; gclay(c); c.save(); camera(c, 1.03 + .04 * k, cy=1200)
        for q in range(3): box(c, 120 + q * 300, 330, 220, 260, hexc('F1E8CF'), 8, .25)
        c.rectangle(-60, 1480, W + 120, 600); fill(c, hexc('4A2526'))
        draw_character(c, 400, 1480, 3.1, t, FR, 'phone', 'happy', 1)
        box(c, 560, 1100, 380, 40, hexc('8A5A44'), 10); box(c, 730, 1140, 40, 340, hexc('6B3F2E'), 4)
        box(c, 700, 1030, 90, 80, hexc('F6E7CF'), 10, 1, hexc('5A3A22'), 5)
        for q in range(3): line(c, [(720 + q * 25, 1010 - (k * 60 + q * 20) % 80), (728 + q * 25, 960 - (k * 60 + q * 20) % 80)], (1, 1, 1), 5, .6)
        c.restore(); scrim(c, 1150, 1800, .7); capB(c, 'Your friend says', 1560, 1, 84); return
    # P7 mousetrap with a house as bait
    if t < S[4] - .06:
        k = t - wl(3, .4); gsky(c); glow(c, W / 2, 900, 800, (1, .9, .8), .4); snap = wl(3, .85)
        tr = 14 * math.sin(k * 60) * seg(t, snap, snap + .03) * (1 - seg(t, snap + .05, snap + .35)); c.save(); c.translate(tr, 0); camera(c, 1.3 + .03 * k, cy=1080)
        poly(c, [(130, 1150), (950, 1150), (1010, 1250), (70, 1250)], hexc('D2A06A'), 1, hexc('7A5230'), 7); box(c, 70, 1250, 940, 50, hexc('A97A48'), 4)
        c.save(); c.translate(W / 2, 1150); c.scale(1, .7); house(c, 0, 0, .7, CREAMW, TERR, hexc('2F8F6B')); c.restore()
        a = -2.6 * (1 - eo(seg(t, snap - .15, snap)))
        c.save(); c.translate(W / 2 - 330, 1150); c.rotate(a); c.rectangle(0, -14, 660, 28); fill(c, hexc('AEB9C6')); c.rectangle(0, -14, 660, 10); fill(c, (1, 1, 1), .5); c.restore()
        c.new_path(); c.arc(W / 2 - 330, 1150, 40, 0, TAU); c.set_source_rgb(*hexc('7F8C99')); c.set_line_width(14); c.stroke(); c.restore()
        scrim(c, 1250, 1850, .6); capB(c, 'a home loan is', 1420, 1, 72); big(c, 'A TRAP', W / 2, 1580, 230, RD, RDS, p=seg(t, snap, snap + .2), rot=.03); return
    # P8 bank counter stamp
    if t < S[5] - .06:
        k = t - S[4]; gclay(c); c.save(); camera(c, 1 + .03 * k, cy=900)
        box(c, 80, 240, 920, 120, hexc('F1E8CF'), 10); txt(c, 'HOME LOANS', W / 2, 330, 80, TERR, 'Anton', False)
        box(c, 80, 360, 920, 560, hexc('BFDDDA'), 0, .35); [line(c, [(80 + q * 92, 360), (80 + q * 92, 920)], hexc('5C2F30'), 6) for q in range(11)]
        box(c, 40, 900, 1000, 90, hexc('8A5A44'), 10)
        py = 990 - 380 * eo(seg(k, .1, .6)); box(c, 250, py - 20, 580, 560, PAP, 10, 1, hexc('9A8A6A'), 4)
        for q in range(6): line(c, [(300, py + 60 + q * 60), (780 - (q % 3) * 90, py + 60 + q * 60)], hexc('B8AE96'), 8)
        sd = wl(4, .62); hit = eo(seg(t, sd - .25, sd)); sy = 300 + 330 * hit
        if t > sd: c.save(); c.translate(W / 2 + 60, py + 340); c.rotate(-.12); box(c, -230, -70, 460, 140, (1, 1, 1), 10, 0); c.rectangle(-230, -70, 460, 140); c.set_source_rgba(*RED, .9); c.set_line_width(10); c.stroke(); txt(c, 'MAX 75%', 0, 35, 96, RED, 'Anton', False); c.restore()
        if t < sd + .5: c.save(); c.translate(W / 2 + 60, sy - 60 * (1 - hit)); box(c, -40, -300, 80, 220, hexc('6B3F2E'), 20); box(c, -140, -90, 280, 90, hexc('3B2A22'), 10); c.restore()
        c.restore(); scrim(c, 1200, 1900, .7)
        capB(c, 'the bank lends at most', 1330, seg(k, .55, .7), 70); big(c, '₹75 LAKH', W / 2, 1500, 230, AM, DK, p=seg(t, wl(4, .8), wl(4, .8) + .2)); tag(c, 'RBI cap: loans above ₹75 lakh', W / 2, 1720, 44, (1, 1, 1), TERR, a=seg(t, sd, sd + .3)); return
    # P9 calculator EMI
    if t < S[6] - .06:
        k = t - S[5]; blit(c, CREAM); e0, e1 = wl(5, .35), wl(5, .8); v = 65087 * eo(seg(t, e0, e1)); pr = int(k * 5) % 12 if t < e1 else -1
        txt(c, 'EMI, EVERY MONTH', W / 2, 390, 62, DK, 'Inter Display', True); c.save(); camera(c, 1.3, cx=W / 2 - 150, cy=860); calc(c, W / 2 - 150, 860, round(v), pr, t); c.restore()
        stack(c, W / 2 + 330, 1240, 8, 230, 56, seg(t, e0, e1 + .3))
        big(c, '₹65,087', W / 2, 1390, 200, AM, DK, p=seg(t, e1, e1 + .25)); tag(c, 'example: ₹75 lakh, 8.5%, 20 years', W / 2, 1580, 42); return
    # P10 rent stack beside EMI stack
    if t < S[7] - .06:
        k = t - S[6]; blit(c, CREAM); r0 = wl(6, .6); g0 = wl(6, .95)
        txt(c, 'EVERY MONTH', W / 2, 390, 62, DK, 'Inter Display', True)
        stack(c, 330, 1150, 8, 300, 62, 1); stack(c, 760, 1150, 3, 300, 62, seg(t, r0 - .3, r0 + .4))
        txt(c, 'BUY', 330, 1240, 56, DK, 'Inter Display', True); txt(c, 'RENT', 760, 1240, 56, DK, 'Inter Display', True)
        if t > g0: q = seg(t, g0, g0 + .3); line(c, [(620, 640), (900, 640)], RED, 6, q, dash=[16, 12]); txt(c, '₹40,087 gap', 760, 760, 54, RED, 'Inter Display', True, a=q)
        tag(c, '₹65,087', 330, 560, 50); big(c, '₹25,000', W / 2, 1450, 210, AM, DK, p=seg(t, r0, r0 + .25)); tag(c, 'example rent, rising 5% a year', W / 2, 1640, 42); return
    # P11 subscribe: balcony, days passing
    if t < S[8] - .06:
        k = t - S[7]; d = S[8] - S[7]; ty = wl(7, .62); sp = 1 + 9 * seg(t, ty, END)
        ph = (k * (.7 if t < ty else 2.4)) % 1; night = .5 + .5 * math.cos(ph * TAU)
        grad(c, [tuple(a * (1 - .55 * (1 - night)) for a in SKY[0]), tuple(a * (1 - .5 * (1 - night)) for a in SKY[1]), SKY[2]])
        sx = W / 2 + 420 * math.cos(ph * TAU + math.pi); sy = 640 - 330 * math.sin(ph * TAU)
        c.new_path(); c.arc(sx, sy, 70, 0, TAU); fill(c, (1, .85, .4) if night > .5 else (.95, .95, 1))
        box(c, 0, 900, W, 1020, hexc('9A5547'), 0); box(c, 0, 880, W, 40, TERR, 0); box(c, 60, 1180, 960, 40, CREAMW, 6)
        for q in range(13): line(c, [(80 + q * 76, 1220), (80 + q * 76, 1440)], CREAMW, 10)
        box(c, 60, 1430, 960, 30, CREAMW, 6)
        pot(c, 720, 1170, .85); plant(c, 720, 1000, .08 + .12 * seg(t, ty, ty + 2), t, .85)
        if t < ty - .05: bell(c, W / 2 - 200, 1640, .9 * eb(seg(k, .05, .35)), .3 * math.sin(k * 10) * (1 - seg(k, 1.4, 2))); capB(c, 'subscribe', 1665, 1, 60)
        scrim(c, 1450, 1900, .5)
        if t >= ty - .05: big(c, '20 YEARS', W / 2, 1600, 230, AM, DK, p=seg(t, ty - .05, ty + .2))
        else: capB(c, 'follow this money series', 1540, 1, 66)
        return
    # P12-14 the renter's money plant
    if t < wl(8, .33):
        k = t - S[8]; gclay(c); glow(c, W / 2, 800, 850, (1, .85, .6), .4); c.save(); camera(c, 1 + .03 * k, cy=1100)
        for q in range(12):
            u = (k - q * .12) / .5
            if 0 < u < 1: note(c, W / 2 + math.sin(q * 2.3) * 120, 200 + u * u * 760, .8, math.sin(q + u * 4) * .5)
        lv = eo(seg(k, .2, 1.8)); pot(c, W / 2, 1150, 1.5)
        for q in range(int(lv * 7)): bundle(c, W / 2 - 150 + (q % 3) * 130, 870 - (q // 3) * 50, 130, 44, G1, G2, PAP)
        c.restore(); scrim(c, 1250, 1900, .6)
        capB(c, 'down payment + fees', 1350, 1, 70); big(c, '₹31.3 LAKH', W / 2, 1520, fit(c, '₹31.3 LAKH', 220), AM, DK, p=seg(t, wl(8, .1), wl(8, .1) + .2)); tag(c, '₹25 lakh + ₹6.3 lakh stamp duty (Mumbai)', W / 2, 1720, 40, a=seg(k, .4, .7)); return
    if t < wl(8, .8):
        k = t - wl(8, .33); gclay(c); glow(c, W / 2, 800, 850, (1, .85, .6), .4)
        pot(c, W / 2 + 120, 1250, 1.3); plant(c, W / 2 + 120, 990, .1 + .15 * seg(k, 0, 2.5), t, 1)
        c.save(); c.translate(330, 560); c.rotate(.35 + .05 * math.sin(k * 3)); box(c, -170, -110, 300, 220, hexc('6FA0B5'), 30, 1, hexc('2F5566'), 7)
        c.new_path(); c.arc(-170, 0, 90, math.pi / 2, 3 * math.pi / 2); c.set_source_rgb(*hexc('2F5566')); c.set_line_width(20); c.stroke(); poly(c, [(120, -30), (330, -110), (340, -70), (130, 30)], hexc('6FA0B5'), 1, hexc('2F5566'), 7); c.restore()
        for q in range(8):
            u = ((k * 1.6 - q * .25) % 2) / 1.0
            if 0 < u < 1: note(c, 620 + 40 * u + math.sin(q) * 20, 470 + 520 * u * u, .5, .3 + u)
        scrim(c, 1300, 1900, .6); capB(c, 'plus the monthly gap', 1400, 1, 70)
        big(c, '₹40,087', W / 2, 1570, 210, AM, DK, p=seg(t, wl(8, .4), wl(8, .4) + .2)); tag(c, 'at first, smaller every year', W / 2, 1760, 42); return
    if t < S[9] - .06:
        k = t - wl(8, .8); gclay(c); glow(c, W / 2, 700, 900, (1, .9, .6), .45)
        pot(c, W / 2, 1250, 1.3); plant(c, W / 2, 990, .25 + .35 * eo(seg(k, 0, 1.5)), t, 1)
        scrim(c, 1300, 1900, .6); capB(c, 'growing at', 1400, 1, 70); big(c, '7% A YEAR', W / 2, 1570, 210, AM, DK, p=seg(k, 0, .2)); tag(c, 'an example, not a promise', W / 2, 1760, 42); return
    # P15 giant plant, 2.6 crore
    if t < S[10] - .06:
        k = t - S[9]; blit(c, CREAM); c.save(); camera(c, 1.1 - .1 * eo(k / 2), cy=1000)
        pot(c, W / 2, 1300, 1.5); plant(c, W / 2, 1000, .6 + .4 * eo(seg(k, 0, 1.6)), t, 1); c.restore()
        txt(c, 'RENTER, AFTER 20 YEARS', W / 2, 330, 58, DK, 'Inter Display', True)
        big(c, '₹2.6 CRORE', W / 2, 1450, fit(c, '₹2.6 CRORE', 220), AM, DK, p=seg(t, wl(9, .55), wl(9, .55) + .25)); tag(c, 'example, before tax', W / 2, 1650, 44); return
    # P16-19 balloon race (the one chart scene)
    if t < S[12] - .06:
        if t < S[11] - .06: tgt, t0, v0, pct, ver, tv = 1.81, wl(10, .45), 1.0, '3% A YEAR', 'RENTER AHEAD', wl(10, .75)
        elif t < wl(11, .5): tgt, t0, v0, pct, ver, tv = 2.65, S[11], 1.81, '5% A YEAR', 'ALMOST A TIE', wl(11, .3)
        else: tgt, t0, v0, pct, ver, tv = 3.87, wl(11, .5), 2.65, '7% A YEAR', 'OWNER WINS', wl(11, .8)
        if t < wl(10, .3): tgt, v0 = 1.0, 1.0
        mix = seg(t, S[11], S[12])
        grad(c, [tuple(a * (1 - mix) + b * mix for a, b in zip(SKY[0], CLAY[0])), tuple(a * (1 - mix) + b * mix for a, b in zip(SKY[1], hexc('E9B48F'))), SKY[2]])
        BASE, PX = 1180, 230; v = v0 + (tgt - v0) * eio(seg(t, t0 + .1, t0 + 1.0)); vr = 2.63 * eio(seg(t, S[10], S[10] + .8)) if t < S[10] + .8 else 2.63
        for q in range(1, 5): yy = BASE - q * PX + 330; line(c, [(60, yy), (1020, yy)], (1, 1, 1), 3, .5, dash=[14, 12]); txt(c, f'₹{q} cr', 70, yy - 12, 40, (1, 1, 1), 'Inter Display', True, al=0, a=.8)
        c.rectangle(0, 1560, W, 400); fill(c, hexc('7D9A6A'))
        ry = BASE - (vr - 1) * PX * 1.0 - PX + 330 - 230; oy = BASE - (v - 1) * PX - PX + 330 - 230
        balloon(c, 330, min(1200, ry + 0), hexc('4E9C5B'), hexc('8FCB8A'), 'plant', t, 'RENTER ₹2.63 cr' if t > S[10] + .8 else 'RENTER')
        lab = 'OWNER ₹%.2f cr' % v if t > wl(10, .3) else 'OWNER'
        balloon(c, 760, min(1200, oy), TERR, hexc('E7A07F'), 'flat', t + 1, lab)
        if t < wl(10, .3): scrim(c, 1300, 1900, .6); capB(c, 'And', 1420, 1, 72); big(c, 'THE FLAT?', W / 2, 1600, 220, AM, DK, p=seg(t, S[10], S[10] + .2)); return
        scrim(c, 1450, 1900, .6)
        if t < tv - .05: big(c, pct, W / 2, 1680, 190, AM, DK, p=seg(t, t0, t0 + .25))
        else: big(c, ver, W / 2, 1680, fit(c, ver, 200, maxw=930), AM, DK, p=seg(t, tv - .05, tv + .18))
        return
    # P21 family table
    k = t - S[13]; gclay(c); c.save(); camera(c, 1.02 + .03 * k, cy=1200)
    box(c, 360, 280, 360, 260, hexc('F1E8CF'), 8, .3); c.rectangle(-60, 1540, W + 120, 600); fill(c, hexc('4A2526'))
    draw_character(c, 190, 1420, 2.1, t, DAD, 'point', 'happy', 1)
    draw_character(c, 540, 1420, 2.0, t + .4, MOM, 'idle', 'happy', 1); draw_character(c, 890, 1420, 2.1, t + .8, SIS, 'point', 'happy', -1)
    box(c, 70, 1180, 940, 60, hexc('8A5A44'), 12); box(c, 120, 1240, 30, 300, hexc('6B3F2E'), 4); box(c, 930, 1240, 30, 300, hexc('6B3F2E'), 4)
    for x, s in ((330, 'BUY'), (750, 'RENT')):
        box(c, x - 45, 1100, 90, 82, hexc('F6E7CF'), 12, 1, hexc('5A3A22'), 5)
        for q in range(2): line(c, [(x - 12 + q * 24, 1080 - (k * 50 + q * 25) % 70), (x - 6 + q * 24, 1030 - (k * 50 + q * 25) % 70)], (1, 1, 1), 5, .6)
    c.restore(); tag(c, 'BUY', 330, 560, 80, DK, AM); tag(c, 'RENT', 750, 560, 80, DK, AM)
    scrim(c, 1250, 1900, .6); capB(c, 'your family?' if t > wl(13, .55) else 'So', 1420, 1, 80); big(c, 'WHICH SIDE?', W / 2, 1600, 190, AM, DK, p=seg(t, wl(13, .1), wl(13, .1) + .2))

def MAP(c, t):
    k = t - S[12]; blit(c, CREAM); c.save(); camera(c, 1.02 + .03 * k, cy=900)
    box(c, 70, 230, 940, 930, hexc('F3E6C8'), 18, 1, hexc('B79E74'), 6)
    for q in range(5): line(c, [(70, 330 + q * 190), (1010, 300 + q * 200)], hexc('E2CFA6'), 22)
    for q in range(4): line(c, [(180 + q * 250, 230), (230 + q * 230, 1160)], hexc('E2CFA6'), 22)
    c.new_path(); c.move_to(70, 900); c.curve_to(400, 820, 600, 1060, 1010, 980); c.set_source_rgb(*hexc('9FC6D3')); c.set_line_width(40); c.stroke()
    hf = wl(12, .7)
    for i, (x, y, sp, lab) in enumerate(((260, 760, .25, 'AREA A'), (560, 540, .55, 'AREA B'), (840, 820, 1.0, 'AREA C'))):
        g = eio(seg(t, S[12] + .3 + i * .15, hf + .6)) * sp; h = 40 + 360 * g
        box(c, x - 22, y - h, 44, h, AM if i == 2 else hexc('D79A6E'), 8, 1, DK, 4); poly(c, [(x - 46, y - h + 4), (x, y - h - 56), (x + 46, y - h + 4)], AM if i == 2 else hexc('D79A6E'), 1, DK, 4)
        c.new_path(); c.arc(x, y + 30, 26, 0, TAU); fill(c, RED); txt(c, lab, x, y + 100, 40, DK, 'Inter Display', True)
    c.restore(); scrim(c, 1250, 1900, .5)
    if t < wl(12, .3): capB(c, 'The common', 1420, 1, 80); big(c, 'MISTAKE', W / 2, 1590, 230, RD, RDS, p=seg(t, wl(12, .1), wl(12, .1) + .2))
    elif t < hf - .05: capB(c, 'forgetting to ask', 1450, 1, 88)
    else: big(c, 'HOW FAST', W / 2, 1450, 230, AM, DK, p=seg(t, hf - .05, hf + .2)); capB(c, 'does that area grow?', 1680, seg(t, wl(12, .85) - .05, wl(12, .85) + .1), 72)

def FRAME(c, t):
    if S[12] - .06 <= t < S[13] - .06: return MAP(c, t)
    return F(c, t)

def THUMB(out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); gclay(c); glow(c, W / 2, 800, 900, (1, .85, .6), .45)
    c.rectangle(0, 0, W, 300); fill(c, DK); txt(c, 'BUY OR RENT?', W / 2, 220, fit(c, 'BUY OR RENT?', 170), AM, 'Anton', False)
    balloon(c, 300, 760, hexc('4E9C5B'), hexc('8FCB8A'), 'plant', 0, 'RENTER'); balloon(c, 780, 620, TERR, hexc('E7A07F'), 'flat', 1, 'OWNER')
    big(c, '₹1 CRORE FLAT', W / 2, 1450, fit(c, '₹1 CRORE FLAT', 180), AM, DK); tag(c, 'WHO ENDS UP RICHER?', W / 2, 1640, 64, DK, AM)
    s.write_to_png(out)

if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        ts = [0.0]
        for i in range(len(LN)):
            a, b = LN[i]; ts += [a + .05, (a + b) / 2, b - .1]
        sheet(FRAME, sorted(set(ts)), sys.argv[2], n=8)
    elif sys.argv[1] == 'at':
        for x in sys.argv[4:]:
            s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); FRAME(cairo.Context(s), float(x)); s.write_to_png(f'/tmp/claude-0/at_{x}.png')
    elif sys.argv[1] == 'thumb': THUMB(sys.argv[2])
    else: render(FRAME, END, sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else None)
