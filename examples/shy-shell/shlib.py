"""Helpers for the shy-shell story."""
from tlib import *
from shcast import *


def tface(t, t0, t1, base='happy', talk='talk'):
    return talk if t0 <= t < t1 and int(t * 7) % 2 == 0 else base


def draw_jade(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = jade(face, qa(arms), int(tilt))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    FACES.append((x, yb - hop - JADE_FACE * s))
    return x, yb - hop - JADE_FACE * s


def draw_bean(w, t, x, yb, s, mood='happy', arms=0, hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 300 * s, 40 * s)
    if mood == 'cheer' and arms == 0:
        arms = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = bean(mood, arms)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    FACES.append((x, yb - hop - BEAN_FACE * s))
    return x, yb - hop - BEAN_FACE * s


def draw_glare(w, t, x, yb, s, face='stern', arms=(12, 12), shadow=True, flip=False, hop=0.0, red=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 600 * s, 70 * s)
    spr = glare(face, qa(arms))
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    FACES.append((x, yb - hop - GLARE_HEAD * s))
    return x, yb - hop - GLARE_HEAD * s


def draw_spot(w, x, yb, s, on=True, soft=False, flip=False):
    """Spotlight on its stand; returns the lens centre."""
    spr = spotlight(on, soft)
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, 700 * s, 70 * s)
    put(w, spr, x, yb, s=s, shadow=False)
    sd = -1 if flip else 1
    return x + sd * 370 * s, yb - 660 * s


def beam(w, x0, y0, x1, y1, r0=90, r1=380, a=0.4, col=(255, 244, 170)):
    """Translucent light cone from the lens (x0, y0) to a pool around (x1, y1)."""
    if a <= 0:
        return
    ov = Image.new('RGBA', w.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    dx, dy = x1 - x0, y1 - y0
    L_ = max(1.0, math.hypot(dx, dy))
    nx, ny = -dy / L_, dx / L_
    pts = [(x0 + nx * r0, y0 + ny * r0), (x1 + nx * r1, y1 + ny * r1), (x1 - nx * r1, y1 - ny * r1), (x0 - nx * r0, y0 - ny * r0)]
    d.polygon(pts, fill=col + (int(255 * a),))
    d.ellipse([x1 - r1, y1 - r1 * 0.28, x1 + r1, y1 + r1 * 0.28], fill=col + (int(255 * min(1, a * 1.3)),))
    ov = ov.filter(ImageFilter.GaussianBlur(18))
    w.alpha_composite(ov)


def draw_shell(w, t, x, yb, s, col=SHELL, peek=True, wd=520, thick=False, ang=0.0, shadow=True, sx=1.0, sy=1.0):
    if shadow:
        ground_shadow(w, x, yb, wd * 1.05 * s, 60 * s)
    spr = shell(col, peek, wd, thick)
    put(w, spr, x, yb + 30 * s, s=s, ang=ang, sx=sx, sy=sy, shadow=False)
    h = wd * 0.72
    FACES.append((x, yb - h * 0.3 * s))
    return x, yb - h * s


def shell_pop(w, t, t0, x, yb, s, col, wd, who, peek=True, size=1.0, seed=0, thick=False):
    """Before t0 draw who() (a function), after t0 a shell with a poof."""
    if t < t0:
        return who()
    q = ease_out_back(p_(t, t0, 0.3))
    draw_shell(w, t, x, yb, s, col, peek, wd, thick, sx=0.6 + 0.4 * q, sy=0.4 + 0.6 * q)
    poof(w, x, yb - wd * 0.35 * s, p_(t, t0, 0.5), size=size, seed=seed)
    return x, yb - wd * 0.72 * s


def blush(w, x, y, s, q):
    if q <= 0:
        return
    for sd in (-1, 1):
        put(w, with_alpha(ellipse(110, 60, (255, 90, 110), bevel=10, spec=0.0), 0.7 * q), x + sd * 140 * s, y + 70 * s, s=s, shadow=False, anchor='c')


def shy_lines(w, x, y, p, s=1.0):
    """Little wobbly 'shy' squiggles above a head."""
    if p <= 0:
        return
    d = ImageDraw.Draw(w)
    for k, dx in enumerate((-120, 0, 120)):
        yy = y - 80 * s - 30 * math.sin(p * 9 + k)
        d.arc([x + dx * s - 40 * s, yy - 40 * s, x + dx * s + 40 * s, yy + 40 * s], 200, 340, fill=(90, 120, 220, int(230 * min(1, p * 3))), width=int(12 * s))


@lru_cache(maxsize=8)
def bgb(key):
    m = {'town': bg_town, 'home': bg_home, 'class': bg_class, 'lair': bg_lair, 'hall': bg_hall, 'park': bg_park}
    return m[key]().filter(ImageFilter.GaussianBlur(14))


def bside(t, t0, mood='cheer', bg='town', pop=True, dark=0.0, shelled=False):
    """Bean fills the frame on the catchphrase."""
    w = bgb(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.55 * (0.72 + 0.28 * qq)
    if shelled:
        wob = 4 * math.sin(t * 9)
        draw_shell(w, t, 810, 2420, 2.1, (150, 110, 70), True, 520, True, ang=wob, shadow=False)
        big_word(w, '...', 810, 1500, p_(t, t0, 0.8), size=160, col=(255, 255, 255), rot=-4)
        img = cam(w, 810, 1900, 1.1, lift=0.0)
        img = desat(img, 0.35)
        if dark:
            img = night(img, dark)
        return img, {}
    if pop:
        draw_bean(w, t, 810, 2420, s, mood, hop=60 * boing(t, t0), shadow=False, ang=6 * math.sin(t * 5))
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_bean(w, t, 810, 2420, s, mood, hop=20 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.94)
    img = cam(w, 810, 1900, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def jcard(t, bg='town'):
    w = bgb(bg).copy()
    t0 = BOUNDS[N]
    draw_jade(w, t, 1050, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_bean(w, t, 470, 2700, 0.85, 'cheer', shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def dance_arms(t, k=0):
    ph = int(t * 4 + k) % 4
    return [(150, 20), (20, 150), (150, 150), (60, 60)][ph]
