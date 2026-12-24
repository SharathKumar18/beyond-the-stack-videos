"""SHORT-009 · T1 · RBI Rate Is Now 6%. How Much More Is Your EMI?  (Race: EMI path vs end-date path)
Main object: a home-loan train (house locomotive + EMI wagons). Look: technical_blueprint_motion|light_blueprint|bank|2
Usage: python film.py frames <out_dir> [scene...]   |   python film.py video <out.mp4>
"""
import json, math, os, sys, random, subprocess
sys.path.insert(0, os.path.expanduser('~/work/pev'))
import cairo, numpy as np
from PIL import Image, ImageDraw
from engine.looks import pick_look, draw_character, cast, draw_place
from engine.motions import draw_motion, palette
from engine.primitives import (draw_background, get_font, rgb255, clamp, ease_out_cubic as eo, ease_in_out_cubic as eio,
                               ease_out_back as eob, draw_gear, rounded_rect_path as rr, format_inr, draw_particles)
from engine.styles import get_background

W, H, FPS = 1080, 1920, 30
TITLE = "RBI Rate Is Now 6%. How Much More Is Your EMI?"
LOOK = pick_look(TITLE, "short", ["modern_editorial_vector|dark_blueprint|desk|0", "layered_paper_cut_2d|dark_green_honeycomb|home|2"])
STYLE = LOOK.style(); BG = get_background(LOOK.bg_key); DARK = LOOK.is_dark
PAL = palette(STYLE, DARK)
INK = STYLE.ink; MUTED = STYLE.ink_muted
A_GRN, A_RED, A_TEAL, A_GOLD = STYLE.accents[1], (.80, .24, .22), STYLE.accents[3], STYLE.accents[0]
# lead colour: the accent picked by the look
LEAD = STYLE.accents[0]
PAPER = (.995, .985, .95); STEEL = (.27, .30, .35); STEEL2 = (.40, .44, .50); ORANGE = (.93, .52, .18); NAVY = (.10, .16, .27)
ROOF = (.78, .30, .27); WAGON = (.20, .50, .62); WAGON2 = (.14, .38, .48); GOLD = (.98, .78, .28)

KAVYA = None
for i in range(12):
    c = cast(TITLE, i)
    if c['outfit'] in ('saree', 'salwar') and 'grey' not in c['hair']:
        KAVYA = c; break
KAVYA = dict(KAVYA or cast(TITLE, 0)); KAVYA['hair'] = 'long'; KAVYA['beard'] = False

T = json.load(open(os.path.expanduser('~/work/short/voice/timeline.json')))   # {"lines": {id: [start, end]}, "total": s}
LN = {int(k): v for k, v in T['lines'].items()}
SCRIPT = {l['id']: l['text'] for l in json.load(open(os.path.expanduser('~/work/short/script.json')))['lines']}
SCENES = [(1, [1]), (2, [2, 3]), (3, [4]), (4, [5, 6]), (5, [7]), (6, [8, 9]), (7, [10]), (8, [11]), (9, [13, 14])]
def scene_span(i):
    ids = SCENES[i][1]; s = 0.0 if i == 0 else LN[SCENES[i][1][0]][0] - 0.15
    e = T['total'] if i == len(SCENES) - 1 else LN[SCENES[i + 1][1][0]][0] - 0.15
    return s, e

# ---------------------------------------------------------------- drawing helpers
def fill(c, col, a=1.0): c.set_source_rgba(*col[:3], a); c.fill()
def stroke(c, col, w, a=1.0): c.set_source_rgba(*col[:3], a); c.set_line_width(w); c.stroke()
def box(c, x, y, w, h, col, r=8, a=1.0, outline=None, lw=4):
    rr(c, x, y, w, h, max(.1, min(r, w / 2, h / 2)))
    if outline: c.set_source_rgba(*col[:3], a); c.fill_preserve(); stroke(c, outline, lw, a)
    else: fill(c, col, a)
def dot(c, x, y, r, col, a=1.0): c.new_path(); c.arc(x, y, max(.1, r), 0, 2 * math.pi); fill(c, col, a)
def line(c, pts, col, w, a=1.0, dash=None):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_cap(1); c.set_line_join(1)
    if dash: c.set_dash(dash)
    stroke(c, col, w, a); c.set_dash([])
