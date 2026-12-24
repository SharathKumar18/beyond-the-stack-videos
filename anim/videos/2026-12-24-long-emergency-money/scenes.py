"""28 scenes for LONG-014. Each scene: fn(c, S) where S.t local seconds, S.dur, S.at(i) local start of line i, S.T global time."""
import math, random, sys
from lib import *
sys.path.insert(0, '/home/claude/work/skill')
from engine.looks import draw_character, draw_place, cast, pick_look
from engine.motions import draw_motion, palette

TITLE = 'Emergency Money: What Happens to It in Cash, Savings and FD'
LOOK = pick_look(TITLE, 'long', ['technical_blueprint_motion|light_grid|bank|3'])
STYLE = LOOK.style()
PAL = palette(STYLE, False)
SELVI = cast(TITLE, 1)          # saree
NURSE = cast(TITLE, 4)          # uniform
W, H = 1920, 1080


def cam(c, z=1.0, px=0, py=0, cx=W / 2, cy=470):
    c.translate(cx + px, cy + py); c.scale(z, z); c.translate(-cx, -cy)


def lane_x(i):
    return (420, 960, 1500)[i]


# 01 ---- hospital counter, ₹30,000 tonight -------------------------------------------
def s01(c, S):
    t = S.t
    z = 1.08 - 0.06 * eio(seg(t, 0, S.dur))
    c.save(); cam(c, z)
    # night window band
    box(c, 0, 0, W, 300, (.16, .20, .30), 0)
    for k in range(40):
        rnd = random.Random(k); x = rnd.uniform(0, W); y = rnd.uniform(20, 260)
        dot(c, x, y, rnd.uniform(1.5, 3.5), (1, 1, .9), .5 + .5 * math.sin(t * 2 + k))
    moon(c, 1700, 120, 56)
    # counter
    box(c, 0, 300, W, 40, (.48, .36, .26), 0)
    box(c, 140, 330, 1640, 560, (.93, .91, .86), 18, line=(.70, .66, .58), lw=4)
    hospital_cross(c, 300, 450, 60)
    text(c, "BILLING", 300, 560, 40, MUTED)
    # display screen with amount rolling up
    box(c, 560, 380, 980, 300, (.08, .10, .13), 22)
    v = 30000 * eo(seg(t, 0.0, 1.4))
    big(c, format_inr(round(v / 100) * 100), 1050, 500, 150, (1.0, .80, .30), pop=1 + .05 * math.sin(t * 6) * (1 - seg(t, 1.4, 2.4)))
    text(c, "ADVANCE BEFORE SCAN", 1050, 620, 44, (.80, .84, .88))
    # receipt printing from slot
    draw_motion(c, "receipt_print", 1560, 690, .55, seg(t, .3, 4.0), t, PAL)
    # big words
    big(c, "TONIGHT.", 960, 800, 110, EMBER, a=seg(t, .2, .6), pop=eob(seg(t, .2, .7)))
    c.restore()


# 02 ---- Selvi's tailoring shop, ₹50,000 saved ---------------------------------------
def s02(c, S):
    t = S.t
    floor = 860
    box(c, 0, 0, W, floor, (.97, .91, .82), 0)
    for k in range(7):       # hanging cloth rolls on the wall
        col = (EMBER, AMBER, JADE, MOON, (.62, .36, .55), EMBER, JADE)[k]
        box(c, 980 + k * 120, 120, 90, 300 + 40 * (k % 3), col, 14, .9)
        line(c, [(960, 120), (1840, 120)], (.45, .31, .20), 10)
    box(c, 0, floor, W, H - floor, (.80, .66, .50), 0)
    # sewing table + machine
    mx, my = 1250, 640
    box(c, mx - 380, my + 60, 760, 36, (.45, .31, .20), 6)
    line(c, [(mx - 330, my + 96), (mx - 330, floor)], (.35, .24, .16), 16); line(c, [(mx + 330, my + 96), (mx + 330, floor)], (.35, .24, .16), 16)
    c.new_path(); c.move_to(mx - 220, my + 60); c.line_to(mx - 220, my - 160); c.line_to(mx + 160, my - 160); c.line_to(mx + 160, my - 100)
    stroke(c, (.12, .13, .16), 64)
    nd = 22 * abs(math.sin(t * 10)) * (1 - seg(t, 3.0, 3.6))
    line(c, [(mx + 160, my - 90), (mx + 160, my + 20 + nd)], (.6, .6, .65), 7)
    c.new_path(); c.arc(mx - 220, my - 70, 60, 0, TAU); stroke(c, (.12, .13, .16), 12)
    line(c, [(mx - 220, my - 70), (mx - 220 + 52 * math.cos(t * 9), my - 70 + 52 * math.sin(t * 9))], (.5, .5, .55), 7)
    for k in range(7):
        x = mx - 360 + ((t * 140 + k * 100) % 700)
        box(c, x, my + 40, 80, 22, EMBER if k % 2 else AMBER, 4, .9)
    draw_character(c, 560, floor, 2.3, t, SELVI, pose="carry" if t > 2.2 else "idle", mood="calm")
    u = eob(seg(t, 1.4, 2.2))
    if u > 0:
        c.save(); c.translate(860, 330); c.scale(u, u); bundle(c, 0, 0, .7, label=None); c.restore()
        tag(c, "₹50,000 SAVED", 860, 480, 46, fg=JADE, a=seg(t, 2.0, 2.6))
    tag(c, "Example: Selvi, tailor, Madurai", 1250, 90, 42)


