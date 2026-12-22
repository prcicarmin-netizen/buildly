"""Part one: when you feel jealous, you turn bright green."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from jlib import *


def S1(t):
    w = snowy(t)
    tj, tg = wt(1, 'jealous'), wt(1, 'green')
    # a kid walks by with a shiny present
    folk_g(w, t, lerp(1500, 1180, ease_out(p_(t, 0, 2.0))), 2700, 0.7, 1, 'happy')
    put(w, gift(), lerp(1500, 1180, ease_out(p_(t, 0, 2.0))) - 150, 2300, s=0.55, shadow=False)
    g = gq(t, tg)
    draw_sam(w, t, 560, GY, 0.85, 'shock' if t > tj else 'happy', (40, 40) if t > tg else (8, 8), g=g)
    big_word(w, 'GREEN!', 560, 1250, p_(t, tg, 1.2), size=200, col=(120, 240, 90), rot=-6)
    c = camlerp(t, [(0, 810, 1950, 1.05), (tj, 760, 1950, 1.15), (tg, 640, 1900, 1.35), (BOUNDS[1], 620, 1900, 1.4)])
    return cam(w, *c, shake=0.2 if 0 < t - tg < 0.3 else 0, t=t), {}


def S2(t):
    w = snowy(t)
    tr, tp, tsm, tpg = wt(2, 'Sam'), wt(2, 'Pebble'), wt(2, 'smallest'), wt(2, 'penguin')
    wave = (150 + 22 * math.sin(t * 10)) if tr - 0.3 <= t < tp - 0.2 else 8
    draw_sam(w, t, 560, GY, 1.0, 'happy', (8, wave))
    hop = drop_in(t, tp, 0.35, 1500)
    if t > tp - 0.35:
        draw_peb(w, t, 1150, GY, 0.5, 'cheer' if t > tp + 0.2 else 'shock', hop=hop, sy=1 - 0.2 * boing(t, tp))
        poof(w, 1150, GY - 60, p_(t, tp, 0.5), size=0.5, seed=2)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tp - 0.3, 700, 1980, 1.2), (tp + 0.2, 900, 2200, 1.3), (tsm, 1120, 2440, 1.8), (BOUNDS[2], 1140, 2460, 1.85)])
    return cam(w, *c), {}


def S3(t): return pside(t, ls(3), 'cheer')


def S4(t):
    w = snowy(t)
    tf, ts, tl, tt, tp = wt(4, 'friend'), wt(4, 'sneakers'), wt(4, 'lights'), wt(4, 'turned'), wt(4, 'pickle')
    fx_ = 1130
    folk_g(w, t, fx_, GY - 30, 0.85, 3, 'happy', hop=40 * abs(math.sin(t * 6)) if t > ts else 0)
    if t > ts - 0.2:
        put(w, sneakers(t > tl and int(t * 8) % 2 == 0), fx_, GY - 10, s=0.75 * ease_out_back(p_(t, ts - 0.2, 0.3)), shadow=False)
        sparkles(w, fx_, GY - 100, p_(t, tl, 0.9), spread=220, seed=4, n=6)
    g = gq(t, tt)
    draw_sam(w, t, 470, GY, 0.85, 'shock' if t > ts else 'happy', (30, 30) if t > tt else (8, 8), g=g)
    if t > tp - 0.1:
        put(w, pickle_spr(), 470 + 290, GY - 60 - drop_in(t, tp + 0.15, 0.25, 900), s=0.8, sy=1 - 0.2 * boing(t, tp + 0.15), shadow=True)
    c = camlerp(t, [(BOUNDS[3], 800, 2000, 1.2), (ts, 1050, 2450, 1.6), (tl + 0.4, 1050, 2450, 1.65), (tt - 0.1, 620, 2050, 1.3), (tp, 620, 2100, 1.3), (BOUNDS[4], 640, 2150, 1.38)])
    return cam(w, *c), {}


def S5(t):
    w = snowy(t)
    ts, tsn, th, tg, tsl = wt(5, 'saw'), wt(5, 'snowman'), wt(5, 'hat'), wt(5, 'green'), wt(5, 'slippers')
    put(w, snowman(), 1180, GY - 20, s=1.0)
    if t > th - 0.3:
        put(w, top_hat2(), 1180, GY - 900 - drop_in(t, th, 0.3, 700), s=1.1, shadow=False)
        sparkles(w, 1180, GY - 1000, p_(t, th, 0.9), spread=200, seed=5, n=5)
    g = gq(t, tg)
    folk_g(w, t, 450, GY - 30, 0.95, 'mom', 'happy' if t < th else 'sad', g=g)
    big_word(w, 'GREEN!', 450, 1450, p_(t, tg, 1.0), size=170, col=(120, 240, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.05), (tsn, 1050, 1950, 1.2), (th, 1100, 1850, 1.35), (tg - 0.1, 520, 1900, 1.3), (tsl - 0.1, 480, 2200, 1.35), (BOUNDS[5], 450, 2500, 1.6)])
    return cam(w, *c), {}


def S6(t):
    w = snowy(t, houses=False)
    to, tsc, tw, tsa = wt(6, 'other'), wt(6, 'scored'), wt(6, 'whole'), wt(6, 'salad')
    put(w, goal_net(), 1180, 1960, s=0.8, shadow=False)
    # ball flies into the net
    q = p_(t, tsc - 0.45, 0.5)
    if q < 1:
        put(w, ball(), lerp(200, 1150, ease_out(q)), lerp(2000, 1720, q) - 300 * math.sin(q * math.pi), s=0.45, ang=t * 400, shadow=False, anchor='c')
    else:
        put(w, ball(), 1170, 1830, s=0.45, shadow=False, anchor='c')
        big_word(w, 'GOAL!', 1100, 1380, p_(t, tsc, 1.2), size=170, col=(255, 214, 60), rot=6)
    for k in range(7):   # our crowd, two rows
        x = 160 + k * 215
        yb = 2800 if k % 2 == 0 else 2700
        g = gq(t, tw + 0.08 * k)
        folk_g(w, t, x, yb, 0.62, ['mom', 0, 'dad', 1, 'baker', 2, 'teacher'][k], 'sad' if t > tsc else 'happy', g=g)
    big_word(w, 'SALAD?', 810, 1700, p_(t, tsa, 1.0), size=200, col=(140, 240, 100), rot=-5)
    c = camlerp(t, [(BOUNDS[5], 900, 1750, 1.2), (tsc, 1100, 1700, 1.3), (tw, 810, 2150, 1.05), (BOUNDS[6], 810, 2150, 1.0)])
    return cam(w, *c), {}


def S7(t):
    w = snowy(t)
    th, ts, tm, tsp = wt(7, 'happy'), wt(7, 'someone'), wt(7, 'melts'), wt(7, 'sparkle')
    folk_g(w, t, 1130, GY - 30, 0.85, 3, 'happy', hop=40 * abs(math.sin(t * 6)))
    put(w, sneakers(int(t * 8) % 2 == 0), 1130, GY - 10, s=0.75, shadow=False)
    g = mq(t, tm, 0.8)
    face = 'happy' if t > th else 'sad'
    draw_sam(w, t, 470, GY, 0.85, face, (150, 150) if t > tsp else (8, 8), g=g, spark=ease_out(p_(t, tsp, 0.4)))
    if t > tm:
        for k in range(4):   # green drips melting off
            u = p_(t, tm + k * 0.12, 0.7)
            if 0 < u < 1:
                put(w, ellipse(50, 70, (110, 220, 90), bevel=14, spec=0.8), 380 + k * 60, GY - 1100 + u * 1000, s=1, alpha=1 - u, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[6], 810, 2050, 1.1), (th, 620, 1950, 1.3), (tm, 520, 1950, 1.45), (tsp, 520, 1950, 1.3), (BOUNDS[7], 520, 1950, 1.35)])
    return cam(w, *c), ({'confetti': tsp} if t > tsp else {})


def S8(t):
    w = snowy(t)
    ts, tm, tg, tr = wt(8, 'snowy'), wt(8, 'man'), wt(8, 'golden'), wt(8, 'rolled')
    q = p_(t, tm - 0.3, tr - tm + 1.0)
    x = lerp(2300, 1000, ease_out(q))
    put(w, golden_sled(), x + 30, GY + 10, s=0.85, shadow=True)
    draw_gloat(w, t, x, GY - 140, 0.62, 'smug', (12, 12), sparkle=t > tg, shadow=False)
    if 0 < q < 1:
        for k in range(5):
            put(w, puff_spr(), x + 380 + k * 70, GY - 30 - k * 10, s=0.5 - 0.07 * k, alpha=0.8, shadow=False, anchor='c')
    draw_sam(w, t, 330, GY, 0.7, 'shock' if t > tm else 'happy')
    draw_peb(w, t, 560, GY, 0.35, 'shock' if t > tm else 'happy')
    c = camlerp(t, [(BOUNDS[7], 810, 1700, 1.0), (tm, 810, 1750, 1.0), (tg, 950, 1800, 1.1), (BOUNDS[8], 860, 1800, 1.15)])
    return cam(w, *c), {'snow': 0.6}


def S9(t):
    w = square(snowy(t))
    tg, tc, tme, tsh = wt(9, 'Gloat'), wt(9, 'coat'), wt(9, 'medals'), wt(9, 'showing')
    arms = (120, 120) if t > tsh else (12, 12)
    draw_gloat(w, t, 810, GY, 0.95, 'smug', arms, sparkle=t > tme)
    if t > tme:
        sparkles(w, 810, GY - 900, p_(t, tme, 1.0), spread=330, seed=9, n=8, size=1.1)
    if t > tsh:
        sparkles(w, 810, GY - 1700, p_(t, tsh, 1.0), spread=500, seed=10, n=8, size=1.2)
    hx, hy = gloat_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[8], 810, hy + 200, 1.6), (tg + 0.3, 810, hy + 250, 1.7), (tc, 810, GY - 900, 1.6), (tme, 810, GY - 850, 1.7), (tsh, 810, 1850, 1.05), (BOUNDS[9], 810, 1850, 1.05)])
    return vig(cam(w, *c, shake=0.15 if 0 < t - tg < 0.25 else 0, t=t), 0.3), {}


def S10(t):
    w = snowy(t)
    tl, tsl, tb, tg1, td, tg2 = wt(10, 'Look'), wt(10, 'sled'), wt(10, 'baker'), wt(10, 'green'), wt(10, 'dog'), wt(10, 'green', 1)
    put(w, golden_sled(), 760, GY + 20, s=0.9, shadow=True)
    if t > tsl:
        sparkles(w, 760, GY - 200, p_(t, tsl, 1.0), spread=300, seed=11, n=7)
    draw_gloat(w, t, 760, GY - 150, 0.58, 'smug', (12, 130) if t > tl else (12, 12), sparkle=True, shadow=False)
    folk_g(w, t, 230, GY, 0.72, 'baker', 'sad' if t > tg1 else 'happy', g=gq(t, tg1))
    folk_g(w, t, 1350, GY, 0.6, 'dog', 'happy', g=gq(t, tg2))
    c = camlerp(t, [(BOUNDS[9], 760, 1950, 1.1), (tsl, 760, 2200, 1.3), (tb, 330, 2100, 1.4), (tg1 + 0.4, 330, 2100, 1.4), (td - 0.2, 1250, 2350, 1.5), (BOUNDS[10], 1300, 2450, 1.65)])
    return cam(w, *c), {}


def S11(t): return pside(t, ls(11), 'worried', confetti=False)


def S12(t):
    w = snowy(t)
    th, tgl, tf, tn, tmi = wt(12, 'held'), wt(12, 'globe'), wt(12, 'face'), wt(12, 'nose'), wt(12, 'minty')
    gx = 1080
    q = ease_out_back(p_(t, tgl - 0.3, 0.4))
    draw_gloat(w, t, gx, GY, 0.68, 'smug', (150, 150) if t > th else (12, 12), sparkle=True)
    if q > 0:
        put(w, snow_globe(), gx, GY - 1150, s=0.85 * q, ang=3 * math.sin(t * 3), shadow=False)
    g = 0.7 * gq(t, tmi, 0.5)
    draw_sam(w, t, 330, GY, 0.72, 'shock' if t > tgl else 'happy', g=g)
    if t > tmi:   # minty nose tingle
        hx, hy = sam_head_xy(330, GY, 0.72)
        sparkles(w, hx, hy + 40, p_(t, tmi, 1.0), spread=90, seed=12, n=5, size=0.5)
    c = camlerp(t, [(BOUNDS[11], 810, 1850, 1.0), (tgl, 1000, 1800, 1.15), (tf, 1080, 1600, 1.55), (tn - 0.2, 1080, 1600, 1.55), (tn + 0.1, 350, 2200, 1.6), (BOUNDS[12], 340, 2250, 1.8)])
    return cam(w, *c), {}


def S13(t):
    w = ice_rink().copy()
    snowfall(w, t)
    tp, tsl, tsp, th = wt(13, 'Pebble'), wt(13, 'slid'), wt(13, 'spin'), wt(13, 'himself')
    q = p_(t, tsl - 0.1, tsp - tsl + 0.1)
    x = lerp(250, 800, ease_out(q))
    spin = p_(t, tsp - 0.1, 0.9)
    flip = int(spin * 8) % 2 == 1 if 0 < spin < 1 else False
    mood = 'cheer' if t > th else 'happy' if t > tsl else 'happy'
    hop = 160 * math.sin(spin * math.pi) if 0 < spin < 1 else 0
    draw_peb(w, t, x, 2770, 0.6, mood, flip=flip, hop=hop, ang=-12 if 0 < q < 1 else 0, sx=lerp(1, 0.3, abs(math.sin(spin * 4 * math.pi))) if 0 < spin < 1 else 1)
    if 0 < spin < 1:
        d = ImageDraw.Draw(w)
        for k in range(3):
            r = 260 + 30 * k
            a0 = (t * 900 + k * 120) % 360
            d.arc([x - r, 2770 - hop - 300 - r * 0.4, x + r, 2770 - hop - 300 + r * 0.4], a0, a0 + 70, fill=(255, 255, 255, 230), width=10)
    if t > th:
        sparkles(w, x, 2350, p_(t, th, 1.0), spread=260, seed=13, n=7)
    g = 0.7
    draw_sam(w, t, 1220, 2800, 0.62, 'shock' if t > tsp else 'sad', g=g)
    c = camlerp(t, [(BOUNDS[12], 600, 2200, 1.35), (tsl, 600, 2250, 1.35), (tsp, 860, 2300, 1.5), (th, 900, 2300, 1.45), (BOUNDS[13], 1000, 2200, 1.25)])
    return cam(w, *c), {}


def S14(t):
    w = ice_rink().copy()
    snowfall(w, t)
    th, tm, tsp = wt(14, 'happy'), wt(14, 'melted'), wt(14, 'sparkled')
    g = 0.7 * mq(t, tm, 0.7)
    draw_sam(w, t, 640, 2800, 0.9, 'giggle' if t > th else 'shock', (150, 150) if t > tsp else (40, 40), g=g, spark=ease_out(p_(t, tsp, 0.4)))
    draw_peb(w, t, 1180, 2780, 0.5, 'cheer', hop=50 * abs(math.sin(t * 6)))
    if t > tsp:
        sparkles(w, 640, 1800, p_(t, tsp, 1.0), spread=500, seed=14, n=10, size=1.3)
    c = camlerp(t, [(BOUNDS[13], 760, 2000, 1.25), (tm, 680, 1950, 1.4), (tsp, 760, 1900, 1.2), (BOUNDS[14], 760, 1900, 1.22)])
    return cam(w, *c), ({'confetti': tsp} if t > tsp else {})


def S15(t): return pside(t, ls(15), 'cheer')


def S16(t):
    w = snowy(t)
    tc, tma, tmu, tlo = wt(16, 'cheered'), wt(16, "mayor's"), wt(16, 'mustache'), wt(16, 'loudly')
    gm = mq(t, tlo, 0.6)
    folk_g(w, t, 1100, GY, 0.95, 'mayor', 'sad' if t < tlo else 'happy', g=gm, spark=ease_out(p_(t, tlo + 0.1, 0.4)), hop=60 * abs(math.sin((t - tlo) * 6)) * (t > tlo))
    arms = (150 + 20 * math.sin(t * 12), 150 + 20 * math.sin(t * 12 + 1)) if t > tc else (8, 8)
    draw_sam(w, t, 420, GY, 0.85, 'giggle' if t > tc else 'happy', arms, spark=0.6)
    big_word(w, 'NICE MUSTACHE!', 1000, 1350, p_(t, tmu, 1.6), size=80, col=(255, 230, 90), rot=-4)
    if t > tlo:
        shockwave(w, 420, 1950, p_(t, tlo, 0.6), maxr=900)
        big_word(w, 'HOORAY!', 760, 1600, p_(t, tlo, 1.2), size=170, col=(255, 255, 255), rot=5)
    c = camlerp(t, [(BOUNDS[15], 760, 2000, 1.15), (tma, 1000, 1950, 1.25), (tmu + 0.5, 1000, 1950, 1.25), (tlo, 760, 1950, 1.1), (BOUNDS[16], 760, 1950, 1.08)])
    return cam(w, *c, shake=0.25 if 0 < t - tlo < 0.4 else 0, t=t), {}


def S17(t):
    w = snowy(t)
    te, tc, tw, tsp = wt(17, 'Everybody'), wt(17, 'cheering'), wt(17, 'whole'), wt(17, 'sparkled')
    ppl = [(170, 2810, 'baker'), (430, 2720, 1), (690, 2820, 'mom'), (950, 2730, 'dog'), (1200, 2820, 'dad'), (1450, 2720, 2)]
    for k, (x, yb, kd) in enumerate(ppl):
        t0 = tc + 0.15 * k
        folk_g(w, t, x, yb, 0.6 if kd != 'dog' else 0.5, kd, 'happy' if t > t0 else 'sad', g=mq(t, t0, 0.5), spark=ease_out(p_(t, t0, 0.4)) * 0.8, hop=40 * abs(math.sin(t * 7 + k)) * (t > t0))
    if t > tsp:
        sparkles(w, 810, 1700, p_(t, tsp, 1.0), spread=700, seed=17, n=14, size=1.4)
    c = camlerp(t, [(BOUNDS[16], 810, 2100, 1.15), (tc, 810, 2000, 1.05), (tw, 810, 1800, 1.0), (BOUNDS[17], 810, 1800, 1.0)])
    return cam(w, *c), ({'confetti': tsp} if t > tsp else {})


def S18(t):
    w = square(snowy(t))
    tf, tfi, tb = wt(18, 'frowned'), wt(18, 'Fine'), wt(18, 'best')
    face = 'frown' if t > tf else 'smug'
    arms = (130, 130) if t > tb else (12, 12)
    draw_gloat(w, t, 810, GY, 0.95, face, arms, sparkle=True)
    hx, hy = gloat_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[17], 810, hy + 260, 1.3), (tf, 810, hy + 120, 1.8), (tfi, 810, hy + 120, 1.85), (tb, 810, hy + 380, 1.2), (BOUNDS[18], 810, hy + 380, 1.15)])
    return vig(cam(w, *c), 0.4), {}


def S19(t):
    w = snowy(t)
    to, tg, tb, tw, tc = wt(19, 'opened'), wt(19, 'golden'), wt(19, 'box'), wt(19, 'waddled'), wt(19, 'crown')
    bx = 760
    put(w, gold_box(t > to), bx, GY + 20, s=0.8)
    if t > tw - 0.2:
        q = p_(t, tw - 0.2, 1.2)
        draw_peb(w, t, lerp(bx, bx + 200, ease_out(q)), GY, 0.9, 'happy', crown=1, waddle=1.0, hop=400 * math.sin(min(1, q * 1.5) * math.pi) if q < 0.67 else 0)
    if t > to:
        sparkles(w, bx, GY - 450, p_(t, to, 1.0), spread=300, seed=19, n=8)
    if t > tc:
        sparkles(w, bx + 200, GY - 800, p_(t, tc, 1.0), spread=140, seed=20, n=6, size=0.8)
    draw_gloat(w, t, 1360, GY, 0.6, 'smug', (12, 100) if t > to else (12, 12), sparkle=True)
    draw_peb(w, t, 250, GY, 0.42, 'shock' if t > tw else 'happy')
    c = camlerp(t, [(BOUNDS[18], 810, 1900, 1.05), (to, 760, 2150, 1.3), (tw, 900, 2200, 1.35), (tc, 1000, 2150, 1.25), (BOUNDS[19], 1000, 2150, 1.28)])
    return cam(w, *c), {}


def S20(t):
    w = snowy(t)
    tgr, tsu, tfo = wt(20, 'greenest'), wt(20, 'sunset'), wt(20, 'forever')
    g = gq(t, tgr, 0.4)
    draw_peb(w, t, 520, GY, 1.3, 'jealous' if t > tgr else 'shock', g=g, sx=1 + 0.08 * g * math.sin(t * 9))
    draw_peb(w, t, 1150, GY, 0.9, 'happy', crown=1)
    if t > tgr:
        big_word(w, 'GREEN!', 560, 1250, p_(t, tgr, 1.0), size=170, col=(120, 240, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[19], 860, 2150, 1.15), (tgr, 700, 2150, 1.3), (tsu, 860, 2100, 1.1), (tfo, 620, 2200, 1.4), (BOUNDS[20], 600, 2200, 1.5)])
    img = sunset_tint(cam(w, *c), ease_io(p_(t, tsu, 1.0)))
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tfo, 0.5)), fx


def CARD(t): return pcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def gr(tt, g=0.45): a(tt, 'pop', g); a(tt, 'trombone', g * 0.5, 0.05)
    def sp(tt, g=0.5): a(tt, 'sparkle', g); a(tt, 'pop', g * 0.6)
    gr(wt(1, 'green'))
    a(wt(2, 'Sam'), 'pop', 0.3); a(wt(2, 'Pebble'), 'whoosh', 0.35, -0.3); a(wt(2, 'Pebble'), 'pop', 0.5)
    for i in (3, 15):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    a(ls(11), 'trombone', 0.3, 0.2)
    a(wt(4, 'sneakers'), 'pop', 0.4); a(wt(4, 'lights'), 'sparkle', 0.4); gr(wt(4, 'turned')); a(wt(4, 'pickle'), 'pop', 0.5, 0.15)
    a(wt(5, 'hat'), 'pop', 0.5); a(wt(5, 'hat'), 'sparkle', 0.3, 0.1); gr(wt(5, 'green'))
    a(wt(6, 'scored'), 'whoosh', 0.35, -0.45); a(wt(6, 'scored'), 'cheer', 0.25, 0.05)
    for k in range(7): a(wt(6, 'whole') + 0.08 * k, 'pop', 0.3)
    a(wt(6, 'salad'), 'trombone', 0.35)
    a(wt(7, 'melts'), 'whoosh', 0.2); sp(wt(7, 'sparkle'), 0.55)
    a(wt(8, 'snowy'), 'wind', 0.25); a(wt(8, 'man'), 'stinger', 0.35); a(wt(8, 'rolled'), 'rolling', 0.35, -0.6)
    a(wt(9, 'Gloat'), 'boom', 0.35); a(wt(9, 'medals'), 'sparkle', 0.45); a(wt(9, 'showing'), 'sparkle', 0.35)
    a(wt(10, 'sled'), 'sparkle', 0.4); gr(wt(10, 'green')); gr(wt(10, 'green', 1))
    a(wt(12, 'globe'), 'whoosh', 0.35, -0.3); a(wt(12, 'globe'), 'pop', 0.45); a(wt(12, 'minty'), 'tickle', 0.35)
    a(wt(13, 'slid'), 'whoosh', 0.4); a(wt(13, 'spin'), 'rolling', 0.4, -0.1); a(wt(13, 'himself'), 'cheer', 0.3)
    a(wt(14, 'melted'), 'whoosh', 0.25); sp(wt(14, 'sparkled'), 0.6)
    a(wt(16, 'cheered'), 'cheer', 0.3); a(wt(16, 'mustache'), 'pop', 0.4); a(wt(16, 'loudly'), 'boom', 0.4); sp(wt(16, 'loudly') + 0.1, 0.45)
    for k in range(6): a(wt(17, 'cheering') + 0.15 * k, 'sparkle', 0.3)
    a(wt(17, 'cheering'), 'cheer', 0.4); a(wt(17, 'sparkled'), 'sparkle', 0.55)
    a(wt(18, 'frowned'), 'stinger', 0.3); a(wt(18, 'best'), 'pop', 0.3)
    a(wt(19, 'opened'), 'pop', 0.5); a(wt(19, 'opened'), 'sparkle', 0.4, 0.1); a(wt(19, 'waddled'), 'tick', 0.3); a(wt(19, 'crown'), 'sparkle', 0.45)
    gr(wt(20, 'greenest'), 0.5); a(wt(20, 'sunset'), 'wind', 0.25); a(wt(20, 'forever'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
