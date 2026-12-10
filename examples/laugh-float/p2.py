"""Part two: nobody floats alone."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from townlib import *
from chars3 import rock


@lru_cache(maxsize=1)
def young_gravel():
    c = kid(1).copy()
    paste(c, ellipse(330, 60, IRON, bevel=18, spec=0.8), 250, 120)
    paste(c, ellipse(200, 140, IRON, bevel=36, spec=0.8), 250, 70)
    return c


GIANT_Y = 1250  # giant anchor center while it hangs over the town


def giant(w, t, x, y, s=2.2, ang=None):
    put(w, anchor(), x, y, s=s, ang=3 * math.sin(t * 1.5) if ang is None else ang, shadow=False, anchor='c')


@lru_cache(maxsize=1)
def joke_sign():
    c = Image.new('RGBA', (760, 520), (0, 0, 0, 0))
    paste(c, rrect(40, 300, 16, (150, 100, 60), bevel=12), 200, 370)
    paste(c, rrect(40, 300, 16, (150, 100, 60), bevel=12), 560, 370)
    paste(c, rrect(700, 260, 40, (255, 214, 80), bevel=30, spec=0.6), 380, 150)
    f = ImageFont.truetype(FONT, 110)
    d = ImageDraw.Draw(c)
    tw = d.textlength('Joke Club', font=f)
    d.text((380 - tw / 2, 85), 'Joke Club', font=f, fill=(150, 50, 90, 255))
    return c


def S1(t):
    w = bg_town('dusk').copy()
    tg = wt(1, 'giant')
    q = ease_out(p_(t, tg - 0.2, 1.6))
    giant(w, t, 810, lerp(-300, 700, q), s=1.2 + 1.0 * q)
    for k, (kind, i, x, s) in enumerate(TOWN):
        put(w, folk(kind, i), x, 2700, s=s * 0.8)
    draw_theo(w, t, 810, 2820, 0.8, 'shock' if t >= tg else 'happy', (8, 8))
    c = camlerp(t, [(0, 810, 1900, 1.15), (BOUNDS[1], 810, 1700, 1.15)])
    return vig(cam(w, *c), 0.6), {}


def S2(t):
    w = bg_town('day').copy()
    tl, tf = wt(2, 'laugh'), wt(2, 'float')
    lf = lift_of(t, tf - 0.1, 450, 0.9)
    draw_theo(w, t, 600, 2750, 1.0, 'laugh' if t >= tl else 'happy', (150, 150) if t >= tl else (8, 8), lift=lf)
    draw_bounce(w, t, 1100, 2750, 1.0, 'laugh' if t >= tl else 'happy', lift=lf * 1.3)
    ha(w, 600, 1800 - lf, p_(t, tl, 1.6), seed=1)
    sparkles(w, 810, 2500, p_(t, tf, 1.0), spread=360, seed=2)
    c = camlerp(t, [(BOUNDS[1], 810, 2050, 1.3), (tf + 0.4, 810, 1850, 1.3), (BOUNDS[2], 810, 1800, 1.3)])
    return cam(w, *c), {}


def S3(t):
    w = bg_town('dusk').copy()
    tb, tn = wt(3, 'Bounce'), wt(3, 'not')
    draw_theo(w, t, 660, 2750, 1.0, 'happy' if t < tb else 'nervous', (8, 150) if t < tb else (8, 8))
    draw_bounce(w, t, 1100, 2750, 1.15, 'sad' if t >= tn else 'scared')
    giant(w, t, 1200, 600, s=1.0)
    c = camlerp(t, [(BOUNDS[2], 810, 2050, 1.3), (tb - 0.1, 810, 2050, 1.3), (tn, 950, 2150, 1.4), (BOUNDS[3], 960, 2150, 1.42)])
    return vig(cam(w, *c), 0.5), {}


def S4(t): return side_closeup(t, ls(4), 'sad', bg='dusk', confetti=False)


def S5(t):
    w = bg_town('dusk').copy()
    tf, tt = wt(5, 'falling'), wt(5, 'town')
    q = ease_io(p_(t, tf - 0.4, 2.4))
    giant(w, t, 810, lerp(500, GIANT_Y, q), s=2.2)
    for k, (kind, i, x, s) in enumerate(TOWN):
        put(w, folk(kind, i), x, 2700, s=s * 0.85, sx=1 - 0.03 * math.sin(t * 30) * (t > tt), sy=1)
    c = camlerp(t, [(BOUNDS[4], 810, 1100, 1.2), (tt - 0.3, 810, 1700, 1.15), (BOUNDS[5], 810, 1800, 1.15)])
    return vig(cam(w, *c, shake=0.15 if t > tt else 0, t=t), 0.7), {}


def S6(t):
    w = bg_town('dusk').copy()
    tp, tc = wt(6, 'pushed'), wt(6, 'care')
    push = 25 * abs(math.sin(t * 9)) if t >= tp else 0
    giant(w, t, 810, 1150, s=2.2, ang=0)
    xs = [380, 640, 980, 1240]
    for k, (kind, i, x, s) in enumerate(TOWN):
        float_put(w, folk(kind, i), xs[k], 2750, s * 0.9, push + 10 * k % 2, t, k, ang=0)
    draw_theo(w, t, 810, 2850, 0.85, 'nervous' if t >= tc else 'determined', (150, 150), lift=push)
    c = camlerp(t, [(BOUNDS[5], 810, 2000, 1.2), (BOUNDS[6], 810, 2050, 1.25)])
    return vig(cam(w, *c), 0.5), {}


BCOLS = [(255, 90, 110), (255, 200, 60), (90, 180, 255), (130, 220, 120), (200, 120, 255)]


def S7(t):
    w = bg_town('dusk').copy()
    tb, tg = wt(7, 'balloons'), wt(7, 'gave')
    giant(w, t, 810, 1150, s=2.2, ang=0)
    for k, col in enumerate(BCOLS):
        q = p_(t, tb + k * 0.1, 0.4)
        if q <= 0:
            continue
        g = p_(t, tg + k * 0.07, 0.7)
        bx = 810 + (k - 2) * 210 + g * (k - 2) * 120
        by = 900 - 200 * abs(k - 2) * 0.3 - 900 * ease_in(g)
        spr = balloon(col)
        put(w, spr, bx, by, s=1.2 * ease_out_back(q) * (1 - 0.45 * g), sy=1 - 0.4 * g, ang=(k - 2) * 15 * g + 25 * g * math.sin(t * 9 + k), shadow=False, anchor='c')
    draw_theo(w, t, 300, 2850, 0.8, 'nervous' if t >= tg else 'happy', (8, 8))
    c = camlerp(t, [(BOUNDS[6], 810, 1800, 1.2), (BOUNDS[7], 810, 1600, 1.2)])
    return vig(cam(w, *c), 0.4), {}


def ease_in(x):
    x = clamp01(x)
    return x * x


def S8(t): return side_closeup(t, ls(8), 'scared', bg='dusk', confetti=False)


def sit_gravel(w, t, x, yb, s, face='sad'):
    draw_gravel(w, t, x, yb, s, face)
    put(w, rock(), x, yb + 60 * s, s=1.7 * s, shadow=True)


def S9(t):
    w = bg_hill().copy()
    tg, ta = wt(9, 'Gravel'), wt(9, 'alone')
    sit_gravel(w, t, 1050, 2350, 0.6, 'sad')
    draw_theo(w, t, 420, 2780, 0.8, 'nervous', (8, 8))
    c = camlerp(t, [(BOUNDS[8], 700, 2150, 1.2), (tg, 800, 2100, 1.25), (ta, 1030, 1950, 1.7), (BOUNDS[9], 1040, 1950, 1.75)])
    return vig(cam(w, *c), 0.7), {}


def S10(t):
    w = bg_town('dusk').copy()
    tl, tf = wt(10, 'laughed'), wt(10, 'floated')
    lf = lift_of(t, tl, 600, 1.0) + lift_of(t, tf, 900, 1.6)
    dx = 500 * ease_io(p_(t, tf, 1.8))
    float_put(w, young_gravel(), 810 + dx, 2700, 0.9, lf, t, 3)
    ha(w, 810 + dx, 1850 - lf, p_(t, tl, 1.6), seed=10, size=0.8)
    for k, x in enumerate((250, 450)):
        put(w, folk('kid', k * 2), x, 2750, s=0.7)
    c = camlerp(t, [(BOUNDS[9], 810, 2100, 1.25), (tf, 850, 1900, 1.25), (BOUNDS[10], 1100, 1300, 1.3)])
    img = cam(w, *c)
    return vig(desat(img, 0.25), 0.8), {'warm': 0.5}


def S11(t):
    w = bg_night().copy()
    ta = wt(11, 'alone')
    q = p_(t, BOUNDS[10], BOUNDS[11] - BOUNDS[10])
    float_put(w, young_gravel(), lerp(600, 1100, q), 1500, 0.55, 300, t, 4)
    c = camlerp(t, [(BOUNDS[10], 810, 1300, 1.2), (ta, 900, 1200, 1.4), (BOUNDS[11], 950, 1150, 1.7)])
    return vig(desat(cam(w, *c), 0.2), 1.0), {}


def S12(t):
    w = bg_hill().copy()
    ta = wt(12, 'anchors')
    for k, (x, y, s, a) in enumerate([(380, 2550, 0.45, -20), (560, 2620, 0.4, 15), (1250, 2560, 0.45, 25), (1420, 2650, 0.35, -10), (300, 2700, 0.35, 40), (1100, 2720, 0.3, -30)]):
        q = p_(t, ta + k * 0.08, 0.3)
        if q > 0:
            put(w, anchor(), x, y, s=s * ease_out_back(q), ang=a, shadow=False)
    draw_gravel(w, t, 810, 2780, 0.95, 'sad')
    c = camlerp(t, [(BOUNDS[11], 810, 2050, 1.2), (BOUNDS[12], 810, 1900, 1.4)])
    return vig(cam(w, *c), 0.8), {'warm': 0.3}


def S13(t):
    w = bg_hill().copy()
    tf = wt(13, 'float')
    sit_gravel(w, t, 1000, 2550, 0.85, 'shock' if t >= tf else 'sad')
    draw_theo(w, t, 470, 2850, 0.75, 'happy' if t >= tf - 0.5 else 'proud', (8, 150 if t >= tf else 8))
    sparkles(w, 750, 1900, p_(t, tf, 1.2), spread=300, seed=13)
    c = camlerp(t, [(BOUNDS[12], 760, 2150, 1.3), (BOUNDS[13], 760, 2050, 1.45)])
    return cam(w, *c), {'warm': 0.4 + 0.6 * p_(t, tf, 0.8)}


def S14(t):
    w = bg_hill().copy()
    tj, tp = wt(14, 'joke'), wt(14, 'pickle')
    draw_bounce(w, t, 560, 2700, 1.0, 'laugh' if t >= tp else 'happy', lift=40 * abs(math.sin(t * 6)))
    sit_gravel(w, t, 1150, 2650, 0.75, 'shock' if t >= tp else 'sad')
    q = p_(t, tp, 0.4)
    if q > 0:
        put(w, pickle_spr(), 810, 1700, s=1.6 * ease_out_back(q), ang=15 * math.sin(t * 4), shadow=False, anchor='c')
        sparkles(w, 810, 1700, p_(t, tp, 1.0), spread=260, seed=14)
    c = camlerp(t, [(BOUNDS[13], 830, 2150, 1.3), (tp - 0.1, 830, 2100, 1.3), (BOUNDS[14], 830, 1850, 1.55)])
    return cam(w, *c), {'warm': 0.5}


def S15(t):
    w = bg_hill().copy()
    ts, tg, tb = wt(15, 'snort'), wt(15, 'giggle'), wt(15, 'biggest')
    face = 'laugh' if t >= tg else ('smile' if t >= ts else 'sad')
    jig = (8 if t >= ts else 0) + (18 if t >= tb else 0)
    draw_gravel(w, t, 810 + jig * math.sin(t * 40), 3100, 1.5, face, arm_up=t >= tb)
    img = cam(w, *camlerp(t, [(BOUNDS[14], 810, 1700, 1.4), (BOUNDS[15], 810, 1650, 1.5)]), shake=0.3 if t >= tb else 0, t=t)
    shockwave(img, OW / 2, 700, p_(t, tb, 0.8), maxr=900)
    for k, tt in enumerate((ts, tg, tb)):
        ha(img, OW / 2 + (k - 1) * 260, 900, p_(t, tt, 1.6), size=0.9 + 0.4 * k, seed=15 + k)
    return img, {'warm': 0.5}


def S16(t):
    w = bg_town('dusk').copy()
    tf, tl = wt(16, 'floated'), wt(16, 'lifted')
    lf = lift_of(t, tf - 0.1, 500, 1.0) + lift_of(t, tl, 800, 2.0)
    gx, gyb = 810, 2400
    # anchor hangs from his hands
    ay = min(1150, gyb - lf - 1500 * 0.6 + 200 + 836)
    giant(w, t, gx, ay, s=2.2, ang=0 if t < tl else None)
    draw_gravel(w, t, gx, gyb, 0.6, 'laugh', lift=lf, float_pose=True)
    sparkles(w, gx, gyb - lf - 600, p_(t, tl, 1.2), spread=400, seed=16, n=8)
    c = camlerp(t, [(BOUNDS[15], 810, 2000, 1.2), (tl, 810, 1700, 1.2), (BOUNDS[16], 810, 1100, 1.25)])
    return cam(w, *c), {}


def S17(t):
    w = bg_town('day').copy()
    th = wt(17, 'hands')
    yb = 1900 + 30 * math.sin(t * 1.5)
    draw_gravel(w, t, 810, yb, 0.7, 'laugh', float_pose=True)
    xs = [(300, 1350, 'kid', 0), (520, 1500, 'kid', 3), (1100, 1500, 'teacher', None), (1320, 1350, 'mayor', None)]
    for k, (x, y, kind, i) in enumerate(xs):
        q = ease_io(p_(t, th - 0.4 + k * 0.1, 0.8))
        yy = lerp(2900, y + 300, q)
        put(w, folk(kind, i), x, yy + wob(t, k), s=0.6, ang=6 * math.sin(t * 2 + k), shadow=False)
    draw_theo(w, t, 810, lerp(2900, 2550, ease_io(p_(t, th, 0.8))), 0.6, 'laugh', (150, 150))
    c = camlerp(t, [(BOUNDS[16], 810, 1700, 1.15), (BOUNDS[17], 810, 1650, 1.2)])
    return cam(w, *c), {'warm': 0.6}


def S18(t):
    def extra(w):
        put(w, gravel('laugh', False, True), 810, 1150, s=0.5, shadow=False)
    return side_closeup(t, ls(18), 'laugh', extra=extra)


def S19(t):
    w = bg_sea().copy()
    td, ts = wt(19, 'dropped'), wt(19, 'Splash')
    fall = ease_in(p_(t, td, max(0.5, ts - td)))
    if t < ts:
        put(w, anchor(), 810, lerp(1150, 1900, fall), s=0.8, shadow=False, anchor='c')
    draw_gravel(w, t, 810, 900, 0.4, 'laugh', float_pose=True)
    spray(w, 790, 1800, -1, p_(t, ts, 0.9), size=1.4, seed=2, spread=1.2, dist=600)
    spray(w, 830, 1800, 1, p_(t, ts, 0.9), size=1.4, seed=3, spread=1.2, dist=600)
    poof(w, 810, 1800, p_(t, ts, 0.8), size=1.3, col=(200, 235, 255), seed=19)
    c = camlerp(t, [(BOUNDS[18], 810, 1300, 1.3), (BOUNDS[19], 810, 1500, 1.25)])
    return cam(w, *c, shake=0.2 if ts <= t < ts + 0.4 else 0, t=t), {}


def S20(t):
    w = bg_town('day').copy()
    tc, tu, th = wt(20, 'club'), wt(20, 'Tuesday'), wt(20, 'helmet')
    q = p_(t, tc, 0.4)
    if q > 0:
        put(w, joke_sign(), 700, 2650, s=0.85 * ease_out_back(q))
    draw_gravel(w, t, 1300, 2850, 0.6, 'laugh', lift=120 + 40 * math.sin(t * 3))
    for k, (x, i) in enumerate([(300, 0), (560, 2)]):
        spr = kid(i)
        lf = 780 + 50 * math.sin(t * 2 + k)
        float_put(w, spr, x, 2800, 0.8, lf, t, k)
        hq = p_(t, th + k * 0.12, 0.3)
        if hq > 0:
            put(w, helmet(), x, 2800 - lf - 900 * 0.8 + 90, s=1.0 * ease_out_back(hq), shadow=False, anchor='c')
    sparkles(w, 810, 2100, p_(t, tu, 1.0), spread=300, seed=20)
    c = camlerp(t, [(BOUNDS[19], 810, 2050, 1.1), (BOUNDS[20], 810, 2000, 1.12)])
    return cam(w, *c), {}


def S21(t):
    w = bg_town('day').copy()
    ta = wt(21, 'alone')
    lifts = [500 + 40 * math.sin(t * 2), 700, 600, 450 + 40 * math.sin(t * 2.3)]
    draw_town_folk(w, t, 2650, lifts=lifts)
    draw_gravel(w, t, 810, 2650, 0.55, 'laugh', lift=900, float_pose=True)
    draw_theo(w, t, 620, 2800, 0.6, 'laugh', (150, 150), lift=550)
    draw_bounce(w, t, 1000, 2800, 0.6, 'laugh', lift=650)
    sparkles(w, 810, 1500, p_(t, ta, 1.6), spread=600, seed=21, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[20], 810, 1950, 1.15), (BOUNDS[21], 810, 1850, 1.2)])
    return cam(w, *c), {'warm': p_(t, ta, 1.0)}


def S22(t):
    w = bg_night().copy()
    tn, tl = wt(22, 'night'), wt(22, 'laughing')
    put(w, moon('laugh' if t >= tl else 'calm'), 1050 + (12 * math.sin(t * 30) if t >= tl else 0), 700, s=1.1, shadow=False, anchor='c')
    for k, (kind, i, x, s) in enumerate(TOWN):
        put(w, folk(kind, i), x, 2700, s=s * 0.8)
    draw_theo(w, t, 700, 2820, 0.8, 'shock' if t >= tl else 'happy', (8, 8))
    draw_bounce(w, t, 1000, 2820, 0.7, 'scared' if t >= tl else 'happy')
    c = camlerp(t, [(BOUNDS[21], 810, 2050, 1.2), (tl - 0.1, 850, 1700, 1.2), (tl + 0.4, 1050, 800, 1.6), (BOUNDS[22], 1050, 780, 1.65)])
    fx = {}
    if t >= le(22) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c), 0.6), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'giant'), 'rumble', 0.6)); a((wt(1, 'sky'), 'stinger', 0.5))
    a((wt(2, 'laugh'), 'tickle', 0.4)); a((wt(2, 'float'), 'whoosh', 0.5))
    a((wt(3, 'not'), 'trombone', 0.3))
    for i in (4, 8):
        a((ls(i) - 0.05, 'pop', 0.4))
    a((ls(18) - 0.05, 'pop', 0.55)); a((ls(18), 'sparkle', 0.45))
    a((wt(5, 'falling'), 'wind', 0.5)); a((wt(5, 'town'), 'rumble', 0.6))
    a((wt(6, 'pushed'), 'boom', 0.3)); a((wt(6, 'care'), 'trombone', 0.35))
    for k in range(5):
        a((wt(7, 'balloons') + k * 0.1, 'pop', 0.35))
    a((wt(7, 'gave'), 'trombone', 0.45))
    a((wt(9, 'alone'), 'wind', 0.3))
    a((wt(10, 'laughed'), 'tickle', 0.4)); a((wt(10, 'floated'), 'whoosh', 0.5))
    for k in range(6):
        a((wt(12, 'anchors') + k * 0.08, 'boom', 0.25))
    a((wt(13, 'float'), 'sparkle', 0.5))
    a((wt(14, 'pickle'), 'pop', 0.6)); a((wt(14, 'pickle'), 'sparkle', 0.45))
    a((wt(15, 'snort'), 'tickle', 0.5)); a((wt(15, 'giggle'), 'tickle', 0.6)); a((wt(15, 'biggest'), 'boom', 0.5)); a((wt(15, 'biggest'), 'cheer', 0.4))
    a((wt(16, 'floated'), 'whoosh', 0.6)); a((wt(16, 'lifted'), 'sparkle', 0.5))
    a((wt(17, 'hands'), 'cheer', 0.35))
    a((wt(19, 'dropped'), 'whoosh', 0.5)); a((wt(19, 'Splash'), 'boom', 0.6)); a((wt(19, 'Splash'), 'poof', 0.6))
    a((wt(20, 'club'), 'pop', 0.5)); a((wt(20, 'helmet'), 'pop', 0.5)); a((wt(20, 'helmet') + 0.12, 'pop', 0.5))
    a((wt(21, 'alone'), 'sparkle', 0.5))
    a((wt(22, 'laughing'), 'stinger', 0.6))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
