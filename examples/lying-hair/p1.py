"""Part one: when you tell a lie, your hair grows."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *


def S1(t):
    w = bg_town('day').copy()
    tl, tg, ta = wt(1, 'lie'), wt(1, 'grows'), wt(1, 'lot')
    big = p_(t, ta, 0.6)
    for x, k, s, yb in [(230, 'mom', 0.55, 2420), (1400, 'baker', 0.55, 2420)]:
        j = 70 * math.sin(p_(t, ta + 0.1, 0.5) * math.pi)
        folk(w, t, x, yb, s, k, 'shock' if t >= tg else 'happy', hop=j)
    L = grow(t, tg, 0.45, 900) + grow(t, ta, 0.8, 2200)
    if t >= ta:
        shoot(w, 810, 1900, t, ta, n=9, reach=1500, col=Z_HAIR, width=150, d=0.7, a0=-190, a1=10)
    draw_zoe(w, t, 810, 2650, 0.95, 'shock' if t >= tg else ('fib' if t >= tl - 0.3 else 'happy'), (150, 150) if t >= ta else (20, 20) if t >= tg else (8, 8), hair=L)
    c = camlerp(t, [(0, 810, 2000, 1.75), (tl, 810, 2030, 1.95), (tg, 810, 2060, 1.6), (tg + 0.4, 810, 2060, 1.45), (ta, 810, 2060, 1.4), (ta + 0.4, 810, 1980, 1.08), (BOUNDS[1], 810, 1980, 1.05)])
    return cam(w, *c, shake=0.2 if ta <= t < ta + 0.5 else 0, t=t), {}


def S2(t):
    w = bg_town('day').copy()
    tz, tp, th = wt(2, 'Zoe'), wt(2, 'Pinch'), wt(2, 'hairdresser')
    wave = 140 + 22 * math.sin(t * 10) if tz - 0.1 <= t < tp else 10
    cutq = p_(t, th + 0.1, 0.35)
    draw_zoe(w, t, 560, 2700, 0.95, 'happy', (10, wave), hair=700 * (1 - ease_out(cutq)))
    q = p_(t, tp - 0.1, 0.4)
    if q > 0:
        hop = 70 * abs(math.sin(t * 6)) if t < th else 0
        draw_pinch(w, t, 1160, 2640, 1.0 * ease_out_back(q), 'cheer' if t >= th else 'happy', hop=hop, up=t >= th, snip=(3 if int(t * 9) % 2 else 0) if t >= th else None)
    if t >= th:
        rnd = random.Random(5)
        for k in range(18):
            tt = t - th - 0.1
            if 0 < tt < 1.6:
                x = 820 + rnd.uniform(-260, 260); y = 2350 - rnd.uniform(200, 900) * tt + 1100 * tt * tt
                hair_flow(w, [(x - 40, y), (x, y - 18), (x + 40, y + 12)], 22, Z_HAIR, seed=k)
    sparkles(w, 1160, 2200, p_(t, tp, 1.0), spread=260, seed=3)
    c = camlerp(t, [(BOUNDS[1], 620, 2050, 1.5), (tp - 0.25, 620, 2050, 1.5), (tp + 0.3, 880, 2080, 1.3), (BOUNDS[2], 880, 2080, 1.36)])
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'cheer', 'day')


def S4(t):
    w = bg_class().copy()
    tw, te, tm, tf = wt(4, 'whale'), wt(4, 'homework'), wt(4, 'My', 2), wt(4, 'filled')
    q = ease_out_back(p_(t, tf - 0.15, 0.7)) if t > tf - 0.15 else 0
    folk(w, t, 1180, 2480 - 420 * q, 0.75, 'teacher', 'shock' if t >= tf else ('grump' if t >= te else 'happy'))
    if q > 0:
        rise(w, 810, 2930, 1900, 1250, (120, 70, 190), q, 1)
        for i, (x, k, y) in enumerate([(150, 0, 2260), (560, 2, 2030), (860, 3, 2010), (1470, 1, 2250)]):
            put(w, skid(k), x, y + 420 * (1 - q) + 20 * math.sin(t * 5 + i), s=0.6, ang=(i - 1.5) * 8, shadow=False)
        rise(w, 1150, 2960, 1500, 760, Z_HAIR, q, 2)
    L = grow(t, tm, 0.4, 500) + grow(t, tf - 0.1, 0.5, 1800)
    draw_zoe(w, t, 430, 2780, 0.85, 'shock' if t >= tf else 'fib', (140, 140) if t >= tf else (12, 12), hair=L)
    if q > 0:
        rise(w, 300, 3010, 1300, 560, (126, 74, 198), q, 3)
    if t < tm:
        think(w, 620, 1240, 0.92, p_(t, tw - 0.1, 0.35), whale(), 0.62, tail=-1)
    c = camlerp(t, [(BOUNDS[3], 700, 1950, 1.25), (tw, 760, 1500, 1.1), (tm, 760, 1500, 1.1), (tf, 700, 2050, 1.15), (tf + 0.5, 810, 1900, 1.04), (BOUNDS[4], 810, 1900, 1.04)])
    return cam(w, *c, shake=0.15 if tf <= t < tf + 0.5 else 0, t=t), {}


def S5(t):
    w = bg_home().copy()
    tc, ty, tm, to, tw = wt(5, 'spinach'), wt(5, 'yummy'), wt(5, 'My'), wt(5, 'out'), wt(5, 'window')
    if t >= tm:  # hair flies to the window and out of it
        p0 = [(430, 1990), (560, 1760), (820, 1500), (1060, 1260), (1250, 1010), (1330, 880)]
        hair_flow(w, p0, 190, Z_HAIR, L=1600 * ease_out(p_(t, tm + 0.1, tw - tm)), t=t, taper=0.25, root=1)
        hair_flow(w, [(330, 2000), (420, 1640), (740, 1330), (1040, 1120), (1200, 940), (1240, 860)], 160, (126, 74, 198), L=1700 * ease_out(p_(t, tm + 0.2, tw - tm)), t=t, seed=5, taper=0.25, root=1)
        paste(w, rrect(470, 60, 20, (250, 250, 250), bevel=14), 1250, 1262)
    folk(w, t, 1080, 2560, 0.66, 'grandma', 'shock' if t >= to else 'happy')
    put(w, table_spr(1000), 1120, 2830, s=1.0)
    put(w, spinach_cake(), 1110, 2340, s=0.85 + 0.1 * math.sin(p_(t, tc, 0.5) * math.pi), shadow=False)
    if tc <= t < tm:  # stink lines
        for k in range(3):
            x = 1000 + k * 110
            pts = [(x + 24 * math.sin(u * 5 + t * 5 + k), 1990 - 190 * u) for u in (0, .25, .5, .75, 1)]
            hair_flow(w, pts, 20, (150, 200, 90), seed=k)
    face = 'nervous' if tc <= t < ty - 0.15 else 'fib' if ty - 0.15 <= t < to else 'shock' if t >= to else 'happy'
    draw_zoe(w, t, 400, 2780, 0.85, face, (12, 130) if ty - 0.1 <= t < tm else (8, 8))
    c = camlerp(t, [(BOUNDS[4], 900, 2050, 1.25), (tc, 1000, 2080, 1.4), (ty - 0.3, 560, 2080, 1.6), (tm, 560, 2080, 1.6), (tw - 0.1, 810, 1750, 1.06), (BOUNDS[5], 860, 1700, 1.08)])
    return cam(w, *c, lift=0.08), {}


def S6(t):
    w = bg_town('day').copy()
    tn, td, th = wt(6, 'not'), wt(6, 'drove'), wt(6, 'haystack')
    x = 640 + 110 * (t - BOUNDS[5])
    yb = 2640 + 10 * math.sin(t * 22)
    q = ease_out_back(p_(t, td - 0.1, 0.6)) if t > td - 0.1 else 0
    if q < 0.8:
        folk(w, t, x + 110, yb + 60, 0.72, 'dad', 'sing' if tn - 0.3 < t < tn + 0.8 else 'happy', hair=grow(t, tn + 0.4, 1.0, 500), spread=0.4)
        draw_zoe(w, t, x - 230, yb + 80, 0.66, 'nervous' if t < td else 'shock')
        qmark(w, x - 230, 1700, 0.5, p_(t, tn + 0.5, 0.4))
    put(w, convertible(), x, yb + 70, s=1.05)
    if q > 0:
        spr = hair_pile(1250, 950, (224, 168, 80), 4)
        put(w, spr, x, yb - 40, sx=0.6 + 0.4 * q, sy=q, shadow=False)
        if t >= th - 0.35:
            put(w, goose(t >= th + 0.1 and int(t * 6) % 2 == 0), x + 20, yb - 40 - 880, s=0.55 * ease_out_back(p_(t, th - 0.35, 0.35)), shadow=False)
        for dx in (-150, 190):  # two pairs of eyes blink out of the hay
            for s2 in (-1, 1):
                if int(t * 1.7) % 4:
                    put(w, ellipse(74, 82, (255, 255, 255), bevel=12), x + dx + s2 * 44, yb - 470, shadow=False, anchor='c')
                    put(w, ellipse(38, 44, (28, 22, 30), bevel=8, spec=1.0), x + dx + s2 * 44 + 8, yb - 468, shadow=False, anchor='c')
    for k in range(4):
        pp = ((t * 1.6 + k / 4) % 1)
        put(w, puff_spr((235, 225, 205)), x - 560 - 160 * pp, yb - 20 - 60 * pp, s=0.25 + 0.5 * pp, alpha=0.7 * (1 - pp), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[5], x + 40, 2050, 1.45), (td, x + 40, 2050, 1.4), (th, x, 2000, 1.18), (BOUNDS[6], x, 2000, 1.2)])
    return cam(w, *c), {}


def braid_path(t, x0=1800, y=2230, amp=70):
    return [(x0 - k * 260, y + amp * math.sin(k * 1.25 + t * 5) - k * 6) for k in range(9)]


def S7(t):
    w = bg_town('day').copy()
    tg, tb, tc = wt(7, 'giant'), wt(7, 'braid'), wt(7, 'crawling')
    folk(w, t, 1330, 2130, 0.5, 'mom', 'shock' if t >= tb else 'happy', hop=50 * abs(math.sin(t * 9)) if t >= tc else 0)
    draw_zoe(w, t, 360, 2230, 0.66, 'shock' if t >= tb else 'happy', (30, 30) if t >= tb else (8, 8))
    draw_pinch(w, t, 820, 2190, 0.5, 'shock' if t >= tb else 'happy', hop=90 * math.sin(p_(t, tb, 0.4) * math.pi), up=t >= tb)
    L = 500 * p_(t, tg, 0.8) + 560 * max(0, t - tb)
    braid(w, braid_path(t), 230, GOLD, L=L, t=t)
    c = camlerp(t, [(BOUNDS[6], 700, 1850, 1.3), (tg, 760, 1850, 1.3), (tb + 0.3, 900, 1880, 1.2), (BOUNDS[7], 800, 1880, 1.1)])
    return cam(w, *c), {}


def S8(t):
    w = bg_town('dusk').copy()
    td, th, tt = wt(8, 'Duke'), wt(8, 'he'), wt(8, 'tallest')
    braid(w, [(1250, 1500), (1420, 1900), (1500, 2330), (1180, 2560), (700, 2650), (200, 2610), (-300, 2660)], 210, GOLD, t=t, ribbon=False)
    draw_duke(w, t, 810, 2740, 0.98, 'grin' if t >= td + 0.3 else 'smug', (20, 130 if td <= t else 20), tiers=9)
    sparkles(w, 830, 420, p_(t, tt + 0.1, 1.1), spread=260, seed=5)
    c = camlerp(t, [(BOUNDS[7], 600, 2500, 1.75), (td - 0.3, 700, 2350, 1.7), (td + 0.15, 810, 2000, 1.6), (th + 0.1, 810, 1950, 1.5), (tt + 0.3, 810, 1000, 1.25), (tt + 0.9, 810, 1440, 1.0), (BOUNDS[8], 810, 1440, 1.0)])
    return vig(cam(w, *c), 0.35), {}


def S9(t):
    w = bg_town('dusk').copy()
    tm, ts, tf = wt(9, 'moon'), wt(9, 'He', 1) if False else wt(9, 'taught'), wt(9, 'fish')
    g = 1 + 0.16 * ease_out_back(p_(t, tm + 0.15, 0.4)) + 0.2 * (ease_out_back(p_(t, tf + 0.3, 0.4)))
    folk(w, t, 1280, 2740, 0.6, 'mom', 'sing' if t >= tm else 'happy'); folk(w, t, 1500, 2640, 0.55, 'mayor', 'happy')
    draw_duke(w, t, 500, 2760, 0.82, 'laugh' if tm + 0.2 < t < ts or t > tf + 0.2 else 'grin', (20, 135), tiers=7, grow=g)
    if t < ts - 0.15:
        think(w, 1170, 1270, 0.9, p_(t, tm - 0.1, 0.3), moon_spr(int(t * 2) % 2 == 1), 0.85, tail=-1)
    else:
        think(w, 1170, 1270, 0.9, p_(t, tf - 0.35, 0.3), fishbowl(False), 0.5, tail=-1)
    c = camlerp(t, [(BOUNDS[8], 860, 1850, 1.08), (tf, 860, 1800, 1.06), (BOUNDS[9], 810, 1650, 1.0)])
    return vig(cam(w, *c), 0.25), {}


CROWD = [(250, 'mom', 0.62, 2600), (1380, 'mayor', 0.62, 2600), (560, 'baker', 0.66, 2740), (1080, 'grandma', 0.66, 2740), (820, 1, 0.8, 2790)]


def S10(t):
    w = bg_town('dusk').copy()
    te, ts, tf = wt(10, 'everybody'), wt(10, 'started'), wt(10, 'fibbing')
    for i, (x, k, s, yb) in enumerate(CROWD):
        t0 = ts + i * 0.16
        folk(w, t, x, yb, s, k, 'sing' if t >= t0 and int(t * 7 + i) % 2 else 'happy', hair=grow(t, t0, 0.9, 900 + 200 * (i % 2)), spread=0.7)
    for i, (x, y) in enumerate([(300, 1500), (1300, 1480), (810, 1300)]):
        big_word(w, ('blah', 'blah blah', 'blah')[i], x if i != 1 else 1200, y, p_(t, ts + i * 0.35, 1.5), 120, ((255, 255, 255), (255, 230, 120), (190, 240, 255))[i], rot=(8, -7, 4)[i])
    c = camlerp(t, [(BOUNDS[9], 810, 2100, 1.3), (tf, 810, 1980, 1.1), (BOUNDS[10], 810, 1980, 1.07)])
    return cam(w, *c), {}


def S11(t):
    ts, tb, tg, tp = wt(11, 'soup'), wt(11, 'Hair', 1) if False else wt(11, 'bus') - 0.55, wt(11, 'Even'), wt(11, 'ponytail')
    if t < tb:
        w = bg_kitchen().copy()
        folk(w, t, 560, 2560, 0.85, 'cook', 'shock' if t >= ts else 'happy')
        put(w, table_spr(1500), 900, 2860, s=1.0)
        put(w, soup_pot(), 1000, 2360, s=1.4, shadow=False)
        for k in range(5):
            x = 800 + k * 100
            top = 1800 - 60 * (k % 2)
            hair_flow(w, [(x, 1960), (x + 30 * math.sin(t * 3 + k), top), (x + (k - 2) * 60, top + 40), (x + (k - 2) * 110, 2080), (x + (k - 2) * 135, 2420)], 78, [(214, 156, 74), GOLD, (110, 72, 58), Z_HAIR, (176, 176, 190)][k], L=1400 * ease_out(p_(t, ts - 0.25, 0.6)), t=t, seed=k)
        put(w, soup_pot(True), 1000, 2420, s=1.4, shadow=False)
        return cam(w, 860, 1960, 1.3 + 0.08 * p_(t, ts, 0.5), lift=0.08), {}
    if t < tg - 0.1:
        w = bg_town('day').copy()
        x = 500 + 260 * (t - tb)
        yb = 2560 + 8 * math.sin(t * 24)
        for k in range(5):
            wx = x + (-400 + k * 190) * 1.15
            c_ = [(214, 156, 74), (48, 42, 46), (180, 80, 40), Z_HAIR, (232, 184, 66)][k]
            if k == 4: pass
        put(w, bus(), x, yb, s=1.25)
        for k in range(5):
            wx = x + (-400 + k * 190) * 1.25
            wy = yb - 420 * 1.25
            c_ = [(214, 156, 74), (110, 72, 58), (180, 80, 40), Z_HAIR, (232, 184, 66)][k]
            hair_flow(w, [(wx + 30, wy), (wx - 60, wy - 90), (wx - 330, wy - 150 - 40 * k + 40 * math.sin(t * 9 + k)), (wx - 720, wy - 60 - 50 * k + 60 * math.sin(t * 8 + k)), (wx - 1000, wy + 60 - 40 * k)], 120, c_, L=1000 * ease_out(p_(t, tb, 0.5)), t=t * 3, seed=k)
        return cam(w, 810, 1950, 1.15), {}
    w = blur_of('home').copy()
    q = ease_out_back(p_(t, tg - 0.1, 0.4))
    b = fishbowl(t >= tp - 0.05)
    put(w, table_spr(1500), 810, 2900, s=1.2, shadow=False)
    put(w, b, 810 + 10 * math.sin(t * 3), 2420, s=1.45 * max(0.3, q), shadow=False)
    sparkles(w, 900, 1600, p_(t, tp, 1.0), spread=320, seed=9)
    z = 1.2 + 0.3 * ease_out(p_(t, tp - 0.1, 0.35))
    return cam(w, 830, 1830, z), {}


def S12(t):
    img, fx = side_closeup(t, ls(12), 'worried', 'day', confetti=False, gray=0.25)
    return img, fx


def S13(t):
    w = bg_town('dusk').copy()
    tt, tu, td, tl = wt(13, 'tangled'), wt(13, 'up'), wt(13, 'Duke'), wt(13, 'laughed')
    px, pb = 500, 2560
    cols = (GOLD, (214, 156, 74), (232, 184, 66))
    q = ease_out(p_(t, tt - 0.5, 0.9))
    draw_duke(w, t, 1200, 2780, 0.8, 'laugh' if t >= tl - 0.2 else 'smug', (30, 30), tiers=7, hop=26 * abs(math.sin(t * 15)) if t >= tl - 0.2 else 0)
    hair_flow(w, [(1200, 2300), (900, 2260), (640, 2200), (330, 2230), (220, 2330), (300, 2470)], 120, cols[1], L=1600 * q, t=t, seed=1)
    draw_pinch(w, t, px, pb, 0.95, 'scared' if t >= tt - 0.2 else 'worried', up=True, snip=2, ang=(8 * math.sin(t * 9)) * q)
    hair_flow(w, [(1250, 2600), (960, 2590), (720, 2500), (500, 2520), (290, 2480), (215, 2360), (260, 2240), (350, 2260)], 110, cols[0], L=2000 * q, t=t, seed=2)
    hair_flow(w, [(1250, 2660), (900, 2660), (600, 2590), (350, 2600), (240, 2540)], 100, cols[2], L=1700 * q, t=t, seed=4)
    hair_flow(w, [(1200, 2420), (960, 2330), (800, 2180), (720, 2160), (700, 2240), (780, 2280), (880, 2190), (860, 2110)], 70, cols[1], L=1500 * q, t=t, seed=6)
    draw_duke(w, t, 1200, 2780, 0.8, 'laugh' if t >= tl - 0.2 else 'smug', (30, 30), tiers=7, hop=26 * abs(math.sin(t * 15)) if t >= tl - 0.2 else 0)
    c = camlerp(t, [(BOUNDS[12], 520, 2200, 1.65), (tu + 0.25, 520, 2200, 1.7), (td + 0.1, 1040, 1950, 1.35), (BOUNDS[13], 1000, 1900, 1.2)])
    return vig(cam(w, *c), 0.25), {}


def fountain_stage(w, t, hairL=700, faces='happy', zoe_kw=None, crowd=True, climb=1.0):
    fx, fb = 810, 2560
    if crowd:
        for x, k, s, yb in [(190, 'mom', 0.55, 2380), (1430, 'mayor', 0.55, 2380)]:
            folk(w, t, x, yb, s, k, faces, hair=hairL, spread=0.5)
    put(w, fountain(), fx, fb, s=0.95)
    for k in (-1, 1):
        for j in range(3):
            hh = 250 + 24 * math.sin(t * 9 + j + k)
            put(w, water_jet(260), fx + k * (330 + j * 60), fb - 190, sy=hh / 260 * (1 - 0.15 * j), shadow=False)
    top = fb - (900 - 250) * 0.95
    return fx, top


def S14(t):
    w = bg_town('dusk').copy()
    tc, tf, tt = wt(14, 'climbed'), wt(14, 'fountain'), wt(14, 'truth')
    q = ease_io(p_(t, tc, 0.75))
    fx, top = fountain_stage(w, t, 700, 'sing' if int(t * 7) % 2 and t < tt else 'happy')
    x = lerp(300, fx, q); yb = lerp(2800, top, q) - 420 * math.sin(q * math.pi)
    s = 0.8
    if q >= 1:
        ps = [[(x + sd * 96, yb - 700 * s), (x + sd * 190, yb - 560 * s), (x + sd * 260, yb - 200 * s), (x + sd * 330, yb + 160), (x + sd * 420, yb + 500), (x + sd * 700, yb + 820)] for sd in (-1, 1)]
        draw_zoe(w, t, x, yb, s, 'determined' if t < tt else 'proud', (8, 8) if t < tt - 0.2 else (20, 155), hair=1150, paths=ps)
    else:
        draw_zoe(w, t, x, yb, s, 'determined', (60, 60), hair=700, shadow=q < 0.05)
    sparkles(w, fx, top - 700, p_(t, tt, 1.1), spread=420, seed=6)
    c = camlerp(t, [(BOUNDS[13], 600, 2000, 1.15), (tc + 0.7, 810, 1750, 1.2), (tt, 810, 1600, 1.3), (BOUNDS[14], 810, 1560, 1.4)])
    return cam(w, *c), {'warm': p_(t, tt, 0.5)}


def S15(t):
    w = blur_of('dusk').copy()
    tg, tc, ts = wt(15, 'Grandma'), wt(15, 'cake'), wt(15, 'wet')
    ps = [[(810 + sd * 130, 1840), (810 + sd * 290, 2000), (810 + sd * 340, 2400), (810 + sd * 430, 2670), (810 + sd * 900, 2700)] for sd in (-1, 1)]
    draw_zoe(w, t, 810, 2800, 1.12, 'nervous' if t < tc else ('determined' if t < ts else 'shock' if t < ts + 0.35 else 'nervous'), (10, 10), hair=1400, paths=ps, shadow=False)
    if t < ts - 0.15:
        think(w, 810, 1180, 0.95, p_(t, wt(15, 'spinach') - 0.1, 0.3), spinach_cake(), 0.75)
    else:
        think(w, 810, 1180, 1.02, p_(t, ts - 0.1, 0.3), sock(), 1.05)
    c = camlerp(t, [(BOUNDS[14], 810, 1900, 1.5), (wt(15, 'spinach') - 0.3, 810, 1900, 1.5), (wt(15, 'spinach') + 0.2, 810, 1420, 1.1), (BOUNDS[15], 810, 1420, 1.14)])
    return cam(w, *c), {}


def S16(t):
    tg, tr, ti, td = wt(16, 'gasped'), wt(16, 'Grandma'), wt(16, 'giggled'), wt(16, 'dog')
    w = bg_town('dusk').copy()
    if t < tr - 0.1:
        for i, (x, k, s, yb) in enumerate(CROWD):
            folk(w, t, x, yb, s, k, 'shock' if t >= tg - 0.1 else 'happy', hair=900, spread=0.7, hop=110 * math.sin(p_(t, tg - 0.05 + i * 0.02, 0.45) * math.pi))
        return cam(w, 810, 2000, 1.15 + 0.12 * p_(t, tg, 0.8)), {}
    gx = 620
    folk(w, t, gx, 2720, 0.95, 'grandma', 'happy', hair=1200, hop=18 * abs(math.sin(t * 13)) if ti <= t < ti + 1.0 else 0)
    hearts(w, gx, 1650, p_(t, ti, 1.4), seed=4)
    q = p_(t, td - 0.35, 0.35)
    if q > 0:
        put(w, dog(), 1240, 2720 - 120 * math.sin(q * math.pi), s=0.95 * ease_out_back(q))
        put(w, spinach_cake(), 1300, 2780, s=0.42 * ease_out_back(q))
        for k in range(5):
            put(w, ellipse(34, 24, (98, 160, 70), bevel=6), 1290 + k * 26, 2290 + (k % 2) * 22, shadow=False, anchor='c')
    c = camlerp(t, [(tr - 0.1, 620, 1880, 1.42), (td - 0.5, 620, 1880, 1.46), (td, 930, 2080, 1.18), (BOUNDS[16], 940, 2080, 1.2)])
    return cam(w, *c), {}


def S17(t):
    w = bg_town('dusk').copy()
    tw, tz, tb = wt(17, 'whoosh'), wt(17, 'zipped'), wt(17, 'back')
    fx, top = fountain_stage(w, t, 700, 'shock' if t >= tw else 'happy')
    s, x, yb = 0.8, fx, top
    L = 1150 + 250 * p_(t, tw - 0.4, 0.4) - 1400 * ease_io(p_(t, tw + 0.1, tb - tw))
    ps = [[(x + sd * 96, yb - 700 * s), (x + sd * 190, yb - 560 * s), (x + sd * 260, yb - 200 * s), (x + sd * 330, yb + 160), (x + sd * 420, yb + 500), (x + sd * 700, yb + 820)] for sd in (-1, 1)]
    done = t >= tb
    draw_zoe(w, t, x, yb, s, 'happy' if done else 'shock', (150, 150) if done else (60, 60), hair=max(0, L), paths=ps, dy=60 * math.sin(p_(t, tb, 0.5) * math.pi))
    sparkles(w, x, yb - 600, p_(t, tb, 1.0), spread=420, seed=7, n=9)
    c = camlerp(t, [(BOUNDS[16], 810, 1800, 1.15), (tw + 0.1, 810, 1800, 1.12), (tb, 810, 1560, 1.5), (BOUNDS[17], 810, 1560, 1.5)])
    return cam(w, *c, shake=0.12 if tw <= t < tb else 0, t=t), {'wind': 0.8} if tw <= t < tb else {}


def S18(t):
    ty, to, tl, ta, td = wt(18, 'yelled'), wt(18, 'okay'), wt(18, 'lost'), wt(18, 'And'), wt(18, 'disappeared')
    w = bg_town('dusk').copy()
    if t < ta - 0.1:
        L = 1300 * (1 - ease_io(p_(t, tl + 0.05, 0.45)))
        put(w, convertible(), 1120, 2560, s=0.8)
        folk(w, t, 640, 2740, 0.95, 'dad', 'sing' if t < tl + 0.2 and int(t * 8) % 2 else ('shock' if t < tl + 0.25 else 'happy'), hair=L, hop=40 * abs(math.sin(t * 8)) if t >= to else 0)
        c = camlerp(t, [(BOUNDS[17], 700, 1960, 1.4), (tl, 660, 1960, 1.6), (ta, 660, 1960, 1.5)])
        return cam(w, *c), {}
    for i, (x, k, s, yb) in enumerate(CROWD):
        t0 = ta + 0.35 + i * 0.14
        L = 1000 * (1 - ease_io(p_(t, t0, 0.5)))
        folk(w, t, x, yb, s, k, 'shock' if t < t0 + 0.4 else 'happy', hair=L, spread=0.7, hop=90 * abs(math.sin((t - t0) * 6)) if t > t0 + 0.5 else 0)
        sparkles(w, x, yb - 1000 * s, p_(t, t0 + 0.4, 0.8), spread=170, seed=20 + i, size=0.7)
    fx = {'confetti': td} if t >= td else {}
    return cam(w, 810, 2000, 1.1), fx


def S19(t): return side_closeup(t, ls(19), 'cheer', 'day')


def S20(t):
    w = bg_town('dusk').copy()
    ta, td, th = wt(20, 'asked'), wt(20, 'Duke'), wt(20, 'happy')
    draw_duke(w, t, 1130, 2760, 0.85, 'smug' if t < th - 0.35 else 'shock', (20, 20), tiers=8)
    draw_zoe(w, t, 430, 2780, 0.85, 'soft', (8, 60 if t >= td else 8))
    draw_pinch(w, t, 780, 2800, 0.42, 'happy')
    c = camlerp(t, [(BOUNDS[19], 620, 2050, 1.3), (td, 780, 2000, 1.18), (th - 0.3, 1060, 1950, 1.5), (BOUNDS[20], 1090, 1950, 1.75)])
    return vig(cam(w, *c), 0.3), {}


def S21(t):
    w = bg_town('dusk').copy()
    to, ta, tw_, ts, tt = wt(21, 'of'), wt(21, 'am'), wt(21, 'hair'), wt(21, 'swallowed'), wt(21, 'town')
    tr = p_(t, ta + 0.1, ts - ta)
    sh = 0.0 if t < ta + 0.1 else 0.1 + 0.25 * tr
    dx, yb, s = 1000, 2760, 0.85
    if t >= tw_ - 0.1:
        shoot(w, dx, 1500, t, tw_ - 0.05, n=13, reach=1700, col=GOLD, width=190, d=0.9, a0=-215, a1=35)
    draw_duke(w, t, dx, yb, s, 'fake' if t < tw_ - 0.1 else 'scared', (20, 20) if t < tw_ - 0.1 else (140, 140), tiers=8, grow=1 + 0.25 * tr, sway=1 + 5 * tr)
    q = ease_io(p_(t, ts - 0.15, 1.1))
    if t >= tw_:
        draw_zoe(w, t, 380, 2760, 0.8, 'shock', (150, 150), dy=60 * q)
        draw_pinch(w, t, 690 - 0 * q, 2760 - 700 * ease_out(q) , 0.5, 'scared', up=True, shadow=False, ang=200 * q)
    else:
        draw_zoe(w, t, 300, 2760, 0.8, 'soft'); 
    if q > 0:
        rise(w, 1250, 2960, 1900, 2300, (214, 148, 36), q, 5, 1, t)
        rise(w, 350, 3000, 1900, 1900, (232, 164, 42), q, 6, 1, t)
        rise(w, 900, 3150, 2300, 1500, GOLD, q, 7, 1, t)
    hx, hy = dx, yb - 880 * s
    c = camlerp(t, [(BOUNDS[20], hx, hy + 230, 1.8), (ta + 0.1, hx, hy + 200, 2.1), (tw_, 850, 1700, 1.1), (ts, 810, 1600, 1.0), (BOUNDS[21], 810, 1500, 1.0)])
    fx = {}
    if t >= le(21) + 0.65:
        fx['black'] = 1.0
    return vig(cam(w, *c, shake=sh, t=t), 0.3), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'lie'), 'tick', 0.3); a(wt(1, 'grows'), 'whoosh', 0.5); a(wt(1, 'lot'), 'boom', 0.4); a(wt(1, 'lot'), 'whoosh', 0.5)
    a(wt(2, 'Zoe'), 'pop', 0.35); a(wt(2, 'Pinch'), 'pop', 0.5); a(wt(2, 'Pinch'), 'sparkle', 0.35); a(wt(2, 'hairdresser'), 'tick', 0.5); a(wt(2, 'hairdresser'), 'tick', 0.5, 0.18)
    for i in (3, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'tick', 0.6); a(ls(i), 'tick', 0.6, 0.26); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'whale'), 'pop', 0.45); a(wt(4, 'filled'), 'whoosh', 0.5, -0.1); a(wt(4, 'filled'), 'poof', 0.5); a(wt(4, 'classroom'), 'trombone', 0.28)
    a(wt(5, 'spinach'), 'trombone', 0.22); a(wt(5, 'yummy'), 'tick', 0.3); a(wt(5, 'My'), 'whoosh', 0.4); a(wt(5, 'out'), 'whoosh', 0.5); a(wt(5, 'window'), 'pop', 0.4)
    a(wt(6, 'lost'), 'tick', 0.3); a(wt(6, 'drove'), 'poof', 0.5); a(wt(6, 'drove'), 'rolling', 0.25); a(wt(6, 'haystack'), 'pop', 0.4, -0.35)
    a(wt(7, 'giant'), 'rumble', 0.4); a(wt(7, 'braid'), 'stinger', 0.4); a(wt(7, 'crawling'), 'rolling', 0.3)
    a(wt(8, 'Duke'), 'stinger', 0.5); a(wt(8, 'tallest'), 'whoosh', 0.4); a(wt(8, 'tallest'), 'sparkle', 0.4, 0.2)
    a(wt(9, 'moon'), 'pop', 0.45); a(wt(9, 'moon'), 'whoosh', 0.35, 0.15); a(wt(9, 'fish'), 'pop', 0.45, -0.3); a(wt(9, 'fish'), 'whoosh', 0.35, 0.3)
    for k in range(4):
        a(wt(10, 'started'), 'pop', 0.3, k * 0.16)
    a(wt(10, 'fibbing'), 'whoosh', 0.4)
    a(wt(11, 'soup'), 'pop', 0.45, -0.2); a(wt(11, 'bus'), 'whoosh', 0.45, -0.4); a(wt(11, 'ponytail'), 'sparkle', 0.5); a(wt(11, 'ponytail'), 'pop', 0.45)
    a(ls(12), 'trombone', 0.2, 0.3)
    a(wt(13, 'tangled'), 'whoosh', 0.45, -0.4); a(wt(13, 'laughed'), 'tickle', 0.4)
    a(wt(14, 'climbed'), 'whoosh', 0.4); a(wt(14, 'fountain'), 'pop', 0.35); a(wt(14, 'truth'), 'sparkle', 0.5)
    a(wt(15, 'spinach'), 'pop', 0.4); a(wt(15, 'wet'), 'pop', 0.5); a(wt(15, 'sock'), 'trombone', 0.35)
    a(wt(16, 'gasped'), 'stinger', 0.45); a(wt(16, 'giggled'), 'tickle', 0.4); a(wt(16, 'dog'), 'pop', 0.45, -0.3); a(wt(16, 'dog'), 'munch', 0.4, 0.1)
    a(wt(17, 'whoosh'), 'whoosh', 0.6); a(wt(17, 'zipped'), 'whoosh', 0.45); a(wt(17, 'back'), 'sparkle', 0.5); a(wt(17, 'back'), 'pop', 0.45)
    a(wt(18, 'lost'), 'whoosh', 0.45); a(wt(18, 'lost'), 'pop', 0.4, 0.45); a(wt(18, 'all'), 'whoosh', 0.45); a(wt(18, 'disappeared'), 'cheer', 0.5)
    a(wt(20, 'happy'), 'stinger', 0.35)
    a(wt(21, 'course'), 'tick', 0.3); a(wt(21, 'am'), 'rumble', 0.5); a(wt(21, 'hair'), 'boom', 0.5); a(wt(21, 'hair'), 'whoosh', 0.5); a(wt(21, 'swallowed'), 'rumble', 0.6); a(wt(21, 'town'), 'stinger', 0.5)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
