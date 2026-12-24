"""Drawing kit for LONG-014 (emergency money in three homes). All vector, cairo only."""
import math, sys
sys.path.insert(0, '/home/claude/work/skill')
import cairo
from engine.primitives import clamp, ease_in_out_cubic as eio, ease_out_cubic as eo, ease_out_back as eob, rounded_rect_path as rr, format_inr, draw_gear
from engine.motions import coin as m_coin

TAU = 2 * math.pi
INK = (0.094, 0.118, 0.153)
MUTED = (0.34, 0.38, 0.44)
PAPER = (0.995, 0.985, 0.95)
AMBER = (0.56, 0.40, 0.13)      # look accent 0 (darkened for beige)
JADE = (0.17, 0.54, 0.44)
EMBER = (0.73, 0.30, 0.22)
MOON = (0.34, 0.43, 0.57)
GOLD, GOLD2 = (.98, .78, .28), (.80, .56, .12)
STEEL, STEEL2 = (.74, .77, .80), (.55, .59, .63)
NOTE500 = (.74, .73, .70)        # stone grey note (simplified, not a copy)
NOTE_INK = (.36, .35, .33)
GREEN = (.20, .58, .36)
RED = (.80, .24, .22)
BLUE = (.20, .36, .62)


def seg(p, a, b):
    return clamp((p - a) / max(1e-6, b - a))


def fill(c, col, a=1.0):
    c.set_source_rgba(col[0], col[1], col[2], a); c.fill()


def stroke(c, col, w, a=1.0):
    c.set_source_rgba(col[0], col[1], col[2], a); c.set_line_width(w); c.stroke()


def box(c, x, y, w, h, col, r=10, a=1.0, line=None, lw=3):
    rr(c, x, y, w, h, max(0.1, min(r, w / 2, h / 2)))
    c.set_source_rgba(col[0], col[1], col[2], a)
    if line:
        c.fill_preserve(); c.set_source_rgba(line[0], line[1], line[2], a); c.set_line_width(lw); c.stroke()
    else:
        c.fill()


def dot(c, x, y, r, col, a=1.0):
    c.new_path(); c.arc(x, y, max(0.1, r), 0, TAU); fill(c, col, a)


def line(c, pts, col, w, a=1.0, dash=None):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_line_cap(1); c.set_line_join(1)
    if dash: c.set_dash(dash)
    stroke(c, col, w, a)
    if dash: c.set_dash([])


def text(c, s, x, y, size, col=INK, a=1.0, align='c', bold=True):
    """y = vertical centre of caps."""
    if a <= 0.01: return 0
    c.save(); c.select_font_face("Noto Sans", 0, 1 if bold else 0); c.set_font_size(size)
    e = c.text_extents(s)
    tx = x - e.width / 2 - e.x_bearing if align == 'c' else (x - e.width - e.x_bearing if align == 'r' else x - e.x_bearing)
    c.move_to(tx, y + size * 0.36); c.set_source_rgba(col[0], col[1], col[2], a); c.show_text(s); c.new_path(); c.restore()
    return e.width


def text_w(c, s, size, bold=True):
    c.save(); c.select_font_face("Noto Sans", 0, 1 if bold else 0); c.set_font_size(size); w = c.text_extents(s).x_advance; c.restore(); return w


def tag(c, s, x, y, size=40, bg=PAPER, fg=INK, a=1.0, border=None):
    """A label on a soft pill, readable on any background."""
    if a <= 0.01: return
    w = text_w(c, s, size) + size * 1.0; h = size * 1.55
    box(c, x - w / 2, y - h / 2, w, h, bg, h / 2, a, line=border or (.80, .76, .68), lw=2.5)
    text(c, s, x, y, size, fg, a)


def big(c, s, x, y, size, col=INK, a=1.0, pop=1.0):
    c.save(); c.translate(x, y); c.scale(pop, pop)
    text(c, s, 2, 4, size, (0, 0, 0), a * 0.12)
    text(c, s, 0, 0, size, col, a); c.restore()


