"""Part one: when you sing, everything around you starts to dance."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from slib import *

GY = 2760


def S1(t):
    w = bg_town('day').copy()
    ts, te, td = wt(1, 'sing'), wt(1, 'everything'), wt(1, 'dance')
    singing = t > ts - 0.05
    draw_rosa(w, t, 560, GY, 0.95, 'giggle' if singing else 'happy', (8, 150) if singing else (8, 8), sing=singing)
    amt = ease_out(p_(t, te, 0.5)) * (1 + 0.6 * p_(t, td, 0.3))
    for k, (x, y, s, kind) in enumerate(((1250, 2600, 0.5, 'tree'), (1100, 2840, 0.42, 'mom'), (1420, 2810, 0.42, 'dog'))):
        if kind == 'tree':
            dx, dh, da = dance(t, amt, seed=k)
            put(w, tree(2), x + dx, y - dh, s=s, ang=da * 1.5, shadow=False)
        else:
            sfolk(w, t, x, y, s, kind, 'laugh' if amt > 0.2 else 'happy', dance_=amt, seed=k * 1.3)
    dx, dh, da = dance(t, amt, seed=4)
    put(w, lamp_post(True), 160 + dx, 2700 - dh, s=0.7, ang=da * 1.5, shadow=False)
    c = camlerp(t, [(0, 700, 1900, 1.15), (ts, 650, 1800, 1.25), (te, 900, 2000, 1.0), (BOUNDS[1], 900, 2000, 1.0)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tr, tw, tj = wt(2, 'Rosa'), wt(2, 'Wobble'), wt(2, 'wobbliest')
    wave = (150 + 22 * math.sin(t * 10)) if tr - 0.3 <= t < tw - 0.2 else 8
    draw_rosa(w, t, 600, GY, 1.0, 'happy', (8, wave))
    q = ease_out_back(p_(t, tw - 0.15, 0.4))
    if q > 0:
        draw_wobble(w, t, 1150, GY, 0.85 * q, 'cheer', jig=0.5 + 1.5 * p_(t, tj, 0.2), hop=80 * math.sin(p_(t, tw - 0.15, 0.5) * math.pi))
        sparkles(w, 1150, GY - 500, p_(t, tj, 1.0), spread=220, seed=3)
    c = camlerp(t, [(BOUNDS[1], 700, 1950, 1.1), (tw - 0.3, 700, 1950, 1.15), (tw + 0.2, 1080, 2400, 1.8), (BOUNDS[2], 1100, 2420, 1.95)])
    return cam(w, *c), {}


def S3(t): return wside(t, ls(3), 'cheer', 'day')


def S4(t):
    w = bg_kitchen().copy()
    ts, tb, tp, tf, to = wt(4, 'sang'), wt(4, 'breakfast'), wt(4, 'pancakes'), wt(4, 'flipped'), wt(4, 'plate')
    put(w, table_spr(1300), 810, 2840, s=1.0, shadow=False)
    draw_rosa(w, t, 420, 2840, 0.95, 'giggle' if t > ts else 'happy', (8, 150) if t > ts else (8, 8), sing=t > ts)
    put(w, plate(), 1050, 2290, s=1.2, shadow=False)
    for k in range(3):
        q = p_(t, tf - 0.1 + k * 0.2, 1.0)
        base_y = 2250 - k * 70
        if q <= 0:
            put(w, pancake(0 if k == 2 else 1), 1050, base_y, s=1.1, shadow=False)
        else:
            x = 1050 + lerp(0, (k - 1) * 380, ease_out(min(1, q * 1.1)))
            y = base_y - 700 * math.sin(min(1, q) * math.pi) + (0 if q < 1 else 0)
            rot = 360 * q * (1 if k % 2 else -1)
            dx, dh, da = dance(t, 0.6 * p_(t, to, 0.3), seed=k)
            put(w, pancake(0 if k == 2 else 1), x + dx, y + (2290 - base_y if q >= 1 else 0) - dh, s=1.1, ang=rot if q < 1 else da * 2, shadow=False)
    c = camlerp(t, [(BOUNDS[3], 750, 2000, 1.15), (tp, 850, 2000, 1.15), (tf, 810, 1800, 1.0), (BOUNDS[4], 810, 1850, 1.0)])
    return cam(w, *c), {}


def S5(t):
    w = bg_town('day').copy()
    td, ts, tbs, tb2, tt = wt(5, 'Dad'), wt(5, 'sang'), wt(5, 'bus'), wt(5, 'bus', 1), wt(5, 'twist')
    sing = t > ts - 0.05
    amt = ease_out(p_(t, tb2 - 0.2, 0.5)) * (1 + 0.5 * p_(t, tt, 0.3))
    tw = math.sin(t * 9) * amt
    put(w, bus(), 1050, 2560, s=0.62, sx=1 + 0.06 * tw, sy=1 - 0.04 * abs(tw), ang=8 * tw, shadow=True)
    put(w, rrect(30, 520, 12, (90, 90, 100), bevel=10), 300, 2820, s=1.0)
    put(w, rrect(170, 170, 85, (230, 70, 70), bevel=40, spec=0.8), 300, 2400, s=1.0, shadow=False)
    sfolk(w, t, 520, 2830, 0.78, 'dad', 'laugh' if sing else 'happy')
    if sing:
        note_stream(w, t, 560, 1800, 1.0, 1)
    if t > tt:
        note_burst(w, t, tt, 1080, 2000, 1.2, 5, 2)
    c = camlerp(t, [(BOUNDS[4], 600, 2100, 1.2), (tbs, 800, 2100, 1.05), (tb2, 950, 2100, 1.0), (BOUNDS[5], 950, 2100, 1.0)])
    return cam(w, *c, shake=0.12 if t > tt else 0, t=t), {}


def S6(t):
    w = bg_home(window=False).copy()
    tg, th, ts, tb, tc = wt(6, 'Grandma'), wt(6, 'hummed'), wt(6, 'song'), wt(6, 'bakery'), wt(6, 'conga')
    put(w, rrect(1500, 300, 30, (230, 180, 140), bevel=30, spec=0.4), 810, 2830, s=1.0, shadow=False)   # counter
    sfolk(w, t, 1350, 2700, 0.72, 'baker', 'laugh' if t > tb else 'happy', dance_=ease_out(p_(t, tb, 0.4)) * 0.6)
    sfolk(w, t, 330, 2830, 0.78, 'grandma', 'laugh' if t > th else 'happy')
    if t > th:
        note_stream(w, t, 360, 1900, 0.8, 4, 3)
    q = p_(t, tc - 0.5, 99)
    on = p_(t, tb - 0.1, 0.3)
    for k in range(6):
        if q > 0:
            ph = (q * 0.18 + k / 6) % 1
            x = lerp(1700, -100, ph)
            y = 2480 - 120 * abs(math.sin(t * 6 + k * 0.7)) - (60 if k % 2 else 0)
            put(w, bread(k % 3), x, y, s=0.8, ang=12 * math.sin(t * 6 + k), shadow=False)
        else:
            x = 560 + k * 140
            put(w, bread(k % 3), x, 2480 - 60 * on * abs(math.sin(t * 7 + k)), s=0.8, ang=8 * on * math.sin(t * 7 + k), shadow=False)
    c = camlerp(t, [(BOUNDS[5], 500, 2100, 1.3), (th, 500, 2050, 1.25), (tb, 810, 2100, 1.0), (BOUNDS[6], 810, 2150, 1.05)])
    return cam(w, *c), {}


def S7(t): return wside(t, ls(7), 'cheer', 'day')


def S8(t):
    w = square(bg_town('day').copy())
    tm, ts = wt(8, 'music'), wt(8, 'stopped')
    stop = t > ts
    for k, (x, kind) in enumerate(((330, 'baker'), (1300, 'mayorb'), (620, 'mom'), (1020, 'dad'))):
        sfolk(w, t, x, 2840 - (k // 2) * 40, 0.55, kind, 'shock' if stop else 'laugh', dance_=0 if stop else 0.7, seed=k)
    draw_rosa(w, t, 810, 2840, 0.6, 'shock' if stop else 'giggle', (8, 8) if stop else (8, 150), sing=not stop)
    if not stop:
        note_stream(w, t, 810, 1700, 1.3, 2, 6)
    else:
        gasp(w, t, ts, 810, 1500, 'SHHH!', 190, (255, 80, 90))
    c = camlerp(t, [(BOUNDS[7], 810, 2100, 1.0), (ts, 810, 2150, 1.1), (BOUNDS[8], 810, 2200, 1.2)])
    img = cam(w, *c)
    if stop:
        img = desat(img, 0.4 * p_(t, ts, 0.4))
    return img, {}


def S9(t):
    w = square(bg_town('day').copy())
    tt, tg, te, tm, tsq = wt(9, 'tall'), wt(9, 'giant'), wt(9, 'earmuffs'), wt(9, 'marched'), wt(9, 'square')
    q = p_(t, BOUNDS[8], tsq - BOUNDS[8] + 0.4)
    x = lerp(1900, 1050, ease_out(q))
    step = 30 * abs(math.sin(t * 6)) if q < 1 else 0
    draw_hush(w, t, x, 2800, 0.72, 'stern', hop=step, ang=3 * math.sin(t * 6) if q < 1 else 0)
    draw_rosa(w, t, 380, 2830, 0.6, 'shock')
    draw_wobble(w, t, 620, 2840, 0.5, 'shock', jig=0.3)
    hx, hy = hush_head(x, 2800 - step, 0.72)
    c = camlerp(t, [(BOUNDS[8], 1000, 2500, 1.05), (tt, 1000, 2000, 1.0), (tg, hx - 100, hy + 100, 1.7), (te, hx - 50, hy + 50, 2.0), (tm, 900, 1900, 1.0), (BOUNDS[9], 850, 1950, 1.0)])
    return cam(w, *c), {}


def S10(t):
    w = square(bg_town('day').copy())
    tm, ts, th, thb, tb = wt(10, 'Mister'), wt(10, 'shushed'), wt(10, 'hard'), wt(10, 'hat'), wt(10, 'blew')
    sh = ts - 0.1 < t
    draw_hush(w, t, 1150, 2800, 0.7, 'blow' if sh else 'shush', shush=not sh)
    if sh:
        shush_wind(w, t, ts, 950, 1500, -1, 1.4, 1.2)
    sfolk(w, t, 420, 2810, 0.7, 'mayorb', 'shock' if sh else 'happy', ang=-8 * p_(t, ts, 0.3))
    hy0 = 2810 - 1380 * 0.7
    # the mayor's hat
    q = p_(t, thb - 0.25, 1.6)
    hx = 420 - 900 * ease_in(q) if q > 0 else 420
    hy = hy0 - 600 * math.sin(min(1, q) * math.pi * 0.8)
    put(w, top_hat(), hx, hy, s=0.7, ang=-540 * q, shadow=False)
    c = camlerp(t, [(BOUNDS[9], 1150, 1500, 1.5), (ts, 1000, 1700, 1.15), (thb, 600, 1900, 1.0), (BOUNDS[10], 500, 1900, 1.0)])
    return cam(w, *c, shake=0.2 if ts < t < ts + 0.6 else 0, t=t), {}


def ease_in(x):
    x = clamp01(x)
    return x * x


@lru_cache(maxsize=1)
def top_hat():
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    paste(c, rrect(280, 40, 18, (40, 40, 50), bevel=14, spec=0.8), 150, 260)
    paste(c, rrect(190, 220, 30, (40, 40, 50), bevel=24, spec=0.8), 150, 150)
    paste(c, rrect(194, 36, 10, (200, 50, 70), bevel=8), 150, 220)
    return c


def S11(t):
    w = square(bg_town('day').copy())
    tb, tm, td = wt(11, 'baker'), wt(11, 'mayor'), wt(11, 'dog')
    draw_hush(w, t, 810, 2650, 0.55, 'stern', (10, 40))
    for k, (x, kind, tt) in enumerate(((300, 'baker', tb), (1300, 'mayorb', tm), (810, 'dog', td))):
        on = t > tt
        sfolk(w, t, x, 2820 if kind != 'dog' else 2840, 0.6 if kind != 'dog' else 0.75, kind, 'shock' if on else 'happy', muff=on, hop=40 * math.sin(p_(t, tt, 0.3) * math.pi))
        if 0 < t - tt < 0.6:
            poof(w, x, 2820 - (800 if kind != 'dog' else 300), p_(t, tt, 0.6), size=0.5, col=MUFF)
    c = camlerp(t, [(BOUNDS[10], 810, 2100, 1.0), (tb, 450, 2200, 1.3), (tm, 1150, 2200, 1.3), (td, 810, 2400, 1.4), (BOUNDS[11], 810, 2400, 1.4)])
    return cam(w, *c), {}


def S12(t):
    w = square(bg_town('day').copy())
    tsg, tdn, ttw, tst, tsta = wt(12, 'singing'), wt(12, 'dancing'), wt(12, 'town'), wt(12, 'still'), wt(12, 'statues')
    for k, (x, kind) in enumerate(((240, 'baker'), (560, 'mom'), (1060, 'dad'), (1380, 'mayorb'))):
        sfolk(w, t, x, 2820 - (k % 2) * 30, 0.55, kind, 'sad', muff=True, gray=True)
    draw_rosa(w, t, 810, 2840, 0.62, 'sad')
    draw_wobble(w, t, 1080, 2810, 0.4, 'sad', jig=0.0)
    c = camlerp(t, [(BOUNDS[11], 810, 1900, 1.0), (tst, 810, 2100, 1.05), (BOUNDS[12], 810, 2200, 1.15)])
    img = desat(cam(w, *c), 0.45)
    if tsg < t < ttw:
        big_word(img, 'NO SINGING', 540, 330, p_(t, tsg, 0.5), size=110, col=(255, 70, 80), rot=-4)
    if tdn < t < ttw:
        big_word(img, 'NO DANCING', 540, 500, p_(t, tdn, 0.5), size=110, col=(255, 70, 80), rot=4)
    return img, {}


def S13(t): return wside(t, ls(13), 'sad', 'day', confetti=False)


def S14(t):
    w = square(bg_town('day').copy())
    te, ts, tf, tp = wt(14, 'Even'), wt(14, 'stopped'), wt(14, 'flat'), wt(14, 'pancake')
    fl = ease_out_back(p_(t, tf - 0.1, 0.5))
    draw_wobble(w, t, 810, 2800, 1.2, 'sad', jig=max(0, 1 - p_(t, ts, 0.5)), flat=min(1, fl))
    draw_rosa(w, t, 300, 2840, 0.7, 'sad')
    if t > tf:
        poof(w, 810, 2780, p_(t, tf, 0.6), size=0.6, col=(255, 200, 220))
    c = camlerp(t, [(BOUNDS[13], 810, 2300, 1.3), (tf, 810, 2500, 1.5), (BOUNDS[14], 810, 2550, 1.6)])
    return desat(cam(w, *c), 0.45), {}


def S15(t):
    w = square(bg_town('day').copy())
    th, tv, tq = wt(15, 'hummed'), wt(15, 'very'), wt(15, 'quietly')
    draw_rosa(w, t, 700, 2800, 1.0, 'calm' if t > th else 'determined', (8, 8))
    draw_wobble(w, t, 1200, 2820, 0.6, 'sad', jig=0, flat=1.0)
    if t > th:
        note_stream(w, t, 760, 1750, 0.55, 5, 3)
    c = camlerp(t, [(BOUNDS[14], 800, 2200, 1.15), (th, 720, 1900, 1.6), (tq, 720, 1950, 1.8), (BOUNDS[15], 720, 1950, 1.85)])
    return desat(cam(w, *c), 0.4 - 0.15 * p_(t, th, 2.0)), {}


def S16(t):
    w = square(bg_town('day').copy())
    tw, tt, tti, twg = wt(16, "Wobble's"), wt(16, 'tummy'), wt(16, 'tiny'), wt(16, 'wiggle')
    up = ease_out_back(p_(t, twg - 0.1, 0.5))
    jig = 2.2 * math.sin(p_(t, twg - 0.1, 0.8) * math.pi) + 0.3 * up
    draw_wobble(w, t, 810, 2800, 1.2, 'happy' if t > twg else 'sad', jig=jig, flat=1 - 0.7 * up)
    note_stream(w, t, 400, 2000, 0.5, 2, 2)
    if t > twg:
        sparkles(w, 810, 2400, p_(t, twg, 1.0), spread=300, seed=5)
    c = camlerp(t, [(BOUNDS[15], 810, 2450, 1.6), (twg, 810, 2400, 1.75), (BOUNDS[16], 810, 2400, 1.8)])
    return desat(cam(w, *c), 0.3), {}


def S17(t):
    w = square(bg_town('day').copy())
    tb, tt, tf, tm, tbo, th = wt(17, 'baker'), wt(17, 'tapped'), wt(17, 'foot'), wt(17, 'mayor'), wt(17, 'bobbed'), wt(17, 'head')
    tap = 30 * abs(math.sin(t * 9)) if t > tt else 0
    sfolk(w, t, 420, 2810, 0.75, 'baker', 'happy' if t > tt else 'sad', muff=True, ang=3 * math.sin(t * 9) if t > tt else 0)
    if t > tt:
        poof(w, 470, 2810, (t * 1.5) % 1, size=0.25, col=(230, 220, 200))
    nod = 8 * math.sin(t * 8) if t > tbo else 0
    sfolk(w, t, 1200, 2810, 0.75, 'mayorb', 'happy' if t > tbo else 'sad', muff=True, ang=nod)
    note_stream(w, t, 810, 2000, 0.6, 1, 4)
    c = camlerp(t, [(BOUNDS[16], 420, 2300, 1.3), (tf, 420, 2600, 1.5), (tm, 1200, 2050, 1.4), (BOUNDS[17], 1200, 2050, 1.45)])
    return desat(cam(w, *c), 0.25 - 0.25 * p_(t, tbo, 1.0)), {}


def S18(t):
    w = square(bg_town('day').copy())
    tw, th, te, td, tr, thd = wt(18, 'whole'), wt(18, 'hummed'), wt(18, 'earmuffs'), wt(18, 'danced'), wt(18, 'right'), wt(18, 'heads')
    folks_ = ((240, 'baker'), (560, 'mom'), (1060, 'dad'), (1380, 'mayorb'))
    for k, (x, kind) in enumerate(folks_):
        on = t < td + k * 0.12
        sfolk(w, t, x, 2820 - (k % 2) * 30, 0.55, kind, 'laugh' if t > th else 'happy', muff=on, dance_=0.4 * p_(t, td, 0.4), seed=k)
        hy = 2820 - (k % 2) * 30 - (1500 - 330) * 0.55 + 260 * 0.7 * 0.55
        muff_fly(w, t, td + k * 0.12, x, hy, 0.55, seed=k)
    draw_rosa(w, t, 810, 2840, 0.62, 'giggle', (8, 150), sing=True)
    note_stream(w, t, 810, 1900, 1.3, 3, 6)
    if t > td:
        sparkles(w, 810, 1700, p_(t, td, 1.0), spread=600, seed=9, n=8)
    c = camlerp(t, [(BOUNDS[17], 810, 2200, 1.1), (td, 810, 1900, 1.0), (BOUNDS[18], 810, 1900, 1.0)])
    return cam(w, *c), {}


def S19(t): return wside(t, ls(19), 'cheer', 'day')


def S20(t):
    w = square(bg_town('day').copy())
    tr, tb, tg, tbr = wt(20, 'red'), wt(20, 'breath'), wt(20, 'giant'), wt(20, 'breath')
    red = ease_out(p_(t, tr - 0.1, 0.5))
    inh = ease_out(p_(t, tg - 0.2, 1.0))
    draw_hush(w, t, 810, 2800, 0.8, 'red' if t < tg else 'blow', red=red, sx=1 + 0.18 * inh, sy=1 + 0.04 * inh)
    if t > tg:
        shush_wind(w, t, tg, 1500, 1300, -1, 1.0, 0.8)
    hx, hy = hush_head(810, 2800, 0.8)
    c = camlerp(t, [(BOUNDS[19], 810, 1900, 1.0), (tr, hx, hy + 200, 1.6), (tg, hx, hy + 300, 1.4), (BOUNDS[20], hx, hy + 350, 1.3)])
    return cam(w, *c), {}


def S21(t):
    w = square(bg_town('day').copy())
    ts, th, tn, tgr, tsh = wt(21, 'sang'), wt(21, 'huge'), wt(21, 'note'), wt(21, 'ground'), wt(21, 'shake')
    sing = t > ts - 0.05
    draw_hush(w, t, 1050, 2800, 0.72, 'sing' if sing else 'blow', (150, 150) if sing else (10, 10), red=0.5)
    if sing:
        note_stream(w, t, 1050, 1300, 1.6, 7, 4, big=t > th)
        if t > tn:
            shockwave(w, 1050, 1400, p_(t, tn, 1.0))
    draw_rosa(w, t, 380, 2830, 0.62, 'shock')
    draw_wobble(w, t, 640, 2840, 0.45, 'shock', jig=2.0 if t > tgr else 0.5)
    shake = 0.6 * p_(t, tgr - 0.2, 0.4)
    c = camlerp(t, [(BOUNDS[20], 1000, 1800, 1.1), (tn, 900, 1900, 1.0), (tsh, 810, 2000, 1.0), (BOUNDS[21], 810, 2000, 1.0)])
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return vig(cam(w, *c, shake=shake, t=t), 0.3), fx


def CARD(t): return scard(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'sing'), 'sparkle', 0.4); a(wt(1, 'dance'), 'tickle', 0.35)
    a(wt(2, 'Rosa'), 'pop', 0.3); a(wt(2, 'Wobble'), 'pop', 0.55, -0.15); a(wt(2, 'wobbliest'), 'tickle', 0.35)
    for i in (3, 7, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'tickle', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(ls(13), 'trombone', 0.3, 0.2)
    a(wt(4, 'sang'), 'sparkle', 0.3); a(wt(4, 'flipped'), 'whoosh', 0.4); a(wt(4, 'flipped'), 'pop', 0.3, 0.3); a(wt(4, 'plate'), 'pop', 0.35)
    a(wt(5, 'sang'), 'sparkle', 0.3); a(wt(5, 'bus', 1), 'rumble', 0.3); a(wt(5, 'twist'), 'boom', 0.3); a(wt(5, 'twist'), 'tickle', 0.35, 0.2)
    a(wt(6, 'hummed'), 'sparkle', 0.3); a(wt(6, 'bakery'), 'pop', 0.4); a(wt(6, 'conga'), 'cheer', 0.35)
    a(wt(8, 'stopped'), 'stinger', 0.45); a(wt(8, 'stopped'), 'wind', 0.3, 0.1)
    a(wt(9, 'tall'), 'boom', 0.3); a(wt(9, 'earmuffs'), 'pop', 0.35)
    for k in range(5):
        a(wt(9, 'marched') + k * 0.5, 'tick', 0.3)
    a(wt(10, 'shushed'), 'wind', 0.6); a(wt(10, 'shushed'), 'whoosh', 0.45, 0.1); a(wt(10, 'hat'), 'whoosh', 0.35, -0.1)
    a(wt(11, 'baker'), 'pop', 0.5); a(wt(11, 'mayor'), 'pop', 0.5); a(wt(11, 'dog'), 'pop', 0.5)
    a(wt(12, 'still'), 'stinger', 0.3)
    a(wt(14, 'flat'), 'pop', 0.4); a(wt(14, 'pancake'), 'trombone', 0.25)
    a(wt(15, 'hummed'), 'sparkle', 0.25)
    a(wt(16, 'wiggle'), 'tickle', 0.45); a(wt(16, 'wiggle'), 'sparkle', 0.3, 0.2)
    for k in range(4):
        a(wt(17, 'tapped') + k * 0.35, 'tick', 0.35)
    a(wt(17, 'bobbed'), 'pop', 0.3)
    for k in range(4):
        a(wt(18, 'danced') + k * 0.12, 'pop', 0.4)
    a(wt(18, 'heads'), 'cheer', 0.55)
    a(wt(20, 'red'), 'stinger', 0.35); a(wt(20, 'breath'), 'wind', 0.5)
    a(wt(21, 'sang'), 'boom', 0.45); a(wt(21, 'note'), 'whoosh', 0.4); a(wt(21, 'ground'), 'rumble', 0.6); a(wt(21, 'shake'), 'boom', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