def seg(p, a, b): return clamp((p - a) / max(1e-6, b - a))

def text(d, s, x, y, size, col=None, a=1.0, align='center', bold=True):
    if a <= .01: return
    col = col or INK; f = get_font(int(size), bold=bold); bb = d.textbbox((0, 0), s, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = x - tw / 2 - bb[0] if align == 'center' else (x - bb[0] if align == 'left' else x - tw - bb[0])
    d.text((tx, y - th / 2 - bb[1]), s, font=f, fill=rgb255(col, int(255 * clamp(a))))
    return tw

def label_pill(c, d, s, x, y, size, fg, bgc, a=1.0, pad=22):
    if a <= .01: return
    f = get_font(int(size)); bb = d.textbbox((0, 0), s, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    box(c, x - tw / 2 - pad, y - th / 2 - pad * .7, tw + 2 * pad, th + 1.4 * pad, bgc, 18, a)
    text(d, s, x, y, size, fg, a)

def wheel(c, x, y, r, ang):
    dot(c, x, y, r, NAVY); dot(c, x, y, r * .72, STEEL2); dot(c, x, y, r * .22, NAVY)
    for k in range(4):
        a = ang + k * math.pi / 2; line(c, [(x, y), (x + r * .7 * math.cos(a), y + r * .7 * math.sin(a))], NAVY, r * .14)

def track(c, x0, x1, y, off=0.0, a=1.0):
    for k in range(int((x1 - x0) / 46) + 2):
        xx = x0 + ((k * 46 - off) % (x1 - x0 + 46))
        box(c, xx - 9, y - 4, 18, 22, (.55, .42, .30), 3, a)
    line(c, [(x0, y), (x1, y)], STEEL, 7, a)

def house_loco(c, x, y, s, t, sink=0.0, smoke=True):
    """House-shaped locomotive. (x, y) = rail contact point at the front-left; ~260 wide x 300 tall at s=1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, 0, -70 + sink, 260, 34, NAVY, 8)                                     # chassis
    box(c, 20, -250 + sink, 220, 182, PAPER, 6, outline=NAVY, lw=5)            # walls
    c.new_path(); c.move_to(4, -246 + sink); c.line_to(130, -330 + sink); c.line_to(256, -246 + sink); c.close_path()
    c.set_source_rgb(*ROOF); c.fill_preserve(); stroke(c, NAVY, 5)
    box(c, 172, -322 + sink, 34, 60, STEEL, 4)                                  # chimney
    box(c, 104, -176 + sink, 52, 108, WAGON2, 6, outline=NAVY, lw=4)           # door
    box(c, 40, -220 + sink, 50, 42, (.80, .90, .96), 4, outline=NAVY, lw=4)   # windows
    box(c, 170, -220 + sink, 50, 42, (.80, .90, .96), 4, outline=NAVY, lw=4)
    for wx in (56, 204): wheel(c, wx, -26, 30, t * 5)
    if smoke:
        for k in range(4):
            u = (t * .6 + k / 4) % 1
            dot(c, 189 - 40 * u, -330 - 150 * u + sink, 16 + 26 * u, (.62, .66, .72), .55 * (1 - u))
    c.restore()

def wagon(c, x, y, w=150, h=96, col=WAGON, t=0.0, extra=0.0, sink=0.0, coin=True, a=1.0):
    """EMI wagon standing on rail at y, left edge x. extra = height of an added orange block (0..1)."""
    if a <= .01: return
    box(c, x - 14, y - 52 + sink, 16, 12, NAVY, 3, a)                         # coupler
    box(c, x, y - 52 - h + sink, w, h, col, 8, a, outline=NAVY, lw=4)
    if coin:
        dot(c, x + w / 2, y - 52 - h / 2 + sink, h * .30, GOLD, a); dot(c, x + w / 2, y - 52 - h / 2 + sink, h * .22, (.94, .70, .20), a)
    if extra > 0:
        eh = max(46, h * .38) * extra; box(c, x + 8, y - 52 - h - eh + sink, w - 16, eh, ORANGE, 6, a, outline=NAVY, lw=3)
    box(c, x - 4, y - 56 + sink, w + 8, 14, NAVY, 4, a)
    wr = max(16, min(34, h * .24))
    for wx in (x + wr + 12, x + w - wr - 12): wheel(c, wx, y - wr, wr, t * 6)

def weight(c, d, x, y, s, label="6%", a=1.0):
    """Iron weight, centre-bottom at (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, -232, 46, math.pi, 2 * math.pi); stroke(c, STEEL, 20, a)
    c.new_path(); c.move_to(-150, 0); c.line_to(150, 0); c.line_to(105, -200); c.line_to(-105, -200); c.close_path()
    c.set_source_rgba(*STEEL, a); c.fill_preserve(); stroke(c, NAVY, 6, a)
    line(c, [(-80, -170), (80, -170)], STEEL2, 6, a)
    c.restore()
    text(d, label, x, y - 92 * s, 92 * s, (1, 1, 1), a)

def coin(c, x, y, r, spin=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(max(.15, abs(math.cos(spin))), 1)
    dot(c, 0, 0, r, (.80, .56, .12), a); dot(c, 0, 0, r * .8, GOLD, a); c.restore()

# ---------------------------------------------------------------- captions
def caption(d, tt):
    for lid, (s, e) in LN.items():
        if s - .05 <= tt <= e + .25:
            words = SCRIPT[lid].split(); f = get_font(58)
            rows, cur = [], []
            for wd in words:
                trial = ' '.join(cur + [wd])
                if cur and d.textbbox((0, 0), trial, font=f)[2] > 860: rows.append(cur); cur = [wd]
                else: cur.append(wd)
            rows.append(cur)
            p = clamp((tt - s) / max(.1, e - s)); n_on = math.ceil(p * len(words) + .01); k = 0
            y0 = 1395 - (len(rows) - 1) * 38
            for ri, row in enumerate(rows):
                s_row = ' '.join(row); tw = d.textbbox((0, 0), s_row, font=f)[2]; x = 515 - tw / 2
                for wd in row:
                    on = k < n_on; col = INK if on else MUTED
                    bb = d.textbbox((0, 0), wd + ' ', font=f)
                    d.text((x, y0 + ri * 76 - 32), wd, font=f, fill=rgb255(col, 255 if on else 120)); x += bb[2]; k += 1
            return

# ---------------------------------------------------------------- scenes  (c, d, t local seconds, D duration, T global)
def lt(lid, t, G):  # local time at which line lid starts
    return LN[lid][0] - (G - t)

def s1_hook(c, d, t, D, G):
    off = t * 110; RY = 1250
    track(c, -40, 1120, RY, off)
    drop = seg(t, .55, 1.0) ** 2; impact = seg(t, 1.0, 1.7)
    sink = 0.0
    if t > 1.0: sink = 26 * math.exp(-4 * impact) * abs(math.cos(impact * 9)) + 14
    xs = -40 - 30 * eo(seg(t, 0, D))
    for k in range(3): wagon(c, xs + 420 + k * 262, RY, 230, 150, WAGON if k % 2 else WAGON2, t, sink=sink * (1 - k * .2))
    house_loco(c, xs, RY, 1.55, t, sink=sink)
    top = RY - 52 - 150
    wy = 860 + (top - 860) * drop
    if t < 1.0:
        for k in range(5): line(c, [(440 + k * 40, wy - 430), (440 + k * 40, wy - 470 - 40 * (1 - drop))], NAVY, 5, .35 * (1 - drop) + .1)
    weight(c, d, 520, wy + (sink if t > 1.0 else 0), 1.5)
    if t > 1.0:
        draw_particles(c, 520, top + 10, 320, 60, 28, (.55, .50, .44), min(1, (t - 1.0) * 1.5), speed=1.6)
        for k in range(9):
            a = math.pi + k * math.pi / 8.0; r1 = 260 + 200 * impact
            line(c, [(520 + r1 * math.cos(a), top + .35 * r1 * math.sin(a)), (520 + (r1 + 70) * math.cos(a), top + .35 * (r1 + 70) * math.sin(a))], ORANGE, 8, 1 - impact)
    text(d, "SAME SALARY.", 515, 215, 96, INK)
    text(d, "HEAVIER LOAN?", 515, 325, 110, A_RED)

def s2_repo(c, d, t, D, G):
    t3 = lt(3, t, G)
    pull = eio(seg(t, t3 - .2, t3 + .6))
    gx, gy, gr = 540 - 300 * pull, 900 - 520 * pull, 420 * (1 - .62 * pull)
    c.new_path(); c.arc(gx, gy, gr, math.pi, 2 * math.pi); stroke(c, STEEL2, gr * .14)
    c.new_path(); c.arc(gx, gy, gr, math.pi + math.pi * .50, math.pi + math.pi * .60); stroke(c, A_RED, gr * .15)
    for k in range(11):
        a = math.pi + k * math.pi / 10; r0 = gr * .80; r1 = gr * (.68 if k % 5 == 0 else .74)
        line(c, [(gx + r0 * math.cos(a), gy + r0 * math.sin(a)), (gx + r1 * math.cos(a), gy + r1 * math.sin(a))], NAVY, 6)
    sw = eob(seg(t, .6, 1.7), 1.8); val = 5.50 + .50 * sw
    ang = math.pi + math.pi * (val - 3.0) / 5.0
    line(c, [(gx, gy), (gx + gr * .78 * math.cos(ang), gy + gr * .78 * math.sin(ang))], A_RED, max(6, gr * .05))
    dot(c, gx, gy, gr * .09, NAVY)
    if pull < .5:
        al = 1 - pull * 2
        text(d, f"{min(6.0, val):.2f}%", gx, gy + 150, 150, A_RED, al)
        label_pill(c, d, "RBI REPO RATE · 4 DEC 2026", 515, 330, 50, (1, 1, 1), NAVY, al)
    if pull > 0:
        a = pull; S = 1.25
        def M(x, y): return (540 + (x - 540) * S, 1030 + (y - 1030) * S)
        c.save(); c.translate(540, 1030); c.scale(S, S); c.translate(-540, -1030)
        bx, by = 250, 1160; kx = 800
        box(c, bx - 170, by - 260, 340, 260, PAPER, 6, a, outline=NAVY, lw=5)
        c.new_path(); c.move_to(bx - 200, by - 260); c.line_to(bx, by - 360); c.line_to(bx + 200, by - 260); c.close_path(); c.set_source_rgba(*NAVY, a); c.fill()
        for k in range(4): box(c, bx - 130 + k * 75, by - 230, 34, 210, (.82, .86, .92), 4, a, outline=NAVY, lw=3)
        box(c, kx - 150, by - 240, 300, 240, (.86, .93, .97), 6, a, outline=NAVY, lw=5)
        box(c, kx - 160, by - 290, 320, 54, WAGON, 6, a, outline=NAVY, lw=4)
        box(c, kx - 40, by - 130, 80, 130, WAGON2, 4, a)
        line(c, [(bx + 170, by - 160), (kx - 150, by - 160)], STEEL2, 44, a); line(c, [(bx + 170, by - 60), (kx - 150, by - 60)], STEEL2, 34, a)
        u = seg(t, t3 + .3, D)
        if u > 0:
            for k in range(5):
                q = (t * .8 + k / 5) % 1
                coin(c, bx + 190 + (kx - bx - 360) * q, by - 160, 22, t * 6 + k, a)
        c.restore()
        text(d, "RBI", *M(bx, by - 300), 58, (1, 1, 1), a)
        text(d, "BANK", *M(kx, by - 263), 50, (1, 1, 1), a)
        if u > 0:
            q = (t * .55) % 1
            label_pill(c, d, "6%", *M(kx - 170 - (kx - bx - 360) * q, by - 60), 42, (1, 1, 1), A_RED, a)

def s3_gears(c, d, t, D, G):
    rot = t * 1.6
    g1 = (290, 560, 230); g2 = (640, 700, 140); g3 = (860, 880, 100)
    draw_gear(c, g1[0], g1[1], g1[2], 16, rot, STEEL2, hole_r=62, stroke_col=NAVY)
    draw_gear(c, g2[0], g2[1], g2[2], 11, -rot * 16 / 11 + .14, WAGON, hole_r=38, stroke_col=NAVY)
    draw_gear(c, g3[0], g3[1], g3[2], 8, rot * 16 / 8, ORANGE, hole_r=26, stroke_col=NAVY)
    text(d, "6%", g1[0], g1[1], 78, (1, 1, 1))
    hx, hy = 290, 1270
    line(c, [(g3[0], g3[1]), (g3[0], 980), (hx, 980), (hx, hy - 330)], NAVY, 6, dash=[18, 12])
    # pulse travelling down the dashed link
    q = (t * .9) % 1; pts = [(g3[0], g3[1]), (g3[0], 980), (hx, 980), (hx, hy - 330)]
    L = [abs(pts[i + 1][0] - pts[i][0]) + abs(pts[i + 1][1] - pts[i][1]) for i in range(3)]; s_ = q * sum(L)
    for i in range(3):
        if s_ <= L[i]:
            f = s_ / L[i]; dot(c, pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f, 14, ORANGE); break
        s_ -= L[i]
    c.save(); c.translate(hx, hy); c.scale(1.25, 1.25)
    box(c, -170, -200, 340, 200, PAPER, 6, outline=NAVY, lw=5)
    c.new_path(); c.move_to(-200, -200); c.line_to(0, -300); c.line_to(200, -200); c.close_path(); c.set_source_rgb(*ROOF); c.fill_preserve(); stroke(c, NAVY, 5)
    box(c, -30, -120, 60, 120, WAGON2, 5); box(c, -140, -170, 70, 56, (.80, .90, .96), 4, outline=NAVY, lw=3); box(c, 70, -170, 70, 56, (.80, .90, .96), 4, outline=NAVY, lw=3)
    c.restore()
    flip = seg(t, .9, 1.5); sc = abs(math.cos(math.pi * flip))
    tx, ty = 745, 1140
    line(c, [(hx + 250, hy - 200), (tx - 130, ty)], NAVY, 4)
    c.save(); c.translate(tx, ty); c.scale(1, max(.05, sc)); box(c, -135, -75, 270, 150, A_RED if flip > .5 else PAPER, 16, outline=NAVY, lw=5); c.restore()
    if sc > .3: text(d, "8%" if flip > .5 else "7.5%", tx, ty, 92 * sc, (1, 1, 1) if flip > .5 else INK)
    text(d, "HOME LOAN RATE", tx, ty - 125, 42, INK)

def s4_kavya(c, d, t, D, G):
    t6 = lt(6, t, G)
    sw = eio(seg(t, t6 - .1, t6 + .6)); a1 = 1 - sw
    if a1 > .01:
        fx = 590
        box(c, fx, 420, 360, 700, (.86, .90, .95), 6, a1, outline=NAVY, lw=5)
        for r in range(7):
            for k in range(3): box(c, fx + 36 + k * 108, 460 + r * 92, 70, 58, (.98, .86, .52) if (r * 3 + k) % 5 == 2 else (.74, .84, .92), 4, a1, outline=NAVY, lw=3)
        draw_character(c, 290, 1120, 2.05, t, KAVYA, pose="point" if t > 1.2 else "idle", mood="calm")
        track(c, -40, 1120, 1250, t * 40, a1)
        house_loco(c, 20, 1250, .7, t)
        for k in range(5): wagon(c, 240 + k * 160, 1250, 138, 86, WAGON if k % 2 else WAGON2, t, a=a1)
        label_pill(c, d, "₹30 LAKH LOAN", 515, 300, 60, (1, 1, 1), NAVY, a1 * eo(seg(t, .6, 1.1)))
    if sw > 0:
        draw_motion(c, "two_roads", 540, 700, 1.8, seg(t, t6 + .4, D), t, PAL)
        house_loco(c, 540 - 104, 1300, .8, t)
        text(d, "PATH 1", 200, 380, 60, INK, sw); text(d, "PATH 2", 690, 170, 60, INK, sw)

def s5_path1(c, d, t, D, G):
    RY = 1230
    track(c, -40, 1120, RY, t * 20)
    for k in range(3):
        u = eob(seg(t, .4 + k * .3, .9 + k * .3))
        x = 40 + k * 330
        wagon(c, x, RY, 290, 230, WAGON if k % 2 else WAGON2, t * .3, sink=10 * clamp(u))
        if u > 0:
            yy = RY - 52 - 230 - 88 + 10 * clamp(u) - 420 * (1 - u)
            box(c, x + 16, yy, 258, 88, ORANGE, 10, outline=NAVY, lw=4)
    p = eo(seg(t, .5, 2.2)); val = 24168 + (25093 - 24168) * p
    label_pill(c, d, "PATH 1", 190, 300, 50, (1, 1, 1), NAVY)
    text(d, format_inr(round(val)), 515, 470, 124, INK)
    text(d, "EMI a month", 515, 580, 50, MUTED)
    if t > 1.2: label_pill(c, d, "+₹925", 515, 730, 84, (1, 1, 1), ORANGE, eob(seg(t, 1.2, 1.6)))

def s6_path2(c, d, t, D, G):
    t9 = lt(9, t, G); RY = 1230
    grow = seg(t, t9 - .2, D - .4); n_new = int(round(25 * eio(grow)))
    pan = max(0, (5 + n_new) * 250 + 40 - 1010)
    track(c, -40, 1120, RY, pan % 46)
    for k in range(5 + n_new):
        x = 40 + k * 250 - pan
        if -260 < x < 1120:
            wagon(c, x, RY, 220, 180, ORANGE if k >= 5 else (WAGON if k % 2 else WAGON2), t * (1 if grow > 0 else .2))
    label_pill(c, d, "PATH 2", 190, 300, 50, (1, 1, 1), NAVY)
    if grow <= 0:
        text(d, "₹24,168", 515, 470, 124, INK); text(d, "EMI a month, unchanged", 515, 580, 50, MUTED)
    else:
        text(d, f"+{n_new} EMIs", 515, 470, 130, ORANGE)
        text(d, "about 2 more years", 515, 590, 54, MUTED, seg(t, D - 1.5, D - 1.0))

def s7_totals(c, d, t, D, G):
    p1 = seg(t, .2, 1.6); p2 = seg(t, .5, D - .6)
    draw_motion(c, "receipt_print", 290, 950, 1.25, .45 * p1, t, PAL)
    draw_motion(c, "receipt_print", 790, 950, 1.25, min(1, p2), t, PAL)
    wagon(c, 205, 520, 170, 90, WAGON, t * .3, extra=1.0)
    for k in range(3): wagon(c, 640 + k * 108, 520, 92, 70, ORANGE if k else WAGON, t * .3)
    text(d, "PATH 1", 290, 290, 50, INK); text(d, "PATH 2", 790, 290, 50, INK)
    if t > 1.4: label_pill(c, d, "+₹2.2 lakh", 290, 668, 50, (1, 1, 1), NAVY, eob(seg(t, 1.4, 1.8)))
    if t > D - 1.7: label_pill(c, d, "+₹5.9 lakh", 790, 668, 50, (1, 1, 1), A_RED, eob(seg(t, D - 1.7, D - 1.3)))

def s8_rule(c, d, t, D, G):
    fly = eio(seg(t, 0, .9)); un = eo(seg(t, .9, 1.5))
    px, py = 520, 760
    box(c, px - 300, py - 500, 600, 1000, NAVY, 64); box(c, px - 274, py - 474, 548, 948, (.95, .97, .99), 46)
    box(c, px - 60, py - 464, 120, 22, NAVY, 11)
    if un < .05:
        ex, ey = 160 + (px - 160) * fly, 1080 + (py - 1080) * fly - 300 * math.sin(math.pi * fly)
        box(c, ex - 150, ey - 95, 300, 190, PAPER, 10, outline=NAVY, lw=5)
        line(c, [(ex - 150, ey - 95), (ex, ey + 15), (ex + 150, ey - 95)], NAVY, 5)
    else:
        hgt = 800 * un
        box(c, px - 250, py - 420, 500, hgt, PAPER, 14, outline=NAVY, lw=4)
        if un > .9:
            label_pill(c, d, "RBI RULE", px, py - 345, 50, (1, 1, 1), A_RED)
            opts = [("HIGHER EMI", 0), ("LONGER LOAN", 1), ("A MIX", 2)]
            for i, (nm, kind) in enumerate(opts):
                a = eob(seg(t, 1.6 + i * .5, 2.0 + i * .5))
                if a <= 0: continue
                yy = py - 160 + i * 200
                box(c, px - 230, yy - 80, 460, 160, (.93, .95, .98), 16, a, outline=STEEL2, lw=3)
                if kind == 0: wagon(c, px - 205, yy + 72, 120, 64, WAGON, t * .2, extra=1.0, a=a)
                elif kind == 1:
                    for k in range(3): wagon(c, px - 210 + k * 56, yy + 66, 44, 40, ORANGE if k else WAGON, t * .2, coin=False, a=a)
                else:
                    wagon(c, px - 210, yy + 66, 70, 46, WAGON, 0, extra=.7, coin=False, a=a); wagon(c, px - 125, yy + 66, 44, 40, ORANGE, 0, coin=False, a=a)
                text(d, nm, px + 102, yy, 40, INK, a)

def s9_close(c, d, t, D, G):
    t14 = lt(14, t, G); RY = 1230
    sp = eio(seg(t, .3, 1.4))
    track(c, -40, 1120, RY, 0)
    if sp < 1: weight(c, d, 540, 760 + 120 * sp, 1.3 * (1 - .5 * sp), "6%", 1 - sp)
    lh = eo(seg(t, 1.0, 2.0)); rh = eo(seg(t, 1.0, 2.6))
    for k in range(2): wagon(c, 30 + k * 215, RY, 190, 170, WAGON2 if k else WAGON, 0, extra=lh)
    for k in range(3 + int(5 * rh)):
        x = 490 + k * 98
        if x < 1060: wagon(c, x, RY, 84, 100, ORANGE if k >= 3 else WAGON, 0, coin=False)
    if lh > .3: text(d, "EMI", 230, 850, 80, INK, lh)
    if rh > .3: text(d, "END DATE", 740, 850, 76, A_RED, rh)
    if t > t14 - .1:
        q = eob(seg(t, t14, t14 + .5))
        text(d, "?", 515, 470, 260 * max(.01, q), ORANGE)

SCENE_FNS = [s1_hook, s2_repo, s3_gears, s4_kavya, s5_path1, s6_path2, s7_totals, s8_rule, s9_close]

def frame(G):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    draw_background(c, W, H, BG)
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    for i, fn in enumerate(SCENE_FNS):
        s, e = scene_span(i)
        if s <= G < e or (i == len(SCENE_FNS) - 1 and G >= e):
            t = G - s; D = e - s
            # gentle push-in so the camera keeps moving
            z = 1 + .035 * clamp(t / D)
            c.save(); c.translate(W / 2, H * .45); c.scale(z, z); c.translate(-W / 2, -H * .45)
            fn(c, d, t, D, G); c.restore()
            # fade-through between scenes (first .18 s)
            if i > 0 and t < .18:
                a = 1 - t / .18; c.set_source_rgba(*BG['base'], a); c.rectangle(0, 0, W, H); c.fill()
            break
    caption(d, G)
    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].copy()
    img = Image.alpha_composite(Image.fromarray(buf).convert("RGBA"), over).convert("RGB")
    return img

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'frames':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        which = [int(a) for a in sys.argv[3:]] or range(len(SCENE_FNS))
        for i in which:
            s, e = scene_span(i)
            for tag, G in (('a', s + .05 if i else 0.0), ('b', (s + e) / 2), ('c', e - .1)):
                frame(G).save(f"{out}/s{i + 1}{tag}.png")
        print('frames ok')
    elif mode == 'at':
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        out = sys.argv[2]; n = int(math.ceil(T['total'] * FPS))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for k in range(n):
            p.stdin.write(np.asarray(frame(k / FPS)).tobytes())
            if k % 150 == 0: print(k, n, flush=True)
        p.stdin.close(); p.wait(); print('video ok')
