"""Shared helpers for the hiccup-teleport story."""
import math, random
from engine import *
from cast import *


def desat(img, q):
    arr = np.asarray(img.convert('RGB')).astype(np.float32)
    g = arr.mean(2, keepdims=True)
    return Image.fromarray((arr * (1 - q) + g * q).astype(np.uint8)).convert('RGBA')


def vig(img, amt):
    return vignette(img, amt) if amt > 0.01 else img


def tint(img, col, q):
    return Image.blend(img, Image.new('RGBA', img.size, col + (255,)), q) if q > 0 else img


def hic_bump(t, th, d=0.35):
    """Little upward jolt (pixels) around a hiccup at th."""
    q = (t - th) / d
    return 70 * math.sin(q * math.pi) if 0 <= q <= 1 else 0


def draw_ivy(w, t, x, yb, s, face='happy', arms=(8, 8), hug=False, tilt=0, flip=False, shadow=True, sq=(1, 1), alpha=1.0):
    spr = ivy(face, tuple(int(a) for a in arms), tilt, hug)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put(w, spr, x, yb, s=s, sx=b[0] * sq[0], sy=b[1] * sq[1], shadow=shadow, alpha=alpha)


def draw_zoom(w, t, x, yb, s, mood='happy', gog=False, hop=0.0, ang=0.0, shadow=True, flip=False):
    spr = zoom(mood, gog)
    if flip:
        spr = flipx(spr)
    b = bob(t, 2.4, 0.03)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow)


def draw_boo(w, t, x, yb, s, face='grump', arms='down', red=0.0, cap=True, sq=(1, 1), shadow=True, flip=False):
    spr = boo(face, arms, round(red * 5) / 5, cap)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb, s=s, sx=sq[0], sy=sq[1], shadow=shadow)


def teleport_fx(w, x, y, t, th, size=0.7, seed=0):
    poof(w, x, y, p_(t, th, 0.55), size=size, seed=seed)
    sparkles(w, x, y, p_(t, th, 0.9), spread=int(260 * size), seed=seed + 1, size=size)


def hic_text(w, x, y, t, th, s=1.0):
    """A small 'hic' bubble that floats up after a hiccup."""
    q = p_(t, th, 0.9)
    if 0 < q < 1:
        f = ImageFont.truetype(FONT, 110)
        m = Image.new('L', (300, 170), 0)
        ImageDraw.Draw(m).text((20, 10), 'hic!', font=f, fill=255)
        spr = shade(m, (255, 230, 90), bevel=10, spec=0.8)
        put(w, spr, x + 60 * q, y - 220 * q, s=s * (0.6 + 0.4 * ease_out_back(min(1, q * 3))), alpha=1 - q * q, shadow=False, anchor='c')


def qmark(w, x, y, s, p):
    if p <= 0:
        return
    f = ImageFont.truetype(FONT, 300)
    m = Image.new('L', (260, 380), 0)
    ImageDraw.Draw(m).text((20, -30), '?', font=f, fill=255)
    put(w, shade(m, (255, 214, 0), bevel=20, spec=0.8), x, y, s=s * ease_out_back(min(1, p)), shadow=False, anchor='c')


@lru_cache(maxsize=1)
def heart_spr():
    m = mask(120, 110, lambda d, s: (d.ellipse([0, 0, 64 * s, 64 * s], fill=255), d.ellipse([56 * s, 0, 120 * s, 64 * s], fill=255), d.polygon([(6 * s, 46 * s), (114 * s, 46 * s), (60 * s, 110 * s)], fill=255)))
    return shade(m, (255, 90, 130), bevel=20, spec=0.8)


def hearts(w, x, y, p, n=4, seed=0, size=1.0):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        q = clamp01(p * 1.3 - k * 0.12)
        if 0 < q < 1:
            a = math.sin(q * math.pi)
            put(w, heart_spr(), x + rnd.uniform(-150, 150) * size, y - q * 400 * size, s=size * (0.6 + 0.4 * a), alpha=a, shadow=False, anchor='c')


