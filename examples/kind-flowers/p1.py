"""Part one: when someone is nice to you, a flower grows on your head."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *
from lh_cast import sock as lh_sock


def S1(t):
    w = bg_town('day').copy()
    ts, tn, tf, tg, th = wt(1, 'says'), wt(1, 'nice'), wt(1, 'flower'), wt(1, 'grows'), wt(1, 'head')
    ff(w, t, 250, 2330, 0.5, 'teacher', 'happy', [('tulip', 1, 0, 0)])
    ff(w, t, 1410, 2330, 0.62, 1, 'happy', [('blue', 1, 0, 0)])
    p = p_(t, tf - 0.06, tg - tf + 0.35)
    hop = 60 * math.sin(p_(t, tf, 0.4) * math.pi)
    ff(w, t, 500, 2690, 0.82, 'mom', 'happy' if not ts - 0.2 < t < tn + 0.3 or int(t * 7) % 2 else 'sing', [('violet', 1, 0, 0)])
    ff(w, t, 1130, 2690, 0.82, 'dad', 'happy' if t < tf else ('shock' if t < tg else 'laugh'), [('daisy', p, 0, 0)], hop=hop, fs=1.25)
    speech(w, 830, 1380, 1.0, p_(t, ts - 0.15, 0.25) * (1 - p_(t, tf + 0.5, 0.2)), ss=1.6)
    pollen(w, 1130, 1290, p_(t, tf, 0.9), seed=1)
    c = camlerp(t, [(0, 810, 1830, 1.06), (tn, 810, 1830, 1.12), (tf - 0.1, 960, 1780, 1.25), (th, 1060, 1720, 1.6), (BOUNDS[1], 1060, 1720, 1.66)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    th, td, tb, tm, ty = wt(2, 'Hazel'), wt(2, 'Dot'), wt(2, 'bee'), wt(2, 'moved'), wt(2, 'daisy')
    wave = 140 + 22 * math.sin(t * 10) if th - 0.2 <= t < td - 0.4 else 10
    bx, by = blossom_at(810, 2700 - (HZT - 46), 0.8, t)
    if t >= ty - 0.15:
        q = ease_out_back(p_(t, ty - 0.15, 0.3))
        plate = sign('DOT', 330, (255, 255, 240), (90, 50, 40), 120)
    draw_hazel(w, t, 810, 2700, 1.0, 'happy' if t < td else ('calm' if t > tm else 'happy'), (10, wave))
    q = p_(t, td - 0.25, 0.55)
    if q > 0:   # pops out from behind the daisy, then settles on it
        a = 1 - ease_io(p_(t, tb - 0.1, 0.5))
        ox = 260 * math.sin(ease_out(q) * math.pi * 0.5) * a
        draw_dot(w, t, bx + ox, by - 130 * ease_out(q) * 0.5 - 60, 0.5 * max(0.1, ease_out_back(q)), 'happy' if t < tm else 'cheer', sit=t > tb + 0.45)
    if t >= ty - 0.15:
        put(w, plate, bx + 150, by + 205, s=0.62 * ease_out_back(p_(t, ty - 0.15, 0.3)), ang=-7 + 4 * math.sin(t * 5), shadow=False, anchor='c')
    sparkles(w, bx, by - 60, p_(t, td, 0.9), spread=260, seed=3)
    c = camlerp(t, [(BOUNDS[1], 810, 1980, 1.5), (td - 0.5, 810, 1980, 1.55), (td + 0.1, 850, 1950, 1.42), (tm, 830, 1945, 1.45), (ty + 0.2, 840, 1940, 1.52), (BOUNDS[2], 840, 1940, 1.55)])
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'cheer', 'day')


@lru_cache(maxsize=1)
def classroom():
    img = bg_class().copy()
    paste(img, chalkboard(), 1010, 900)
    return img


def S4(t):
    w = classroom().copy()
    tt, tn, th, tp, tw, tr = wt(4, 'teacher'), wt(4, 'nice'), wt(4, 'handwriting'), wt(4, 'Pop'), wt(4, 'Now'), wt(4, 'roommate')
    ff(w, t, 1290, 2560, 0.86, 'teacher', 'sing' if tn - 0.1 < t < tp - 0.3 and int(t * 7) % 2 else 'happy', [('coral', 1, 0, 0)])
    up = ease_out_back(p_(t, tn - 0.5, 0.4))
    pk = p_(t, tp - 0.04, 0.4)
    x, yb, s = 560, 2640, 0.98
    top = yb - (HZT - 46) * s
    draw_hazel(w, t, x, yb, s, 'happy' if t < tp - 0.05 else ('shock' if t < tw else 'calm'), (8 + 62 * up * (t < tp), 8 + 62 * up * (t < tp)), fl=(('pink', pk, 105, -13), ('daisy', 1, -40, 8)), shadow=False)
    bx, by = blossom_at(x - 40 * s, top, 0.8 * s, t, 8)
    draw_dot(w, t, bx, by - 120, 0.42, 'happy' if t < tp else ('shock' if t < tw + 0.1 else 'cheer'), sit=True, ang=-14 * p_(t, tp, 0.2))
    put(w, desk(), 560, 2850, s=0.92, shadow=False)
    if t < tp + 0.2:
        put(w, notebook(), 560, lerp(2440, 2310, up), s=0.72, ang=-4 + 2 * math.sin(t * 4), shadow=False, anchor='c')
    if tn - 0.2 < t < tp:
        speech(w, 1010, 1330, 0.85, p_(t, tn - 0.2, 0.25), ss=1.5, tail=-1)
    pollen(w, 720, 1420, p_(t, tp, 0.9), seed=4)
    c = camlerp(t, [(BOUNDS[3], 860, 1900, 1.12), (th, 820, 1900, 1.2), (tp - 0.1, 700, 1800, 1.4), (tp + 0.25, 600, 1890, 1.45), (tr, 590, 1890, 1.52), (BOUNDS[4], 590, 1890, 1.55)])
    return cam(w, *c), {}


@lru_cache(maxsize=1)
def tile_sprs():
    return [rrect(90, 60, 14, (210, 80, 80), bevel=12), rrect(60, 60, 12, (180, 62, 66), bevel=10), rrect(110, 50, 14, (226, 100, 96), bevel=12)]


def S5(t):
    td, tg, ts, tde, tsu, tw, tr = wt(5, 'Dad'), wt(5, 'Grandma'), wt(5, 'soup'), wt(5, 'delicious'), wt(5, 'sunflower'), wt(5, 'went'), wt(5, 'roof')
    cut = tw - 0.1
    if t < cut:
        w = bg_home(False).copy()
        g = p_(t, tde - 0.05, 0.5)
        L = 60 + 260 * ease_out_back(g) + 1500 * ease_io(p_(t, tsu, cut - tsu + 0.1)) ** 1.5 if g > 0 else 0
        if L > 0:
            stalk(w, t, 1130, 2640 - (TOPS['grandma'] - 40) * 0.86, L, 0, 1.0 * max(0.15, g))
        folk(w, t, 1130, 2640, 0.86, 'grandma', 'laugh' if t >= tde else 'happy')
        folk(w, t, 480, 2640, 0.86, 'dad', 'sing' if t < tg or (ts - 0.4 < t < tde + 0.4 and int(t * 7) % 2) else ('laugh' if t > tde + 0.4 else 'happy'))
        draw_flowers(w, t, 480, 2640 - 1242 * 0.86, 0.86, [('blue', 1, 0, 0)], 0.8)
        put(w, table_spr(1500), 810, 2870, s=1.0, sy=0.9, shadow=False)
        put(w, soup_pot(False), 800, 2400 + 14, s=0.82, shadow=False); put(w, soup_pot(True), 800, 2400 + 14, s=0.82, shadow=False)
        for k in range(3):   # steam
            q = (t * 0.5 + k / 3) % 1
            put(w, puff_spr(), 740 + k * 60 + 30 * math.sin(q * 6 + k), 2080 - 300 * q, s=0.3 + 0.4 * q, alpha=0.5 * math.sin(q * math.pi), shadow=False, anchor='c')
        if tg < t < tsu:
            speech(w, 800, 1330, 0.85, p_(t, tde - 0.35, 0.25), ss=1.6)
        c = camlerp(t, [(BOUNDS[4], 700, 1990, 1.25), (ts, 780, 1980, 1.15), (tde, 820, 1880, 1.1), (tsu, 1000, 1700, 1.2), (cut, 1060, 1350, 1.35)])
        return cam(w, *c), {'warm': 0.3}
    w = bg_town('day', False).copy()
    hit = tr - 0.16
    g = ease_out_back(p_(t, hit, 0.6))
    hs = 2.5; hy = 2800
    if t >= hit:
        stalk(w, t, 840, hy - 400 * hs, 120 + 560 * g, 0, 1.9 * min(1, 0.4 + 0.6 * g), width=40)
    sh = 1 if hit - 0.3 < t < hit else 0
    put(w, house((255, 205, 220), False, 0), 810 + sh * 10 * math.sin(t * 80), hy, s=hs, sy=1 + 0.04 * math.sin(p_(t, hit - 0.2, 0.4) * math.pi))
    if t >= hit:
        for k in range(7):  # broken rim
            put(w, tile_sprs()[k % 3], 840 + (k - 3) * 44, hy - 408 * hs + 60 + abs(k - 3) * 26, s=1.0, ang=(k * 47) % 60 - 30, shadow=False, anchor='c')
    flyers(w, tile_sprs() * 5, 840, hy - 420 * hs, t, hit, spread=1000, up=1500, seed=5, s=1.0)
    poof(w, 840, hy - 420 * hs, p_(t, hit, 0.6), 1.0, seed=2)
    c = camlerp(t, [(cut, 810, 1900, 1.15), (hit, 810, 1850, 1.2), (hit + 0.3, 810, 1640, 1.02), (BOUNDS[5], 810, 1640, 1.06)])
    return cam(w, *c, shake=0.35 if hit <= t < hit + 0.35 else 0, t=t), {}


def S6(t):
    w = bg_bus().copy()
    tg, tr, tc, tw, tn, ts = wt(6, 'grumpy'), wt(6, 'rose'), wt(6, 'cried'), wt(6, 'week'), wt(6, 'named'), wt(6, 'Susan')
    x, yb, s = 760, 2860, 1.06
    face = 'grump' if t < tr - 0.3 else ('shock' if t < tc - 0.15 else 'cry')
    top = yb - (TOPS['driver'] - 26) * s
    p = p_(t, tr - 0.05, 0.4)
    hop = 10 * abs(math.sin(t * 14)) if tc < t < tn else 0
    plant(w, t, 'susan', x, top - hop, 0.62, p, 0)
    folk(w, t, x, yb, s, 'driver', face, hop=hop, shadow=False)
    if t < tr + 0.3:   # a small passenger says something nice
        kx = lerp(1800, 1330, ease_out(p_(t, tg - 0.7, 0.4)))
        ff(w, t, kx, 2800, 0.9, 2, 'happy', [('blue', 1, 0, 0)])
        speech(w, 1180, 1480, 0.85, p_(t, tr - 0.75, 0.25), tail=-1, ss=1.6)
    put(w, wheel(), 760, 2700, s=1.15, ang=6 * math.sin(t * 2), shadow=False)
    if tc - 0.05 <= t < tn + 0.2:
        for k in range(16):  # fountain tears
            q = ((t - tc) * 1.5 + k / 16) % 1
            sd = -1 if k % 2 else 1
            put(w, drop_spr(), x + sd * (90 + 420 * q), yb - 1090 * s - 220 * math.sin(q * 2.4) + 560 * q * q, s=1.25, alpha=1 - q ** 3, shadow=False, anchor='c')
    if t >= tn - 0.1:
        hearts(w, x, top - 200, p_(t, ts - 0.1, 1.4), n=5, seed=3, size=1.2)
    if t >= ts - 0.12:
        q = ease_out_back(p_(t, ts - 0.12, 0.3))
        put(w, sign('Susan', 430, (255, 236, 244), (200, 40, 90), 104), x + 250, top - 90, s=0.8 * q, ang=-6 + 3 * math.sin(t * 4), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[5], 860, 1940, 1.2), (tr - 0.1, 800, 1740, 1.35), (tc, 780, 1780, 1.3), (tw, 770, 1800, 1.4), (ts, 800, 1570, 1.85), (BOUNDS[6], 810, 1560, 1.9)])
    return cam(w, *c), {}


@lru_cache(maxsize=24)
def mayor_refl(face, j):
    c = Image.new('RGBA', (1000, 2100), (0, 0, 0, 0))
    if j:
        put(c, jungle(), 500, 2100 - TOPS['mayorb'] + 80, s=j / 8 / 0.9, shadow=False)
    c.alpha_composite(adult('mayorb', False, face), (150, 600))
    return c


def S7(t):
    tp, tm, ta, tn, tk, tu = wt(7, 'praised'), wt(7, 'mirror'), wt(7, 'all'), wt(7, 'Now'), wt(7, 'monkey'), wt(7, 'up')
    w = (bg_home(False) if t < ta - 0.1 or t >= tn - 0.1 else tint(bg_home(False), (20, 26, 80), 0.55)).copy()
    g = p_(t, tp, tn - tp)
    mx, my, ms = 560, 2740, 0.9
    top = my - (TOPS['mayorb'] - 30) * ms
    face = 'laugh' if t >= tn or int(t * 5) % 3 else 'happy'
    js = 0.14 + 0.96 * ease_io(g)
    if t < tp + 0.1:
        plant(w, t, 'violet', mx, top, 0.6, 1)
    sway = 2 * math.sin(t * 2)
    put(w, jungle(), mx, top + 46, s=js, ang=sway, shadow=False) if t >= tp else None
    if t >= tk - 0.1:
        q = p_(t, tk - 0.1, 0.35)
        put(w, monkey('cheer' if t >= tu - 0.1 else 'happy', arms='up' if t >= tu - 0.1 else 'out'), mx + 90 + 20 * math.sin(t * 5), top - 300 + 300 * (1 - ease_out_back(q)) - 30 * abs(math.sin(t * 7)), s=0.78, ang=7 * math.sin(t * 5), shadow=False)
        # leaves in front of the monkey
        put(w, jungle().crop((150, 330, 850, 760)), mx, top + 46, s=js, ang=sway, shadow=False)
    folk(w, t, mx, my, ms, 'mayorb', face)
    rx = 1230
    refl = in_mirror(mayor_refl(face, int(js * 8) if t >= tp else 0), 0.72, 350, 860 - 216)
    put(w, refl, rx, 2780, s=0.98)
    hearts(w, 960, 1900, p_(t, tp - 0.1, 1.6), n=5, seed=1, size=1.3)
    if t >= ta - 0.1 and t < tn - 0.1:
        hearts(w, 960, 1900, p_(t, ta, 1.1), n=5, seed=5, size=1.3)
    c = camlerp(t, [(BOUNDS[6], 880, 2000, 1.15), (tm, 860, 1960, 1.12), (tn, 760, 1780, 1.1), (tk, 660, 1580, 1.3), (BOUNDS[7], 640, 1540, 1.4)])
    return cam(w, *c), {}


ROW8 = ((230, 'mom', 0.62, 2480, 'pink'), (1400, 'baker', 0.6, 2490, 'tulip'), (400, 1, 0.8, 2760, 'blue'), (1270, 0, 0.8, 2760, 'coral'))


def S8(t):
    tt, tl, tm, tw = wt(8, 'Then'), wt(8, 'Lady'), wt(8, 'marched'), wt(8, 'town')
    u = ease_io(p_(t, tl - 0.6, tw - tl + 0.7))
    s = lerp(0.3, 0.86, u); yb = lerp(1960, 2740, u)
    w = desat(bg_town('day'), 0.75 * p_(t, tl - 0.2, 1.4))
    meadow(w, t, -9, n=14, seed=5) if t < tm else None
    if t >= tm:
        rnd = random.Random(5)
        falling(w, t, tm - 0.2, 400, 2300, 8, 2, 0, spread=260); falling(w, t, tm, 1250, 2300, 8, 5, 1, spread=260)
    step = math.sin(t * 8)
    draw_prickle(w, t, 815 + 10 * step, yb, s, 'smug', (24 + 20 * step, 24 - 20 * step), hop=26 * s * abs(step), ang=1.5 * step)
    for x, k, s_, y_, fk in ROW8:
        wl = t >= tm + 0.1
        ff(w, t, x, y_, s_, k, 'sad' if isinstance(k, int) and t > tm + 0.2 else ('shock' if not isinstance(k, int) and t >= tl else 'happy'), [(fk, 1, 0, (40 if x > 810 else -40) * ease_io(p_(t, tm, 0.6)) * -1, wl)])
    c = camlerp(t, [(BOUNDS[7], 815, 1960, 1.25), (tl, 815, 1800, 1.5), (tw, 815, 1800, 1.18), (BOUNDS[8], 815, 1800, 1.16)])
    return vig(cam(w, *c, shake=0.1 if abs(step) < 0.12 and t > tm else 0, t=t), 0.4), {}


def S9(t):
    tc, th, tm, ts, tw = wt(9, 'cactus'), wt(9, 'head'), wt(9, 'megaphone'), wt(9, 'size'), wt(9, 'cow')
    w = desat(bg_town('dusk'), 0.45).copy()
    px, pyb, ps = 1250, 2480, 0.8
    sq = 0.12 * math.sin(p_(t, tw - 0.05, 0.3) * math.pi)
    draw_prickle(w, t, px, pyb, ps, 'smug', (70 if t > tm - 0.3 else 14, 14), mood='angry' if tc - 0.1 < t < th + 0.6 else 'grump')
    roll = ease_out(p_(t, tm - 0.5, 0.5))
    if t > tm - 0.55:
        draw_mega(w, t, lerp(-700, 560, roll), 2520, 0.86, shake=1 if t < tm else 0)
    if t >= tw - 0.35:
        q = ease_out(p_(t, tw - 0.35, 0.35))
        put(w, cow(False), lerp(-500, 800, q), 2790 - 60 * math.sin(q * math.pi * 3) ** 2, s=0.92)
        big_word(w, 'moo?', 1060, 2130, p_(t, tw + 0.1, 1.3), 170, (255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[8], px, 1420, 1.6), (tc, px, 1394, 1.85), (th + 0.3, px, 1394, 1.9), (tm - 0.25, 860, 1850, 1.15), (ts, 800, 1950, 1.13), (tw + 0.2, 860, 2120, 1.12), (BOUNDS[9], 860, 2130, 1.14)])
    return vig(cam(w, *c), 0.4), {}


def yell_rig(w, t, t0, t1, px=1310, py=2560, ps=0.74, mx=1060, my=2640, ms=0.62):
    """Lady Prickle yelling to the left through the megaphone."""
    on = t0 - 0.05 <= t < t1
    draw_prickle(w, t, px, py, ps, 'yell' if on and int(t * 9) % 3 else 'smug', (82, 14), mood='angry' if on else 'grump', sy=1 + (0.02 * math.sin(t * 40) if on else 0))
    bx, by = draw_mega(w, t, mx, my, ms, shake=1 if on else 0)
    waves(w, bx, by, t, t0, t1, -1, 0.9, 900)
    return bx, by


def S10(t):
    ty, ts, tk, tg, tf = wt(10, 'Your'), wt(10, 'tastes'), wt(10, 'socks'), wt(10, "Grandma's"), wt(10, 'flopped')
    w = desat(bg_town('dusk'), 0.35).copy()
    gx, gyb, gs = 360, 2720, 0.86
    b = p_(t, tf - 0.1, 0.5)
    bend = 0.06 * math.sin(t * 30) * (ty < t < tk + 0.4) + (ease_out_back(b) if b > 0 else 0)
    wl = t >= tf + 0.12
    top = gyb - (TOPS['grandma'] - 40) * gs
    folk(w, t, gx, gyb, gs, 'grandma', 'happy' if t < ty else ('shock' if t < tf else 'sad'), ang=5 * p_(t, ty + 0.1, 0.2) * (1 - p_(t, tf - 0.3, 0.3)))
    stalk(w, t, gx, top, 400, max(0, bend) * 0.95, 0.95, wilt=wl, side=1)
    yell_rig(w, t, ty, tg - 0.35)
    if t >= tk - 0.3:
        flyers(w, [lh_sock()] * 5, 760, 2200, t, tk - 0.3, spread=650, up=900, seed=3, s=0.9, d=1.0)
    falling(w, t, tf, gx + 260, 1750, 10, 3, 1, spread=180)
    c = camlerp(t, [(BOUNDS[9], 1120, 1830, 1.35), (ty, 1080, 1830, 1.3), (tk, 800, 1900, 1.08), (tg, 560, 1840, 1.25), (tf, 480, 1800, 1.5), (BOUNDS[10], 480, 1800, 1.55)])
    return vig(cam(w, *c, shake=0.22 if ty <= t < tk + 0.5 else 0, t=t), 0.3), {}


def S11(t):
    ty, ts, tsn, tsl, tm, tk, tmo = wt(11, 'Your'), wt(11, 'speeches'), wt(11, 'snails'), wt(11, 'sleep'), wt(11, "mayor's"), wt(11, 'monkey'), wt(11, 'moved')
    w = desat(bg_town('dusk'), 0.35).copy()
    mx, myb, ms = 430, 2700, 0.84
    top = myb - (TOPS['mayorb'] - 30) * ms
    wl = t >= tm - 0.1
    q = p_(t, tm - 0.1, 0.5)
    put(w, jungle(wl), mx, top + 46, s=0.95, sy=1 - 0.45 * ease_out(q), ang=2 * math.sin(t * 2), shadow=False)
    if t < tm:
        put(w, monkey('happy' if t < ty else 'shock'), mx + 70, top - 250 - 20 * abs(math.sin(t * 6)), s=0.66, shadow=False)
        put(w, jungle(wl).crop((150, 330, 850, 760)), mx, top + 46, s=0.95, ang=2 * math.sin(t * 2), shadow=False)
    folk(w, t, mx, myb, ms, 'mayorb', 'sing' if t < ty + 0.2 else ('shock' if t < tm else 'sad'))
    yell_rig(w, t, ty, tm - 0.3)
    for k, (x, y, s) in enumerate(((190, 2740, 0.95), (640, 2730, 1.0), (930, 2780, 0.85))):
        qq = ease_out(p_(t, tsn - 0.35 + k * 0.1, 0.35))
        if qq > 0 and t < tmo + 2:
            put(w, snail(), x, y + 12 * math.sin(t * 2.5 + k) * 0.3 + (1 - qq) * 300, s=s, sy=1 + 0.05 * math.sin(t * 3 + k))
            if t >= tsl - 0.1:
                zzz(w, t + k * 0.3, x + 70, y - 190, 0.7)
    if t >= tm:   # the monkey leaves with a suitcase
        dn = p_(t, tm, 0.45)
        wk = max(0, t - tmo + 0.1)
        x = mx + 90 + 190 * ease_out(dn) + 430 * wk
        y = lerp(top - 250, 2700, dn * dn)
        st = abs(math.sin(t * 10)) if wk > 0 else 0
        put(w, monkey('sad', True, arms='down'), x, y - 34 * st, s=0.9, ang=4 * math.sin(t * 10) if wk else 0, shadow=dn >= 1)
    falling(w, t, tm - 0.1, mx, 1400, 10, 5, 0, spread=350)
    c = camlerp(t, [(BOUNDS[10], 1120, 1830, 1.35), (ts, 1060, 1840, 1.3), (tsn, 800, 2080, 1.1), (tsl + 0.3, 780, 2100, 1.12), (tm, 560, 1980, 1.12), (tmo, 760, 2060, 1.25), (BOUNDS[11], 860, 2080, 1.28)])
    return vig(cam(w, *c, shake=0.2 if ty <= t < tsn else 0, t=t), 0.3), {}


def S12(t):
    tb, tm, tl, tf = wt(12, 'By'), wt(12, 'mine'), wt(12, 'last'), wt(12, 'flower')
    w = desat(bg_town('dusk'), 0.8).copy()
    for x, k, s_, y_ in ((250, 'mom', 0.6, 2420), (620, 'baker', 0.56, 2360), (1020, 'teacher', 0.56, 2360), (1390, 'grandma', 0.6, 2430), (180, 'driver', 0.74, 2700), (1440, 'mayorb', 0.74, 2700)):
        folk(w, t, x, y_, s_, k, 'sad')
    rnd = random.Random(8)
    for k in range(26):
        put(w, petal_spr(k % 2), rnd.uniform(60, 1560), rnd.uniform(2450, 2840), s=0.7, ang=rnd.uniform(0, 180), shadow=False, anchor='c')
    w = desat(w, 0.6)
    g = soft_shadow(900, 900, alpha=0.5 * p_(t, tm - 0.1, 0.6), blur=150)
    safe_paste(w, flat(g.split()[3], (255, 240, 170)), 810, 1650)
    draw_hazel(w, t, 810, 2760, 0.92, 'happy' if t < BOUNDS[11] else ('sad' if t < tm else 'nervous'), (8, 8), dots='worried')
    c = camlerp(t, [(BOUNDS[11], 810, 2010, 1.05), (tm - 0.2, 810, 2010, 1.08), (tf, 810, 2050, 1.46), (BOUNDS[12], 810, 2050, 1.5)])
    return vig(cam(w, *c), 0.4), {}


def S13(t): return side_closeup(t, ls(13), 'worried', 'gray', confetti=False)


def S14(t):
    tc, tb, td, ts, tp, tr, tw = wt(14, 'climbed'), wt(14, 'bus'), wt(14, 'driver'), wt(14, 'Susan'), wt(14, 'prettiest'), wt(14, 'rose'), wt(14, 'town')
    gray = 0.55 * (1 - 0.6 * p_(t, tp, 1.2))
    w = desat(bg_bus(), gray).copy()
    x, yb, s = 1040, 2860, 1.0
    q = p_(t, tc - 0.15, 0.7)
    hx = lerp(-250, 480, ease_out(q))
    folk(w, t, x, yb, s, 'driver', 'sad' if t < ts - 0.1 else ('shock' if t < tp - 0.1 else 'cry'), shadow=False)
    put(w, wheel(), 1060, 2740, s=1.0, ang=2 * math.sin(t), shadow=False)
    draw_hazel(w, t, hx, 2800, 1.0, ('talk' if int(t * 6) % 2 else 'happy') if t >= ts - 0.3 else 'determined', (8, 70 if t >= ts - 0.4 else 8), dy=110 * abs(math.sin(q * math.pi * 2)) if q < 1 else 0, dots='happy' if t >= td else 'worried')
    if t >= ts - 0.25:
        think(w, 960, 1060, 0.8, p_(t, ts - 0.25, 0.35), blossom('susan'), 0.95, tail=-1)
    hearts(w, 1040, 1800, p_(t, tp - 0.1, 1.5), n=5, seed=2, size=1.2)
    c = camlerp(t, [(BOUNDS[13], 760, 1960, 1.1), (td, 800, 1960, 1.14), (ts, 780, 1890, 1.08), (tp, 800, 1890, 1.1), (BOUNDS[14], 810, 1890, 1.12)])
    return cam(w, *c), {}


def S15(t):
    tp, ts, tso, tb1, tb2, td, tw, tbl = wt(15, 'Pop'), wt(15, 'Susan'), wt(15, 'So'), wt(15, 'baker'), wt(15, 'baker', 1), wt(15, 'Dad'), wt(15, 'whole'), wt(15, 'bloomed')
    if t < tso - 0.15:
        w = desat(bg_bus(), 0.15).copy()
        x, yb, s = 810, 2860, 1.06
        top = yb - (TOPS['driver'] - 26) * s
        plant(w, t, 'susan', x, top, 0.85, p_(t, tp - 0.03, 0.4))
        folk(w, t, x, yb, s, 'driver', 'shock' if t < ts - 0.1 else 'cry', shadow=False, hop=50 * math.sin(p_(t, tp, 0.35) * math.pi))
        put(w, wheel(), 830, 2720, s=1.1, shadow=False)
        pollen(w, x, top - 300, p_(t, tp, 1.0), seed=3, size=1.2)
        hearts(w, x, top - 100, p_(t, ts, 1.4), n=5, seed=3, size=1.2)
        return cam(w, 810, lerp(1640, 1600, p_(t, tp, 0.5)), 1.35 + 0.15 * p_(t, tp, 0.6)), {}
    g = p_(t, tw - 0.3, 0.9)
    w = desat(bg_town('day'), 0.6 * (1 - g))
    if t >= tw - 0.1:
        meadow(w, t, tw - 0.1, d=tbl - tw + 0.3, n=30, seed=7, s=0.55)
        for i, (x, k, s_, y_) in enumerate(((250, 'mom', 0.5, 2160), (1400, 'teacher', 0.5, 2160))):
            ff(w, t, x, y_, s_, k, 'laugh', [(ALLK[i * 3 + 2], p_(t, tw + i * 0.15, 0.35), 0, 0)])
    h1 = ease_io(p_(t, tb1 - 0.45, 0.35)); h2 = ease_io(p_(t, td - 0.4, 0.35))
    s = 0.86; y = 2700
    bx = 830 + 110 * h2
    dx = lerp(220, 520 + 120 * h2, h1)
    lean1 = 7 * h1; lean2 = 7 * h2
    ff(w, t, 1330 - 110 * h2, y, s, 'dad', 'happy' if t < td else 'laugh', [('blue', p_(t, td + 0.05, 0.35), 0, 0)], ang=lean2 * 0.7, hop=40 * abs(math.sin(t * 7)) if t >= tbl else 0)
    ff(w, t, bx, y + 14, s, 'baker', 'shock' if tb1 - 0.2 < t < tb1 + 0.15 else 'laugh', [('tulip', p_(t, tb1 + 0.1, 0.35), 0, 0)], ang=-lean2 + lean1 * 0.4, hop=40 * abs(math.sin(t * 7 + 1)) if t >= tbl else 0)
    ff(w, t, dx, y + 26, s, 'driver', 'cry' if t < tw else 'laugh', [('susan', 1, 0, 0)], ang=-lean1 * (1 - h2 * 0.5), hop=40 * abs(math.sin(t * 7 + 2)) if t >= tbl else 0)
    for tt, hx, sd in ((tb1, 700, 1), (td, 1130, 2)):
        hearts(w, hx, 1480, p_(t, tt, 1.3), n=5, seed=sd, size=1.5)
    pollen(w, bx, 1300, p_(t, tb1 + 0.1, 0.8), seed=6); pollen(w, 1220, 1430, p_(t, td + 0.05, 0.8), seed=8)
    c = camlerp(t, [(tso - 0.15, 560, 1850, 1.3), (tb1, 640, 1830, 1.3), (tb2 + 0.1, 860, 1830, 1.25), (td + 0.2, 1000, 1830, 1.25), (tw + 0.1, 810, 1850, 1.05), (BOUNDS[15], 810, 1850, 1.06)])
    return cam(w, *c), {'confetti': tbl} if t >= tbl else {}


def S16(t):
    tl, tt, tb, tg, ts, tgr, ti, tm = wt(16, 'Lady'), wt(16, 'took'), wt(16, 'breath'), wt(16, "Grandma's"), wt(16, 'sunflower'), wt(16, 'grew'), wt(16, 'into'), wt(16, 'megaphone')
    w = bg_town('day').copy()
    meadow(w, t, -9, n=20, seed=7, s=0.5)
    inh = ease_io(p_(t, tt, tb + 0.3 - tt)) * (1 - p_(t, tm, 0.2))
    px, pyb, ps = 1320, 2600, 0.76
    mx, myb, ms = 960, 2680, 0.7
    plug = t >= tm - 0.05
    draw_prickle(w, t, px, pyb, ps, 'shut' if tt < t < tb + 0.4 else ('smug' if t < tgr else 'shock'), (82, 14 + 20 * inh), mood='grump' if t < tgr else 'shock', sx=1 + 0.22 * inh, sy=1 + 0.03 * inh)
    bx, by = draw_mega(w, t, mx, myb, ms, shake=0.8 if tm <= t < tm + 0.3 else 0)
    if tt < t < tg - 0.2:   # air rushing in
        d = ImageDraw.Draw(w); rnd = random.Random(int(t * 15))
        for k in range(12):
            a = rnd.uniform(0, 6.28); r = rnd.uniform(260, 560); fx, fy = prk_face(px, pyb, ps)
            d.line([(fx + math.cos(a) * r, fy + 80 + math.sin(a) * r), (fx + math.cos(a) * (r - 120), fy + 80 + math.sin(a) * (r - 120))], fill=(255, 255, 255, 170), width=10)
    gx, gyb, gs = 250, 2780, 0.74
    if t >= tg - 0.35:
        hop = 0
        q0 = ease_out(p_(t, tg - 0.35, 0.35)); gx = lerp(-250, 250, q0)
        top = gyb - (TOPS['grandma'] - 40) * gs
        g = ease_io(p_(t, ts - 0.1, tm - ts + 0.08))
        pts = [(gx, top), (gx - 20, top - 260), (gx + 60, top - 520), (gx + 260, top - 560), (gx + 400, top - 330), (lerp(gx + 300, bx - 190, 1), by - 60), (bx - 60, by), (bx + 40, by)]
        path = smooth([(float(a), float(b)) for a, b in pts], 14)
        L = 220 + (np.hypot(*np.diff(path, axis=0).T).sum() - 220) * g
        pp = cut(path, L)
        vine(w, [tuple(v) for v in pp[::6]] + [tuple(pp[-1])], 34, GREEN_D)
        ex, ey = pp[-1]; ddx, ddy = pp[-1] - pp[max(0, len(pp) - 8)]
        ang = -math.degrees(math.atan2(ddx, -ddy))
        for k in range(1, 5):
            m_ = pp[int(len(pp) * k / 5.5)]
            put(w, leaf_spr(), m_[0] + (46 if k % 2 else -46), m_[1], s=0.8, ang=30 if k % 2 else -30, shadow=False, anchor='c')
        put(w, blossom('sun'), ex, ey, s=1.05 + (0.35 if plug else 0.2 * g), ang=ang if not plug else 0, sx=0.8 if plug else 1, shadow=False, anchor='c')
        folk(w, t, gx, gyb, gs, 'grandma', 'happy' if t < tgr else 'laugh')
    shockwave(w, bx, by, p_(t, tm - 0.02, 0.5), 600)
    sparkles(w, bx, by, p_(t, tm, 0.8), spread=340, seed=4)
    c = camlerp(t, [(BOUNDS[15], 1150, 1800, 1.35), (tb, 1200, 1680, 1.5), (tg - 0.4, 1150, 1720, 1.4), (tg, 600, 1880, 1.12), (tgr, 740, 1880, 1.1), (tm, 880, 1960, 1.2), (BOUNDS[16], 890, 1960, 1.22)])
    return cam(w, *c, shake=0.25 if tm <= t < tm + 0.25 else 0, t=t), {}


def S17(t):
    ts, ta, tw, tc = wt(17, 'squeak'), wt(17, 'And'), wt(17, 'whole'), wt(17, 'cheered')
    w = bg_town('day').copy()
    meadow(w, t, -9, n=24, seed=7, s=0.5)
    if t < ta - 0.15:
        on = wt(17, 'went') - 0.1 <= t < ts - 0.1
        draw_prickle(w, t, 1300, 2560, 0.78, 'yell' if on else ('shut' if t < ts - 0.2 else 'shock'), (82, 14), mood='angry' if on else 'shock', sx=1.04 if on else 1)
        bl = 0.12 * p_(t, BOUNDS[16], ts - BOUNDS[16] - 0.1) * (1 - p_(t, ts - 0.05, 0.1))
        bx, by = draw_mega(w, t, 870, 2680, 0.82, shake=1.2 if on else 0, sq=bl - 0.06 * math.sin(p_(t, ts, 0.3) * math.pi))
        put(w, blossom('sun'), bx, by, s=1.55 + bl * 2, sx=0.8, ang=4 * math.sin(t * 30) if on else 0, shadow=False, anchor='c')
        vine(w, [(bx - 700, by + 80), (bx - 400, by - 60), (bx - 150, by)], 40, GREEN_D)
        put(w, blossom('sun'), bx, by, s=1.55 + bl * 2, sx=0.8, shadow=False, anchor='c')
        if t >= ts - 0.05:
            for k in range(3):
                q = p_(t, ts + k * 0.08, 0.7)
                if 0 < q < 1:
                    put(w, puff_spr(), bx - 60 - 160 * q, by - 260 - 130 * q - 60 * k, s=0.2 + 0.35 * q, alpha=1 - q, shadow=False, anchor='c')
        c = camlerp(t, [(BOUNDS[16], 890, 1950, 1.15), (ts, 900, 1950, 1.2), (ta, 900, 1940, 1.18)])
        return cam(w, *c, shake=0.2 if on else 0, t=t), {}
    j = lambda k: 80 * abs(math.sin(t * 7 + k))
    for i, (x, k, s_, y_, fk) in enumerate(((250, 'mom', 0.62, 2420, 'violet'), (640, 'teacher', 0.58, 2370, 'coral'), (1000, 'dad', 0.58, 2370, 'blue'), (1390, 'mayorb', 0.62, 2420, 'pink'), (240, 'driver', 0.76, 2740, 'susan'), (1400, 'baker', 0.74, 2740, 'tulip'))):
        ff(w, t, x, y_, s_, k, 'laugh', [(fk, 1, 0, 0)], hop=j(i) if t >= tw - 0.2 else 0)
    draw_hazel(w, t, 810, 2770, 0.9, 'happy', (150, 150), dy=j(2.5) if t >= tw - 0.2 else 0, dots='cheer')
    return cam(w, 810, 2020, 1.08 + 0.06 * p_(t, ta, 1.5)), {'confetti': tc - 0.1} if t >= tc - 0.1 else {}


def S18(t): return side_closeup(t, ls(18), 'cheer', 'day')


def S19(t):
    tl, td, tw, tb, to, tf = wt(19, 'leaned'), wt(19, 'down'), wt(19, 'whispered'), wt(19, 'bee'), wt(19, 'only'), wt(19, 'flower')
    g = p_(t, BOUNDS[18], tw - BOUNDS[18])
    w = desat(bg_town('dusk'), 0.15 + 0.6 * g).copy()
    ln = ease_io(p_(t, tl - 0.15, td - tl + 0.35))
    hx, hy, hs = 470, 2760, 0.96
    px, pyb, ps = 1250, 2760, 0.8
    face = 'smug' if t < tw + 0.2 or int(t * 7) % 2 else 'talk'
    draw_prickle(w, t, px, pyb, ps, face, (14, 14), ang=27 * ln)
    draw_hazel(w, t, hx, hy, hs, 'happy' if t < tl else ('nervous' if t < tb else 'sad'), (8, 8))
    bx, by = blossom_at(hx, hy - (HZT - 46) * hs, 0.8 * hs, t)
    draw_dot(w, t, bx - 60 - 60 * p_(t, tb, 0.4), by - 120 + 20 * p_(t, tb, 0.4), 0.42, 'happy' if t < tw else ('shock' if t < tf else 'sad'), sit=t < tb)
    c = camlerp(t, [(BOUNDS[18], 860, 1880, 1.08), (td, 720, 1960, 1.2), (tw, 660, 2010, 1.32), (tb, 640, 2020, 1.36), (tf, 560, 2030, 1.48), (BOUNDS[19], 550, 2030, 1.52)])
    return vig(cam(w, *c), 0.2 + 0.4 * g), {}


def S20(t):
    td, tf, to, ta, tl, tu, tdo, tg = wt(20, 'daisy'), wt(20, 'fell'), wt(20, 'off'), wt(20, 'And'), wt(20, 'looked'), wt(20, 'up'), wt(20, 'Dot'), wt(20, 'gone')
    w = desat(bg_town('dusk'), 0.75).copy()
    hx, hy, hs = 810, 2740, 1.0
    top = hy - (HZT - 46) * hs
    q = max(0, t - tf + 0.05)
    tl_ = tf - 0.05
    face = 'nervous' if t < tf else ('shock' if t < ta else ('sad' if t < tu - 0.1 else ('shock' if t < tg else 'sad')))
    arms = (8, 8) if t < tu - 0.2 or t >= tg else (40, 40)
    if t < tl_:
        draw_hazel(w, t, hx, hy, hs, face, arms, fl=(('daisy', 1, 0, -22 * p_(t, td, tl_ - td), t > td + 0.1),))
    else:
        draw_hazel(w, t, hx, hy, hs, face, arms, fl=())
        ph = min(q, 1.0)
        x = hx + 300 * ph; y = min(top - 100 - 260 * q + 1500 * q * q, 2660)
        land = y >= 2660
        put(w, flower('daisy', True), x if not land else hx + 330, y, s=0.8, ang=-22 - 200 * ph if not land else -86, shadow=False, anchor='c')
    if t >= tf:
        falling(w, t, tf, hx + 60, top - 250, 9, 3, 0, spread=160)
    if t >= tdo - 0.05:   # her empty spot: dashed outline of a bee
        a = p_(t, tdo - 0.05, 0.3)
        d = ImageDraw.Draw(w); cx_, cy_ = hx, top - 330
        for k in range(16):
            a0 = k / 16 * 360 + t * 20
            d.arc([cx_ - 120, cy_ - 112, cx_ + 120, cy_ + 112], a0, a0 + 13, fill=(255, 255, 255, int(230 * a)), width=12)
    c = camlerp(t, [(BOUNDS[19], 810, 1990, 1.45), (tf, 810, 1990, 1.45), (to + 0.2, 900, 2180, 1.3), (ta, 880, 2180, 1.33), (tu, 810, 1960, 1.42), (tdo, 810, 1960, 1.42), (BOUNDS[20], 810, 1990, 1.08)])
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(cam(w, *c), 0.6), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'says'), 'pop', 0.4, -0.1); a(wt(1, 'flower'), 'pop', 0.65); a(wt(1, 'flower'), 'sparkle', 0.45); a(wt(1, 'head'), 'whoosh', 0.2, -0.2)
    a(wt(2, 'Hazel'), 'pop', 0.35); a(wt(2, 'Dot'), 'pop', 0.5, -0.15); a(wt(2, 'Dot'), 'sparkle', 0.35); a(wt(2, 'daisy'), 'pop', 0.45, -0.1)
    for i in (3, 18):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'nice'), 'pop', 0.3, -0.2); a(wt(4, 'Pop'), 'pop', 0.7); a(wt(4, 'Pop'), 'sparkle', 0.4); a(wt(4, 'roommate'), 'tickle', 0.25)
    a(wt(5, 'delicious'), 'pop', 0.5); a(wt(5, 'sunflower'), 'whoosh', 0.45); a(wt(5, 'through'), 'rumble', 0.4, -0.2); a(wt(5, 'roof'), 'boom', 0.65, -0.16); a(wt(5, 'roof'), 'poof', 0.5, -0.12)
    a(wt(6, 'grumpy'), 'trombone', 0.16); a(wt(6, 'rose'), 'pop', 0.65); a(wt(6, 'cried'), 'tickle', 0.3); a(wt(6, 'cried'), 'trombone', 0.22, 0.3); a(wt(6, 'Susan'), 'pop', 0.45, -0.1); a(wt(6, 'Susan'), 'sparkle', 0.5)
    a(wt(7, 'praised'), 'pop', 0.4); a(wt(7, 'mirror'), 'sparkle', 0.35)
    for k in range(5):
        a(wt(7, 'all'), 'pop', 0.25, -0.2 + k * 0.16)
    a(wt(7, 'monkey'), 'pop', 0.65, -0.08); a(wt(7, 'up'), 'tickle', 0.45, -0.1)
    a(ls(8), 'wind', 0.45); a(wt(8, 'Lady'), 'stinger', 0.4)
    for k in range(4):
        a(wt(8, 'marched'), 'boom', 0.25, k * 0.39)
    a(wt(9, 'cactus'), 'stinger', 0.35); a(wt(9, 'megaphone'), 'rolling', 0.5, -0.5); a(wt(9, 'megaphone'), 'boom', 0.4); a(wt(9, 'cow'), 'pop', 0.5, -0.2); a(wt(9, 'cow'), 'trombone', 0.25, 0.15)
    for i in (10, 11):
        a(wt(i, 'Your'), 'rumble', 0.5, -0.05); a(wt(i, 'Your'), 'whoosh', 0.45); a(wt(i, 'Your'), 'boom', 0.35)
    a(wt(10, 'socks'), 'pop', 0.5, -0.25); a(wt(10, 'socks'), 'whoosh', 0.3); a(wt(10, 'flopped'), 'trombone', 0.4); a(wt(10, 'flopped'), 'poof', 0.35, 0.2)
    a(wt(11, 'snails'), 'pop', 0.35, -0.2); a(wt(11, 'snails'), 'pop', 0.35, -0.05); a(wt(11, 'sleep'), 'tickle', 0.15); a(wt(11, "mayor's"), 'whoosh', 0.35); a(wt(11, 'monkey'), 'pop', 0.4); a(wt(11, 'moved'), 'trombone', 0.3)
    a(ls(12), 'wind', 0.4); a(wt(12, 'last'), 'sparkle', 0.3)
    a(ls(13), 'trombone', 0.18, 0.3)
    a(wt(14, 'climbed'), 'whoosh', 0.3); a(wt(14, 'climbed'), 'pop', 0.3, 0.35); a(wt(14, 'Susan'), 'pop', 0.45, -0.2); a(wt(14, 'prettiest'), 'sparkle', 0.45)
    a(wt(15, 'Pop'), 'pop', 0.75); a(wt(15, 'Pop'), 'sparkle', 0.5); a(wt(15, 'baker'), 'pop', 0.5, 0.1); a(wt(15, 'Dad'), 'pop', 0.5, 0.05)
    for k in range(8):
        a(wt(15, 'whole'), 'pop', 0.22, k * 0.14)
    a(wt(15, 'bloomed'), 'sparkle', 0.5); a(wt(15, 'bloomed'), 'cheer', 0.3)
    a(wt(16, 'took'), 'wind', 0.5); a(wt(16, "Grandma's"), 'pop', 0.35, -0.2); a(wt(16, 'grew'), 'whoosh', 0.45, -0.1); a(wt(16, 'megaphone'), 'boom', 0.5); a(wt(16, 'megaphone'), 'pop', 0.6)
    a(wt(17, 'went'), 'rumble', 0.4, -0.1); a(wt(17, 'squeak'), 'tickle', 0.5); a(wt(17, 'squeak'), 'poof', 0.4); a(wt(17, 'cheered'), 'cheer', 0.6, -0.1)
    a(wt(19, 'leaned'), 'wind', 0.35); a(wt(19, 'whispered'), 'stinger', 0.3)
    a(wt(20, 'fell'), 'whoosh', 0.35); a(wt(20, 'off'), 'trombone', 0.25, 0.1); a(wt(20, 'Dot'), 'stinger', 0.35); a(wt(20, 'gone'), 'boom', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