# ---------------- objects -----------------------------------------------------------
def note(c, x, y, w=220, rot=0.0, col=NOTE500, label="₹500", a=1.0):
    h = w * 0.45
    c.save(); c.translate(x, y); c.rotate(rot)
    box(c, -w / 2, -h / 2, w, h, col, 7, a)
    rr(c, -w / 2 + 6, -h / 2 + 6, w - 12, h - 12, 5); stroke(c, NOTE_INK, 2.5, a * .7)
    c.new_path(); c.arc(w * .26, 0, h * .26, 0, TAU); stroke(c, NOTE_INK, 2, a * .5)
    text(c, label, -w * .10, 0, h * .36, NOTE_INK, a)
    c.restore()


def bundle(c, x, y, s=1.0, label="₹50,000", band=EMBER, a=1.0, thick=1.0):
    """A bundle of ₹500 notes, seen from the front at a slight angle. ~420x260 at s=1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    n = int(14 * thick)
    for k in range(n, -1, -1):
        dy = -k * 6; dx = k * 3
        box(c, -210 + dx, -95 + dy, 420, 190, tuple(v * (0.92 + 0.08 * (k % 2)) for v in NOTE500), 8, a, line=(.55, .54, .51), lw=2)
    # top note face
    rr(c, -200, -85, 400, 170, 6); stroke(c, NOTE_INK, 2.5, a * .6)
    c.new_path(); c.arc(110, 0, 48, 0, TAU); stroke(c, NOTE_INK, 2, a * .45)
    text(c, "₹500", -60, -40, 46, NOTE_INK, a)
    box(c, -50, -100 - n * 6 * .0, 100, 200, band, 6, a)          # paper band
    text(c, label, 0, 52, 40, PAPER, a) if label and False else None
    c.restore()
    if label:
        tag(c, label, x, y + 150 * s, int(44 * min(1.3, max(.8, s))), a=a)


def tin(c, x, y, s=1.0, lid=0.0, a=1.0, label=None):
    """Steel tin. (x,y) = centre bottom. ~300 wide, 300 tall at s=1. lid 0..1 opens."""
    c.save(); c.translate(x, y); c.scale(s, s)
    w, h = 150, 270
    c.save(); c.scale(1, .22); dot(c, 0, 0, 170, (0, 0, 0), .16 * a); c.restore()
    g = cairo.LinearGradient(-w, 0, w, 0)
    for st, col in ((0, STEEL2), (.35, (.92, .93, .94)), (.6, STEEL), (1, (.45, .48, .52))):
        g.add_color_stop_rgba(st, *col, a)
    c.new_path(); c.move_to(-w, -h); c.line_to(-w, 0); c.save(); c.scale(1, .28); c.arc_negative(0, 0, w, math.pi, 0); c.restore(); c.line_to(w, -h); c.close_path()
    c.set_source(g); c.fill()
    for yy in (-60, -200):
        c.new_path(); c.save(); c.translate(0, yy); c.scale(1, .28); c.arc(0, 0, w, 0, math.pi); c.restore(); stroke(c, (.50, .53, .57), 3, a)
    # lid
    c.save(); c.translate(-w if lid > 0 else 0, -h); c.rotate(-1.9 * eo(lid)); c.translate(w if lid > 0 else 0, 0)
    c.new_path(); c.save(); c.scale(1, .28); c.arc(0, 0, w + 8, 0, TAU); c.restore()
    c.set_source_rgba(.82, .84, .86, a); c.fill_preserve(); stroke(c, (.50, .53, .57), 3, a)
    c.new_path(); c.save(); c.scale(1, .28); c.arc(0, -40, 30, 0, TAU); c.restore(); fill(c, (.60, .63, .67), a)
    c.restore()
    c.restore()
    if label: tag(c, label, x, y + 60 * s, 40, a=a)


def passbook(c, x, y, s=1.0, open_p=0.0, a=1.0, bal=None):
    """Blue savings passbook. centre (x,y). ~340x440 at s=1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -170 + 10, -220 + 12, 340, 440, (0, 0, 0), 22, .15 * a)
    if open_p > 0.02:
        o = eio(open_p)
        box(c, -170, -220, 340, 440, PAPER, 14, a, line=(.70, .70, .68), lw=3)
        for k in range(7):
            yy = -150 + k * 52
            line(c, [(-140, yy), (140, yy)], (.80, .82, .86), 2, a)
        if bal: text(c, bal, 0, -185, 40, BLUE, a)
        c.save(); c.translate(-170, 0); c.scale(max(.02, 1 - 2 * o) if o < .5 else -max(.02, 2 * o - 1), 1)
        box(c, 0, -220, 340, 440, BLUE, 14, a); c.restore()
    else:
        box(c, -170, -220, 340, 440, BLUE, 14, a)
        box(c, -170, -220, 40, 440, (.14, .27, .48), 14, a)
        text(c, "SAVINGS", 20, -110, 44, (.92, .94, .98), a)
        text(c, "ACCOUNT", 20, -55, 44, (.92, .94, .98), a)
        dot(c, 20, 80, 52, (.92, .80, .40), a); text(c, "₹", 20, 80, 58, (.20, .28, .45), a)
    c.restore()