# 03 ---- one bundle becomes three, three homes ----------------------------------------
def s03(c, S):
    t = S.t; a3 = S.at(3)
    sp = eio(seg(t, a3 - 0.6, a3 + 1.6))
    z = 1.25 - .25 * sp
    c.save(); cam(c, z)
    for i in range(3):
        x = 960 + (lane_x(i) - 960) * sp
        y = 420 - 0 * sp
        bundle(c, x, y - 40 * sp, 1.1 - .45 * sp, label=None, a=1 if i == 1 or sp > .02 else 0)
    if sp >= .99:
        for i in range(3):
            q = eob(seg(t, a3 + .3 + i * 1.0, a3 + 1.0 + i * 1.0))
            if q <= 0: continue
            c.save(); c.translate(lane_x(i), 700); c.scale(q * 1.3, q * 1.3)
            if i == 0: tin(c, 0, 90, .6)
            elif i == 1: passbook(c, 0, -20, .42)
            else: fdbox(c, 0, 10, .42)
            c.restore()
    c.restore()
    if sp > .9:
        for i, s in enumerate(("TIN AT HOME", "SAVINGS", "FD")):
            tag(c, s, lane_x(i), 530, 44, a=seg(t, a3 + .3 + i, a3 + .9 + i))
    big(c, "SAME ₹50,000", 960, 140, 76, INK, a=1 - seg(t, a3 - .2, a3 + .4))
    big(c, "WHERE DOES IT SLEEP?", 960, 140, 70, EMBER, a=seg(t, a3 + .2, a3 + .8) if t < S.dur - .3 else 1)


# 04 ---- three tests: speed, cost, worth ----------------------------------------------
def s04(c, S):
    t = S.t; a = S.at(4); b = S.at(5)
    xs = (430, 960, 1490)
    p1 = seg(t, a + .6, a + 2.0); p2 = seg(t, a + 1.8, a + 3.2); p3 = seg(t, a + 3.0, a + 4.4)
    # stopwatch: hand sweeps
    q = eob(seg(t, a + .2, a + .8))
    c.save(); c.translate(xs[0], 430); c.scale(q, q); stopwatch(c, 0, 0, 190, (t * .35) % 1); c.restore()
    c.save(); c.translate(xs[1], 430); q2 = eob(seg(t, a + 1.4, a + 2.0)); c.scale(q2, q2)
    bundle(c, 0, 40, .8, label=None)
    scissors(c, 200, -40 + 30 * math.sin(t * 3), 1.0, .5 + .5 * math.sin(t * 7), rot=2.6)
    c.restore()
    q3 = eob(seg(t, a + 2.6, a + 3.2))
    c.save(); c.translate(xs[2], 430); c.scale(q3, q3)
    bundle(c, 0, -10, .8, label=None)
    L = 330 * (1 - .35 * (0.5 + .5 * math.sin(t * 1.5)))
    shadow(c, -170, 150, L, a=.30)
    c.restore()
    for i, s in enumerate(("HOW FAST", "WHAT IT COSTS", "WHAT IT'S WORTH")):
        tag(c, s, xs[i], 680, 46, a=(p1, p2, p3)[i])
    # promise: a timeline strip of days crossing
    pr = seg(t, b, b + 4)
    if pr > 0:
        line(c, [(260, 790), (260 + 1400 * eio(pr), 790)], AMBER, 10)
        for k in range(0, 13):
            x = 260 + k * 1400 / 12
            if x < 260 + 1400 * eio(pr): dot(c, x, 790, 12, AMBER)
        text(c, "DAY 1", 260, 840, 38, MUTED); text(c, "DAY 365", 1660, 840, 38, MUTED, a=seg(pr, .9, 1))


# 05 ---- the bundle counted, then copied ×3 -------------------------------------------
def s05(c, S):
    t = S.t; a7 = S.at(7)
    # riffle counter: notes flick from a pile, counter to 100
    n = int(100 * eio(seg(t, .2, a7 + 2.0)))
    z = 1.0 + .15 * seg(t, 0, S.dur)
    c.save(); cam(c, z, 0, 0, 960, 460)
    bundle(c, 700, 470, 1.15, label=None, thick=1.4 - .9 * n / 100)
    for k in range(10):
        u = ((t * 3.2 + k / 10) % 1)
        if n < 100:
            note(c, 700 + 520 * eo(u), 470 - 260 * math.sin(u * math.pi) + 230 * u, 300, rot=-.6 + 1.2 * u, a=1 - u * .3)
    # counted pile on right
    bundle(c, 1330, 560, .9, label=None, thick=.2 + 1.0 * n / 100)
    c.restore()
    big(c, f"{n} × ₹500", 960, 140, 96, INK)
    big(c, "= " + format_inr(500 * n), 960, 250, 70, JADE, a=seg(t, a7 + 1.0, a7 + 1.6))
    if t > a7 + 2.6:
        for i in range(3):
            q = eob(seg(t, a7 + 2.6 + .3 * i, a7 + 3.2 + .3 * i))
            text(c, "COPY " + str(i + 1), 520 + 440 * i, 820, 46, EMBER, a=q)


# 06 ---- copy one into the tin behind the rice drum ------------------------------------
def s06(c, S):
    t = S.t
    floor = 860
    # kitchen wall + shelf
    box(c, 0, 0, W, floor, (.96, .90, .80), 0)
    for k in range(9):
        box(c, k * 220, 0, 200, floor, (.93, .86, .75), 0, a=.5)
    box(c, 0, floor, W, H - floor, (.80, .66, .50), 0)
    # rice drum (big blue drum)
    dx = 1150; slide = 300 * eio(seg(t, 2.4, 3.6))
    box(c, dx - 230 + 0, floor - 520, 460, 520, (.30, .50, .70), 40)
    c.new_path(); c.save(); c.translate(dx, floor - 520); c.scale(1, .2); c.arc(0, 0, 230, 0, TAU); c.restore(); fill(c, (.40, .60, .80))
    text(c, "RICE", dx, floor - 300, 64, (.92, .95, 1))
    # tin opens, bundle drops, tin slides behind drum
    lid = seg(t, .2, .8) * (1 - seg(t, 1.9, 2.3))
    tx = 640 + slide * 1.4
    drop = eio(seg(t, .6, 1.8))
    if drop < 1:
        bundle(c, 640, 120 + 560 * drop, .45, label=None)
    if slide <= 0:
        tin(c, tx, floor - 10, 1.2, lid=lid)
    else:
        tin(c, tx, floor - 10, 1.2, lid=0)
        box(c, dx - 230, floor - 520, 460, 520, (.30, .50, .70), 40)
        c.new_path(); c.save(); c.translate(dx, floor - 520); c.scale(1, .2); c.arc(0, 0, 230, 0, TAU); c.restore(); fill(c, (.40, .60, .80))
        text(c, "RICE", dx, floor - 300, 64, (.92, .95, 1))
    tag(c, "COPY 1: CASH AT HOME", 960, 110, 46)


