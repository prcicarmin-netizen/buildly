"""Scene renderer for 'In this town... anything you sneeze on turns into cheese.'"""
import json, math, random, subprocess, sys, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from toy import *
from chars import *
from script import LINES, clean
SCENES = []

W, H = 1620, 2880
OW, OH = 1080, 1920
FPS = 30
TM = json.load(open('timing.json'))
L = TM['lines']
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'


def ls(i): return L[i - 1]['start']
def le(i): return L[i - 1]['end']


def wt(i, word, nth=0, end=False):
    k = 0
    for w, s, e in L[i - 1]['words']:
        if clean(w).lower().startswith(word.lower()):
            if k == nth:
                return e if end else s
            k += 1
    raise KeyError((i, word))


END_HOLD = 0.9
CARD = 2.8
T_END_STORY = le(len(L)) + END_HOLD
TOTAL = T_END_STORY + CARD


N = len(L)
import os
NEXT_EP = os.environ.get('NEXT_EP', 'Part 2')


def scene_bounds():
    b = [0.0]
    for i in range(2, N + 1):
        b.append(max(b[-1] + 0.5, ls(i) - 0.18))
    b.append(T_END_STORY)
    b.append(TOTAL)
    return b  # scene k (1..25) = [b[k-1], b[k]), card = [b[25], b[26])


BOUNDS = scene_bounds()


def p_(t, t0, d):
    return clamp01((t - t0) / d)


def lerp(a, b, x):
    return a + (b - a) * x


# ------------------------------------------------------------------ sprite utils
def with_alpha(spr, a):
    if a >= 0.999:
        return spr
    arr = np.asarray(spr).copy()
    arr[..., 3] = (arr[..., 3] * max(0, a)).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


def flipx(spr):
    return spr.transpose(Image.FLIP_LEFT_RIGHT)


def put(world, spr, x, yb, s=1.0, sx=1.0, sy=1.0, ang=0.0, shadow=True, alpha=1.0, anchor='b'):
    w, h = spr.size
    nw, nh = max(1, int(w * s * sx)), max(1, int(h * s * sy))
    img = spr.resize((nw, nh), Image.BILINEAR)
    if ang:
        img = img.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        img = with_alpha(img, alpha)
    if shadow:
        sh = soft_shadow_c(int(nw * 0.62), int(max(20, 70 * s)))
        world.alpha_composite(sh, (int(x - sh.size[0] / 2), int(yb - sh.size[1] / 2)))
    if anchor == 'b':
        world.alpha_composite(img, (int(x - img.size[0] / 2), int(yb - img.size[1])))
    else:
        world.alpha_composite(img, (int(x - img.size[0] / 2), int(yb - img.size[1] / 2)))


@lru_cache(maxsize=256)
def soft_shadow_c(w, h):
    return soft_shadow(w, h, alpha=0.3)


# ------------------------------------------------------------------ backgrounds
def sky_grad(top, bot, h=H, w=W):
    y = np.linspace(0, 1, h)[:, None, None]
    a = np.array(top, np.float32); b = np.array(bot, np.float32)
    arr = a * (1 - y) + b * y
    arr = np.broadcast_to(arr, (h, w, 3)).astype(np.uint8)
    return Image.fromarray(np.dstack([arr, np.full((h, w), 255, np.uint8)]), 'RGBA')


@lru_cache(maxsize=4)
def cloud(w, h, seed, color=(255, 255, 255)):
    rnd = random.Random(seed)
    blobs = [(rnd.uniform(0.22, 0.78) * w, rnd.uniform(0.45, 0.62) * h, rnd.uniform(0.15, 0.24) * w) for _ in range(7)]

    def fn(d, s):
        for (x, y, r) in blobs:
            d.ellipse([(x - r) * s, (y - r * 0.75) * s, (x + r) * s, (y + r * 0.75) * s], fill=255)
        d.rounded_rectangle([0.08 * w * s, 0.6 * h * s, 0.92 * w * s, 0.94 * h * s], 0.17 * h * s, fill=255)
    return custom(w, h, fn, color, bevel=h * 0.18, spec=0.25, amb=0.75)


