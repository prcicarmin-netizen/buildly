"""Helpers for the singing story."""
from plib import *
from scast import *
import base_lib as _BL
from base_cast import music_note, baby


def dance(t, amt=1.0, f=2.2, seed=0.0):
    """Returns (dx, hop, ang) for a bouncy dance."""
    if amt <= 0:
        return 0.0, 0.0, 0.0
    ph = t * f * 2 * math.pi + seed
    return 40 * amt * math.sin(ph * 0.5), 90 * amt * abs(math.sin(ph)), 10 * amt * math.sin(ph * 0.5)


def draw_rosa(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0.0, hop=0.0, ang=0.0, shadow=True, flip=False, sing=False):
    if shadow:
        ground_shadow(w, x, yb, 420 * s, 60 * s)
    spr = rosa(face, arms, tilt)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    if sing:
        notes(w, x + 150 * s, yb - hop - 1150 * s, t, 0, seed=int(x) % 7, size=s * 1.1)


def draw_wobble(w, t, x, yb, s, mood='happy', jig=1.0, flat=0.0, hop=0.0, ang=0.0, shadow=True):
    """jig: amount of jelly wiggle. flat 0..1 squashes him into a pancake."""
    if shadow and hop < 300:
        ground_shadow(w, x, yb, 380 * s * (1 + flat), 40 * s)
    blink = (t * 10) % 37 < 1.2
    spr = wobble(mood, blink)
    wq = 0.07 * jig * math.sin(t * 17)
    sx = (1 + wq) * (1 + 0.9 * flat)
    sy = (1 - wq) * (1 - 0.62 * flat)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang + 5 * jig * math.sin(t * 8.5), shadow=False)


def draw_hush(w, t, x, yb, s, face='stern', arms=(10, 10), muff=True, shush=False, red=0.0, hop=0.0, ang=0.0, shadow=True, sx=1.0, sy=1.0):
    if shadow:
        ground_shadow(w, x, yb, 700 * s, 70 * s)
    spr = hush(face, tuple(int(a) for a in arms), muff, shush, round(red * 4) / 4)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * sx, sy=b[1] * sy, ang=ang, shadow=False)


def hush_head(x, yb, s):
    return x, yb - (HH - HUSH_HEAD) * s


# adult sprite: 700 x 1500, head centre ~ 330 from top
AD_HEAD = 1500 - 1180


def sfolk(w, t, x, yb, s, kind='mom', face='happy', muff=False, dance_=0.0, hop=0.0, ang=0.0, shadow=True, seed=0.0, gray=False):
    dx, dh, da = dance(t, dance_, seed=seed)
    if kind == 'dog':
        spr = dog()
    elif isinstance(kind, int):
        spr = skid(kind, sad=(face == 'sad'))
    else:
        spr = adult(kind, False, face)
    if shadow:
        ground_shadow(w, x + dx, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012) if not gray else (1, 1)
    put(w, spr, x + dx, yb - hop - dh, s=s, sx=b[0], sy=b[1], ang=ang + da, shadow=False)
    if muff and kind != 'dog' and not isinstance(kind, int):
        hy = yb - hop - dh - (spr.size[1] - 330) * s
        put(w, muffs(), x + dx, hy + 260 * 0.7 * s, s=0.7 * s, ang=ang + da, shadow=False)
    elif muff and kind == 'dog':
        put(w, muffs(MUFF, 380), x + dx + 60 * s, yb - hop - dh - 300 * s, s=0.5 * s, shadow=False)


def muff_fly(w, t, t0, x, y, s, tx=None, ty=None, d=1.2, seed=0):
    """A pair of earmuffs dances off a head and flies away (or to tx, ty)."""
    q = p_(t, t0, d)
    if q <= 0:
        return
    tx = x + (500 if seed % 2 else -500) if tx is None else tx
    ty = y - 1300 if ty is None else ty
    xx = lerp(x, tx, ease_io(q)) + 80 * math.sin(q * 12 + seed)
    yy = lerp(y, ty, ease_io(q)) - 300 * math.sin(q * math.pi)
    put(w, muffs(), xx, yy, s=0.7 * s, ang=360 * q * (1 if seed % 2 else -1), shadow=False, alpha=1 - p_(q, 0.85, 0.15) if tx is None else 1)


def note_burst(w, t, t0, x, y, size=1.0, n=5, seed=0, d=1.6):
    for k in range(n):
        q = p_(t, t0 + k * 0.12, d)
        if 0 < q < 1:
            a = (k * 2.3 + seed) % (2 * math.pi)
            put(w, music_note(), x + math.cos(a) * 520 * q * size, y - 400 * q * size + math.sin(a) * 200 * q, s=size * (0.6 + 0.4 * math.sin(q * math.pi)),
                ang=20 * math.sin(t * 6 + k), alpha=math.sin(q * math.pi), shadow=False, anchor='c')


def note_stream(w, t, x, y, size=1.0, seed=0, n=4, big=False):
    for k in range(n):
        q = (t * 0.7 + k / n + seed * 0.17) % 1
        put(w, music_note(), x + 120 * math.sin(q * 6 + k) * size + 260 * q * size, y - 520 * q * size, s=size * (1.6 if big else 0.8) * (0.6 + 0.5 * q),
            ang=15 * math.sin(t * 5 + k), alpha=math.sin(q * math.pi), shadow=False, anchor='c')


def wside(t, t0, mood='cheer', bg='day', confetti=True, flat=0.0):
    """Wobble fills the frame and wiggles on the catchphrase."""
    w = blur_of(bg).copy()
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hp = 240 * math.sin(lp * math.pi) if confetti else 0
    s = 2.2 * (0.72 + 0.28 * q)
    draw_wobble(w, t, 810, 2500, s, mood, jig=1.6 if confetti else 0.25, flat=flat, hop=hp, shadow=False)
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
        note_burst(w, t, t0, 810, 1600, 1.4, 6, int(t0))
    img = cam(w, 810, 1950, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not confetti:
        img = desat(img, 0.5)
    return img, ({'confetti': t0} if confetti else {})


def scard(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    dx, dh, da = dance(t, 0.6)
    draw_rosa(w, t, 1010 + dx, 2760, 0.98, 'happy', (150, 12), hop=dh, ang=da, shadow=False)
    draw_wobble(w, t, 470, 2720, 1.15, 'cheer', jig=1.5, hop=70 * abs(math.sin(t * 5)), shadow=False)
    note_stream(w, t, 700, 1600, 1.2, 3, 5)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (60, 20, 70, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def shush_wind(w, t, t0, x, y, dirx=1, d=0.9, size=1.0):
    q = p_(t, t0, d)
    if 0 < q < 1:
        for k in range(5):
            yy = y + (k - 2) * 90 * size
            L = 900 * size * ease_out(q)
            put(w, rrect(int(max(20, L)), 22, 11, (255, 255, 255)), x + dirx * L / 2, yy + 20 * math.sin(k + t * 9), s=1.0, alpha=0.7 * (1 - q), shadow=False, anchor='c')


def square(w):
    for x in (140, 1480):
        put(w, lamp_post(True), x, 2500, s=0.8, shadow=False)
    return w
