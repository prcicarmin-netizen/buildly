"""Part one: when you get scared, you puff up like a balloon."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from plib import *

GY = 2760


def S1(t):
    w = bg_town('day').copy()
    ts, tp, tb = wt(1, 'scared'), wt(1, 'puff'), wt(1, 'balloon')
    pf = 0.5 * ease_out(p_(t, tp - 0.1, 0.4)) + 0.5 * ease_out_back(p_(t, tb - 0.1, 0.45))
    face = 'happy' if t < ts - 0.05 else 'shock'
    pfolk(w, t, 1330, GY, 0.62, 2, 'laugh' if t > ts else 'happy')
    if t < ts:
        put(w, rrect(150, 170, 20, (200, 160, 110), bevel=20), 1180, GY - 620, s=1.0, shadow=False)   # paper bag
    else:
        gasp(w, t, ts - 0.05, 1150, 1500, 'BANG!', 150)
        poof(w, 1180, GY - 700, p_(t, ts - 0.05, 0.6), size=0.6, col=(220, 190, 150))
    draw_june(w, t, 700, GY, 1.0, face, (8, 8) if t < ts else (60, 60), puff=pf)
    c = camlerp(t, [(0, 810, 1900, 1.02), (ts, 900, 2000, 1.15), (tp, 760, 2000, 1.2), (tb, 760, 1950, 1.12), (BOUNDS[1], 760, 1950, 1.12)])
    return cam(w, *c, shake=0.25 if ts <= t < ts + 0.3 else 0, t=t), {}


def S2(t):
    w = bg_town('day').copy()
    tj, th, tb, tt = wt(2, 'June'), wt(2, 'Hop'), wt(2, 'bravest'), wt(2, 'town')
    wave = (150 + 22 * math.sin(t * 10)) if tj - 0.3 <= t < th - 0.2 else 8
    draw_june(w, t, 640, GY, 1.0, 'happy', (8, wave))
    q = ease_out_back(p_(t, th - 0.15, 0.4))
    if q > 0:
        draw_hop(w, t, 1130, GY, 0.75 * q, 'determined' if t > tb else 'cheer', hop=80 * math.sin(p_(t, th - 0.15, 0.5) * math.pi))
        sparkles(w, 1130, GY - 400, p_(t, tb, 0.9), spread=220, seed=3)
    c = camlerp(t, [(BOUNDS[1], 700, 1950, 1.1), (th - 0.3, 700, 1950, 1.15), (th + 0.2, 1080, 2350, 1.9), (tt, 1100, 2400, 2.1), (BOUNDS[2], 1100, 2400, 2.15)])
    return cam(w, *c), {}


def S3(t): return hside(t, ls(3), 'cheer', 'day')


def door_posts(w, x, yb, s, front=True):
    for sd in (-1, 1):
        put(w, rrect(70, 1300, 20, (150, 96, 60), bevel=20, spec=0.6), x + sd * 300 * s, yb, s=s, shadow=False)
    if front:
        put(w, rrect(680, 70, 20, (150, 96, 60), bevel=20, spec=0.6), x, yb - 1230 * s, s=s, shadow=False)


def S4(t):
    w = bg_class().copy()
    tsp, td, tt, tsh, tst, tdo = wt(4, 'spider'), wt(4, 'dropped'), wt(4, 'teacher'), wt(4, 'she'), wt(4, 'stuck'), wt(4, 'door')
    put(w, rrect(640, 1320, 30, (120, 80, 50), bevel=30, spec=0.4), 1100, 2700, s=1.0, shadow=False)   # dark doorway
    pf = ease_out_back(p_(t, tsh - 0.1, 0.5))
    jig = 18 * math.sin(t * 30) if t > tst else 0
    pfolk(w, t, 1100 + jig, 2700, 0.85, 'teacher', 'happy' if t < tt else 'shock', puff=pf * 1.1)
    door_posts(w, 1100, 2700, 1.0)
    # spider on a thread
    q = ease_out(p_(t, td - 0.1, tt - td + 0.2))
    sy = lerp(300, 1350, q)
    if t > tsp - 0.4:
        put(w, rrect(6, 2000, 3, (240, 240, 240)), 1100, sy - 100, s=1.0, shadow=False)
        put(w, spider('grin'), 1100, sy, s=0.2, ang=10 * math.sin(t * 5), shadow=False, anchor='c')
    if t > tt:
        gasp(w, t, tt + 0.05, 700, 1000, 'EEK!', 160)
    for i, x in enumerate((250, 560)):
        pfolk(w, t, x, 2880, 0.6, i, 'happy' if t < tst else 'laugh', shadow=False)
    c = camlerp(t, [(BOUNDS[3], 1000, 1700, 1.2), (td, 1100, 1500, 1.4), (tt, 1050, 1800, 1.15), (tst, 900, 1950, 1.0), (BOUNDS[4], 900, 1950, 1.02)])
    return cam(w, *c), {}


def S5(t):
    w = bg_home().copy()
    tw, ts, tm, ta, tb, tf = wt(5, 'watched'), wt(5, 'scary'), wt(5, 'movie'), wt(5, 'and'), wt(5, 'buttons'), wt(5, 'flying')
    put(w, tv_spr(t > ts - 0.1), 1250, 2400, s=1.0, shadow=False)
    put(w, rrect(500, 360, 40, (120, 90, 70), bevel=30), 1250, 2780, s=1.0)
    pf = ease_out_back(p_(t, ta - 0.05, 0.4))
    pfolk(w, t, 520, 2780, 0.95, 'dad', 'happy' if t < tm else 'shock', puff=pf)
    if t >= tb - 0.05:
        flyers(w, [button_s()] * 6, 520, 2780 - 900, t, tb - 0.05, spread=900, up=1100, seed=4, s=1.0)
    if ts < t < tm + 0.3:
        gasp(w, t, ts, 1250, 1700, 'BOO!', 130, (255, 255, 255), 4)
    c = camlerp(t, [(BOUNDS[4], 900, 2000, 1.05), (ts, 1150, 2100, 1.25), (tm, 700, 2000, 1.2), (tb, 650, 1900, 1.1), (tf, 750, 1850, 1.0), (BOUNDS[5], 750, 1850, 1.0)])
    return cam(w, *c), {}


def S6(t):
    w = bg_town('day').copy()
    tg, tm, ta, tb, th = wt(6, 'Grandma'), wt(6, 'mouse'), wt(6, 'and'), wt(6, 'bounced'), wt(6, 'home')
    mx = lerp(1800, 900, ease_out(p_(t, tm - 0.4, 0.6)))
    put(w, mouse_spr(), mx, GY, s=0.9)
    pf = ease_out_back(p_(t, ta - 0.1, 0.4))
    q = p_(t, tb - 0.1, th - tb + 0.9)
    gx = lerp(560, 1900, q)
    hop_ = 520 * abs(math.sin(q * math.pi * 3.5)) if q > 0 else 0
    pfolk(w, t, gx, GY, 0.85, 'grandma', 'happy' if t < tm else 'shock', puff=pf, hop=hop_, ang=-q * 600)
    if tm < t < tb:
        gasp(w, t, tm, 560, 1100, 'EEK!', 150)
    c = camlerp(t, [(BOUNDS[5], 700, 2000, 1.1), (tm, 750, 2200, 1.15), (tb, 900, 1900, 1.0), (BOUNDS[6], 1100, 1900, 1.0)])
    return cam(w, *c), {}


def S7(t):
    w = bg_town('day').copy()
    tbg, thu, tai, tz, tbl = wt(7, 'big'), wt(7, 'hug'), wt(7, 'air'), wt(7, 'zoom'), wt(7, 'balloon')
    pq = 1 - ease_out(p_(t, tai, 0.5))
    if t < tz - 0.1:
        mx = lerp(1500, 1120, ease_out(p_(t, tbg - 0.4, 0.6)))
        pfolk(w, t, mx, GY, 0.95, 'mom', 'happy')
        draw_june(w, t, 680, GY, 1.0, 'shock' if t < thu else 'giggle', puff=1.0 if t < tai else max(0.6, pq), ang=0)
        hug_fx(w, t, thu, 900, 1500)
        if t > tai:
            air_puffs(w, t, tai, 680, 1700, 1.0, 5)
    else:
        pfolk(w, t, 1120, GY, 0.95, 'mom', 'laugh')
        x, y, a, done = zoom_path(t, tz - 0.1, 680, GY, tbl - tz + 0.6, 450, 1.5, (560, GY))
        draw_june(w, t, x, y, 1.0 if done else 0.85, 'giggle' if not done else 'happy', (150, 150) if done else (60, 60), puff=0.0 if done else 0.4, ang=a, shadow=done)
        air_puffs(w, t, tz - 0.1, x, y - 300, 1.4, 8, 3)
    c = camlerp(t, [(BOUNDS[6], 850, 1950, 1.1), (thu, 850, 1900, 1.2), (tz, 810, 1800, 1.0), (BOUNDS[7], 810, 1850, 1.0)])
    return cam(w, *c), {}


def square(w):
    for k, x in enumerate((140, 1480)):
        put(w, lamp_post(True), x, 2500, s=0.8, shadow=False)
    return w


def S8(t):
    w = square(bg_town('day').copy())
    tm, tg, tbx, tap = wt(8, 'morning'), wt(8, 'giant'), wt(8, 'box'), wt(8, 'appeared')
    for k, (x, kind) in enumerate(((330, 'baker'), (1310, 'mayorb'))):
        pfolk(w, t, x, 2840, 0.62, kind, 'happy' if t < tbx else 'shock', hop=60 * p_(t, tbx, 0.2) * (1 - p_(t, tbx + 0.2, 0.2)))
    q = p_(t, tg - 0.2, tbx - tg + 0.2)
    yb = lerp(-400, 2600, q ** 2)
    if q > 0:
        put(w, box_spr(False), 810 + 100 * 0.9, yb, s=0.9, sy=1 - 0.12 * p_(t, tbx, 0.1) * (1 - p_(t, tbx + 0.1, 0.25)))
    if t > tbx:
        poof(w, 600, 2600, p_(t, tbx, 0.8), size=0.8, col=(230, 220, 200)); poof(w, 1100, 2600, p_(t, tbx, 0.8), size=0.8, col=(230, 220, 200), seed=3)
        qmark(w, 810, 1500, 0.9, p_(t, tap, 0.4))
    c = camlerp(t, [(BOUNDS[7], 810, 1700, 1.0), (tg, 810, 1700, 1.0), (tbx, 810, 2000, 1.05), (BOUNDS[8], 810, 2000, 1.12)])
    return cam(w, *c, shake=0.4 if tbx <= t < tbx + 0.35 else 0, t=t), {}


def S9(t):
    w = square(bg_town('day').copy())
    tl, tpo, ts, tg, tsp = wt(9, 'lid'), wt(9, 'popped'), wt(9, 'sprang'), wt(9, 'Gotcha'), wt(9, 'spring')
    ext = ease_out_back(p_(t, ts - 0.1, 0.45), 2.4) if t > ts - 0.1 else 0
    ext = ext + 0.08 * math.sin((t - ts) * 9) * (1 - p_(t, ts + 0.3, 1.5)) if t > ts else ext
    draw_gotcha(w, t, 810, 2600, 0.9, 'grin', (130, 130) if t > tg else (30, 30), ext=ext, open_=t > tpo - 0.05)
    if t > ts:
        sparkles(w, 810, 900, p_(t, tg, 0.9), spread=380, seed=5)
    c = camlerp(t, [(BOUNDS[8], 810, 2100, 1.15), (tpo, 810, 1900, 1.1), (ts, 810, 1500, 1.0), (tg, 810, 1300, 1.1), (BOUNDS[9], 810, 1300, 1.12)])
    return cam(w, *c, shake=0.2 if tpo <= t < tpo + 0.25 else 0, t=t), {}


def scare_ext(t, tt, d=0.5):
    """Spring lunges out at tt and comes back."""
    q = p_(t, tt - 0.25, d)
    return 0.55 + 0.45 * math.sin(min(1, q) * math.pi)


def S10(t):
    w = square(bg_town('day').copy())
    tb, tp1, tm, tp2, te, td = wt(10, 'baker'), wt(10, 'Puff'), wt(10, 'mayor'), wt(10, 'Puff', 1), wt(10, 'Even'), wt(10, 'dog')
    lunges = (tb, tm, td)
    ext = max(scare_ext(t, k) for k in lunges)
    yell = any(k - 0.25 < t < k + 0.3 for k in lunges)
    draw_gotcha(w, t, 330, 2700, 0.7, 'yell' if yell else 'grin', (120, 120) if yell else (30, 30), ext=ext)
    for x, kind, tw_, tpf in ((800, 'baker', tb, tp1), (1150, 'mayorb', tm, tp2), (1450, 'dog', td, td + 0.25)):
        pf = ease_out_back(p_(t, tpf - 0.1, 0.4))
        pfolk(w, t, x, 2800, 0.55 if kind != 'dog' else 0.6, kind, 'happy' if t < tw_ else 'shock', puff=pf)
        if t > tpf - 0.1:
            gasp(w, t, tpf - 0.1, x, 1750 if kind != 'dog' else 2200, 'PUFF!', 110, (255, 255, 255))
    c = camlerp(t, [(BOUNDS[9], 560, 2000, 1.1), (tb, 650, 2000, 1.15), (tp1, 750, 2050, 1.25), (tm, 1000, 2050, 1.2), (tp2, 1100, 2050, 1.25), (te, 1250, 2200, 1.2), (td + 0.3, 1300, 2300, 1.3), (BOUNDS[10], 1100, 2100, 1.05)])
    return cam(w, *c), {}


def S11(t):
    w = bg_town('day', houses=True).copy()
    ts, tr, tst, tma = wt(11, 'Soon'), wt(11, 'rolling'), wt(11, 'street'), wt(11, 'marbles')
    folks = ((0, 'baker'), (1, 'mayorb'), (2, 'grandma'), (3, 'teacher'), (4, 'dad'), (5, 'dog'), (6, 1), (7, 2))
    for k, kind in folks:
        q = p_(t, BOUNDS[10] - 0.3 + k * 0.25, 4.0)
        yb = lerp(1950, 2840, q) + 5 * k
        x = 810 + (k % 2 * 2 - 1) * lerp(120, 520, q) * (0.5 + 0.2 * (k % 3))
        s = lerp(0.22, 0.62, q)
        pfolk(w, t, x, yb, s, kind, 'shock', puff=1.0, hop=60 * s * abs(math.sin(t * 8 + k)), ang=-q * 720 * (1 if k % 2 else -1))
    if t > tma:
        gasp(w, t, tma, 810, 1300, 'BONK!', 130)
    c = camlerp(t, [(BOUNDS[10], 810, 2100, 1.2), (tst, 810, 2200, 1.0), (BOUNDS[11], 810, 2200, 1.0)])
    return cam(w, *c), {}


def S12(t): return hside(t, ls(12), 'scared', 'day', confetti=False)


def shoe_spr():
    return rrect(150, 70, 32, JSHOE, bevel=20, spec=0.9)


def S13(t):
    w = square(bg_town('day').copy())
    tj, tm, tr, tsh, tf = wt(13, 'jumped'), wt(13, 'me'), wt(13, 'round'), wt(13, 'shoes'), wt(13, 'fell')
    ext = scare_ext(t, tj + 0.1, 0.7) if t < tm + 1.2 else 0.5
    yell = tj - 0.2 < t < tm + 0.5
    draw_gotcha(w, t, 1250, 2700, 0.75, 'yell' if yell else 'grin', (130, 130) if yell else (30, 30), ext=ext)
    if yell:
        gasp(w, t, tj, 760, 1100, 'GOTCHA!', 140, (255, 120, 120), 6)
    pf = 0.55 * ease_out(p_(t, tm, 0.4)) + 0.45 * ease_out_back(p_(t, tr - 0.1, 0.4))
    shoes_on = t < tsh
    draw_june(w, t, 560, GY, 1.0, 'happy' if t < tj else 'shock', puff=pf, shoes=shoes_on)
    if not shoes_on:
        q = p_(t, tsh, 0.7)
        for sd in (-1, 1):
            put(w, shoe_spr(), 560 + sd * (100 + 250 * q), lerp(GY - 30, GY, q) - 300 * math.sin(q * math.pi), s=1.0, ang=sd * q * 300)
    c = camlerp(t, [(BOUNDS[12], 900, 1900, 1.0), (tj, 950, 1700, 1.05), (tr, 600, 1950, 1.15), (tsh, 560, 2350, 1.3), (BOUNDS[13], 560, 2350, 1.3)])
    return cam(w, *c), {}


def S14(t):
    w = square(bg_town('day').copy())
    th, tn, tt, thu = wt(14, 'hopped'), wt(14, 'nose'), wt(14, 'tiniest'), wt(14, 'hug')
    draw_june(w, t, 760, GY, 1.0, 'shock' if t < tt else 'giggle', puff=1.0, shoes=False)
    nose = (760, GY - 1020)
    q = ease_io(p_(t, th - 0.2, tn - th + 0.3))
    hx, hy = lerp(1350, nose[0], q), lerp(GY, nose[1] + 70, q) - 700 * math.sin(q * math.pi)
    draw_hop(w, t, hx, hy, 0.35, 'calm' if t > tt else 'determined', shadow=q < 0.2)
    if t > thu - 0.1:
        hug_fx(w, t, thu - 0.1, nose[0], nose[1] - 120, 0.7)
    c = camlerp(t, [(BOUNDS[13], 950, 1950, 1.0), (th, 1000, 1700, 1.1), (tn, 760, 1700, 1.9), (thu, 760, 1700, 2.3), (BOUNDS[14], 760, 1700, 2.4)])
    return cam(w, *c), {}


def S15(t):
    w = square(bg_town('day').copy())
    tw, tz, tsq, tl, tf = ls(15), wt(15, 'zoomed'), wt(15, 'square'), wt(15, 'landed'), wt(15, 'feet')
    x, y, a, done = zoom_path(t, tw - 0.05, 760, GY - 300, tl - tw + 0.2, 520, 2.5, (810, GY))
    if not done:
        draw_june(w, t, x, y, 0.8, 'giggle', (60, 60), puff=0.5 * (1 - p_(t, tw, tl - tw)) + 0.15, ang=a, shoes=False, shadow=False)
        air_puffs(w, t, tw, x, y - 250, tl - tw, 12, 1)
        draw_hop(w, t, x, y - 800, 0.3, 'cheer', shadow=False)
    else:
        land = p_(t, tl + 0.2, 0.3)
        draw_june(w, t, 810, GY, 1.0, 'happy', (150, 150), shoes=False, dy=0)
        draw_hop(w, t, 1120, GY, 0.55, 'cheer', hop=200 * math.sin(min(1, land) * math.pi))
        sparkles(w, 810, 1500, p_(t, tf, 0.8), spread=400, seed=8)
    c = camlerp(t, [(BOUNDS[14], 810, 1700, 1.0), (tl, 810, 1850, 1.0), (tf, 810, 1950, 1.1), (BOUNDS[15], 810, 1950, 1.12)])
    return cam(w, *c, shake=0.2 if tl + 0.2 <= t < tl + 0.45 else 0, t=t), {}


def S16(t): return hside(t, ls(16), 'cheer', 'day')


def S17(t):
    w = square(bg_town('day').copy())
    tsq, tb, tm, td = wt(17, 'hugged'), wt(17, 'baker'), wt(17, 'mayor'), wt(17, 'dog')
    spots = ((420, 'baker', tb), (900, 'mayorb', tm), (1330, 'dog', td))
    jx = 420
    for k, (x, kind, tw_) in enumerate(spots):
        hugged = t > tw_
        pfolk(w, t, x, 2780, 0.6 if kind != 'dog' else 0.65, kind, 'laugh' if hugged else 'shock', puff=1.0 - 0.15 * hugged + 0.04 * hugged * math.sin(t * 25))
        if t > tw_ - 0.5:
            jx = x
        hug_fx(w, t, tw_, x, 1900, 0.9)
    jx2 = jx + 260
    draw_june(w, t, jx2, 2830, 0.6, 'giggle', (150, 150), shoes=False)
    draw_hop(w, t, jx2 + 150, 2830, 0.3, 'cheer', hop=60 * abs(math.sin(t * 6)))
    c = camlerp(t, [(BOUNDS[16], 810, 2050, 1.0), (tb, 520, 2100, 1.3), (tm - 0.2, 600, 2100, 1.3), (tm + 0.2, 1000, 2100, 1.3), (td - 0.2, 1080, 2100, 1.3), (td + 0.2, 1400, 2200, 1.3), (BOUNDS[17], 1300, 2150, 1.2)])
    return cam(w, *c), {}


def S18(t):
    w = square(bg_town('day').copy())
    tw1, tw2, tw3, tp, tc = wt(18, 'Whoosh'), wt(18, 'whoosh', 1), wt(18, 'whoosh', 2), wt(18, 'People'), wt(18, 'cheered')
    for k, (x, kind, tz) in enumerate(((420, 'baker', tw1), (900, 'mayorb', tw2), (1330, 'dog', tw3))):
        lx = (260, 810, 1390)[k]
        x_, y_, a, done = zoom_path(t, tz - 0.05, x, 2400, 2.2, 380, 2.0, (lx, 2780))
        if t < tz - 0.05:
            pfolk(w, t, x, 2780, 0.6 if kind != 'dog' else 0.65, kind, 'laugh', puff=0.85)
        elif not done:
            pfolk(w, t, x_, y_ + 300, 0.45, kind, 'laugh', puff=0.5 * (1 - p_(t, tz, 2.0)), ang=a, shadow=False)
            air_puffs(w, t, tz, x_, y_, 2.0, 8, k)
        else:
            pfolk(w, t, lx, 2780, 0.6 if kind != 'dog' else 0.65, kind, 'laugh', hop=80 * abs(math.sin(t * 6 + k)) * (t > tc))
    draw_june(w, t, 560, 2840, 0.55, 'giggle', (150, 150), shoes=False, dy=60 * abs(math.sin(t * 6)) * (t > tc))
    c = camlerp(t, [(BOUNDS[17], 810, 1800, 1.0), (tc, 810, 2000, 1.0), (BOUNDS[18], 810, 2000, 1.05)])
    return cam(w, *c), ({'confetti': tc} if t >= tc else {})


def crank(w, t, x, yb, s, spin):
    a = spin * 12
    cx, cy = x + 520 * s, yb - 400 * s
    put(w, rrect(30, 200, 14, (160, 160, 176), bevel=10, spec=1.0), cx, cy, s=s, ang=a, shadow=False, anchor='c')
    hx, hy = cx + math.sin(math.radians(a)) * 100 * s, cy - math.cos(math.radians(a)) * 100 * s
    put(w, ellipse(80, 80, (60, 160, 220), bevel=20, spec=1.0), hx, hy, s=s, shadow=False, anchor='c')


def S19(t):
    w = square(bg_town('day').copy())
    tf, tw, tb, to = wt(19, 'frowned'), wt(19, 'wound'), wt(19, 'box'), wt(19, 'other')
    ext = 1 - ease_io(p_(t, tw - 0.2, 0.6))
    draw_gotcha(w, t, 810, 2700, 0.85, 'grin' if t < tf else 'frown', (30, 30), ext=ext, open_=ext > 0.05)
    spin = max(0, t - tw)
    if t > tw:
        crank(w, t, 810, 2700, 0.85, spin * 25)
    c = camlerp(t, [(BOUNDS[18], 810, 1250, 1.3), (tf, 810, 1150, 1.45), (tw, 810, 2000, 1.05), (to, 900, 2200, 1.2), (BOUNDS[19], 900, 2200, 1.22)])
    return cam(w, *c, shake=0.15 if t > to else 0, t=t), {}


def S20(t):
    w = square(bg_town('day').copy())
    to, tg, ts, th, tp, tb, tfl, ta = wt(20, 'Out'), wt(20, 'giant'), wt(20, 'spider'), wt(20, 'Hop'), wt(20, 'puffed'), wt(20, 'big'), wt(20, 'floated'), wt(20, 'away')
    ext = ease_out_back(p_(t, to - 0.05, 0.5), 2.0) if t > to - 0.05 else 0
    top = 2700 - 790 * 0.85
    if ext > 0:
        put(w, spring_spr(8, int(650 * ext)), 1150, top + 40, s=0.85, shadow=False)
        put(w, spider('grin', blink=int(t * 3) % 5 == 0), 1150, top - 650 * 0.85 * ext - 250, s=0.95, ang=6 * math.sin(t * 3), shadow=False, anchor='c')
    put(w, box_spr(ext > 0), 1150 + 100 * 0.85, 2700, s=0.85)
    draw_june(w, t, 380, 2850, 0.8, 'happy' if t < to else ('shock' if t < tfl else 'sad'), (8, 8) if t < tfl else (8, 150), shoes=False)
    pf = 0.5 * ease_out(p_(t, tp - 0.1, 0.4)) + 0.5 * ease_out_back(p_(t, tb - 0.1, 0.5))
    rise = ease_io(p_(t, tfl - 0.2, ta - tfl + 1.6))
    draw_hop(w, t, 720 - 150 * rise, 2850 - 2800 * rise, 0.55 + 0.35 * pf, 'happy' if t < ts else 'scared', puff=pf, shadow=rise < 0.05)
    if t > ts:
        gasp(w, t, ts, 700, 1900, 'EEK!', 140)
    c = camlerp(t, [(BOUNDS[19], 810, 2100, 1.1), (to, 1000, 1700, 1.0), (ts, 1100, 1500, 1.15), (th, 700, 2300, 1.4), (tb, 700, 2100, 1.2), (tfl, 700, 1700, 1.0), (BOUNDS[20], 650, 1300, 1.0)])
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(cam(w, *c), 0.4), fx


def CARD(t): return pcard(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'scared'), 'boom', 0.5, -0.05); a(wt(1, 'puff'), 'pop', 0.4); a(wt(1, 'balloon'), 'whoosh', 0.4, -0.1); a(wt(1, 'balloon'), 'pop', 0.5)
    a(wt(2, 'June'), 'pop', 0.3); a(wt(2, 'Hop'), 'pop', 0.55, -0.15); a(wt(2, 'bravest'), 'sparkle', 0.4)
    for i in (3, 16):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(ls(12), 'trombone', 0.25, 0.3)
    a(wt(4, 'dropped'), 'whoosh', 0.3); a(wt(4, 'teacher'), 'stinger', 0.35); a(wt(4, 'she'), 'pop', 0.5); a(wt(4, 'stuck'), 'tickle', 0.4); a(wt(4, 'door'), 'trombone', 0.3)
    a(wt(5, 'scary'), 'stinger', 0.4); a(wt(5, 'and'), 'pop', 0.5); a(wt(5, 'buttons'), 'pop', 0.4); a(wt(5, 'buttons'), 'pop', 0.35, 0.12); a(wt(5, 'flying'), 'pop', 0.35, -0.05)
    a(wt(6, 'mouse'), 'tickle', 0.3); a(wt(6, 'and'), 'pop', 0.5)
    for k in range(4):
        a(wt(6, 'bounced'), 'boom', 0.25, -0.1 + k * 0.33)
    a(wt(7, 'hug'), 'sparkle', 0.4); a(wt(7, 'air'), 'wind', 0.35); a(wt(7, 'zoom'), 'whoosh', 0.55, -0.1); a(wt(7, 'balloon'), 'whoosh', 0.35)
    a(wt(8, 'giant'), 'whoosh', 0.4, -0.2); a(wt(8, 'box'), 'boom', 0.6); a(wt(8, 'appeared'), 'rumble', 0.3)
    a(wt(9, 'popped'), 'pop', 0.6); a(wt(9, 'sprang'), 'whoosh', 0.4); a(wt(9, 'sprang'), 'stinger', 0.45, 0.1); a(wt(9, 'spring'), 'tickle', 0.35)
    for w_ in (wt(10, 'baker'), wt(10, 'mayor'), wt(10, 'dog')):
        a(w_, 'whoosh', 0.35, -0.25)
    a(wt(10, 'Puff'), 'pop', 0.55, -0.1); a(wt(10, 'Puff', 1), 'pop', 0.55, -0.1); a(wt(10, 'dog'), 'pop', 0.55, 0.15)
    a(wt(11, 'rolling'), 'rolling', 0.45); a(wt(11, 'marbles'), 'pop', 0.4); a(wt(11, 'marbles'), 'boom', 0.3, 0.1)
    a(wt(13, 'jumped'), 'whoosh', 0.4); a(wt(13, 'jumped'), 'stinger', 0.45, 0.1); a(wt(13, 'round'), 'pop', 0.55); a(wt(13, 'shoes'), 'pop', 0.4); a(wt(13, 'fell'), 'tick', 0.4)
    a(wt(14, 'hopped'), 'whoosh', 0.3); a(wt(14, 'nose'), 'pop', 0.4, -0.1); a(wt(14, 'hug'), 'sparkle', 0.45)
    a(ls(15), 'whoosh', 0.6); a(wt(15, 'square'), 'whoosh', 0.4); a(wt(15, 'landed'), 'boom', 0.35, 0.2); a(wt(15, 'feet'), 'sparkle', 0.4)
    a(wt(17, 'baker'), 'sparkle', 0.35); a(wt(17, 'mayor'), 'sparkle', 0.35); a(wt(17, 'dog'), 'sparkle', 0.35)
    a(wt(18, 'Whoosh'), 'whoosh', 0.5); a(wt(18, 'whoosh', 1), 'whoosh', 0.5); a(wt(18, 'whoosh', 2), 'whoosh', 0.5); a(wt(18, 'cheered'), 'cheer', 0.6)
    a(wt(19, 'frowned'), 'stinger', 0.35)
    for k in range(8):
        a(wt(19, 'wound'), 'tick', 0.35, k * 0.25)
    a(wt(19, 'other'), 'rumble', 0.4)
    a(wt(20, 'Out'), 'pop', 0.6); a(wt(20, 'spider'), 'stinger', 0.5); a(wt(20, 'puffed'), 'pop', 0.5); a(wt(20, 'big'), 'pop', 0.5); a(wt(20, 'floated'), 'whoosh', 0.4); a(wt(20, 'away'), 'boom', 0.3, 0.5)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
