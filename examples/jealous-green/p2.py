"""Part two: Pebble must stop being green before sunset."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from jlib import *


def SUN(t):
    """how far the sunset has come (0 noon .. 1 sundown)"""
    return clamp01((t - ls(6)) / (wt(15, 'down') - ls(6)))


def S1(t):
    w = snowy(t)
    tp, tc, ts, tf = wt(1, 'Pebble'), wt(1, 'crowned'), wt(1, 'sunset'), wt(1, 'forever')
    draw_peb(w, t, 520, GY, 1.3, 'jealous', g=1.0, sx=1 + 0.05 * math.sin(t * 9))
    draw_peb(w, t, 1150, GY, 0.9, 'happy', crown=1)
    if t > tc:
        sparkles(w, 1150, GY - 820, p_(t, tc, 1.0), spread=160, seed=1, n=6)
    c = camlerp(t, [(0, 860, 2150, 1.1), (tp, 640, 2150, 1.35), (tc, 1000, 2150, 1.3), (ts, 820, 2100, 1.1), (tf, 620, 2200, 1.4), (BOUNDS[1], 600, 2200, 1.45)])
    img = sunset_tint(cam(w, *c), 0.6 * ease_io(p_(t, ts, 1.0)) * (1 - p_(t, BOUNDS[1] - 0.3, 0.3)))
    return img, {}


def S2(t):
    w = snowy(t)
    tt, tb, tg = wt(2, 'told'), wt(2, 'best'), wt(2, 'greener')
    draw_sam(w, t, 450, GY, 0.85, 'happy' if t < tg else 'shock', (150, 150) if tb < t < tg else (8, 40))
    pulse = 0.12 * ease_out_back(p_(t, tg, 0.4))
    draw_peb(w, t, 1130, GY, 0.95, 'jealous', g=1.0, sx=1 + pulse, sy=1 + pulse * 0.6)
    if t > tg:
        put(w, ellipse(560, 700, (40, 120, 40), bevel=10), 1130, GY - 30, s=1, alpha=0.25 * p_(t, tg, 0.3), shadow=False)
        big_word(w, 'GREENER!', 1000, 1500, p_(t, tg, 1.0), size=150, col=(60, 190, 60), rot=5)
    c = camlerp(t, [(BOUNDS[1], 810, 2050, 1.1), (tb, 700, 2000, 1.2), (tg, 1050, 2150, 1.35), (BOUNDS[2], 1080, 2150, 1.4)])
    return sunset_tint(cam(w, *c), 0.0), {}


def S3(t):
    w = snowy(t)
    tm, tc, tf, te = wt(3, 'made'), wt(3, 'crown'), wt(3, 'fell'), wt(3, 'eyes')
    peb = 1.25
    draw_peb(w, t, 700, GY, peb, 'jealous', g=1.0)
    if t > tc - 0.3:
        dy = 0 if t < tf else 230 * ease_in(p_(t, tf, 0.35))
        top = GY - 820 * peb
        put(w, sock_crown(), 700, top + 330 - drop_in(t, tc, 0.3, 700) + dy * peb, s=0.95, ang=8 * p_(t, tf, 0.3), shadow=False)
    draw_sam(w, t, 1330, GY, 0.7, 'happy' if t < tf else 'shock', (150, 8) if tm < t < tf else (8, 8))
    c = camlerp(t, [(BOUNDS[2], 900, 2000, 1.15), (tc, 760, 1850, 1.35), (tf, 720, 1850, 1.45), (BOUNDS[3], 720, 1850, 1.5)])
    return cam(w, *c), {}


def S4(t): return pside(t, ls(4), 'pout', confetti=False, g=1.0, crown=0, sunset=0.15)


def S5(t):
    w = snowy(t)
    tk, tp, tb = wt(5, 'kept'), wt(5, 'piano'), wt(5, 'bathtub')
    if t > tp - 0.35:
        put(w, gold_piano(), 330, GY + 20 - drop_in(t, tp, 0.35, 1800), s=0.62, sy=1 - 0.15 * boing(t, tp))
        poof(w, 330, GY - 60, p_(t, tp, 0.5), size=0.7, seed=1)
        sparkles(w, 330, GY - 300, p_(t, tp + 0.1, 0.9), spread=260, seed=2)
    if t > tb - 0.35:
        put(w, gold_tub(), 1290, GY + 20 - drop_in(t, tb, 0.35, 1800), s=0.6, sy=1 - 0.15 * boing(t, tb))
        poof(w, 1290, GY - 60, p_(t, tb, 0.5), size=0.7, seed=3)
        sparkles(w, 1290, GY - 300, p_(t, tb + 0.1, 0.9), spread=260, seed=4)
    draw_gloat(w, t, 810, GY - 20, 0.72, 'smug', (130, 130) if t > tk else (12, 12), sparkle=True)
    c = camlerp(t, [(BOUNDS[4], 810, 1700, 1.15), (tp - 0.2, 600, 2100, 1.25), (tb - 0.2, 1000, 2100, 1.25), (BOUNDS[5], 810, 1900, 1.05)])
    return sunset_tint(cam(w, *c, shake=0.25 if (0 < t - tp < 0.3 or 0 < t - tb < 0.3) else 0, t=t), 0.25), {}


def S6(t):
    w = snowy(t)
    ts, tph, tf = wt(6, 'sinking'), wt(6, 'photo'), wt(6, 'fell')
    draw_gloat(w, t, 1000, GY, 0.82, 'smug', (12, 12), sparkle=True)
    if t > tph - 0.2:
        q = p_(t, tph - 0.2, 1.4)
        px = 1000 + 60 * math.sin(q * 9) - 300 * q
        py = GY - 900 + 820 * ease_io(q)
        put(w, photo_spr(), px, py, s=0.45, ang=20 * math.sin(q * 8), shadow=q > 0.95, anchor='c')
    draw_sam(w, t, 330, GY, 0.68, 'shock' if t > tf else 'determined')
    c = camlerp(t, [(BOUNDS[5], 810, 1600, 1.0), (ts, 810, 1600, 1.0), (tph, 900, 2000, 1.3), (tf + 0.4, 760, 2300, 1.45), (BOUNDS[6], 740, 2350, 1.5)])
    img = sunset_tint(cam(w, *c), 0.25 + 0.3 * ease_io(p_(t, ts, 1.2)))
    return img, {}


@lru_cache(maxsize=1)
def photo_world():
    img = sky_grad((90, 90, 110), (60, 60, 80))
    put(img, photo_spr(), 810, 2300, s=2.7, shadow=True)
    return img


def S7(t):
    w = photo_world().copy()
    tg, tb, tbr, tt = wt(7, 'green'), wt(7, 'boy'), wt(7, 'brother'), wt(7, 'trophy')
    # photo at s 2.7, centred x 810; boy at local (190,300), brother (350,240), trophy (440,140)
    ox, oy = 810 - 280 * 2.7, 2300 - 460 * 2.7
    bx, by = ox + 190 * 2.7, oy + 250 * 2.7
    rx, ry = ox + 350 * 2.7, oy + 220 * 2.7
    tx, ty = ox + 440 * 2.7, oy + 140 * 2.7
    if t > tt:
        sparkles(w, tx, ty, p_(t, tt, 1.0), spread=160, seed=7, n=6)
    c = camlerp(t, [(BOUNDS[6], 810, 1700, 1.05), (tg, bx, by, 1.6), (tb + 0.4, bx, by, 1.7), (tbr, rx, ry, 1.5), (tt, tx - 60, ty + 120, 1.6), (BOUNDS[7], tx - 60, ty + 120, 1.65)])
    return vig(cam(w, *c, lift=0.0), 0.5), {}


def S8(t):
    w = square(snowy(t))
    tb, tw, tg = wt(8, 'brother'), wt(8, 'won'), wt(8, 'green')
    draw_gloat(w, t, 810, GY, 0.95, 'sad' if t > tg else 'talk', (12, 12), sparkle=False)
    hx, hy = gloat_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[7], 810, hy + 330, 1.3), (tw, 810, hy + 260, 1.6), (tg, 810, hy + 200, 1.8), (BOUNDS[8], 810, hy + 200, 1.85)])
    return sunset_tint(vig(cam(w, *c), 0.4), 0.45), {}


def S9(t):
    w = square(snowy(t))
    tc, tp, tn, te, tj = wt(9, 'called'), wt(9, 'Pickle'), wt(9, 'now'), wt(9, 'everyone'), wt(9, 'jealous')
    face = 'cry' if t < tn else 'smug'
    draw_gloat(w, t, 810, GY, 0.85, face, (140, 140) if t > te else (12, 12), sparkle=t > te)
    if t > tp:
        put(w, pickle_spr(), 380, GY - 1350 - 40 * math.sin(t * 3), s=0.6 * ease_out_back(p_(t, tp, 0.35)), ang=-12, shadow=False, anchor='c')
    big_word(w, 'PICKLE?', 810, 1100, p_(t, tp, 1.0), size=130, col=(120, 220, 90), rot=-5)
    if t > te:
        sparkles(w, 810, GY - 1500, p_(t, te, 1.0), spread=500, seed=9, n=9, size=1.2)
    hx, hy = gloat_head(810, GY, 0.85)
    c = camlerp(t, [(BOUNDS[8], 810, hy + 250, 1.6), (tp, 700, hy + 200, 1.5), (te, 810, 1800, 1.05), (BOUNDS[9], 810, 1800, 1.05)])
    return sunset_tint(cam(w, *c), 0.45), {}


def S10(t):
    w = snowy(t)
    td, tj, tc, tm = wt(10, "didn't"), wt(10, 'jealous'), wt(10, 'Can'), wt(10, 'medal')
    draw_gloat(w, t, 1150, GY, 0.72, 'cry' if t < tm else 'shock', (12, 12))
    draw_sam(w, t, 450, GY, 0.85, 'soft' if t < tc else 'talk', (8, 100) if t > tm else (8, 8), spark=0.3 * p_(t, tj, 0.5))
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.05), (td, 700, 2050, 1.25), (tc, 700, 2050, 1.25), (tm, 900, 1900, 1.1), (BOUNDS[10], 900, 1900, 1.1)])
    return sunset_tint(cam(w, *c), 0.5), {}


def S11(t):
    w = snowy(t)
    tn, ts, td, tb, tsx = wt(11, 'Nobody'), wt(11, 'showed'), wt(11, 'dented'), wt(11, 'best'), wt(11, 'six')
    draw_gloat(w, t, 1050, GY, 0.82, 'shock' if t < ts else 'soft', (12, 70) if t > ts else (12, 12))
    if t > ts:
        q = ease_out_back(p_(t, ts, 0.4))
        put(w, medal_spr(True), 660, 1950, s=1.3 * q * (1 + 0.25 * p_(t, tb, 0.3)), ang=6 * math.sin(t * 3), shadow=False, anchor='c')
    if t > tsx:
        f = big_word(w, 'BEST SNOWMAN', 660, 1580, p_(t, tb, 2.5), size=80, col=(255, 230, 120), rot=-3)
    draw_sam(w, t, 300, GY, 0.65, 'happy')
    c = camlerp(t, [(BOUNDS[10], 900, 1700, 1.15), (tn + 0.6, 1050, 1350, 1.5), (ts, 900, 1700, 1.3), (td, 700, 1850, 1.6), (BOUNDS[11], 690, 1850, 1.65)])
    return sunset_tint(cam(w, *c), 0.55), {}


def S12(t):
    w = snowy(t)
    ta, tm, tsp, tsq = wt(12, 'amazing'), wt(12, 'meant'), wt(12, 'sparkled'), wt(12, 'squinted')
    sp = 1.6 * ease_out(p_(t, tsp, 0.4))
    draw_sam(w, t, 460, GY, 0.85, 'giggle' if t > ta else 'happy', (150, 150) if t > ta else (8, 8), spark=sp)
    if t > tsp:
        put(w, ellipse(900, 900, (255, 250, 200), bevel=10), 460, GY - 200, s=1, alpha=0.35 * p_(t, tsp, 0.3) * (0.8 + 0.2 * math.sin(t * 8)), shadow=False)
        sparkles(w, 460, 1900, p_(t, tsp, 1.0), spread=500, seed=12, n=12, size=1.5)
    draw_gloat(w, t, 1180, GY, 0.72, 'calm' if t > tsq else 'shock', (12, 120) if t > tsq else (12, 12))
    c = camlerp(t, [(BOUNDS[11], 650, 1950, 1.25), (tsp, 810, 1900, 1.05), (tsq, 1080, 1750, 1.35), (BOUNDS[12], 1100, 1700, 1.45)])
    return sunset_tint(cam(w, *c), 0.6), ({'confetti': tsp} if t > tsp else {})


def S13(t):
    w = square(snowy(t))
    tn, th, tg, ts = wt(13, 'Nobody'), wt(13, 'happy'), wt(13, 'golden'), wt(13, 'sparkle')
    face = 'cry' if t < tg else 'soft'
    draw_gloat(w, t, 810, GY, 0.9, face, (12, 12) if t < ts else (120, 120), sparkle=t > ts, spark=ease_out(p_(t, ts, 0.5)))
    hx, hy = gloat_head(810, GY, 0.9)
    c = camlerp(t, [(BOUNDS[12], 810, hy + 250, 1.6), (th, 810, hy + 200, 1.8), (tg, 810, hy + 500, 1.3), (ts, 810, 1850, 1.05), (BOUNDS[13], 810, 1850, 1.05)])
    return sunset_tint(cam(w, *c), 0.65), ({'confetti': ts} if t > ts else {})


def S14(t):
    w = snowy(t)
    tc, tw, tpu, tcr, tp = wt(14, 'crowned'), wt(14, 'waddled'), wt(14, 'put'), wt(14, 'crown'), wt(14, 'Pebble')
    q = p_(t, tw - 0.2, tpu - tw + 0.2)
    x = lerp(1450, 1050, ease_io(q))
    given = t > tp - 0.1
    draw_peb(w, t, 520, GY, 1.1, 'jealous' if not given else 'shock', g=1.0, crown=1 if given else 0)
    draw_peb(w, t, x, GY, 0.85, 'happy', crown=0 if t > tcr else 1, waddle=1.0 if 0 < q < 1 else 0, flip=True)
    if tcr - 0.1 < t < tp - 0.1:   # crown arcs over
        u = p_(t, tcr - 0.1, tp - tcr)
        put(w, crown_spr(), lerp(x, 520, u), lerp(GY - 820 * 0.85 + 40, GY - 820 * 1.1 + 40, u) - 300 * math.sin(u * math.pi), s=1.0, shadow=False, anchor='c')
    if given:
        sparkles(w, 520, GY - 900, p_(t, tp, 1.0), spread=220, seed=14, n=7)
    c = camlerp(t, [(BOUNDS[13], 950, 2150, 1.15), (tw, 1050, 2150, 1.25), (tcr, 800, 2100, 1.15), (tp, 600, 2050, 1.35), (BOUNDS[14], 600, 2050, 1.4)])
    return sunset_tint(cam(w, *c), 0.75), {}


def S15(t):
    w = snowy(t, mood='day')
    th, tm, td = wt(15, 'happy'), wt(15, 'melted'), wt(15, 'down')
    g = mq(t, tm, 0.7)
    draw_peb(w, t, 560, GY, 1.1, 'cheer' if t > th else 'happy', g=g, crown=1, spark=ease_out(p_(t, tm + 0.3, 0.4)))
    draw_peb(w, t, 1180, GY, 0.85, 'cheer', flip=True, hop=40 * abs(math.sin(t * 6)))
    for k in range(4):
        u = p_(t, tm + k * 0.12, 0.7)
        if 0 < u < 1:
            put(w, ellipse(50, 70, (110, 220, 90), bevel=14, spec=0.8), 470 + k * 60, GY - 700 + u * 600, s=1, alpha=1 - u, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[14], 760, 2100, 1.2), (tm, 640, 2100, 1.35), (td, 810, 2000, 1.1), (BOUNDS[15], 810, 2000, 1.1)])
    img = cam(w, *c)
    img = sunset_tint(img, 0.85 + 0.15 * p_(t, td - 0.6, 0.6))
    img = Image.blend(img, Image.new('RGBA', img.size, (40, 40, 90, 255)), 0.3 * ease_io(p_(t, td, 0.8)))
    return img, ({'confetti': tm + 0.3} if t > tm + 0.3 else {})


def S16(t): return pside(t, ls(16), 'cheer', crown=1, bg='night')


def S17(t):
    w = snowy(t)
    tn, tg, tc, te, tm = wt(17, 'Now'), wt(17, 'Gloat'), wt(17, 'contest'), wt(17, 'everybody'), wt(17, 'medal')
    for k, x in enumerate((230, 1400)):
        put(w, snowman(), x, GY - 20, s=0.75)
    draw_gloat(w, t, 810, GY - 20, 0.7, 'happy', (12, 130) if t > tc else (12, 12), sparkle=True)
    kids = [(420, 1), (620, 0), (1010, 3), (1210, 2)]
    for k, (x, kd) in enumerate(kids):
        t0 = tm + 0.1 * k
        folk_g(w, t, x, GY + 20, 0.55, kd, 'happy', hop=50 * abs(math.sin(t * 6 + k)) * (t > te))
        if t > t0 - 0.2:
            put(w, medal_spr(), x, GY + 20 - 500 * 0.55 * 1.0 - 60 - drop_in(t, t0, 0.2, 500), s=0.4, shadow=False)
    if t > tm:
        sparkles(w, 810, 2200, p_(t, tm, 1.0), spread=600, seed=17, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[16], 810, 1800, 1.05), (tc, 810, 1850, 1.05), (te, 810, 2150, 1.2), (BOUNDS[17], 810, 2150, 1.2)])
    return cam(w, *c), ({'confetti': tm} if t > tm else {})


def S18(t): return pside(t, ls(18), 'cheer', crown=1)


def S19(t):
    w = bg_home().copy()
    tn, tb, ts, tsh, tc = wt(19, 'next'), wt(19, 'baby'), wt(19, 'saw'), wt(19, 'shiny'), wt(19, 'crown')
    draw_peb(w, t, 1060, GY, 1.2, 'happy', crown=1)
    if t > tsh:
        sparkles(w, 1060, GY - 1100, p_(t, tsh, 1.0), spread=160, seed=19, n=7)
    put(w, baby('happy'), 450, GY - 10, s=2.1, shadow=True)
    if t > ts:   # baby stares
        put(w, ellipse(60, 60, (255, 255, 255), bevel=10), 470, 2200, s=0, shadow=False)
    c = camlerp(t, [(BOUNDS[18], 810, 1950, 1.05), (tb, 520, 2150, 1.3), (tsh, 950, 2100, 1.25), (BOUNDS[19], 950, 2100, 1.28)])
    return cam(w, *c), {}


def S20(t):
    w = bg_home().copy()
    tt, tg, th, tgl, tl = wt(20, 'turned'), wt(20, 'green'), wt(20, 'house'), wt(20, 'glowed'), wt(20, 'traffic')
    g = gq(t, tg, 0.4)
    put(w, greenify(baby('angry' if t > tg else 'happy'), g), 450, GY - 10, s=2.1 * (1 + 0.06 * g * math.sin(t * 10)), shadow=True)
    draw_peb(w, t, 1060, GY, 1.2, 'shock' if t > tg else 'happy', crown=1)
    c = camlerp(t, [(BOUNDS[19], 750, 2100, 1.2), (tg, 560, 2150, 1.3), (th, 810, 1800, 1.0), (BOUNDS[20], 810, 1800, 1.0)])
    img = cam(w, *c, shake=0.2 if 0 < t - tg < 0.3 else 0, t=t)
    gl = ease_out(p_(t, tgl, 0.4))
    if gl > 0:
        img = green_tint(img, gl * (0.8 + 0.2 * math.sin(t * 12)))
    if t > tl:
        lights = [(255, 60, 60), (255, 210, 40), (80, 230, 80)]
        k = int((t - tl) * 5) % 3
        img = Image.blend(img, Image.new('RGBA', img.size, lights[k] + (255,)), 0.18)
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return img, fx


def CARD(t): return pcard(t, crown=1)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def gr(tt, g=0.45): a(tt, 'pop', g); a(tt, 'trombone', g * 0.5, 0.05)
    def sp(tt, g=0.5): a(tt, 'sparkle', g); a(tt, 'pop', g * 0.6)
    a(wt(1, 'crowned'), 'sparkle', 0.35); a(wt(1, 'forever'), 'stinger', 0.35)
    a(wt(2, 'best'), 'cheer', 0.25); gr(wt(2, 'greener'))
    a(wt(3, 'crown'), 'pop', 0.45); a(wt(3, 'fell'), 'whoosh', 0.3); a(wt(3, 'eyes'), 'trombone', 0.3)
    a(ls(4), 'trombone', 0.3, 0.2)
    a(wt(5, 'piano'), 'boom', 0.55); a(wt(5, 'piano'), 'sparkle', 0.3, 0.1); a(wt(5, 'bathtub'), 'boom', 0.55); a(wt(5, 'bathtub'), 'sparkle', 0.3, 0.1)
    a(wt(6, 'sinking'), 'wind', 0.25); a(wt(6, 'photo'), 'whoosh', 0.25)
    a(wt(7, 'trophy'), 'sparkle', 0.3)
    a(wt(9, 'Pickle'), 'pop', 0.4); a(wt(9, 'everyone'), 'sparkle', 0.35)
    a(wt(10, 'medal'), 'tick', 0.3)
    a(wt(11, 'showed'), 'pop', 0.4); a(wt(11, 'six'), 'sparkle', 0.35)
    sp(wt(12, 'sparkled'), 0.65); a(wt(12, 'sparkled'), 'cheer', 0.25, 0.1)
    sp(wt(13, 'sparkle'), 0.6)
    a(wt(14, 'waddled'), 'tick', 0.3); a(wt(14, 'waddled'), 'tick', 0.3, 0.35); a(wt(14, 'crown'), 'whoosh', 0.35); a(wt(14, 'Pebble'), 'sparkle', 0.5)
    a(wt(15, 'melted'), 'whoosh', 0.25); sp(wt(15, 'melted') + 0.3, 0.55); a(wt(15, 'down'), 'cheer', 0.35)
    for i in (16, 18):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    a(wt(17, 'contest'), 'pop', 0.3)
    for k in range(4): a(wt(17, 'medal') + 0.1 * k, 'pop', 0.35)
    a(wt(17, 'medal'), 'cheer', 0.35)
    a(wt(19, 'saw'), 'tick', 0.3); a(wt(19, 'shiny'), 'sparkle', 0.4)
    gr(wt(20, 'green'), 0.55); a(wt(20, 'glowed'), 'flash', 0.35); a(wt(20, 'traffic'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
