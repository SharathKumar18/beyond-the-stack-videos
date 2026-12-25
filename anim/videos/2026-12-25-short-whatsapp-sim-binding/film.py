"""SHORT-010 · H1 · From 1 January, New WhatsApp Accounts Need the SIM Inside. Why?  (Phone replay, Iron Pillar style)
Main object: one phone with a SIM tray, followed through every scene. Look: hand_drawn_comic_motion|dark_blueprint|phone|3
Usage: python film.py frames <out_dir> [scene...]   |   python film.py at <sec> <png>   |   python film.py video <out.mp4>
"""
import json, math, os, sys, subprocess
sys.path.insert(0, os.path.expanduser('~/work/pev'))
import cairo, numpy as np
from PIL import Image, ImageDraw
from engine.looks import pick_look, draw_character, cast
from engine.motions import draw_motion, palette
from engine.primitives import (draw_background, get_font, rgb255, clamp, ease_out_cubic as eo, ease_in_out_cubic as eio,
                               ease_out_back as eob, rounded_rect_path as rr, draw_particles)
from engine.styles import get_background

W, H, FPS = 1080, 1920, 30
TITLE = "From 1 January, New WhatsApp Accounts Need the SIM Inside. Why?"
RECENT = ["modern_editorial_vector|dark_blueprint|desk|0", "layered_paper_cut_2d|dark_green_honeycomb|home|2",
          "technical_blueprint_motion|light_blueprint|bank|2"]
LOOK = pick_look(TITLE, "short", RECENT)
STYLE = LOOK.style(); BG = get_background(LOOK.bg_key); DARK = LOOK.is_dark
PAL = palette(STYLE, DARK)
INK = STYLE.ink; MUTED = STYLE.ink_muted
GRN, RED, BLUE, GOLD = STYLE.accents
OUT = (.04, .05, .09); PAPER = (.98, .97, .93); SCREEN = (.93, .95, .96); BODY = (.13, .15, .20); BODY2 = (.22, .25, .32)
CHIP = (.95, .74, .22); CHIP2 = (.78, .55, .12); GREY = (.62, .66, .70); BUB = (.84, .96, .86); SKY = (.30, .55, .95)
OW = 6  # comic outline width

T = json.load(open(os.path.expanduser('~/work/short/voice/timeline.json')))
LN = {int(k): v for k, v in T['lines'].items()}
SCRIPT = {l['id']: l['text'] for l in json.load(open(os.path.expanduser('~/work/short/script.json')))['lines']}
SCENES = [(1, [1]), (2, [2, 3]), (3, [4]), (4, [5, 6]), (5, [7]), (6, [8, 9]), (7, [10]), (8, [11]), (9, [12, 13])]
def scene_span(i):
    s = 0.0 if i == 0 else LN[SCENES[i][1][0]][0] - 0.15
    e = T['total'] if i == len(SCENES) - 1 else LN[SCENES[i + 1][1][0]][0] - 0.15
    return s, e

# ---------------------------------------------------------------- helpers
def fill(c, col, a=1.0): c.set_source_rgba(*col[:3], a); c.fill()
def stroke(c, col, w, a=1.0): c.set_source_rgba(*col[:3], a); c.set_line_width(w); c.stroke()
def box(c, x, y, w, h, col, r=8, a=1.0, outline=OUT, lw=OW):
    rr(c, x, y, w, h, max(.1, min(r, w / 2, h / 2)))
    if outline: c.set_source_rgba(*col[:3], a); c.fill_preserve(); stroke(c, outline, lw, a)
    else: fill(c, col, a)
def dot(c, x, y, r, col, a=1.0, outline=None, lw=OW):
    c.new_path(); c.arc(x, y, max(.1, r), 0, 2 * math.pi)
    if outline: c.set_source_rgba(*col[:3], a); c.fill_preserve(); stroke(c, outline, lw, a)
    else: fill(c, col, a)
