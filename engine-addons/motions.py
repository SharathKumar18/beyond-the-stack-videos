"""
v5.4 motion collection: ready money animations to choose from, adapt and combine.

  draw_motion(ctx, "torn_pocket", x, y, scale, p, t, pal)   # p = 0..1 through the action, t = seconds
  pick_motions(text, n, recent)                              # names that fit the line, not used recently

Each one fills about a 600 x 600 box centred on (x, y) at scale 1. pal = palette(style, is_dark).
They are starting points: change the objects, amounts, speed and camera to fit the topic.
"""
CHECKS = """PRODUCTION CHECKS (from the review of the 23 Dec 2026 videos)
1. Captions: use draw_caption(). It wraps, and lights the words in reading order across both lines. The W1 long video lit both lines together.
2. draw_caption() returns its box. No object, wheel, foot or label may touch that box: pass your object boxes to clear_of().
3. Centre a row of objects on the frame. W1 had four coins on the left and an empty right side.
4. Main object at least 40% of the height; carry floor, wall or scenery down behind the caption so the lower part is not blank.
5. No scene holds still for more than 2 s, the last scene included. Finish within 0.5 s of the last word (D1 ended with 1.6 s of silence).
6. Thumbnail: nothing on top of the letters, and 5% clear space around them. W1 had a coin on the question mark.
7. Use a new example name each time. "Ravi" was in both 23 Dec videos.
8. Charts: keep the names under the bars above the caption box, and never run a guide line through a number. W2 (24 Dec) did both.
9. A scene shows its object from its first second. W2 had a spoken line over an empty background, before the full-year chart.
10. When one title fades into the next, clear the old one first, so two texts never sit on top of each other."""
print(CHECKS)
import math
import random
from typing import Dict, List, Sequence

from .primitives import clamp, draw_gear, ease_in_out_cubic as eio, ease_out_back as eob, ease_out_cubic as eo, rounded_rect_path as rr

TAU = 2 * math.pi
GOLD, GOLD2, PAPER, INK = (.98, .78, .28), (.80, .56, .12), (.995, .985, .95), (.10, .12, .15)
RED, GRN = (.93, .34, .31), (.22, .70, .48)


def palette(style=None, is_dark=True) -> Dict:
    a = style.accents if style else ((.25, .45, .85), (.55, .40, .75), (.95, .6, .2), (.2, .65, .6))
    return dict(a=a[0], b=a[1], c=a[2], d=a[3], ink=(.95, .97, .97) if is_dark else INK, glass=(1, 1, 1, .16) if is_dark else (.45, .58, .68, .22),
                line=(.80, .86, .88) if is_dark else (.30, .36, .42), steel=(.45, .55, .60))


def seg(p, a, b): return clamp((p - a) / (b - a))
def _f(c, col, a=1.0): c.set_source_rgba(*col[:3], col[3] if len(col) > 3 else a); c.fill()
def _box(c, x, y, w, h, col, r=8, a=1.0):
    rr(c, x, y, w, h, max(.1, min(r, w / 2, h / 2))); c.set_source_rgba(*col[:3], col[3] if len(col) > 3 else a)
    if col is PAPER and min(w, h) > 40: c.fill_preserve(); c.set_source_rgba(.62, .60, .54, .8 * a); c.set_line_width(3); c.stroke()   # visible on light backgrounds
    else: c.fill()
def _dot(c, x, y, r, col, a=1.0): c.new_path(); c.arc(x, y, max(.1, r), 0, TAU); _f(c, col, a)
def _line(c, pts, col, w, a=1.0):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]
    c.set_line_cap(1); c.set_line_join(1); c.set_line_width(w); c.set_source_rgba(*col[:3], a); c.stroke()
def dark(col, k=.74): return tuple(v * k for v in col[:3])


def text(c, s, x, y, size, col, a=1.0):
    c.save(); c.select_font_face("Noto Sans", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e.width / 2 - e.x_bearing, y + size * .36); c.set_source_rgba(*col[:3], a); c.show_text(s); c.new_path(); c.restore()


def coin(c, x, y, r=26, spin=0.0):
    c.save(); c.translate(x, y); c.scale(max(.14, abs(math.cos(spin))), 1); _dot(c, 0, 0, r, GOLD2); _dot(c, 0, 0, r * .84, GOLD); text(c, "₹", 0, 0, r * 1.1, (.52, .34, .05)); c.restore()


def note(c, x, y, w=170, rot=0.0, col=(.52, .74, .62), label="₹500"):
    h = w * .46; c.save(); c.translate(x, y); c.rotate(rot); _box(c, -w / 2, -h / 2, w, h, col, 8); rr(c, -w / 2 + 7, -h / 2 + 7, w - 14, h - 14, 5)
    c.set_source_rgb(*dark(col)); c.set_line_width(3); c.stroke(); text(c, label, 0, 0, h * .46, dark(col, .42)); c.restore()