def fdbox(c, x, y, s=1.0, ring=0.0, lock=1.0, crack=0.0, a=1.0, inner=True, months=12):
    """FD as a glass time-box with a month ring and a lock. centre (x,y). ~420 wide at s=1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -205, -175, 430, 370, (0, 0, 0), 26, .12 * a)
    if inner: bundle(c, 0, 30, .62, label=None, a=a)
    box(c, -215, -190, 430, 370, (.70, .86, .92), 26, .35 * a, line=(.30, .48, .56), lw=5)
    line(c, [(-180, -160), (-120, -160)], (1, 1, 1), 8, .8 * a)
    # month ring on top
    cx, cy, R = 0, -250, 70
    dot(c, cx, cy, R + 14, PAPER, a); c.new_path(); c.arc(cx, cy, R + 14, 0, TAU); stroke(c, (.30, .48, .56), 4, a)
    for k in range(months):
        ang = -math.pi / 2 + TAU * k / months
        on = k < ring * months
        dot(c, cx + R * math.cos(ang), cy + R * math.sin(ang), 9, JADE if on else (.82, .84, .84), a)
    c.new_path(); c.arc(cx, cy, R - 24, -math.pi / 2, -math.pi / 2 + TAU * ring); c.line_to(cx, cy); c.close_path(); fill(c, JADE, .35 * a)
    # lock
    if lock > 0.01:
        ly = 170 - 40 * (1 - lock)
        c.new_path(); c.arc(0, ly - 20, 34, math.pi, TAU); stroke(c, (.40, .40, .42), 12, a * lock)
        box(c, -48, ly - 20, 96, 74, GOLD2, 12, a * lock); dot(c, 0, ly + 10, 10, INK, a * lock)
    if crack > 0:
        pts = [(-60, -190), (-20, -120), (-50, -60), (10, 0), (-20, 60), (30, 120), (0, 180)]
        n = 1 + int(crack * (len(pts) - 1))
        line(c, pts[:n + 1], (1, 1, 1), 9, .9 * a); line(c, pts[:n + 1], (.25, .35, .40), 3.5, a)
        if crack > .5:
            line(c, [(-20, -120), (40, -150), (80, -130)], (.25, .35, .40), 3, a * seg(crack, .5, .8))
    c.restore()


def coin(c, x, y, r=26, spin=0.0):
    m_coin(c, x, y, r, spin)


def coin_stack(c, x, base, n, r=44, a=1.0):
    for k in range(int(n)):
        yy = base - k * r * .32
        c.save(); c.translate(x, yy); c.scale(1, .36); dot(c, 0, 0, r, GOLD2, a); c.restore()
        c.save(); c.translate(x, yy - 4); c.scale(1, .36); dot(c, 0, 0, r * .92, GOLD, a); c.restore()
    return base - int(n) * r * .32


def stopwatch(c, x, y, r, frac, col=EMBER, a=1.0):
    box(c, x - 18, y - r - 34, 36, 26, STEEL2, 6, a)
    dot(c, x, y, r + 10, STEEL2, a); dot(c, x, y, r, PAPER, a)
    c.new_path(); c.move_to(x, y); c.arc(x, y, r - 8, -math.pi / 2, -math.pi / 2 + TAU * frac); c.close_path(); fill(c, col, .35 * a)
    ang = -math.pi / 2 + TAU * frac
    line(c, [(x, y), (x + (r - 14) * math.cos(ang), y + (r - 14) * math.sin(ang))], INK, 6, a)
    dot(c, x, y, 8, INK, a)


def scissors(c, x, y, s, openp, rot=0.0, col=EMBER, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    ang = .45 * openp
    for sg in (-1, 1):
        c.save(); c.rotate(sg * ang)
        c.new_path(); c.move_to(0, 0); c.line_to(150, -8 * sg); c.line_to(150, 4 * sg); c.close_path(); fill(c, STEEL2, a)
        line(c, [(0, 0), (150, -4 * sg)], (.35, .38, .42), 3, a)
        c.new_path(); c.arc(-60, 22 * sg, 30, 0, TAU); stroke(c, col, 14, a)
        line(c, [(0, 0), (-36, 14 * sg)], col, 14, a)
        c.restore()
    dot(c, 0, 0, 8, INK, a)
    c.restore()


def shadow(c, x, y, length, col=INK, a=.22, h=46):
    """Buying-power shadow: a slanted band on the floor whose length is what the money buys."""
    c.new_path(); c.move_to(x - 10, y); c.line_to(x + length, y); c.line_to(x + length + 60, y + h); c.line_to(x + 50, y + h); c.close_path(); fill(c, col, a)


def phone(c, x, y, s=1.0, a=1.0, screen=(.96, .97, .99)):
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -120, -230, 240, 460, (.10, .11, .14), 30, a); box(c, -106, -200, 212, 390, screen, 10, a)
    dot(c, 0, 212, 8, (.4, .4, .45), a)
    c.restore()


def hospital_cross(c, x, y, r, col=RED, a=1.0):
    box(c, x - r * .3, y - r, r * .6, 2 * r, col, r * .12, a); box(c, x - r, y - r * .3, 2 * r, r * .6, col, r * .12, a)


def moon(c, x, y, r, a=1.0):
    dot(c, x, y, r, (.98, .93, .72), a); dot(c, x + r * .45, y - r * .2, r * .9, (.16, .20, .30), a)


def check(c, x, y, s, col=GREEN, a=1.0, p=1.0):
    pts = [(x - 30 * s, y), (x - 8 * s, y + 24 * s), (x + 36 * s, y - 28 * s)]
    if p < 1:
        n = p * 2
        if n <= 1: pts = [pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * n, pts[0][1] + (pts[1][1] - pts[0][1]) * n)]
        else: n -= 1; pts = [pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * n, pts[1][1] + (pts[2][1] - pts[1][1]) * n)]
    line(c, pts, col, 12 * s, a)


def cross(c, x, y, s, col=RED, a=1.0):
    line(c, [(x - 28 * s, y - 28 * s), (x + 28 * s, y + 28 * s)], col, 12 * s, a)
    line(c, [(x + 28 * s, y - 28 * s), (x - 28 * s, y + 28 * s)], col, 12 * s, a)