@lru_cache(maxsize=4)
def tree(seed=0):
    c = Image.new('RGBA', (300, 460), (0, 0, 0, 0))
    paste(c, rrect(50, 200, 20, (130, 85, 50), bevel=12), 150, 360)
    g = [(80, 200, 120), (60, 180, 100), (100, 210, 110)][seed % 3]
    paste(c, ellipse(260, 240, g, bevel=60, spec=0.3), 150, 190)
    paste(c, ellipse(150, 140, tuple(min(255, v + 20) for v in g), bevel=40, spec=0.35), 110, 140)
    return c


HOUSE_COLS = [(255, 205, 220), (190, 225, 255), (255, 235, 170), (200, 240, 200), (230, 210, 255)]


@lru_cache(maxsize=4)
def bg_town(mood='day'):
    if mood == 'day':
        img = sky_grad((95, 180, 255), (205, 238, 255))
    elif mood == 'dusk':
        img = sky_grad((80, 60, 150), (255, 165, 120))
    else:
        img = sky_grad((95, 100, 120), (165, 165, 175))
    if mood == 'day':
        paste(img, soft_shadow(380, 380, alpha=0.6, blur=60).split()[3].point(lambda v: v) and flat(soft_shadow(380, 380, alpha=0.5, blur=70).split()[3], (255, 250, 200)), 1250, 420)
        paste(img, ellipse(240, 240, (255, 225, 90), bevel=50, spec=0.6, amb=0.8), 1250, 420)
    ccol = (255, 255, 255) if mood == 'day' else (255, 190, 200) if mood == 'dusk' else (150, 150, 165)
    for (x, y, w_, h_, sd) in [(300, 380, 520, 250, 1), (900, 620, 440, 210, 2), (1400, 900, 400, 190, 3), (250, 1050, 380, 170, 4)]:
        paste(img, cloud(w_, h_, sd, ccol), x, y)
    # hills
    hc = (140, 215, 120) if mood == 'day' else (110, 140, 110)
    hc2 = (120, 200, 105) if mood == 'day' else (95, 125, 95)
    paste(img, ellipse(1500, 700, hc2, bevel=120, spec=0.1), 300, 1820)
    paste(img, ellipse(1600, 760, hc, bevel=120, spec=0.1), 1350, 1840)
    # houses row
    for i, x in enumerate([100, 420, 760, 1100, 1450]):
        hs = house(HOUSE_COLS[i] if mood == 'day' else tuple(int(v * 0.75) for v in HOUSE_COLS[i]), False, i)
        put(img, hs, x, 1830, s=0.72, shadow=True)
    for i, x in enumerate([270, 600, 940, 1290]):
        put(img, tree(i), x, 1860, s=0.8)
    # ground
    g = sky_grad((126, 214, 104) if mood == 'day' else (98, 150, 90), (90, 180, 80) if mood == 'day' else (75, 120, 70), h=H - 1800)
    img.alpha_composite(g, (0, 1800))
    path, off = poly([(700, 1800), (920, 1800), (1400, H), (220, H)], (240, 225, 190) if mood == 'day' else (170, 165, 150), bevel=20, spec=0.05)
    img.alpha_composite(path, (int(off[0]), int(off[1])))
    if mood == 'gray':
        img = Image.blend(img, Image.new('RGBA', img.size, (70, 70, 90, 255)), 0.12)
    elif mood == 'dusk':
        img = Image.blend(img, Image.new('RGBA', img.size, (120, 60, 110, 255)), 0.18)
    return img


