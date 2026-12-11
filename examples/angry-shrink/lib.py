"""Shared helpers for the 'angry and you shrink' story."""
import math, random
from engine import *
from cast import *
from chars3 import rock

L_HEAD = 800   # Lucy head center above feet (s=1)


def desat(img, q):
    arr = np.asarray(img.convert('RGB')).astype(np.float32)
    g = arr.mean(2, keepdims=True)
    return Image.fromarray((arr * (1 - q) + g * q).astype(np.uint8)).convert('RGBA')


def vig(img, amt):
    return vignette(img, amt) if amt > 0.01 else img


def blend_bg(a, b, q):
    if q <= 0:
        return bg_town(a).copy()
    if q >= 1:
        return bg_town(b).copy()
    return Image.blend(bg_town(a), bg_town(b), q)


def shrink_k(t, t0, k_to, d=0.6, k_from=1.0):
    """Scale factor going from k_from to k_to starting at t0 (with a little wobble at the end)."""
    q = p_(t, t0, d)
    if q <= 0:
        return k_from
    e = ease_out_back(q) if k_to > k_from else ease_out(q)
    return k_from + (k_to - k_from) * e


def angry_shake(t, on, a=10):
    return a * math.sin(t * 60) if on else 0


def draw_lucy(w, t, x, yb, s, face='happy', arms=(8, 8), hug=False, hood=False, tilt=0, flip=False, shadow=True, breathe=0.0):
    spr = lucy(face, tuple(int(a) for a in arms), tilt, hug, hood)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    sx, sy = b[0] * (1 + 0.05 * breathe), b[1] * (1 + 0.04 * breathe)
    put(w, spr, x, yb, s=s, sx=sx, sy=sy, shadow=shadow)


def draw_puff(w, t, x, yb, s, mood='happy', hop=0.0, ang=0.0, shadow=True, breathe=0.0, flip=False):
    spr = puff(mood)
    if flip:
        spr = flipx(spr)
    b = bob(t, 2.4, 0.04)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * (1 + 0.12 * breathe), sy=b[1] * (1 + 0.1 * breathe), ang=ang, shadow=shadow)


def draw_grumble(w, t, x, yb, s, face='grump', horn=True, honk=False, red=0.0, sq=(1, 1), shadow=True):
    spr = grumble(face, horn, honk, round(red * 5) / 5)
    put(w, spr, x, yb, s=s, sx=sq[0], sy=sq[1], shadow=shadow)


def horn_pos(x, yb, s):
    return x + 640 * s, yb - 1870 * s


def honk_wave(w, x, y, p, maxr=700):
    """Expanding rings out of the horn."""
    if p <= 0 or p >= 1:
        return
    d = ImageDraw.Draw(w)
    for k in range(3):
        q = p - k * 0.15
        if 0 < q < 1:
            r = 60 + q * maxr
            a = int(230 * (1 - q))
            d.arc([x + 40 - r * 0.6, y - r, x + 40 + r * 0.6 + r, y + r], -50, 50, fill=(255, 240, 120, a), width=int(18 * (1 - q) + 4))


TOWN = [('kid', 0, 260, 0.72), ('teacher', None, 520, 0.68), ('dad', None, 1110, 0.68), ('kid', 3, 1370, 0.72)]


def folk(kind, i, angry=False):
    if kind == 'kid':
        return kid(i)
    if kind == 'teacher':
        return teacher(False)
    return dad('angry' if angry else 'happy')


def draw_town_folk(w, t, yb=2600, ks=(1, 1, 1, 1), shake=0.0, angry=False, xs=None):
    for k, (kind, i, x, s) in enumerate(TOWN):
        if xs:
            x = xs[k]
        sh = shake * math.sin(t * 47 + k * 2)
        put(w, folk(kind, i, angry), x + sh, yb, s=s * ks[k])