# 07 ---- copy two into a savings passbook ----------------------------------------------
def s07(c, S):
    t = S.t
    floor = draw_place(c, W, H, "bank", STYLE, False, t)
    pb = eob(seg(t, .1, .7))
    c.save(); c.translate(1260, 470); c.scale(pb * 1.05, pb * 1.05)
    passbook(c, 0, 0, 1.0, open_p=1 - seg(t, 1.9, 2.6), bal="₹50,000" if t > 1.6 else None)
    c.restore()
    u = eio(seg(t, .5, 1.7))
    if u < 1:
        bundle(c, 500 + 760 * u, 470 - 120 * math.sin(math.pi * u), .7 - .35 * u, label=None)
    tag(c, "COPY 2: SAVINGS ACCOUNT", 760, 130, 46)


# 08 ---- copy three into the FD time-box ------------------------------------------------
def s08(c, S):
    t = S.t; a11 = S.at(11)
    box(c, 0, 820, W, H - 820, (.80, .76, .70), 0)
    for k in range(5):
        draw_gear(c, 260 + k * 0, 0, 1, 3, 0, PAPER, alpha=0)
    c.new_path(); c.arc(960, 520, 470, 0, TAU); stroke(c, (.62, .60, .56), 26, .5)
    for k in range(24):
        ang = k * TAU / 24 + t * .05
        line(c, [(960 + 440 * math.cos(ang), 520 + 440 * math.sin(ang)), (960 + 470 * math.cos(ang), 520 + 470 * math.sin(ang))], (.62, .60, .56), 6, .5)
    lk = eob(seg(t, 1.4, 2.0))
    ring = seg(t, a11 + .5, a11 + 3.5)
    c.save(); c.translate(960, 580); s = 1.25
    fdbox(c, 0, 0, s, ring=ring, lock=lk, inner=t > .9)
    c.restore()
    u = eio(seg(t, 0, .9))
    if u < 1: bundle(c, 960, 140 + 380 * u, .7, label=None)
    tag(c, "COPY 3: ONE-YEAR FD", 480, 160, 46)
    tag(c, "FIXED TIME, FIXED RATE", 1440, 160, 40, a=seg(t, a11, a11 + .6))


# 09 ---- the tin: nothing in, nothing out (hourglass) -----------------------------------
def s09(c, S):
    t = S.t
    draw_motion(c, "hourglass", 1350, 450, .85, seg(t, 0, S.dur), t, PAL)
    tin(c, 620, 760, 1.5, lid=seg(t, .3, .8) * (1 - seg(t, S.dur - 1, S.dur - .5)))
    big(c, "₹50,000", 620, 200, 90, INK)
    # arrows in/out crossed
    line(c, [(330, 330), (430, 420)], MUTED, 8, a=.7); cross(c, 380, 375, .9, a=seg(t, .8, 1.2))
    line(c, [(910, 420), (1010, 330)], MUTED, 8, a=.7); cross(c, 960, 375, .9, a=seg(t, 1.2, 1.6))
    tag(c, "+₹0", 620, 300, 44, a=seg(t, 1.5, 2))


# 10 ---- savings pays interest: rent for money (interest tap) ---------------------------
def s10(c, S):
    t = S.t; a14 = S.at(14)
    # bank as landlord: money moves into a little house labeled BANK, rent coins drip back
    q = eio(seg(t, .2, 1.6))
    bx = 1300
    c.new_path(); c.move_to(bx - 260, 420); c.line_to(bx, 220); c.line_to(bx + 260, 420); c.close_path(); fill(c, MOON)
    box(c, bx - 220, 420, 440, 360, (.86, .88, .90), 10, line=MOON, lw=4)
    for k in range(4): box(c, bx - 180 + k * 95, 450, 50, 300, (.74, .78, .82), 6)
    text(c, "BANK", bx, 330, 56, PAPER)
    bundle(c, 520 + 780 * q, 600 - 40 * math.sin(q * math.pi), .7 - .2 * q, label=None, a=1 - .7 * seg(q, .8, 1))
    # rent coins drip from the bank to passbook on left
    passbook(c, 430, 560, .95, open_p=1, bal=None)
    for k in range(6):
        u = (t * .6 + k / 6) % 1
        if t > 1.6:
            x = bx - 240 - (bx - 240 - 470) * u; y = 600 - 260 * math.sin(math.pi * u)
            coin(c, x, y, 28, t * 5 + k)
    tag(c, "INTEREST = RENT FOR YOUR MONEY", 960, 120, 44, a=seg(t, .6, 1.2) * (1 - seg(t, a14 - .4, a14)))
    if t > a14:
        for i, nm in enumerate(("SBI", "HDFC Bank", "ICICI Bank")):
            tag(c, nm, 260 + i * 0 + 0, 0, 1, a=0)
        big(c, "2.5% a year", 960, 120, 84, BLUE, a=seg(t, a14, a14 + .5), pop=eob(seg(t, a14, a14 + .6)))
        text(c, "SBI · HDFC Bank · ICICI Bank, Dec 2026", 960, 210, 40, MUTED, a=seg(t, a14 + .4, a14 + 1))


