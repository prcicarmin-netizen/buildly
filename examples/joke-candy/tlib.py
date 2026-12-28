"""Helpers for the joke-candy story."""
from wlib import *
from tcast import *


def draw_toby(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = toby(face, qa(arms), int(tilt))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    FACES.append((x, yb - hop - TOBY_FACE * s))
    return x, yb - hop - TOBY_FACE * s


def draw_swirl(w, t, x, yb, s, mood='happy', arms=0, hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 300 * s, 40 * s)
    if mood == 'cheer' and arms == 0:
        arms = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = swirl(mood, arms)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    FACES.append((x, yb - hop - SWIRL_FACE * s))
    return x, yb - hop - SWIRL_FACE * s


def draw_sour(w, t, x, yb, s, face='sour', arms=(12, 12), hat=True, shadow=True, flip=False, hop=0.0, red=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 600 * s, 70 * s)
    spr = sour(face, qa(arms), hat)
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    FACES.append((x, yb - hop - SOUR_HEAD * s))
    return x, yb - hop - SOUR_HEAD * s


def sour_hand(x, yb, s, arm, flip=False):
    """Approximate right-hand position for a given arm angle (flip: left side of screen)."""
    sd = -1 if flip else 1
    a = math.radians(arm)
    sx, sy = x + sd * 175 * s, yb - 1250 * s
    return sx + sd * math.sin(a) * 370 * s, sy + math.cos(a) * 370 * s


def draw_vac(w, t, x, yb, s, noz=None, shake=0.0, window=False, inside=None, flip=False, noz_ang=0.0, sag=250):
    """Tank at (x, yb) (bottom centre). noz: (x, y) of the nozzle mouth, or None for no hose."""
    dx = shake * 18 * math.sin(t * 60)
    dy = shake * 10 * math.sin(t * 47)
    spr = vac_tank(window, inside)
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, 1100 * s, 90 * s)
    sd = -1 if flip else 1
    sxk, syk = x + sd * VAC_SOCKET[0] * s + dx, yb - VAC_SOCKET[1] * s + dy
    if noz is not None:
        hose(w, sxk, syk, noz[0], noz[1] - 150 * s, s, sag=sag)
    put(w, spr, x + dx, yb + dy, s=s, shadow=False)
    if noz is not None:
        put(w, nozzle(), noz[0], noz[1] + 60 * s, s=s, ang=noz_ang, shadow=False)
    return sxk, syk


def suck_lines(w, x, y, p, sd=1, n=6, reach=500, seed=0):
    """Air streaks being pulled into a nozzle at (x, y)."""
    if p <= 0:
        return
    d = ImageDraw.Draw(w)
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(-0.6, 0.6)
        ph = (p * 2.5 + k / n) % 1.0
        r0 = reach * (1 - ph)
        r1 = r0 - 120
        if r1 < 30:
            continue
        x0, y0 = x + sd * r0 * math.cos(a), y + r0 * math.sin(a)
        x1, y1 = x + sd * r1 * math.cos(a), y + r1 * math.sin(a)
        d.line([(x0, y0), (x1, y1)], fill=(255, 255, 255, int(200 * (1 - ph))), width=10)


def fall_pos(t, t0, x, ytop, yb, g=2600, rot0=0, spin=200):
    """An item dropped at t0 from ytop, lands on yb and stays. Returns (y, ang, landed)."""
    dt = max(0.0, t - t0)
    y = ytop + 0.5 * g * dt * dt
    if y >= yb:
        return yb, rot0 + spin * math.sqrt(2 * (yb - ytop) / g), True
    return y, rot0 + spin * dt, False


def candy_rain(w, t, t0, x0, x1, yb, n=24, kind='mix', dur=1.6, seed=0, s=1.0, ytop=-200, old=False, pile=0.0, bro=False, stop=None):
    """Candy (or broccoli) rains between x0 and x1, landing at yb (+ small random pile)."""
    if t < t0:
        return
    rnd = random.Random(seed)
    for k in range(n):
        tk = t0 + rnd.uniform(0, dur)
        x = rnd.uniform(x0, x1)
        yl = yb - rnd.uniform(0, pile)
        sc = s * rnd.uniform(0.8, 1.15)
        if t < tk or (stop is not None and tk > stop):
            continue
        y, a, landed = fall_pos(t, tk, x, ytop + rnd.uniform(-200, 0), yl, rot0=rnd.uniform(0, 360), spin=rnd.choice((-1, 1)) * rnd.uniform(120, 300))
        spr = broccoli() if bro else candy_spr(k, kind, old)
        ss = sc * (0.55 if bro else 1.0)
        yb_ = min(y + max(spr.size) * 0.5 * ss, 2860)
        put(w, spr, x, yb_, s=ss, ang=a, shadow=False)


def one_drop(w, t, t0, x, ytop, yb, spr, s=1.0, spin=180):
    if t < t0:
        return False
    y, a, landed = fall_pos(t, t0, x, ytop, yb, spin=spin)
    put(w, spr, x, min(y + spr.size[1] * 0.5 * s, 2860), s=s, ang=a if not landed else 0, shadow=False)
    return landed


def sside(t, t0, mood='cheer', bg='home', pop=True, dark=0.0, rain=True):
    """Swirl fills the frame on the catchphrase; candy sprinkles down around him."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.55 * (0.72 + 0.28 * qq)
    if pop:
        if rain:
            candy_rain(w, t, t0 - 0.1, 150, 1470, 2600, n=18, dur=1.2, seed=int(t0 * 10), s=1.2, ytop=200)
        draw_swirl(w, t, 810, 2420, s, mood, hop=60 * boing(t, t0), shadow=False, ang=6 * math.sin(t * 5))
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_swirl(w, t, 810, 2420, s, mood, hop=20 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.94)
    img = cam(w, 810, 1900, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def tcard(t, bg='home'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    candy_rain(w, t, t0, 100, 1520, 2760, n=26, dur=2.2, seed=77, s=1.1, ytop=300, pile=60)
    draw_toby(w, t, 1050, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_swirl(w, t, 470, 2700, 0.85, 'cheer', shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def sour_room():
    """Sour's yellowish house interior."""
    w = bg_home().copy()
    tint = Image.new('RGBA', w.size, (240, 220, 80, 255))
    w = Image.blend(w, tint, 0.28)
    return w
