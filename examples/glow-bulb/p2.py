"""Part two: Mister Snuff's secret."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from glib import *


@lru_cache(maxsize=2)
def print_spr():
    c = Image.new('RGBA', (160, 110), (0, 0, 0, 0))
    paste(c, ellipse(110, 60, (120, 120, 150), bevel=10), 80, 60)
    paste(c, ellipse(50, 40, (120, 120, 150), bevel=8), 80, 18)
    return c


def footprints(w, t, x0, y0, x1, y1, n, vis, seed=0):
    for k in range(n):
        q = k / (n - 1)
        a = vis(q)
        if a <= 0.02:
            continue
        x = lerp(x0, x1, q) + (40 if k % 2 else -40); y = lerp(y0, y1, q)
        put(w, print_spr(), x, y, s=lerp(1.0, 0.45, q), alpha=a, shadow=False, anchor='c')


def beam(w, x, y, x1, y1, spread, amt):
    if amt <= 0.01:
        return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon([(x, y - 60), (x1, y1 - spread), (x1, y1 + spread), (x, y + 60)], fill=(255, 244, 170, int(120 * amt)))
    w.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))


def S1(t):
    tl, tm, ts, tw, tt, td = wt(1, 'Last'), wt(1, 'Mister'), wt(1, 'snuffed'), wt(1, 'Wick'), wt(1, 'took'), wt(1, 'dark')
    w = bg_dark(0.75, True).copy()
    q = ease_in_(p_(t, tt - 0.2, 1.6))
    sx = lerp(1150, 1900, q)
    draw_snuff(w, t, sx, 2800, 0.8, 'smug', (14, 14), hop=40 * abs(math.sin(t * 8)) if t > tt else 0)
    draw_wick(w, t, sx + 200 * 0.8, 2800 - 1060 * 0.8, 0.42, 'sad', lit=False, gray=True, shadow=False)
    draw_leo(w, t, 450, 2780, 0.95, 'sad', (8, 120) if t > tt else (8, 8))
    w = darken(w, 0.3 * p_(t, td, 0.6))
    c = camlerp(t, [(0, 950, 1900, 1.25), (tw, 1150, 1800, 1.45), (tt, 900, 1950, 1.05), (BOUNDS[1], 700, 1950, 1.1)])
    return vig(cam(w, *c), 0.4), {}


def ease_in_(x):
    return x * x


def S2(t):
    tf, tv, td, tr, te, tm = wt(2, 'footprints'), wt(2, 'vanished'), wt(2, 'dark'), wt(2, 'remembered'), wt(2, 'embarrassing'), wt(2, 'moment')
    w = bg_dark(0.75, True).copy()
    fade = p_(t, tv - 0.1, 0.9)
    footprints(w, t, 700, 2850, 1100, 2150, 9, lambda q: 0.9 * (1 - fade * min(1, q * 2.5)) if t > tf - 0.3 else 0)
    face = 'sad' if t < tr else ('determined' if t < te else 'nervous')
    draw_leo(w, t, 450, 2820, 0.95, face, (8, 8) if t < tr else (30, 150))
    if t >= tr - 0.1:
        think(w, 1050, 1300, 0.9, p_(t, tr - 0.1, 0.35), bulb_spr(), ss=0.8)
        qmark(w, 1050, 1220, 1.0, p_(t, tr, 0.4)) if False else None
    c = camlerp(t, [(BOUNDS[1], 800, 2300, 1.25), (tv, 900, 2400, 1.2), (td, 900, 2350, 1.15), (tr, 750, 1950, 1.05), (BOUNDS[2], 750, 1950, 1.08)])
    return vig(cam(w, *c), 0.4), {}


def S3(t):
    tw, tl, tww, ts, tb = wt(3, 'waved'), wt(3, 'lady'), wt(3, 'waving'), wt(3, 'somebody'), wt(3, 'behind')
    w = bg_town('day').copy()
    pal = (t * 3) % 1
    wave = 140 + 22 * math.sin(t * 10)
    g = ease_out(p_(t, tb, 0.5))
    lx = lerp(1300, 1150, ease_out(p_(t, tww, 0.6)))
    gfolk(w, t, lx, 2740, 0.9, 'librarian', 'laugh', ang=0)
    # somebody behind Leo walks in from the left at "somebody"
    bx = lerp(-300, 330, ease_out(p_(t, ts - 0.3, 0.7)))
    gfolk(w, t, bx, 2740, 0.9, 'grandma', 'laugh')
    draw_leo(w, t, 700, 2780, 0.85, 'happy' if t < tb else 'nervous', (8, wave if t < tb + 0.2 else 20), glow=g)
    c = camlerp(t, [(BOUNDS[2], 800, 1950, 1.1), (tl, 950, 1900, 1.15), (ts, 700, 1950, 1.02), (tb, 650, 1950, 1.1), (BOUNDS[3], 650, 1950, 1.12)])
    img = cam(w, *c)
    img = Image.blend(img, Image.new('RGBA', img.size, (255, 230, 190, 255)), 0.12)
    return vig(img, 0.3), {}


def S4(t):
    td, tl, tf = wt(4, 'Ding'), wt(4, 'lit'), wt(4, 'flashlight')
    w = bg_dark(0.75, True).copy()
    g = ease_out(p_(t, td, 0.3))
    beam(w, 560, 2000, 1700, 2400, 520, g)
    footprints(w, t, 800, 2850, 1500, 2150, 9, lambda q: 0.9 * g)
    draw_leo(w, t, 450, 2800, 0.95, 'giggle' if t > td else 'nervous', (8, 70), glow=1.4 * g)
    ding_fx(w, t, td, 450, 1350, 1.0)
    c = camlerp(t, [(BOUNDS[3], 600, 1900, 1.25), (td, 600, 1900, 1.2), (tf, 900, 2050, 1.0), (BOUNDS[4], 900, 2050, 1.02)])
    return cam(w, *c, shake=0.2 if td <= t < td + 0.25 else 0, t=t), {}


@lru_cache(maxsize=1)
def dark_house():
    w = bg_dark(0.8, True).copy()
    hs = house((90, 80, 110), False, 3)
    put(w, hs, 810, 2700, s=3.4, sy=1.6)
    return darken(w, 0.25)


def S5(t):
    tf, tl, tt, td, th, tlo, tdo = wt(5, 'footprints'), wt(5, 'led'), wt(5, 'tall'), wt(5, 'dark'), wt(5, 'hundred'), wt(5, 'locks'), wt(5, 'door')
    w = dark_house().copy()
    q = ease_out_back(p_(t, th - 0.1, 0.4))
    put(w, door_locks(), 810, 2700, s=0.75 + 0.05 * q, shadow=False)
    draw_leo(w, t, 300, 2860, 0.7, 'shock' if t > th else 'nervous', (8, 8), glow=0.7)
    for k in range(6):
        qq = p_(t, tlo - 0.1 + k * 0.08, 0.2)
        if 0 < qq < 1:
            sparkles(w, 640 + (k * 97) % 330, 2050 + (k * 173) % 600, qq, spread=80, n=3, seed=k)
    c = camlerp(t, [(BOUNDS[4], 810, 1700, 1.0), (tt, 810, 1500, 1.0), (td, 810, 1700, 1.02), (th, 810, 2300, 1.5), (tlo, 810, 2300, 1.7), (BOUNDS[5], 810, 2300, 1.75)])
    return cam(w, *c), {}


@lru_cache(maxsize=1)
def snuff_room():
    w = bg_home(True).copy()
    w = darken(w, 0.55, (30, 26, 60))
    put(w, photo_frame(), 1200, 1500, s=0.75, shadow=False)
    put(w, table_spr(900), 810, 2760, s=1.0, sy=0.9, shadow=False)
    return w


def jar_wick(w, t, x, y, s, lit=False, mood='sad', glow=0.0):
    put(w, jar_spr(), x, y, s=s, shadow=False)
    draw_wick(w, t, x, y - 40 * s, 0.8 * s, mood, lit=lit, gray=not lit, shadow=False)
    put(w, jar_spr(True), x, y, s=s, shadow=False, alpha=0.9)


def S6(t):
    ti, tw, ts, tj, tc, tg = wt(6, 'Inside'), wt(6, 'Wick'), wt(6, 'sitting'), wt(6, 'jar'), wt(6, 'cold'), wt(6, 'gray')
    w = snuff_room().copy()
    jar_wick(w, t, 810, 2380, 1.0)
    draw_leo(w, t, 380, 2850, 0.8, 'shock' if t > tw else 'nervous', (8, 8), glow=0.5)
    c = camlerp(t, [(BOUNDS[5], 810, 1900, 1.0), (tw, 700, 2100, 1.3), (tj, 700, 2150, 1.4), (tg, 720, 2150, 1.45), (BOUNDS[6], 720, 2150, 1.47)])
    return vig(cam(w, *c), 0.3), {}


def S7(t):
    tst, tf, tgo, ths, tn, tgl = wt(7, 'stepped'), wt(7, 'front'), wt(7, 'Go'), wt(7, 'home'), wt(7, 'Nobody'), wt(7, 'glows')
    w = snuff_room().copy()
    jar_wick(w, t, 810, 2380, 1.0)
    sx = lerp(1900, 900, ease_out(p_(t, tst - 0.2, 0.7)))
    talk = (tgo - 0.1 < t < ths + 0.3) or (tn - 0.1 < t < tgl + 0.5)
    draw_snuff(w, t, sx, 2850, 0.95, ('yell' if int(t * 7) % 2 else 'grump') if talk else 'grump', (14, 14) if not talk else (14, 60))
    draw_leo(w, t, 260, 2850, 0.75, 'shock', (8, 8), glow=0.5)
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.05), (tf, 900, 1700, 1.15), (tgo, 900, 1400, 1.35), (tn, 950, 1450, 1.45), (BOUNDS[7], 950, 1450, 1.5)])
    return vig(cam(w, *c), 0.35), {}


def S8(t):
    ts, to, tp, tw, tl, tb, tst, tg, tf = wt(8, 'saw'), wt(8, 'old'), wt(8, 'photo'), wt(8, 'wall'), wt(8, 'little'), wt(8, 'boy'), wt(8, 'stage'), wt(8, 'glowing'), wt(8, 'fireworks')
    w = snuff_room().copy()
    jar_wick(w, t, 810, 2380, 1.0)
    draw_snuff(w, t, 600, 2850, 0.95, 'grump', (14, 14))
    draw_leo(w, t, 220, 2850, 0.75, 'shock' if t > tp else 'happy', (8, 150) if tp < t < tl else (8, 8), glow=0.5)
    sparkles(w, 1200, 1400, p_(t, tf, 1.0), spread=300, n=10, seed=7, size=1.1)
    c = camlerp(t, [(BOUNDS[7], 700, 2000, 1.05), (tp, 1100, 1650, 1.3), (tl, 1200, 1500, 2.0), (tg, 1200, 1480, 2.2), (BOUNDS[8], 1200, 1480, 2.25)])
    return vig(cam(w, *c), 0.3), {}


def S9(t):
    ti, ty, ta, tt, th, te, tp = wt(9, 'Is'), wt(9, 'you'), wt(9, 'asked'), wt(9, 'took'), wt(9, 'hat'), wt(9, 'ears'), wt(9, 'pink')
    w = snuff_room().copy()
    jar_wick(w, t, 1300, 2380, 0.8)
    off = t >= th - 0.1
    lift = p_(t, tt - 0.1, th - tt + 0.1)
    g = 0.4 * ease_out(p_(t, tp - 0.1, 0.4))
    draw_snuff(w, t, 900, 2850, 0.95, 'grump' if t < tt else ('sad' if t < tp else 'shy'), (14, 150 * lift if not off else 40), hat=not off, glow=g)
    if off:
        put(w, snuffer_spr(), 1260, 1500 + 200 * p_(t, th, 0.5), s=0.6, ang=-20, shadow=False)
    draw_leo(w, t, 330, 2850, 0.8, 'talk' if t < ta else 'happy', (8, 120) if t < tt else (8, 8), glow=0.5)
    if t >= tp - 0.1:
        for sd in (-1, 1):
            halo(w, 900 + sd * 160 * 0.95, 2850 - (SN_H + 600 - 600 - 520 - 10) * 0.95, 120, ease_out(p_(t, tp - 0.1, 0.4)), (255, 120, 150))
    c = camlerp(t, [(BOUNDS[8], 650, 1950, 1.05), (tt, 900, 1600, 1.25), (te, 900, 1450, 1.6), (BOUNDS[9], 900, 1450, 1.65)])
    return vig(cam(w, *c), 0.3), {}


def S10(t):
    ts, tp, tf, te, tw, tsc, tl, tpo = wt(10, 'school'), wt(10, 'play'), wt(10, 'forgot'), wt(10, 'every'), wt(10, 'word'), wt(10, 'school', 1), wt(10, 'lost'), wt(10, 'power')
    w = bg_class().copy()
    put(w, stage_spr(), 810, 2500, s=1.0, shadow=False)
    g = ease_out(p_(t, tf, 0.5)) * (1 + 1.0 * p_(t, tw, 0.4))
    gfolk(w, t, 810, 2320, 0.9, 1, 'shock' if t > tf else 'happy', glow=min(g, 1))
    if g > 1.0:
        rays(w, 810, 1800, 1500, g - 1, t)
    for k, x in enumerate((200, 560, 1060, 1420)):
        gfolk(w, t, x, 2860, 0.55, k % 4, 'shock' if t > tw else 'happy', shadow=False)
    out = p_(t, tpo - 0.1, 0.15)
    img = cam(w, 810, 1900, 1.05 + 0.15 * p_(t, ts, 3.0))
    img = sepia(img)
    if out > 0:
        img = Image.blend(img, Image.new('RGBA', img.size, (10, 8, 6, 255)), 0.92 * out)
        if t < tpo + 0.4:
            img = Image.blend(img, Image.new('RGBA', img.size, (255, 255, 230, 255)), 0.6 * (1 - p_(t, tpo - 0.1, 0.4)))
    return vig(img, 0.45), {}


def S11(t):
    te, tc, tb, ts, tn, tt, th = wt(11, 'Everybody'), wt(11, 'called'), wt(11, 'Bulb'), wt(11, 'So'), wt(11, 'never'), wt(11, 'took'), wt(11, 'hat')
    cut = ts - 0.1
    if t < cut:
        w = bg_town('day').copy()
        gfolk(w, t, 810, 2780, 1.0, 1, 'sad', glow=0.8)
        for k, x in enumerate((200, 1420)):
            gfolk(w, t, x, 2850, 0.85, (0, 2)[k], 'laugh', hop=40 * abs(math.sin(t * 8 + k)))
        big_word(w, 'BULB!', 810, 1200, p_(t, tb - 0.05, 1.1), size=220, col=(255, 230, 90))
        img = sepia(cam(w, 810, 1950, 1.08))
        return vig(img, 0.45), {}
    w = snuff_room().copy()
    jar_wick(w, t, 1300, 2380, 0.8)
    on = t > tt
    q = p_(t, tt - 0.1, 0.4)
    draw_snuff(w, t, 850, 2850, 0.95, 'sad', (14, 150 * (1 - q) if on else 150), hat=q >= 1)
    if 0 < q < 1:
        put(w, snuffer_spr(), lerp(1100, 850, q), lerp(1300, 2850 - (SN_H - 520 + 150) * 0.95 + 80, q), s=0.75, ang=-20 * (1 - q), shadow=False)
    elif q <= 0:
        put(w, snuffer_spr(), 1100, 1300, s=0.75, ang=-20, shadow=False)
    c = camlerp(t, [(cut, 850, 1600, 1.4), (BOUNDS[11], 850, 1550, 1.45)])
    return vig(cam(w, *c), 0.4), {}


def S12(t):
    tt, ts, tsl, tte, tn, tm = wt(12, 'told'), wt(12, 'secret'), wt(12, 'sleep'), wt(12, 'teddy'), wt(12, 'named'), wt(12, 'Fluffles')
    w = snuff_room().copy()
    jar_wick(w, t, 1300, 2380, 0.8)
    draw_snuff(w, t, 1050, 2850, 0.95, 'sad' if t < tte else 'shock', (14, 14))
    g = 0.5 + 0.4 * p_(t, tm, 0.5)
    draw_leo(w, t, 420, 2850, 0.9, 'talk' if int(t * 6) % 2 and t > ts else 'nervous', (8, 8), glow=g)
    think(w, 650, 1300, 0.9, p_(t, tte - 0.1, 0.35), teddy('happy'), ss=0.9)
    c = camlerp(t, [(BOUNDS[11], 700, 1900, 1.1), (ts, 600, 1800, 1.25), (tte, 650, 1700, 1.15), (tm, 600, 1750, 1.2), (BOUNDS[12], 600, 1750, 1.22)])
    return vig(cam(w, *c), 0.3), {}


def S13(t):
    td, tg, tb, tw, tl, tf, tc = wt(13, 'Ding'), wt(13, 'glowed'), wt(13, 'bright'), wt(13, "Wick's"), wt(13, 'little'), wt(13, 'flame'), wt(13, 'came')
    lit = t >= tf - 0.05
    w = snuff_room().copy()
    g = ease_out(p_(t, td, 0.3)) * (1 + 0.8 * p_(t, tb, 0.4))
    draw_leo(w, t, 420, 2850, 0.9, 'giggle', (40, 40), glow=g)
    jar_wick(w, t, 1150, 2380, 1.0, lit=lit, mood='shock' if not lit else 'cheer')
    if lit:
        sparkles(w, 1150, 1900, p_(t, tf, 0.9), spread=300, seed=8)
    ding_fx(w, t, td, 420, 1450, 1.0)
    c = camlerp(t, [(BOUNDS[12], 600, 1900, 1.1), (tb, 700, 1900, 1.0), (tw, 1100, 2000, 1.4), (tf, 1150, 1950, 1.6), (BOUNDS[13], 1150, 1950, 1.65)])
    return cam(w, *c), {}


def S14(t): return gside(t, ls(14), 'cheer', 'night')


def S15(t):
    tg, tc, tp, tn, td = wt(15, 'giggled'), wt(15, 'cheeks'), wt(15, 'pink'), wt(15, 'nose'), wt(15, 'ding')
    w = snuff_room().copy()
    g = 0.25 * p_(t, tp - 0.1, 0.3) + 0.35 * p_(t, tn - 0.1, 0.3) + 1.2 * ease_out(p_(t, td, 0.4))
    draw_snuff(w, t, 810, 2850, 1.0, 'giggle' if t > tg - 0.1 else 'shy', (40, 40), hat=False, glow=g)
    hy = 2850 - (SN_H - 520) * 1.0
    for sd in (-1, 1):
        halo(w, 810 + sd * 118, hy + 50, 110, ease_out(p_(t, tp - 0.1, 0.3)), (255, 110, 140))
    halo(w, 810, hy + 46, 90, ease_out(p_(t, tn - 0.1, 0.3)), (255, 90, 120))
    ding_fx(w, t, td, 810, hy - 300, 1.2)
    c = camlerp(t, [(BOUNDS[14], 810, hy + 100, 2.0), (tn, 810, hy + 60, 2.3), (td, 810, hy + 300, 1.3), (BOUNDS[15], 810, hy + 400, 1.1)])
    return cam(w, *c, shake=0.25 if td <= t < td + 0.3 else 0, t=t), {}


def S16(t):
    tp, tc, th, tn, tl, tg, tb = wt(16, 'People'), wt(16, 'came'), wt(16, 'houses'), wt(16, 'nobody'), wt(16, 'laughed'), wt(16, 'glowed'), wt(16, 'back')
    w = bg_dark(0.6, True).copy()
    draw_snuff(w, t, 810, 2560, 0.75, 'shy' if t < tg else 'giggle', (40, 40), hat=False, glow=1.6)
    gl = ease_out(p_(t, tg - 0.1, 0.5))
    for k, (x0, x1, kind) in enumerate(((-300, 220, 'grandma'), (1900, 1400, 'baker'), (-300, 520, 'dad'), (1900, 1100, 'mom'))):
        q = ease_out(p_(t, tc - 0.3 + k * 0.15, 0.8))
        gfolk(w, t, lerp(x0, x1, q), 2850 if k > 1 else 2740, 0.62, kind, 'happy' if t < tg else 'laugh', glow=gl)
    c = camlerp(t, [(BOUNDS[15], 810, 2000, 1.0), (tn, 810, 1900, 1.1), (tg, 810, 2050, 1.0), (BOUNDS[16], 810, 2050, 1.02)])
    return cam(w, *c), {'confetti': tb} if t >= tb else {}


def S17(t): return gside(t, ls(17), 'cheer', 'night')


def S18(t):
    tn, tl, tw, ts, tla = wt(18, 'Now'), wt(18, 'night'), wt(18, "don't"), wt(18, 'street'), wt(18, 'lamps')
    w = bg_dark(0.7, True).copy()
    put(w, lamp_post(False), 1350, 2750, s=1.1, ang=-14 * ease_out_back(p_(t, tla - 0.1, 0.5)), shadow=False)
    draw_snuff(w, t, 700, 2760, 0.8, 'happy', (40, 120), hat=False, glow=1.3)
    put(w, storybook(), 700 + 330 * 0.8, 2760 - 900 * 0.8, s=0.5, shadow=False, anchor='c')
    for k, x in enumerate((300, 1050)):
        gfolk(w, t, x, 2850, 0.55, k + 1, 'laugh')
    draw_leo(w, t, 1250, 2850, 0.6, 'happy', (8, 8), wick_mood='cheer')
    c = camlerp(t, [(BOUNDS[17], 750, 1950, 1.1), (ts, 900, 2050, 1.05), (BOUNDS[18], 950, 2050, 1.08)])
    return cam(w, *c), {}


def S19(t): return gside(t, ls(19), 'cheer', 'night')


@lru_cache(maxsize=4)
def moon_pink(q):
    m = np.array(moon_spr(False)).astype(np.float32)
    m[..., :3] = m[..., :3] * (1 - 0.45 * q) + np.array((255, 130, 170), np.float32) * 0.45 * q
    return Image.fromarray(m.astype(np.uint8))


def S20(t):
    tn, ts, tg, tp = wt(20, 'night'), wt(20, 'started'), wt(20, 'glow'), wt(20, 'pink')
    w = bg_night(False).copy()
    q = round(ease_out(p_(t, tg - 0.1, 0.6)) * 4) / 4
    halo(w, 1100, 700, 600, 0.3 + 0.6 * q, (255, 140, 180) if q > 0 else (255, 240, 180))
    put(w, moon_pink(q), 1100, 700, s=1.1, shadow=False, anchor='c')
    draw_leo(w, t, 600, 2800, 0.9, 'happy' if t < tp else 'shock', (8, 8), tilt=0, wick_mood='happy' if t < tp else 'shock')
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.0), (tg, 900, 1500, 1.0), (tp, 1000, 1100, 1.2), (BOUNDS[20], 1050, 1000, 1.3)])
    return cam(w, *c), {}


def S21(t):
    ti, ts, te, tm = wt(21, 'think'), wt(21, 'somebody'), wt(21, 'embarrassed'), wt(21, 'moon')
    w = bg_night(False).copy()
    halo(w, 1000, 900, 700, 0.9, (255, 140, 180))
    put(w, moon_pink(1.0), 1000, 900, s=1.25, shadow=False, anchor='c')
    for sd in (-1, 1):
        halo(w, 1000 + sd * 150, 990, 90, p_(t, te, 0.4), (255, 80, 130))
    draw_leo(w, t, 520, 2800, 0.95, 'giggle' if t > tm else 'happy', (8, 8), wick_mood='cheer' if t > tm else 'happy')
    c = camlerp(t, [(BOUNDS[20], 760, 1700, 1.0), (te, 900, 1400, 1.15), (BOUNDS[21], 900, 1300, 1.2)])
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return vig(cam(w, *c), 0.25), fx


def CARD(t): return gcard(t, 'night')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(ls(1), 'wind', 0.35); a(wt(1, 'snuffed'), 'poof', 0.35); a(wt(1, 'took'), 'stinger', 0.35)
    a(wt(2, 'vanished'), 'wind', 0.4); a(wt(2, 'remembered'), 'pop', 0.4); a(wt(2, 'embarrassing'), 'tickle', 0.3)
    a(wt(3, 'waved'), 'whoosh', 0.3); a(wt(3, 'somebody'), 'whoosh', 0.35); a(wt(3, 'behind'), 'trombone', 0.4)
    a(wt(4, 'Ding'), 'tick', 0.55); a(wt(4, 'Ding'), 'flash', 0.5); a(wt(4, 'flashlight'), 'sparkle', 0.4)
    a(wt(5, 'tall'), 'rumble', 0.3); a(wt(5, 'hundred'), 'stinger', 0.35)
    for k in range(6):
        a(wt(5, 'locks'), 'tick', 0.3, -0.1 + k * 0.08)
    a(wt(6, 'Wick'), 'stinger', 0.3); a(wt(6, 'gray'), 'wind', 0.3)
    a(wt(7, 'stepped'), 'boom', 0.35); a(wt(7, 'Go'), 'rumble', 0.3); a(wt(7, 'Nobody'), 'boom', 0.25)
    a(wt(8, 'photo'), 'pop', 0.35); a(wt(8, 'fireworks'), 'sparkle', 0.5); a(wt(8, 'fireworks'), 'pop', 0.3, 0.2)
    a(wt(9, 'took'), 'whoosh', 0.35); a(wt(9, 'pink'), 'tickle', 0.4)
    a(wt(10, 'forgot'), 'trombone', 0.3); a(wt(10, 'word'), 'flash', 0.45); a(wt(10, 'power'), 'boom', 0.55, -0.1)
    a(wt(11, 'Bulb'), 'pop', 0.4); a(wt(11, 'Bulb'), 'trombone', 0.25, 0.2); a(wt(11, 'hat'), 'tick', 0.35)
    a(wt(12, 'secret'), 'tickle', 0.3); a(wt(12, 'teddy'), 'pop', 0.45); a(wt(12, 'Fluffles'), 'sparkle', 0.35)
    a(wt(13, 'Ding'), 'tick', 0.55); a(wt(13, 'Ding'), 'flash', 0.5); a(wt(13, 'flame'), 'pop', 0.5); a(wt(13, 'flame'), 'sparkle', 0.5)
    for i in (14, 17, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(15, 'giggled'), 'tickle', 0.4); a(wt(15, 'pink'), 'pop', 0.3); a(wt(15, 'nose'), 'pop', 0.35); a(wt(15, 'ding'), 'tick', 0.55); a(wt(15, 'ding'), 'boom', 0.4); a(wt(15, 'ding'), 'flash', 0.5)
    a(wt(16, 'came'), 'whoosh', 0.3); a(wt(16, 'glowed'), 'sparkle', 0.5); a(wt(16, 'back'), 'cheer', 0.55)
    a(wt(18, 'lamps'), 'trombone', 0.3)
    a(wt(20, 'glow'), 'sparkle', 0.4); a(wt(20, 'pink'), 'stinger', 0.35)
    a(wt(21, 'moon'), 'tickle', 0.35); a(wt(21, 'moon'), 'sparkle', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
