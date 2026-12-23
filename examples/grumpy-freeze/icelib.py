"""Helpers for the grumpy-freeze story."""
from jlib import *
from icecast import *

GY = 2790


def frost(w, x, yb, s, wd, ht, q, melt=0.0, t=0.0, seed=0):
    """Ice block over a character: q = how far it has frozen (rises from the feet), melt = 0..1 melting away."""
    h = q * (1 - melt)
    if melt > 0:
        put(w, puddle_spr(wd * 1.25), x, yb + 30 * s, s=s * (0.4 + 0.6 * ease_out(melt)), alpha=min(1, melt * 3), shadow=False)
    if h > 0.02:
        put(w, ice_cube(int(wd), int(ht)), x, yb + 20 * s, s=s, sy=h, alpha=1 - 0.5 * melt, shadow=False)
    if 0 < melt < 1:
        for k in range(4):
            u = (melt * 3 + k / 4) % 1
            put(w, ellipse(40, 56, (150, 210, 255), bevel=12, spec=1.0), x - wd * 0.35 * s + k * wd * 0.23 * s, yb - ht * s * h * (1 - u), s=s * 1.2, alpha=1 - u, shadow=False, anchor='c')


def fz(t, t0, d=0.35):
    """freeze amount rising at t0"""
    return ease_out(p_(t, t0 - 0.05, d))


def ml(t, t0, d=0.8):
    """melt amount from t0"""
    return ease_io(p_(t, t0, d))


def draw_max(w, t, x, yb, s, face='happy', arms=(8, 8), q=0.0, melt=0.0, tilt=0, hop=0.0, ang=0.0, shadow=True, flip=False, nose=False, block=True):
    if shadow:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    ic = q * (1 - melt)
    spr = icify(maxk(face, qa(arms), int(tilt), nose), ic)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012) if ic < 0.5 else (1, 1)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    if block and q > 0:
        frost(w, x, yb - hop, s, 820, 1640, q, melt, t)


def max_head_xy(x, yb, s):
    return x, yb - MAX_FACE * s


def draw_cocoa(w, t, x, yb, s, mood='happy', q=0.0, melt=0.0, hop=0.0, ang=0.0, flap=0, shadow=True, steam=True, flip=False, sx=1.0, sy=1.0, block=True):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 330 * s, 44 * s)
    if mood in ('cheer', 'laugh') and flap == 0:
        flap = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    ic = q * (1 - melt)
    spr = icify(cocoa(mood, False, flap), ic)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    if steam and ic < 0.3:
        steam_curls(w, t, x - 30 * s, yb - hop - 640 * s, s, amt=1 - ic * 3)
    if block and q > 0:
        frost(w, x - 10 * s, yb - hop, s, 640, 700, q, melt, t)


def draw_shiver(w, t, x, yb, s, face='frown', arms=(12, 12), cane=True, drip=False, point=False, hop=0.0, ang=0.0, shadow=True, flip=False):
    if shadow:
        ground_shadow(w, x, yb, 620 * s, 70 * s)
    spr = shiver(face, qa(arms), cane, drip, point)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def shiver_head(x, yb, s):
    return x, yb - SHIVER_HEAD * s


def folk_i(w, t, x, yb, s, kind, face='happy', q=0.0, melt=0.0, hop=0.0, flip=False, block=True):
    spr = dog() if kind == 'dog' else skid(kind, sad=(face == 'sad')) if isinstance(kind, int) else adult(kind, False, face)
    ic = q * (1 - melt)
    spr = icify(spr, ic)
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012) if ic < 0.5 else (1, 1)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    if block and q > 0:
        frost(w, x, yb - hop, s, spr.size[0] * 1.08, spr.size[1] * 1.04, q, melt, t)
    return spr.size


@lru_cache(maxsize=1)
def glasses_spr():
    c = Image.new('RGBA', (420, 150), (0, 0, 0, 0))
    for x in (110, 310):
        paste(c, custom(160, 130, lambda d, s: d.ellipse([0, 0, 160 * s, 130 * s], outline=255, width=int(18 * s)), (40, 40, 60), bevel=6, spec=0.8), x, 75)
    paste(c, rrect(60, 16, 8, (40, 40, 60), bevel=4), 210, 60)
    return c


def gloom(img, q):
    if q <= 0:
        return img
    return Image.blend(img, Image.new('RGBA', img.size, (110, 120, 150, 255)), 0.35 * q)


def ice_tint(img, q):
    if q <= 0:
        return img
    return Image.blend(img, Image.new('RGBA', img.size, (170, 220, 255, 255)), 0.3 * q)


def gusts(w, t, q, seed=0):
    if q <= 0:
        return
    rnd = random.Random(seed)
    for k in range(10):
        y = rnd.uniform(900, 2600)
        ph = (t * 1.6 + rnd.random()) % 1
        x = -400 + ph * 2600
        put(w, rrect(380, 18, 9, (255, 255, 255), bevel=6), x, y, s=1, alpha=0.6 * q * math.sin(ph * math.pi), shadow=False, anchor='c')


def ice_beam(w, x0, y0, x1, y1, p, seed=0):
    if p <= 0 or p >= 1:
        return
    n = 14
    for k in range(n):
        u = (k / n) * min(1, p * 2.2)
        sz = 70 + 30 * math.sin(k * 1.7 + seed)
        put(w, ellipse(int(sz), int(sz), (210, 240, 255), bevel=sz * 0.3, spec=1.0), lerp(x0, x1, u), lerp(y0, y1, u), s=1, alpha=1 - max(0, p - 0.6) * 2.5, shadow=False, anchor='c')
    sparkles(w, x1, y1, p, spread=260, seed=seed, n=6, size=1.0)


def cside(t, t0, mood='cheer', bg='snow', confetti=True, q=0.0, faint=False):
    """Cocoa fills the frame on the catchphrase."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hp = 200 * math.sin(lp * math.pi) if confetti else 0
    s = 2.0 * (0.72 + 0.28 * qq)
    draw_cocoa(w, t, 830, 2520, s, mood, q=q, hop=hp, shadow=False, ang=0 if confetti else 3 * math.sin(t * 2.5))
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not confetti:
        img = desat(img, 0.3)
    if faint:
        img = ice_tint(img, 0.8)
    return img, ({'confetti': t0} if confetti else {})


def icard(t, bg='snow'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_max(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_cocoa(w, t, 470, 2700, 0.95, 'cheer', hop=60 * abs(math.sin(t * 5)), shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 50, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