@lru_cache(maxsize=2)
def bg_class():
    img = sky_grad((255, 238, 205), (250, 222, 185))
    # window
    paste(img, rrect(420, 520, 30, (250, 250, 250), bevel=14), 260, 900)
    img.alpha_composite(sky_grad((120, 195, 255), (200, 235, 255), h=440, w=340), (90, 640))
    paste(img, cloud(220, 110, 5), 230, 760)
    # chalkboard
    paste(img, rrect(980, 640, 40, (150, 95, 55), bevel=26), 1050, 920)
    paste(img, rrect(900, 560, 26, (40, 95, 70), bevel=20, spec=0.15, amb=0.7), 1050, 920)
    d = ImageDraw.Draw(img)
    # chalk doodles: a cheese wedge and a nose with arrows
    d.polygon([(760, 1050), (960, 980), (960, 1110)], outline=(235, 240, 235), width=8)
    for (x, y) in [(880, 1040), (930, 1075), (905, 1010)]:
        d.ellipse([x - 14, y - 12, x + 14, y + 12], outline=(235, 240, 235), width=6)
    d.ellipse([1150, 760, 1280, 870], outline=(235, 240, 235), width=8)
    d.line([(1300, 815), (1440, 815)], fill=(235, 240, 235), width=8)
    d.line([(1400, 785), (1440, 815), (1400, 845)], fill=(235, 240, 235), width=8)
    paste(img, rrect(960, 30, 10, (190, 140, 90), bevel=8), 1050, 1255)
    # floor
    fl = sky_grad((205, 150, 100), (180, 125, 80), h=H - 1900)
    img.alpha_composite(fl, (0, 1900))
    for y in range(1960, H, 120):
        d.line([(0, y), (W, y)], fill=(170, 115, 70), width=5)
    paste(img, rrect(W + 40, 50, 10, (230, 210, 180), bevel=12), W // 2, 1900)
    return img


@lru_cache(maxsize=2)
def bg_photo():
    img = sky_grad((120, 170, 240), (60, 100, 200))
    spot = soft_shadow(1300, 1300, alpha=0.5, blur=200)
    spot = flat(spot.split()[3], (255, 255, 255))
    paste(img, spot, W // 2, 1500)
    fl = sky_grad((200, 200, 215), (160, 160, 180), h=H - 2000)
    img.alpha_composite(fl, (0, 2000))
    return img


@lru_cache(maxsize=4)
def blurred(name):
    b = bg_town(name)
    return b.filter(ImageFilter.GaussianBlur(14))


@lru_cache(maxsize=8)
def kid(i, cheese=False):
    skins = [(243, 190, 140), (190, 130, 90), (255, 214, 170), (140, 95, 60)]
    hairs = [(230, 180, 60), (30, 25, 25), (180, 80, 40), (60, 40, 30)]
    shirts = [(255, 110, 120), (255, 190, 60), (150, 110, 255), (90, 200, 120)]
    c = Image.new('RGBA', (500, 900), (0, 0, 0, 0))
    cx = 250
    for side in (-1, 1):
        paste(c, rrect(70, 160, 30, (60, 70, 120), bevel=18), cx + side * 50, 780)
    paste(c, rrect(280, 300, 70, shirts[i], bevel=50), cx, 580)
    paste(c, rrect(320, 290, 100, skins[i], bevel=50), cx, 280)
    paste(c, rrect(340, 110, 50, hairs[i], bevel=24), cx, 150)
    for side in (-1, 1):
        paste(c, ellipse(50, 64, (28, 22, 30), bevel=8, spec=0.9, shin=60), cx + side * 70, 280)
        glint(c, cx + side * 70 - 9, 266, 9)
    m = custom(110, 60, lambda d, s: d.chord([0, -60 * s, 110 * s, 60 * s], 0, 180, fill=255), (90, 30, 40), flat_=True)
    paste(c, m, cx, 370)
    return c


@lru_cache(maxsize=2)
def platter():
    c = Image.new('RGBA', (1500, 760), (0, 0, 0, 0))
    paste(c, ellipse(1460, 360, (215, 220, 230), bevel=60, spec=0.9, shin=40), 750, 560)
    paste(c, ellipse(1260, 270, (235, 238, 245), bevel=50, spec=0.6), 750, 540)
    rnd = random.Random(9)
    items = []
    for k, x in enumerate([330, 560, 790, 1020, 1210]):
        if k % 2 == 0:
            items.append((cheese_block(200, 260, CHEESE if k != 2 else CHEDDAR, holes=4, seed=k + 20), x, 470))
        else:
            wedge, _ = poly([(0, 220), (230, 220), (230, 0)], CHEESE, bevel=24)
            items.append((wedge, x, 480))
    for spr, x, yb in items:
        paste(c, spr, x, yb - spr.size[1] / 2)
    # crackers on the side (garnish)
    for x in (180, 1330):
        paste(c, rrect(120, 110, 16, CRACKER, bevel=16), x, 520)
    return c


# ------------------------------------------------------------------ effects
@lru_cache(maxsize=4)
def puff_spr(col=(255, 255, 255)):
    return ellipse(200, 180, col, bevel=50, spec=0.25, amb=0.8)


def poof(world, x, y, p, size=1.0, col=(255, 255, 255), seed=0):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(11):
        a = k / 11 * 2 * math.pi + rnd.uniform(-0.3, 0.3)
        r = (60 + 260 * ease_out(p)) * size * rnd.uniform(0.7, 1.1)
        s = (0.5 + 1.2 * ease_out(p)) * size * rnd.uniform(0.7, 1.2)
        al = 1 - clamp01((p - 0.45) / 0.55)
        put(world, puff_spr(col), x + math.cos(a) * r, y + math.sin(a) * r * 0.8, s=s, alpha=al, shadow=False, anchor='c')
    put(world, puff_spr(col), x, y, s=(1.2 + 1.4 * ease_out(p)) * size, alpha=1 - clamp01((p - 0.3) / 0.5), shadow=False, anchor='c')


@lru_cache(maxsize=2)
def drop_spr():
    return ellipse(40, 34, (200, 235, 255), bevel=10, spec=1.0, shin=40, amb=0.8)


def spray(world, x, y, dirx, p, size=1.0, seed=1, spread=0.6, dist=700):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(34):
        ang = rnd.uniform(-spread, spread) - 0.1
        v = rnd.uniform(0.45, 1.0) * dist * size
        px = x + dirx * math.cos(ang) * v * ease_out(p)
        py = y + math.sin(ang) * v * ease_out(p) + 120 * p * p * size
        s = rnd.uniform(0.4, 1.3) * size * (1 - 0.5 * p)
        put(world, drop_spr(), px, py, s=s, alpha=1 - p ** 2, shadow=False, anchor='c')
    # speed lines
    d = ImageDraw.Draw(world)
    for k in range(6):
        ang = -spread + k * (2 * spread / 5)
        r0 = 80 * size + 300 * size * p
        r1 = r0 + 160 * size
        col = (255, 255, 255, int(220 * (1 - p)))
        d.line([(x + dirx * math.cos(ang) * r0, y + math.sin(ang) * r0), (x + dirx * math.cos(ang) * r1, y + math.sin(ang) * r1)], fill=col, width=int(14 * size))


@lru_cache(maxsize=2)
def star_spr(col=(255, 240, 120)):
    def fn(d, s):
        cx, cy, R, r = 60 * s, 60 * s, 58 * s, 14 * s
        pts = []
        for k in range(8):
            a = k * math.pi / 4 - math.pi / 2
            rr = R if k % 2 == 0 else r
            pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
        d.polygon(pts, fill=255)
    return custom(120, 120, fn, col, bevel=8, spec=0.9, amb=0.9)


def sparkles(world, x, y, p, spread=300, n=6, seed=3, size=1.0):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        ox, oy = rnd.uniform(-spread, spread), rnd.uniform(-spread, spread)
        ph = clamp01(p * 1.6 - rnd.uniform(0, 0.6))
        s = math.sin(ph * math.pi) * size * rnd.uniform(0.6, 1.2)
        if s > 0.02:
            put(world, star_spr(), x + ox, y + oy, s=s, ang=ph * 90, shadow=False, anchor='c')


@lru_cache(maxsize=2)
def pepper_spr():
    return ellipse(160, 140, (95, 85, 75), bevel=40, spec=0.15, amb=0.7)


def pepper_cloud(world, x, y, p, seed=5, reach=1400, size=1.0):
    if p <= 0:
        return
    rnd = random.Random(seed)
    for k in range(40):
        ang = rnd.uniform(-1.0, 0.25)
        v = rnd.uniform(0.2, 1.0) * reach
        q = clamp01(p * rnd.uniform(0.8, 1.3))
        px = x + math.cos(ang) * v * ease_out(q)
        py = y + math.sin(ang) * v * ease_out(q) * 0.6 + 300 * q
        s = (0.3 + 1.1 * q) * rnd.uniform(0.6, 1.3) * size
        put(world, pepper_spr(), px, py, s=s, alpha=0.85 * (1 - clamp01((p - 0.75) / 0.6)), shadow=False, anchor='c')
    d = ImageDraw.Draw(world)
    for k in range(70):
        px = x + rnd.uniform(0, reach * 1.1) * ease_out(p)
        py = y + rnd.uniform(-500, 700) * ease_out(p)
        r = rnd.uniform(4, 10)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(40, 35, 30, 220))


def shockwave(world, x, y, p, maxr=1500):
    if p <= 0 or p >= 1:
        return
    d = ImageDraw.Draw(world)
    r = 60 + maxr * ease_out(p)
    w = int(60 * (1 - p)) + 4
    d.ellipse([x - r, y - r * 0.55, x + r, y + r * 0.55], outline=(255, 255, 255, int(255 * (1 - p))), width=w)
    r2 = r * 0.7
    d.ellipse([x - r2, y - r2 * 0.55, x + r2, y + r2 * 0.55], outline=(200, 240, 255, int(200 * (1 - p))), width=max(2, w // 2))


# output-space overlays
def confetti(img, p, seed=11, n=70):
    if p <= 0 or p >= 1.6:
        return
    rnd = random.Random(seed)
    d = ImageDraw.Draw(img)
    cols = [(255, 90, 110), (255, 210, 60), (80, 200, 255), (130, 230, 120), (190, 120, 255), (255, 255, 255)]
    for k in range(n):
        x0 = rnd.uniform(0, OW); vx = rnd.uniform(-200, 200)
        vy0 = rnd.uniform(-1300, -500)
        t = p * 1.6
        x = x0 + vx * t
        y = OH * 0.75 + vy0 * t + 1100 * t * t
        a = rnd.uniform(0, 6.28) + t * rnd.uniform(4, 10)
        w_, h_ = rnd.uniform(14, 26), rnd.uniform(8, 14)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(x + ca * dx - sa * dy, y + sa * dx * 0.5 + ca * dy) for dx, dy in [(-w_, -h_), (w_, -h_), (w_, h_), (-w_, h_)]]
        d.polygon(pts, fill=rnd.choice(cols) + (255,))


def wind_lines(img, t, strength=1.0):
    d = ImageDraw.Draw(img)
    rnd = random.Random(2)
    for k in range(16):
        y = rnd.uniform(100, OH - 100)
        sp = rnd.uniform(1400, 2400)
        ln = rnd.uniform(120, 320)
        x = OW + 300 - ((t * sp + rnd.uniform(0, 2000)) % (OW + 700))
        d.line([(x, y), (x + ln, y)], fill=(255, 255, 255, int(150 * strength)), width=int(rnd.uniform(4, 9)))


@lru_cache(maxsize=1)
def vignette_mask():
    y, x = np.mgrid[0:OH, 0:OW]
    r = np.sqrt(((x - OW / 2) / (OW * 0.75)) ** 2 + ((y - OH / 2) / (OH * 0.72)) ** 2)
    v = np.clip(1 - (r - 0.55) * 0.9, 0.55, 1.0).astype(np.float32)
    return v[..., None]


def vignette(img, amt=1.0):
    arr = np.asarray(img.convert('RGB')).astype(np.float32)
    m = 1 - (1 - vignette_mask()) * amt
    return Image.fromarray((arr * m).astype(np.uint8)).convert('RGBA')


def viewfinder(img):
    d = ImageDraw.Draw(img)
    m, L_, w = 90, 120, 12
    for (x, y, sx, sy) in [(m, m + 200, 1, 1), (OW - m, m + 200, -1, 1), (m, OH - m - 300, 1, -1), (OW - m, OH - m - 300, -1, -1)]:
        d.line([(x, y), (x + sx * L_, y)], fill=(255, 255, 255, 230), width=w)
        d.line([(x, y), (x, y + sy * L_)], fill=(255, 255, 255, 230), width=w)
    d.ellipse([m + 30, m + 240, m + 70, m + 280], fill=(255, 50, 50, 255))


def clock(img, ticks, p_pop):
    if p_pop <= 0:
        return
    s = ease_out_back(p_pop)
    cx, cy, r = OW - 190, 420, int(120 * s)
    if r < 4:
        return
    face = ellipse(r * 2, r * 2, (250, 250, 250), bevel=r * 0.3, spec=0.7)
    img.alpha_composite(face, (int(cx - r), int(cy - r)))
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 60, 70, 255), width=10)
    a = -math.pi / 2 + ticks * (2 * math.pi / 12) * 1
    d.line([(cx, cy), (cx + math.cos(a) * r * 0.75, cy + math.sin(a) * r * 0.75)], fill=(230, 50, 60, 255), width=12)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(60, 60, 70, 255))


