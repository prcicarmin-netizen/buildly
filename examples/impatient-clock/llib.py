"""Helpers for the impatient-clock story."""
from grlib import *
from lcast import *


def head_clock(w, t, x, ytop, s, q=1.0, ring=True, col=CLK, size=1.0, t0=0.0):
    """Alarm clock sitting on top of a head (ytop = top of head). q = pop-in amount."""
    if q <= 0:
        return
    rg = ring and q >= 1
    ph = (int(t * 22) % 2) + 1 if rg else 0
    sc = s * 0.55 * size * ease_out_back(min(1.0, q))
    ang = (9 * math.sin(t * 70)) if rg else 0
    put(w, alarm(ph, col), x + (10 * math.sin(t * 90) if rg else 0), ytop + 30 * s, s=sc, ang=ang, shadow=False)
    if rg:
        ring_lines(w, x, ytop - 300 * sc, (t * 3) % 1, s=sc)


def draw_lily(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0,
              clock=0.0, ring=True, csize=1.0, shake=0.0, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = lily(face, qa(arms), int(tilt))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    xx = x + (shake * 18 * math.sin(t * 80))
    put(w, spr, xx, yb - hop, s=s, sx=b[0] * sx, sy=b[1] * sy, ang=ang, shadow=False)
    top = yb - hop - LILY_TOP * s * sy
    head_clock(w, t, xx, top, s, clock, ring, size=csize)
    fy = yb - hop - LILY_FACE * s
    FACES.append((x, fy))
    return x, fy


def draw_sandy(w, t, x, yb, s, mood='happy', level=0.5, empty=False, hop=0.0, ang=0.0, shadow=True, sx=1.0, sy=1.0, sway=True):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 300 * s, 40 * s)
    spr = sandy(mood, round(level * 10) / 10, empty)
    a = ang + (4 * math.sin(t * 3.1) if sway else 0)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=a, shadow=False)
    FACES.append((x, yb - hop - SANDY_FACE * s))
    return x, yb - hop - SANDY_FACE * s


def draw_rush(w, t, x, yb, s, face='frown', arms=(12, 12), shadow=True, flip=False, hop=0.0, watch=True, hand=None, ang=0.0, lean=0.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 600 * s, 70 * s)
    spr = rush(face, qa(arms))
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang + lean, shadow=False)
    if watch:
        hh = int(t * 4) % 12 if hand is None else hand
        put(w, stopwatch(hh), x - (1 if not flip else -1) * 40 * s, yb - hop - 1150 * s, s=s * 0.62, anchor='c', shadow=False)
    FACES.append((x, yb - hop - RUSH_HEAD * s))
    return x, yb - hop - RUSH_HEAD * s


def speed_lines(w, x, y, p, sd=1, n=5, s=1.0):
    d = ImageDraw.Draw(w)
    for k in range(n):
        yy = y + (k - n / 2) * 110 * s
        L = (260 + 80 * (k % 2)) * s
        x0 = x - sd * (120 + 200 * ((p + k * 0.3) % 1)) * s
        d.line([(x0, yy), (x0 - sd * L, yy)], fill=(255, 255, 255, 200), width=max(6, int(16 * s)))


@lru_cache(maxsize=8)
def bgb3(key):
    m = {'town': bg_town, 'home': bg_home, 'kitchen': bg_kitchen, 'lair': clock_room, 'park': bg_park, 'night': bg_night, 'nightt': night_town}
    return m[key]().filter(ImageFilter.GaussianBlur(14))


@lru_cache(maxsize=1)
def night_town():
    w = bg_town().copy()
    ov = Image.new('RGBA', w.size, (20, 26, 80, 150))
    w.alpha_composite(ov)
    rnd = random.Random(4)
    d = ImageDraw.Draw(w)
    for k in range(60):
        x, y = rnd.uniform(0, w.size[0]), rnd.uniform(0, 1300)
        r = rnd.uniform(3, 8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230, 230))
    return w


@lru_cache(maxsize=1)
def clock_room():
    w = bg_hall().copy()
    ov = Image.new('RGBA', w.size, (60, 50, 90, 110))
    w.alpha_composite(ov)
    cols = [CLK, (70, 150, 240), (250, 170, 60), (120, 200, 110), (200, 110, 230)]
    for k in range(14):
        put(w, alarm(0, cols[k % 5]), 100 + (k % 7) * 240, 1100 + (k // 7) * 520, s=0.42, shadow=False)
    return w


def sside(t, t0, mood='cheer', bg='town', pop=True, dark=0.0, empty=False, level=0.5):
    """Sandy fills the frame on the catchphrase."""
    w = bgb3(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.45 * (0.72 + 0.28 * qq)
    if pop:
        draw_sandy(w, t, 810, 2480, s, mood, level=level, hop=80 * boing(t, t0) + 30 * math.sin(t * 2.4), shadow=False, ang=6 * math.sin(t * 5))
        sparkles(w, 810, 1300, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_sandy(w, t, 810, 2480, s, mood, level=level, empty=empty, hop=10 * abs(math.sin(t * 3)), shadow=False, ang=-8, sy=0.95)
    img = cam(w, 810, 1850, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def lcard(t, bg='town'):
    w = bgb3(bg).copy()
    t0 = BOUNDS[N]
    draw_lily(w, t, 1050, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_sandy(w, t, 470, 2700, 0.75, 'cheer', shadow=False, hop=40 * math.sin(t * 2.5))
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