# 11 ---- RBI rule: counted daily, paid every quarter ------------------------------------
def s11(c, S):
    t = S.t; a16 = S.at(16)
    # 90 beads per quarter on a long abacus wire; 4 wires; a coin drops at each quarter end
    days = int(365 * seg(t, .3, S.dur - .5))
    for qd in range(4):
        y = 300 + qd * 140
        line(c, [(260, y), (1560, y)], (.60, .56, .50), 5)
        for d in range(91):
            dd = qd * 91 + d
            x = 260 + d * 14.3
            on = dd < days
            dot(c, x, y, 6.5, AMBER if on else (.86, .82, .74))
        done = days >= (qd + 1) * 91
        if t > a16 or done:
            dq = seg(days, (qd + 1) * 91, (qd + 1) * 91 + 20) if done else 0
            if done:
                coin(c, 1680, y - 60 * (1 - eob(dq)), 36, t * 4)
        text(c, ("JAN–MAR", "APR–JUN", "JUL–SEP", "OCT–DEC")[qd], 150, y, 36, MUTED)
    if t < a16: big(c, "Counted every day", 960, 140, 62, INK)
    else: big(c, "Paid at least every 3 months", 960, 140, 62, AMBER, pop=eob(seg(t, a16, a16 + .5)))
    tag(c, "RBI rule", 1700, 140, 40)


# 12 ---- FD rates: three glass towers, snapshot flash -----------------------------------
def s12(c, S):
    t = S.t; a18 = S.at(18); a19 = S.at(19); a20 = S.at(20)
    base = 840
    data = (("SBI", 6.5), ("HDFC Bank", 6.6), ("Kotak", 6.6))
    # savings tower small for reference
    hS = 2.5 * 75 * eo(seg(t, .3, 1.4))
    box(c, 330, base - hS, 180, hS, BLUE, 12, .85)
    text(c, "2.5%", 420, base - hS - 40, 44, BLUE, a=seg(t, .8, 1.3)); text(c, "SAVINGS", 420, base + 40, 38, MUTED)
    for i, (nm, r) in enumerate(data):
        x = 720 + i * 330
        p = eo(seg(t, a19 + i * .5, a19 + 1.4 + i * .5)) if t > a19 else 0
        hh = r * 75 * p
        box(c, x, base - hh, 200, hh, JADE, 14, .85, line=(.10, .40, .30), lw=3)
        # bubbles
        for k in range(5):
            u = (t * .5 + k / 5) % 1
            if hh > 40: dot(c, x + 40 + 30 * k, base - hh * u, 6, (1, 1, 1), .5)
        if p > .1:
            text(c, f"{r}%", x + 100, base - hh - 40, 48, JADE, a=seg(p, .5, 1))
        text(c, nm, x + 100, base + 40, 38, MUTED, a=seg(t, a19, a19 + .5))
    line(c, [(280, base), (1720, base)], INK, 4)
    big(c, "1-YEAR FD, MID-DECEMBER 2026", 960, 120, 56, INK, a=seg(t, a18, a18 + .5))
    if t > a20:
        f = seg(t, a20 + .3, a20 + .7)
        c.set_source_rgba(1, 1, 1, .85 * (1 - f) * (f > 0)); c.rectangle(0, 0, W, H); c.fill()
        tag(c, "A SNAPSHOT, NOT A PROMISE", 960, 205, 42, a=f)


# 13 ---- prices: same note buys less (shrinking basket) ---------------------------------
def s13(c, S):
    t = S.t; a22 = S.at(22); a23 = S.at(23)
    draw_motion(c, "shrinking_basket", 640, 470, 1.3, seg(t, a22, S.dur - .3), t, PAL)
    # price tag balloon inflating
    g = eo(seg(t, a22, a22 + 2))
    x, y = 1400, 460
    c.save(); c.translate(x, y); c.rotate(.12 * math.sin(t * 2))
    sc = .8 + .5 * g
    c.scale(sc, sc)
    c.new_path(); c.move_to(-160, -90); c.line_to(120, -90); c.line_to(190, 0); c.line_to(120, 90); c.line_to(-160, 90); c.close_path()
    fill(c, PAPER); c.new_path(); c.move_to(-160, -90); c.line_to(120, -90); c.line_to(190, 0); c.line_to(120, 90); c.line_to(-160, 90); c.close_path(); stroke(c, AMBER, 6)
    dot(c, 130, 0, 16, (.9, .86, .78))
    text(c, "6.17%", -20, -10, 66, EMBER)
    c.restore()
    text(c, "Retail inflation, Nov 2026", 1400, 650, 38, MUTED, a=seg(t, a22 + .5, a22 + 1))
    if t > a23:
        tag(c, "FOOD: ABOUT 9%", 1400, 740, 44, fg=EMBER, a=seg(t, a23, a23 + .5))


# 14 ---- the tin keeps its notes, but its shadow shrinks (lead metaphor) -----------------
def s14(c, S):
    t = S.t; a25 = S.at(25)
    floor = 720
    box(c, 0, floor, W, H - floor, (.90, .85, .76), 0, .7)
    # sun moving: light from top-left; shadow = buying power
    sx = 200 + 400 * seg(t, 0, S.dur)
    dot(c, sx, 140, 60, (1, .85, .4), .9)
    for k in range(10):
        ang = k * TAU / 10 + t * .4
        line(c, [(sx + 72 * math.cos(ang), 140 + 72 * math.sin(ang)), (sx + 96 * math.cos(ang), 140 + 96 * math.sin(ang))], (1, .8, .3), 6)
    months = seg(t, 1.0, S.dur - .5) * 12
    real = 50000 / (1.0617 ** (months / 12))
    L = 900 * real / 50000
    shadow(c, 760, floor + 10, L, a=.30, h=120)
    tin(c, 680, floor + 20, 1.5)
    big(c, "NOTES: ₹50,000", 680, 160, 60, INK)
    tag(c, "BUYS: " + format_inr(round(real / 10) * 10), 760 + L / 2 + 120, floor - 70, 48, fg=EMBER)
    tag(c, f"MONTH {int(months)}", 1600, 160, 40)
    tag(c, "THE SHADOW = WHAT IT BUYS", 1300, 400, 42, a=seg(t, a25 - .5, a25 + .2))