def notes(w, x, y, p, seed=0, size=1.0, n=4):
    rnd = random.Random(seed)
    for k in range(n):
        q = (p * 0.8 + k / n) % 1.0
        if p > 0:
            put(w, music_note(), x + rnd.uniform(-250, 250) * size + 60 * math.sin(q * 6), y - q * 500 * size, s=size * 0.8, alpha=math.sin(q * math.pi), shadow=False, anchor='c')


@lru_cache(maxsize=2)
def bg_kitchen():
    img = sky_grad((255, 245, 225), (250, 230, 200))
    for x in range(0, W, 180):
        for y in range(300, 1700, 180):
            paste(img, rrect(170, 170, 14, (235, 245, 250) if (x // 180 + y // 180) % 2 else (215, 235, 245), bevel=8, spec=0.1), x + 90, y + 90)
    img.alpha_composite(sky_grad((200, 150, 110), (170, 120, 85), h=H - 2050), (0, 2050))
    return img


@lru_cache(maxsize=2)
def bg_interior(mood='day'):
    img = sky_grad((250, 235, 200), (240, 215, 175))
    for i, x in enumerate(range(150, W, 440)):
        paste(img, rrect(360, 420, 40, (110, 80, 60), bevel=20), x, 1150)
        paste(img, rrect(320, 380, 30, (150, 215, 255) if mood == 'day' else (250, 160, 120), bevel=16, spec=0.9), x, 1150)
    paste(img, rrect(W, 30, 14, (200, 200, 210), bevel=10, spec=0.9), W // 2, 820)
    img.alpha_composite(sky_grad((120, 120, 140), (90, 90, 110), h=H - 2000), (0, 2000))
    for x in range(-100, W + 200, 520):
        paste(img, rrect(400, 330, 60, (230, 80, 80), bevel=40, spec=0.4), x, 1900)
    if mood == 'dusk':
        img = Image.blend(img, Image.new('RGBA', img.size, (120, 60, 110, 255)), 0.18)
    return img


@lru_cache(maxsize=2)
def bg_hill():
    img = sky_grad((80, 60, 150), (255, 165, 120))
    paste(img, ellipse(300, 300, (255, 210, 120), bevel=60, spec=0.4, amb=0.9), 1250, 1300)
    for (x, y, w_, h_, sd) in [(300, 500, 520, 250, 1), (1100, 800, 440, 210, 2)]:
        paste(img, cloud(w_, h_, sd, (255, 190, 200)), x, y)
    paste(img, ellipse(2600, 1500, (110, 150, 100), bevel=200, spec=0.1), W // 2, 2650)
    for i, x in enumerate([180, 1450]):
        put(img, tree(i), x, 2150, s=0.9)
    return img


@lru_cache(maxsize=2)
def bg_park():
    img = bg_town('day').copy()
    put(img, tree(2), 1080, 2700, s=2.6)
    return img


def side_closeup(t, t0, mood='cheer', gog=False, bg='day', confetti=True, gray=0.0, wind=0.0):
    w = blurred(bg).copy()
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.7) * math.pi) * (200 if confetti else 20)
    s = 1.9 * (0.8 + 0.2 * ease_out_back(q))
    draw_zoom(w, t, 760, 2150 - hop, s, mood, gog, shadow=False)
    z = 1.3 + 0.2 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 860, 1800, z)
    if gray:
        img = desat(img, gray)
    fx = {'confetti': t0} if confetti else {}
    if wind:
        fx['wind'] = wind
    return img, fx


def card_scene(t, bg='day'):
    w = blurred(bg).copy()
    t0 = BOUNDS[N]
    draw_zoom(w, t, 520, 2400 - 100 * abs(math.sin(t * 3)), 1.2, 'cheer', True, shadow=False)
    put(w, ivy('happy', (150, 150)), 1150, 2950, s=1.0, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
