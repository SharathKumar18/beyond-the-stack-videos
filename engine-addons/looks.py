"""
v5.3 looks: choose style + background + place + people on purpose, so that two videos
from the same channel never look like one template.

  look  = pick_look(topic, "long" | "short", recent=[last looks' ids])   # what to use
  style = look.style()                                                   # ink already fits the background
  draw_place(ctx, w, h, look.place, style, look.is_dark, t)              # where the story happens
  draw_character(ctx, x, foot_y, scale, t, cast(seed, i), pose, mood)    # who it happens to
"""
import dataclasses
import hashlib
import math
import random
from typing import Dict, List, Sequence, Tuple

from .primitives import rounded_rect_path
from .styles import BACKGROUNDS, StyleConfig, get_background, get_style

MAG, CINE, COMIC, BLUE, PAPER, NIGHT = (
    "modern_editorial_vector", "cinematic_illustrated_2d", "hand_drawn_comic_motion",
    "technical_blueprint_motion", "layered_paper_cut_2d", "night_news_blueprint")

# Lets this file work with an older engine/ too
BACKGROUNDS.setdefault("dark_green_honeycomb", dict(kind="honeycomb", base=(0.047, 0.180, 0.137), line=(0.090, 0.263, 0.204), is_dark=True))

BACKGROUNDS_FOR = {
    "long": ("beige_honeycomb", "light_grid"),
    "short": ("dark_green_honeycomb", "dark_blueprint", "light_blueprint"),
}
PLACES = ("shop", "home", "bank", "street", "desk", "phone")

# Story type -> (keywords, styles that suit it best first, places that suit it best first)
STORY_TYPES: Dict[str, Tuple[Tuple[str, ...], Tuple[str, ...], Tuple[str, ...]]] = {
    "scam":     (("scam", "fraud", "arrest", "kyc", "fake", "stolen", "telegram", "trap", "pin", "wrong upi", "mis-sold", "double"),
                 (NIGHT, COMIC, CINE), ("phone", "home", "street")),
    "document": (("slip", "bill", "agreement", "policy", "report", "notice", "return", "offer letter", "claim", "nominee", "will", "tds", "regime"),
                 (MAG, BLUE, PAPER), ("desk", "bank", "home")),
    "mechanism": (("emi", "interest", "rate", "how", "inside", "works", "inflation", "compounding", "score", "cibil", "mutual fund", "nifty", "share", "charges"),
                 (BLUE, MAG, COMIC), ("bank", "desk", "phone")),
    "family":   (("family", "child", "parents", "wedding", "salary", "home", "house", "rent", "groceries", "lost your job", "couples", "hospital", "daughter"),
                 (PAPER, CINE, MAG), ("home", "shop", "street")),
    "versus":   ((" vs ", " or ", "which", "compared", "same salary", "better"),
                 (COMIC, PAPER, MAG), ("shop", "street", "bank")),
    "journey":  (("retire", "years", "plan", "start", "first", "save", "goal", "sip", "ppf", "gold"),
                 (CINE, PAPER, BLUE), ("street", "home", "shop")),
}


@dataclasses.dataclass(frozen=True)
class Look:
    style_key: str
    bg_key: str
    place: str
    accent: int          # which of the style's four accents leads
    story_type: str

    @property
    def id(self) -> str:
        return f"{self.style_key}|{self.bg_key}|{self.place}|{self.accent}"

    @property
    def is_dark(self) -> bool:
        return bool(get_background(self.bg_key).get("is_dark", False))

    def style(self) -> StyleConfig:
        return style_for_background(self.style_key, self.bg_key, self.accent)