# 15 ---- jump to day 200, night falls --------------------------------------------------
def s15(c, S):
    t = S.t; a27 = S.at(27)
    nf = seg(t, a27 - .5, a27 + 1.0)
    sky = tuple((.96, .90, .78)[i] * (1 - nf) + (.14, .18, .28)[i] * nf for i in range(3))
    box(c, 0, 0, W, H, sky, 0)
    # day wheel (odometer)
    d = int(1 + 199 * eio(seg(t, .2, a27 - .3)))
    box(c, 560, 300, 800, 300, (.10, .12, .16), 30)
    s = f"{d:03d}"
    for i, ch in enumerate(s):
        x = 700 + i * 260
        box(c, x - 110, 330, 220, 240, PAPER, 16)
        roll = (t * 8) % 1 if d < 200 and i == 2 else 0
        text(c, ch, x, 450 - 60 * roll, 170, INK)
    text(c, "DAY", 960, 250, 56, PAPER if nf > .5 else INK)
    if nf > 0:
        moon(c, 1600, 150, 70, nf)
        hospital_cross(c, 960, 800, 70 * eob(seg(t, a27, a27 + .6)))
        big(c, "₹30,000 NEEDED", 960, 920, 64, (1, .82, .35), a=seg(t, a27 + .3, a27 + .8))


# 16 ---- the race: tin lane is fastest, but uninsured -----------------------------------
def race_bg(c, t, active):
    for i in range(3):
        y = 260 + i * 220
        box(c, 140, y - 70, 1640, 140, (.92, .88, .80), 70, .9 if i == active else .5)
        line(c, [(220, y), (1500, y)], (.80, .74, .64), 4, dash=[20, 18])
    # hospital at finish
    box(c, 1560, 120, 260, 700, (.95, .95, .96), 18, line=(.72, .72, .74), lw=4)
    hospital_cross(c, 1690, 230, 50)
    text(c, "₹30,000", 1690, 360, 46, RED)


def s16(c, S):
    t = S.t; a29 = S.at(29); a30 = S.at(30)
    ph = seg(t, a29 - .3, a29 + .3)
    if ph < 1:
        c.save(); c.push_group()
        race_bg(c, t, 0)
        u = eio(seg(t, .3, 1.6))
        tin(c, 260 + 1260 * u, 260 + 60, .42)
        stopwatch(c, 300, 700, 90, seg(t, .3, 1.6) * .08)
        tag(c, "MINUTES", 520, 700, 44, a=seg(t, 1.6, 2.0))
        if u >= 1: check(c, 1690, 470, 1.4, p=seg(t, 1.6, 2.0))
        c.pop_group_to_source(); c.paint_with_alpha(1 - ph); c.restore()
    if ph > 0:
        cx, fy = 760, 700
        shr = seg(t, a30, a30 + 2.5)
        Ls = 700 * (1 - .032 * shr)
        shadow(c, cx + 60, fy + 10, Ls, a=.30 * ph, h=110)
        c.save(); c.translate(cx, fy); c.scale(ph, ph); tin(c, 0, 0, 1.3); c.restore()
        for k, (lab, col, px, py) in enumerate((("THEFT", INK, 360, 260), ("FIRE", EMBER, 760, 150), ("FLOOD", BLUE, 1160, 260))):
            tag(c, lab, px, py, 46, fg=col, a=seg(t, a29 + .2 + .3 * k, a29 + .6 + .3 * k) * (1 - seg(t, a30, a30 + .5)))
        tag(c, "NO INSURANCE", 1500, 420, 48, fg=RED, a=seg(t, a29 + 1.2, a29 + 1.6) * (1 - seg(t, a30, a30 + .5)))
        if t > a30:
            big(c, "NOTES: ₹50,000", cx, 200, 60, INK, a=seg(t, a30, a30 + .5))
            tag(c, "BUYS ABOUT " + format_inr(round(50000 - 1600 * shr, -2)), 1350, 640, 48, fg=EMBER, a=seg(t, a30, a30 + .5))


# 17 ---- savings lane: UPI beam to hospital --------------------------------------------
def s17(c, S):
    t = S.t; a32 = S.at(32); a33 = S.at(33)
    race_bg(c, t, 1)
    phone(c, 360, 480, .7, screen=(.92, .96, 1))
    text(c, "UPI", 360, 420, 52, BLUE)
    if t > .8:
        for k in range(8):
            u = ((t - .8) * 1.2 + k / 8) % 1
            dot(c, 460 + (1560 - 460) * u, 480 - 60 * math.sin(math.pi * u), 10, BLUE, 1 - u * .5)
    check(c, 1690, 480, 1.4, p=seg(t, 1.6, 2.1))
    if t > a32:
        # limit gauge: a bar to ₹5 lakh with ₹30,000 marker
        g = seg(t, a32, a32 + 1.2)
        box(c, 560, 680, 900, 46, (.88, .86, .82), 23)
        box(c, 560, 680, 900 * eo(g), 46, BLUE, 23, .8)
        text(c, "₹5 LAKH PER PAYMENT TO A HOSPITAL", 1010, 790, 40, BLUE, a=g)
        x30 = 560 + 900 * 30000 / 500000
        line(c, [(x30, 660), (x30, 746)], RED, 6, a=g)
        text(c, "₹30,000", x30, 630, 38, RED, a=g)
    if t > a33:
        big(c, "+₹685 INTEREST", 900, 120, 70, JADE, a=seg(t, a33, a33 + .5), pop=eob(seg(t, a33, a33 + .6)))


# 18 ---- FD lane: locked, must be broken ----------------------------------------------
def s18(c, S):
    t = S.t; a35 = S.at(35); a36 = S.at(36)
    box(c, 0, 820, W, H - 820, (.80, .76, .70), 0)
    ring = 200 / 365
    shake = 6 * math.sin(t * 30) * seg(t, a35, a35 + .4) * (1 - seg(t, a35 + .8, a35 + 1.2))
    c.save(); c.translate(960 + shake, 520)
    fdbox(c, 0, 0, 1.2, ring=ring, lock=1, crack=seg(t, a35 + .2, a35 + 2.0))
    c.restore()
    tag(c, "DAY 200 OF 365", 960, 140, 44)
    tag(c, "PREMATURE WITHDRAWAL", 960, 830, 46, fg=EMBER, a=seg(t, a35 + .4, a35 + 1.0))
    if t > a36:
        # fear: a slice of the bundle shown dotted with a question mark
        f = seg(t, a36, a36 + .6)
        bundle(c, 1560, 520, .6, label=None, a=f)
        c.save(); c.translate(1560 + 100, 520 - 70); c.set_dash([10, 8]); rr(c, -40, -60, 110, 150, 8); stroke(c, RED, 5, f); c.set_dash([]); c.restore()
        big(c, "?", 1680, 330, 120, RED, a=f)
        text(c, "Is the ₹50,000 cut?", 1560, 700, 42, RED, a=f)