def reticle(world, x, y, p, t):
    if p <= 0:
        return
    d = ImageDraw.Draw(world)
    s = ease_out_back(p)
    r = 220 * (2 - s) * 0.9
    col = (255, 50, 60, int(255 * min(1, p * 2)))
    d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=16)
    d.ellipse([x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5], outline=col, width=10)
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        d.line([(x + dx * r * 0.7, y + dy * r * 0.7), (x + dx * r * 1.25, y + dy * r * 1.25)], fill=col, width=14)


# ------------------------------------------------------------------ character helpers
MILO_NOSE = (0, -695)   # nose offset from feet, at s=1
MILO_SHOULDER_R = (160, -490)


def sneeze_state(t, ts, base='happy', big=False):
    """Return face, tilt, glow, (sx, sy) for a sneeze landing at ts."""
    pre = 0.55 if not big else 1.0
    if t < ts - pre:
        return base, 0, 0, (1, 1)
    if t < ts:
        q = p_(t, ts - pre, pre)
        return 'sneeze_build', 9 * q, q, (1 - 0.04 * q, 1 + 0.05 * q)
    if t < ts + 0.4:
        q = p_(t, ts, 0.4)
        k = math.sin(q * math.pi)
        return 'sneeze', -12 * k, 0, (1 + 0.08 * k, 1 - 0.08 * k)
    return base, 0, 0, (1, 1)


