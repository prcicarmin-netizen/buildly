"""Part two: the Baron's lonely tummy."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *
from base_cast import bakery


def sepia(img, q=0.6):
    return Image.blend(desat(img, 1.0), Image.new('RGBA', img.size, (200, 160, 110, 255)), 0.25) if q else img


def S1(t):
    w = bg_town('dusk').copy()
    tb, tr = wt(1, 'Baron'), wt(1, 'ran')
    s, yb = 0.8, 2880
    x = 1100 + 900 * max(0, t - tr)
    draw_gobble(w, t, x, yb - 40 * abs(math.sin(t * 12)), s, 'sad', hat=False, cape=False, mustache='droop')
    lx, ly = gb_lhand(x, yb, s)
    draw_crumb(w, t, lx, ly + 80, 0.45, 'scared', shadow=False)
    draw_ollie(w, t, 350, 2800, 0.8, 'sad', (8, 140))
    img = cam(w, 810, 2000, 1.1)
    return sepia(img), {}


def S2(t):
    w = bg_gray().copy()
    tr, tm = wt(2, 'roars'), wt(2, 'missing')
    draw_ollie(w, t, 810, 2700, 0.95, 'sad' if t >= tm else 'nervous', (8, 8), belly=belly_pump(t, tr, 0.9, 40))
    roar(w, 810, 2700 - O_BELLY * 0.95, t, tr, maxr=900, wsize=0.8)
    img = cam(w, 810, 1950 + 100 * p_(t, tm, 1.0), 1.3 + 0.25 * p_(t, tm, 1.5))
    return desat(vig(img, 0.4 * p_(t, tm, 1.0)), 0.3), {}


def S3(t):
    w = bg_castle().copy()
    tf, tc = wt(3, 'followed'), wt(3, 'castle')
    q = ease_io(p_(t, tf, le(3) - tf))
    x = lerp(300, 900, q) + 160 * math.sin(q * 7) * 0.5
    yb = lerp(2850, 2200, q)
    draw_ollie(w, t, x, yb - 15 * abs(math.sin(t * 8)), lerp(0.75, 0.5, q), 'determined', (8, 8))
    sparkles(w, 1150, 1000, p_(t, tc, 1.0), spread=300, seed=2)
    c = camlerp(t, [(BOUNDS[2], 600, 2150, 1.4), (tc - 0.4, 900, 1800, 1.15), (BOUNDS[3], 1000, 1700, 1.15)])
    return cam(w, *c), {}


def S4(t):
    w = bg_bigkitchen().copy()
    ti, tc = wt(4, 'Inside'), wt(4, 'Crumb')
    put(w, table_spr(1300), 1000, 2800, s=1.0)
    put(w, plate(), 1050, 2340, s=1.0, shadow=False)
    draw_crumb(w, t, 1050, 2330, 0.6, 'worried' if t < tc + 0.6 else 'happy', shadow=False)
    draw_ollie(w, t, 280, 2900, 0.85, 'shock' if t < tc else 'happy', (8, 8))
    c = camlerp(t, [(BOUNDS[3], 810, 1500, 1.0), (tc - 0.6, 810, 1700, 1.05), (tc + 0.2, 950, 2050, 1.5), (BOUNDS[4], 980, 2050, 1.6)])
    return cam(w, *c), {}


def S5(t): return side_closeup(t, ls(5), 'cheer', 'bigkitchen')


def S6(t):
    tl, tr, tp = wt(6, 'lifted'), wt(6, 'roared'), wt(6, 'pots')
    w = (bg_bigkitchen() if t < tp else bg_bigkitchen_bare()).copy()
    s, x, yb = 0.75, 1150, 2880
    draw_gobble(w, t, x, yb, s, 'grin' if t < tr else 'shock', hat=False, cape=False, wob=0.04 if roaring(t, tr) else 0)
    bx, by = gb_belly(x, yb, s)
    roar(w, bx, by, t, tr, maxr=1500, word=False, n=4)
    if t >= tp:
        for k in range(6):
            tt = t - tp - k * 0.05
            if tt > 0:
                y = 520 + 0.5 * 4000 * tt * tt
                bounce = y > 2750
                put(w, pot(k), 170 + k * 260, min(y, 2750) + (0 if not bounce else 0), s=1, ang=(k - 2.5) * 40 * min(tt, 0.4), shadow=False, anchor='c')
    put(w, table_spr(700), 420, 2850, s=0.8)
    put(w, plate(), 420, 2490, s=0.7, shadow=False)
    draw_crumb(w, t, 420, 2480, 0.45, 'shock' if t >= tr else 'worried', shadow=False)
    c = camlerp(t, [(BOUNDS[5], 950, 1600, 1.2), (tr, 900, 1900, 1.05), (BOUNDS[6], 810, 1800, 1.0)])
    return cam(w, *c, shake=0.25 if roaring(t, tr, 1.3) else 0, t=t), {}


def S7(t):
    w = bg_bigkitchen_bare().copy()
    ti, tc = wt(7, 'instead'), wt(7, 'cry')
    s, x, yb = 1.0, 810, 2880
    draw_gobble(w, t, x, yb, s, 'cry' if t >= tc else 'sad', hat=False, cape=False, fork=t < tc, mustache='droop')
    hx, hy = gb_head(x, yb, s)
    c = camlerp(t, [(BOUNDS[6], hx, hy + 500, 1.2), (tc, hx, hy + 250, 1.6), (BOUNDS[7], hx, hy + 250, 1.7)])
    return vig(cam(w, *c), 0.35), {}


def S8(t):
    tw, tr, tl = wt(8, 'when'), wt(8, 'roared'), wt(8, 'laughed')
    if t < tw - 0.1:
        w = bg_bigkitchen_bare().copy()
        draw_gobble(w, t, 810, 2880, 1.0, 'sad', hat=False, cape=False, fork=False, mustache='droop', wob=0.01)
        hx, hy = gb_head(810, 2880, 1.0)
        return vig(cam(w, hx, hy + 250, 1.7), 0.35), {}
    w = bg_class().copy()
    for i, (x, k) in enumerate([(300, 0), (600, 2), (1050, 3), (1330, 1)]):
        j = 40 * abs(math.sin(t * 9 + i)) if t >= tl else 0
        put(w, skid(k), x, 2800 - j, s=0.8)
    put(w, skid(1, sad=t >= tl), 810, 2700, s=0.95)
    roar(w, 810, 2700 - 200, t, tr, maxr=800, wsize=0.6)
    if t >= tl:
        for i, x in enumerate((300, 600, 1050, 1330)):
            big_word(w, 'ha!', x, 1950 - 80 * (i % 2), p_(t, tl + i * 0.12, 1.4), 120, (255, 255, 255))
    img = cam(w, 810, 2150, 1.15)
    return vig(sepia(img), 0.4), {}


def S9(t):
    w = bg_bigkitchen_bare().copy()
    ta, ta2, tal = wt(9, 'ate'), wt(9, 'ate', 1), wt(9, 'alone')
    s, x, yb = 0.75, 810, 2600
    mx, my = gb_mouth(x, yb, s)
    draw_gobble(w, t, x, yb, s, 'sad' if t >= tal else 'happy', hat=False, cape=False, fork=False, mustache='droop' if t >= tal else 'normal')
    put(w, table_spr(1600), 810, 2900, s=1.0)
    for k, th in enumerate((ta, ta + 0.4, ta2, ta2 + 0.4, ta2 + 0.8)):
        into_mouth(w, SNACKS[k % 5](), 250 + k * 280, 2380, mx, my, t, th, s=0.7)
    c = camlerp(t, [(BOUNDS[8], 810, 1780, 1.25), (tal, 810, 1780, 1.25), (BOUNDS[9], 810, 2000, 1.0)])
    img = cam(w, *c)
    return desat(vig(img, 0.4 * p_(t, tal, 1)), 0.4 * p_(t, tal, 1.0)), {}


def S10(t):
    w = bg_bigkitchen_bare().copy()
    tt, tc = wt(10, 'too'), wt(10, 'company')
    draw_gobble(w, t, 1150, 2880, 0.75, 'sad' if t < tc else 'shock', hat=False, cape=False, fork=False, mustache='droop')
    draw_ollie(w, t, 400, 2850, 0.9, 'happy' if not roaring(t, tt, 0.8) else 'roar', (8, 8) if t < tc else (8, 120), belly=belly_pump(t, tt, 0.8, 40))
    roar(w, 400, 2850 - O_BELLY * 0.9, t, tt, maxr=420, word=False, n=2)
    hearts(w, 800, 1900, p_(t, tc, 1.5), seed=4)
    c = camlerp(t, [(BOUNDS[9], 650, 2000, 1.3), (tc, 810, 2000, 1.1), (BOUNDS[10], 810, 2000, 1.1)])
    return cam(w, *c), {}


def S11(t): return side_closeup(t, ls(11), 'cheer', 'bigkitchen')


def S12(t):
    w = bg_town('day').copy()
    tp, tt = wt(12, 'picnic'), wt(12, 'town')
    q = ease_out_back(p_(t, tp - 0.1, 0.5))
    if q > 0:
        put(w, blanket(), 810, 2850, s=q, shadow=False)
    for i, (x, kind, s, yb) in enumerate([(200, 'mom', 0.55, 2600), (1420, 'mayor', 0.55, 2600)]):
        qq = ease_out(p_(t, tt + i * 0.1, 0.6))
        if qq > 0:
            put(w, adult(kind, False, 'happy'), lerp(x - 400 if i == 0 else x + 400, x, qq), yb, s=s)
    draw_ollie(w, t, 650, 2750, 0.75, 'happy', (150, 150) if t >= tp else (8, 8))
    draw_crumb(w, t, 950, 2760, 0.45, 'cheer', hop=80 * abs(math.sin(t * 6)))
    confetti_t = tp
    return cam(w, 810, 2050, 1.1), {'confetti': tp} if t >= tp else {}


def S13(t):
    w = bg_town('day').copy()
    tb, tg, td, tso = wt(13, 'baker'), wt(13, 'Grandma'), wt(13, 'dog'), wt(13, 'sock')
    put(w, blanket(), 810, 2850, s=1.0, shadow=False)
    if t >= tb - 0.2:
        put(w, adult('baker', False, 'happy'), 300, 2620, s=0.6)
        put(w, bread_loaf(), 520, 2700, s=ease_out_back(p_(t, tb + 0.3, 0.4)) * 0.8 + 1e-3, shadow=False)
    if t >= tg - 0.2:
        put(w, adult('grandma', False, 'happy'), 1300, 2620, s=0.6)
        put(w, pie(), 1060, 2700, s=ease_out_back(p_(t, tg + 0.3, 0.4)) * 0.8 + 1e-3, shadow=False)
    if t >= td - 0.2:
        put(w, dog(), 810, 2850, s=0.8)
        put(w, sock(), 1000, 2420, s=ease_out_back(p_(t, tso, 0.4)) * 0.7 + 1e-3, ang=-30, shadow=False)
        qmark(w, 810, 1950, 0.5, p_(t, tso + 0.2, 0.4))
    c = camlerp(t, [(BOUNDS[12], 450, 2300, 1.5), (tb + 0.6, 450, 2300, 1.5), (tg, 1150, 2300, 1.5), (td, 1150, 2300, 1.5), (td + 0.5, 810, 2300, 1.4), (BOUNDS[13], 810, 2300, 1.45)])
    return cam(w, *c, lift=0.05), {}


def S14(t):
    w = bg_town('day').copy()
    tr, ts = wt(14, 'roared'), wt(14, 'song')
    put(w, blanket(), 810, 2850, s=1.0, shadow=False)
    ppl = [(200, 'mom', 0.55, 2620), (1420, 'mayor', 0.55, 2620), (430, 'baker', 0.6, 2700), (1190, 'grandma', 0.6, 2700)]
    for i, (x, kind, s, yb) in enumerate(ppl):
        put(w, adult(kind, False, 'sing' if t >= ts else 'happy'), x, yb - 20 * abs(math.sin(t * 5 + i)), s=s)
        roar(w, x, yb - 500 * s, t, tr + i * 0.08, maxr=500, word=False, n=2)
    draw_gobble(w, t, 810, 2550, 0.45, 'happy' if t >= ts else 'shock', hat=False, cape=False, fork=False)
    draw_ollie(w, t, 600, 2850, 0.6, 'happy', (8, 8))
    draw_crumb(w, t, 1030, 2860, 0.35, 'cheer')
    notes(w, 810, 1700, t, ts - 0.2, seed=3, size=1.3, n=6)
    return cam(w, 810, 2050, 1.1), {}


def S15(t):
    w = bg_town('day').copy()
    tl, tc = wt(15, 'laughed'), wt(15, 'curled')
    s, x, yb = 1.0, 810, 2880
    draw_gobble(w, t, x, yb - (30 * abs(math.sin(t * 14)) if t >= tl else 0), s, 'laugh' if t >= tl else 'happy', hat=False, cape=False, fork=False, mustache='curl' if t >= tc else 'normal')
    hx, hy = gb_head(x, yb, s)
    sparkles(w, hx, hy + 150, p_(t, tc, 1.0), spread=300, seed=8)
    c = camlerp(t, [(BOUNDS[14], hx, hy + 500, 1.3), (tc, hx, hy + 260, 1.7), (BOUNDS[15], hx, hy + 260, 1.75)])
    return cam(w, *c), {}


def S16(t):
    w = bg_town('day').copy()
    tg, tc, tcr = wt(16, 'gave'), wt(16, 'cookie'), wt(16, 'Crumb')
    put(w, blanket(), 810, 2850, s=1.0, shadow=False)
    s, x, yb = 0.6, 1150, 2700
    draw_gobble(w, t, x, yb, s, 'happy', hat=False, cape=False, fork=False, mustache='curl')
    for i, (px, kind) in enumerate([(250, 'mom'), (1450, 'mayor')]):
        put(w, adult(kind, False, 'happy'), px, 2620, s=0.5)
    mx, my = gb_mouth(x, yb, s)
    flyers(w, [f() for f in SNACKS] * 2, mx, my - 100, t, tg, spread=700, up=1100, seed=6, s=0.6, d=1.8, grav=1200)
    q = ease_io(p_(t, tc, 0.8))
    draw_crumb(w, t, 560, 2830, 0.5, 'cheer' if t >= tcr else 'happy')
    put(w, cookie(), lerp(x - 250, 600, q), lerp(2100, 2400, q) - 200 * math.sin(q * math.pi), s=0.6, shadow=False, anchor='c')
    hearts(w, 700, 2150, p_(t, tcr, 1.4), seed=9)
    c = camlerp(t, [(BOUNDS[15], 810, 2000, 1.1), (tc, 810, 2000, 1.1), (tcr, 750, 2150, 1.35), (BOUNDS[16], 750, 2150, 1.4)])
    return cam(w, *c, lift=0.05), {}


def S17(t): return side_closeup(t, ls(17), 'cheer', 'day', snack=True)


@lru_cache(maxsize=1)
def chef_hat():
    c = Image.new('RGBA', (520, 480), (0, 0, 0, 0))
    paste(c, rrect(330, 120, 30, (250, 250, 250), bevel=20), 260, 400)
    for dx in (-110, 0, 110):
        paste(c, ellipse(200, 200, (252, 252, 252), bevel=40, spec=0.3, amb=0.8), 260 + dx, 260)
    paste(c, ellipse(220, 220, (252, 252, 252), bevel=40, spec=0.3, amb=0.8), 260, 180)
    return c


def S18(t):
    w = bg_town('day').copy()
    tc, tn = wt(18, 'chef'), wt(18, 'nobody')
    s, x, yb = 0.75, 810, 2500
    draw_gobble(w, t, x, yb, s, 'happy', hat=False, cape=False, fork=False, mustache='curl')
    hx, hy = gb_head(x, yb, s)
    qh = ease_out_back(p_(t, tc - 0.1, 0.4))
    if qh > 0:
        put(w, chef_hat(), hx, hy - 150 * s, s=s * qh, shadow=False)
    put(w, table_spr(1600), 810, 2840, s=1.0)
    for k, f in enumerate(SNACKS):
        put(w, f(), 300 + k * 250, 2390, s=0.5, shadow=False)
    ppl = [(170, 'mom'), (1450, 'mayor')]
    for i, (px, kind) in enumerate(ppl):
        put(w, adult(kind, False, 'happy'), px, 2700, s=0.55)
    draw_ollie(w, t, 420, 2860, 0.6, 'happy', (8, 8))
    draw_crumb(w, t, 1200, 2860, 0.4, 'cheer')
    hearts(w, 810, 1600, p_(t, tn, 1.5), seed=1, n=6)
    c = camlerp(t, [(BOUNDS[17], hx, hy + 300, 1.5), (tc + 0.4, hx, hy + 300, 1.5), (tn, 810, 1950, 1.05), (BOUNDS[18], 810, 1950, 1.05)])
    return cam(w, *c), {'confetti': tn} if t >= tn else {}


def S19(t):
    w = bg_home().copy()
    tm, tr = wt(19, 'morning'), wt(19, 'roar')
    draw_ollie(w, t, 810, 2750, 0.95, 'nervous' if t >= tr - 0.6 else 'happy', (8, 8), belly=belly_pump(t, tr - 0.6, 1.2, 20))
    draw_crumb(w, t, 1250, 2780, 0.5, 'shock' if t >= tr else 'happy')
    qmark(w, 1100, 1500, 0.6, p_(t, tr + 0.2, 0.4))
    c = camlerp(t, [(BOUNDS[18], 810, 1950, 1.2), (tr, 810, 2050, 1.5), (BOUNDS[19], 810, 2100, 1.6)])
    return cam(w, *c), {}


def S20(t):
    w = bg_home().copy()
    tq = wt(20, 'quacked')
    draw_ollie(w, t, 810, 2750, 0.95, 'shock' if t >= tq else 'nervous', (8, 8), belly=belly_pump(t, tq, 0.6, 50))
    q = ease_out_back(p_(t, tq + 0.05, 0.4))
    if q > 0:
        put(w, duck(), 1120, 2400 - 150 * q, s=1.0 * q, shadow=False, anchor='c')
    big_word(w, 'quack!', 980, 1500, p_(t, tq, 1.9), 220, (255, 225, 70), rot=8)
    draw_crumb(w, t, 1300, 2780, 0.5, 'shock' if t >= tq else 'happy', hop=120 * math.sin(p_(t, tq, 0.5) * math.pi))
    c = camlerp(t, [(BOUNDS[19], 810, 2100, 1.6), (tq, 810, 2100, 1.6), (tq + 0.3, 950, 2000, 1.4), (BOUNDS[20], 950, 2000, 1.4)])
    fx = {}
    if t >= le(20) + 0.7:
        fx['black'] = 1.0
    return cam(w, *c, shake=0.1 if tq <= t < tq + 0.5 else 0, t=t), fx


def CARD(t): return card_scene(t, 'home')


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'ran'), 'whoosh', 0.4)); a((wt(1, 'Crumb'), 'stinger', 0.35))
    a((wt(2, 'roars'), 'rumble', 0.45)); a((wt(2, 'missing'), 'trombone', 0.25))
    a((wt(3, 'followed'), 'tick', 0.3)); a((wt(3, 'castle'), 'stinger', 0.4))
    a((wt(4, 'biggest'), 'sparkle', 0.35)); a((wt(4, 'Crumb'), 'pop', 0.4))
    for i in (5, 11, 17):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(6, 'lifted'), 'whoosh', 0.3)); a((wt(6, 'roared'), 'boom', 0.45)); a((wt(6, 'roared'), 'rumble', 0.6)); a((wt(6, 'pots'), 'boom', 0.4)); a((wt(6, 'down'), 'pop', 0.4))
    a((wt(7, 'cry'), 'trombone', 0.3))
    a((wt(8, 'roared'), 'rumble', 0.35)); a((wt(8, 'laughed'), 'tickle', 0.35))
    a((wt(9, 'ate'), 'munch', 0.45)); a((wt(9, 'ate', 1), 'munch', 0.45)); a((wt(9, 'ate', 1) + 0.5, 'munch', 0.4))
    a((wt(10, 'too'), 'rumble', 0.3)); a((wt(10, 'company'), 'sparkle', 0.45))
    a((wt(12, 'picnic'), 'cheer', 0.4)); a((wt(12, 'picnic'), 'pop', 0.4))
    a((wt(13, 'bread'), 'pop', 0.45)); a((wt(13, 'pie'), 'pop', 0.45)); a((wt(13, 'sock'), 'trombone', 0.4))
    a((wt(14, 'roared'), 'rumble', 0.5)); a((wt(14, 'song'), 'sparkle', 0.5)); a((wt(14, 'song'), 'cheer', 0.3))
    a((wt(15, 'laughed'), 'tickle', 0.4)); a((wt(15, 'curled'), 'sparkle', 0.45))
    a((wt(16, 'gave'), 'whoosh', 0.4)); a((wt(16, 'cookie'), 'pop', 0.4)); a((wt(16, 'Crumb'), 'sparkle', 0.45))
    a((wt(18, 'chef'), 'pop', 0.4)); a((wt(18, 'nobody'), 'cheer', 0.45))
    a((wt(19, 'roar'), 'tick', 0.3)); a((wt(20, 'quacked'), 'stinger', 0.55)); a((wt(20, 'quacked') + 0.05, 'pop', 0.5))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