# --- saving, spending, leaking ------------------------------------------------
def wallet_fill(c, p, t, pal):
    lea, lea2 = (.52, .32, .20), (.40, .24, .15); _box(c, -230, -90, 460, 300, lea2, 34); n = 6
    for k in range(n):
        u = eio(seg(p, k * .14, k * .14 + .22))
        if u > 0: note(c, -90 + k * 34, -330 + 235 * u - k * 5, 230, .10 * (1 - u) + (k - 3) * .03, ((.52, .74, .62), (.80, .70, .52), (.62, .66, .84))[k % 3], ("₹500", "₹200", "₹100")[k % 3])
    puff = 12 * p; _box(c, -240 - puff, -40, 480 + 2 * puff, 260, lea, 38); rr(c, -222 - puff, -22, 444 + 2 * puff, 224, 28); c.set_source_rgb(.78, .58, .40); c.set_line_width(4); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
    _box(c, 130, 50, 130 + puff, 80, lea2, 30); _dot(c, 176, 90, 17, GOLD)
def torn_pocket(c, p, t, pal):
    den, den2 = (.24, .38, .60), (.17, .28, .46); _box(c, -260, -270, 520, 500, den2, 20); _box(c, -260, -270, 520, 60, dark(den2, .8), 10)
    c.new_path(); c.move_to(-175, -170); c.line_to(175, -170); c.line_to(175, 120); c.line_to(0, 190); c.line_to(-175, 120); c.close_path(); _f(c, den); left = int(9 * (1 - p) + .99)
    for k in range(left): coin(c, -128 + (k % 5) * 64, -178 - (k // 5) * 34, 32, .25)
    c.new_path(); c.move_to(-175, -160); c.line_to(175, -160); c.line_to(175, 120); c.line_to(0, 190); c.line_to(-175, 120); c.close_path(); _f(c, den)
    for q in (((-160, -145), (160, -145)), ((-160, -145), (-160, 112)), ((160, -145), (160, 112))): c.set_dash([15, 11]); _line(c, q, (.95, .72, .35), 5); c.set_dash([])
    c.new_path(); c.move_to(-46, 140); c.line_to(-20, 118); c.line_to(6, 142); c.line_to(34, 116); c.line_to(52, 150); c.line_to(8, 178); c.close_path(); _f(c, (.06, .08, .14))
    if p < .98: [coin(c, 4 + 26 * math.sin(j * 2), 160 + 170 * ((t * 1.3 + j / 3) % 1) ** 2, 27, t * 8 + j) for j in range(3)]
def salary_to_envelopes(c, p, t, pal):
    left = 9 - int(9 * p); [note(c, (k % 2) * 6 - 3, -150 - k * 15, 230, .02 * (k % 3 - 1)) for k in range(left)]
    for k, (x, col) in enumerate(((-200, pal["a"]), (0, pal["c"]), (200, pal["d"]))):
        n = (4, 3, 2)[k]; st = (0, 4, 7)[k]; _box(c, x - 88, 110, 176, 130, dark(col, .7), 10)
        for j in range(n):
            u = eio(clamp(p * 9 - st - j))
            if u > 0: note(c, x * u, -200 + 300 * u - 110 * math.sin(math.pi * u) - (j * 13) * u, 150 + 60 * (1 - u), .2 * math.sin(u * 6.28))
        _box(c, x - 88, 130, 176, 120, col, 10); c.new_path(); c.move_to(x - 88, 132); c.line_to(x, 196); c.line_to(x + 88, 132); c.set_source_rgb(*dark(col, .78)); c.set_line_width(7); c.stroke()
def jar_vs_time(c, p, t, pal):
    _box(c, -120, -120, 240, 330, pal["glass"], 46); _box(c, -96, -160, 192, 46, pal["steel"], 12); n = int(28 * p); r = random.Random(2)
    for i in range(n): coin(c, -84 + (i % 5) * 42 + r.uniform(-6, 6), 180 - (i // 5) * 40, 24, .3)
    if p < .98: u = (28 * p) % 1; coin(c, 0, -300 + 200 * u, 26, t * 8)
    rr(c, -120, -120, 240, 330, 46); c.set_source_rgb(*pal["line"]); c.set_line_width(8); c.stroke()
def piggy_shake(c, p, t, pal):
    a = math.sin(t * 22) * .07 * (p < .7); c.save(); c.rotate(a); pink = (.95, .62, .66); c.save(); c.scale(1.3, 1); _dot(c, 0, 0, 150, pink); c.restore()
    for x in (-110, 80): _box(c, x, 110, 46, 80, dark(pink, .85), 12)
    _dot(c, 190, -10, 48, dark(pink, .9)); _dot(c, 176, -12, 8, INK); _dot(c, 204, -12, 8, INK); _dot(c, 120, -58, 11, INK); _box(c, -40, -158, 90, 14, INK, 7); c.move_to(60, -120); c.line_to(120, -190); c.line_to(132, -100); _f(c, dark(pink, .88)); c.restore()
    for k in range(5):
        u = seg(p, .1 + k * .15, .3 + k * .15)
        if 0 < u < 1: coin(c, -170 + 175 * u, -300 + 150 * u + (-90 * math.sin(u * math.pi)), 28, t * 8)
def shrinking_basket(c, p, t, pal):
    items = [(-120, -70, RED), (-50, -110, pal["a"]), (30, -85, GRN), (100, -110, GOLD), (-85, -165, pal["d"]), (60, -175, pal["b"]), (-10, -190, pal["c"])]
    for i, (x, y, col) in enumerate(reversed(items)):
        u = seg(p, .08 + i * .12, .22 + i * .12)
        if u < 1: c.save(); c.translate(x, y - 260 * u * u); c.rotate(u * 2); _box(c, -36, -48, 72, 96, col, 12, 1 - u); _box(c, -36, -22, 72, 26, PAPER, 2, .8 * (1 - u)); c.restore()
    c.new_path(); c.move_to(-200, -30); c.line_to(200, -30); c.line_to(150, 180); c.line_to(-150, 180); c.close_path(); _f(c, (.80, .58, .34))
    for k in range(-3, 4): _line(c, [(k * 52, -26), (k * 40, 176)], (.62, .43, .24), 7)
    _box(c, -216, -50, 432, 34, (.62, .43, .24), 12); note(c, 0, 245, 170, label="₹500")


# --- loans, interest, growth ----------------------------------------------------
def _stack(c, x, base, n, w, h, col):
    y = base
    for i in range(int(n)): _box(c, x - w / 2, y - h + 2, w, h - 2, col, 5); _box(c, x - w / 2, y - 7, w, 7, dark(col), 3); y -= h
    f = n - int(n)
    if f > .05: _box(c, x - w / 2, y - h * f, w, h * f, col, 4); y -= h * f
    return y
def interest_tap(c, p, t, pal):
    n = 6 + 6 * p; y = _stack(c, 60, 270, 6, 250, 34, PAPER); y = _stack(c, 60, y, n - 6, 250, 34, RED)
    _box(c, -300, -292, 380, 50, pal["steel"], 6); _box(c, 34, -292, 54, 84, pal["steel"], 6); _box(c, 20, -214, 82, 22, dark(pal["steel"]), 6)
    c.save(); c.translate(-90, -292); c.rotate(t * 1.5); [(_line(c, [(0, 0), (34 * math.cos(k * TAU / 4), 34 * math.sin(k * TAU / 4))], RED, 14)) for k in range(4)]; c.restore()
    if p < .98: _box(c, 50, -192, 22, y + 192, RED, 4); [_dot(c, 61 + 44 * math.sin(k * 2 + t * 9), y - 8 - 20 * abs(math.sin(t * 13 + k)), 8, RED) for k in range(4)]
def payments_lift(c, p, t, pal):
    k = 6; i = min(k - 1, int(p * k)); u = p * k - i if p < 1 else 1; q = eio(seg(u, .1, .9)); a = _stack(c, -150, 270, 13 - i - 1, 220, 34, PAPER); b = _stack(c, 150, 270, i, 220, 34, GRN)
    c.save(); c.translate(-150 + 300 * q, a + (b - a) * q - 150 * math.sin(math.pi * q) - 17); c.rotate(.25 * math.sin(math.pi * q)); _box(c, -110, -17, 220, 34, GRN if q > .5 else PAPER, 5); c.restore()
def splitter_machine(c, p, t, pal):
    a = eio(seg(p, 0, .35)); b = eio(seg(p, .4, .8))
    if a < 1: c.save(); c.rectangle(-400, -400, 800, 260); c.clip(); note(c, 0, -330 + 220 * a, 230); c.restore()
    for s in (-1, 1): _line(c, [(s * 50, 60), (s * 170, 170)], pal["steel"], 84)
    if 0 < b < 1: _box(c, -60 - 190 * b, 60 + 200 * b, 120, 62, RED, 6); _box(c, 20 + 150 * b, 60 + 200 * b, 56, 62, GRN, 6)
    _box(c, -230, -150, 460, 230, pal["b"], 30); _box(c, -200, -160, 400, 24, INK, 10); _box(c, -196, -112, 392, 140, (.12, .13, .20), 20)
    for k in range(3): draw_gear(c, -118 + k * 118, -42, 62, 11, t * 4 * (-1) ** k, GOLD if k != 1 else (.8, .84, .88), hole_r=19)
def snowball(c, p, t, pal):
    c.new_path(); c.move_to(-300, -140); c.line_to(300, 210); c.line_to(300, 290); c.line_to(-300, 290); c.close_path(); _f(c, pal["steel"], .55); r = 28 + 105 * p; x = -250 + 430 * p; y = -140 + (x + 300) * .583 - r * 1.12
    c.save(); c.translate(x, y); c.rotate(p * 9); _dot(c, 0, 0, r, PAPER); [_line(c, [(r * .72 * math.cos(k), r * .72 * math.sin(k)), (r * .45 * math.cos(k + .7), r * .45 * math.sin(k + .7))], (.80, .82, .84), 7) for k in range(6)]; c.restore(); text(c, "₹", x, y, r * 1.05, RED)
def money_plant(c, p, t, pal):
    h = 330 * eo(p); sw = 10 * math.sin(t * 1.6); c.new_path(); c.move_to(-90, 150); c.line_to(90, 150); c.line_to(66, 290); c.line_to(-66, 290); c.close_path(); _f(c, (.76, .42, .28)); _box(c, -102, 130, 204, 36, (.66, .35, .23), 8); _line(c, [(0, 130), (sw * .4, 130 - h * .5), (sw, 130 - h)], (.25, .55, .32), 13)
    for k in range(7):
        u = eob(seg(p, .15 + k * .11, .3 + k * .11)); yy = 130 - h * (.25 + k * .11); s = -1 if k % 2 else 1; xx = sw * (.25 + k * .11)
        if u > .02: _line(c, [(xx, yy), (xx + s * 66 * u, yy - 30 * u)], (.25, .55, .32), 8); coin(c, xx + s * 86 * u, yy - 42 * u, 29 * clamp(u), .25 * math.sin(t * 2 + k))
def dominoes(c, p, t, pal):
    _box(c, -300, 170, 600, 14, pal["line"], 4)
    for k in range(7):
        u = eio(seg(p, .05 + k * .11, .25 + k * .11)); c.save(); c.translate(-250 + k * 78, 170); c.rotate(1.12 * u if k < 6 else 1.45 * u); _box(c, -17, -200, 34, 200, (pal["a"], pal["c"], pal["d"])[k % 3] if u < .5 else RED, 6); [_dot(c, 0, -160 + j * 60, 7, PAPER) for j in range(3)]; c.restore()
def rope_pull(c, p, t, pal):
    x = 120 * math.sin(t * 2.2) * (1 - p) - 190 * eio(p); _line(c, [(-300, 0), (300, 0)], (.78, .62, .40), 16); [_line(c, [(k * 40 + (x % 40) - 20, -7), (k * 40 + (x % 40) - 6, 7)], (.60, .45, .26), 4) for k in range(-6, 7)]
    _dot(c, x, 0, 56, RED); text(c, "₹", x, 0, 62, PAPER); _box(c, -305, -120, 60, 240, pal["steel"], 10); _box(c, 245, -120, 60, 240, pal["a"], 10); _line(c, [(0, 80), (0, 130)], pal["line"], 8)


# --- comparing, deciding, time ----------------------------------------------------
def balance_tip(c, p, t, pal):
    a = .30 * eob(p) + .03 * math.sin(t * 2) * (1 - p); _box(c, -14, -170, 28, 400, pal["steel"], 8); _box(c, -130, 220, 260, 30, pal["steel"], 10); c.save(); c.translate(0, -170)
    lx, ly, rx, ry = -230 * math.cos(a), 230 * math.sin(a), 230 * math.cos(a), -230 * math.sin(a); lx, ly, rx, ry = lx, -ly, rx, -ry; _line(c, [(lx, ly), (rx, ry)], pal["line"], 16); _dot(c, 0, 0, 22, GOLD)
    for x, y, col, n in ((lx, ly, pal["a"], 2), (rx, ry, RED, 2 + int(4 * p))):
        _line(c, [(x, y), (x - 80, y + 150)], pal["line"], 4); _line(c, [(x, y), (x + 80, y + 150)], pal["line"], 4); _box(c, x - 100, y + 148, 200, 20, pal["line"], 10); [_box(c, x - 50, y + 148 - 32 * (k + 1), 100, 30, col, 5) for k in range(n)]
    c.restore()
def hourglass(c, p, t, pal):
    c.save(); g = pal["line"]
    for s in (1, -1): c.new_path(); c.move_to(-140, -s * 230); c.line_to(140, -s * 230); c.line_to(12, 0); c.line_to(-12, 0); c.close_path(); _f(c, pal["glass"])
    q = 1 - p; h = 200 * math.sqrt(max(0, q)); c.new_path(); c.move_to(0, 0); c.line_to(-128 * h / 215, -h); c.line_to(128 * h / 215, -h); c.close_path(); _f(c, GOLD); h2 = 150 * math.sqrt(p); c.new_path(); c.move_to(-134 * min(1, p * 3), 226); c.line_to(134 * min(1, p * 3), 226); c.line_to(0, 226 - h2); c.close_path(); _f(c, GOLD)
    if p < .98: [_dot(c, 2 * math.sin(k), ((t * 300 + k * 28) % max(20, 220 - h2)), 6, GOLD) for k in range(8)]
    for s in (-1, 1): _box(c, -170, s * 245 - 16, 340, 32, (.60, .42, .26), 8); _line(c, [(s * 150, -230), (s * 150, 230)], (.60, .42, .26), 12)
    c.restore()
def calendar_flip(c, p, t, pal):
    M = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(); k = min(11, int(p * 12)); u = p * 12 - k; _box(c, -190, -170, 380, 380, dark(PAPER, .8), 26); _box(c, -200, -185, 380, 380, PAPER, 26); text(c, M[k], -10, 60, 130, INK)
    if u < .4 and k: c.save(); c.translate(0, -90); c.scale(1, 1 - u / .4); _box(c, -200, 0, 380, 285, dark(PAPER, .93), 20); text(c, M[k - 1], -10, 150, 130, INK); c.restore()
    _box(c, -200, -185, 380, 100, RED, 26); [_box(c, x, -215, 22, 66, pal["steel"], 10) for x in (-120, 80)]
def two_roads(c, p, t, pal):
    for s, col, top in ((-1, pal["a"], .55), (1, GRN, 1.0)):
        pts = [(0, 280), (0, 120)] + [(s * 210 * math.sin(k / 12 * math.pi / 2), 120 - 380 * top * (k / 12) ** 1.1) for k in range(13)]; _line(c, pts, pal["steel"], 74, .55); u = clamp(p * 1.1) * (len(pts) - 1); i = min(int(u), len(pts) - 2); f = u - i; x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f; [coin(c, x, y - j * 15, 32, .2) for j in range(1 + int((2 if s < 0 else 5) * p))]


# --- documents, phones, rules, protection -------------------------------------------
def receipt_print(c, p, t, pal):
    L = 470 * p; c.save(); c.rectangle(-300, -170, 600, 520); c.clip(); _box(c, -130, -180, 260, L + 10, PAPER, 2)
    for k in range(9):
        y = -180 + L - 40 - k * 48
        if y > -170: _box(c, -104, y, 90 + (k * 37 % 50), 13, (.74, .74, .72), 5); _box(c, 52, y, 52, 13, RED if k % 4 == 0 else (.55, .56, .58), 5)
    [(c.move_to(-130 + k * 26, -171 + L), c.line_to(-117 + k * 26, -157 + L), c.line_to(-104 + k * 26, -171 + L), _f(c, PAPER)) for k in range(10)]; c.restore()
    _box(c, -190, -290, 380, 130, pal["b"], 24); _box(c, -150, -178, 300, 16, INK, 7); _dot(c, 146, -250, 11, GRN if int(t * 6) % 2 else (.2, .3, .25))
def phone_trap(c, p, t, pal):
    sh = 7 * math.sin(t * 60) * (.18 < p < .34); c.save(); c.translate(sh, 0); _box(c, -150, -290, 300, 580, (.06, .07, .10), 40); _box(c, -134, -272, 268, 544, (.93, .95, .96), 28); _box(c, -46, -262, 92, 18, (.06, .07, .10), 9); u = eob(seg(p, .15, .32))
    if u > .02: c.save(); c.translate(0, -130); c.scale(u, u); _box(c, -112, -60, 224, 130, (.82, .92, .86), 20); [_box(c, -90, -36 + k * 32, (170, 140, 90)[k], 14, (.35, .45, .42), 6) for k in range(3)]; c.restore()
    v = seg(p, .45, .65)
    if v: _box(c, -112, 60, 224, 70, RED if int(t * 5) % 2 else dark(RED, .85), 18, v); text(c, "PAY", 0, 95, 40, PAPER, v)
    w = seg(p, .7, .95)
    for k in range(4):
        q = clamp(w * 1.5 - k * .16)
        if 0 < q < 1: note(c, 230 * q, 20 - 230 * q - 20 * k, 110, .5 * q)
    c.restore()
def magnify_line(c, p, t, pal):
    _box(c, -200, -290, 400, 560, PAPER, 8); _box(c, -200, -290, 400, 66, pal["a"], 8); [_box(c, -170, -190 + k * 52, 180 + (k * 53 % 120), 15, (.78, .78, .76), 6) for k in range(8)]; q = eio(p); y = -180 + 262 * q; hot = seg(p, .75, .95)
    if hot: _box(c, -184, 58, 368, 48, GOLD, 8, .85 * hot); _box(c, -170, 74, 290, 15, RED, 6)
    x = 60 + 60 * math.sin(p * 7); _line(c, [(x + 78, y + 78), (x + 170, y + 170)], (.38, .25, .17), 30); _dot(c, x, y, 105, (1, 1, 1), .22); c.new_path(); c.arc(x, y, 105, 0, TAU); c.set_source_rgb(.82, .86, .88); c.set_line_width(18); c.stroke()
def stamp_reject(c, p, t, pal, ok=False):
    _box(c, -190, -250, 380, 500, PAPER, 8); [_box(c, -156, -200 + k * 50, 200 + (k * 67 % 110), 15, (.78, .78, .76), 6) for k in range(8)]; col = GRN if ok else RED; hit = p > .45; y = -420 + 440 * seg(p, .25, .45) ** 2 if not hit else 20 - 420 * eo(seg(p, .52, .85))
    if hit: c.save(); c.translate(0, 60); c.rotate(-.2); rr(c, -150, -52, 300, 104, 14); c.set_source_rgb(*col); c.set_line_width(12); c.stroke(); text(c, "APPROVED" if ok else "REJECTED", 0, 0, 50, col); c.restore()
    if y > -400: _box(c, -110, y - 10, 220, 50, (.55, .34, .20), 10); _box(c, -34, y - 130, 68, 130, (.66, .42, .25), 26)
def padlock_years(c, p, t, pal):
    k = eob(seg(p, 0, .25)); c.new_path(); c.arc(0, -60 - 60 * (1 - k), 100, math.pi, TAU); c.line_to(100, 0 - 60 * (1 - k)); c.move_to(-100, -60 - 60 * (1 - k)); c.line_to(-100, 10); c.set_source_rgb(*pal["line"]); c.set_line_width(38); c.stroke(); _box(c, -160, -20, 320, 250, GOLD, 34); _dot(c, 0, 80, 30, INK); _box(c, -12, 80, 24, 74, INK, 8)
    c.new_path(); c.arc(0, 60, 255, -math.pi / 2, -math.pi / 2 + TAU * seg(p, .2, 1)); c.set_source_rgb(*pal["d"]); c.set_line_width(20); c.stroke()
def umbrella(c, p, t, pal):
    o = eo(seg(p, 0, .3)); w = 60 + 200 * o
    for k in range(9):
        u = (t * .8 + k * .37) % 1; x = -270 + k * 67; yy = -310 + 600 * u; roof = -40 - 130 * math.sqrt(max(0, 1 - (x / max(1, w)) ** 2))
        if abs(x) < w and yy > roof: a = (yy - roof) / 200; yy = roof - 60 * math.sin(clamp(a) * math.pi); x += (1 if x > 0 else -1) * 200 * clamp(a)
        c.save(); c.translate(x, yy); c.rotate(u * 3 + k); _box(c, -20, -27, 40, 54, PAPER, 4); _box(c, -20, -27, 40, 13, RED, 3); c.restore()
    c.new_path(); c.save(); c.translate(0, -40); c.scale(w, 130 + 20 * o); c.arc(0, 0, 1, math.pi, TAU); c.restore(); c.close_path(); _f(c, pal["a"]); [(_line(c, [(0, -186), (w * k / 2.0, -42)], dark(pal["a"]), 5)) for k in (-1, 0, 1)]; _line(c, [(0, -40), (0, 200)], pal["line"], 14); coin(c, 0, 236, 40, .2); coin(c, -62, 246, 32, .2); coin(c, 62, 246, 32, .2)
def note_journey(c, p, t, pal):
    st = [(-215, 150), (-75, -120), (90, 130), (225, -130)]; _line(c, st, pal["steel"], 10, .6)
    for (x, y), col, k in zip(st, (pal["a"], RED, pal["c"], GRN), range(4)): u = 1 + .12 * math.sin(math.pi * clamp(1 - abs(p * 3 - k) * 2)); c.save(); c.translate(x, y); c.scale(u, u); _box(c, -62, -34, 124, 100, col, 8); c.new_path(); c.move_to(-78, -30); c.line_to(0, -92); c.line_to(78, -30); c.close_path(); _f(c, dark(col)); _box(c, -18, 12, 36, 54, PAPER, 4); c.restore()
    i = min(2, int(p * 3)); u = eio(p * 3 - i); a, b = st[i], st[i + 1]; note(c, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 90 * math.sin(math.pi * u) - 60, 150 - 26 * p * 3, .25 * math.sin(u * TAU))
def house_blocks(c, p, t, pal):
    B = [(-150, 170, 300, 70, pal["steel"]), (-150, 60, 145, 106, pal["a"]), (5, 60, 145, 106, pal["a"]), (-150, -50, 300, 106, pal["c"]), (-40, 100, 80, 140, PAPER)]
    for k, (x, y, w, h, col) in enumerate(B): u = eo(seg(p, k * .13, .18 + k * .13)); (u > 0) and _box(c, x, y - 420 * (1 - u), w, h, col, 6)
    u = eo(seg(p, .68, .9))
    if u: c.save(); c.translate(0, -400 * (1 - u)); c.new_path(); c.move_to(-200, -46); c.line_to(0, -200); c.line_to(200, -46); c.close_path(); _f(c, RED); c.restore()
    for x in (-105, 60): (p > .5) and _box(c, x, -22, 48, 48, GOLD if p > .92 else PAPER, 4)


# --- moving maps (India shown with its official border) -----------------------------
_MAP = {}
def _map():
    if not _MAP:
        import json, os, urllib.request
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map.json")
        if not os.path.exists(f):
            urllib.request.urlretrieve("https://raw.githubusercontent.com/SharathKumar18/beyond-the-stack-videos/social-posts-dec-2026/engine-addons/map.json", f)
        with open(f) as fh: _MAP.update(json.load(fh))
    return _MAP
CITIES = {"Mumbai": (72.9, 19.1), "Delhi": (77.2, 28.6), "Kolkata": (88.4, 22.6), "Bengaluru": (77.6, 13.0), "Chennai": (80.3, 13.1), "Hyderabad": (78.5, 17.4), "Jaipur": (75.8, 26.9), "Kochi": (76.3, 10.0), "Guwahati": (91.7, 26.1), "New York": (-74.0, 40.7), "Dubai": (55.3, 25.2), "London": (-.1, 51.5)}
def map_xy(view, lon, lat): return (lon - view[0]) * view[2] * .927, -(lat - view[1]) * view[2]
def mix_view(a, b, u): return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u)
def draw_map(c, view, pal, highlight=("india",)):
    """view = (centre lon, centre lat, px per degree), drawn round (0, 0). Fills the frame: call it before other objects."""
    M = _map()
    def path(P):
        c.new_path()
        for ring in P:
            for i, q in enumerate(ring): (c.line_to if i else c.move_to)(*map_xy(view, *q))
            c.close_path()
    near = [r for r in M["world"] if min(q[0] for q in r) < view[0] + 1700 / view[2] and max(q[0] for q in r) > view[0] - 1700 / view[2]]
    path(near); c.set_source_rgba(*pal["steel"], .30); c.fill_preserve(); c.set_source_rgba(*pal["line"], .45); c.set_line_width(2); c.stroke()
    for name in highlight:
        path(M[name]); [(c.set_source_rgba(*pal["d"], a), c.set_line_width(w), c.stroke_preserve()) for w, a in ((22, .12), (11, .22))]; c.set_source_rgba(*pal["a"], .85); c.fill_preserve(); c.set_source_rgb(*pal["d"]); c.set_line_width(4); c.stroke()
def map_arc(c, A, B, u, lift, col, w=6):
    if u <= 0: return A
    P = [(A[0] + (B[0] - A[0]) * u * i / 40, A[1] + (B[1] - A[1]) * u * i / 40 - lift * 4 * (u * i / 40) * (1 - u * i / 40)) for i in range(41)]; _line(c, P, col, w * 3, .2); _line(c, P, col, w); return P[-1]
def map_pin(c, x, y, u, t, col, s=1.0):
    y -= 420 * (1 - eo(u)); [(c.save(), c.translate(x, y), c.scale(1, .4), c.new_path(), c.arc(0, 0, 60 * ((t * .8 + j / 2) % 1) + 4, 0, TAU), c.restore(), c.set_source_rgba(*col, 1 - (t * .8 + j / 2) % 1), c.set_line_width(4), c.stroke()) for j in range(2) if u >= 1]
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); c.move_to(0, 0); c.curve_to(-12, -26, -46, -50, -46, -84); c.arc(0, -84, 46, math.pi, 0); c.curve_to(46, -50, 12, -26, 0, 0); c.close_path(); _f(c, col); _dot(c, 0, -84, 30, PAPER); text(c, "₹", 0, -84, 40, dark(col, .6)); c.restore()
def india_map_flight(c, p, t, pal, stops=("Mumbai", "Kolkata", "Delhi", "Bengaluru")):
    """camera flies from city to city, a pin landing on each, joined by a glowing trail"""
    n = len(stops); wide = (81.5, 21.8, 19); v = wide
    for k, s in enumerate(stops): v = mix_view(v, (CITIES[s][0], CITIES[s][1] + 1, 46), eio(seg(p, k / (n + 1), (k + .6) / (n + 1))))
    v = mix_view(v, wide, eio(seg(p, n / (n + 1), 1))); draw_map(c, v, pal)
    for k in range(n - 1): map_arc(c, map_xy(v, *CITIES[stops[k]]), map_xy(v, *CITIES[stops[k + 1]]), eio(seg(p, (k + 1) / (n + 1), (k + 1.6) / (n + 1))), v[2] * 1.2, GOLD)
    for k, s in enumerate(stops): u = seg(p, (k + .35) / (n + 1), (k + .7) / (n + 1)); u > 0 and map_pin(c, *map_xy(v, *CITIES[s]), u, t, (pal["b"], pal["c"], RED, GRN)[k % 4])
def world_route(c, p, t, pal, start="Mumbai", end="New York"):
    """zooms out from India, flies the route, zooms in on the far end"""
    A, B = CITIES[start], CITIES[end]; u = eio(seg(p, .1, .85)); q = (A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u + 24 * 4 * u * (1 - u)); z = math.sin(math.pi * u); v = (q[0], q[1] * .85, 19 * (1 - z) + 6 * z); draw_map(c, v, pal, ("india", "us") if end == "New York" else ("india",))
    P = [map_xy(v, A[0] + (B[0] - A[0]) * u * i / 50, A[1] + (B[1] - A[1]) * u * i / 50 + 24 * 4 * (u * i / 50) * (1 - u * i / 50)) for i in range(51)]; _line(c, P, GOLD, 20, .2); _line(c, P, GOLD, 7); coin(c, *P[-1], 34, t * 6)


# name: (function, what it makes the viewer see, words that suggest it)
MOTIONS = {
    "wallet_fill": (wallet_fill, "a wallet getting thicker with notes", "save saving collect deposit monthly emergency"),
    "torn_pocket": (torn_pocket, "small amounts slipping away unnoticed", "leak gone small upi charges spend penalty hidden fees"),
    "salary_to_envelopes": (salary_to_envelopes, "one salary shared into parts", "budget salary split parts rent share 50-30-20"),
    "jar_vs_time": (jar_vs_time, "small amounts filling a jar", "daily habit first lakh child"),
    "piggy_shake": (piggy_shake, "coins dropping into a piggy bank", "savings child piggy small"),
    "shrinking_basket": (shrinking_basket, "the same note buying fewer things", "inflation price groceries costlier buys less"),
    "interest_tap": (interest_tap, "interest pouring on top of a debt", "interest debt loan card due grows"),
    "payments_lift": (payments_lift, "payments moving from owed to paid", "emi repay payment months balance"),
    "splitter_machine": (splitter_machine, "one payment cut into two unequal parts", "splits interest principal tax cut tds commission"),
    "snowball": (snowball, "an amount growing faster as it rolls", "compounding snowball grows debt trap faster"),
    "money_plant": (money_plant, "slow growth over years", "sip invest grow years mutual fund ppf"),
    "dominoes": (dominoes, "one miss causing the next", "missed effects chain cibil score late"),
    "rope_pull": (rope_pull, "two sides pulling one rupee", "versus bank customer who earns cashback"),
    "balance_tip": (balance_tip, "a choice getting heavier on one side", "compare versus rent buy cost risk"),
    "hourglass": (hourglass, "time running through money", "time wait years delay deadline retire"),
    "calendar_flip": (calendar_flip, "months passing", "months year days calendar"),
    "two_roads": (two_roads, "the same start ending in two places", "two people paths start 25 35 same salary"),
    "receipt_print": (receipt_print, "a bill that keeps getting longer", "bill charges costs total hospital flat brochure"),
    "phone_trap": (phone_trap, "a message that makes money fly out", "scam message link otp kyc upi fraud call"),
    "magnify_line": (magnify_line, "the one line nobody reads", "slip policy agreement document terms line"),
    "stamp_reject": (stamp_reject, "a form being rejected", "rejected loan claim refused"),
    "padlock_years": (padlock_years, "money locked for years", "locked lock-in ppf fd years"),
    "umbrella": (umbrella, "cover keeping bills off the money", "insurance cover health term protect"),
    "note_journey": (note_journey, "one note passing from place to place and shrinking", "follow journey where goes hands"),
    "india_map_flight": (india_map_flight, "a camera flying over India from city to city", "india city cities state village migrate spread family lives bank branches"),
    "world_route": (world_route, "money or goods crossing the world from India", "abroad dollar us world global oil gold import export"),
    "house_blocks": (house_blocks, "a home being built from its costs", "house home flat rera buy"),
}


def draw_motion(ctx, name, x, y, scale, p, t, pal=None, **kw):
    if name not in MOTIONS:
        raise ValueError(f"Unknown motion '{name}'. Valid: {', '.join(MOTIONS)}")
    ctx.save(); ctx.new_path(); ctx.translate(x, y); ctx.scale(scale, scale); MOTIONS[name][0](ctx, clamp(p), t, pal or palette(), **kw); ctx.restore(); ctx.new_path()


def pick_motions(text_line: str, n: int = 3, recent: Sequence[str] = ()) -> List[str]:
    """Best n for a script line or title. Anything in `recent` is left out unless nothing else is left."""
    low = text_line.lower()
    score = {k: sum(w in low for w in v[2].split()) for k, v in MOTIONS.items()}
    fresh = sorted((k for k in MOTIONS if k not in recent), key=lambda k: -score[k])
    return (fresh + [k for k in recent if k in MOTIONS])[:n]


def draw_caption(draw, text_line, progress, cx, y, max_w, size=52, is_dark=True, max_lines=2):
    """Wrapped caption, words lit in reading order. y = top. Returns its box (x0, y0, x1, y1). Shrinks to 48 px at most, then adds a line."""
    from .primitives import get_font, rgb255
    words = text_line.split()
    while True:
        f = get_font(size, bold=True); gap = draw.textlength(" ", font=f); lines, cur, cw = [], [], 0.0
        for w in words:
            ww = draw.textlength(w, font=f)
            if cur and cw + gap + ww > max_w: lines.append((cur, cw)); cur, cw = [], 0.0
            cw += ww + (gap if cur else 0); cur.append((w, ww))
        lines.append((cur, cw))
        if len(lines) <= max_lines or size <= 48: break
        size -= 2
    on, off = ((.97, .97, .99), (.55, .59, .65)) if is_dark else ((.09, .12, .15), (.50, .53, .58))
    lit, i, lh = max(1, math.ceil(clamp(progress) * len(words))), 0, size * 1.32
    for r, (row, rw) in enumerate(lines):
        x = cx - rw / 2
        for w, ww in row:
            draw.text((x, y + r * lh), w, font=f, fill=rgb255(on if i < lit else off, 255)); x += ww + gap; i += 1
    half = max(rw for _, rw in lines) / 2
    return cx - half - 14, y - 8, cx + half + 14, y + len(lines) * lh + 8


def clear_of(box, *others, pad=16):
    """True when no other (x0, y0, x1, y1) box touches `box`."""
    return all(o[2] + pad <= box[0] or o[0] - pad >= box[2] or o[3] + pad <= box[1] or o[1] - pad >= box[3] for o in others)