def bob(t, f=1.6, a=0.018):
    k = math.sin(t * f * 2 * math.pi)
    return (1 - a * k, 1 + a * k)


def draw_milo(world, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, glow=0, sq=(1, 1), flip=False, alpha=1.0):
    spr = milo(face, arms, tilt, glow)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put(world, spr, x, yb, s=s, sx=sq[0] * b[0], sy=sq[1] * b[1], alpha=alpha)


def draw_pip(world, t, x, yb, s, pose='cheer', fat=1.0, hop=0.0, ang=0.0, shadow=True):
    spr = pip(pose, round(fat, 2))
    b = bob(t, 2.4, 0.04)
    put(world, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow)


def cam(world, cx, cy, z, shake=0.0, t=0.0):
    cw, ch = W / z, H / z
    if shake:
        cx += math.sin(t * 91) * shake * 40 + math.sin(t * 57) * shake * 25
        cy += math.cos(t * 73) * shake * 40
    cx = min(max(cx, cw / 2), W - cw / 2) if cw <= W else W / 2
    cy = min(max(cy, ch / 2), H - ch / 2) if ch <= H else H / 2
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return world.resize((OW, OH), Image.BILINEAR, box=box)


def camlerp(t, keys):
    """keys: list of (time, cx, cy, z); eased between."""
    if t <= keys[0][0]:
        return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t < t1:
            q = ease_io((t - t0) / max(1e-6, t1 - t0))
            return tuple(lerp(u, v, q) for u, v in zip(a, b))
    return keys[-1][1:]