def line(c, pts, col, w, a=1.0, dash=None):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_cap(1); c.set_line_join(1)
    if dash: c.set_dash(dash)
    stroke(c, col, w, a); c.set_dash([])
def seg(p, a, b): return clamp((p - a) / max(1e-6, b - a))
def lt(lid, t, G): return LN[lid][0] - (G - t)

def text(d, s, x, y, size, col=None, a=1.0, align='center', bold=True):
    if a <= .01: return 0
    col = col or INK; f = get_font(int(size), bold=bold); bb = d.textbbox((0, 0), s, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = x - tw / 2 - bb[0] if align == 'center' else (x - bb[0] if align == 'left' else x - tw - bb[0])
    d.text((tx, y - th / 2 - bb[1]), s, font=f, fill=rgb255(col, int(255 * clamp(a))))
    return tw
def pill(c, d, s, x, y, size, fg, bgc, a=1.0, pad=22):
    if a <= .01: return
    f = get_font(int(size)); bb = d.textbbox((0, 0), s, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
    box(c, x - tw / 2 - pad, y - th / 2 - pad * .7, tw + 2 * pad, th + 1.4 * pad, bgc, 18, a, lw=5)
    text(d, s, x, y, size, fg, a)

def burst(c, x, y, r, col, k=12, a=1.0, rot=0.0):
    """comic POW star"""
    c.new_path()
    for i in range(2 * k):
        rad = r if i % 2 == 0 else r * .62; ang = rot + i * math.pi / k
        (c.move_to if i == 0 else c.line_to)(x + rad * math.cos(ang), y + rad * math.sin(ang))
    c.close_path(); c.set_source_rgba(*col, a); c.fill_preserve(); stroke(c, OUT, 5, a)

def speed_lines(c, x, y, ang, n, ln, col, a=1.0, t=0.0):
    for k in range(n):
        off = (k - n / 2) * 26; u = (t * 3 + k * .37) % 1
        x0 = x + off * math.sin(ang) - math.cos(ang) * (40 + 60 * u); y0 = y - off * math.cos(ang) - math.sin(ang) * (40 + 60 * u)
        line(c, [(x0, y0), (x0 - math.cos(ang) * ln, y0 - math.sin(ang) * ln)], col, 6, a * (1 - u))

def sim(c, x, y, s, rot=0.0, a=1.0):
    """SIM card centred at x,y; ~120 x 160 at s=1, cut corner, gold chip"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-60, -80); c.line_to(30, -80); c.line_to(60, -50); c.line_to(60, 80); c.line_to(-60, 80); c.close_path()
    c.set_source_rgba(*SKY, a); c.fill_preserve(); stroke(c, OUT, OW / max(.4, s), a)
    box(c, -36, -22, 72, 62, CHIP, 10, a, lw=4 / max(.4, s))
    for yy in (-2, 18): line(c, [(-36, yy), (36, yy)], CHIP2, 4, a)
    line(c, [(0, -22), (0, 40)], CHIP2, 4, a)
    c.restore()

def phone(c, x, y, s, tray=0.0, glow=None, xray=0.0, a=1.0):
    """phone centred at x,y, 380x760 at s=1. tray 0..1 = SIM tray slid out on the right edge. Returns screen rect."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # tray (behind body)
    if tray > 0:
        tx = 170 + 170 * tray
        box(c, tx - 150, 60, 170, 70, GREY, 10, a, lw=5)
        dot(c, tx + 12, 95, 8, OUT, a)
    box(c, -190, -380, 380, 760, BODY, 54, a)
    box(c, -168, -350, 336, 700, SCREEN, 34, a, lw=4)
    box(c, -50, -366, 100, 18, OUT, 9, a, outline=None)
    box(c, 186, 66, 10, 58, BODY2, 4, a, outline=None)          # tray slot
    if glow: rr(c, -200, -390, 400, 780, 60); stroke(c, glow, 12, .85 * a)
    c.restore()
    return (x - 168 * s, y - 350 * s, 336 * s, 700 * s)

def chat_header(c, d, scr, s, label="CHAT APP", col=GRN, a=1.0):
    x, y, w, h = scr
    box(c, x, y, w, 90 * s, col, 30 * s, a, lw=4)
    dot(c, x + 52 * s, y + 46 * s, 24 * s, PAPER, a, outline=OUT, lw=3)
    text(d, label, x + 92 * s, y + 46 * s, 42 * s, PAPER, a, align='left')

def bubbles(c, scr, s, t, n_shown, grey=0.0, a=1.0, rate=1.0):
    """chat bubbles stacking up inside the screen; newest at bottom pops in"""
    x, y, w, h = scr
    for k in range(6):
        idx = n_shown - k
        if idx < 0: continue
        frac = clamp(n_shown - math.floor(n_shown)) if k == 0 else 1
        by = y + h - 70 * s - k * 92 * s; mine = idx % 2 == 0
        if by < y + 110 * s: break
        bw = (150 + (idx * 47) % 110) * s; bx = x + w - bw - 24 * s if mine else x + 24 * s
        col = tuple(GREY[i] * grey + (BUB if mine else PAPER)[i] * (1 - grey) for i in range(3))
        sc = eob(frac) if k == 0 else 1
        c.save(); c.translate(bx + bw / 2, by + 30 * s); c.scale(sc, sc)
        box(c, -bw / 2, -30 * s, bw, 64 * s, col, 22 * s, a, lw=4)
        for j in range(2): box(c, -bw / 2 + 18 * s, (-14 + j * 22) * s, (bw - 36 * s) * (1 - .35 * j), 9 * s, (.55, .6, .6), 4, a, outline=None)
        c.restore()

def hand(c, x, y, s, pinch=0.0, a=1.0):
    """comic hand reaching from the right, fingertip at x,y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    sk = (.86, .64, .48)
    box(c, 40, -60, 420, 120, (.25, .45, .75), 30, a)           # sleeve
    c.new_path(); c.move_to(0, -10 - 20 * (1 - pinch)); c.curve_to(10, -70, 90, -80, 120, -50); c.line_to(120, 50); c.curve_to(80, 70, 20, 50, 0, 10 + 20 * (1 - pinch)); c.close_path()
    c.set_source_rgba(*sk, a); c.fill_preserve(); stroke(c, OUT, 5, a)
    line(c, [(10, -12 - 18 * (1 - pinch)), (70, -30)], OUT, 4, a); line(c, [(10, 12 + 18 * (1 - pinch)), (70, 30)], OUT, 4, a)
    c.restore()

def number_tag(c, d, x, y, s, a=1.0, masked=0.0, label="+91 98XXX XXXXX"):
    box(c, x - 330 * s, y - 80 * s, 660 * s, 160 * s, PAPER, 30 * s, a)
    text(d, label, x, y, 66 * s, OUT, a * (1 - seg(masked, .6, 1.0)))
    if masked > 0:
        my = y - 360 * s * (1 - eo(masked))
        c.save(); c.translate(x, my); c.scale(s, s)
        c.new_path(); c.move_to(-360, -40); c.curve_to(-200, -110, 200, -110, 360, -40); c.line_to(330, 60); c.curve_to(150, 120, -150, 120, -330, 60); c.close_path()
        c.set_source_rgba(.08, .08, .12, a); c.fill_preserve(); stroke(c, OUT, 6, a)
        for ex in (-150, 150):
            c.new_path(); c.save(); c.translate(ex, 4); c.scale(1.6, 1); c.arc(0, 0, 44, 0, 2 * math.pi); c.restore(); fill(c, (.95, .95, .95), a)
        line(c, [(-360, -20), (-470, -60)], (.08, .08, .12), 10, a); line(c, [(360, -20), (470, -60)], (.08, .08, .12), 10, a)
        c.restore()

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
            y0 = 1420 - (len(rows) - 1) * 38
            for ri, row in enumerate(rows):
                s_row = ' '.join(row); tw = d.textbbox((0, 0), s_row, font=f)[2]; x = 500 - tw / 2
                for wd in row:
                    on = k < n_on; col = (1, 1, 1) if on else MUTED
                    bb = d.textbbox((0, 0), wd + ' ', font=f)
                    for ox, oy in ((-3, 0), (3, 0), (0, -3), (0, 3)):
                        d.text((x + ox, y0 + ri * 76 - 32 + oy), wd, font=f, fill=(8, 10, 18, 255 if on else 110))
                    d.text((x, y0 + ri * 76 - 32), wd, font=f, fill=rgb255(col, 255 if on else 120)); x += bb[2]; k += 1
            return

# ---------------------------------------------------------------- scenes  (c, d, t local, D duration, G global)
def s1_hook(c, d, t, D, G):
    """SIM tray pops out, SIM flies away, chat keeps going"""
    tr = eob(seg(t, -.2, .45)); fly = seg(t, .3, 1.2)
    scr = phone(c, 450, 830, 1.12, tray=tr, glow=GRN if t > 1.4 else None)
    chat_header(c, d, scr, 1.12)
    bubbles(c, scr, 1.12, t, 3.6 + t * 2.0)
    sx = 450 + 1.12 * 360 + 260 * eo(fly); sy = 830 + 1.12 * 95 + 300 * fly ** 2 - 260 * math.sin(math.pi * min(1, fly * 1.2))
    if t < .3: sx = 450 + 1.12 * (190 + 170 * tr); sy = 830 + 1.12 * 95
    sim(c, min(sx, 900), min(sy, 1180), .62 + .4 * fly, rot=fly * 4.5)
    if .3 < t < 1.1: speed_lines(c, min(sx, 900), min(sy, 1180), -.6, 4, 70, INK, .7, t)
    if t > 1.4:
        for k in range(3):
            u = ((t - 1.4) * .9 + k / 3) % 1
            burst(c, 300 + k * 160, 470 - 60 * u, 20 + 10 * u, GOLD, 8, 1 - u, rot=t)
    text(d, "SIM OUT.", 520, 200, 104, INK)
    text(d, "STILL CHATTING?", 520, 315, 96, GOLD)

def s2_jan(c, d, t, D, G):
    """1 Jan page drops; a NEW account phone x-ray-scans for its SIM; SIM slides in, chat unlocks"""
    t3 = t - lt(3, t, G)
    pg = eob(seg(t, 0, .6)); tear = seg(t, 1.6, 2.2)
    # tear-off calendar block
    c.save(); c.translate(250 - 600 * tear ** 2, 330 - 300 * tear); c.rotate(-.12 - .9 * tear); c.scale(pg, pg)
    box(c, -150, -150, 300, 300, PAPER, 18); box(c, -150, -150, 300, 84, RED, 18)
    for k in range(4): dot(c, -105 + k * 70, -150, 12, OUT)
    c.restore()
    if pg > .3:
        text(d, "JAN", 250, 330 - 108, 50, PAPER, 1 - seg(tear, 0, .15))
        text(d, "1", 250, 330 + 30, 150, OUT, 1 - seg(tear, 0, .15))
    found = seg(t3, .8, 1.3); ins = eio(seg(t3, .1, .9))
    scr = phone(c, 640, 900, 1.0, tray=0.0, glow=GRN if found > .5 else (RED if t > .9 else None))
    chat_header(c, d, scr, 1.0, "NEW", BLUE if found < .5 else GRN)
    pill(c, d, "NEW ACCOUNT", 640, 440, 50, PAPER, BLUE)
    bubbles(c, scr, 1.0, t, 3.0, grey=1 - found)
    # x-ray scan beam searching inside the body
    if t > .7 and found < 1:
        sy = 560 + 680 * (.5 + .5 * math.sin((t - .7) * 3.2))
        c.save(); rr(c, 472, 550, 336, 700, 34); c.clip()
        c.rectangle(472, sy - 40, 336, 80); c.set_source_rgba(*SKY, .25 * (1 - found)); c.fill()
        line(c, [(472, sy), (808, sy)], SKY, 6, .9 * (1 - found)); c.restore()
    if t3 < .1 and t > 1.0:
        burst(c, 860, 560, 90, RED, 10, .95); text(d, "NO SIM", 860, 560, 40, PAPER)
    # SIM slides in from the right into the tray slot
    if t3 > 0:
        sim(c, 640 + 190 + 300 * (1 - ins), 995, .5, rot=1.5708 * (1 - ins), a=1 - seg(t3, .9, 1.0))
    if found > 0:
        burst(c, 640, 900, 90 * eob(found), GRN, 12, 1.0)
        line(c, [(600, 900), (632, 932), (690, 868)], PAPER, 14, found)

def s3_mask(c, d, t, D, G):
    """a number tied to its SIM by a thread; scissors cut it; a mask drops over the number"""
    cut = seg(t, .55, .8); mk = seg(t, .9, 1.6)
    sim(c, 540, 470, 1.25, rot=-.08)
    # thread from SIM to tag
    sway = 30 * math.sin(t * 3)
    if cut < 1:
        line(c, [(540, 580), (540 + sway, 700), (540, 860)], GOLD, 8)
    else:
        line(c, [(540, 580), (540 + sway * .3, 650 + 40 * eo(seg(t, .8, 1.4)))], GOLD, 8)
        line(c, [(540, 860), (540 - sway * .3, 790 - 30 * eo(seg(t, .8, 1.4)))], GOLD, 8)
    # scissors
    sx = 900 - 360 * eo(seg(t, .1, .55)); op = .5 * abs(math.sin(t * 9)) if cut < 1 else .05
    c.save(); c.translate(sx, 720); c.scale(1.5, 1.5)
    for sgn in (-1, 1):
        c.save(); c.rotate(sgn * op); box(c, 0, -8, 170, 16, GREY, 6, lw=4); dot(c, 200, sgn * 26, 30, RED, outline=OUT, lw=5); dot(c, 200, sgn * 26, 14, BODY); c.restore()
    c.restore()
    if .5 < t < .95: burst(c, 540, 720, 60, GOLD, 10, 1 - seg(t, .8, .95))
    number_tag(c, d, 540, 960, 1.0, masked=mk)
    if mk > .9:
        text(d, "WHO?", 540, 1180, 92, RED, seg(t, 1.6, 1.9))

def s4_pull(c, d, t, D, G):
    """line 5: hand pulls the SIM out and drops it; line 6: the account flies away on the map"""
    t6 = t - lt(6, t, G)
    if t6 < 0:
        p = seg(t, .2, 1.6)
        scr = phone(c, 430, 860, 1.0, tray=eo(seg(p, .2, .5)))
        chat_header(c, d, scr, 1.0); bubbles(c, scr, 1.0, t, 2 + t * 1.5)
        pull = eo(seg(p, .2, .5)); drop = seg(p, .55, 1)
        tipx = 430 + 190 + 170 * pull + 40
        sx = tipx - 20 + 120 * drop; sy = 955 + 330 * drop ** 2
        hx = tipx + 40 * drop; hy = 955 - 140 * drop
        sim(c, sx, sy, .5, rot=drop * 3)
        hand(c, hx, hy, 1.0, pinch=1 - drop * .8)
        # bin
        box(c, 700, 1180, 210, 120, BODY2, 14); box(c, 685, 1160, 240, 34, GREY, 10)
        if drop > .95: text(d, "SIM GONE", 805, 1110, 46, RED, seg(p, .95, 1))
    else:
        p = seg(t6, 0, max(1.0, D - (t - t6) - .3))
        c.save(); c.rectangle(0, 330, W, 960); c.clip()
        draw_motion(c, "world_route", 540, 800, 1.35, p, t, PAL, start="Mumbai", end="Dubai")
        c.restore()
        rr(c, 0, 330, W, 960, 0); stroke(c, OUT, 8)
        # the account rides along as a little phone with live bubbles
        u = eio(seg(p, .1, .85))
        px = 300 + 480 * u; py = 820 - 220 * math.sin(math.pi * u)
        c.save(); c.translate(px, py); c.scale(.32, .32); phone(c, 0, 0, 1.0); c.restore()
        for k in range(2):
            v = (t * 1.4 + k / 2) % 1
            box(c, px + 40 + 30 * v, py - 140 - 70 * v, 90, 44, BUB, 16, 1 - v, lw=3)
        pill(c, d, "ACCOUNT STILL ON", 540, 420, 50, OUT, GOLD)

def s5_call(c, d, t, D, G):
    """the person being called sees an Indian number in costume after costume, then money flies"""
    who = cast(TITLE, 1)
    draw_character(c, 220, 1300, 1.9, t, who, pose="phone", mood="worried" if t > 1.2 else "calm", facing=1)
    p = seg(t, 0, D)
    if p < .62:
        scr = phone(c, 690, 840, 1.15, glow=RED if int(t * 4) % 2 else None)
        x, y, w, h = scr
        sh = 6 * math.sin(t * 50)
        text(d, "CALLING...", 690 + sh, y + 100, 44, OUT)
        text(d, "+91 98XXX XXXXX", 690 + sh, y + 175, 42, OUT)
        k = min(2, int(seg(t, .3, D * .62) * 3)); u = (seg(t, .3, D * .62) * 3) % 1
        icon_y = 840 + 20; sc = eob(min(1, u * 4))
        c.save(); c.translate(690, icon_y); c.scale(sc * 1.25, sc * 1.25)
        if k == 0:     # police cap
            c.new_path(); c.move_to(-110, 10); c.curve_to(-100, -90, 100, -90, 110, 10); c.close_path(); c.set_source_rgb(.15, .22, .45); c.fill_preserve(); stroke(c, OUT, 5)
            box(c, -125, 0, 250, 40, (.10, .12, .20), 12, lw=5); burst(c, 0, -40, 26, GOLD, 5, 1)
        elif k == 1:   # bank building
            c.new_path(); c.move_to(-120, -30); c.line_to(0, -100); c.line_to(120, -30); c.close_path(); c.set_source_rgb(*PAPER); c.fill_preserve(); stroke(c, OUT, 5)
            for j in range(4): box(c, -100 + j * 56, -20, 32, 100, PAPER, 4, lw=4)
            box(c, -130, 80, 260, 26, PAPER, 4, lw=4)
        else:          # courier box
            box(c, -110, -70, 220, 160, (.80, .60, .36), 10); line(c, [(-110, -20), (110, -20)], (.55, .38, .20), 10); line(c, [(0, -70), (0, -20)], (.55, .38, .20), 10)
        c.restore()
        names = ("POLICE?", "BANK?", "DELIVERY?")
        text(d, names[k], 690, 1110, 60, RED)
    else:
        draw_motion(c, "phone_trap", 700, 840, 1.3, seg(p, .62, 1.0) * .8 + .2, t, PAL)

def s6_gap(c, d, t, D, G):
    """banking and UPI tiles lock shut with a SIM key; the chat tile has no lock and coins leak through"""
    t9 = t - lt(9, t, G)
    tiles = [("BANK", BLUE, 170), ("UPI", GOLD, 480), ("CHAT", GRN, 790)]
    line(c, [(40, 1010), (1040, 1010)], GREY, 14)
    for i, (lab, col, x) in enumerate(tiles):
        box(c, x - 150, 600, 300, 300, col, 50)
        text(d, lab, x, 750, 70, OUT)
        if i < 2:
            k = seg(t, .3 + i * .55, .8 + i * .55)
            # SIM key flies in, padlock shackle snaps shut
            if k < 1: sim(c, x + 200 * (1 - eo(k)), 930 - 120 * (1 - eo(k)), .38, rot=1.2 * (1 - k))
            sh = 30 * (1 - eob(seg(k, .7, 1)))
            c.new_path(); c.arc(x, 920 - sh, 42, math.pi, 2 * math.pi); stroke(c, GREY, 16)
            box(c, x - 62, 912, 124, 96, GOLD if k >= 1 else GREY, 14)
            if k >= 1: line(c, [(x - 22, 960), (x - 4, 978), (x + 26, 942)], OUT, 8)
        else:
            gap = seg(t9, 0, .5)
            # no lock: broken fence gap
            line(c, [(670, 1010), (910, 1010)], BG['base'], 18)
            if gap > 0:
                c.save(); c.rectangle(610, 1000, 380, 330); c.clip()
                draw_motion(c, "torn_pocket", 790, 1110, .62, .2 + .8 * seg(t9, 0, 1.6), t, PAL)
                c.restore()
                pill(c, d, "CHECKED ONCE", 790, 500, 50, PAPER, RED, gap)

def s7_loss(c, d, t, D, G):
    """a big sack of money deflates through a gap while the 2024 loss counter rolls"""
    p = seg(t, .2, D - .4)
    sq = 1 - .45 * eio(p)
    c.save(); c.translate(540, 1250); c.scale(1.35, 1.35)
    c.new_path(); c.move_to(-300 * (2 - sq) / 1.5, 0); c.curve_to(-360, -420 * sq, 360, -420 * sq, 300 * (2 - sq) / 1.5, 0); c.close_path()
    c.set_source_rgb(.72, .56, .34); c.fill_preserve(); stroke(c, OUT, 7)
    box(c, -70, -470 * sq - 10, 140, 60, (.60, .45, .26), 16)
    c.restore()
    text(d, "₹", 540, 1250 - 280 * sq, 220 * (.7 + .3 * sq), OUT)
    # notes streaming out of a slit to the right and away
    for k in range(10):
        u = ((t * 1.2 + k * .1) % 1)
        if p > .02:
            x = 860 + 220 * u; y = 1050 - 420 * u + 60 * math.sin(u * 7 + k)
            c.save(); c.translate(x, y); c.rotate(u * 5 + k)
            box(c, -46, -24, 92, 48, (.70, .80, .66), 6, 1 - u, lw=3); c.restore()
    # counter
    val = 22800 * eo(seg(t, .3, min(D - .3, 2.6)))
    s = f"₹{int(round(val / 100.0) * 100):,}{'+' if val >= 22799 else ''} crore"
    box(c, 140, 300, 800, 190, PAPER, 34)
    text(d, s, 540, 395, 96, RED)
    text(d, "2024 cyber fraud losses (Govt)", 540, 545, 44, INK)

def s8_stages(c, d, t, D, G):
    """an older account on a belt passes three gates, one at a time"""
    p = seg(t, 0, D - .2); belt = 1150
    box(c, 30, belt, 940, 40, BODY2, 20); [dot(c, 70 + k * 120, belt + 20, 12, GREY) for k in range(8)]
    gates = [(200, BLUE, "ADD YOUR SIM"), (500, GOLD, "SOME LIMITS"), (800, RED, "LOGGED OUT")]
    px = 50 + 770 * eio(p)
    for i, (gx, col, lab) in enumerate(gates):
        on = abs(px - gx) < 150
        box(c, gx - 110, 560, 24, belt - 560, col, 8); box(c, gx + 86, 560, 24, belt - 560, col, 8)
        box(c, gx - 120, 540, 240, 50, col, 16)
        dot(c, gx, 650, 34 if on else 26, col if on else BODY2, outline=OUT, lw=5)
        if on: pill(c, d, lab, gx, 470, 46, OUT, col)
    c.save(); c.translate(px, belt - 200); c.scale(.5, .5); phone(c, 0, 0, 1.0); c.restore()
    text(d, "STEP 1", 200, 1240, 40, INK, .9); text(d, "STEP 2", 500, 1240, 40, INK, .9); text(d, "LAST", 800, 1240, 40, INK, .9)
    if px > 650: text(d, "after enough chances", 680, 1300, 42, MUTED)

def s9_close(c, d, t, D, G):
    """the SIM sits inside the phone; a thread runs from it to a real person; the mask falls off the number"""
    t13 = t - lt(13, t, G)
    who = cast(TITLE, 3)
    scr = phone(c, 330, 940, .8, glow=GRN)
    chat_header(c, d, scr, .8); bubbles(c, scr, .8, t, 4)
    # SIM shown inside via an x-ray circle
    dot(c, 330, 1070, 95, (.10, .14, .22), .9, outline=SKY, lw=6)
    sim(c, 330, 1070, .7)
    draw_character(c, 820, 1300, 1.6, t, who, pose="idle", mood="happy")
    th = eio(seg(t, .3, 1.2))
    pts = [(330 + (820 - 330) * th * k / 20, 1070 - 300 * math.sin(math.pi * th * k / 20) + 40 * (th * k / 20)) for k in range(21)]
    line(c, pts, GOLD, 9)
    if th >= 1: burst(c, 820, 1110, 46, GOLD, 8, .9, rot=t)
    # mask falls off the number tag above
    mf = seg(t, 1.0, 1.8)
    box(c, 210, 260, 660, 130, PAPER, 30)
    text(d, "+91 98XXX XXXXX", 540, 325, 60, OUT, seg(mf, .3, 1))
    if mf < 1:
        c.save(); c.translate(540, 325 + 700 * mf ** 2); c.rotate(mf * 2)
        c.new_path(); c.move_to(-260, -30); c.curve_to(-140, -80, 140, -80, 260, -30); c.line_to(240, 40); c.curve_to(100, 80, -100, 80, -240, 40); c.close_path()
        c.set_source_rgba(.08, .08, .12, 1 - mf); c.fill(); c.restore()
    if t13 > 0:
        pill(c, d, "SIM INSIDE = REAL PERSON", 540, 500, 52, OUT, GRN, seg(t13, 0, .4))

SCENE_FNS = [s1_hook, s2_jan, s3_mask, s4_pull, s5_call, s6_gap, s7_loss, s8_stages, s9_close]

def frame(G):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    draw_background(c, W, H, BG)
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(over)
    for i, fn in enumerate(SCENE_FNS):
        s, e = scene_span(i)
        if s <= G < e or (i == len(SCENE_FNS) - 1 and G >= e):
            t = G - s; D = e - s
            z = 1 + .04 * clamp(t / D)
            c.save(); c.translate(W / 2, H * .45); c.scale(z, z); c.translate(-W / 2, -H * .45)
            fn(c, d, t, D, G); c.restore()
            if i > 0 and t < .18:
                a = 1 - t / .18; c.set_source_rgba(*BG['base'], a); c.rectangle(0, 0, W, H); c.fill()
            break
    caption(d, G)
    buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].copy()
    return Image.alpha_composite(Image.fromarray(buf).convert("RGBA"), over).convert("RGB")

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'frames':
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        which = [int(a) - 1 for a in sys.argv[3:]] or range(len(SCENE_FNS))
        for i in which:
            s, e = scene_span(i)
            for tag, G in (('a', s + .25 if i else 0.0), ('b', (s + e) / 2), ('c', e - .1)):
                frame(G).save(f"{out}/s{i + 1}{tag}.png")
        print('frames ok')
    elif mode == 'at':
        frame(float(sys.argv[2])).save(sys.argv[3])
    elif mode == 'video':
        out = sys.argv[2]; n = int(math.ceil(T['total'] * FPS))
        lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for k in range(lo, min(hi, n)):
            p.stdin.write(np.asarray(frame(k / FPS)).tobytes())
        p.stdin.close(); p.wait(); print('video ok', out)
