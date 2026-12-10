"""Part one: laugh and you float."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from townlib import *


def S1(t):
    w = bg_town('day').copy()
    tl, tf = wt(1, 'laugh'), wt(1, 'float')
    face = 'laugh' if t >= tl else 'happy'
    lift = lift_of(t, tf - 0.1, 320, 0.9)
    draw_theo(w, t, 810, 2720, 1.15, face, (8, 150) if t >= tl else (8, 8), lift=lift)
    ha(w, 810, 2720 - 1100 - lift, p_(t, tl, 1.6), seed=1)
    sparkles(w, 810, 2600, p_(t, tf, 1.0), spread=260, seed=1)
    c = camlerp(t, [(0, 810, 1850, 2.0), (tl, 810, 1850, 2.0), (tf + 0.5, 810, 1750, 1.45), (BOUNDS[1], 810, 1750, 1.4)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tg, tb, tr = wt(2, 'giggle'), wt(2, 'belly'), wt(2, 'rooftops')
    put(w, kid(0), 480, 2650, s=0.95) if t < tg else float_put(w, kid(0), 480, 2650, 0.95, lift_of(t, tg, 90, 0.5), t, 1)
    ha(w, 480, 1700, p_(t, tg, 1.2), size=0.7, seed=2, n=2)
    lf = lift_of(t, tb, 1150, 1.3)
    float_put(w, kid(2), 1150, 2650, 0.95, lf, t, 2)
    ha(w, 1150, 1750 - lf, p_(t, tb, 1.6), seed=3)
    c = camlerp(t, [(BOUNDS[1], 810, 2100, 1.25), (tb, 810, 2100, 1.25), (tr, 1100, 1450, 1.5), (BOUNDS[2], 1100, 1400, 1.55)])
    return cam(w, *c), {}


def S3(t):
    w = bg_town('day').copy()
    tt, tb, tf, tl = wt(3, 'Theo'), wt(3, 'Bounce'), wt(3, 'fly'), wt(3, 'laughs')
    wave = 140 + 25 * math.sin(t * 9) if tt <= t < tb else 8
    draw_theo(w, t, 600, 2750, 1.0, 'happy', (8, wave))
    flap = 0
    if tf - 0.2 <= t < tl:
        flap = 25 * math.sin(t * 30)
    mood = 'laugh' if t >= tl else ('nervous' if t >= tf else 'happy')
    mood = 'scared' if mood == 'nervous' else mood
    lift = lift_of(t, tl, 380, 0.9) + abs(math.sin(t * 15)) * 25 * (tf - 0.2 <= t < tl)
    draw_bounce(w, t, 1080, 2750, 1.15, mood, lift=lift, ang=flap if flap else None)
    sparkles(w, 1130, 2300, p_(t, tb, 1.0), spread=220, seed=3)
    ha(w, 1130, 2200 - lift, p_(t, tl, 1.4), seed=4)
    c = camlerp(t, [(BOUNDS[2], 810, 2050, 1.3), (tb - 0.2, 760, 2050, 1.35), (tb + 0.3, 840, 2100, 1.4), (BOUNDS[3], 840, 2050, 1.4)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'laugh')


def S5(t):
    w = ceiling_class().copy()
    chalk_math(w)
    tl, tc = wt(5, 'laughed'), wt(5, 'ceiling')
    q = ease_io(p_(t, tl, max(0.6, tc - tl)))
    yb = lerp(2560, 1280, q)
    spr = teacher(False)
    float_put(w, spr, 1080, yb, 0.85, 0, t) if q <= 0 else put(w, spr, 1080 + wob(t, 1, 10), yb, s=0.85, ang=6 * math.sin(t * 2.4), shadow=False)
    if q > 0:
        put(w, soft_shadow_c(int(300 * (1 - q * 0.6)), 50), 1080, 2575, s=1, shadow=False, anchor='c')
    ha(w, 1080, yb - 1050, p_(t, tl, 2.0), seed=5)
    for k, x in enumerate((260, 560)):
        put(w, kid(k + 1), x, 2700, s=0.72, sx=bob(t + k)[0], sy=bob(t + k)[1])
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.2), (tl, 820, 1950, 1.2), (tc, 900, 1300, 1.22), (BOUNDS[5], 900, 1250, 1.25)])
    return cam(w, *c), {}


def S6(t):
    w = bg_town('day').copy()
    tl, ts, tf = wt(6, 'laughed'), wt(6, 'speech'), wt(6, 'floated')
    podium(w, 810, 2750)
    lf = lift_of(t, tf - 0.15, 1300, 1.6)
    dx = 300 * ease_io(p_(t, tf, 1.6))
    float_put(w, mayor(False), 810 + dx, 2440, 1.2, lf + (25 * abs(math.sin(t * 14)) if tl <= t < tf else 0), t, 3)
    if t >= ts:
        pq = p_(t, ts, 0.3)
        put(w, speech_paper(), 810 + dx + 230, 2440 - lf - 520 + wob(t, 2, 20), s=1.0 * ease_out_back(pq), ang=15 * math.sin(t * 4), shadow=False, anchor='c')
    ha(w, 810 + dx, 2440 - lf - 1000, p_(t, tl, 2.0), seed=6)
    for k, x in enumerate((230, 1400)):
        put(w, kid(k * 3), x, 2850, s=0.8)
    c = camlerp(t, [(BOUNDS[5], 810, 2050, 1.25), (tf, 830, 2050, 1.25), (BOUNDS[6], 1050, 1300, 1.4)])
    return cam(w, *c), {}


def S7(t):
    def extra(w):
        put(w, mayor(False), 1300, 900 + 30 * math.sin(t * 2), s=0.9, ang=8 * math.sin(t * 2), shadow=False)
    return side_closeup(t, ls(7), 'laugh', extra=extra)


def S8(t):
    w = bg_town('day').copy()
    tl, tc = wt(8, 'laughed'), wt(8, 'cake')
    table_party(w, 810, 2500)
    lf = lift_of(t, tl + 0.2, 700, 1.3)
    face = 'laugh' if t >= tl else 'happy'
    draw_theo(w, t, 810, 2850, 1.0, face, (150, 150) if t >= tc - 0.4 else (8, 8), lift=lf)
    ck_y = 2470 if t < tc - 0.4 else 2850 - lf - 1240
    put(w, cake(False), 810, ck_y, s=1.0, shadow=False)
    for k, x in enumerate((250, 1370)):
        put(w, kid(k + 1), x, 2850, s=0.75)
    ha(w, 810, 2850 - lf - 1000, p_(t, tl, 2.0), seed=8)
    fx = {'confetti': tc} if t >= tc else {}
    c = camlerp(t, [(BOUNDS[7], 810, 2050, 1.25), (tl, 810, 2050, 1.25), (BOUNDS[8], 810, 1650, 1.3)])
    return cam(w, *c), fx


def S9(t):
    w = bg_town('day').copy()
    tb = wt(9, 'Best')
    draw_town_folk(w, t, 2650, lifts=(500 + 60 * math.sin(t * 2), 750, 400, 650 + 60 * math.sin(t * 2.3)))
    draw_theo(w, t, 810, 2750, 0.8, 'laugh', (150, 150), lift=600)
    draw_bounce(w, t, 1050, 2750, 0.8, 'laugh', lift=1000)
    sparkles(w, 810, 1500, p_(t, tb, 1.5), spread=600, seed=9, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[8], 810, 1900, 1.15), (BOUNDS[9], 810, 1800, 1.2)])
    return cam(w, *c), ({'confetti': tb} if t >= tb else {})


def S10(t):
    th = wt(10, 'heavy')
    q = ease_io(p_(t, th - 0.2, 1.0))
    w = blend_bg('day', 'gray', q)
    # the shadow sweeping across the ground
    sx = lerp(2600, 810, ease_io(p_(t, th - 0.2, 1.4)))
    sh = soft_shadow(1600, 500, alpha=0.65, blur=80)
    w.alpha_composite(sh, (int(sx - sh.size[0] / 2), int(2600 - sh.size[1] / 2)))
    face = 'shock' if t > th + 0.3 else 'happy'
    draw_theo(w, t, 650, 2700, 0.9, face, (8, 8))
    draw_bounce(w, t, 1000, 2700, 0.9, 'scared' if t > th + 0.3 else 'happy')
    c = camlerp(t, [(BOUNDS[9], 810, 2000, 1.2), (BOUNDS[10], 810, 1950, 1.3)])
    return vig(cam(w, *c), q * 0.8), {}


def gravel_walk(t, t0, t1, x0, x1):
    q = p_(t, t0, max(0.5, t1 - t0))
    steps = q * 4
    x = lerp(x0, x1, ease_io(q))
    st = abs(math.sin(steps * math.pi))
    return x, st


def S11(t):
    w = bg_town('gray').copy()
    t0, ts, ta = BOUNDS[10], wt(11, 'stomped'), wt(11, 'anchor')
    x, st = gravel_walk(t, ts - 0.2, ta - ts + 0.8, 2300, 740)
    put(w, anchor(), x + 540, 2870, s=0.95, ang=70, shadow=False)
    draw_gravel(w, t, x, 2860, 1.15, 'grump', sq=(1 + 0.03 * st, 1 - 0.03 * st))
    landing = st < 0.15 and t > ts
    sparkles(w, x + 620, 2600, p_(t, ta, 0.9), spread=200, seed=11)
    c = camlerp(t, [(t0, 810, 2150, 1.05), (BOUNDS[11], 900, 2050, 1.1)])
    return vig(cam(w, *c, shake=0.25 if landing else 0, t=t), 0.9), {}


def S12(t):
    w = bg_town('gray').copy()
    tf = wt(12, 'Feet')
    tg = wt(12, 'ground')
    stomp = math.sin(clamp01((t - tg + 0.15) / 0.3) * math.pi)
    draw_gravel(w, t, 810, 3150, 1.55, 'grump', arm_up=t < tf, sq=(1 + 0.04 * stomp, 1 - 0.04 * stomp))
    img = cam(w, *camlerp(t, [(BOUNDS[11], 810, 1650, 1.35), (BOUNDS[12], 810, 1600, 1.5)]), shake=0.35 if tg <= t < tg + 0.4 else 0, t=t)
    return vig(img, 1.0), {}


def S13(t):
    w = bg_town('gray').copy()
    ts = [wt(13, 'Clunk', 0), wt(13, 'Clunk', 1), wt(13, 'Clunk', 2)]
    tg = wt(13, 'gave')
    bp = [p_(t, ts[0], 0.25), p_(t, ts[1], 0.25), p_(t, ts[2], 0.25), p_(t, ts[2] + 0.12, 0.25)]
    sq = [math.sin(clamp01((t - ts[min(k, 2)]) / 0.25) * math.pi) for k in range(4)]
    for k, (kind, i, x, s) in enumerate(TOWN):
        spr = folk(kind, i)
        put(w, spr, x, 2600, s=s, sx=1 + 0.06 * sq[k], sy=1 - 0.08 * sq[k])
        boots_on(w, x, 2600, s * 0.75, bp[k])
    draw_gravel(w, t, 810, 2350, 0.55, 'grump', arm_up=t >= tg)
    c = camlerp(t, [(BOUNDS[12], 810, 2150, 1.2), (BOUNDS[13], 810, 2200, 1.3)])
    return vig(cam(w, *c), 0.7), {}


def S14(t):
    w = bg_town('gray').copy()
    tl = wt(14, 'laughed')
    for k, (kind, i, x, s) in enumerate(TOWN):
        put(w, folk(kind, i), x, 2600, s=s)
        boots_on(w, x, 2600, s * 0.75, 1)
    draw_theo(w, t, 810, 2780, 0.85, 'sad', (8, 8), boots=True)
    img = cam(w, *camlerp(t, [(BOUNDS[13], 810, 2150, 1.25), (BOUNDS[14], 810, 2100, 1.4)]))
    if t > tl:
        img = desat(img, p_(t, tl, 0.6) * 0.75)
    return vig(img, 0.9), {}


def S15(t): return side_closeup(t, ls(15), 'sad', bg='gray', confetti=False, gray=0.4)


def S16(t):
    w = bg_town('gray').copy()
    tp, tt, tb = wt(16, 'pulled'), wt(16, 'tiniest'), wt(16, 'Bounce')
    draw_gravel(w, t, 560, 2800, 0.95, 'grump', arm_up=t >= tp)
    hx, hy = 560 + 250 * 0.95 + 290, 2800 - 1500 * 0.95 + 330
    q = p_(t, tt, 0.35)
    if q > 0:
        for side in (-1, 1):
            put(w, iron_boot(), hx + side * 38, hy, s=0.38 * ease_out_back(q), shadow=False, anchor='c')
        sparkles(w, hx, hy, p_(t, tt, 0.9), spread=120, seed=16)
    draw_bounce(w, t, 1300, 2800, 0.9, 'scared' if t >= tb - 0.2 else 'happy', lift=0)
    c = camlerp(t, [(BOUNDS[15], 700, 2000, 1.35), (tt - 0.1, 760, 1700, 1.6), (tt + 0.3, 860, 1550, 2.0), (tb - 0.1, 900, 1600, 1.9), (tb + 0.3, 1200, 2150, 1.9), (BOUNDS[16], 1220, 2150, 1.95)])
    return vig(cam(w, *c), 0.8), {}


def S17(t):
    w = bg_town('gray').copy()
    tw = wt(17, 'worst')
    draw_theo(w, t, 810, 2800, 1.25, 'determined', (8, 8), boots=True)
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.4), (BOUNDS[17], 810, 1750, 2.0)])
    return vig(cam(w, *c), 0.8 - 0.4 * p_(t, tw, 0.6)), {}


def S18(t):
    w = bg_town('gray').copy()
    ta, td = wt(18, 'anchors'), wt(18, 'down')
    draw_theo(w, t, 810, 2800, 1.15, 'proud' if t >= td else 'happy', (150, 150) if t >= td else (8, 120), boots=True)
    q = p_(t, ta, 0.35)
    if q > 0:
        yy = 1250 + 500 * ease_io(p_(t, td - 0.1, 0.5))
        put(w, anchor(), 810, yy, s=0.4 * ease_out_back(q), shadow=False, anchor='c', ang=10 * math.sin(t * 3))
    c = camlerp(t, [(BOUNDS[17], 810, 1900, 1.4), (BOUNDS[18], 810, 1800, 1.5)])
    return vig(cam(w, *c), 0.5), {}


def S19(t):
    tsn, tk, tg = wt(19, 'snorted'), wt(19, 'kids'), wt(19, 'bigger')
    q = p_(t, tk, 1.5)
    w = blend_bg('gray', 'day', 0.5 * q)
    shake = 6 + 18 * p_(t, tg - 0.3, 0.6) if t >= tk else 0
    jig = [abs(math.sin(t * 13 + k)) * shake * 1.5 for k in range(4)]
    for k, (kind, i, x, s) in enumerate(TOWN):
        yb = 2600 - jig[k]
        put(w, folk(kind, i), x, yb, s=s, ang=(3 * math.sin(t * 20 + k) if shake else 0))
        boots_on(w, x, 2600, s * 0.75, 1)
        if t >= tk:
            ha(w, x, yb - 900, p_(t, tk + k * 0.15, 1.6), size=0.6, seed=k + 20, n=2)
    draw_bounce(w, t, 810, 2780, 0.9, 'laugh' if t >= tsn else 'scared', lift=abs(math.sin(t * 12)) * 40 if t >= tsn else 0)
    c = camlerp(t, [(BOUNDS[18], 810, 2250, 1.4), (tk, 810, 2150, 1.25), (BOUNDS[19], 810, 2100, 1.2)])
    return cam(w, *c), {}


def S20(t):
    tp, tf = wt(20, 'popped'), wt(20, 'floated')
    w = blend_bg('gray', 'day', 0.5 + 0.5 * p_(t, tp, 0.8))
    lifts = [lift_of(t, tf - 0.1 + k * 0.08, 650 + 130 * k, 1.4) for k in range(4)]
    draw_gravel(w, t, 1250, 2900, 0.55, 'shock' if t >= tp else 'grump')
    for k, (kind, i, x, s) in enumerate(TOWN):
        float_put(w, folk(kind, i), x, 2600, s, lifts[k], t, k)
        if t < tp:
            boots_on(w, x, 2600, s * 0.75, 1)
        else:
            q = p_(t, tp, 0.9)
            for side in (-1, 1):
                bx = x + side * (60 + 260 * q)
                by = 2600 - 500 * math.sin(q * math.pi) + 100 * q
                put(w, iron_boot(), bx, by, s=s * 0.75, ang=side * 400 * q, shadow=False)
    draw_theo(w, t, 810, 2800, 0.75, 'laugh' if t >= tp else 'happy', (150, 150), lift=lift_of(t, tf, 900, 1.4), boots=t < tp)
    poof(w, 810, 2750, p_(t, tp - 0.05, 0.6), size=0.8, seed=20)
    c = camlerp(t, [(BOUNDS[19], 810, 2150, 1.2), (tf, 810, 2100, 1.2), (BOUNDS[20], 810, 1700, 1.2)])
    return cam(w, *c), {}


def S21(t):
    def extra(w):
        for k, (kind, i, x, s) in enumerate(TOWN):
            put(w, folk(kind, i), [300, 560, 1060, 1320][k], 1500 + 60 * (k % 2) + 30 * math.sin(t * 2 + k), s=s * 0.7, ang=6 * math.sin(t * 2 + k), shadow=False)
    return side_closeup(t, ls(21), 'laugh', extra=extra)


def S22(t):
    tth, th = wt(22, 'then'), wt(22, 'huge')
    w = blend_bg('day', 'dusk', p_(t, tth, 1.0))
    draw_theo(w, t, 650, 2750, 0.8, 'shock' if t >= th - 0.2 else 'laugh', (8, 8), lift=500)
    draw_bounce(w, t, 980, 2750, 0.8, 'scared' if t >= th - 0.2 else 'laugh', lift=700)
    # dark shape in the clouds
    q = p_(t, th - 0.3, 0.8)
    if q > 0:
        put(w, flat(anchor().split()[3], (40, 35, 60)), 1200, 520, s=1.3, alpha=0.7 * q, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[21], 810, 2000, 1.25), (th - 0.2, 810, 1900, 1.25), (BOUNDS[22], 1050, 900, 1.3)])
    return vig(cam(w, *c), 0.6 * q), {}


def S23(t):
    w = bg_town('dusk').copy()
    tt, tf = wt(23, 'ten'), wt(23, 'falling')
    grow = 1.0 + 1.6 * ease_out_back(p_(t, tt, 0.6))
    fall = 900 * ease_io(p_(t, tf, 1.8))
    put(w, anchor(), 810, 300 + fall + 100 * grow, s=0.9 * grow, ang=4 * math.sin(t * 2), shadow=False, anchor='c')
    for k, x in enumerate((300, 600, 1000, 1350)):
        put(w, folk(*TOWN[k][:2]), x, 2700, s=0.55)
    c = camlerp(t, [(BOUNDS[22], 810, 1500, 1.15), (BOUNDS[23], 810, 1650, 1.1)])
    fx = {}
    if t >= le(23) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c, shake=0.15 if t > tf else 0, t=t), 0.8), fx


def CARD(t): return card_scene(t)


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'laugh'), 'tickle', 0.4)); a((wt(1, 'float'), 'whoosh', 0.5)); a((wt(1, 'float'), 'sparkle', 0.4))
    a((wt(2, 'giggle'), 'pop', 0.5)); a((wt(2, 'belly'), 'whoosh', 0.6)); a((wt(2, 'rooftops'), 'cheer', 0.3))
    a((wt(3, 'Bounce'), 'sparkle', 0.5)); a((wt(3, 'laughs'), 'tickle', 0.5)); a((wt(3, 'laughs'), 'whoosh', 0.4))
    for i in (4, 7, 21):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(5, 'laughed'), 'whoosh', 0.5)); a((wt(5, 'ceiling'), 'pop', 0.6))
    a((wt(6, 'floated'), 'whoosh', 0.6))
    a((wt(8, 'cake'), 'pop', 0.6)); a((wt(8, 'cake'), 'cheer', 0.35))
    a((wt(9, 'Best'), 'cheer', 0.45))
    a((wt(10, 'heavy'), 'rumble', 0.6))
    for k in range(4):
        a((wt(11, 'stomped') + k * 0.45, 'boom', 0.35))
    a((wt(11, 'anchor'), 'stinger', 0.55))
    a((wt(12, 'ground'), 'boom', 0.6))
    for k in range(3):
        a((wt(13, 'Clunk', k), 'boom', 0.5))
    a((wt(14, 'laughed'), 'trombone', 0.3))
    a((wt(16, 'tiniest'), 'sparkle', 0.5)); a((wt(16, 'Bounce'), 'stinger', 0.45))
    a((wt(18, 'down'), 'trombone', 0.45))
    a((wt(19, 'snorted'), 'tickle', 0.5)); a((wt(19, 'kids'), 'cheer', 0.3)); a((wt(19, 'bigger'), 'rumble', 0.4))
    a((wt(20, 'popped'), 'pop', 0.7)); a((wt(20, 'popped') + 0.12, 'pop', 0.6)); a((wt(20, 'floated'), 'whoosh', 0.6)); a((wt(20, 'floated'), 'cheer', 0.4))
    a((wt(22, 'huge'), 'stinger', 0.6))
    a((wt(23, 'ten'), 'rumble', 0.6)); a((wt(23, 'falling'), 'wind', 0.5))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    mutes = []
    return E_, mutes


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
