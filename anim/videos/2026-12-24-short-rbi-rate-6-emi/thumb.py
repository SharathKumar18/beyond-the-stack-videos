import sys, os
sys.argv = ['x', 'none']
exec(open(os.path.expanduser('~/work/short/film.py')).read().split("if __name__ == '__main__':")[0])
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
draw_background(c, W, H, BG)
over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(over)
# layout: centred stack - big 6% weight crushing a home-loan train, two-word hook top and bottom
RY = 1380
track(c, -40, 1120, RY, 0)
for k in range(3): wagon(c, 400 + k * 262, RY, 230, 150, WAGON if k % 2 else WAGON2, 0, sink=18)
house_loco(c, -70, RY, 1.55, 0, sink=18, smoke=False)
for k in range(9):
    a = math.pi + k * math.pi / 8.0; r1 = 330
    line(c, [(560 + r1 * math.cos(a), RY - 190 + .35 * r1 * math.sin(a)), (560 + (r1 + 90) * math.cos(a), RY - 190 + .35 * (r1 + 90) * math.sin(a))], ORANGE, 12)
weight(c, d, 560, RY - 52 - 150 + 18, 2.1)
box(c, 0, 120, W, 330, NAVY, 0)
text(d, "YOUR EMI", 540, 210, 130, (1, 1, 1))
text(d, "GOT HEAVIER?", 540, 350, 130, GOLD)
label_pill(c, d, "RBI REPO 6%", 540, 1560, 80, (1, 1, 1), A_RED)
buf = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(H, W, 4)[:, :, [2, 1, 0]].copy()
img = Image.alpha_composite(Image.fromarray(buf).convert("RGBA"), over).convert("RGB")
img.save(os.path.expanduser('~/work/short/thumbnail.png')); print('thumb ok')
