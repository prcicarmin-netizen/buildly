"""Part two: the cactus nobody was ever nice to."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *


def sepia(img, q=0.65):
    return tint(desat(img, q), (225, 175, 115), 0.2 * q / 0.65)


def rope(w, pts, width=12, col=(196, 150, 96)):
    vine(w, pts, width, col)


def S1(t):
    tm, tw, tf, to, tb, tg = wt(1, 'mean'), wt(1, 'whisper'), wt(1, 'fall'), wt(1, 'off'), wt(1, 'bee'), wt(1, 'gone')
    w = desat(bg_town('dusk'), 0.1).copy()
    hx, hy, hs = 520, 2740, 0.96
    top = hy - (HZT - 46) * hs
    back = ease_io(p_(t, to + 0.2, 0.6))
    draw_prickle(w, t, 1270 + 500 * back, 2740, 0.8, 'smug' if t < tm or t > tw + 0.5 or int(t * 7) % 2 else 'talk', (14, 14), ang=27 * (1 - back))
    if t < tf:
        draw_hazel(w, t, hx, hy, hs, 'nervous' if t < tw else 'sad', (8, 8), fl=(('daisy', 1, 0, 20 * p_(t, tw, tf - tw), t > tw + 0.2),))
    else:
        q = t - tf
        draw_hazel(w, t, hx, hy, hs, 'shock' if t < tb else 'sad', (8, 8), fl=())
        y = min(top - 260 - 200 * q + 1500 * q * q, 2640); land = y >= 2640
        put(w, flower('daisy', True), hx - 260 * min(1, q) if not land else hx - 290, y, s=0.76, ang=20 + 180 * min(1, q) if not land else 86, shadow=False, anchor='c')
        falling(w, t, tf, hx, top - 250, 8, 3, 0, spread=150)
    bx, by = blossom_at(hx, top, 0.8 * hs, t)
    fly = ease_io(p_(t, tb - 0.1, tg - tb + 0.3))   # Dot darts off after the daisy
    if fly < 1:
        draw_dot(w, t, lerp(bx - 40, -300, fly), by - 130 - 260 * math.sin(fly * 2.2), 0.42, 'worried' if t < tf else 'shock', sit=t < tf)
    c = camlerp(t, [(0, 700, 1960, 1.16), (tw, 660, 2000, 1.3), (tf, 600, 2000, 1.36), (tb, 640, 1980, 1.25), (BOUNDS[1], 620, 1980, 1.3)])
    return vig(sepia(cam(w, *c), 0.3), 0.3), {}


def S2(t):
    tm, ty, tb, td, tg, tp = wt(2, 'mirror'), wt(2, 'you'), wt(2, 'But'), wt(2, "don't"), wt(2, 'grows'), wt(2, 'plastic')
    w = bg_home(False).copy()
    hx, hy, hs = 520, 2700, 1.0
    pp = p_(t, tg - 0.05, 0.4)
    face = 'happy' if ty - 0.1 < t < tb - 0.1 and int(t * 6) % 2 else ('talk' if ty - 0.1 < t < tb - 0.1 else ('sad' if t < tg else ('shock' if t < tp + 0.2 else 'nervous')))
    thumbs = (10, 130) if ty < t < tb else (10, 10)
    fl = (('plastic', pp, 0, 0),) if t >= tg - 0.05 else ()
    top = hy - (HZT - 46) * hs
    refl = in_mirror(hazel_refl('sad' if face == 'sad' else ('shock' if face == 'shock' else ('nervous' if face == 'nervous' else 'happy')), round(pp, 1) if t >= tg - 0.05 else 0), 0.6, 350, 660)
    put(w, refl, 1210, 2800, s=1.0)
    draw_hazel(w, t, hx, hy, hs, face, thumbs, fl=fl, fs=0.95)
    if t >= tp - 0.05:
        sparkles(w, hx, top - 350, p_(t, tp - 0.05, 0.8), spread=240, seed=4)
    c = camlerp(t, [(BOUNDS[1], 820, 1980, 1.12), (tb, 800, 1980, 1.15), (tg - 0.1, 640, 1960, 1.35), (tp, 600, 1940, 1.42), (BOUNDS[2], 600, 1940, 1.46)])
    return cam(w, *c), {}


@lru_cache(maxsize=24)
def hazel_refl(face, p):
    c = Image.new('RGBA', (1000, 2000), (0, 0, 0, 0))
    if p > 0:
        plant(c, 0, 'plastic', 500, 2000 - HZT + 60, 0.95, p, sway=0)
    c.alpha_composite(hazel(face), (0, 520))
    return c


@lru_cache(maxsize=1)
def classroom():
    img = bg_class().copy()
    paste(img, chalkboard(), 1010, 900)
    return img


def S3(t):
    tb, ts, tt, tn, tk, ti, tg, tu = wt(3, 'bucket'), wt(3, 'school'), wt(3, 'teacher'), wt(3, 'nice'), wt(3, 'bucket', 1), wt(3, 'it'), wt(3, 'grew'), wt(3, 'tulip')
    w = classroom().copy()
    q = ease_out(p_(t, BOUNDS[2] - 0.1, 0.9))
    x = lerp(-250, 560, q); yb, s = 2700, 1.0
    ff(w, t, 1280, 2620, 0.86, 'teacher', 'shock' if tb < t < tt else ('sing' if tn - 0.05 < t < tk + 0.3 and int(t * 7) % 2 else 'happy'), [('coral', 1, 0, 0)])
    p = p_(t, tg - 0.05, 0.4)
    squash = math.sin(p_(t, tg, 0.4) * math.pi)
    draw_hazel(w, t, x, yb, s, 'nervous' if t < tn else ('happy' if t < tg else 'shock'), (8, 8), fl=(('tulip', p, 0, 0),) if t >= tg - 0.05 else (), bucket=True, run=0.5 if q < 1 else 0, fs=0.85)
    pollen(w, x, yb - HZB * s - 300, p_(t, tg, 0.9), seed=3)
    if tn - 0.2 < t < tg - 0.1:
        speech(w, 960, 1330, 0.85, p_(t, tn - 0.2, 0.25), ss=1.6, tail=-1)
    c = camlerp(t, [(BOUNDS[2], 700, 1960, 1.2), (tt, 820, 1960, 1.12), (tk + 0.2, 800, 1950, 1.15), (tg, 640, 1930, 1.3), (tu + 0.1, 590, 1900, 1.4), (BOUNDS[3], 590, 1900, 1.43)])
    return cam(w, *c), {}


def S4(t):
    tr, th, tz = wt(4, 'rain'), wt(4, 'heard'), wt(4, 'buzz')
    w = desat(bg_town('gray'), 0.35).copy()
    look = t >= tz - 0.15
    draw_hazel(w, t, 620, 2720, 1.05, 'sad' if t < th else ('shock' if look else 'polite'), (8, 8), fl=(), tilt=-7 * ease_io(p_(t, th - 0.1, 0.3)))
    d = ImageDraw.Draw(w)
    for k in range(3):  # small buzz ripples from the right
        q = p_(t, tz - 0.1 + k * 0.16, 0.7)
        if 0 < q < 1:
            r = 120 + 330 * q
            d.arc([1560 - r, 1850 - r, 1560 + r, 1850 + r], 140, 220, fill=(255, 226, 110, int(255 * (1 - q))), width=18)
    c = camlerp(t, [(BOUNDS[3], 720, 2050, 1.2), (th, 660, 2060, 1.4), (tz, 760, 2060, 1.3), (BOUNDS[4], 800, 2060, 1.3)])
    return vig(cam(w, *c), 0.4), {'rain': 0.9}


def S5(t):
    tw, td, tg, ty, ta, th = wt(5, 'was'), wt(5, 'Dot'), wt(5, 'dragging'), wt(5, 'daisy'), wt(5, 'all'), wt(5, 'home')
    w = desat(bg_town('gray'), 0.3).copy()
    q = p_(t, BOUNDS[4], BOUNDS[5] - BOUNDS[4])
    tug = 0.5 + 0.5 * math.sin(t * 9)
    x = lerp(1120, 560, q) - 22 * tug
    y = 1960
    fx = x + 560 + 30 * tug
    # puddles
    for px, py, pw in ((330, 2640, 420), (1180, 2560, 360), (760, 2760, 500)):
        put(w, ellipse(pw, int(pw * 0.2), (150, 176, 206), bevel=16, spec=0.6), px, py, shadow=False, anchor='c')
    ground_shadow(w, x, 2520, 330, 50); ground_shadow(w, fx + 130, 2500, 420, 44)
    put(w, flower('daisy'), fx + 130, 2390 + 10 * tug, s=1.0, ang=-76 + 4 * tug, shadow=False, anchor='c')
    rope(w, [(x + 110, y + 130), (x + 260, y + 260 + 20 * tug), (fx - 120, 2470)], 14)
    draw_dot(w, t, x, y + 20 * tug, 0.95, 'strain' if t < th else 'happy', ang=12 + 6 * tug, hover=0.4)
    for k in range(4):
        pp = (t * 1.6 + k / 4) % 1
        put(w, drop_spr(), x + (-1 if k % 2 else 1) * (170 + 130 * pp), y - 160 - 120 * math.sin(pp * 2.6), s=1.1, alpha=1 - pp, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[4], x, 2010, 1.7), (tg - 0.2, x + 60, 2010, 1.65), (tg + 0.25, x + 260, 2120, 1.12), (BOUNDS[5], x + 250, 2120, 1.16)])
    return vig(cam(w, *c), 0.35), {'rain': 0.9}


def S6(t):
    ts, tb, tn, tf, to, ta = wt(6, 'stuck'), wt(6, 'back'), wt(6, 'bandage'), wt(6, 'fell'), wt(6, 'off'), wt(6, 'again')
    w = desat(bg_town('gray'), 0.2).copy()
    hx, hy, hs = 810, 2740, 1.05
    top = hy - (HZT - 46) * hs
    put_on = ease_io(p_(t, BOUNDS[5], ts - BOUNDS[5] + 0.12))
    face = 'soft' if t < tf else ('shock' if t < to + 0.1 else 'sad')
    if t < tf:
        y = lerp(top - 420, top, put_on)
        wob = (14 * math.sin(t * 18) * p_(t, tn + 0.3, 0.4)) if t > tn + 0.3 else 0
        plant(w, t, 'daisy', hx, y, 0.84, 1, wob, sway=0.4)
        draw_hazel(w, t, hx, hy, hs, face, (8, 8), fl=())
        bq = ease_out_back(p_(t, tn - 0.1, 0.25))
        if t >= tn - 0.1:
            put(w, bandaid(), hx, top + 12, s=1.05 * max(0.05, bq), ang=-12, shadow=False, anchor='c')
            put(w, bandaid(), hx, top + 12, s=1.05 * max(0.05, bq), ang=24, shadow=False, anchor='c')
        dx, dy = lerp(hx - 300, hx + 250, p_(t, ts, tn - ts)), top - 330 * hs + 60 * math.sin(t * 6)
    else:
        q = t - tf
        draw_hazel(w, t, hx, hy, hs, face, (8, 8), fl=())
        y = min(top - 240 - 200 * q + 1500 * q * q, 2640); land = y >= 2640
        put(w, flower('daisy'), hx + 330 * min(1, q) if not land else hx + 360, y, s=0.84, ang=-190 * min(1, q) if not land else -86, shadow=False, anchor='c')
        put(w, bandaid(), hx, top + 12, s=1.0, ang=24, shadow=False, anchor='c')
        dx, dy = hx + 250, top - 270
    draw_dot(w, t, dx, dy, 0.56, 'happy' if tn < t < tf else ('shock' if tf <= t < ta else ('sad' if t >= ta else 'strain')))
    c = camlerp(t, [(BOUNDS[5], 810, 1960, 1.3), (tn, 810, 1960, 1.38), (tf, 830, 1980, 1.3), (BOUNDS[6], 850, 2020, 1.24)])
    return cam(w, *c), {'rain': 0.7}


def S7(t):
    ts, td, te, th, ta, ty = wt(7, 'sat'), wt(7, 'down'), wt(7, 'empty'), wt(7, 'head'), wt(7, 'and'), wt(7, 'stayed')
    k = p_(t, ty - 0.2, 1.2)
    w = desat(bg_town('gray'), 0.25 * (1 - k)).copy()
    hx, hy, hs = 810, 2740, 1.05
    top = hy - (HZT - 20) * hs
    q = ease_io(p_(t, ts - 0.35, td - ts + 0.4))
    put(w, flower('daisy'), hx + 360, 2640, s=0.84, ang=-86, shadow=False, anchor='c')
    draw_hazel(w, t, hx, hy, hs, 'sad' if t < th else 'soft', (8, 8), fl=())
    sc = 0.62
    sx, sy = hx + 250, top - 290
    x, y = lerp(sx, hx, q), lerp(sy, top - 190 * sc + 4, q) - 60 * math.sin(q * math.pi)
    draw_dot(w, t, x, y, sc, 'sad' if t < td else ('soft' if t >= ty - 0.2 else 'happy'), sit=q >= 1)
    hearts(w, hx, top - 250, p_(t, ty, 1.6), n=3, seed=2, size=1.0)
    c = camlerp(t, [(BOUNDS[6], 850, 1990, 1.3), (td, 810, 1980, 1.42), (BOUNDS[7], 810, 1960, 1.6)])
    return cam(w, *c), {'rain': 0.7 * (1 - k), 'warm': 0.9 * k}


def S8(t): return side_closeup(t, ls(8), 'cheer', 'day')


def S9(t):
    tp, tm, tc, tb = wt(9, 'pop'), wt(9, 'My'), wt(9, 'came'), wt(9, 'back')
    w = bg_town('day').copy()
    meadow(w, t, tp + 0.1, d=0.9, n=26, seed=4, s=0.5)
    hx, hy, hs = 810, 2740, 1.0
    top = hy - (HZT - 46) * hs
    p = p_(t, tp - 0.03, 0.42)
    dy = 90 * math.sin(p_(t, tp, 0.45) * math.pi) + (60 * abs(math.sin(t * 7)) if t > tc else 0)
    draw_hazel(w, t, hx, hy, hs, 'soft' if t < tp else ('shock' if t < tm - 0.15 else 'happy'), (8, 8) if t < tm - 0.1 else (150, 150), fl=(('daisy', p, 0, 0),) if t >= tp - 0.03 else (), dy=dy, fs=1.05)
    up = ease_out_back(p)
    if t < tp:
        draw_dot(w, t, hx, top - 150, 0.6, 'happy', sit=True)
    else:
        bx, by = blossom_at(hx, top - dy, 1.05 * hs, t)
        draw_dot(w, t, bx, lerp(top - 150, by - 230, min(1.1, up)), 0.6, 'shock' if t < tm - 0.15 else 'cheer', sit=True)
    pollen(w, hx, top - 350, p_(t, tp, 1.0), seed=5, size=1.4)
    c = camlerp(t, [(BOUNDS[8], 810, 1980, 1.45), (tp, 810, 1980, 1.45), (tp + 0.35, 810, 1900, 1.18), (BOUNDS[9], 810, 1890, 1.22)])
    return cam(w, *c), {'confetti': tp} if t >= tp else {}


@lru_cache(maxsize=1)
def bg_hill():
    img = desat(bg_town('dusk', False), 0.35).copy()
    img = tint(img, (70, 50, 110), 0.22)
    put(img, prickle_house(), 860, 2330, s=0.98)
    return img


def S10(t):
    tm, tu, tl, th, te, td, ts, tg, ta = wt(10, 'marched'), wt(10, 'up'), wt(10, 'Lady'), wt(10, 'house'), wt(10, 'Even'), wt(10, 'doormat'), wt(10, 'said'), wt(10, 'go'), wt(10, 'away')
    w = bg_hill().copy()
    put(w, doormat(), 860, 2490, s=0.86, shadow=False, anchor='c', sy=1 + 0.10 * math.sin(p_(t, tg, 0.3) * math.pi))
    u = ease_io(p_(t, BOUNDS[9], th - BOUNDS[9]))
    run = 1 if t < th - 0.1 else 0
    back = ease_out(p_(t, te - 0.1, 0.4))
    hx = lerp(150, 560, u) - 350 * back; hy = lerp(2830, 2720, u)
    dk = draw_hazel(w, t, hx, hy, 0.86, 'determined' if t < td else 'nervous', (30 + 25 * math.sin(t * 10) * run, 30 - 25 * math.sin(t * 10) * run), run=run, dots='happy' if t < td else 'worried')
    c = camlerp(t, [(BOUNDS[9], 560, 2030, 1.2), (tl, 760, 1830, 1.05), (te - 0.1, 800, 1830, 1.06), (td + 0.1, 800, 2380, 1.7), (BOUNDS[10], 820, 2390, 1.85)])
    return vig(cam(w, *c), 0.4), {}


@lru_cache(maxsize=1)
def lair_soft():
    return lair(True).filter(ImageFilter.GaussianBlur(9))


def lair(shelf=False, flip=False):
    w = bg_lair().copy()
    if shelf:
        put(w, sweater_shelf(), 1170, 1560, s=0.92, shadow=False)
    return w


def S11(t):
    ti, tn, tc, th, tca, tg, ta, ts = wt(11, 'um'), wt(11, 'nice'), wt(11, 'curtains'), wt(11, 'Her'), wt(11, 'cactus'), wt(11, 'grew'), wt(11, 'another'), wt(11, 'spike')
    w = lair()
    sp = 0 if t < tg else 2
    px, pyb, ps = 1180, 2690, 0.84
    hit = t >= tg
    draw_prickle(w, t, px, pyb, ps, 'grump' if t < th else 'smug', (20, 20), mood='grump' if t < th else 'angry', spike=sp)
    cx_, cy_ = cact_top(px, pyb, ps)
    sparkles(w, cx_, cy_ - 40, p_(t, tg, 0.6), spread=200, seed=2, n=5)
    lk = p_(t, tn - 0.3, 0.3)
    draw_hazel(w, t, 440, 2740, 0.96, 'nervous' if t < tg else 'shock', (8, 8 + 110 * 0) if t < tn - 0.2 or t > th else (135, 8), dots='worried' if t < tg else 'shock')
    if tn - 0.2 < t < th:
        speech(w, 800, 1340, 0.8, p_(t, tn - 0.2, 0.25), ss=1.3, spr=plastic_heart())
    c = camlerp(t, [(BOUNDS[10], 620, 1990, 1.2), (tn, 560, 1900, 1.15), (tc, 620, 1820, 1.12), (th, 860, 1850, 1.12), (tg - 0.1, 1120, 1580, 1.6), (BOUNDS[11], 1160, 1560, 1.75)])
    return vig(cam(w, *c, shake=0.15 if tg <= t < tg + 0.2 else 0, t=t), 0.4), {}


@lru_cache(maxsize=1)
def plastic_heart():
    h = heart_spr()
    return gray_spr(h, 0.7, 1.1, (1, 1, 1))


def S12(t):
    tt, ts, tf, ty, tw, tc = wt(12, 'Then'), wt(12, 'shelf'), wt(12, 'full'), wt(12, 'tiny'), wt(12, 'sweaters'), wt(12, 'cactus')
    w = lair(True)
    g = soft_shadow(1000, 1000, alpha=0.16 * p_(t, ts - 0.2, 0.5), blur=120)
    lay = Image.new('RGBA', w.size, (0, 0, 0, 0)); safe_paste(lay, flat(g.split()[3], (255, 236, 170)), 1170, 1140)
    w.alpha_composite(lay)
    # one sweater wiggles on its word
    q = p_(t, tw - 0.05, 0.6)
    look = t >= ts - 0.3
    draw_hazel(w, t, 520, 2760, 0.96, 'polite' if t < ts else ('shock' if t < ty else 'soft'), (8, 8) if t < tw else (8, 120), dots='happy' if t < ts else ('shock' if t < tw else 'cheer'))
    if t >= tc - 0.15:
        q2 = ease_out_back(p_(t, tc - 0.15, 0.35))
        put(w, cactus('worried', 0, True), 1180, 2560 + 300 * (1 - q2), s=0.95, shadow=False)
        put(w, side_table(), 1180, 2820, s=1.0, shadow=False)
    elif True:
        put(w, side_table(), 1180, 2820, s=1.0, shadow=False)
    hearts(w, 1180, 2000, p_(t, tc, 1.4), n=3, seed=4, size=1.0)
    c = camlerp(t, [(BOUNDS[11], 560, 1980, 1.25), (ts - 0.25, 700, 1900, 1.2), (ts + 0.2, 1110, 1330, 1.4), (tw + 0.2, 1130, 1330, 1.5), (tc - 0.1, 980, 2030, 1.12), (BOUNDS[12], 980, 2090, 1.2)])
    return cam(w, *c), {'warm': 0.5 * p_(t, ts, 1.0)}


@lru_cache(maxsize=1)
def side_table():
    c = Image.new('RGBA', (560, 320), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(40, 250, 14, (96, 62, 60), bevel=10), 280 + sd * 190, 180)
    paste(c, rrect(540, 70, 26, (134, 88, 80), bevel=18, spec=0.4), 280, 50)
    return c


@lru_cache(maxsize=1)
def bg_memory():
    """Her old street, warm and faded, with a front step."""
    img = bg_town('day', False).copy()
    put(img, house((230, 210, 255), False, 0), 810, 2560, s=3.3)
    paste(img, rrect(760, 90, 26, (200, 190, 200), bevel=20, spec=0.3), 810, 2560)
    paste(img, rrect(900, 90, 26, (186, 176, 188), bevel=20, spec=0.3), 810, 2640)
    return img


def draw_girl(w, t, mood, hug=False):
    ground_shadow(w, 810, 2790, 330, 56)
    b = bob(t, 1.2, 0.008)
    put(w, little_prickle(mood, hug), 810, 2800, s=0.98, sx=b[0], sy=b[1], shadow=False)


def S13(t):
    tw, ts, ti, ta, to, tn, td = wt(13, 'When'), wt(13, 'she'), wt(13, 'waited'), wt(13, 'all'), wt(13, 'one'), wt(13, 'nice'), wt(13, 'word')
    if t < ti - 0.4:
        w = lair()
        draw_prickle(w, t, 900, 2700, 0.86, 'sad' if t > ts else 'grump', (14, 14), mood='sad')
        draw_hazel(w, t, 330, 2780, 0.84, 'polite', (8, 8), dots='worried')
        c = camlerp(t, [(BOUNDS[12], 760, 1760, 1.15), (ti - 0.4, 880, 1640, 1.45)])
        return vig(cam(w, *c), 0.4), {}
    w = bg_memory().copy()
    # people hurry past behind her and say nothing
    for k, (kd, t0, d, sp) in enumerate((('mom', ti - 0.9, 1, 640), ('dad', ti - 0.1, -1, 600), ('baker', ta - 0.3, 1, 640), ('teacher', ta + 0.4, -1, 600))):
        x = (-260 if d > 0 else 1880) + d * sp * max(0, t - t0)
        folk(w, t, x, 2640, 0.78, kd, 'grump', hop=26 * abs(math.sin(t * 8 + k)))
    draw_girl(w, t, 'soft' if t < to else 'sad')
    c = camlerp(t, [(ti - 0.4, 810, 2180, 1.12), (BOUNDS[13], 810, 2250, 1.3)])
    fl = {'flash': 0.8 * (1 - p_(t, ti - 0.4, 0.35))} if t < ti - 0.02 else {}
    return sepia(cam(w, *c)), fl


def S14(t):
    tn, ts, to, tc, tst, tm = wt(14, 'Nobody'), wt(14, 'said'), wt(14, 'Only'), wt(14, 'cactus'), wt(14, 'stayed'), wt(14, 'me')
    w = bg_memory().copy()
    k = p_(t, BOUNDS[13], tc - BOUNDS[13])
    w = tint(w, (30, 30, 90), 0.28 * k)
    hug = t >= tst - 0.1
    if t < tc - 0.2:
        draw_girl(w, t, 'sad')
    else:
        q = ease_out_back(p_(t, tc - 0.2, 0.4))
        h = ease_io(p_(t, tst - 0.2, 0.4))
        draw_girl(w, t, 'soft' if hug else 'sad', hug)
        x = lerp(1210, 812, h); y = lerp(2790, 2650, h)
        hp = 60 * math.sin(p_(t, tc - 0.2, 0.4) * math.pi)
        put(w, cactus('happy' if t > tc + 0.2 else 'worried'), x, y - hp, s=0.66 * max(0.05, q), shadow=h < 0.1)
        if h > 0.5:  # little hands over the pot
            for sd in (-1, 1):
                put(w, ellipse(74, 74, P_SKIN, bevel=18, spec=0.4), x + sd * 84, y - 40, shadow=False, anchor='c')
    hearts(w, 810, 1900, p_(t, tst + 0.1, 1.4), n=3, seed=3, size=0.9)
    c = camlerp(t, [(BOUNDS[13], 810, 2250, 1.3), (tc, 880, 2280, 1.3), (BOUNDS[14], 810, 2340, 1.5)])
    return sepia(cam(w, *c)), {}


def S15(t):
    tt, th, ts, tk, te, tn = wt(15, 'took'), wt(15, 'hand'), wt(15, 'said'), wt(15, 'kindest'), wt(15, 'ever'), wt(15, 'seen')
    w = lair_soft().copy()
    q = ease_io(p_(t, tt - 0.25, th - tt + 0.3))
    px, pyb, ps = 1080, 2720, 0.84
    hs = 0.96; hy = 2760
    hx = lerp(330, 560, q)
    draw_prickle(w, t, px, pyb, ps, 'sad' if t < tk else 'soft', (14 + 6 * q, 14), mood='sad')
    draw_hazel(w, t, hx, hy, hs, ('talk' if int(t * 6) % 2 else 'happy') if t >= tk - 0.5 and t < tn + 0.4 else 'soft', (8, 8 + 72 * q), dots='happy')
    if q > 0.9:  # clasped hands
        ax, ay = px - (P_SH[0] + math.sin(math.radians(20)) * 345) * ps, pyb - (PH_ - P_SH[1]) * ps + math.cos(math.radians(20)) * 345 * ps
        put(w, ellipse(96, 96, P_GLOVE, bevel=24, spec=0.6), ax, ay, s=0.95, shadow=False, anchor='c')
        put(w, ellipse(84, 84, H_SKIN, bevel=20, spec=0.5), ax - 20, ay + 18, s=0.95, shadow=False, anchor='c')
        hearts(w, ax, ay - 100, p_(t, tk - 0.1, 1.8), n=4, seed=5, size=1.0)
    c = camlerp(t, [(BOUNDS[14], 760, 1860, 1.12), (th + 0.1, 800, 1900, 1.2), (tk, 820, 1880, 1.15), (BOUNDS[15], 840, 1840, 1.2)])
    return cam(w, *c), {'warm': 0.5 + 0.4 * p_(t, tk, 1.0)}


def S16(t):
    tn, ta, tp, tc, tb = wt(16, 'Nothing'), wt(16, 'And'), wt(16, 'pop'), wt(16, 'cactus'), wt(16, 'bloomed')
    w = lair_soft().copy()
    px, pyb, ps = 1000, 2720, 0.84
    g = ease_out_back(p_(t, tp - 0.03, 0.35)) * 0.5 + 0.5 * ease_out_back(p_(t, tb - 0.1, 0.5)) if t >= tp - 0.03 else 0
    cx_, cy_ = cact_top(px, pyb, ps)
    if g > 0:
        gl = soft_shadow(900, 900, alpha=0.6 * min(1, g), blur=130)
        safe_paste(w, flat(gl.split()[3], (255, 200, 230)), cx_, cy_ - 60)
    face = 'sad' if t < ta else ('grump' if False else ('soft' if t < tp else ('shock' if t < tb else 'laugh')))
    shk = (3 * math.sin(t * 40) if tp - 0.35 < t < tp else 0)
    draw_prickle(w, t, px + shk, pyb, ps, face, (14, 14) if t < tp else ((70, 70) if t < tb else (120, 120)), mood='worried' if t < tp else ('shock' if t < tb - 0.1 else 'cheer'), bloom=max(0, g))
    draw_hazel(w, t, 350, 2780, 0.86, 'nervous' if t < tp else 'happy', (8, 8) if t < tb else (150, 150), dots='worried' if t < tp else 'cheer')
    pollen(w, cx_, cy_ - 80, p_(t, tp, 0.9), seed=7, size=1.1); pollen(w, cx_, cy_ - 80, p_(t, tb, 1.1), seed=9, size=1.5)
    c = camlerp(t, [(BOUNDS[15], 720, 1850, 1.1), (ta, 800, 1780, 1.2), (tp - 0.1, 980, 1560, 1.5), (tc, 980, 1560, 1.5), (tb + 0.1, 960, 1560, 1.28), (BOUNDS[16], 940, 1580, 1.25)])
    return cam(w, *c, shake=0.12 if tp <= t < tp + 0.2 else 0, t=t), {'warm': 0.5 + 0.5 * min(1, g)}


def S17(t): return side_closeup(t, ls(17), 'cheer', 'day')


def S18(t):
    tl, tg, tm = wt(18, 'laughed'), wt(18, 'grabbed'), wt(18, 'megaphone')
    w = bg_town('day').copy()
    meadow(w, t, -9, n=12, seed=9, s=0.5)
    hop = 50 * abs(math.sin(t * 8)) if tl - 0.1 < t < tg - 0.3 else 0
    r = ease_out(p_(t, tg - 0.45, 0.45))
    draw_prickle(w, t, 1180, 2620, 0.82, 'laugh', (80 if t > tg - 0.2 else (120 if t > tl - 0.1 else 20), 120 if tl - 0.1 < t < tg else 20), mood='cheer', bloom=1.0, hop=hop, sweater=True)
    if t > tg - 0.5:
        draw_mega(w, t, lerp(-700, 650, r), 2690, 0.78, shake=1 if t < tg else 0)
        hearts(w, 400, 2200, p_(t, tm, 1.2), n=3, seed=2, size=1.0)
    c = camlerp(t, [(BOUNDS[17], 1120, 1760, 1.4), (tg - 0.5, 1100, 1760, 1.35), (tg + 0.1, 840, 1880, 1.1), (BOUNDS[18], 830, 1880, 1.12)])
    return cam(w, *c), {}


def kind_waves(w, x, y, t, t0, t1):
    rnd = random.Random(int(t0 * 10)); n = int((t1 - t0) / 0.09)
    for k in range(n):
        q = (t - t0 - k * 0.09) / 1.0
        if 0 < q < 1:
            a = rnd.uniform(-0.45, 0.45)
            put(w, heart_spr(), x - math.cos(a) * 900 * q, y + math.sin(a) * 900 * q - 60 * q, s=0.5 + 0.8 * q, alpha=1 - q ** 3, shadow=False, anchor='c')


def S19(t):
    ty, tt, th, t2, ts, tg, tsh = wt(19, 'Your'), wt(19, 'tastes'), wt(19, 'hug'), wt(19, 'Your', 1), wt(19, 'speeches'), wt(19, 'getting'), wt(19, 'shorter')
    w = bg_town('day').copy()
    meadow(w, t, -9, n=16, seed=9, s=0.5)
    second = t >= t2 - 0.15
    on = ty - 0.05 < t < th + 0.35 or t2 - 0.05 < t < tsh + 0.4
    draw_prickle(w, t, 1310, 2580, 0.74, 'laugh' if not on or int(t * 8) % 2 else 'yell', (82, 14), mood='cheer', bloom=1.0, sweater=True)
    bx, by = draw_mega(w, t, 1080, 2660, 0.62, shake=0.6 if on else 0)
    kind_waves(w, bx, by, t, ty, th + 0.2); kind_waves(w, bx, by, t, t2, tsh)
    if not second:
        gx, gyb, gs = 370, 2720, 0.86
        L = 120 + 360 * ease_out_back(p_(t, th - 0.1, 0.5))
        if t >= th - 0.1:
            stalk(w, t, gx, gyb - (TOPS['grandma'] - 40) * gs, L, 0, 1.0 * ease_out_back(p_(t, th - 0.1, 0.4)), side=1)
        folk(w, t, gx, gyb, gs, 'grandma', 'happy' if t < th - 0.1 else 'laugh', hop=50 * abs(math.sin((t - th) * 7)) * 0)
        pollen(w, gx, 1250, p_(t, th, 0.9), seed=2, size=1.2)
        c = camlerp(t, [(BOUNDS[18], 900, 1850, 1.08), (th - 0.2, 760, 1850, 1.1), (th + 0.2, 560, 1840, 1.2), (t2 - 0.15, 560, 1840, 1.22)])
    else:
        gx, gyb, gs = 370, 2720, 0.86
        top = gyb - (TOPS['mayorb'] - 30) * gs
        g = p_(t, tsh - 0.05, 0.45)
        if g > 0:
            put(w, jungle(), gx, top + 46, s=0.9 * max(0.1, ease_out_back(g)), ang=2 * math.sin(t * 2), shadow=False)
        folk(w, t, gx, gyb, gs, 'mayorb', 'happy' if t < tg - 0.1 else ('shock' if t < tsh else 'laugh'))
        pollen(w, gx, 1380, p_(t, tsh, 0.9), seed=6, size=1.4)
        c = camlerp(t, [(t2 - 0.15, 860, 1850, 1.1), (tg, 760, 1850, 1.12), (tsh + 0.2, 600, 1830, 1.16), (BOUNDS[19], 600, 1830, 1.18)])
    return cam(w, *c), {}


def S20(t):
    te, tm, tc, tw, tf = wt(20, 'Even'), wt(20, 'monkey'), wt(20, 'came'), wt(20, 'whole'), wt(20, 'family')
    w = bg_town('day').copy()
    meadow(w, t, -9, n=24, seed=9, s=0.5)
    mx, myb, ms = 810, 2760, 0.9
    top = myb - (TOPS['mayorb'] - 30) * ms
    js = 1.12 + 0.12 * ease_out_back(p_(t, tf - 0.1, 0.4))
    sw = 2 * math.sin(t * 2.2)
    put(w, jungle(), mx, top + 46, s=js, ang=sw, shadow=False)
    q = p_(t, tc - 0.45, 0.5)   # first monkey jumps in from the left
    if t >= tm - 0.5:
        x = lerp(-200, mx + 10, q) if q > 0 else lerp(-300, -200, p_(t, tm - 0.5, 0.3))
        y = lerp(2700, top - 340, ease_out(q)) - 500 * math.sin(q * math.pi) * (1 if q < 1 else 0)
        if t < tc - 0.45:
            x = lerp(-250, 190, ease_out(p_(t, tm - 0.4, 0.4))); y = 2740 - 60 * abs(math.sin(t * 9))
            x0 = x
        else:
            x = lerp(190, mx + 10, q)
        put(w, monkey('cheer', q < 1, arms='down' if q < 1 else 'up'), x, y - (20 * abs(math.sin(t * 7)) if q >= 1 else 0), s=0.78, ang=6 * math.sin(t * 6), shadow=q <= 0)
    fam = ((-350, -190, 0.72, 'happy', -1), (370, -200, 0.74, 'cheer', 1), (-215, -470, 0.5, 'cheer', -1), (245, -490, 0.52, 'happy', 1), (-500, 10, 0.5, 'cheer', -1), (510, 0, 0.5, 'cheer', 1))
    for k, (dx, dy, s_, md, sd) in enumerate(fam):
        qq = p_(t, tw - 0.1 + k * 0.11, 0.35)
        if qq > 0:
            put(w, monkey(md, arms='up' if k % 2 else 'out'), mx + dx, top + dy + 300 * (1 - ease_out_back(qq)) * 0.5 - 26 * abs(math.sin(t * 7 + k)), s=s_ * max(0.05, ease_out_back(qq)), ang=8 * math.sin(t * 5 + k), shadow=False)
    put(w, jungle().crop((150, 400, 850, 760)), mx, top + 46, s=js, ang=sw, shadow=False)
    folk(w, t, mx, myb, ms, 'mayorb', 'happy' if t < tw else 'laugh', hop=0)
    c = camlerp(t, [(BOUNDS[19], 760, 1960, 1.12), (tc, 800, 1860, 1.15), (tw, 810, 1840, 1.2), (BOUNDS[20], 810, 1830, 1.12)])
    return cam(w, *c), {'confetti': tf} if t >= tf else {}


def S21(t): return side_closeup(t, ls(21), 'cheer', 'day')


@lru_cache(maxsize=1)
def night():
    return bg_night().copy()


def moon_scene(w, t, x=1030, y=820, s=1.35, bud=0.0):
    g = soft_shadow(900, 900, alpha=0.5, blur=140)
    safe_paste(w, flat(g.split()[3], (255, 244, 190)), x, y)
    if bud > 0:
        root = (x, y - 222 * s)
        L = 470 * ease_io(bud)
        pts = [(root[0] + 26 * math.sin(t * 1.5 + k * 0.5) * k / 8 * bud, root[1] + 30 - L * k / 8) for k in range(9)]
        if L > 24:
            vine(w, pts, 40, (96, 196, 110))
            for sd, q0 in ((-1, 0.35), (1, 0.55)):
                lq = ease_out_back(p_(bud, q0 + 0.1, 0.25))
                if lq > 0.02:
                    p = pts[int(8 * q0)]
                    lf = leaf_spr().rotate(28, expand=True, resample=Image.BICUBIC)
                    put(w, lf if sd > 0 else flipx(lf), p[0] + sd * 84 * lq, p[1] - 20, s=1.0 * lq, shadow=False, anchor='c')
            bq = p_(bud, 0.3, 0.6)
            if bq > 0:
                bx, by = pts[-1]
                gl = soft_shadow(420, 420, alpha=0.7 * bq, blur=70)
                safe_paste(w, flat(gl.split()[3], (200, 240, 255)), bx, by - 40)
                put(w, bud_spr(), bx, by + 30, s=1.1 * (0.3 + 0.7 * bq), ang=5 * math.sin(t * 2), shadow=False)


@lru_cache(maxsize=1)
def bud_spr():
    c = Image.new('RGBA', (260, 320), (0, 0, 0, 0))
    for dx, a, col in ((-40, 14, (120, 170, 255)), (40, -14, (120, 170, 255)), (0, 0, (170, 206, 255))):
        paste(c, ellipse(112, 230, col, angle=a, bevel=30, spec=0.8, amb=0.65), 130 + dx, 150)
    for sd in (-1, 1):
        paste(c, ellipse(100, 130, (96, 196, 110), angle=sd * 30, bevel=20, spec=0.5), 130 + sd * 36, 254)
    return c


def S22(t):
    tn, ti, tt, tm, ty, tl = wt(22, 'night'), wt(22, 'I'), wt(22, 'told'), wt(22, 'moon'), wt(22, 'you'), wt(22, 'lovely')
    w = night().copy()
    moon_scene(w, t)
    put(w, moon_face('happy'), 1030, 820, s=1.35, shadow=False, anchor='c')
    draw_hazel(w, t, 480, 2720, 1.0, 'talk' if ty - 0.1 < t < tl + 0.3 and int(t * 6) % 2 else 'happy', (8, 8) if t < tm - 0.2 else (8, 130), dots='happy', tilt=0)
    if t >= tl - 0.2:
        for k in range(3):
            q = p_(t, tl - 0.2 + 0.18 * k, 1.2)
            if 0 < q < 1:
                put(w, heart_spr(), lerp(700, 980, q), lerp(1750, 950, q), s=1.0, alpha=math.sin(q * math.pi), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[21], 640, 1980, 1.25), (tt, 720, 1900, 1.15), (tm + 0.1, 810, 1830, 1.0), (BOUNDS[22], 810, 1830, 1.0)])
    return vig(cam(w, *c), 0.4), {}


def S23(t):
    ta, ts, tso, tb, tg, tu, tt = wt(23, 'And'), wt(23, 'slowly'), wt(23, 'something'), wt(23, 'began'), wt(23, 'grow'), wt(23, 'up'), wt(23, 'there')
    w = night().copy()
    bud = p_(t, tso - 0.1, tt - tso + 0.6)
    sh = 6 * math.sin(t * 30) if ts < t < tb else 0
    moon_scene(w, t, 810 + sh, 1280, 1.5, bud)
    wide = t < tso + 0.2
    put(w, moon_face('shock' if tso <= t else 'happy'), 810 + sh, 1280, s=1.5, shadow=False, anchor='c')
    draw_hazel(w, t, 560, 2800, 0.8, 'shock' if t >= tg - 0.1 else 'happy', (8, 8), fl=(DAISY,))
    draw_dot(w, t, 1080, 2080, 0.6, 'happy' if t < tb else 'shock')
    sparkles(w, 810, 700, p_(t, tg, 1.4), spread=360, seed=12, n=8, size=1.2)
    c = camlerp(t, [(BOUNDS[22], 810, 1560, 1.02), (ts, 810, 1400, 1.2), (tb, 810, 1290, 1.25), (tg, 810, 1150, 1.1), (tt, 810, 1130, 1.1), (BOUNDS[23], 810, 1130, 1.0)])
    fx = {'black': 1.0} if t >= BOUNDS[23] - 0.1 else {}
    return vig(cam(w, *c), 0.4), fx


@lru_cache(maxsize=2)
def moon_face(m):
    c = Image.new('RGBA', (520, 520), (0, 0, 0, 0))
    paste(c, ellipse(460, 460, (255, 240, 170), bevel=80, spec=0.4, amb=0.85), 260, 260)
    for (x, y, r) in ((180, 130, 60), (350, 350, 40), (170, 380, 30)):
        paste(c, ellipse(r, r, (240, 220, 140), bevel=10), x, y)
    if m == 'happy':
        for x in (190, 330):
            paste(c, ellipse(38, 46, (90, 80, 60), bevel=8, spec=0.8), x, 230)
        paste(c, custom(100, 46, lambda d, s: d.chord([0, -46 * s, 100 * s, 46 * s], 0, 180, fill=255), (140, 100, 70), flat_=True), 260, 320)
        return c
    for x in (190, 330):
        paste(c, ellipse(60, 68, (255, 255, 255), bevel=10, spec=0.3), x, 226)
        paste(c, ellipse(28, 34, (90, 80, 60), bevel=6), x, 212)
    paste(c, ellipse(50, 58, (140, 100, 70), bevel=8), 260, 326)
    return c


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(ls(1), 'wind', 0.4); a(wt(1, 'whisper'), 'stinger', 0.3); a(wt(1, 'fall'), 'whoosh', 0.35); a(wt(1, 'off'), 'trombone', 0.2, 0.1); a(wt(1, 'gone'), 'whoosh', 0.35, -0.2)
    a(wt(2, 'mirror'), 'sparkle', 0.25); a(wt(2, 'grows'), 'pop', 0.6); a(wt(2, 'plastic'), 'tickle', 0.4)
    a(wt(3, 'bucket'), 'boom', 0.25); a(wt(3, 'nice'), 'pop', 0.3, -0.2); a(wt(3, 'grew'), 'pop', 0.7); a(wt(3, 'tulip'), 'sparkle', 0.4)
    a(ls(4), 'wind', 0.45); a(wt(4, 'buzz'), 'tickle', 0.35, -0.05)
    a(wt(5, 'Dot'), 'sparkle', 0.35); a(wt(5, 'dragging'), 'rolling', 0.3); a(wt(5, 'home'), 'tick', 0.2)
    a(wt(6, 'stuck'), 'pop', 0.45, 0.1); a(wt(6, 'bandage'), 'pop', 0.45, -0.05); a(wt(6, 'fell'), 'whoosh', 0.35); a(wt(6, 'off'), 'trombone', 0.35)
    a(wt(7, 'down'), 'pop', 0.35); a(wt(7, 'stayed'), 'sparkle', 0.45)
    for i in (8, 17, 21):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(9, 'pop'), 'pop', 0.8); a(wt(9, 'pop'), 'sparkle', 0.55); a(wt(9, 'back'), 'cheer', 0.3, -0.2)
    for k in range(4):
        a(wt(10, 'marched'), 'tick', 0.35, k * 0.24)
    a(wt(10, 'house'), 'stinger', 0.35); a(wt(10, 'go'), 'pop', 0.45); a(wt(10, 'away'), 'trombone', 0.25, 0.1)
    a(wt(11, 'nice'), 'pop', 0.3, -0.2); a(wt(11, 'curtains'), 'trombone', 0.18); a(wt(11, 'grew'), 'pop', 0.7); a(wt(11, 'grew'), 'stinger', 0.4)
    a(wt(12, 'shelf'), 'whoosh', 0.3, -0.2); a(wt(12, 'sweaters'), 'sparkle', 0.5); a(wt(12, 'cactus'), 'pop', 0.45, -0.1)
    a(wt(13, 'waited'), 'flash', 0.3, -0.4); a(wt(13, 'one'), 'wind', 0.25)
    a(wt(14, 'cactus'), 'pop', 0.4, -0.2); a(wt(14, 'stayed'), 'sparkle', 0.3)
    a(wt(15, 'hand'), 'pop', 0.3); a(wt(15, 'kindest'), 'sparkle', 0.4)
    a(wt(16, 'Nothing'), 'tick', 0.3, 0.3); a(wt(16, 'Nothing'), 'tick', 0.3, 0.75); a(wt(16, 'pop'), 'pop', 0.85); a(wt(16, 'pop'), 'sparkle', 0.5); a(wt(16, 'bloomed'), 'pop', 0.6, -0.1); a(wt(16, 'bloomed'), 'cheer', 0.4)
    a(wt(18, 'laughed'), 'tickle', 0.3); a(wt(18, 'grabbed'), 'rolling', 0.4, -0.45); a(wt(18, 'megaphone'), 'boom', 0.35)
    a(wt(19, 'Your'), 'whoosh', 0.35); a(wt(19, 'hug'), 'pop', 0.65, -0.05); a(wt(19, 'hug'), 'sparkle', 0.45); a(wt(19, 'Your', 1), 'whoosh', 0.35); a(wt(19, 'shorter'), 'pop', 0.65); a(wt(19, 'shorter'), 'trombone', 0.15, 0.3)
    a(wt(20, 'monkey'), 'tickle', 0.4); a(wt(20, 'came'), 'whoosh', 0.4, -0.4)
    for k in range(6):
        a(wt(20, 'whole'), 'pop', 0.4, -0.05 + k * 0.11)
    a(wt(20, 'family'), 'cheer', 0.5)
    a(ls(22), 'wind', 0.2); a(wt(22, 'moon'), 'sparkle', 0.4); a(wt(22, 'lovely'), 'sparkle', 0.3)
    a(wt(23, 'slowly'), 'rumble', 0.4); a(wt(23, 'something'), 'pop', 0.4); a(wt(23, 'grow'), 'sparkle', 0.5); a(wt(23, 'there'), 'stinger', 0.45)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