# 19 ---- reading the rule: highlighter sweep + rate dial slides --------------------------
def s19(c, S):
    t = S.t; a38 = S.at(38); a39 = S.at(39)
    z = 1.0 + .08 * seg(t, 0, S.dur)
    c.save(); cam(c, z, -120 * seg(t, a38, a39), 0)
    # the document page
    box(c, 260, 60, 900, 860, PAPER, 10, line=(.74, .72, .66), lw=3)
    text(c, "RESERVE BANK OF INDIA", 710, 120, 36, MUTED)
    text(c, "Interest Rate on Deposits", 710, 175, 40, INK)
    text(c, "Directions", 710, 222, 40, INK)
    for k in range(11):
        y = 300 + k * 50
        wv = 760 - (k * 97) % 200
        box(c, 320, y, wv, 14, (.80, .80, .78), 6)
    # highlighted rule line
    hl = seg(t, 1.0, 3.0)
    box(c, 312, 540, 800 * hl, 86, (1, .86, .25), 8, .55)
    text(c, "premature withdrawal: rate for the", 330, 566, 36, INK, align='l', a=seg(t, .6, 1.2))
    text(c, "period the deposit actually stayed", 330, 602, 36, INK, align='l', a=seg(t, .6, 1.2))
    c.restore()
    # rate dial slides from 1-year to 200 days
    if t > a38 - .5:
        g = seg(t, a38, a38 + 1.6)
        cx, cy, R = 1520, 520, 230
        dot(c, cx, cy, R + 20, PAPER); c.new_path(); c.arc(cx, cy, R + 20, 0, TAU); stroke(c, MOON, 6)
        for k, (lab, ang) in enumerate((("200 DAYS", -2.4), ("1 YEAR", -.6))):
            text(c, lab, cx + (R - 70) * math.cos(ang), cy + (R - 70) * math.sin(ang), 36, INK)
        ang = -.6 + (-2.4 + .6) * eio(g)
        line(c, [(cx, cy), (cx + (R - 10) * math.cos(ang), cy + (R - 10) * math.sin(ang))], EMBER, 12)
        dot(c, cx, cy, 18, INK)
        text(c, "NOT 6.5%" if g > .5 else "6.5%", cx, cy + 140, 44, EMBER)


# 20 ---- penalty: splitter machine cuts 0.50% ---------------------------------------------
def s20(c, S):
    t = S.t; a41 = S.at(41); a42 = S.at(42)
    draw_motion(c, "splitter_machine", 960, 470, 1.25, seg(t, a41, a41 + 2.6), t, PAL)
    big(c, "5.65%", 330, 380, 96, INK, a=1 - seg(t, a42, a42 + .4))
    text(c, "SBI rate card,", 330, 470, 38, MUTED, a=1 - seg(t, a42, a42 + .4))
    text(c, "180–210 days", 330, 520, 38, MUTED, a=1 - seg(t, a42, a42 + .4))
    if t > a41:
        tag(c, "PENALTY −0.50%", 470, 760, 44, fg=RED, a=seg(t, a41 + 1.2, a41 + 1.8))
        text(c, "deposits up to ₹5 lakh", 470, 840, 36, MUTED, a=seg(t, a41 + 1.4, a41 + 2))
    if t > a42:
        big(c, "5.15%", 1590, 380, 110, JADE, a=seg(t, a42, a42 + .5), pop=eob(seg(t, a42, a42 + .6)))
        tag(c, "FOR 200 DAYS", 1450, 760, 44, fg=JADE, a=seg(t, a42 + .3, a42 + .8))


# 21 ---- interest pile ₹1,411, scissors take ₹137, ₹50,000 untouched ---------------------
def s21(c, S):
    t = S.t; a44 = S.at(44)
    floor = 700
    # the untouched bundle glowing
    g = seg(t, a44, a44 + 1)
    bundle(c, 600, 500, 1.1, label=None)
    c.save(); rr(c, 600 - 250, 500 - 210, 500, 330, 20); c.set_dash([16, 10]); stroke(c, JADE, 6, .3 + .7 * g); c.set_dash([]); c.restore()
    tag(c, "₹50,000 UNTOUCHED", 600, 770, 46, fg=JADE, a=g)
    # coin pile grows
    n = 1 + int(14 * eo(seg(t, .2, 2.0)))
    top = coin_stack(c, 1350, floor, n, r=60)
    for k in range(3):
        u = (t * 1.3 + k / 3) % 1
        if t < 2.0: coin(c, 1350 + 20 * math.sin(k), 200 + (top - 200) * u, 30, t * 6 + k)
    big(c, "₹" + f"{int(1411 * eo(seg(t, .2, 2.0))):,}", 1350, top - 70, 72, INK)
    if t > a44 - .2:
        # scissors snip a thin slice of coins
        s = seg(t, a44 - .2, a44 + .8)
        scissors(c, 1520, floor - 90, 1.1, abs(math.sin(s * math.pi * 3)), rot=3.14)
        coin(c, 1600 + 120 * eo(s), floor - 60 + 80 * eo(s), 30, s * 6)
        tag(c, "−₹137 PENALTY", 1660, floor + 90, 46, fg=RED, a=s)


