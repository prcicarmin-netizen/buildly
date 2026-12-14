"""Part one: when your tummy growls, it roars like a real lion."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *
from base_cast import bakery

TOWN = [(230, 'mom', 0.6, 2600), (1390, 'baker', 0.6, 2600), (400, 0, 0.75, 2840), (1230, 3, 0.75, 2850)]


def ollie_roar(w, t, x, yb, s, tr, base='happy', d=1.1, arms=None):
    on = roaring(t, tr, d)
    face = 'roar' if on else base
    a = arms or ((150, 150) if on else (8, 8))
    draw_ollie(w, t, x, yb, s, face, a, belly=belly_pump(t, tr, d))
    roar(w, x, yb - O_BELLY * s, t, tr, maxr=1300 * s, wsize=s)


def S1(t):
    w = bg_town('day').copy()
    tg, tr = wt(1, 'growls'), wt(1, 'roars')
    town_folk_shock(w, t, tr + 0.1, TOWN)
    gq = belly_pump(t, tg, 0.5, 25)
    if t < tr:
        draw_ollie(w, t, 810, 2650, 0.95, 'nervous' if t >= tg else 'happy', (8, 8), belly=gq)
    else:
        ollie_roar(w, t, 810, 2650, 0.95, tr, 'nervous', 1.4)
    c = camlerp(t, [(0, 810, 1950, 1.7), (tg, 810, 2050, 1.8), (tr, 810, 2100, 1.15), (BOUNDS[1], 810, 2150, 1.1)])
    return cam(w, *c, shake=0.2 if roaring(t, tr, 1.0) else 0, t=t), {}


def S2(t):
    w = bg_town('day').copy()
    to, tc, ts = wt(2, 'Ollie'), wt(2, 'Crumb'), wt(2, 'snacks')
    wave = 140 + 25 * math.sin(t * 9) if to <= t < tc else 8
    draw_ollie(w, t, 560, 2780, 1.0, 'happy', (8, wave))
    q = p_(t, tc - 0.1, 0.4)
    if q > 0:
        hop = 60 * abs(math.sin(t * 5))
        draw_crumb(w, t, 1180, 2780, 0.95 * ease_out_back(q), 'cheer' if t >= ts else 'happy', hop=hop)
    sparkles(w, 1180, 2300, p_(t, tc, 1.0), spread=220, seed=3)
    if t >= ts:
        for k, f in enumerate((cookie, cupcake, candy)):
            qq = p_(t, ts + k * 0.12, 0.4)
            put(w, f(), 1000 + k * 180, 2050 - 60 * ease_out_back(qq), s=0.7 * ease_out_back(qq), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[1], 760, 2050, 1.35), (tc - 0.2, 760, 2050, 1.35), (tc + 0.4, 880, 2150, 1.4), (BOUNDS[2], 900, 2150, 1.45)])
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'cheer', 'day')


def S4(t):
    tr, tb = wt(4, 'roared'), wt(4, 'flew')
    w = (bg_library() if t < tr + 0.15 else bg_library_empty()).copy()
    put(w, adult('librarian', False, 'shock' if t >= tr else 'happy'), 1250, 2700, s=0.75)
    ollie_roar(w, t, 450, 2780, 0.9, tr, 'nervous')
    flyers(w, [book_spr(k) for k in range(14)], 810, 1350, t, tr + 0.1, spread=1100, up=1300, seed=2, s=1.0, d=1.8, grav=1500)
    c = camlerp(t, [(BOUNDS[3], 800, 1900, 1.15), (tr, 600, 2050, 1.35), (tr + 0.3, 810, 1700, 1.05), (BOUNDS[4], 810, 1750, 1.05)])
    return cam(w, *c, shake=0.15 if roaring(t, tr) else 0, t=t), {}


def S5(t):
    w = bg_class().copy()
    tr, th, td = wt(5, 'roared'), wt(5, 'hid'), wt(5, 'desk')
    q = ease_in = p_(t, th - 0.1, 0.35)
    put(w, adult('teacher', False, 'shock' if t >= tr else 'happy'), 1100, 2500 + 520 * ease_out(q), s=0.85)
    put(w, desk(), 1100, 2620, s=1.05, shadow=True)
    if t >= td:
        sparkles(w, 1100, 1950, p_(t, td, 0.8), spread=200, seed=4, size=0.6)
    ollie_roar(w, t, 400, 2800, 0.9, tr, 'nervous')
    c = camlerp(t, [(BOUNDS[4], 700, 2000, 1.25), (tr, 650, 2050, 1.3), (th, 900, 2000, 1.3), (BOUNDS[5], 1000, 1950, 1.45)])
    return cam(w, *c, lift=0.08, shake=0.15 if roaring(t, tr) else 0, t=t), {}


def S6(t): return side_closeup(t, ls(6), 'cheer', 'day')


def S7(t):
    w = bg_home().copy()
    tr, tb, tl = wt(7, 'roared'), wt(7, 'blew'), wt(7, 'loved')
    put(w, adult('grandma', False, 'shock' if tr + 0.2 <= t < tl else 'happy'), 1150, 2550, s=0.8)
    put(w, table_spr(1100), 1000, 2800, s=1.0)
    put(w, cake(t < tb + 0.2), 1000, 2270, s=0.8, shadow=False)
    if t >= tb:
        for k in range(3):
            poof(w, 900 + k * 100, 1900, p_(t, tb + 0.15 + k * 0.08, 0.8), size=0.4, col=(220, 220, 230), seed=k)
    hearts(w, 1150, 1650, p_(t, tl, 1.5), seed=3)
    ollie_roar(w, t, 420, 2850, 0.85, tr, 'proud' if t >= tl else 'nervous')
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.15), (tr, 700, 2050, 1.25), (tb, 950, 2000, 1.4), (tl, 1000, 1900, 1.3), (BOUNDS[7], 900, 1950, 1.2)])
    return cam(w, *c, lift=0.08, shake=0.12 if roaring(t, tr) else 0, t=t), {}


def S8(t):
    w = bg_town('day').copy()
    tm, tg = wt(8, 'morning'), wt(8, 'gone')
    # snacks on a little stand vanish one by one
    put(w, table_spr(800), 1150, 2700, s=0.8)
    for k, f in enumerate(SNACKS[:4]):
        tv = tg - 0.6 + k * 0.15
        if t < tv:
            put(w, f(), 950 + k * 135, 2440, s=0.55)
        else:
            poof(w, 950 + k * 135, 2380, p_(t, tv, 0.6), size=0.35, seed=k)
    draw_ollie(w, t, 450, 2800, 0.9, 'shock' if t >= tg else 'happy', (8, 8))
    draw_crumb(w, t, 1150, 2350, 0.5, 'shock' if t >= tg else 'happy', shadow=False) if False else None
    qmark(w, 450, 1600, 0.6, p_(t, tg + 0.1, 0.4))
    c = camlerp(t, [(BOUNDS[7], 810, 2050, 1.2), (tg, 810, 2050, 1.2), (BOUNDS[8], 760, 2050, 1.35)])
    return cam(w, *c), {}


def S9(t):
    tb, tc, tl = wt(9, 'bakery'), wt(9, 'candy'), wt(9, 'lunchbox')
    if t < tc - 0.1:
        w = bg_town('day').copy()
        put(w, bakery(), 810, 2550, s=1.3)
        tumble = (t - tb) * 300 if t > tb else 0
        put(w, ellipse(140, 120, (190, 160, 110), bevel=30), 200 + tumble, 2750, s=1, ang=tumble, shadow=False)
        draw_ollie(w, t, 1300, 2850, 0.75, 'nervous', (8, 8))
        img = cam(w, 810, 2000, 1.2)
    elif t < tl - 0.1:
        w = bg_town('day').copy()
        img_b = bakery().copy()
        img_b = Image.blend(img_b, Image.new('RGBA', img_b.size, (170, 120, 230, 255)), 0.35)
        img_b.putalpha(bakery().split()[3])
        put(w, img_b, 810, 2550, s=1.3)
        put(w, candy(), 810, 2080, s=1.2, ang=180, shadow=False)
        draw_crumb(w, t, 1300, 2850, 0.6, 'worried')
        img = cam(w, 810, 2000, 1.2)
    else:
        w = blur_of('day').copy()
        put(w, lunchbox(True), 810, 2500, s=1.6, shadow=False)
        put(w, ellipse(40, 30, (230, 190, 120), bevel=8), 810, 2380, s=1, shadow=False)
        draw_ollie(w, t, 380, 3000, 1.0, 'shock', (8, 8), shadow=False)
        img = cam(w, 700, 2000, 1.4 + 0.1 * p_(t, tl, 1.0))
    return img, {}


def S10(t):
    w = bg_town('dusk').copy()
    tbn, tf, tbl = wt(10, 'Baron'), wt(10, 'fork'), wt(10, 'belly')
    wob = 0.04 if tbl <= t < tbl + 0.8 else 0
    draw_gobble(w, t, 810, 2850, 0.9, 'grin', wob=wob)
    fx_, fy_ = 810 + 592 * 0.9, 2850 + 90 * 0.9 - 2143 * 0.9
    sparkles(w, fx_, fy_, p_(t, tf, 0.9), spread=200, seed=5, size=0.8)
    c = camlerp(t, [(BOUNDS[9], 810, 2350, 1.6), (tbn, 810, 2350, 1.6), (tbn + 0.9, 810, 1450, 1.35), (tf, 1050, 1150, 1.35), (tbl, 810, 1900, 1.1), (BOUNDS[10], 810, 1950, 1.08)])
    return vig(cam(w, *c), 0.35), {}


def S11(t):
    w = bg_town('dusk').copy()
    tb, tc, td = wt(11, 'bread'), wt(11, 'cake'), wt(11, 'door')
    s, x, yb = 0.75, 1050, 2850
    put(w, bakery(), 380, 2500, s=1.0)
    if t < td:
        paste(w, rrect(240, 290, 30, (150, 90, 60), bevel=24), 380, 2520 - 120)
    mx, my = gb_mouth(x, yb, s)
    chew = any(0 < t - th < 0.7 for th in (tb + 0.4, tc + 0.4, td + 0.4))
    draw_gobble(w, t, x, yb, s, 'grin' if not chew else 'happy', wob=0.03 if chew else 0)
    into_mouth(w, bread_loaf(), 450, 2100, mx, my, t, tb - 0.1, s=1.0)
    into_mouth(w, cake(False), 380, 2000, mx, my, t, tc - 0.1, s=0.5) if t >= tb + 0.5 else None
    if t >= td - 0.1:
        into_mouth(w, rrect(240, 290, 30, (150, 90, 60), bevel=24), 380, 2400, mx, my, t, td - 0.1, s=1.0)
    c = camlerp(t, [(BOUNDS[10], 810, 1950, 1.08), (td, 810, 1950, 1.08), (BOUNDS[11], 900, 1800, 1.2)])
    return cam(w, *c), {}


def S12(t):
    w = bg_gray().copy()
    tt, tr, tn = wt(12, 'tummy'), wt(12, 'roaring'), wt(12, 'Nobody')
    folks = [(250, 'mom', 0.62, 2650), (1370, 'mayor', 0.62, 2650), (560, 'baker', 0.7, 2800), (1080, 'teacher', 0.7, 2800)]
    for i, (x, kind, s, yb) in enumerate(folks):
        put(w, adult(kind, False, 'grump' if t < tr else 'shock'), x, yb, s=s)
        roar(w, x, yb - 450 * s / 0.62, t, tr + i * 0.35, maxr=600, word=(i % 2 == 0), wsize=0.5, n=2)
        roar(w, x, yb - 450 * s / 0.62, t, tr + 1.6 + i * 0.3, maxr=600, word=False, n=2)
    draw_ollie(w, t, 810, 2700, 0.8, 'nervous', (8, 8))
    img = cam(w, 810, 2050, 1.1 + 0.1 * p_(t, tn, 1.0), shake=0.1 if t >= tr else 0, t=t)
    return desat(img, 0.35), {}


def S13(t): return side_closeup(t, ls(13), 'worried', 'gray', confetti=False, gray=0.3)


def S14(t):
    w = bg_town('dusk').copy()
    tm, tb = wt(14, 'marched'), wt(14, 'biggest')
    q = ease_io(p_(t, tm, 1.6))
    mx = lerp(200, 560, q)
    draw_gobble(w, t, 1250, 2880, 0.8, 'grin')
    big = roaring(t, tb, 2.0)
    if t < tb:
        draw_ollie(w, t, mx, 2750 - (20 * abs(math.sin(t * 8)) if tm < t < tm + 1.6 else 0), 0.9, 'determined', (8, 8))
    else:
        draw_ollie(w, t, mx, 2750, 0.9, 'roar' if big else 'determined', (150, 150) if big else (8, 8), belly=belly_pump(t, tb, 2.0, 80))
        for k in range(5):
            shockwave(w, mx, 2750 - O_BELLY * 0.9, p_(t, tb + k * 0.16, 1.0), maxr=1900)
        big_word(w, 'roar!', mx + 150, 1600, p_(t, tb, 1.9), 300, (255, 170, 60), rot=-8)
    c = camlerp(t, [(BOUNDS[13], 810, 2000, 1.1), (tb, 700, 2050, 1.3), (tb + 0.5, 700, 1950, 1.2), (BOUNDS[14], 700, 1950, 1.2)])
    return cam(w, *c, shake=0.35 if big else 0, t=t), {'wind': 1.0} if big else {}


def S15(t):
    w = bg_town('dusk').copy()
    th, tc, tm = wt(15, 'hat'), wt(15, 'cape'), wt(15, 'mustache')
    s, x, yb = 0.85, 810, 2880
    hx, hy = gb_head(x, yb, s)
    draw_gobble(w, t, x, yb, s, 'shock', hat=t < th, cape=t < tc, mustache='flap' if (t >= tm and int(t * 10) % 2) else 'normal')
    if t >= th:
        tt = t - th
        put(w, top_hat(), hx + 900 * tt, hy - 330 * s - 900 * tt + 300 * tt * tt, s=s, ang=-300 * tt, shadow=False, anchor='c')
    if t >= tc:
        tt = t - tc
        put(w, cape_spr(), x + 1200 * tt, yb - 1300 * s - 500 * tt, s=s * 0.9, ang=-120 * tt, shadow=False, anchor='c', alpha=max(0, 1 - tt / 2.5))
    c = camlerp(t, [(BOUNDS[14], 810, 1600, 1.25), (th, 810, 1500, 1.35), (tc, 900, 1900, 1.05), (tm, hx, hy + 250, 1.7), (BOUNDS[15], hx, hy + 250, 1.75)])
    return cam(w, *c, shake=0.15, t=t), {'wind': 0.9}


def S16(t):
    w = bg_town('dusk').copy()
    tb, tl = wt(16, 'Baron'), wt(16, 'licked')
    s, x, yb = 1.0, 810, 2880
    draw_gobble(w, t, x, yb, s, 'lick' if t >= tl else 'grump', hat=False, cape=False)
    fx_, fy_ = x + 592 * s, yb + 90 * s - 2143 * s
    sparkles(w, fx_, fy_, p_(t, tl + 0.2, 0.9), spread=200, seed=6, size=0.8)
    hx, hy = gb_head(x, yb, s)
    c = camlerp(t, [(BOUNDS[15], hx, hy + 300, 1.4), (tl, hx + 150, hy + 200, 1.7), (BOUNDS[16], hx + 180, hy + 150, 1.85)])
    return vig(cam(w, *c), 0.4), {}


def S17(t):
    w = bg_town('dusk').copy()
    tg, tt = wt(17, 'grinned'), wt(17, 'tasty')
    draw_gobble(w, t, 1100, 2880, 0.85, 'grin' if t >= tg else 'grump', hat=False, cape=False)
    draw_ollie(w, t, 380, 2800, 0.85, 'shock' if t >= tt else 'determined', (8, 8))
    draw_crumb(w, t, 620, 2830, 0.5, 'scared' if t >= tt else 'worried')
    sparkles(w, 1100, 1400, p_(t, tt, 1.0), spread=250, seed=7)
    c = camlerp(t, [(BOUNDS[16], 1050, 1500, 1.4), (tt - 0.3, 1050, 1500, 1.4), (tt + 0.4, 810, 2000, 1.1), (BOUNDS[17], 810, 2000, 1.12)])
    return cam(w, *c), {}


def S18(t):
    w = bg_town('dusk').copy()
    tc, ts, tn = wt(18, 'Crumb'), wt(18, 'sprinkled'), wt(18, 'nose')
    s, x, yb = 0.9, 900, 2880
    hx, hy = gb_head(x, yb, s)
    nose_x, nose_y = hx, hy + 50 * s
    sniff = t >= tn
    draw_gobble(w, t, x, yb, s, 'shock' if sniff else 'grin', hat=False, cape=False, wob=0.02 if sniff else 0)
    q = p_(t, tc, 0.9)
    cx_ = lerp(300, nose_x - 230, ease_io(q))
    cy_ = lerp(2850, nose_y + 60, ease_out(q)) - 450 * math.sin(q * math.pi)
    draw_crumb(w, t, cx_, cy_, 0.42, 'cheer' if t >= ts else 'happy', shadow=q < 0.05)
    if t >= ts:
        rnd = random.Random(1)
        for k in range(16):
            qq = ((t - ts) * 1.4 + k / 16) % 1
            put(w, ellipse(24, 18, (230, 180, 110), bevel=6), lerp(cx_ + 40, nose_x, qq) + rnd.uniform(-30, 30), lerp(cy_ - 120, nose_y, qq) - 60 * math.sin(qq * math.pi), s=1, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[17], 800, 1900, 1.1), (tc + 0.5, 800, 1700, 1.2), (ts, nose_x - 100, nose_y + 200, 1.8), (BOUNDS[18], nose_x - 100, nose_y + 200, 1.95)])
    return cam(w, *c), {}


def S19(t):
    w = bg_town('dusk').copy()
    ta, to, tc = wt(19, 'Achoo'), wt(19, 'Out'), wt(19, 'cheered')
    s, x, yb = 0.8, 1000, 2880
    mx, my = gb_mouth(x, yb, s)
    for i, (xx, kind, ss, yy) in enumerate([(180, 'mom', 0.55, 2700), (430, 'baker', 0.55, 2750)]):
        j = 120 * abs(math.sin((t - tc) * 7)) if t >= tc else 0
        put(w, adult(kind, False, 'happy' if t >= to else 'grump'), xx, yy - j, s=ss)
    sneeze = ta <= t < ta + 0.9
    draw_gobble(w, t, x, yb, s, 'shock' if not sneeze else 'laugh', hat=False, cape=False, ang=-8 * math.sin(p_(t, ta, 0.6) * math.pi))
    if t >= ta:
        poof(w, mx - 100, my, p_(t, ta, 0.7), size=1.0, seed=2)
        flyers(w, [f() for f in SNACKS] * 3, mx, my, t, ta + 0.05, spread=1000, up=1500, seed=4, s=0.75, d=2.2, grav=1300)
    draw_crumb(w, t, 640, 2880, 0.45, 'cheer' if t >= ta else 'happy', hop=150 * abs(math.sin((t - tc) * 7)) if t >= tc else 0)
    c = camlerp(t, [(BOUNDS[18], 950, 1500, 1.5), (ta, 950, 1500, 1.5), (ta + 0.6, 810, 1800, 1.05), (BOUNDS[19], 810, 1900, 1.05)])
    fx = {'confetti': tc} if t >= tc else {}
    return cam(w, *c, shake=0.3 if sneeze else 0, t=t), fx


def S20(t): return side_closeup(t, ls(20), 'cheer', 'day', snack=True)


def S21(t):
    w = bg_town('dusk').copy()
    tb, th, ts, tr = wt(21, 'belly'), wt(21, 'huge'), wt(21, 'sad'), wt(21, 'roar')
    s, x, yb = 0.85, 1000, 2880
    bx, by = gb_belly(x, yb, s)
    draw_gobble(w, t, x, yb, s, 'sad' if t >= ts else 'shock', hat=False, cape=False, mustache='droop' if t >= ts else 'normal', wob=0.04 if t >= th else 0)
    roar(w, bx, by, t, th, maxr=1400, word=False, n=4)
    draw_ollie(w, t, 300, 2800, 0.8, 'shock' if t >= th else 'happy', (8, 8))
    draw_crumb(w, t, 560, 2840, 0.45, 'shock' if t >= th else 'happy')
    img = cam(w, 810, 1950 - 200 * p_(t, ts, 1.0), 1.1 + 0.15 * p_(t, ts, 1.2), shake=0.12 if t >= th else 0, t=t)
    return desat(vig(img, 0.3 * p_(t, ts, 1.0)), 0.3 * p_(t, ts, 1.0)), {}


def S22(t):
    w = bg_town('dusk').copy()
    tg, tc, tr = wt(22, 'grabbed'), wt(22, 'Crumb'), wt(22, 'ran')
    s, yb = 0.8, 2880
    x = 1000 if t < tr else 1000 + 1500 * (t - tr) ** 1.3
    lx, ly = gb_lhand(x, yb, s)
    draw_gobble(w, t, x, yb - (40 * abs(math.sin(t * 12)) if t >= tr else 0), s, 'sad', hat=False, cape=False, mustache='droop')
    if t < tg + 0.1:
        draw_crumb(w, t, 560, 2840, 0.45, 'happy' if t < tg else 'shock')
    else:
        q = ease_out(p_(t, tg + 0.1, 0.4))
        draw_crumb(w, t, lerp(560, lx, q), lerp(2840, ly + 80, q), 0.45, 'scared', shadow=False)
    draw_ollie(w, t, 300, 2800, 0.8, 'shock' if t < tr else 'sad', (8, 8) if t < tr else (8, 140))
    c = camlerp(t, [(BOUNDS[21], 810, 1950, 1.1), (tr, 810, 1950, 1.1), (BOUNDS[22], 600, 2050, 1.3)])
    fx = {}
    if t >= le(22) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c), 0.3 + 0.5 * p_(t, tr, 1.5)), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'growls'), 'rumble', 0.4)); a((wt(1, 'roars'), 'boom', 0.45)); a((wt(1, 'roars'), 'rumble', 0.5))
    a((wt(2, 'Crumb'), 'sparkle', 0.5)); a((wt(2, 'snacks'), 'pop', 0.4))
    for i in (3, 6, 20):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(4, 'roared'), 'rumble', 0.5)); a((wt(4, 'roared') + 0.1, 'whoosh', 0.5)); a((wt(4, 'shelf'), 'boom', 0.2))
    a((wt(5, 'roared'), 'rumble', 0.5)); a((wt(5, 'hid'), 'whoosh', 0.4)); a((wt(5, 'desk'), 'trombone', 0.3))
    a((wt(7, 'roared'), 'rumble', 0.5)); a((wt(7, 'blew'), 'wind', 0.5)); a((wt(7, 'loved'), 'cheer', 0.35)); a((wt(7, 'loved'), 'sparkle', 0.4))
    a((wt(8, 'gone') - 0.6, 'pop', 0.3)); a((wt(8, 'gone') - 0.3, 'pop', 0.3)); a((wt(8, 'gone'), 'stinger', 0.4))
    a((wt(9, 'bakery'), 'wind', 0.3)); a((wt(9, 'candy'), 'tick', 0.3)); a((wt(9, 'lunchbox'), 'trombone', 0.35))
    a((wt(10, 'Baron'), 'stinger', 0.5)); a((wt(10, 'fork'), 'flash', 0.35)); a((wt(10, 'belly'), 'rumble', 0.35))
    for wd in ('bread', 'cake', 'door'):
        a((wt(11, wd) + 0.35, 'munch', 0.55))
    a((wt(12, 'roaring'), 'rumble', 0.5)); a((wt(12, 'roaring') + 0.7, 'rumble', 0.4)); a((wt(12, 'Nobody'), 'trombone', 0.3))
    a((wt(14, 'marched'), 'whoosh', 0.3)); a((wt(14, 'biggest'), 'boom', 0.55)); a((wt(14, 'biggest'), 'rumble', 0.6)); a((wt(14, 'biggest') + 0.2, 'wind', 0.5))
    a((wt(15, 'hat'), 'whoosh', 0.45)); a((wt(15, 'cape'), 'whoosh', 0.45)); a((wt(15, 'mustache'), 'wind', 0.4))
    a((wt(16, 'licked'), 'munch', 0.4)); a((wt(16, 'licked') + 0.2, 'sparkle', 0.35))
    a((wt(17, 'grinned'), 'stinger', 0.4)); a((wt(17, 'tasty'), 'sparkle', 0.3))
    a((wt(18, 'Crumb'), 'whoosh', 0.45)); a((wt(18, 'sprinkled'), 'tickle', 0.45))
    a((wt(19, 'Achoo'), 'bigsneeze', 0.6)); a((wt(19, 'Achoo') + 0.1, 'poof', 0.5)); a((wt(19, 'cheered'), 'cheer', 0.5))
    a((wt(21, 'huge'), 'rumble', 0.6)); a((wt(21, 'sad'), 'trombone', 0.3))
    a((wt(22, 'grabbed'), 'whoosh', 0.5)); a((wt(22, 'ran'), 'stinger', 0.55))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