# ------------------------------------------------------------------ captions
@lru_cache(maxsize=512)
def word_img(text, size, color):
    f = ImageFont.truetype(FONT, size)
    sw = max(6, size // 11)
    bbox = f.getbbox(text, stroke_width=sw)
    w_, h_ = bbox[2] - bbox[0] + 20, bbox[3] - bbox[1] + 20
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((10 - bbox[0], 10 - bbox[1]), text, font=f, fill=color + (255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
    # shrink to fit width
    maxw = OW - 120
    if w_ > maxw:
        im = im.resize((maxw, int(h_ * maxw / w_)), Image.LANCZOS)
    return im


def paste_caption(img, text, size, color, y, s=1.0, rot=0.0):
    wi = word_img(text, size, color)
    if s != 1:
        wi = wi.resize((max(1, int(wi.size[0] * s)), max(1, int(wi.size[1] * s))), Image.BILINEAR)
    if rot:
        wi = wi.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(wi, (int(OW / 2 - wi.size[0] / 2), int(y - wi.size[1] / 2)))


ALLW = []
for li, l in enumerate(L):
    for w, s, e in l['words']:
        txt = clean(w).strip('!') if l['speaker'] != 'pip' else w
        if w.endswith('!') and l['speaker'] != 'pip':
            txt = clean(w)
        ALLW.append((s, e, txt, l['speaker'] == 'pip'))


def caption_at(img, t):
    cur = None
    for k, (s, e, txt, cp) in enumerate(ALLW):
        nxt = ALLW[k + 1][0] if k + 1 < len(ALLW) else e + 0.6
        if s <= t < min(nxt, e + 0.7):
            cur = (s, txt, cp)
    if not cur:
        return
    s, txt, cp = cur
    q = p_(t, s, 0.12)
    sc = 0.55 + 0.45 * ease_out_back(q)
    if cp:
        paste_caption(img, txt, 200, (255, 214, 0), 1240, sc * (1 + 0.04 * math.sin(t * 18)), rot=-4 + 3 * math.sin(t * 6))
    else:
        paste_caption(img, txt, 128, (255, 255, 255), 1290, sc)


# ------------------------------------------------------------------ frame + encode
def frame(t):
    k = 0
    while k + 1 < len(BOUNDS) - 1 and t >= BOUNDS[k + 1]:
        k += 1
    img, fx = SCENES[k](t)
    img = img.convert('RGBA') if img.mode != 'RGBA' else img
    if fx.get('rain'):
        from chars3 import rain_streaks
        rain_streaks(img, t, fx['rain'])
    if fx.get('snow'):
        from chars3 import snow
        snow(img, t, fx['snow'])
    if fx.get('warm'):
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 190, 120, 255)), 0.12 * fx['warm'])
    if fx.get('wind'):
        wind_lines(img, t, fx['wind'])
    if 'confetti' in fx:
        confetti(img, (t - fx['confetti']) / 1.6)
    if fx.get('viewfinder'):
        viewfinder(img)
    if 'clock' in fx:
        clock(img, *fx['clock'])
    if k < N:
        caption_at(img, t)
    if fx.get('flash'):
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 255, 255, 255)), min(1, fx['flash']))
    if fx.get('black'):
        img = Image.new('RGBA', img.size, (0, 0, 0, 255))
    return img.convert('RGB')


