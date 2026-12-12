"""Part two: Captain Boo's empty bus."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *


def passing_trees(w, t, speed=1400, y=2900, s=1.3):
    for k in range(3):
        x = 2400 - ((t * speed + k * 900) % 3000)
        put(w, tree(k), x, y, s=s, shadow=False)


def roof_riders(w, t, bx, byb, s, face='shock', zm='scared', bounce=0.0, tilt=0):
    ry = byb - BUS_ROOF * s + bounce
    draw_ivy(w, t, bx - 150 * s, ry, 0.6 * s, face, (150, 150), shadow=False, tilt=tilt)
    draw_zoom(w, t, bx - 150 * s, ry - 0.6 * s * 1180, 0.18 * s, zm, True, shadow=False)


def S1(t):
    w = bg_town('day').copy()
    bounce = 10 * math.sin(t * 25)
    put(w, citybus(True, 'grin', 2), 810, 2650 + bounce, s=1.0)
    roof_riders(w, t, 810, 2650, 1.0, 'shock', 'scared', bounce, tilt=-10)
    passing_trees(w, t)
    c = camlerp(t, [(0, 760, 2050, 1.35), (BOUNDS[1], 760, 2000, 1.5)])
    return cam(w, *c, shake=0.15, t=t), {'wind': 1.0}


def S2(t):
    w = bg_town('day').copy()
    th, tt, ts = wt(2, 'hiccup'), wt(2, 'teleport'), wt(2, 'scared')
    if t < tt:
        put(w, kid(3), 480, 2650 - hic_bump(t, th), s=1.0)
        hic_text(w, 600, 1650, t, th)
    elif t < ts:
        put(w, kid(3), 1100, 2600, s=0.9)
    else:
        put(w, kid(3), 1100, 2600 - 150 * math.sin(clamp01((t - ts) / 0.5) * math.pi), s=0.9)
        draw_boo(w, t, 1400, 2560, 0.6, 'boo', 'up')
        shockwave(w, 1250, 1700, p_(t, ts, 0.6), 600)
    teleport_fx(w, 480, 2250, t, tt, seed=1)
    teleport_fx(w, 1100, 2200, t, tt, 0.6, seed=2)
    c = camlerp(t, [(BOUNDS[1], 700, 2050, 1.6), (tt, 700, 2050, 1.6), (tt + 0.5, 1000, 2050, 1.6), (BOUNDS[2], 1050, 2000, 1.55)])
    return cam(w, *c, shake=0.3 if ts <= t < ts + 0.4 else 0, t=t), {}


def S3(t):
    img, fx = side_closeup(t, ls(3), 'cheer', True, wind=1.0)
    return img, fx


def S4(t):
    w = bg_town('day').copy()
    tz, ts = wt(4, 'zoomed'), wt(4, 'sign')
    bounce = 10 * math.sin(t * 25)
    sx = lerp(2200, -500, p_(t, ts - 0.6, 2.4))
    put(w, citybus(True, 'grin', 2), 700, 2650 + bounce, s=0.9)
    roof_riders(w, t, 700, 2650, 0.9, 'shock', 'cheer', bounce, tilt=-10)
    put(w, sign_bye(), sx, 3350, s=1.5, shadow=False)
    c = camlerp(t, [(BOUNDS[3], 810, 2050, 1.25), (BOUNDS[4], 810, 2050, 1.25)])
    return cam(w, *c, shake=0.15, t=t), {'wind': 1.0}


def S5(t):
    th, tl = wt(5, 'hiccupped'), wt(5, 'landed')
    if t < tl:
        w = bg_town('day').copy()
        bounce = 10 * math.sin(t * 25)
        put(w, citybus(True, 'grin', 2), 810, 2650 + bounce, s=1.0)
        ry = 2650 - BUS_ROOF + bounce - hic_bump(t, th)
        draw_ivy(w, t, 660, ry, 0.6, 'hic' if t >= th else 'shock', (150, 150), shadow=False)
        draw_zoom(w, t, 660, ry - 0.6 * 1180, 0.18, 'scared', True, shadow=False)
        hic_text(w, 800, ry - 800, t, th)
        img = cam(w, 760, 1900, 1.5, shake=0.15, t=t)
        return img, {'wind': 1.0}
    w = bg_interior().copy()
    draw_boo(w, t, 1200, 2620, 0.6, 'shock' if t >= tl + 0.4 else 'grump')
    put(w, wheel(), 1080, 2000, s=0.75, shadow=False)
    draw_ivy(w, t, 560, 2620, 0.9, 'happy', (8, 8))
    draw_zoom(w, t, 560, 2620 - 0.9 * 1180, 0.25, 'happy', shadow=False)
    teleport_fx(w, 560, 1950, t, tl, 0.8, seed=5)
    return cam(w, 880, 2050, 1.55), {}


def interior(t, ivy_face='happy', boo_face='grump', zoom_mood='happy', boo_arms='down', ivy_arms=(8, 8), zs=0.25, mood='day'):
    w = bg_interior(mood).copy()
    draw_boo(w, t, 1200, 2620, 0.6, boo_face, boo_arms)
    put(w, wheel(), 1080, 2000, s=0.75, shadow=False)
    draw_ivy(w, t, 560, 2620, 0.9, ivy_face, ivy_arms)
    draw_zoom(w, t, 560, 2620 - 0.9 * 1180, zs, zoom_mood, shadow=False)
    return w


def S6(t):
    y0, y1, y2 = wt(6, 'yelled', 0), wt(6, 'yelled', 1), wt(6, 'yelled', 2)
    ts = wt(6, 'slowly')
    bf = 'boo' if y0 <= t < y1 else ('shock' if t >= y1 else 'grump')
    iface = 'shock' if t >= y0 else 'happy'
    iarms = (150, 150) if y1 <= t < y2 else (8, 8)
    zq = p_(t, y2, max(0.8, le(6) - y2))
    w = interior(t, iface, bf, 'boo' if t >= y2 else 'happy', 'up' if y0 <= t < y1 else 'down', iarms, zs=0.25 + 0.06 * zq)
    shockwave(w, 1200, 1520, p_(t, y0, 0.5), 500)
    shockwave(w, 560, 1670, p_(t, y1, 0.5), 400)
    if t >= y2:
        cx, cy, z = 560, 1450, lerp(1.6, 2.4, ease_io(zq))
    elif t >= y1:
        cx, cy, z = 700, 2000, 1.6
    else:
        cx, cy, z = 950, 2000, 1.55
    return cam(w, cx, cy, z), {}


def S7(t):
    w = bg_hill().copy()
    tst, tq = wt(7, 'stopped'), wt(7, 'quiet')
    q = ease_out(p_(t, BOUNDS[6], max(0.5, tst - BOUNDS[6] + 0.3)))
    bx = lerp(-300, 810, q)
    bounce = 8 * math.sin(t * 25) if t < tst else 0
    put(w, citybus(True if False else 0, 'grump', 2), bx, 1960 + bounce, s=0.85)
    roof_riders(w, t, bx, 1960, 0.85, 'sad', 'sad', bounce)
    c = camlerp(t, [(BOUNDS[6], 810, 1750, 1.2), (BOUNDS[7], 810, 1700, 1.35)])
    return vig(cam(w, *c), 0.5 * p_(t, tq, 0.8)), {}


def S8(t):
    w = bg_interior('dusk').copy()
    tt, tw = wt(8, 'took'), wt(8, 'wet')
    capoff = t >= tt
    draw_boo(w, t, 810, 3400, 1.2, 'sad' if t >= tw else 'grump', 'down', cap=not capoff)
    if capoff:
        q = ease_out(p_(t, tt, 0.6))
        put(w, cap_spr(), lerp(810, 1250, q), lerp(1400, 2300, q), s=1.0, ang=-30 * q)
    c = camlerp(t, [(BOUNDS[7], 810, 1600, 1.4), (tw, 810, 1450, 1.6), (BOUNDS[8], 810, 1400, 1.75)])
    return vig(cam(w, *c), 0.5), {}


def flashback(img):
    return desat(img, 0.35)


def S9(t):
    w = bg_town('day').copy()
    te = wt(9, 'everybody')
    put(w, citybus(True if t >= te else 0, 'laugh', 0), 810, 2650, s=1.0)
    for k, x in enumerate([250, 470, 1150, 1370]):
        q = p_(t, te + k * 0.15, 0.4)
        if 0 < q < 1:
            put(w, kid(k), lerp(x, 810, q), 2750, s=0.6 * (1 - q * 0.5))
    sparkles(w, 810, 2000, p_(t, te, 1.2), spread=500, seed=9)
    c = camlerp(t, [(BOUNDS[8], 810, 2150, 1.2), (BOUNDS[9], 810, 2150, 1.3)])
    return flashback(cam(w, *c)), {'warm': 1.0}


def S10(t):
    w = bg_interior().copy()
    tsg = wt(10, 'sang')
    draw_boo(w, t, 1150, 2650, 0.6, 'laugh', 'wave')
    for k, x in enumerate([250, 520]):
        put(w, kid(k), x, 2620 - abs(math.sin(t * 4 + k)) * 40, s=0.75)
    notes(w, 700, 1800, p_(t, tsg, 3.0), seed=10, size=1.2)
    c = camlerp(t, [(BOUNDS[9], 810, 2050, 1.55), (BOUNDS[10], 810, 2050, 1.6)])
    return flashback(cam(w, *c)), {'warm': 1.0}


def S11(t):
    w = bg_town('gray').copy()
    tt, te = wt(11, 'teleporting'), wt(11, 'empty')
    n = 5 - min(5, int(max(0, t - tt) / 0.22)) if t >= tt else 5
    put(w, citybus(n if n < 5 else True, 'sad' if t >= te else 'grump', 0), 810, 2650, s=1.0)
    for k in range(5):
        tk = tt + k * 0.22
        x = 810 - 750 + 170 + k * 230
        poof(w, x, 2650 - 760 + 290, p_(t, tk, 0.5), size=0.35, seed=k + 11)
    c = camlerp(t, [(BOUNDS[10], 810, 2150, 1.2), (BOUNDS[11], 810, 2150, 1.25)])
    img = cam(w, *c)
    return vig(flashback(img), 0.4 + 0.4 * p_(t, te, 0.8)), {}


def S12(t):
    w = bg_interior('dusk').copy()
    tm = wt(12, 'missed')
    draw_boo(w, t, 810, 3400, 1.2, 'sad', 'down', cap=False)
    put(w, cap_spr(), 1250, 2300, s=1.0, ang=-30)
    c = camlerp(t, [(BOUNDS[11], 810, 1450, 1.75), (tm, 810, 1400, 1.85), (BOUNDS[12], 810, 1380, 2.0)])
    return vig(desat(cam(w, *c), 0.2), 0.7), {}


def S13(t):
    tf, tn = wt(13, 'fill'), wt(13, 'scaring')
    w = interior(t, 'happy', 'shock' if t >= tf else 'sad', 'cheer' if t >= tn else 'happy', 'down', (8, 150) if t >= tf else (8, 8), mood='dusk')
    sparkles(w, 560, 1700, p_(t, tf, 1.0), spread=250, seed=13)
    c = camlerp(t, [(BOUNDS[12], 700, 2000, 1.6), (tf, 700, 2000, 1.6), (BOUNDS[13], 880, 2000, 1.55)])
    return cam(w, *c), {}


def S14(t):
    w = bg_interior('dusk').copy()
    th, tf = wt(14, 'hug'), wt(14, 'five')
    draw_boo(w, t, 950, 2850, 0.75, 'laugh' if t >= tf else 'shock', 'down', cap=False)
    # Zoom creeps up Captain Boo's arm towards his cheek, very slowly
    q = p_(t, BOUNDS[13], le(14) - BOUNDS[13])
    zx, zy = lerp(500, 870, q), lerp(2800, 2850 - 0.75 * 1900, q)
    draw_zoom(w, t, zx, zy, 0.35, 'cheer' if t >= th else 'happy', ang=-35 * min(1, q * 3) if q < 0.9 else 0, shadow=False)
    if t >= th:
        hearts(w, 900, 1500, p_(t, th + 0.3, 2.0), seed=14, size=0.9)
    c = camlerp(t, [(BOUNDS[13], 800, 2100, 1.2), (BOUNDS[14], 880, 1750, 1.45)])
    fx = {}
    if t >= tf:
        fx['clock'] = ((t - tf) * 8, p_(t, tf, 0.4))
    return cam(w, *c), fx


def S15(t): return side_closeup(t, ls(15), 'cheer', True)


def S16(t):
    w = bg_town('day').copy()
    tr, td = wt(16, 'rang'), wt(16, 'doorbell')
    put(w, house((255, 205, 220), False, 0), 1150, 2500, s=1.6)
    draw_ivy(w, t, 520, 2600, 0.8, 'happy', (8, 150) if tr <= t < tr + 0.7 else (8, 8))
    draw_boo(w, t, 800, 2600, 0.48, 'shock' if t < td else 'laugh', 'down')
    sparkles(w, 1150, 2000, p_(t, tr, 1.0), spread=200, seed=16)
    notes(w, 1150, 2100, p_(t, tr, 1.5), seed=16, n=2)
    if t >= td + 0.3:
        q = ease_out_back(p_(t, td + 0.3, 0.4))
        put(w, kid(2), 1150, 2600, s=0.7 * q)
    c = camlerp(t, [(BOUNDS[15], 800, 2050, 1.5), (BOUNDS[16], 850, 2050, 1.5)])
    return cam(w, *c), {}


def S17(t):
    w = bg_town('day').copy()
    tp, ts = wt(17, 'party'), wt(17, 'songs')
    put(w, citybus(True, 'laugh', 3), 810, 2700 + 8 * math.sin(t * 6), s=1.0)
    draw_ivy(w, t, 300, 2850, 0.6, 'happy', (150, 150))
    draw_zoom(w, t, 300, 2850 - 0.6 * 1180, 0.17, 'cheer', True, shadow=False)
    if t >= ts:
        notes(w, 810, 1800, p_(t, ts, 3.0), seed=17, size=1.0)
    c = camlerp(t, [(BOUNDS[16], 810, 2150, 1.2), (BOUNDS[17], 810, 2150, 1.25)])
    return cam(w, *c), ({'confetti': tp} if t >= tp else {})


def S18(t):
    w = bg_town('day').copy()
    tm, tr = wt(18, 'mayor'), wt(18, 'roof')
    put(w, citybus(True, 'laugh', 4), 810, 2700, s=1.0)
    if t >= tm - 0.3:
        q = ease_out(p_(t, tm - 0.3, 0.6))
        put(w, mayor(), 900, lerp(800, 2700 - BUS_ROOF, q), s=0.75, shadow=False)
        poof(w, 900, 2700 - BUS_ROOF, p_(t, tm + 0.3, 0.5), size=0.4, seed=18)
    c = camlerp(t, [(BOUNDS[17], 810, 2150, 1.25), (tm, 810, 2150, 1.25), (BOUNDS[18], 860, 1900, 1.5)])
    return cam(w, *c), {}


def S19(t):
    w = bg_town('day').copy()
    tl, th = wt(19, 'laughed'), wt(19, 'hiccups')
    face = 'hic' if th <= t < th + 0.4 or (th + 0.9 <= t < th + 1.2) else 'laugh'
    jolt = hic_bump(t, th) + hic_bump(t, th + 0.9)
    draw_boo(w, t, 810, 3350 - jolt, 1.2, face, 'down')
    hic_text(w, 1150, 1200, t, th, 1.2)
    hic_text(w, 1150, 1200, t, th + 0.9, 1.2)
    c = camlerp(t, [(BOUNDS[18], 810, 1500, 1.4), (BOUNDS[19], 810, 1350, 1.6)])
    return cam(w, *c, shake=0.15 if t < th else 0, t=t), {}


def S20(t):
    tp, ts = wt(20, 'poof'), wt(20, 'seat')
    if t < ts:
        w = bg_town('day').copy()
        put(w, citybus(True, 'hic' if t < tp else None, 4), 810, 2700, s=1.0)
        teleport_fx(w, 810 + 575, 2700 - 470, t, tp, 0.6, seed=20)
        c = camlerp(t, [(BOUNDS[19], 900, 2200, 1.3), (tp, 1250, 2100, 1.8), (ts, 1250, 2100, 1.9)])
        return cam(w, *c), {}
    w = bg_park().copy()
    nx, ny = 1120, 1250
    put(w, nest(), nx, ny, s=1.0, shadow=False)
    draw_boo(w, t, nx - 40, ny + 60, 0.28, 'shock', 'down', shadow=False)
    put(w, nest_front(), nx, ny + 20, s=1.0, shadow=False)
    put(w, flipx(bird(True, 0)), nx + 260, ny - 180 - abs(math.sin(t * 10)) * 30, s=0.7, shadow=False)
    teleport_fx(w, nx, ny - 300, t, ts, 0.5, seed=21)
    return cam(w, 1150, 1300, 1.8), {}


def S21(t): return side_closeup(t, ls(21), 'scared', True, confetti=False)


def S22(t):
    w = bg_hill().copy()
    tr, tn = wt(22, 'rolling'), wt(22, 'nobody')
    q = p_(t, tr, 4.0)
    bx = lerp(810, 1700, q * q)
    by = lerp(1960, 2500, q * q)
    shake_ = 8 * math.sin(t * 30)
    put(w, citybus(True, None, 1), bx, by + shake_, s=0.85, ang=-14 * min(1, q * 4))
    draw_ivy(w, t, 350, 2850, 0.0001, 'shock') if False else None
    c = camlerp(t, [(BOUNDS[21], 810, 1800, 1.3), (tn, 1050, 1950, 1.5), (BOUNDS[22], 1200, 2050, 1.6)])
    fx = {}
    if t >= le(22) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c, shake=0.25, t=t), 0.5), fx


def CARD(t): return card_scene(t)


def events():
    E_ = []
    a = E_.append
    a((ls(1), 'rumble', 0.4)); a((ls(1), 'wind', 0.35))
    a((wt(2, 'hiccup'), 'pop', 0.45)); a((wt(2, 'teleport'), 'poof', 0.55)); a((wt(2, 'scared'), 'boom', 0.5))
    for i in (3, 15):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((ls(3), 'wind', 0.3))
    a((wt(4, 'zoomed'), 'whoosh', 0.5)); a((wt(4, 'sign'), 'whoosh', 0.45))
    a((wt(5, 'hiccupped'), 'pop', 0.5)); a((wt(5, 'landed'), 'poof', 0.6))
    a((wt(6, 'yelled', 0), 'boom', 0.45)); a((wt(6, 'yelled', 1), 'boom', 0.35)); a((wt(6, 'slowly'), 'trombone', 0.3))
    a((wt(7, 'stopped'), 'rumble', 0.3)); a((wt(7, 'quiet'), 'tick', 0.25))
    a((wt(8, 'took'), 'whoosh', 0.35))
    a((wt(9, 'everybody'), 'sparkle', 0.4)); a((wt(10, 'sang'), 'sparkle', 0.35))
    for k in range(5):
        a((wt(11, 'teleporting') + k * 0.22, 'poof', 0.35))
    a((wt(13, 'fill'), 'sparkle', 0.5))
    a((wt(14, 'hug'), 'sparkle', 0.45))
    for k in range(4):
        a((wt(14, 'five') + k * 0.25, 'tick', 0.35))
    a((wt(16, 'rang'), 'sparkle', 0.5)); a((wt(16, 'doorbell') + 0.3, 'pop', 0.5))
    a((wt(17, 'party'), 'cheer', 0.5)); a((wt(17, 'party'), 'pop', 0.5))
    a((wt(18, 'mayor') - 0.3, 'whoosh', 0.45)); a((wt(18, 'mayor') + 0.3, 'boom', 0.35))
    a((wt(19, 'hiccups'), 'pop', 0.5)); a((wt(19, 'hiccups') + 0.9, 'pop', 0.5))
    a((wt(20, 'poof'), 'poof', 0.6)); a((wt(20, 'seat'), 'poof', 0.45)); a((wt(20, 'seat') + 0.2, 'trombone', 0.35))
    a((wt(22, 'rolling'), 'rumble', 0.6)); a((wt(22, 'nobody'), 'stinger', 0.55))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
