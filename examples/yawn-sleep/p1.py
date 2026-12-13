"""Part one: when you yawn, everyone around you falls asleep."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *


def yawn_face(t, ty, d=1.2, base='happy'):
    return 'yawn' if ty <= t < ty + d else base


def S1(t):
    w = bg_town('day').copy()
    ty, ta = wt(1, 'yawn'), wt(1, 'asleep')
    yawn_wave(w, 810, 2000, t, ty + 0.2)
    folk(w, t, 250, 2600, 0.62, 'mom', ta, seed=1, lean=1)
    folk(w, t, 1380, 2600, 0.62, 'baker', ta + 0.1, seed=2, lean=-1)
    folk(w, t, 420, 2850, 0.8, 0, ta + 0.2, seed=3, lean=1)
    folk(w, t, 1220, 2860, 0.8, 3, ta + 0.25, seed=4, lean=-1)
    draw_mia(w, t, 810, 2650, 0.95, yawn_face(t, ty, 1.6), (8, 150) if ty <= t < ty + 1.6 else (8, 8))
    c = camlerp(t, [(0, 810, 1900, 1.7), (ty, 810, 1900, 1.7), (ta, 810, 2100, 1.15), (BOUNDS[1], 810, 2150, 1.1)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tm, tf, tn = wt(2, 'Mia'), wt(2, 'Fluff'), wt(2, 'never')
    wave = 140 + 25 * math.sin(t * 9) if tm <= t < tf else 8
    draw_mia(w, t, 560, 2780, 1.0, 'happy', (8, wave))
    q = p_(t, tf - 0.1, 0.4)
    if q > 0:
        hop = 60 * abs(math.sin(t * 5)) if t < tn else 0
        draw_fluff(w, t, 1180, 2780, 0.95 * ease_out_back(q), 'shock' if t >= tn else 'happy', hop=hop)
    sparkles(w, 1180, 2350, p_(t, tf, 1.0), spread=220, seed=3)
    sparkles(w, 1180, 2300, p_(t, tn, 1.0), spread=260, seed=4)
    c = camlerp(t, [(BOUNDS[1], 760, 2050, 1.35), (tf - 0.2, 760, 2050, 1.35), (tn, 1000, 2250, 1.55), (BOUNDS[2], 1050, 2250, 1.7)])
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'cheer', 'day')


def S4(t):
    w = bg_class().copy()
    paste(w, board(), 1050, 920)
    ty, ta, tb = wt(4, 'yawned'), wt(4, 'asleep'), wt(4, 'board')
    yawn_wave(w, 380, 1950, t, ty + 0.2, 1100)
    # teacher by the board slumps onto it
    q = ease_out(p_(t, ta, 0.5))
    put(w, adult('teacher', t >= ta), 1050, 2350, s=1.0, ang=-18 * q, shadow=True)
    if t >= ta:
        zzz(w, 1200, 1100, t, ta + 0.2, 1.0, seed=1)
    # Mia at her desk in front
    draw_mia(w, t, 380, 2760, 0.95, yawn_face(t, ty), (8, 150) if ty <= t < ty + 1.2 else (8, 8))
    paste(w, rrect(700, 300, 30, (190, 125, 80), bevel=20), 380, 2690)
    c = camlerp(t, [(BOUNDS[3], 500, 2050, 1.4), (ty + 0.3, 500, 2050, 1.4), (ta, 950, 1600, 1.35), (BOUNDS[4], 1000, 1550, 1.45)])
    return cam(w, *c, lift=0.08), {}


def S5(t):
    w = bg_kitchen().copy()
    ty, ts, tsp = wt(5, 'yawned'), wt(5, 'snored'), wt(5, 'soup')
    yawn_wave(w, 330, 2000, t, ty + 0.2, 1100)
    put(w, soup_pot(False), 1050, 2510, s=1.0, shadow=False)
    q = ease_io(p_(t, ts, 0.7))
    put(w, adult('cook', t >= ts), 1050 - 40 * q, 2550 + 600 * q, s=1.0, ang=-10 * q)
    paste(w, rrect(1800, 440, 40, (180, 125, 85), bevel=30, spec=0.3), 810, 2700)
    paste(w, rrect(1800, 50, 20, (150, 100, 65), bevel=14), 810, 2500)
    put(w, soup_pot(True), 1050, 2510, s=1.0, shadow=False)
    if t >= tsp:
        spray(w, 1050, 2150, -1, p_(t, tsp, 0.6), size=0.7, seed=4)
        spray(w, 1050, 2150, 1, p_(t, tsp, 0.6), size=0.7, seed=5)
        zzz(w, 1200, 1900, t, tsp + 0.2, 1.0, seed=3)
        for k in range(3):
            qb = ((t - tsp) * 0.8 + k / 3) % 1
            put(w, ellipse(50, 50, (255, 230, 150), bevel=10, spec=0.9), 900 + k * 110, 2160 - 160 * qb, s=1, alpha=1 - qb, shadow=False, anchor='c')
    draw_mia(w, t, 330, 2860, 0.95, yawn_face(t, ty), (8, 150) if ty <= t < ty + 1.2 else (8, 8))
    c = camlerp(t, [(BOUNDS[4], 600, 2050, 1.3), (ty + 0.4, 600, 2050, 1.3), (ts, 1000, 2000, 1.6), (BOUNDS[5], 1030, 2000, 1.7)])
    return cam(w, *c, lift=0.08), {}


def S6(t): return side_closeup(t, ls(6), 'cheer', 'kitchen')


def S7(t):
    w = bg_park().copy()
    ty, ta, tj = wt(7, 'yawned'), wt(7, 'asleep'), wt(7, 'jump')
    yawn_wave(w, 500, 2000, t, ty + 0.2, 1100)
    # dog bounces until he falls asleep mid-air and just hangs there
    h0 = 520 * abs(math.sin((min(t, ta) - BOUNDS[6]) * 2.6))
    h = h0 if t < ta else lerp(h0, 480, ease_out(p_(t, ta, 0.4)))
    asleep = t >= ta
    dx, dy = 880, 2700 - h
    put(w, dog(asleep), dx, dy, s=1.0, shadow=False)
    if asleep:
        zzz(w, dx + 200, dy - 420, t, ta + 0.2, 0.9, seed=5)
    qmark(w, 560, 1600, 0.7, p_(t, tj, 0.4))
    draw_mia(w, t, 500, 2700, 0.9, yawn_face(t, ty) if t < tj else 'shock', (8, 150) if ty <= t < ty + 1.2 else (8, 8))
    c = camlerp(t, [(BOUNDS[6], 700, 2100, 1.25), (ta, 750, 2100, 1.25), (ta + 0.6, 800, 2050, 1.45), (BOUNDS[7], 800, 2050, 1.5)])
    return cam(w, *c), {}


def S8(t):
    w = bg_town('day').copy()
    tb, tp, tt = wt(8, 'Babies'), wt(8, 'Parents'), wt(8, 'Teachers')
    draw_mia(w, t, 640, 2650, 0.85, 'proud' if t < tt + 0.5 else 'nervous', (8, 8))
    qb = p_(t, tb - 0.1, 0.35)
    if qb > 0:
        from base_cast import baby
        put(w, baby('happy'), 250, 2550, s=0.9 * ease_out_back(qb))
        hearts(w, 250, 2150, p_(t, tb, 1.4), seed=1)
    qp = p_(t, tp - 0.1, 0.35)
    if qp > 0:
        put(w, adult('mom', False), 1060, 2640, s=0.85 * ease_out_back(qp))
        hearts(w, 1060, 1800, p_(t, tp, 1.4), seed=2)
    qt = p_(t, tt - 0.1, 0.4)
    if qt > 0:
        x = lerp(2000, 1420, ease_out(qt))
        put(w, adult('teacher', False, 'grump'), x, 2680, s=0.9)
        twitch = 8 * math.sin(t * 40) if t > tt + 0.5 else 0
    c = camlerp(t, [(BOUNDS[7], 810, 2100, 1.2), (tt, 810, 2100, 1.2), (tt + 0.6, 1050, 2000, 1.35), (BOUNDS[8], 1060, 2000, 1.4)])
    return cam(w, *c, shake=0.05 if t > tt + 0.6 else 0, t=t), {}


def S9(t):
    w = bg_night().copy()
    tc, tw = wt(9, 'clang'), wt(9, 'woke')
    put(w, moon_spr(False), 1250, 700, s=0.8, shadow=False)
    for i, (x, kind, s) in enumerate([(300, 'mom', 0.62), (1350, 'mayor', 0.62), (560, 1, 0.75), (1100, 2, 0.75)]):
        awake = t >= tc
        yb = 2620 if s < 0.7 else 2800
        jump = 180 * math.sin(p_(t, tc, 0.5) * math.pi)
        folk(w, t, x, yb - jump, s, kind, None if awake else BOUNDS[8] - 5, seed=i, face='shock', zz=not awake)
    shockwave(w, 810, 1500, p_(t, tc, 0.9), maxr=1600)
    big_word(w, 'clang!', 810, 1300, p_(t, tc, 1.6), 230, (255, 210, 80), rot=-8)
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.15), (tc, 810, 2000, 1.15), (BOUNDS[9], 810, 2050, 1.25)])
    return cam(w, *c, shake=0.4 * (1 - p_(t, tc, 1.0)) if t >= tc else 0, t=t), {}


def S10(t):
    w = bg_night().copy()
    tm, ta = wt(10, 'Mister'), wt(10, 'alarm')
    hm = ring_hammer(t, [ta, ta + 0.6])
    if t >= ta:
        shockwave(w, 810, 600, p_(t, ta, 0.8), maxr=900)
    draw_clang(w, t, 810, 2880, 1.0, 'grin', 'down', hammer=hm)
    c = camlerp(t, [(BOUNDS[9], 810, 2300, 1.6), (tm, 810, 2300, 1.6), (tm + 0.8, 810, 1400, 1.4), (ta, 810, 1100, 1.25), (BOUNDS[10], 810, 1100, 1.25)])
    return vig(cam(w, *c), 0.45), {}


def S11(t):
    tm, tl, tn = wt(11, 'midnight'), wt(11, 'lunch'), wt(11, 'nap')
    if t < tl - 0.15:
        w = bg_night().copy(); rings = [tm]; who = ('mom', 1)
    elif t < tn - 0.15:
        w = bg_town('day').copy(); rings = [tl]; who = ('cook', 0)
    else:
        w = bg_town('dusk').copy(); rings = [tn]; who = (None, 2)
    r = rings[0]
    hm = ring_hammer(t, [r, r + 0.4])
    shockwave(w, 1050, 900, p_(t, r, 0.8), maxr=1000)
    draw_clang(w, t, 1050, 2880, 0.85, 'grin', 'down', hammer=hm)
    jump = 160 * math.sin(p_(t, r, 0.5) * math.pi)
    if who[0]:
        folk(w, t, 330, 2700 - jump, 0.62, who[0], None if t >= r else r - 9, seed=1, face='shock', zz=t < r)
    else:
        put(w, bed(False), 420, 2780, s=0.55, shadow=False)
        from base_cast import baby
        put(w, baby('angry' if t >= r else 'happy'), 380, 2600 - jump, s=0.7, shadow=False)
        put(w, bed(True), 420, 2780, s=0.55, shadow=False)
        if t < r:
            zzz(w, 450, 2250, t, r - 5, 0.6)
    c = (810, 1800, 1.15)
    return cam(w, *c, lift=0.05, shake=0.25 * (1 - p_(t, r, 0.8)) if t >= r else 0, t=t), {}


def S12(t):
    w = bg_gray().copy()
    tn, tg = wt(12, 'nobody'), wt(12, 'grumpy')
    for i, (x, kind, s, yb) in enumerate([(250, 'mom', 0.62, 2650), (1370, 'mayor', 0.62, 2650), (560, 'baker', 0.7, 2800), (1080, 'teacher', 0.7, 2800)]):
        put(w, adult(kind, False, 'grump'), x, yb, s=s)
    draw_mia(w, t, 810, 2650, 0.8, 'sad', (8, 8))
    if t >= tg:
        for k, x in enumerate((250, 1370, 560, 1080)):
            put(w, cloud(180, 90, k, (120, 120, 140)), x, 1700 + (k % 2) * 150 - 10 * math.sin(t * 3 + k), s=1, shadow=False, anchor='c')
    img = cam(w, 810, 2050, 1.1 + 0.1 * p_(t, tg, 1.0))
    return desat(img, 0.35), {}


def S13(t): return side_closeup(t, ls(13), 'worried', 'gray', confetti=False, gray=0.3)


def S14(t):
    w = bg_night().copy()
    tw, tb = wt(14, 'walked'), wt(14, 'biggest')
    q = ease_io(p_(t, tw, 1.6))
    mx = lerp(250, 620, q)
    if t >= tb:
        yawn_wave(w, lerp(250, 620, ease_io(p_(t, tw, 1.6))), 2050, t, tb + 0.1, 1800)
    draw_clang(w, t, 1200, 2880, 0.95, 'grin', 'down')
    big = tb <= t < tb + 2.0
    draw_mia(w, t, mx, 2700 - (20 * abs(math.sin(t * 8)) if tw < t < tw + 1.6 else 0), 0.9, 'yawn' if big else 'determined', (150, 150) if big else (8, 8))
    c = camlerp(t, [(BOUNDS[13], 810, 2000, 1.1), (tb, 700, 2050, 1.3), (tb + 0.5, 650, 1950, 1.6), (BOUNDS[14], 650, 1950, 1.65)])
    return cam(w, *c, shake=0.15 if big else 0, t=t), {}


def S15(t):
    w = bg_night().copy()
    ta, tc = wt(15, 'asleep'), wt(15, 'closed')
    put(w, moon_spr(t >= tc), 1180, 950, s=1.0, shadow=False)
    for i, (x, kind, s, yb) in enumerate([(250, 'mom', 0.6, 2650), (1370, 'mayor', 0.6, 2650), (560, 'baker', 0.68, 2800), (1080, 'teacher', 0.68, 2800)]):
        folk(w, t, x, yb, s, kind, BOUNDS[14] + 0.2 + i * 0.25, seed=i, lean=1 if i % 2 else -1)
    sparkles(w, 1080, 950, p_(t, tc, 1.0), spread=300, seed=8)
    c = camlerp(t, [(BOUNDS[14], 810, 2050, 1.1), (ta + 0.4, 810, 2050, 1.1), (tc - 0.3, 1150, 1050, 1.7), (BOUNDS[15], 1170, 1000, 1.9)])
    return cam(w, *c), {}


def S16(t):
    w = bg_night().copy()
    tb = wt(16, 'blink')
    draw_clang(w, t, 810, 2880 + 900, 1.25, 'grin' if t < tb - 0.2 else 'grump', 'down')
    put(w, mia('shock'), 280, 3150, s=0.8, shadow=False)
    z = 1.5 + 0.6 * ease_io(p_(t, tb - 0.3, 0.8))
    img = cam(w, 810, 1050, z)
    return vig(img, 0.5), {}


def S17(t):
    w = bg_night().copy()
    tg, tc, tn = wt(17, 'grinned'), wt(17, 'clock'), wt(17, 'neither')
    hm = ring_hammer(t, [tc, tc + 0.5, tc + 1.0])
    if t >= tc:
        for k in range(3):
            shockwave(w, 850, 650, p_(t, tc + k * 0.5, 0.8), maxr=1000)
    draw_clang(w, t, 810, 2880, 1.0, 'grin', 'up' if t >= tc else 'down', hammer=hm)
    c = camlerp(t, [(BOUNDS[16], 810, 1200, 1.5), (tc, 810, 1000, 1.25), (BOUNDS[17], 810, 950, 1.3)])
    return vig(cam(w, *c, shake=0.12 if t >= tc else 0, t=t), 0.45), {}


def S18(t):
    w = bg_night().copy()
    tj, ts = wt(18, 'jumped'), wt(18, 'stuffed')
    cx_, yb, s = 810, 2880, 0.95
    stuffed = t >= ts
    draw_clang(w, t, cx_, yb, s, 'grin' if not stuffed else 'shock', 'down', stuffed=stuffed)
    # bell tops are at ~ yb - (2600 - 300 - 650 + 400... ) in world coords; compute from sprite layout
    bell_y = yb - s * (2600 - 450)
    bell_x = cx_ + s * (40 + 265)
    if t < tj:
        draw_fluff(w, t, 1350, 2880, 0.7, 'determined' if False else 'happy')
    else:
        q = p_(t, tj, 0.9)
        x = lerp(1350, bell_x, ease_io(q))
        y = lerp(2880, bell_y - 40, ease_out(q)) - 500 * math.sin(q * math.pi)
        draw_fluff(w, t, x, y, 0.55, 'cheer' if stuffed else 'happy', shadow=False, ang=-20 * math.sin(q * math.pi * 2) if q < 1 else 0)
    if stuffed:
        poof(w, bell_x, bell_y - 60, p_(t, ts, 0.6), size=0.8, seed=3)
    c = camlerp(t, [(BOUNDS[17], 900, 1800, 1.1), (tj + 0.4, 900, 1500, 1.15), (ts, 900, 1050, 1.45), (BOUNDS[18], 900, 1050, 1.5)])
    return cam(w, *c), {}


def S19(t):
    w = bg_night().copy()
    d1, d2, dk, tc = wt(19, 'Ding', 0), wt(19, 'ding', 1), wt(19, 'dunk'), wt(19, 'cheered')
    hm = ring_hammer(t, [d1, d2, dk], 0.35)
    draw_clang(w, t, 810, 2880, 0.9, 'shock' if t >= dk else 'grin', 'down', stuffed=True, hammer=hm)
    bell_y = 2880 - 0.9 * (2600 - 450)
    bell_x = 810 + 0.9 * 305
    draw_fluff(w, t, bell_x, bell_y - 40, 0.45, 'cheer', shadow=False)
    for k, th in enumerate((d1, d2)):
        sparkles(w, 810 - 0.9 * 225, bell_y - 60, p_(t, th, 0.6), spread=200, seed=k, size=0.5)
    poof(w, 810 - 0.9 * 225, bell_y - 60, p_(t, dk, 0.7), size=0.6, seed=9)
    for i, (x, kind, s, yb) in enumerate([(200, 'mom', 0.6, 2700), (1430, 'mayor', 0.6, 2700)]):
        jump = 120 * abs(math.sin((t - tc) * 7)) if t >= tc else 0
        put(w, adult(kind, False, 'happy'), x, yb - jump, s=s)
    c = camlerp(t, [(BOUNDS[18], 820, 1100, 1.45), (dk + 0.3, 820, 1100, 1.45), (tc, 810, 1900, 1.05), (BOUNDS[19], 810, 1900, 1.05)])
    fx = {'confetti': tc} if t >= tc else {}
    return cam(w, *c), fx


def S20(t): return side_closeup(t, ls(20), 'cheer', 'night')


def S21(t):
    w = bg_night().copy()
    ty = wt(21, 'yawned')
    yawning = ty <= t < ty + 2.2
    if t >= ty:
        yawn_wave(w, 980, 900, t, ty + 0.2, 1500)
    draw_clang(w, t, 980, 2880, 0.95, 'yawn' if yawning else 'shock', 'up' if yawning else 'down', stuffed=True)
    draw_mia(w, t, 330, 2560, 0.85, 'shock' if t >= ty + 0.3 else 'happy', (8, 8))
    draw_fluff(w, t, 600, 2600, 0.55, 'shock' if t >= ty + 0.3 else 'cheer')
    c = camlerp(t, [(BOUNDS[20], 900, 1300, 1.3), (ty, 950, 1000, 1.4), (ty + 0.8, 950, 950, 1.6), (BOUNDS[21], 810, 1900, 1.1)])
    return cam(w, *c, shake=0.1 if yawning else 0, t=t), {}


def S22(t):
    w = bg_night().copy()
    tf, tn = wt(22, 'asleep'), wt(22, 'not')
    shake = 14 * math.sin(t * 30) if t >= tn else 0
    draw_fluff(w, t, 900 + shake, 2800, 0.9, 'sleep' if t >= tf else 'happy', breathe=t >= tf)
    if t >= tf:
        zzz(w, 1050, 2100, t, tf + 0.1, 1.0, seed=6)
    draw_mia(w, t, 480, 2850, 0.9, 'sad' if t >= tn else 'shock', (150, 8) if t >= tn else (8, 8))
    c = camlerp(t, [(BOUNDS[21], 760, 2100, 1.3), (tn, 760, 2100, 1.45), (BOUNDS[22], 760, 2050, 1.7)])
    fx = {}
    if t >= le(22) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c), 0.3 + 0.5 * p_(t, tn, 1.0)), fx


def CARD(t): return card_scene(t, 'night')


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'yawn') + 0.1, 'wind', 0.35)); a((wt(1, 'asleep'), 'poof', 0.35)); a((wt(1, 'asleep') + 0.3, 'tickle', 0.3))
    a((wt(2, 'Fluff'), 'sparkle', 0.5)); a((wt(2, 'never'), 'pop', 0.4))
    for i in (3, 6, 20):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(4, 'yawned') + 0.1, 'wind', 0.3)); a((wt(4, 'asleep'), 'trombone', 0.3)); a((wt(4, 'board'), 'boom', 0.25))
    a((wt(5, 'yawned') + 0.1, 'wind', 0.3)); a((wt(5, 'snored'), 'rolling', 0.3)); a((wt(5, 'soup'), 'pop', 0.55)); a((wt(5, 'soup') + 0.1, 'munch', 0.3))
    a((wt(7, 'yawned') + 0.1, 'wind', 0.3)); a((wt(7, 'asleep'), 'tick', 0.4)); a((wt(7, 'jump'), 'trombone', 0.35))
    a((wt(8, 'Babies'), 'sparkle', 0.4)); a((wt(8, 'Parents'), 'sparkle', 0.4)); a((wt(8, 'Teachers'), 'trombone', 0.35))
    a((wt(9, 'night'), 'tick', 0.25)); a((wt(9, 'clang'), 'boom', 0.6)); a((wt(9, 'clang'), 'stinger', 0.45))
    a((wt(10, 'Mister'), 'stinger', 0.45)); a((wt(10, 'alarm'), 'flash', 0.4))
    for wd in ('midnight', 'lunch', 'nap'):
        a((wt(11, wd), 'boom', 0.5)); a((wt(11, wd) + 0.05, 'flash', 0.3))
    a((wt(12, 'grumpy'), 'trombone', 0.4))
    a((wt(14, 'walked'), 'whoosh', 0.3)); a((wt(14, 'biggest'), 'wind', 0.55)); a((wt(14, 'biggest') + 0.1, 'rumble', 0.4))
    a((wt(15, 'asleep'), 'tickle', 0.3)); a((wt(15, 'closed'), 'sparkle', 0.5))
    a((wt(16, 'blink'), 'stinger', 0.5))
    a((wt(17, 'clock'), 'boom', 0.5)); a((wt(17, 'clock') + 0.5, 'boom', 0.4)); a((wt(17, 'clock') + 1.0, 'boom', 0.35))
    a((wt(18, 'jumped'), 'whoosh', 0.5)); a((wt(18, 'stuffed'), 'poof', 0.6))
    a((wt(19, 'Ding', 0), 'flash', 0.4)); a((wt(19, 'ding', 1), 'flash', 0.4)); a((wt(19, 'dunk'), 'poof', 0.5)); a((wt(19, 'cheered'), 'cheer', 0.5))
    a((wt(21, 'yawned'), 'wind', 0.5)); a((wt(21, 'yawned') + 0.2, 'rumble', 0.45))
    a((wt(22, 'asleep'), 'tickle', 0.3)); a((wt(22, 'not'), 'stinger', 0.55))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