def render_scene(k, out):
    a, b = BOUNDS[k], BOUNDS[k + 1]
    f0, f1 = int(round(a * FPS)), int(round(b * FPS))
    tmp = out.replace('.mp4', '.part.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return k, f1 - f0


if __name__ == '__main__':
    if sys.argv[1] == 'contact':
        from multiprocessing import Pool
        ts = [(BOUNDS[k] + BOUNDS[k + 1]) / 2 + 0.3 for k in range(len(SCENES))]
        with Pool(2) as pool:
            ims = pool.map(frame, ts)
        cols = 13
        sheet = Image.new('RGB', (cols * 216, ((len(ims) + cols - 1) // cols) * 384))
        for i, im in enumerate(ims):
            sheet.paste(im.resize((216, 384)), ((i % cols) * 216, (i // cols) * 384))
        sheet.save('contact.jpg', quality=85)
    elif sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            frame(float(ts)).save(f'still_{ts}.jpg', quality=88)
    elif sys.argv[1] == 'scenes':
        from multiprocessing import Pool
        os.makedirs('scenes', exist_ok=True)
        ks = range(len(SCENES)) if len(sys.argv) < 3 else [int(x) for x in sys.argv[2:]]
        with Pool(2) as pool:
            for k, n in pool.starmap(render_scene, [(k, f'scenes/s{k:02d}.mp4') for k in ks]):
                print('scene', k, n, 'frames', flush=True)