def style_for_background(style_key: str, bg_key: str, accent: int = 0) -> StyleConfig:
    """Any style on any background, with ink that can be read there. Leads with accents[accent]."""
    s = get_style(style_key)
    dark = bool(get_background(bg_key).get("is_dark", False))
    ink_is_light = sum(s.ink) / 3 > 0.5
    ch = {}
    if dark and not ink_is_light:
        ch = dict(ink=(0.96, 0.97, 0.99), ink_muted=(0.72, 0.78, 0.84), card_bg=(0.09, 0.15, 0.20), card_border=(0.34, 0.44, 0.52))
    elif not dark and ink_is_light:
        ch = dict(ink=(0.094, 0.118, 0.153), ink_muted=(0.34, 0.38, 0.44), card_bg=(1.0, 1.0, 1.0), card_border=(0.78, 0.78, 0.76))
    acc = list(s.accents)
    acc = acc[accent % 4:] + acc[:accent % 4]
    target = 0.50 if dark else 0.42            # keep accents readable as text on this background
    fixed = []
    for c in acc:
        lum = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
        if dark and lum < target:
            k = (target - lum) / max(1e-6, 1 - lum)
            c = tuple(v + (1 - v) * k for v in c)
        elif not dark and lum > target:
            c = tuple(v * target / lum for v in c)
        fixed.append(c)
    return dataclasses.replace(s, accents=tuple(fixed), **ch)


def story_type(topic: str) -> str:
    text = f" {topic.lower()} "
    score = {k: sum(text.count(w) for w in kw) for k, (kw, _, _) in STORY_TYPES.items()}
    best = max(score, key=lambda k: score[k])
    return best if score[best] else "journey"


def pick_look(topic: str, video: str = "long", recent: Sequence[str] = ()) -> Look:
    """
    Best-fitting look that differs from the recent ones (ids, oldest first, newest last).
    Hard rules: never the last video's background; never a style or place used in the last two.
    """
    kind = story_type(topic)
    _, styles, places = STORY_TYPES[kind]
    styles = styles + tuple(s for s in (MAG, CINE, COMIC, BLUE, PAPER, NIGHT) if s not in styles)
    places = places + tuple(p for p in PLACES if p not in places)
    old = [r.split("|") for r in recent if r.count("|") == 3]
    last_bg = old[-1][1] if old else None
    near = old[-2:]
    seed = int(hashlib.sha1(topic.encode()).hexdigest(), 16)

    def age(col, val):                          # videos since it was last used
        for n, r in enumerate(reversed(old)):
            if r[col] == val:
                return n
        return 99

    style = min((s for s in styles if s not in [r[0] for r in near]),
                key=lambda s: styles.index(s) + (4 if age(0, s) < 4 else 0))
    place = min((p for p in places if p not in [r[2] for r in near]),
                key=lambda p: places.index(p) + (3 if age(2, p) < 4 else 0))
    bgs = [b for b in BACKGROUNDS_FOR[video] if b != last_bg]
    bg = max(bgs, key=lambda b: (age(1, b), -bgs.index(b)))
    accents = [a for a in range(4) if str(a) not in [r[3] for r in old if r[0] == style][-2:]]
    return Look(style, bg, place, accents[seed % len(accents)], kind)


# ---------------------------------------------------------------------------
# People: 6 outfits x 6 hair styles x skin tones x moods, instead of one stock man
# ---------------------------------------------------------------------------
SKINS = ((0.55, 0.36, 0.25), (0.66, 0.45, 0.32), (0.76, 0.54, 0.39), (0.84, 0.63, 0.47))
CLOTH = ((0.80, 0.27, 0.24), (0.16, 0.45, 0.62), (0.90, 0.62, 0.16), (0.22, 0.52, 0.38),
         (0.52, 0.30, 0.56), (0.86, 0.45, 0.30), (0.25, 0.32, 0.52), (0.74, 0.70, 0.60))
OUTFITS = ("shirt", "kurta", "saree", "uniform", "tshirt", "salwar")
HAIR = {"saree": ("bun", "long", "grey_bun"), "salwar": ("long", "bun", "plait")}