# 22 ---- KEY REVEAL: coin stacks race, FD broken vs savings ------------------------------
def s22(c, S):
    t = S.t; a46 = S.at(46); a47 = S.at(47)
    floor = 760
    dim = 1 - .55 * seg(t, 0, a46 - .2)
    # spotlight
    c.set_source_rgba(.10, .10, .14, .55 * seg(t, 0, .8)); c.rectangle(0, 0, W, H); c.fill()
    for x, col in ((560, BLUE), (1360, JADE)):
        g = cairo.RadialGradient(x, floor - 200, 40, x, floor - 200, 420)
        g.add_color_stop_rgba(0, 1, .97, .88, .55 * seg(t, .6, 1.4)); g.add_color_stop_rgba(1, 1, .97, .88, 0)
        c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    p = eo(seg(t, a46 + .2, a46 + 3.0))
    nS = 1 + 9 * p; nF = 1 + 19 * p
    tS = coin_stack(c, 560, floor, nS, r=80)
    tF = coin_stack(c, 1360, floor, nF, r=80)
    text(c, "SAVINGS", 560, floor + 60, 46, PAPER); text(c, "FD, BROKEN EARLY", 1360, floor + 60, 46, PAPER)
    text(c, "₹" + f"{int(685 * p):,}", 560, tS - 70, 64, (1, .88, .5), a=seg(t, a46 + .2, a46 + .6))
    text(c, "₹" + f"{int(1411 * p):,}", 1360, tF - 70, 64, (1, .88, .5), a=seg(t, a46 + .2, a46 + .6))
    if t > a46 + 3.0:
        big(c, "ABOUT 2×", 960, 420, 100, (1, .80, .30), pop=eob(seg(t, a46 + 3.0, a46 + 3.6)))
    if t > a47:
        text(c, "5.15%  vs  2.5%", 960, 530, 50, PAPER, a=seg(t, a47, a47 + .5))


# 23 ---- FD closed in the app, money slides to savings ----------------------------------
def s23(c, S):
    t = S.t
    phone(c, 960, 470, 1.6)
    # inside phone: FD card slides down into passbook
    u = eio(seg(t, 1.0, 3.0))
    c.save(); rr(c, 960 - 170, 470 - 320, 340, 624, 10); c.clip()
    box(c, 810, 190 + 300 * u, 300, 120, JADE, 12, 1 - .6 * seg(u, .7, 1))
    text(c, "CLOSE FD", 960, 250 + 300 * u, 40, PAPER, a=1 - seg(u, .7, 1))
    box(c, 810, 560, 300, 140, BLUE, 12)
    text(c, "SAVINGS", 960, 600, 40, PAPER)
    text(c, "₹51,411" if u > .9 else "₹0", 960, 655, 40, (1, .9, .5))
    c.restore()
    tag(c, "NET BANKING, AT MANY BANKS", 960, 60 + 0, 40)
    dot(c, 960, 470 + 310, 0, INK)


# 24 ---- when the answer changes: three switches -----------------------------------------
def s24(c, S):
    t = S.t; a50 = S.at(50); a51 = S.at(51); a52 = S.at(52)
    cols = (340, 960, 1580)
    # 1: 7-day clock
    q = eob(seg(t, a50, a50 + .6))
    c.save(); c.translate(cols[0], 470); c.scale(q, q)
    stopwatch(c, 0, 0, 170, seg(t, a50, a50 + 2.0) * 7 / 365 * 20)
    text(c, "7 DAYS", 0, 230, 46, INK)
    c.restore()
    if t > a50 + 1.2: tag(c, "INTEREST ₹0", cols[0], 820, 44, fg=RED, a=seg(t, a50 + 1.2, a50 + 1.7))
    # 2: ₹5 lakh gate, penalty dial doubles
    q = eob(seg(t, a51, a51 + .6))
    c.save(); c.translate(cols[1], 470); c.scale(q, q)
    box(c, -200, -220, 30, 400, INK, 8); box(c, 170, -220, 30, 400, INK, 8)
    gate = seg(t, a51 + .5, a51 + 1.5)
    box(c, -170, -220, 340, 30, EMBER, 6)
    text(c, "ABOVE ₹5 LAKH", 0, -280, 40, INK)
    bundle(c, 0, 60, .5 + .25 * gate, label=None)
    c.restore()
    if t > a51 + 1: tag(c, "PENALTY 1%", cols[1], 820, 44, fg=RED, a=seg(t, a51 + 1, a51 + 1.5))
    # 3: branch door with opening hours
    q = eob(seg(t, a52, a52 + .6))
    c.save(); c.translate(cols[2], 470); c.scale(q, q)
    box(c, -170, -230, 340, 430, (.84, .78, .68), 10, line=INK, lw=4)
    box(c, -110, -150, 220, 350, MOON, 6)
    text(c, "BANK", 0, -190, 40, INK)
    box(c, -90, -70, 180, 90, PAPER, 8)
    text(c, "CLOSED", 0, -25, 34, RED)
    moon(c, 120, -320, 40)
    c.restore()
    if t > a52 + 1: tag(c, "WAITS FOR MORNING", cols[2], 820, 44, a=seg(t, a52 + 1, a52 + 1.5))


# 25 ---- rewind: full year, three shadows against prices (chart 3) ----------------------
def s25(c, S):
    t = S.t; a54 = S.at(54); a55 = S.at(55); a56 = S.at(56); a57 = S.at(57); a58 = S.at(58)
    # rewind lines in the first second
    if t < 1.2:
        for k in range(14):
            y = (k * 83 + t * 1600) % H
            line(c, [(0, y), (W, y)], (.5, .5, .55), 3, .25 * (1 - t / 1.2))
        [(c.new_path(), c.move_to(960 + dx, 110), c.line_to(960 + dx, 190), c.line_to(900 + dx, 150), c.close_path(), fill(c, INK, 1 - seg(t, .8, 1.2))) for dx in (0, 60)]
    rows = ((a54, 50000, 47094, "TIN"), (a55, 51260, 48280, "SAVINGS"), (a56, 53330, 50230, "FD"))
    Y0 = 260
    kx = 1150 / 54000
    for i, (st, notes, buys, nm) in enumerate(rows):
        y = Y0 + i * 200
        q = seg(t, st, st + 1.2)
        if q <= 0: continue
        if i == 0: tin(c, 230, y + 70, .35)
        elif i == 1: passbook(c, 230, y, .26)
        else: fdbox(c, 230, y + 20, .26)
        # notes bar (object) then shadow (buys) beneath
        box(c, 380, y - 48, notes * kx * eo(q), 56, NOTE500, 8, line=(.55, .54, .51), lw=2)
        text(c, format_inr(notes), 400 + notes * kx * eo(q), y - 20, 38, INK, align='l', a=seg(q, .6, 1))
        shadow(c, 380, y + 16, buys * kx * eo(seg(t, st + .8, st + 2)) - 60, a=.32, h=40)
        text(c, "buys " + format_inr(buys), 400 + buys * kx, y + 38, 36, EMBER, align='l', a=seg(t, st + 1.6, st + 2.2))
    # today's-prices line at ₹50,000
    xl = 380 + 50000 * kx
    if t > a55:
        line(c, [(xl, 180), (xl, 860)], INK, 4, a=seg(t, a55, a55 + .5), dash=[14, 10])
        text(c, "₹50,000 of today's prices", xl, 150, 38, INK, a=seg(t, a55, a55 + .5))
    if t > a57:
        check(c, 1820, Y0 + 400 + 30, 1.0, p=seg(t, a57, a57 + .6))
    if t > a58:
        # food line jumps right
        xf = 380 + 50000 * 1.0904 * kx
        line(c, [(xf, 180), (xf, 860)], EMBER, 6, a=seg(t, a58, a58 + .5))
        tag(c, "FOOD AT 9%", xf, 900, 40, fg=EMBER, a=seg(t, a58, a58 + .5))


