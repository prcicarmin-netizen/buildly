"""Helpers for the burp-bubble story."""
from bcast import *
from base_cast import hat, teacup, baby


def draw_ben(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0, cheeks=0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = ben(face, qa(arms), int(tilt), cheeks)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    FACES.append((x, yb - hop - BEN_FACE * s))
    return x, yb - hop - BEN_FACE * s


def draw_fizz(w, t, x, yb, s, mood='happy', cap=True, cork=False, arms=0, hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 300 * s, 40 * s)
    if mood == 'cheer' and arms == 0:
        arms = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = fizz(mood, cap, cork, arms)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    FACES.append((x, yb - hop - 360 * s))
    return x, yb - hop - 650 * s


def draw_needle(w, t, x, yb, s, face='frown', arms=(12, 12), umb='hold', point=False, hat=True, red=0.0, shadow=True, flip=False, hop=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 600 * s, 70 * s)
    spr = needle(face, qa(arms), umb, point, hat)
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    FACES.append((x, yb - hop - NEEDLE_HEAD * s))
    return x, yb - hop - NEEDLE_HEAD * s


def needle_tip(x, yb, s, flip=False):
    """Tip of the jabbing umbrella."""
    return x + (-1 if flip else 1) * 1050 * s, yb - 1290 * s


def burp_bubble(w, t, x, y, t0, r=160, rise=500, dur=1.6, dx=0.0, popt=None, seed=0, square=False):
    """A bubble that blows out at (x, y) from t0, grows and rises; pops at popt."""
    if t < t0:
        return None
    if popt is not None and t >= popt:
        popburst(w, x + dx * p_(popt, t0, dur), y - rise * ease_io(p_(popt, t0 + 0.3, dur)), p_(t, popt, 0.45), size=r / 160, seed=seed)
        return None
    g = ease_out_back(p_(t, t0, 0.35))
    u = ease_io(p_(t, t0 + 0.3, dur))
    bx, by = x + dx * u, y - rise * u - r * g
    bub(w, bx, by, r * max(0.15, g), wob=seed, t=t, square=square)
    return bx, by


def folk_spr(kind, face='happy'):
    if kind == 'dog':
        return dog()
    if isinstance(kind, int):
        return skid(kind, sad=(face == 'sad'))
    if kind == 'baby':
        return baby('happy')
    return adult(kind, False, face)


def folk_n(w, t, x, yb, s, kind, face='happy', flip=False, hop=0.0, ang=0.0, shadow=True, tint_=None):
    spr = folk_spr(kind, face)
    if tint_ is not None:
        spr = redden(spr, tint_) if tint_ != 'purple' else spr
    if flip:
        spr = flipx(spr)
    if shadow and hop < 300:
        ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    hy = yb - hop - top_of(spr) * s
    FACES.append((x, hy + 0.2 * top_of(spr) * s))
    return x, hy


def fside(t, t0, mood='cheer', bg='home', pop=True, cork=False, dark=0.0):
    """Fizz fills the frame on the catchphrase; a bubble puffs out of him."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.6 * (0.72 + 0.28 * qq)
    if pop:
        draw_fizz(w, t, 810, 2380, s, mood, hop=60 * boing(t, t0), shadow=False)
        for k in range(5):
            burp_bubble(w, t, 810 + (k - 2) * 90, 2380 - 680 * s, t0 + 0.05 + k * 0.12, r=90 + 30 * (k % 3), rise=700, dx=(k - 2) * 160, seed=k)
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_fizz(w, t, 810, 2380, s, mood, cork=cork, hop=20 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.94)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def bcard(t, bg='home'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_ben(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_fizz(w, t, 470, 2700, 0.8, 'cheer', shadow=False)
    for k in range(6):
        burp_bubble(w, t, 300 + k * 200, 2300, t0 + 0.1 + k * 0.25, r=80 + 20 * (k % 3), rise=900, seed=k)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