def cast(seed: str, i: int = 0) -> Dict:
    """Person number i for this video. The same seed gives the same person in every scene."""
    r = random.Random(f"{seed}-{i}")
    outfit = OUTFITS[(int(hashlib.sha1(seed.encode()).hexdigest(), 16) + i * 2 + i // 3) % len(OUTFITS)]
    hair = r.choice(HAIR.get(outfit, ("short", "side", "grey", "bald", "cap", "curly")))
    c = r.sample(CLOTH, 2)
    return dict(outfit=outfit, hair=hair, skin=r.choice(SKINS), top=c[0], second=c[1],
                glasses=r.random() < 0.3, beard=outfit in ("shirt", "kurta", "tshirt", "uniform") and r.random() < 0.4,
                build=r.uniform(0.9, 1.14))


def draw_character(ctx, x: float, foot_y: float, scale: float, t: float, who: Dict,
                   pose: str = "idle", mood: str = "calm", facing: int = 1, outline: float = 0.0):
    """pose: idle | walk | point | phone | carry | sit | cheer.  mood: calm | happy | worried | shocked.  ~300 px tall at scale 1."""
    TAU = 2 * math.pi
    skin, top, sec, b = who["skin"], who["top"], who["second"], who["build"]
    hair_col = (0.62, 0.62, 0.62) if "grey" in who["hair"] else (0.10, 0.08, 0.08)
    walk = pose == "walk"
    sw = math.sin(t * 5.4) * 20 if walk else 0.0
    bob = abs(math.sin(t * 5.4)) * -6 if walk else math.sin(t * 2.0) * 1.6
    drop = 58 if pose == "sit" else 0

    def fill(c):
        ctx.set_source_rgb(*c)
        if outline:
            ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.08); ctx.set_line_width(outline); ctx.stroke()
        else:
            ctx.fill()

    def limb(p, c, lw):
        for col, wd in (((0.06, 0.06, 0.08), lw + 2 * outline), (c, lw)) if outline else ((c, lw),):
            ctx.set_source_rgb(*col); ctx.set_line_width(wd); ctx.move_to(*p[0])
            for q in p[1:]:
                ctx.line_to(*q)
            ctx.stroke()

    ctx.save(); ctx.translate(x, foot_y); ctx.scale(scale * facing, scale)
    ctx.set_line_cap(1); ctx.set_line_join(1)
    ctx.save(); ctx.scale(1, 0.2); ctx.arc(0, 0, 60, 0, TAU); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill(); ctx.restore()
    ctx.translate(0, bob + drop)
    dark = tuple(v * 0.62 for v in sec)
    skirt = who["outfit"] == "saree"
    if pose == "sit":
        rounded_rect_path(ctx, -44, -82, 84, 16, 6); fill((0.46, 0.31, 0.20))
        for sx in (-34, 30):
            limb([(sx, -66), (sx, -drop)], (0.36, 0.24, 0.16), 8)
        limb([(-14, -96), (34, -88), (36, -drop - 6)], dark if not skirt else top, 26); limb([(10, -96), (56, -88), (58, -drop - 6)], dark if not skirt else top, 26)
    elif skirt:
        ctx.move_to(-30 * b, -118); ctx.curve_to(-40, -60, -46 + sw * .4, -20, -44 + sw * .5, -6)
        ctx.line_to(44 + sw * .5, -6); ctx.curve_to(46, -30, 38, -70, 30 * b, -118); ctx.close_path(); fill(top)
        ctx.set_source_rgb(*sec); ctx.set_line_width(7); ctx.move_to(-43 + sw * .5, -14); ctx.line_to(43 + sw * .5, -14); ctx.stroke()
    else:
        loose = who["outfit"] in ("salwar", "kurta")
        limb([(-13, -104), (-16 + sw, -12)], sec if loose else dark, 30 if loose else 23)
        limb([(13, -104), (16 - sw, -12)], sec if loose else dark, 30 if loose else 23)
        for fx in (-16 + sw, 16 - sw):
            limb([(fx, -5), (fx + 13, -5)], (0.13, 0.11, 0.11), 11)
    h = who["hair"]                                          # long hair falls behind the body
    if h in ("long", "plait"):
        rounded_rect_path(ctx, -36, -276, 64, 128 if h == "long" else 60, 26); fill(hair_col)
        if h == "plait":
            limb([(-30, -230), (-47, -180), (-42, -128)], hair_col, 13)
    arm = skin if who["outfit"] in ("tshirt", "saree") else top
    hands = {"point": (92, -196), "phone": (50, -190), "carry": (56, -112), "cheer": (66, -274)}
    rx, ry = hands.get(pose, (46 - sw * .5, -112))
    lx, ly = (-66, -274) if pose == "cheer" else (-46 + sw * .5, -112)
    limb([(-31 * b, -188), (-50 * b, -(188 + abs(ly)) / 2), (lx, ly)], arm, 17)
    long_top = who["outfit"] in ("kurta", "salwar")
    rounded_rect_path(ctx, -38 * b, -208, 76 * b, 142 if long_top and pose != "sit" else 108, 24); fill(top)
    o = who["outfit"]
    if o == "saree":
        ctx.move_to(-36 * b, -196); ctx.line_to(-10, -207); ctx.line_to(37 * b, -118); ctx.line_to(20, -104); ctx.close_path(); fill(sec)
    elif o == "salwar":
        ctx.set_source_rgb(*sec); ctx.set_line_width(12); ctx.arc(0, -212, 27, 0.25, math.pi - 0.25); ctx.stroke()
        ctx.move_to(-22, -200); ctx.line_to(-28, -120); ctx.stroke()
    elif o == "uniform":
        ctx.set_source_rgb(*sec); ctx.rectangle(-38 * b, -152, 76 * b, 13); ctx.fill(); ctx.rectangle(10, -190, 17, 15); ctx.fill()
    elif o in ("shirt", "kurta"):
        ctx.set_source_rgba(1, 1, 1, .75); ctx.set_line_width(3.5); ctx.move_to(0, -200); ctx.line_to(0, -112 if o == "shirt" else -158); ctx.stroke()
        ctx.move_to(-13, -207); ctx.line_to(0, -194); ctx.line_to(13, -207); ctx.stroke()
    limb([(31 * b, -188), (54 * b if pose != "cheer" else 60, (-188 + ry) / 2 + (16 if pose in ("phone", "point") else 0)), (rx, ry)], arm, 17)
    for hx, hy in ((lx, ly), (rx, ry)):
        ctx.arc(hx, hy, 10.5, 0, TAU); fill(skin)
    if pose == "phone":
        rounded_rect_path(ctx, rx - 9, ry - 33, 23, 40, 5); fill((0.08, 0.09, 0.12))
    if pose == "carry":
        ctx.set_source_rgb(*sec); ctx.set_line_width(4); ctx.arc(rx, ry + 6, 14, math.pi, TAU); ctx.stroke()
        rounded_rect_path(ctx, rx - 25, ry + 8, 50, 58, 6); fill(sec)
    # head
    if "bun" in h:
        ctx.arc(-29, -266, 17, 0, TAU); fill(hair_col)
    limb([(0, -212), (0, -222)], skin, 20)
    ctx.arc(0, -248, 31, 0, TAU); fill(skin)
    ctx.set_source_rgb(*hair_col)
    if h == "cap":
        ctx.set_source_rgb(*sec); ctx.arc(0, -253, 33, math.pi, TAU); ctx.fill(); rounded_rect_path(ctx, 4, -259, 46, 9, 4); ctx.fill()
    elif h == "curly":
        for k in range(8):
            a = math.pi * (1 + k / 7); ctx.arc(29 * math.cos(a), -256 + 25 * math.sin(a), 12, 0, TAU); ctx.fill()
    elif h == "bald":
        for s in (-1, 1):
            ctx.arc(s * 28, -248, 8, 0, TAU); ctx.fill()
        ctx.arc(0, -248, 27, 0, TAU); ctx.set_source_rgb(*skin); ctx.fill()
    elif h == "side":
        ctx.move_to(-32, -244); ctx.curve_to(-36, -294, 34, -298, 32, -252); ctx.curve_to(12, -274, -10, -272, -32, -244); ctx.fill()
    else:
        ctx.arc(0, -252, 32, math.pi * 0.98, math.pi * 2.02); ctx.curve_to(14, -264, -14, -264, -32, -251); ctx.fill()
    if who["beard"]:
        ctx.set_source_rgb(*hair_col); ctx.arc(0, -245, 30, 0.35, math.pi - 0.35); ctx.curve_to(-16, -232, 16, -232, 28, -235); ctx.fill()
    blink = 0.15 if (t % 3.4) < 0.12 else 1.0
    big = 5.6 if mood == "shocked" else 3.7
    ink = (0.07, 0.07, 0.09)
    for ex in (-9, 14):
        ctx.save(); ctx.translate(ex, -249); ctx.scale(1, blink); ctx.arc(0, 0, big, 0, TAU); ctx.restore(); ctx.set_source_rgb(*ink); ctx.fill()
    ctx.set_line_width(3)
    if mood in ("worried", "shocked"):
        ctx.move_to(-15, -260); ctx.line_to(-4, -264); ctx.move_to(20, -260); ctx.line_to(9, -264); ctx.stroke()
    if mood == "shocked":
        ctx.arc(3, -230, 6, 0, TAU); ctx.fill()
    elif mood == "worried":
        ctx.arc(3, -223, 9, math.pi + .4, TAU - .4); ctx.stroke()
    elif mood == "happy":
        ctx.arc(3, -237, 11, .2, math.pi - .2); ctx.stroke()
    else:
        ctx.move_to(-4, -231); ctx.line_to(10, -232); ctx.stroke()
    if who["glasses"]:
        ctx.set_line_width(2.6)
        for ex in (-9, 14):
            ctx.arc(ex, -249, 9.5, 0, TAU); ctx.stroke()
        ctx.move_to(1, -249); ctx.line_to(4, -249); ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------------------
# Places: full settings, coloured by the style, so the story happens somewhere
# ---------------------------------------------------------------------------
def draw_place(ctx, w: int, h: int, place: str, style: StyleConfig, is_dark: bool, t: float = 0.0) -> float:
    """Draws the setting and returns the y of the floor, where feet go. Works in 16:9 and 9:16."""
    if place not in PLACES:
        raise ValueError(f"Unknown place '{place}'. Valid: {', '.join(PLACES)}")
    A, B, C, D = style.accents
    base = (0.10, 0.15, 0.20) if is_dark else (0.99, 0.98, 0.95)
    mix = lambda c, k: tuple(base[i] + (c[i] - base[i]) * k for i in range(3))
    floor = h * (0.80 if w > h else 0.70)
    u = min(w, h) / 1080.0
    lw = style.outline_width if style.character_style in ("comic", "blueprint") else 0

    def box(x, y, bw, bh, c, r=0.0):
        rounded_rect_path(ctx, x, y, bw, bh, max(0.1, r)); ctx.set_source_rgb(*c)
        if lw:
            ctx.fill_preserve(); ctx.set_source_rgb(*style.ink); ctx.set_line_width(lw); ctx.stroke()
        else:
            ctx.fill()

    ctx.save()
    if place != "phone":
        ctx.rectangle(0, floor, w, h - floor); ctx.set_source_rgb(*mix(B, 0.30)); ctx.fill()
        ctx.rectangle(0, floor, w, 5 * u); ctx.set_source_rgb(*mix(style.ink, 0.55)); ctx.fill()
    if place == "shop":
        x, bw, top = w * .46, w * .48, floor - 560 * u
        box(x, top, bw, 560 * u, mix(C, .22))
        n = 8
        for i in range(n):
            sx, sw = x - 16 * u + i * (bw + 32 * u) / n, (bw + 32 * u) / n
            ctx.move_to(sx, top - 10 * u); ctx.line_to(sx + sw, top - 10 * u); ctx.line_to(sx + sw, top + 62 * u)
            ctx.arc(sx + sw / 2, top + 62 * u, sw / 2, 0, math.pi); ctx.close_path()
            ctx.set_source_rgb(*(mix(A, .95) if i % 2 else mix((1, 1, 1), .9))); ctx.fill()
        for r in range(2):
            sy = top + (250 + r * 120) * u
            box(x + 24 * u, sy, bw - 48 * u, 9 * u, mix(style.ink, .6))
            k, px = 0, x + 40 * u
            while px < x + bw - 84 * u:
                hh = (46 + (k * 37 % 34)) * u
                box(px, sy - hh, 38 * u, hh, mix((A, B, C, D)[(k + r) % 4], .75), 5 * u); px += 54 * u; k += 1
        box(x - 20 * u, floor - 150 * u, bw + 40 * u, 150 * u, mix(B, .72), 6 * u)
    elif place == "home":
        box(w * .60, floor - 600 * u, 250 * u, 250 * u, mix(D, .35), 6 * u)
        ctx.set_source_rgb(*mix(style.ink, .6)); ctx.set_line_width(7 * u)
        ctx.move_to(w * .60 + 125 * u, floor - 600 * u); ctx.rel_line_to(0, 250 * u); ctx.move_to(w * .60, floor - 475 * u); ctx.rel_line_to(250 * u, 0); ctx.stroke()
        box(w * .54, floor - 190 * u, 480 * u, 26 * u, mix(C, .85), 8 * u)
        for lx in (30, 424):
            box(w * .54 + lx * u, floor - 164 * u, 24 * u, 164 * u, mix(C, .65))
        for k, (dx, bh) in enumerate(((90, 46), (190, 30), (300, 58))):
            box(w * .54 + dx * u, floor - (190 + bh) * u, 56 * u, bh * u, mix((A, B, D)[k], .85), 8 * u)
        box(w * .06, floor - 330 * u, 26 * u, 330 * u, mix(style.ink, .5))
        ctx.move_to(w * .06 - 70 * u, floor - 330 * u); ctx.rel_line_to(166 * u, 0); ctx.rel_line_to(-36 * u, -100 * u); ctx.rel_line_to(-94 * u, 0); ctx.close_path(); ctx.set_source_rgb(*mix(C, .9)); ctx.fill()
    elif place == "bank":
        x, bw = w * .44, w * .50
        ctx.move_to(x - 24 * u, floor - 480 * u); ctx.line_to(x + bw / 2, floor - 640 * u); ctx.line_to(x + bw + 24 * u, floor - 480 * u); ctx.close_path(); ctx.set_source_rgb(*mix(A, .85)); ctx.fill()
        box(x, floor - 480 * u, bw, 480 * u, mix(D, .22))
        n = 4 if w > h else 3
        for i in range(n):
            cx = x + (i + .5) * bw / n
            box(cx - 24 * u, floor - 440 * u, 48 * u, 440 * u, mix((1, 1, 1), .85 if not is_dark else .55), 6 * u); box(cx - 38 * u, floor - 456 * u, 76 * u, 24 * u, mix(A, .6))
        box(x + bw * .30, floor - 150 * u, bw * .40, 150 * u, mix(B, .75), 6 * u)
    elif place == "street":
        k, x = 0, -40 * u
        while x < w:
            bh = (260 + (k * 97 % 250)) * u
            box(x, floor - bh, 180 * u, bh, mix((D, A, C, B)[k % 4], .26))
            for wy in range(int(bh // (76 * u)) - 1):
                for wx in range(3):
                    box(x + (24 + wx * 50) * u, floor - bh + (30 + wy * 76) * u, 28 * u, 38 * u, mix(C, .85 if (k + wx * 2 + wy) % 3 else .3))
            x += 196 * u; k += 1
        ax = w * .74 + math.sin(t * .8) * 14 * u; ay = floor - 6 * u
        ctx.move_to(ax - 150 * u, ay - 40 * u); ctx.line_to(ax - 140 * u, ay - 210 * u); ctx.curve_to(ax - 60 * u, ay - 250 * u, ax + 60 * u, ay - 250 * u, ax + 80 * u, ay - 190 * u)
        ctx.line_to(ax + 140 * u, ay - 110 * u); ctx.line_to(ax + 150 * u, ay - 40 * u); ctx.close_path(); ctx.set_source_rgb(0.96, .76, .16); ctx.fill()
        box(ax - 146 * u, ay - 108 * u, 292 * u, 70 * u, (0.12, .42, .28), 12 * u); box(ax - 110 * u, ay - 200 * u, 90 * u, 84 * u, mix(style.ink, .35), 8 * u); box(ax + 4 * u, ay - 200 * u, 76 * u, 84 * u, mix(D, .4), 8 * u)
        for wx in (-92, 104):
            ctx.arc(ax + wx * u, ay - 30 * u, 34 * u, 0, 7); ctx.set_source_rgb(.10, .10, .12); ctx.fill(); ctx.arc(ax + wx * u, ay - 30 * u, 14 * u, 0, 7); ctx.set_source_rgb(.75, .75, .75); ctx.fill()
    elif place == "desk":
        ctx.save(); ctx.translate(w * (.68 if w > h else .60), floor - 330 * u); ctx.rotate(-.05)
        ctx.rectangle(-222 * u, -292 * u, 460 * u, 600 * u); ctx.set_source_rgba(0, 0, 0, .16); ctx.fill()
        box(-235 * u, -305 * u, 460 * u, 600 * u, (.995, .99, .97), 4 * u)
        box(-200 * u, -268 * u, 190 * u, 30 * u, A, 4 * u)
        for i in range(9):
            y = (-200 + i * 46) * u
            box(-200 * u, y, (150 + i * 53 % 90) * u, 12 * u, (.78, .78, .78), 5 * u); box(120 * u, y, 72 * u, 12 * u, (.62, .62, .62), 5 * u)
        ctx.restore()
        box(w * .06, floor - 26 * u, w * .88, 40 * u, mix(C, .75), 8 * u)
    else:                                                    # phone, close up
        pw, ph = 500 * u, 920 * u
        cx, cy = w * (.68 if w > h else .5), h * (.52 if w > h else .46)
        ctx.save(); ctx.translate(cx + (math.sin(t * 34) * 5 * u if t % 2.4 < .3 else 0), cy)
        rounded_rect_path(ctx, -pw / 2, -ph / 2, pw, ph, 58 * u); ctx.set_source_rgb(.05, .06, .08); ctx.fill()
        rounded_rect_path(ctx, -pw / 2 + 16 * u, -ph / 2 + 16 * u, pw - 32 * u, ph - 32 * u, 44 * u); ctx.set_source_rgb(*((.97, .97, .95) if not is_dark else (.13, .18, .23))); ctx.fill()
        box(-60 * u, -ph / 2 + 30 * u, 120 * u, 20 * u, (.05, .06, .08), 10 * u)
        for i, (bw, me) in enumerate(((330, 0), (270, 1), (350, 0))):
            p = max(0.0, min(1.0, t * 1.4 - i * .7))
            if p > 0:
                bx = (pw / 2 - 40 * u - bw * u) if me else (-pw / 2 + 40 * u)
                box(bx, (-300 + i * 150) * u + (1 - p) * 30 * u, bw * u, 112 * u, mix(B, .8) if me else mix(A, .85), 26 * u)
        ctx.restore(); floor = h * .94
    ctx.restore()
    return floor
