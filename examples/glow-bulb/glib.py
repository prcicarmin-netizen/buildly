"""Helpers for the glow story."""
from lib import *
from glow_cast import *


def smoke_wisp(w, t, x, y, s=1.0, p=1.0, seed=0):
    for k in range(4):
        q = (t * 0.6 + k / 4 + seed * 0.13) % 1
        put(w, puff_spr((200, 200, 210)), x + 30 * math.sin(q * 7 + k) * s, y - 260 * q * s, s=(0.12 + 0.25 * q) * s, alpha=0.6 * p * math.sin(q * math.pi), shadow=False, anchor='c')


@lru_cache(maxsize=16)
def halo_spr(r, col=(255, 236, 140)):
    r = int(r)
    im = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0))
    a = np.zeros((r * 2, r * 2), np.float32)
    yy, xx = np.mgrid[0:2 * r, 0:2 * r]
    d = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** 1.6
    arr = np.zeros((2 * r, 2 * r, 4), np.uint8); arr[..., :3] = col; arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr)


def halo(w, x, y, r, amt, col=(255, 236, 140)):
    """Soft additive-ish glow disc centred at (x, y)."""
    if amt <= 0.01 or r < 4:
        return
    rq = int(max(8, round(r / 8) * 8))
    spr = halo_spr(rq, col)
    a = np.array(spr); a[..., 3] = (a[..., 3] * min(1.0, amt)).astype(np.uint8)
    safe_paste(w, Image.fromarray(a), x, y)


def glowify(spr, q, col=(255, 240, 170)):
    if q <= 0.01:
        return spr
    a = np.array(spr).astype(np.float32)
    a[..., :3] = a[..., :3] * (1 - 0.3 * q) + np.array(col, np.float32) * 0.3 * q + 18 * q
    a[..., :3] = np.clip(a[..., :3], 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def rays(w, x, y, r, amt, t, n=12, col=(255, 246, 180)):
    if amt <= 0.01:
        return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(n):
        a = k / n * 2 * math.pi + t * 0.4
        a2 = a + 0.09
        d.polygon([(x, y), (x + math.cos(a) * r, y + math.sin(a) * r), (x + math.cos(a2) * r, y + math.sin(a2) * r)], fill=col + (int(110 * min(1, amt)),))
    lay = lay.filter(ImageFilter.GaussianBlur(10))
    w.alpha_composite(lay)


def draw_leo(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, glow=0.0, dy=0, shadow=True, ripped=False, flip=False, wick_mood=None, wick_lit=True, ang=0.0):
    """glow 0..1 (2 = like the sun). wick_mood: draw Wick peeking out of the pocket."""
    if shadow:
        ground_shadow(w, x, yb, 420 * s, 60 * s)
    g = min(glow, 1.0)
    if glow > 0.01:
        halo(w, x, yb - LEO_FACE * s * 0.8 - dy, (700 + 500 * max(0, glow - 1)) * s * (0.6 + 0.4 * g), 0.9 * g)
    if glow > 1.05:
        rays(w, x, yb - LEO_FACE * s * 0.7 - dy, 1400 * s, glow - 1, t)
    spr = leo(face, arms, tilt, blush=2 if glow > 0.3 else (1 if glow > 0.05 else 0), ripped=ripped)
    spr = glowify(spr, 0.75 * g)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - dy, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    if wick_mood:
        px = x + (POCKET[0] if not flip else -POCKET[0]) * s
        if wick_lit:
            halo(w, px, yb - dy + (POCKET[1] - 200) * s, 160 * s, 0.6, (255, 200, 110))
        put(w, wick(wick_mood, wick_lit, int(t * 9) % 3), px, yb - dy + (POCKET[1] + 10) * s, s=0.46 * s, shadow=False)
        put(w, rrect(124, 70, 22, (40, 74, 160), bevel=16, spec=0.4), px, yb - dy + (POCKET[1] + 46) * s, s=s, shadow=False)


def draw_wick(w, t, x, yb, s, mood='happy', lit=True, hop=0.0, ang=0.0, gray=False, shadow=True, glow=1.0):
    if shadow:
        ground_shadow(w, x, yb, 260 * s, 40 * s)
    if lit:
        halo(w, x, yb - hop - 470 * s, 300 * s, 0.6 * glow, (255, 200, 110))
    put(w, wick(mood, lit, int(t * 9) % 3, gray), x, yb - hop, s=s, ang=ang, shadow=False)
    if not lit:
        smoke_wisp(w, t, x, yb - hop - 400 * s, s * 1.4, 1.0)


def draw_snuff(w, t, x, yb, s, face='smug', arms=(12, 12), hat=True, glow=0.0, ang=0.0, shadow=True, hop=0.0, flip=False):
    if shadow:
        ground_shadow(w, x, yb, 500 * s, 70 * s)
    if glow > 0.01:
        halo(w, x, yb - 1100 * s, 1200 * s * min(1, glow), min(1, glow))
    if glow > 1.05:
        rays(w, x, yb - 1300 * s, 1600 * s, glow - 1, t)
    spr = snuff(face, tuple(int(a) for a in arms), hat, 2 if glow > 0.3 else 0)
    spr = glowify(spr, 0.7 * min(glow, 1))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.3, 0.01)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def gfolk(w, t, x, yb, s, kind='mom', face='happy', glow=0.0, hop=0.0, ang=0.0, shadow=True, shades=False):
    """Townsfolk that can glow."""
    if glow > 0.01:
        halo(w, x, yb - hop - 900 * s, 700 * s * (0.6 + 0.4 * min(1, glow)), 0.9 * min(1, glow))
    spr = skid(kind, sad=(face == 'sad'), asleep=(face == 'sleep')) if isinstance(kind, int) else adult(kind, face == 'sleep', 'happy' if face == 'sleep' else face)
    spr = glowify(spr, 0.75 * min(1, glow))
    if shadow:
        ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def snuffer_on(w, t, x, ytop, s, p, ang=0.0):
    """Snuffer cone coming down onto a head top at (x, ytop). p 0..1 (1 = covering)."""
    if p <= 0:
        return
    put(w, snuffer_spr(), x, ytop - 500 * (1 - ease_io(min(1, p))) * s + 240 * s, s=0.9 * s, ang=ang, shadow=False)