def side_closeup(t, t0, mood='calm', bg='day', extra=None, confetti=True, gray=0.0, scale=1.0):
    w = blurred(bg).copy()
    if extra:
        extra(w)
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.7) * math.pi) * (220 if confetti else 20)
    s = 2.3 * (0.8 + 0.2 * ease_out_back(q)) * scale
    br = math.sin(clamp01((t - t0) / 1.0) * math.pi) if mood == 'calm' else 0
    draw_puff(w, t, 810, 2050 - hop, s, mood, shadow=False, breathe=br)
    z = 1.3 + 0.2 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1750, z)
    if gray:
        img = desat(img, gray)
    fx = {'confetti': t0} if confetti else {}
    return img, fx


@lru_cache(maxsize=2)
def bg_living():
    img = sky_grad((255, 236, 210), (245, 215, 185))
    paste(img, rrect(460, 560, 30, (250, 250, 250), bevel=14), 1250, 900)
    img.alpha_composite(sky_grad((120, 195, 255), (200, 235, 255), h=480, w=380), (1060, 660))
    paste(img, rrect(300, 220, 20, (255, 210, 120), bevel=16, spec=0.4), 380, 800)
    paste(img, rrect(260, 180, 14, (120, 190, 160), bevel=10), 380, 800)
    floor = sky_grad((200, 150, 110), (170, 120, 85), h=H - 1900)
    img.alpha_composite(floor, (0, 1900))
    paste(img, ellipse(1300, 300, (230, 120, 130), bevel=40, spec=0.2), 810, 2500)
    return img


@lru_cache(maxsize=2)
def bg_kitchen():
    img = sky_grad((255, 245, 225), (250, 230, 200))
    for x in range(0, W, 180):
        for y in range(300, 1700, 180):
            paste(img, rrect(170, 170, 14, (235, 245, 250) if (x // 180 + y // 180) % 2 else (215, 235, 245), bevel=8, spec=0.1), x + 90, y + 90)
    paste(img, rrect(W + 60, 220, 30, (190, 130, 90), bevel=30, spec=0.3), W // 2, 1950)
    img.alpha_composite(sky_grad((150, 100, 70), (120, 80, 55), h=H - 2050), (0, 2050))
    return img


def qmark(w, x, y, s, p):
    from functools import lru_cache as _l
    if p <= 0:
        return
    f = ImageFont.truetype(FONT, 300)
    m = Image.new('L', (260, 380), 0)
    ImageDraw.Draw(m).text((20, -30), '?', font=f, fill=255)
    put(w, shade(m, (255, 214, 0), bevel=20, spec=0.8), x, y, s=s * ease_out_back(min(1, p)), shadow=False, anchor='c')


def hearts(w, x, y, p, n=4, seed=0, size=1.0):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        q = clamp01(p * 1.3 - k * 0.12)
        if 0 < q < 1:
            a = math.sin(q * math.pi)
            put(w, heart_spr(), x + rnd.uniform(-150, 150) * size, y - q * 400 * size, s=size * (0.6 + 0.4 * a), alpha=a, shadow=False, anchor='c')


@lru_cache(maxsize=1)
def heart_spr():
    m = mask(120, 110, lambda d, s: (d.ellipse([0, 0, 64 * s, 64 * s], fill=255), d.ellipse([56 * s, 0, 120 * s, 64 * s], fill=255), d.polygon([(6 * s, 46 * s), (114 * s, 46 * s), (60 * s, 110 * s)], fill=255)))
    return shade(m, (255, 90, 130), bevel=20, spec=0.8)


def steam(w, x, y, p, seed=0, size=1.0):
    """Angry steam puffs from the head."""
    if p <= 0:
        return
    for side in (-1, 1):
        q = (p * 1.6 + (0.5 if side > 0 else 0)) % 1.0
        put(w, puff_spr((255, 255, 255)), x + side * (80 + 60 * q) * size, y - 200 * q * size, s=size * (0.3 + 0.4 * q), alpha=0.9 * (1 - q), shadow=False, anchor='c')


def card_scene(t, bg='day'):
    w = blurred(bg).copy()
    t0 = BOUNDS[N]
    draw_puff(w, t, 560, 2350 - 100 * abs(math.sin(t * 3)), 1.5, 'cheer', shadow=False)
    put(w, lucy('happy', (150, 150)), 1150, 2950, s=1.0, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