# 26 ---- DICGC umbrella over the bank, rain on the tin -----------------------------------
def s26(c, S):
    t = S.t; a61 = S.at(60); a62 = S.at(61); a63 = S.at(62)
    draw_motion(c, "umbrella", 1250, 430, 1.05, seg(t, a61 - .3, a61 + 1.5), t, PAL)
    if t > a62:
        passbook(c, 1170, 690, .25)
        fdbox(c, 1340, 710, .25)
    if t > a61:
        tag(c, "DICGC: UP TO ₹5 LAKH PER BANK", 1250, 90, 44, fg=JADE, a=seg(t, a61, a61 + .6))
    # tin in the rain, left
    tin(c, 420, 760, .9)
    for k in range(18):
        u = (t * 1.1 + k * .13) % 1
        x = 200 + (k * 37) % 440
        line(c, [(x, 120 + 640 * u), (x - 8, 160 + 640 * u)], BLUE, 4, .6)
    if t > a63: tag(c, "NO COVER", 420, 860, 44, fg=RED, a=seg(t, a63, a63 + .5))
    elif t > 0.3: tag(c, "IF A BANK FAILS", 420, 160, 40, a=seg(t, .3, .9))


# 27 ---- recap: the trade triangle --------------------------------------------------------
def s27(c, S):
    t = S.t; a65 = S.at(64)
    cx, cy, R = 960, 500, 330
    rot = .15 * math.sin(t * .6)
    pts = [(cx + R * math.cos(-math.pi / 2 + k * TAU / 3 + rot), cy + R * math.sin(-math.pi / 2 + k * TAU / 3 + rot)) for k in range(3)]
    line(c, pts + [pts[0]], (.70, .64, .54), 8)
    labs = ("SPEED", "COST", "WORTH")
    objs = (0, 1, 2)
    for k, (x, y) in enumerate(pts):
        q = eob(seg(t, .3 + .4 * k, .9 + .4 * k))
        dot(c, x, y, 90 * q, PAPER); c.new_path(); c.arc(x, y, 90 * q, 0, TAU); stroke(c, AMBER, 5, q)
        text(c, labs[k], x, y, 38, INK, a=q)
    # winners travel: tin to speed, passbook middle, fd to worth
    hl = int(t / 1.6) % 3
    for k, (x, y) in enumerate(pts):
        if k == hl and t < a65:
            c.new_path(); c.arc(x, y, 104, 0, TAU); stroke(c, EMBER, 8, .8)
    tin(c, 330, 860, .45); passbook(c, 960, 860 - 40, .2); fdbox(c, 1590, 860 - 30, .22)
    text(c, "fastest", 330, 930, 36, INK); text(c, "steady", 960, 930, 36, INK); text(c, "highest", 1590, 930, 36, INK)
    if t > a65:
        tag(c, "EACH HOME TRADES ONE FOR ANOTHER", 960, 90, 42, a=seg(t, a65, a65 + .6))


# 28 ---- close: the question, then next video ---------------------------------------------
def s28(c, S):
    t = S.t; a67 = S.at(66)
    floor = draw_place(c, W, H, "home", STYLE, False, t)
    # three homes in a row on a shelf, lids/pages breathing
    box(c, 360, 560, 1200, 26, (.45, .31, .20), 6)
    tin(c, 560, 560, .7, lid=.3 + .3 * math.sin(t * 1.5) ** 2)
    passbook(c, 960, 440, .32, open_p=.5 + .5 * math.sin(t * 1.2) ** 2)
    fdbox(c, 1360, 450, .32, ring=(t * .1) % 1)
    big(c, "Where was it kept?", 960, 140, 76, INK, a=seg(t, .3, .9))
    big(c, "How long did it take?", 960, 240, 60, EMBER, a=seg(t, 1.6, 2.2))
    if t > a67:
        # RBI rate arrow travelling to a loan
        u = eio(seg(t, a67, a67 + 2.5))
        line(c, [(360, 650), (360 + 1200 * u, 650 - 40 * math.sin(math.pi * u))], AMBER, 10)
        tag(c, "RBI RATE", 360, 650, 44); tag(c, "LOANS", 1560, 650, 44, a=seg(u, .8, 1))


SCENES = [  # (fn, first line index)
    (s01, 0), (s02, 1), (s03, 2), (s04, 4), (s05, 6), (s06, 8), (s07, 9), (s08, 10), (s09, 12), (s10, 13),
    (s11, 15), (s12, 17), (s13, 21), (s14, 24), (s15, 26), (s16, 28), (s17, 31), (s18, 34), (s19, 37), (s20, 40),
    (s21, 43), (s22, 45), (s23, 48), (s24, 49), (s25, 53), (s26, 59), (s27, 63), (s28, 65),
]