def ding_fx(w, t, t0, x, y, size=1.0):
    q = p_(t, t0, 0.5)
    if 0 < q < 1:
        for k in range(10):
            a = k / 10 * 6.283
            r = (90 + 260 * ease_out(q)) * size
            put(w, star_spr(), x + math.cos(a) * r, y + math.sin(a) * r, s=0.5 * size * (1 - q), shadow=False, anchor='c')
        big_word(w, 'DING!', x, y - 260 * size, min(1, q * 3) * (1 - p_(t, t0 + 0.35, 0.2)), size=int(150 * size))


def darken(img, q, col=(20, 22, 50)):
    if q <= 0.01:
        return img
    return Image.blend(img, Image.new('RGBA', img.size, col + (255,)), min(0.85, q))


@lru_cache(maxsize=4)
def bg_dark(level=0.6, moon=False):
    img = bg_night(moon).copy()
    return darken(img, level * 0.6)


def gside(t, t0, mood='cheer', bg='night', confetti=True, lit=True):
    """Wick fills the frame and hops on the cheer."""
    w = (blur_of(bg) if bg != 'darkb' else bg_dark(0.9).filter(ImageFilter.GaussianBlur(14))).copy()
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hop = 160 * math.sin(lp * math.pi) if confetti else 0
    s = 2.2 * (0.72 + 0.28 * q)
    if lit:
        halo(w, 810, 2460 - hop - 470 * s, 900, 0.9 if confetti else 0.5, (255, 210, 120))
    put(w, wick(mood, lit, int(t * 9) % 3), 810, 2460 - hop, s=s, ang=4 * math.sin(t * 4) + (-10 * math.sin(lp * math.pi * 2) if confetti else 0), shadow=False)
    if not lit:
        smoke_wisp(w, t, 810, 2460 - 420 * s, 2.5, 1.0)
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    return img, ({'confetti': t0} if confetti else {})


def gcard(t, bg='night'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_leo(w, t, 1010, 2760, 0.98, 'happy', (150, 12), glow=0.6, shadow=False)
    draw_wick(w, t, 470, 2700, 0.9, 'cheer', shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 30, 70, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


@lru_cache(maxsize=2)
def bulb_spr():
    c = Image.new('RGBA', (360, 520), (0, 0, 0, 0))
    halo_ = halo_spr(176, (255, 240, 150))
    paste(c, halo_, 180, 190)
    paste(c, ellipse(260, 270, (255, 246, 170), bevel=70, spec=1.0, amb=0.9), 180, 170)
    paste(c, rrect(130, 90, 20, (255, 236, 120), bevel=20, spec=0.9), 180, 320)
    for k in range(3):
        paste(c, rrect(140, 30, 12, (170, 170, 186), bevel=10, spec=1.0), 180, 380 + k * 34)
    paste(c, ellipse(60, 40, (90, 90, 100), bevel=10), 180, 480)
    paste(c, custom(120, 90, lambda d, s: d.arc([0, 0, 120 * s, 90 * s], 200, 340, fill=255, width=int(10 * s)), (230, 150, 40), flat_=True), 180, 200)
    return c
