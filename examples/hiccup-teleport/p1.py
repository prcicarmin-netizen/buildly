"""Part one: every time you hiccup, you teleport."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *


def S1(t):
    w = bg_town('day').copy()
    th, tt = wt(1, 'hiccup'), wt(1, 'teleport')
    if t < tt:
        put(w, kid(1), 480, 2700 - hic_bump(t, th), s=1.0)
        hic_text(w, 600, 1700, t, th)
    else:
        put(w, kid(1), 1180, 2500, s=0.75)
    teleport_fx(w, 480, 2300, t, tt, seed=1)
    teleport_fx(w, 1180, 2200, t, tt, 0.6, seed=2)
    c = camlerp(t, [(0, 600, 2300, 1.9), (tt - 0.1, 600, 2300, 1.9), (tt + 0.5, 900, 1950, 1.3), (BOUNDS[1], 900, 1950, 1.3)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    th, tp = wt(2, 'hiccup'), wt(2, 'poof')
    if t < tp:
        put(w, kid(2), 810, 2750 - hic_bump(t, th), s=1.0)
        hic_text(w, 950, 1750, t, th)
    else:
        # somewhere else: on a far rooftop
        put(w, kid(2), 1100, 1560 + 10 * math.sin(t * 8), s=0.32, shadow=False)
        sparkles(w, 1100, 1450, p_(t, tp, 1.0), spread=120, seed=3, size=0.5)
        qmark(w, 810, 2300, 0.8, p_(t, tp + 0.3, 0.4))
    teleport_fx(w, 810, 2350, t, tp, seed=3)
    c = camlerp(t, [(BOUNDS[1], 810, 2100, 1.4), (tp, 810, 2100, 1.4), (tp + 0.6, 950, 1900, 1.1), (BOUNDS[2], 950, 1900, 1.1)])
    return cam(w, *c), {}


def S3(t):
    w = bg_town('day').copy()
    ti, tz, ts = wt(3, 'Ivy'), wt(3, 'Zoom'), wt(3, 'slowest')
    wave = 140 + 25 * math.sin(t * 9) if ti <= t < tz else 8
    draw_ivy(w, t, 560, 2780, 1.0, 'happy', (8, wave))
    q = p_(t, tz - 0.1, 0.4)
    if q > 0:
        crawl = 30 * p_(t, ts, 3.0)
        draw_zoom(w, t, 1180 + crawl, 2780, 0.85 * ease_out_back(q), 'happy')
    sparkles(w, 1180, 2400, p_(t, tz, 1.0), spread=220, seed=3)
    c = camlerp(t, [(BOUNDS[2], 760, 2050, 1.35), (tz - 0.2, 760, 2050, 1.35), (tz + 0.3, 880, 2200, 1.5), (BOUNDS[3], 900, 2200, 1.55)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'cheer', True)


def S5(t):
    w = bg_kitchen().copy()
    th, tl, tf = wt(5, 'hiccupped'), wt(5, 'landed'), wt(5, 'fridge')
    paste(w, rrect(700, 60, 24, (190, 130, 90), bevel=20, spec=0.3), 450, 2350)  # table
    for dx in (-280, 280):
        paste(w, rrect(50, 420, 18, (160, 105, 70), bevel=12), 450 + dx, 2590)
    put(w, kid(0), 1700, 3000)  # nothing (off screen)
    put(w, fridge(), 1200, 2780, s=1.1)
    paste(w, ellipse(260, 60, (250, 250, 250), bevel=20, spec=0.8), 450, 2310)  # plate
    paste(w, ellipse(160, 50, (255, 210, 90), bevel=20, spec=0.6), 450, 2290)  # pancake
    if t < tl:
        draw_ivy(w, t, 450, 2800 - hic_bump(t, th), 0.95, 'hic' if th <= t < th + 0.4 else 'happy', (8, 8))
        hic_text(w, 600, 1700, t, th)
    else:
        # tiny Ivy on the middle shelf, shivering
        sh = 6 * math.sin(t * 40)
        draw_ivy(w, t, 1130 + sh, 2780 - 1.1 * 650 + 2, 0.33, 'shock', (8, 8), shadow=False)
        w2 = Image.new('RGBA', w.size, (0, 0, 0, 0))
        put(w2, ellipse(700, 1200, (170, 220, 255)), 1150, 2800, shadow=False, alpha=0.18 * p_(t, tf, 0.5))
        w.alpha_composite(w2)
    teleport_fx(w, 450, 2300, t, tl, seed=5)
    teleport_fx(w, 1130, 2000, t, tl, 0.5, seed=6)
    sparkles(w, 1130, 1950, p_(t, tf, 1.0), spread=200, seed=7, size=0.6)
    c = camlerp(t, [(BOUNDS[4], 810, 2100, 1.3), (tl, 810, 2100, 1.3), (tf, 1130, 2000, 2.2), (BOUNDS[5], 1130, 2000, 2.3)])
    return cam(w, *c), {}


def S6(t):
    w = bg_class().copy()
    th, tl, thd = wt(6, 'hiccupped'), wt(6, 'landed'), wt(6, 'head')
    tx, ty = 1150, 2700
    put(w, teacher(), tx, ty, s=1.0)
    paste(w, rrect(700, 60, 20, (170, 110, 70), bevel=16), 420, 2400)
    if t < tl:
        draw_ivy(w, t, 420, 2750 - hic_bump(t, th), 0.75, 'hic' if th <= t < th + 0.4 else 'happy', (8, 8))
        paste(w, rrect(700, 300, 30, (190, 125, 80), bevel=20), 420, 2560)
        hic_text(w, 520, 1850, t, th, 0.8)
    else:
        paste(w, rrect(700, 300, 30, (190, 125, 80), bevel=20), 420, 2560)
        wob = 6 * math.sin(t * 7)
        draw_ivy(w, t, tx + wob, ty - 1080, 0.42, 'shock' if t < thd + 0.6 else 'happy', (130, 130), shadow=False, tilt=wob)
        qmark(w, tx - 330, ty - 900, 0.7, p_(t, thd, 0.4))
    teleport_fx(w, 420, 2300, t, tl, seed=8)
    teleport_fx(w, tx, ty - 1300, t, tl, 0.5, seed=9)
    c = camlerp(t, [(BOUNDS[5], 760, 2050, 1.25), (tl, 760, 2050, 1.25), (thd, 1100, 1750, 1.5), (BOUNDS[6], 1100, 1750, 1.55)])
    return cam(w, *c), {}


def S7(t): return side_closeup(t, ls(7), 'cheer', True)


def S8(t):
    w = bg_park().copy()
    th, tl, tb2 = wt(8, 'hiccupped'), wt(8, 'landed'), wt(8, 'bird', 1)
    tb1 = wt(8, 'bird', 0)
    nx, ny = 1120, 1250
    put(w, nest(), nx, ny, s=1.0, shadow=False)
    if t < tl:
        draw_ivy(w, t, 450, 2800 - hic_bump(t, th), 0.95, 'hic' if th <= t < th + 0.4 else 'happy', (8, 8))
        hic_text(w, 560, 1700, t, th)
    else:
        draw_ivy(w, t, nx - 40, ny + 40, 0.42, 'shock' if t < tb1 + 0.5 else 'scared', (8, 8), shadow=False)
    put(w, nest_front(), nx, ny + 20, s=1.0, shadow=False)
    if t >= tb2 - 0.6:
        q = ease_out(p_(t, tb2 - 0.6, 0.6))
        bx, by = lerp(1800, nx + 250, q), lerp(700, ny - 180, q)
        flap = 0 if q >= 1 else 40 * math.sin(t * 30)
        if q >= 1:
            by += -abs(math.sin((t - tb2) * 10)) * 30
        put(w, flipx(bird(True, flap)), bx, by, s=0.7, shadow=False)
        if q >= 1:
            qmark(w, nx + 330, ny - 600, 0.0, 0)
    teleport_fx(w, 450, 2300, t, tl, seed=10)
    teleport_fx(w, nx, ny - 200, t, tl, 0.5, seed=11)
    c = camlerp(t, [(BOUNDS[7], 810, 2050, 1.2), (tl, 810, 2050, 1.2), (tl + 0.6, 1150, 1250, 1.8), (BOUNDS[8], 1180, 1200, 1.9)])
    return cam(w, *c, shake=0.15 if t > tb2 else 0, t=t), {}


def S9(t):
    w = bg_town('day').copy()
    tz, tf = wt(9, 'Zoom'), wt(9, 'fast')
    th = wt(9, 'only')
    if t < th:
        draw_ivy(w, t, 600, 2780 - hic_bump(t, th - 0.4), 1.0, 'happy', (8, 8))
        draw_zoom(w, t, 600, 2780 - 1.0 * 1180, 0.3, 'happy', shadow=False)
    else:
        draw_ivy(w, t, 1050, 2600, 0.85, 'happy', (150, 150))
        draw_zoom(w, t, 1050, 2600 - 0.85 * 1180, 0.28, 'cheer', t >= tf, shadow=False)
    teleport_fx(w, 600, 2100, t, th, seed=12)
    teleport_fx(w, 1050, 2000, t, th, 0.6, seed=13)
    c = camlerp(t, [(BOUNDS[8], 650, 1900, 1.4), (th, 650, 1900, 1.4), (tf, 1050, 1990, 2.0), (BOUNDS[9], 1050, 1990, 2.05)])
    fx = {'wind': 1.0} if t >= tf else {}
    return cam(w, *c), fx


def S10(t):
    w = bg_town('gray').copy()
    ts = wt(10, 'someone')
    q = ease_io(p_(t, ts - 0.2, 0.9))
    tip = abs(math.sin(t * 5)) * 20
    draw_boo(w, t, lerp(1900, 1170, q), 2560 - tip, 0.7, 'grin', 'down')
    draw_ivy(w, t, 600, 2620, 0.95, 'happy', (8, 8))
    draw_zoom(w, t, 600, 2620 - 0.95 * 1180, 0.28, 'happy', shadow=False)
    c = camlerp(t, [(BOUNDS[9], 800, 2000, 1.3), (ts, 800, 2000, 1.3), (BOUNDS[10], 950, 1750, 1.15)])
    return vig(cam(w, *c), 0.4 + 0.5 * q), {}


def S11(t):
    w = bg_town('gray').copy()
    tb, tc, tbus = wt(11, 'Boo', 0), wt(11, 'Captain'), wt(11, 'bus')
    if t >= tbus - 0.3:
        put(w, citybus(False, None), lerp(2400, 1250, ease_out(p_(t, tbus - 0.3, 0.8))), 2300, s=0.9)
    boo_f = 'boo' if t < tc - 0.2 else 'grump'
    arms = 'up' if t < tc - 0.2 else 'down'
    draw_boo(w, t, 1150, 2800, 0.9, boo_f, arms)
    jump = 200 * math.sin(clamp01((t - tb) / 0.5) * math.pi)
    draw_ivy(w, t, 450, 2830 - jump, 0.8, 'shock' if t >= tb else 'happy', (150, 150) if tb <= t < tb + 0.8 else (8, 8))
    draw_zoom(w, t, 450, 2830 - jump - 0.8 * 1180 - 60 * math.sin(clamp01((t - tb) / 0.5) * math.pi), 0.25, 'scared', shadow=False)
    shockwave(w, 1150, 1050, p_(t, tb, 0.7), 900)
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.15), (tc, 810, 2000, 1.15), (tc + 0.6, 1100, 1250, 1.6), (BOUNDS[11], 1100, 1200, 1.6)])
    return vig(cam(w, *c, shake=0.4 if tb <= t < tb + 0.4 else 0, t=t), 0.6), {}


def S12(t):
    w = blurred('gray').copy()
    ts, tst = wt(12, 'scared'), wt(12, 'stopped')
    face = 'hic' if t < ts else ('shock' if t < tst else 'sad')
    th = BOUNDS[11] + 0.3
    draw_ivy(w, t, 810, 2900 - hic_bump(t, th) - (hic_bump(t, ts - 0.5) if t < ts else 0), 1.3, face, (8, 8), shadow=False)
    hic_text(w, 1050, 1600, t, th)
    if t >= tst:
        qmark(w, 1250, 1500, 0.6, p_(t, tst, 0.4))
    c = camlerp(t, [(BOUNDS[11], 810, 1950, 1.6), (BOUNDS[12], 810, 1850, 1.8)])
    return vig(cam(w, *c), 0.5), {}


def S13(t):
    w = bg_town('gray').copy()
    tn = wt(13, 'no', 1)
    strain = BOUNDS[12] + 0.2 <= t < tn
    sq = (1 + 0.04 * math.sin(t * 30), 1) if strain else (1, 1)
    draw_ivy(w, t, 700, 2620, 1.0, 'hic' if strain else 'sad', (8, 8), sq=sq)
    draw_zoom(w, t, 1200, 2620, 0.7, 'sad' if t >= tn else 'scared')
    c = camlerp(t, [(BOUNDS[12], 900, 2050, 1.3), (BOUNDS[13], 850, 2000, 1.45)])
    return vig(desat(cam(w, *c), 0.3 * p_(t, tn, 0.5)), 0.5), {}


def S14(t):
    w = bg_town('gray').copy()
    tb, tm, tp = wt(14, 'baker'), wt(14, 'mayor'), wt(14, 'pigeons')
    for (x, tt, kind) in [(300, tb, 'baker'), (810, tm, 'mayor'), (1330, tp, 'pig')]:
        j = 160 * math.sin(clamp01((t - tt) / 0.5) * math.pi)
        if kind == 'baker':
            put(w, baker(), x, 2620 - j, s=0.85)
        elif kind == 'mayor':
            put(w, mayor(), x, 2620 - j, s=1.15)
        else:
            for k in range(3):
                if t < tt:
                    put(w, pigeon(0), x - 150 + k * 150, 2620, s=0.45)
                else:
                    q = p_(t, tt + k * 0.08, 1.2)
                    put(w, pigeon(40 * math.sin(t * 30 + k)), x - 150 + k * 150 + 300 * q, 2620 - 1300 * q, s=0.45, shadow=False)
    # Captain Boo pops up behind whoever is next
    if t < tm - 0.15:
        bx, bt = 300 + 250, tb
    elif t < tp - 0.15:
        bx, bt = 810 + 280, tm
    else:
        bx, bt = 1330 - 380, tp
    act = bt <= t < bt + 0.6
    draw_boo(w, t, bx, 2560, 0.6, 'boo' if act else 'grin', 'up' if act else 'down')
    cx = 300 if t < tm - 0.3 else (810 if t < tp - 0.3 else 1250)
    c = camlerp(t, [(BOUNDS[13], 400, 2150, 1.5), (tm - 0.3, 400, 2150, 1.5), (tm, 810, 2150, 1.5), (tp - 0.3, 810, 2150, 1.5), (tp, 1220, 2150, 1.5), (BOUNDS[14], 1220, 2100, 1.45)])
    return vig(cam(w, *c), 0.5), {}


def S15(t):
    w = bg_town('gray').copy()
    tn, tb = wt(15, 'nobody'), wt(15, 'bus')
    for k, x in enumerate([200, 420, 640]):
        put(w, kid(k), x, 2780, s=0.7)
    q = ease_out(p_(t, tb - 0.8, 1.0))
    put(w, citybus(True, 'grin', 1), lerp(2600, 1150, q), 2600, s=0.85)
    c = camlerp(t, [(BOUNDS[14], 600, 2150, 1.3), (tb - 0.8, 600, 2150, 1.3), (BOUNDS[15], 900, 2150, 1.15)])
    return vig(cam(w, *c), 0.5), {}


def S16(t): return side_closeup(t, ls(16), 'scared', False, bg='gray', confetti=False, gray=0.4)


def S17(t):
    w = bg_town('day').copy()
    ti, tb, tl = wt(17, 'idea'), wt(17, 'Bubbles'), wt(17, 'Lots')
    draw_ivy(w, t, 500, 2800, 1.0, 'happy' if t >= ti else 'sad', (8, 150) if ti <= t < tb else (8, 8))
    sparkles(w, 500, 1500, p_(t, ti, 1.0), spread=250, seed=17)
    cols = [(120, 220, 140), (255, 160, 80), (240, 110, 170), (130, 180, 255), (250, 220, 90), (180, 130, 255)]
    for k in range(6):
        tk = tb if k == 0 else tl + (k - 1) * 0.22
        q = p_(t, tk, 0.3)
        if q > 0:
            put(w, soda(cols[k]), 880 + (k % 3) * 230, 2800 - (k // 3) * 0, s=0.9 * ease_out_back(q) * (1 if k < 3 else 0.8), shadow=True) if k < 3 else put(w, soda(cols[k]), 990 + (k - 3) * 230, 2550, s=0.75 * ease_out_back(q), shadow=False)
    c = camlerp(t, [(BOUNDS[16], 650, 2000, 1.4), (tb, 650, 2000, 1.4), (BOUNDS[17], 900, 2150, 1.3)])
    return cam(w, *c), {}


def S18(t):
    w = bg_town('day').copy()
    td, tb = wt(18, 'drank'), wt(18, 'biggest')
    swell = 0.12 * p_(t, td, tb - td)
    gone = p_(t, td, 0.8)
    cols = [(120, 220, 140), (255, 160, 80), (240, 110, 170)]
    for k in range(3):
        if gone < 1:
            put(w, soda(cols[k]), 1000 + k * 200, 2800, s=0.8 * (1 - gone))
    big = tb <= t
    jolt = hic_bump(t, tb, 0.5) * 2.5
    draw_ivy(w, t, 600, 2800 - jolt, 1.0, 'hic' if big else ('happy' if t < td else 'calm'), (150, 150) if big else (8, 8), sq=(1 + swell, 1 + swell * 0.4))
    if big:
        shockwave(w, 600, 1900, p_(t, tb, 0.8), 1300)
        hic_text(w, 800, 1600, t, tb, 1.8)
    c = camlerp(t, [(BOUNDS[17], 750, 2050, 1.35), (tb, 650, 2000, 1.6), (BOUNDS[18], 650, 2000, 1.45)])
    return cam(w, *c, shake=0.5 if tb <= t < tb + 0.5 else 0, t=t), ({'flash': 0.6 * (1 - p_(t, tb, 0.3))} if tb <= t < tb + 0.3 else {})


def S19(t):
    w = bg_town('day').copy()
    tp, tr = wt(19, 'Poof'), wt(19, 'roof') if False else wt(19, 'bus')
    bx, byb, s = 810, 2750, 1.0
    put(w, citybus(True, 'shock' if t >= tp + 0.4 else 'grin', 2), bx, byb, s=s)
    ry = byb - BUS_ROOF * s
    if t >= tp:
        draw_ivy(w, t, bx - 150, ry, 0.6, 'happy', (150, 150) if t >= tr else (8, 8), shadow=False)
        draw_zoom(w, t, bx - 150, ry - 0.6 * 1180, 0.18, 'cheer', True, shadow=False)
    teleport_fx(w, bx - 150, ry - 400, t, tp, 0.7, seed=19)
    c = camlerp(t, [(BOUNDS[18], 810, 2200, 1.2), (tp + 0.3, 810, 2200, 1.2), (BOUNDS[19], 750, 1900, 1.35)])
    return cam(w, *c), ({'confetti': tp} if t >= tp else {})


def S20(t): return side_closeup(t, ls(20), 'cheer', True)


def S21(t):
    w = bg_town('day').copy()
    tl, ts = wt(21, 'looked'), wt(21, 'scary')
    draw_boo(w, t, 810, 3300, 1.25, 'grin' if t >= ts else ('shock' if t >= tl else 'grump'))
    c = camlerp(t, [(BOUNDS[20], 810, 1500, 1.15), (tl, 810, 1300, 1.3), (BOUNDS[21], 810, 1150, 1.8)])
    return vig(cam(w, *c), 0.4 + 0.5 * p_(t, ts, 0.6)), {}


def S22(t):
    w = bg_town('day').copy()
    tg, tt = wt(22, 'gas'), wt(22, 'took')
    q = p_(t, tt, 2.5)
    bx = 810 + 1800 * q * q
    byb, s = 2750, 1.0
    bounce = 10 * math.sin(t * 25) if t >= tg else 0
    put(w, citybus(True, 'grin', 2), bx, byb + bounce, s=s)
    ry = byb - BUS_ROOF * s + bounce
    lean = -12 * p_(t, tt, 0.3)
    draw_ivy(w, t, bx - 150, ry, 0.6, 'shock' if t >= tg else 'happy', (150, 150), shadow=False, tilt=lean)
    draw_zoom(w, t, bx - 150, ry - 0.6 * 1180, 0.18, 'scared', True, shadow=False)
    c = camlerp(t, [(BOUNDS[21], 810, 2200, 1.2), (tt, 810, 2200, 1.2), (tt + 2.0, 1300, 2200, 1.2), (BOUNDS[22], 1300, 2200, 1.2)])
    fx = {'wind': 1.0} if t >= tt else {}
    if t >= le(22) + 0.6:
        fx['black'] = 1.0
    return cam(w, *c, shake=0.2 if t >= tg else 0, t=t), fx


def CARD(t): return card_scene(t)


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'hiccup'), 'pop', 0.45)); a((wt(1, 'teleport'), 'poof', 0.55)); a((wt(1, 'teleport'), 'sparkle', 0.4))
    a((wt(2, 'hiccup'), 'pop', 0.45)); a((wt(2, 'poof'), 'poof', 0.6)); a((wt(2, 'poof') + 0.05, 'whoosh', 0.4))
    a((wt(3, 'Zoom'), 'sparkle', 0.5))
    for i in (4, 7, 20):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(5, 'hiccupped'), 'pop', 0.5)); a((wt(5, 'landed'), 'poof', 0.6)); a((wt(5, 'fridge'), 'sparkle', 0.4))
    a((wt(6, 'hiccupped'), 'pop', 0.5)); a((wt(6, 'landed'), 'poof', 0.6)); a((wt(6, 'head'), 'boom', 0.3))
    a((wt(8, 'hiccupped'), 'pop', 0.5)); a((wt(8, 'landed'), 'poof', 0.6)); a((wt(8, 'bird', 1) - 0.6, 'whoosh', 0.5)); a((wt(8, 'happy'), 'trombone', 0.35))
    a((wt(9, 'only') - 0.4, 'pop', 0.45)); a((wt(9, 'only'), 'poof', 0.5)); a((wt(9, 'fast'), 'whoosh', 0.55)); a((wt(9, 'fast'), 'wind', 0.35))
    a((wt(10, 'someone'), 'stinger', 0.45))
    for k in range(3):
        a((wt(10, 'crept') + k * 0.35, 'tick', 0.3))
    a((wt(11, 'Boo', 0), 'boom', 0.6)); a((wt(11, 'Boo', 0), 'stinger', 0.4)); a((wt(11, 'bus'), 'rumble', 0.4))
    a((ls(12) + 0.1, 'pop', 0.4)); a((wt(12, 'stopped'), 'trombone', 0.4))
    a((wt(13, 'no', 1), 'trombone', 0.35))
    a((wt(14, 'baker'), 'boom', 0.45)); a((wt(14, 'mayor'), 'boom', 0.45)); a((wt(14, 'pigeons'), 'boom', 0.45)); a((wt(14, 'pigeons') + 0.1, 'whoosh', 0.45))
    a((wt(15, 'bus') - 0.8, 'rumble', 0.45))
    a((wt(17, 'idea'), 'sparkle', 0.55)); a((wt(17, 'Bubbles'), 'pop', 0.5))
    for k in range(5):
        a((wt(17, 'Lots') + k * 0.22, 'pop', 0.4))
    a((wt(18, 'drank'), 'munch', 0.5)); a((wt(18, 'biggest'), 'boom', 0.6)); a((wt(18, 'biggest'), 'poof', 0.6))
    a((wt(19, 'Poof'), 'poof', 0.6)); a((wt(19, 'Poof'), 'cheer', 0.35))
    a((wt(21, 'scary'), 'stinger', 0.55))
    a((wt(22, 'gas'), 'rumble', 0.6)); a((wt(22, 'took'), 'whoosh', 0.6)); a((wt(22, 'took') + 0.2, 'wind', 0.4))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
