"""Helpers for the jealous-green story."""
from jcast import *
from base_cast import baby

GY = 2790


def qa(arms):
    return tuple(int(round(a / 4) * 4) for a in arms)


def aura(w, t, x, y, s, amt=1.0, seed=0, spread=520):
    if amt <= 0:
        return
    for k in range(3):
        p = (t * 0.75 + k / 3 + seed * 0.13) % 1
        sparkles(w, x, y, p, spread=spread * s, n=max(2, int(6 * amt)), seed=seed * 7 + k + int(t * 0.75 + k / 3), size=0.9 * s * amt + 0.2)


def draw_sam(w, t, x, yb, s, face='happy', arms=(8, 8), g=0.0, tilt=0, hop=0.0, ang=0.0, shadow=True, flip=False, spark=0.0):
    if shadow:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = greenify(sam(face, qa(arms), int(tilt)), g)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    if spark > 0:
        aura(w, t, x, yb - hop - 800 * s, s, spark, seed=1)


def sam_head_xy(x, yb, s):
    return x, yb - SAM_FACE * s


def draw_peb(w, t, x, yb, s, mood='happy', g=0.0, crown=0, hop=0.0, ang=0.0, flap=0, shadow=True, spark=0.0, waddle=0.0, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 330 * s, 44 * s)
    if mood in ('cheer', 'laugh') and flap == 0:
        flap = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = greenify(penguin(mood, crown, flap), g)
    if flip:
        spr = flipx(spr)
    wa = waddle * 8 * math.sin(t * 9)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang + wa, shadow=False)
    if spark > 0:
        aura(w, t, x, yb - hop - 420 * s, s, spark, seed=2, spread=400)


def draw_gloat(w, t, x, yb, s, face='smug', arms=(12, 12), sparkle=False, hold=False, hop=0.0, ang=0.0, shadow=True, spark=0.0, flip=False):
    if shadow:
        ground_shadow(w, x, yb, 620 * s, 70 * s)
    spr = gloat(face, qa(arms), sparkle, hold)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    if sparkle:   # medals glint
        for k in range(3):
            p = (t * 1.1 + k / 3) % 1
            sparkles(w, x, yb - hop - 800 * s, p, spread=260 * s, n=3, seed=k + 40 + int(t * 1.1 + k / 3), size=0.7 * s)
    if spark > 0:
        aura(w, t, x, yb - hop - 900 * s, s, spark, seed=3, spread=600)


def gloat_head(x, yb, s):
    return x, yb - GLOAT_HEAD * s


def folk_g(w, t, x, yb, s, kind, face='happy', g=0.0, hop=0.0, spark=0.0, flip=False):
    spr = dog() if kind == 'dog' else skid(kind, sad=(face == 'sad')) if isinstance(kind, int) else adult(kind, False, face)
    spr = greenify(spr, g)
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    if spark > 0:
        aura(w, t, x, yb - hop - spr.size[1] * 0.6 * s, s * 1.4, spark, seed=int(x) % 9, spread=380)


def gq(t, t0, d=0.35):
    """green amount rising at t0"""
    return ease_out(p_(t, t0 - 0.05, d))


def mq(t, t0, d=0.6):
    """green melting away at t0"""
    return 1 - ease_io(p_(t, t0, d))


@lru_cache(maxsize=1)
def pickle_spr():
    c = Image.new('RGBA', (300, 640), (0, 0, 0, 0))
    paste(c, ellipse(250, 600, (100, 170, 60), bevel=70, spec=0.6), 150, 320)
    rnd = random.Random(2)
    for _ in range(14):
        paste(c, ellipse(30, 30, (140, 200, 90), bevel=8, spec=0.6), 150 + rnd.uniform(-80, 80), rnd.uniform(80, 560))
    eyes(c, 150, 230, 64, 60, 'happy')
    mouth(c, 150, 300, 70, 'happy')
    return c


@lru_cache(maxsize=1)
def goal_net():
    c = Image.new('RGBA', (900, 600), (0, 0, 0, 0))
    paste(c, rrect(900, 40, 20, (255, 255, 255), bevel=14), 450, 20)
    for x in (20, 880):
        paste(c, rrect(40, 600, 20, (255, 255, 255), bevel=14), x, 300)
    d = ImageDraw.Draw(c)
    for k in range(1, 12):
        d.line([(k * 75, 40), (k * 75, 600)], fill=(255, 255, 255, 150), width=5)
    for k in range(1, 8):
        d.line([(40, 40 + k * 75), (860, 40 + k * 75)], fill=(255, 255, 255, 150), width=5)
    return c


@lru_cache(maxsize=1)
def ice_rink():
    img = snowy().copy()
    m = mask(1700, 520, lambda d, s: d.ellipse([0, 0, 1700 * s, 520 * s], fill=255))
    paste(img, shade(m, (190, 230, 255), bevel=40, spec=1.0, shin=60), 810, 2780)
    return img


def sunset_tint(img, q):
    if q <= 0:
        return img
    return Image.blend(img, Image.new('RGBA', img.size, (255, 130, 70, 255)), 0.28 * q)


def green_tint(img, q):
    if q <= 0:
        return img
    return Image.blend(img, Image.new('RGBA', img.size, (80, 255, 80, 255)), 0.35 * q)


def pside(t, t0, mood='cheer', bg='snow', confetti=True, g=0.0, crown=0, sunset=0.0):
    """Pebble fills the frame on the catchphrase."""
    w = blur_of(bg).copy()
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hp = 200 * math.sin(lp * math.pi) if confetti else 0
    s = 2.2 * (0.72 + 0.28 * q)
    draw_peb(w, t, 810, 2560, s, mood, g, crown, hop=hp, shadow=False, ang=0 if confetti else 3 * math.sin(t * 2.5))
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not confetti:
        img = desat(img, 0.3)
    img = sunset_tint(img, sunset)
    return img, ({'confetti': t0} if confetti else {})


def pcard(t, bg='snow', crown=0):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_sam(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False, spark=0.6)
    draw_peb(w, t, 470, 2700, 0.95, 'cheer', crown=crown, hop=60 * abs(math.sin(t * 5)), shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 50, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def drop_in(t, t0, d=0.35, h=1400):
    """height above the ground for something falling in at t0"""
    q = p_(t, t0 - d, d)
    return h * (1 - ease_in(q)) if t < t0 else 0.0
