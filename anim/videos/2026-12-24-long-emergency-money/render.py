"""Render LONG-014 frames. usage: render.py frames <scene_idx> <t1,t2,...> | video <out.mp4> [from_scene to_scene]"""
import json, math, sys, os, subprocess
import numpy as np, cairo
sys.path.insert(0, '/home/claude/work/skill'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine.styles import get_background
from engine.primitives import draw_background
import scenes as SC
from lib import *

W, H, FPS = 1920, 1080, 30
P = os.path.dirname(os.path.abspath(__file__))
LJ = json.load(open(P + '/data/lines.json')) if os.path.exists(P + '/data/lines.json') else None
SCRIPT = json.load(open(P + '/data/script.json'))['lines']
if LJ is None:     # estimate timings from characters until the voice is ready
    tcur = .3; LJ = []
    for l in SCRIPT:
        d = len(l['tts']) / 15.5; LJ.append(dict(start=tcur, end=tcur + d)); tcur += d + {'s': .42, 'b': 1.0, 'r': .8}[l['gap']]
TOTAL = LJ[-1]['end'] + 2.0

bg_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
draw_background(cairo.Context(bg_surf), W, H, get_background(SC.LOOK.bg_key))

spans = []
for k, (fn, li) in enumerate(SC.SCENES):
    st = 0.0 if k == 0 else LJ[li]['start'] - 0.15
    en = TOTAL if k == len(SC.SCENES) - 1 else LJ[SC.SCENES[k + 1][1]]['start'] - 0.15
    spans.append((fn, st, en))


class St:
    def __init__(s, t, st, en): s.t, s.dur, s.T, s._st = t, en - st, st + t, st
    def at(s, i): return LJ[min(i, len(LJ) - 1)]['start'] - s._st
    def has(s, i): return i < len(LJ)


def caption(c, T):
    cur = None
    for i, l in enumerate(LJ):
        if l['start'] - .05 <= T <= l['end'] + .25: cur = i
    if cur is None: return
    words = SCRIPT[cur]['text'].split()
    l = LJ[cur]; prog = clamp((T - l['start']) / max(.1, l['end'] - l['start']))
    size = 50
    rows, row = [], []
    for wd in words:
        if text_w(c, ' '.join(row + [wd]), size) > 1560 and row: rows.append(row); row = []
        row.append(wd)
    rows.append(row)
    if len(rows) > 2:            # shrink rather than three rows
        size = 48
    bh = 74 * len(rows) + 26
    y0 = 1062 - bh
    wmax = max(text_w(c, ' '.join(r), size) for r in rows)
    box(c, 960 - wmax / 2 - 34, y0, wmax + 68, bh, (1, .99, .96), 22, .93, line=(.82, .78, .70), lw=2)
    total = sum(len(w) + 1 for w in words); acc = 0
    for ri, r in enumerate(rows):
        x = 960 - text_w(c, ' '.join(r), size) / 2; y = y0 + 50 + ri * 74
        for wd in r:
            on = acc / total <= prog + .02
            text(c, wd, x, y - 6, size, INK if on else (.55, .57, .60), align='l')
            x += text_w(c, wd + ' ', size); acc += len(wd) + 1


def frame(T):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_surface(bg_surf); c.paint()
    k = max(i for i, s in enumerate(spans) if s[1] <= T + 1e-6)
    fn, st, en = spans[k]
    c.save(); fn(c, St(T - st, st, en)); c.restore()
    # scene cross-fade from previous (first 0.25 s)
    if k > 0 and T - st < .25:
        a = 1 - (T - st) / .25
        s2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(s2); c2.set_source_surface(bg_surf); c2.paint()
        f0, s0, e0 = spans[k - 1]; c2.save(); f0(c2, St(T - s0, s0, e0)); c2.restore()
        c.set_source_surface(s2); c.paint_with_alpha(a)
    caption(c, T)
    # thin progress bar
    box(c, 0, 0, W * T / TOTAL, 6, AMBER, 0, .8)
    return surf


def to_rgb(surf):
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)
    return buf[:, :, [2, 1, 0]].copy()


if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        from PIL import Image
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        for k, (fn, st, en) in enumerate(spans):
            if len(sys.argv) > 3 and str(k) not in sys.argv[3].split(','): continue
            for lab, T in (('mid', st + (en - st) * .5), ('end', en - .3)):
                Image.fromarray(to_rgb(frame(T))).resize((960, 540)).save(f'{out}/s{k+1:02d}_{lab}.png')
        print('total', TOTAL, [(k + 1, round(s[1], 1), round(s[2] - s[1], 1)) for k, s in enumerate(spans)])
    elif sys.argv[1] == 'video':
        out = sys.argv[2]; a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(spans))
        t0 = spans[a][1]; t1 = spans[b - 1][2]
        n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
        cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', out]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for n in range(n0, n1):
            pr.stdin.write(to_rgb(frame(n / FPS)).tobytes())
        pr.stdin.close(); pr.wait(); print('ok', out, n1 - n0)
