"""Helpers for the grudge-rocks story."""
from shlib import *
from gcast import *
from tr_cast import pie
from ecast import fridge


def draw_eli(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0,
             rockw=0, rock_q=1.0, pack=True, bend=0.0, feather=0.0):
    """rockw: width of the grudge rock sticking up from the backpack (0 = none). bend: 0..1 hunched over."""
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    sd = 1 if flip else -1          # rock sits behind the shoulder away from the facing side
    yy = yb - hop
    if pack:
        put(w, backpack(), x + sd * 150 * s, yy - 640 * s, s=s * 0.9, ang=ang, shadow=False)
    if rockw > 0 and rock_q > 0:
        rw = rockw * (0.5 + 0.5 * rock_q)
        put(w, rock(int(rockw), 3), x + sd * (150 * s + rw * 0.4 * s), yy - (640 + 150 * bend) * s, s=s * (rw / rockw), ang=ang - sd * 6, shadow=False)
    if feather > 0:
        put(w, big_feather(), x + sd * 200 * s, yy - 720 * s, s=s * 0.45 * feather, ang=ang - sd * 18 + 6 * math.sin(t * 3), shadow=False)
    spr = eli(face, qa(arms), int(tilt))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    ang2 = ang + (-sd) * 0
    put(w, spr, x, yy, s=s, sx=b[0] * (1 + 0.06 * bend), sy=b[1] * (1 - 0.18 * bend), ang=ang2 + 7 * bend * (-sd), shadow=False)
    fy = yy - ELI_FACE * s * (1 - 0.18 * bend)
    FACES.append((x, fy))
    return x, fy


def draw_wisp(w, t, x, yb, s, mood='happy', hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0, sway=True):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 260 * s, 36 * s)
    spr = wisp(mood)
    if flip:
        spr = flipx(spr)
    a = ang + (5 * math.sin(t * 3.1) if sway else 0)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=a, shadow=False)
    FACES.append((x, yb - hop - WISP_FACE * s))
    return x, yb - hop - WISP_FACE * s


def draw_grudge(w, t, x, yb, s, face='frown', arms=(12, 12), boulder=True, bq=1.0, shadow=True, flip=False, hop=0.0, feather=False):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 700 * s, 70 * s)
    if boulder and bq > 0:
        put(w, rock(900, 11, ROCK_D), x, yb - hop - 900 * s, s=s * 1.75 * bq, shadow=False)
    if feather:
        put(w, big_feather(), x + 120 * s, yb - hop - 1300 * s, s=s * 1.2, ang=-10 + 5 * math.sin(t * 2), shadow=False)
    spr = grudge(face, qa(arms))
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    FACES.append((x, yb - hop - GRUDGE_HEAD * s))
    return x, yb - hop - GRUDGE_HEAD * s


def rock_drop(w, t, t0, x, ytop, yb, rw, seed=0, col=ROCK, label=None, d=0.35):
    """A rock falls from ytop and lands (bottom) at yb at time t0 + d."""
    if t < t0:
        return False
    q = clamp01((t - t0) / d)
    y = lerp(ytop, yb, q * q)
    sq = 1.0
    if q >= 1:
        k = t - t0 - d
        sq = 1 - 0.18 * math.exp(-k * 8) * abs(math.cos(k * 20))
    put(w, rock(int(rw), seed, col, label), x, y, s=1.0, sy=sq, sx=2 - sq, shadow=False)
    if q >= 1:
        poof(w, x, yb - 20, p_(t, t0 + d, 0.5), size=rw / 500, col=(220, 210, 200), seed=seed)
    return q >= 1


def float_up(t, t0, h=600, d=1.2):
    if t < t0:
        return 0.0
    return h * ease_out(p_(t, t0, d)) + 30 * math.sin((t - t0) * 3)


@lru_cache(maxsize=8)
def bgb2(key):
    m = {'town': bg_town, 'home': bg_home, 'class': bg_class, 'lair': rock_room, 'park': bg_park, 'night': bg_night}
    return m[key]().filter(ImageFilter.GaussianBlur(14))


@lru_cache(maxsize=1)
def rock_room():
    w = bg_hall().copy()
    ov = Image.new('RGBA', w.size, (90, 86, 96, 120))
    w.alpha_composite(ov)
    for k in range(7):
        put(w, rock(280 + 40 * (k % 3), 40 + k, ROCK if k % 2 else ROCK_D), 120 + k * 230, 2200 - (k % 2) * 90, s=1.0, shadow=False)
    return w


def wside(t, t0, mood='cheer', bg='town', pop=True, dark=0.0, squashed=False):
    """Wisp fills the frame on the catchphrase."""
    w = bgb2(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.55 * (0.72 + 0.28 * qq)
    if squashed:
        draw_wisp(w, t, 810, 2460, 1.6, 'flat', shadow=False, sy=0.55, sx=1.25, ang=88, sway=False)
        put(w, rock(1100, 11, ROCK_D), 810, 2250, s=1.0, shadow=False)
        big_word(w, '...', 810, 1300, p_(t, t0, 0.8), size=160, col=(255, 255, 255), rot=-4)
        img = cam(w, 810, 1900, 1.0, lift=0.0)
        img = desat(img, 0.35)
        if dark:
            img = night(img, dark)
        return img, {}
    if pop:
        draw_wisp(w, t, 810, 2420, s, mood, hop=80 * boing(t, t0) + 40 * math.sin(t * 2.4), shadow=False, ang=6 * math.sin(t * 5))
        sparkles(w, 810, 1400, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_wisp(w, t, 810, 2420, s, mood, hop=10 * abs(math.sin(t * 3)), shadow=False, ang=-25, sy=0.92)
    img = cam(w, 810, 1850, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def gcard(t, bg='town'):
    w = bgb2(bg).copy()
    t0 = BOUNDS[N]
    draw_eli(w, t, 1050, 2760, 0.95, 'proud', (150, 12), shadow=False, feather=1.0)
    draw_wisp(w, t, 470, 2700, 0.85, 'cheer', shadow=False, hop=40 * math.sin(t * 2.5))
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
