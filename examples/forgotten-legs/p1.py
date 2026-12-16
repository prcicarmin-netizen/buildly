"""Part one: when you forget something, it grows legs and comes looking for you."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *


def S1(t):
    w = bg_town('day').copy()
    tf, tg, tl, tc, tk = wt(1, 'forget'), wt(1, 'grows'), wt(1, 'legs'), wt(1, 'comes'), wt(1, 'looking')
    q = ease_out_back(p_(t, tg - 0.05, 0.45))
    run = p_(t, tc - 0.1, 0.2)
    mx = 760 + 250 * max(0, t - 0.2) if t < tc else 1150 + 210 * (t - tc)
    mx = min(mx, 1240) if t < tc else mx
    folk(w, t, mx, 2420, 0.62, 'mom', 'happy' if t < tk else 'shock', hop=34 * abs(math.sin(t * 8)))
    ux = 560 + max(0, t - tc) * 330
    mood = 'sad' if tf - 0.2 <= t < tg else ('shock' if tg <= t < tc else 'happy')
    if t >= tc:
        for i, (spr, s, off, shoe) in enumerate([(teddy('cheer'), 0.62, -380, (90, 190, 250)), (sandwich(), 0.6, -720, (255, 200, 60)), (donut(), 0.9, -1020, (140, 220, 120))]):
            thing(w, t, spr, ux + off, 2660 - 60 * (i % 2), s, run=1, shoe=shoe, seed=i * 1.7, ln=110, sink=20)
    thing(w, t, umbrella(mood=mood), ux, 2700, 1.0, run=run, legs=max(0, q), ln=150, th=30, sh=92, gap=56, shoe=(255, 90, 90), sink=110, hop=120 * math.sin(p_(t, tg, 0.45) * math.pi), ang=0 if t >= tg else 5 * math.sin(t * 2))
    sparkles(w, 560, 2400, p_(t, tl, 0.8), spread=320, seed=2)
    c = camlerp(t, [(0, 600, 2180, 1.65), (tf, 580, 2200, 1.85), (tg, 560, 2230, 1.95), (tl + 0.2, 560, 2260, 1.7), (tc, 640, 2150, 1.35), (tk + 0.2, 860, 2060, 1.08), (BOUNDS[1], 900, 2060, 1.06)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tn, tm, tb = wt(2, 'Nico'), wt(2, 'Mitt'), wt(2, 'bus')
    if t > tb - 0.9:
        put(w, bus(), -700 + 1500 * (t - tb + 0.9), 2230, s=0.95)
    wave = 140 + 22 * math.sin(t * 10) if tn - 0.1 <= t < tm - 0.3 else (70 if t >= tm - 0.3 else 10)
    draw_nico(w, t, 560, 2700, 1.0, 'happy', (10, wave))
    q = p_(t, tm - 0.12, 0.4)
    if q > 0:
        draw_mitt(w, t, 1130, 2690, 0.92 * max(0.05, ease_out_back(q)), 'happy' if t < tb else 'cheer', hop=(1 - p_(t, tm + 0.3, 1.5)) * 90 * abs(math.sin((t - tm) * 7)), wave=int(3 * math.sin(t * 9)) * 5)
    sparkles(w, 1130, 2300, p_(t, tm, 1.0), spread=300, seed=3)
    c = camlerp(t, [(BOUNDS[1], 600, 2050, 1.5), (tm - 0.3, 600, 2050, 1.5), (tm + 0.25, 850, 2080, 1.28), (BOUNDS[2], 850, 2080, 1.34)])
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'cheer', 'day')


def S4(t):
    w = bg_class().copy()
    tf, ts, to, td = wt(4, 'followed'), wt(4, 'school'), wt(4, 'out'), wt(4, 'disappointed')
    folk(w, t, 730, 2210, 0.5, 'teacher', 'happy' if t < ts else 'shock')
    look = t >= ts
    draw_nico(w, t, 1150, 2700, 0.92, 'happy' if not look else ('nervous' if t >= td - 0.2 else 'shock'), (8, 8) if not look else (40, 30))
    q = ease_out(p_(t, tf - 0.2, ts - tf + 0.2))
    x = lerp(-260, 430, q)
    running = t < ts
    hm = 'pant' if t < td - 0.15 else 'sad'
    bend = 8 * math.sin(t * 11) if ts <= t < td - 0.15 else 0
    thing(w, t, homework(hm), x, 2720, 0.95, run=1.0 if running else 0, ln=150, th=26, sh=90, gap=70, shoe=(90, 180, 250), hop=0 if running else 14 * abs(math.sin(t * 9)) * (t < td), ang=bend * 0.4)
    if ts <= t < td:  # sweat drops
        for k in range(4):
            pp = ((t * 1.7 + k / 4) % 1)
            put(w, drop_spr(), x + (-1 if k % 2 else 1) * (210 + 130 * pp), 2180 - 170 * math.sin(pp * 2.6) - 30 * k, s=1.1, alpha=1 - pp, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[3], 810, 2000, 1.1), (ts, 800, 2030, 1.15), (to, 660, 2080, 1.35), (td, 440, 2180, 1.6), (BOUNDS[4], 430, 2200, 1.7)])
    return cam(w, *c, lift=0.16), {}


def S5(t):
    w = bg_town('day').copy()
    tp, tt, tc, tw = wt(5, 'pants'), wt(5, 'They'), wt(5, 'chased'), wt(5, 'work')
    run = t >= tc - 0.15
    r = max(0, t - tc + 0.15)
    dx = 860 + 190 * r
    folk(w, t, dx, 2640, 0.85, 'dad', 'happy' if t < tp - 0.05 else 'shock', boxers=True, hop=80 * abs(math.sin(t * 11)) if run else 70 * math.sin(p_(t, tp, 0.4) * math.pi), ang=-8 if run else 0)
    if t >= tt - 0.35:
        px = lerp(-260, 290, ease_out(p_(t, tt - 0.35, 0.5))) + 190 * r
        draw_pants(w, t, px, 2730, 1.05, run=1.0)
        if run:
            for k in range(4):
                pp = ((t * 2 + k / 4) % 1)
                put(w, puff_spr((240, 232, 214)), px - 190 - 190 * pp, 2710 - 50 * pp, s=0.25 + 0.45 * pp, alpha=0.75 * (1 - pp), shadow=False, anchor='c')
    if t >= tw - 0.5:
        put(w, sign('WORK', 420, (190, 230, 255), (40, 70, 120), 110), 1330, 1300, s=1.0 * ease_out_back(p_(t, tw - 0.5, 0.35)), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[4], 860, 1990, 1.55), (tp, 860, 2180, 1.6), (tt, 700, 2060, 1.2), (tw, 900, 2040, 1.12), (BOUNDS[5], 960, 2040, 1.12)])
    return cam(w, *c), {'wind': 0.5} if run else {}


def S6(t):
    tg, tt, ty, tb, ta, tal, td = wt(6, 'Grandma'), wt(6, 'teeth'), wt(6, 'They'), wt(6, 'bakery'), wt(6, 'ate'), wt(6, 'all'), wt(6, 'donuts')
    if t < ty - 0.12:
        w = bg_home().copy()
        folk(w, t, 810, 2700, 1.0, 'grandma', 'happy' if t < tt - 0.15 else 'gum')
        if t < tt - 0.15:
            pass
        sparkles(w, 810, 1640, p_(t, tt - 0.1, 0.7), spread=200, seed=3, n=4)
        return cam(w, 810, 1900, 1.3 + 0.5 * ease_io(p_(t, tg, 1.1))), {}
    w = bg_town('day', False).copy()
    put(w, bakery(), 810, 2230, s=1.6)
    put(w, sign('BAKERY', 620, (255, 214, 120), (120, 60, 40), 110), 810, 1395, s=0.95, shadow=False, anchor='c')
    ar = t >= ta - 0.3
    x = lerp(-250, 560, ease_out(p_(t, ty - 0.1, tb - ty + 0.5)))
    put(w, table_spr(900), 1010, 2820, s=0.85, sx=1 / 0.85)
    n = 5
    for k in range(n):
        te = ta + (td - ta + 0.25) * k / (n - 1)
        dxx, dy = 1290 - (n - 1 - k) * 140, 2395 - (40 if k % 2 else 0)
        if t < te:
            put(w, donut([(255, 130, 175), (120, 76, 50), (255, 214, 110)][k % 3]), dxx, dy, s=0.75, shadow=False)
        else:
            boopq = p_(t, te, 0.5)
            sparkles(w, dxx, dy - 90, boopq, spread=90, seed=k, n=4, size=0.6)
    if ar:
        x = lerp(560, 1290, ease_io(p_(t, ta - 0.1, td - ta + 0.4)))
        yb, op = 2560, abs(math.sin(t * 15))
        yb = lerp(2740, 2420, ease_out(p_(t, ta - 0.3, 0.2)))
    else:
        yb, op = 2740, 0.5 * abs(math.sin(t * 12))
    thing(w, t, teeth(round(op * 4) / 4), x, yb, 0.8, run=0.9 if not ar else 0.5, ln=100, th=26, sh=80, gap=64, shoe=(150, 110, 220), sink=34, hop=40 * op if ar else 0, shadow=not ar)
    if ar:
        rnd = random.Random(2)
        for k in range(12):
            tt_ = ((t * 1.6 + k / 12) % 1)
            put(w, crumb_spr(k % 3), x + rnd.uniform(-240, 240) * tt_, yb - 260 - 260 * tt_ + 500 * tt_ * tt_, s=0.8, ang=k * 40 + t * 300, shadow=False, anchor='c')
    if t >= td - 0.2:
        gx = lerp(-200, 330, ease_out(p_(t, td - 0.2, 0.45)))
        folk(w, t, gx, 2760, 0.72, 'grandma', 'gum', hop=30 * abs(math.sin(t * 8)))
    c = camlerp(t, [(ty - 0.1, 760, 1980, 1.15), (tb, 780, 1980, 1.18), (ta, 900, 2030, 1.3), (td, 900, 2000, 1.15), (BOUNDS[6], 830, 1990, 1.05)])
    return cam(w, *c, lift=0.1), {}


def S7(t):
    w = bg_town('day').copy()
    tm, tw, tk, tt = wt(7, 'man'), wt(7, 'white'), wt(7, 'walked'), wt(7, 'town')
    q = p_(t, BOUNDS[6], BOUNDS[7] - BOUNDS[6])
    u = ease_io(p_(t, tm - 0.6, tt - tm + 1.0))
    s = lerp(0.36, 0.92, u); yb = lerp(1960, 2740, u)
    w = desat(w, 0.75 * p_(t, tm - 0.2, 1.4))
    for x, k, s_, y_ in ((270, 'mom', 0.6, 2450), (1370, 2, 0.75, 2480)):
        folk(w, t, x, y_, s_, k, 'shock' if t >= tw and k == 'mom' else 'happy')
    step = math.sin(t * 7)
    draw_blank(w, t, 820 + 14 * step, yb, s, 'smug', (20 + 16 * step if t < tt else 14, 32), pen=(-3 * step, 0, 600)[0:1] + (600,), side=1, hop=22 * s * abs(step), ang=1.2 * step)
    c = camlerp(t, [(BOUNDS[6], 820, 1850, 1.7), (tk, 820, 1850, 1.35), (BOUNDS[7], 820, 1950, 1.12)])
    return vig(cam(w, *c), 0.4), {}


def S8(t):
    w = desat(bg_town('dusk'), 0.55).copy()
    tm, tb, tg, te = wt(8, 'Mister'), wt(8, 'Blank'), wt(8, 'biggest'), wt(8, 'eraser')
    a = 32 + 40 * ease_io(p_(t, tg - 0.5, 0.6))
    x, yb, s = 640, 2760, 1.1
    ec = draw_blank(w, t, x, yb, s, 'smug' if t < tg + 0.2 else 'happy', (12, a), pen=(-6 * p_(t, tg - 0.5, 0.6), 700), side=1)
    ex, ey = ec
    sparkles(w, ex, ey, p_(t, te, 1.0), spread=260, seed=5, size=1.4)
    c = camlerp(t, [(BOUNDS[7], 640, 1650, 1.9), (tb + 0.3, 650, 1560, 2.0), (tg - 0.1, 700, 1500, 1.7), (tg + 0.35, 840, 1180, 1.2), (te + 0.5, 850, 1180, 1.25), (BOUNDS[8], 790, 1400, 1.0)])
    return vig(cam(w, *c), 0.4), {}


def boop_scene(t, i, kind, bg, tb, prop=None, sb=0.85):
    """Blank on the right taps somebody on the left."""
    w = desat(bg_town(bg), 0.35).copy()
    bx, byb = 470, 2700
    hit = t >= tb
    sq = math.sin(p_(t, tb, 0.35) * math.pi)
    spr_face = 'blank' if hit else ('happy' if t < tb - 0.45 else 'shock')
    ground_shadow(w, bx, byb, 420 * 0.85, 60)
    put(w, adult(kind, False, spr_face), bx, byb, s=0.85, sx=1 + 0.10 * sq, sy=1 - 0.12 * sq, shadow=False)
    tgt = (bx + 10, byb - (1440 if kind == 'baker' else 1500) * 0.85 * (1 - 0.12 * sq) - 90)
    blank_boop(w, t, tb, 1150, 2730, 0.85, -1, tgt, 'smug' if t < tb + 0.3 else 'happy')
    return w, bx, byb, tgt


def S9(t):
    tb, tf, tr = wt(9, 'Boop'), wt(9, 'forgot'), wt(9, 'bread')
    w, bx, byb, tgt = boop_scene(t, 9, 'baker', 'dusk', tb)
    hx, hy = bx + 200, byb - 560
    if t < tf + 0.1:
        put(w, bread_loaf(), bx + 30, byb - 440, s=0.95, shadow=False)
    else:  # he holds the bread to his ear like a phone
        q = ease_out_back(p_(t, tf + 0.1, 0.35))
        put(w, bread_loaf(), lerp(bx + 30, bx - 195, q), lerp(byb - 540, byb - 900, q), s=0.9, ang=90 * q + 6 * math.sin(t * 9), shadow=False, anchor='c')
        big_word(w, 'hello?', 430, 1290, p_(t, tr - 0.35, 2.4), 150, (255, 255, 255), rot=5)
    boop_fx(w, t, tb, tgt[0], tgt[1], 1.0)
    if t >= tb + 0.5 and t < tr - 0.3:
        dizzy(w, t, tb + 0.5, bx, byb - 1370, 1.0)
    c = camlerp(t, [(BOUNDS[8], 810, 1850, 1.1), (tb - 0.2, 760, 1800, 1.18), (tb + 0.3, 700, 1780, 1.25), (tr, 520, 1800, 1.5), (BOUNDS[9], 520, 1800, 1.55)])
    return cam(w, *c, shake=0.12 if tb <= t < tb + 0.2 else 0, t=t), {}


def S10(t):
    tb, tn, tl, tp = wt(10, 'Boop'), wt(10, 'Now'), wt(10, 'lives'), wt(10, 'pigeons')
    if t < tn - 0.15:
        w, bx, byb, tgt = boop_scene(t, 10, 'mayor', 'dusk', tb)
        boop_fx(w, t, tb, tgt[0], tgt[1], 1.0)
        dizzy(w, t, tb + 0.35, bx, byb - 1440, 0.95) if t >= tb + 0.35 else None
        c = camlerp(t, [(BOUNDS[9], 810, 1800, 1.1), (tb, 740, 1740, 1.2), (tn, 660, 1740, 1.3)])
        return cam(w, *c, shake=0.12 if tb <= t < tb + 0.2 else 0, t=t), {}
    w = bg_town('day', False).copy()
    put(w, house((255, 205, 220), False, 0), 810, 2960, s=3.0)
    top = 1830
    m = adult('mayor', False, 'laugh' if t >= tp - 0.1 else 'blank').crop((0, 0, 700, 1080))
    hd = 14 * math.sin(t * 9) if t >= tp - 0.1 else 0
    put(w, m, 810, top + 50 - abs(hd), s=0.78, ang=hd * 0.35, shadow=False)
    put(w, nest(), 810, top + 200, s=1.0, shadow=False)
    for i, (x, y, fl, s_) in enumerate(((370, 1990, 0, 0.62), (1250, 1990, 1, 0.62), (190, 2200, 0, 0.5), (1440, 2200, 1, 0.5))):
        pg = pigeon()
        q = ease_out_back(p_(t, tn + 0.1 + 0.22 * i, 0.3))
        if q > 0:
            h_ = 14 * abs(math.sin(t * 9 + i))
            put(w, pg if not fl else flipx(pg), x, y - h_, s=s_ * q, shadow=False)
    big_word(w, 'coo?', 1170, 1180, p_(t, tp - 0.1, 1.7), 150, (255, 255, 255), rot=-8)
    c = camlerp(t, [(tn - 0.15, 810, 1600, 1.25), (tp, 810, 1640, 1.35), (BOUNDS[10], 810, 1640, 1.42)])
    return cam(w, *c, lift=0.0), {}


HS = [(330, 2360, 1.15, 0), (1290, 2380, 1.15, 3), (810, 2230, 1.0, 1)]


def S11(t):
    tf, th, tg, tw = wt(11, 'forgot'), wt(11, 'houses'), wt(11, 'got'), wt(11, 'went')
    w = desat(bg_town('day', False), 0.2).copy()
    lg = ease_out_back(p_(t, tg - 0.05, 0.5))
    run = p_(t, tw - 0.05, 0.2)
    for i in (2, 0, 1):
        x, yb, s, c_ = HS[i]
        wk = max(0, t - tw) * (170 if i != 1 else 150)
        draw_house(w, t, x + wk * (1 if i != 1 else -1) * 0.8, yb + 60 * run, s, HOUSE_COLS[c_], c_, legs=max(0, lg), run=0.9 * run, plain=t < th - 0.1, hop=90 * math.sin(p_(t, tg, 0.5) * math.pi))
    out = p_(t, th - 0.1, 0.6)
    for i, (x, k, s, yb) in enumerate(((270, 'mom', 0.62, 2730), (760, 'dad', 0.66, 2800), (1330, 1, 0.85, 2760))):
        xx = x + 60 * math.sin(t * 1.4 + i * 2) + (-1250, -1500, 900)[i] * ease_io(out)
        yy = yb
        if out < 1:
            folk(w, t, xx, yy, s, k, 'blank' if t < th and not isinstance(k, int) else 'shock' if not isinstance(k, int) else 'happy', boxers=(k == 'dad'))
            if t >= tf - 0.2:
                dizzy(w, t + i, tf - 0.2 + i * 0.15, xx, yy - (1330 * s if not isinstance(k, int) else 860 * s), 0.85)
    if t >= tw:
        draw_nico(w, t, 810, 2800, 0.62, 'shock', (120, 120))
    c = camlerp(t, [(BOUNDS[10], 810, 2060, 1.06), (th - 0.2, 810, 2050, 1.1), (th + 0.3, 810, 1880, 1.12), (tw, 810, 1920, 1.05), (BOUNDS[11], 810, 1960, 1.03)])
    return cam(w, *c, shake=0.12 if run else 0, t=t), {}


def S12(t): return side_closeup(t, ls(12), 'worried', 'gray', confetti=False)


def S13(t):
    w = bg_town('day').copy()
    te, tp, ta, td = wt(13, 'everything'), wt(13, 'paper'), wt(13, 'arms'), wt(13, 'dog')
    rnd = random.Random(8)
    cols = [(255, 236, 110), (170, 240, 170), (255, 190, 215), (170, 225, 255)]
    for k in range(16):  # notes popping up everywhere
        q = ease_out_back(p_(t, tp - 0.25 + k * 0.035, 0.25))
        if q > 0:
            x, y = 170 + (k % 4) * 420 + rnd.uniform(-60, 60), 1250 + (k // 4) * 230 + rnd.uniform(-40, 40)
            if abs(x - 620) < 330 and y > 1500:
                x = 170 if x < 620 else 1120
            put(w, note_paper(cols[k % 4]), x, y, s=2.3 * q, ang=rnd.uniform(-14, 14) + 3 * math.sin(t * 3 + k), shadow=False, anchor='c')
    notes = t >= ta - 0.1
    scr = 10 * math.sin(t * 26) if t < tp - 0.2 else 0
    draw_nico(w, t, 600, 2720, 1.0, 'determined' if t < td - 0.2 else 'happy', (12, 60 + scr) if t < ta - 0.15 else ((70, 70) if t < td - 0.2 else (20, 62)), notes=notes)
    if t < ta - 0.2:  # pencil stub + pad
        put(w, note_paper((255, 255, 250)), 600, 2330, s=2.4, shadow=False, anchor='c')
        put(w, pencil(), 730 + scr * 2, 2250 + scr, s=0.17, ang=-36, shadow=False, anchor='c')
    dq = ease_out_back(p_(t, td - 0.45, 0.35))
    if dq > 0:
        put(w, spot_dog('notes' if t >= td - 0.05 else 'spots', howl=False), 1170, 2740, s=0.98 * dq)
    sparkles(w, 1150, 2460, p_(t, td, 0.8), spread=260, seed=6)
    c = camlerp(t, [(BOUNDS[12], 620, 2060, 1.55), (tp - 0.3, 620, 2060, 1.5), (tp, 720, 1900, 1.15), (ta, 620, 2080, 1.5), (td - 0.3, 860, 2090, 1.3), (BOUNDS[13], 880, 2090, 1.32)])
    return cam(w, *c), {}


def S14(t):
    tb, ts, te, ta, td, tp = wt(14, 'Blank'), wt(14, 'smiled'), wt(14, 'erased'), wt(14, 'all'), wt(14, "dog's"), wt(14, 'spots')
    w = desat(bg_town('dusk'), 0.35).copy()
    gone = t >= ta
    sw = p_(t, te - 0.15, ta - te + 0.3)
    draw_nico(w, t, 330, 2740, 0.85, 'determined' if t < te else 'shock', (20, 20) if t < te else (60, 60), notes=t < te + 0.2)
    st = 'notes' if t < ta else ('spots' if t < tp - 0.05 else 'white')
    put(w, spot_dog(st, howl=t >= tp), 780, 2800 - 70 * math.sin(p_(t, tp, 0.4) * math.pi), s=0.82)
    x, yb, s = 1270, 2740, 0.92
    if te - 0.5 <= t < tp + 0.35:
        # sweeping strokes: over Nico, then the dog
        if t < td - 0.1:
            tx, ty = lerp(760, 330, 0.5 + 0.5 * math.cos((t - te) * 9)), 2320 + 90 * math.sin((t - te) * 18)
        else:
            tx, ty = 780 + 130 * math.sin((t - td) * 14), 2560
        a = 92; hx, hy = blank_hand(x, yb, s, -1, a)
        hit = (a, math.degrees(math.atan2(-(tx - hx), -(ty - hy))), math.hypot(tx - hx, ty - hy) / s)
        q = ease_io(p_(t, te - 0.5, 0.35)) * (1 - ease_io(p_(t, tp - 0.08, 0.3)))
        pose = tuple(lerp(u, v, q) for u, v in zip(REST if t < td else (150, -10, 600), hit))
        ex, ey = draw_blank(w, t, x, yb, s, 'smug', (pose[0], 12), pen=(pose[1], pose[2]), side=-1)
        if q > 0.8:
            rnd = random.Random(int(t * 14))
            for k in range(8):
                put(w, crumb_spr(k % 3), ex + rnd.uniform(-190, 190), ey + rnd.uniform(60, 240), s=0.9, ang=rnd.uniform(0, 180), shadow=False, anchor='c')
    else:
        draw_blank(w, t, x, yb, s, 'smug' if t < ts + 0.05 else 'happy', (REST[0] if t < td else 150, 12), pen=REST[1:] if t < td else (-10, 600), side=-1)
    c = camlerp(t, [(BOUNDS[13], 1230, 1650, 1.7), (ts, 1230, 1620, 1.95), (te - 0.2, 900, 1850, 1.12), (ta + 0.2, 800, 1950, 1.1), (td, 800, 1960, 1.1), (tp, 790, 2080, 1.25), (BOUNDS[14], 780, 2220, 1.6)])
    return vig(cam(w, *c), 0.2), {}


def S15(t):
    tn, te, ts, tg, tp = wt(15, 'nobody'), wt(15, 'erase'), wt(15, 'smell'), wt(15, "Grandma's"), wt(15, 'pancakes')
    if t < ts - 0.25:
        w = blur_of('dusk').copy()
        draw_nico(w, t, 810, 2760, 1.15, 'determined' if t < tn else 'happy', (10, 150) if t >= wt(15, 'one') - 0.1 else (10, 10), shadow=False)
        return cam(w, 810, 1960, 1.3 + 0.2 * p_(t, BOUNDS[14], 2.2)), {}
    w = bg_kitchen().copy()
    folk(w, t, 520, 2640, 0.95, 'grandma', 'laugh')
    put(w, table_spr(1500), 900, 2830, s=1.0, sy=0.86)
    q = ease_out_back(p_(t, tg - 0.1, 0.4))
    if q > 0:
        put(w, pancakes(), 1080, 2400, s=1.15 * q, shadow=False)
    if t >= tg + 0.2:
        for k in range(3):
            x = 960 + k * 130
            smell(w, [(x, 1900), (x + 60 * math.sin(t * 2 + k), 1700), (x - 50 + 60 * math.sin(t * 2 + k + 1), 1480), (x + 40, 1240)], t, L=800 * ease_out(p_(t, tg + 0.2 + k * 0.1, 1.0)), width=110, seed=k, alpha=1.0)
    sparkles(w, 1080, 2100, p_(t, tp, 0.9), spread=340, seed=4)
    c = camlerp(t, [(ts - 0.25, 620, 1950, 1.3), (tg, 760, 1980, 1.2), (tp, 850, 2000, 1.22), (BOUNDS[15], 860, 2000, 1.25)])
    return cam(w, *c, lift=0.1), {'warm': 0.6}


CROWD = [(230, 'mom', 0.62, 2560), (1400, 'mayor', 0.62, 2560), (520, 'baker', 0.7, 2730), (1120, 'dad', 0.7, 2730), (820, 1, 0.85, 2800)]


def S16(t):
    tf, ts, te, tp = wt(16, 'floated'), wt(16, 'street'), wt(16, 'everybody'), wt(16, 'stopped')
    w = bg_town('dusk').copy()
    L = 3400 * p_(t, tf - 0.2, te - tf + 0.3)
    for i, (x, k, s, yb) in enumerate(CROWD):
        t0 = te - 0.1 + i * 0.1
        stopd = t >= t0
        xx = x + (0 if stopd else 50 * math.sin(t * 2.2 + i * 1.9) * (1 - p_(t, t0 - 0.4, 0.4)))
        face = ('shock' if t < tp + 0.35 else 'happy') if stopd else 'blank'
        folk(w, t, xx, yb, s, k, face, boxers=(k == 'dad'), hop=50 * math.sin(p_(t, t0, 0.35) * math.pi))
        if not stopd and not isinstance(k, int):
            dizzy(w, t + i, BOUNDS[15], xx, yb - 1370 * s, 0.7)
    smell(w, [(-150, 1250), (250, 1420), (620, 1240), (960, 1440), (1300, 1290), (1750, 1420)], t, L=L * 0.62, width=170, seed=2, alpha=0.8)
    smell(w, [(-150, 1500), (200, 1330), (640, 1500), (1020, 1320), (1380, 1500), (1750, 1320)], t, L=L * 0.6, width=110, seed=5, alpha=0.7)
    c = camlerp(t, [(BOUNDS[15], 560, 1900, 1.3), (te, 820, 1950, 1.05), (BOUNDS[16], 815, 1950, 1.07)])
    return cam(w, *c), {'warm': 0.5}


def S17(t):
    tb, ty, t2, tp, td = wt(17, 'bread'), wt(17, 'yelled'), wt(17, 'I', 1), wt(17, 'pants'), wt(17, 'Dad')
    w = bg_town('dusk').copy()
    if t < t2 - 0.12:
        hearts(w, 810, 1750, p_(t, tb, 1.4), n=5, seed=3, size=1.9)
        folk(w, t, 810, 2720, 1.02, 'baker', 'shock' if t < tb - 0.3 else ('sing' if t < ty and int(t * 8) % 2 else 'laugh'), hop=70 * abs(math.sin(t * 8)) if t >= tb else 0)
        hp = 70 * abs(math.sin(t * 8)) if t >= tb else 0
        q = ease_out_back(p_(t, tb - 0.15, 0.3))
        put(w, bread_loaf(), 810, lerp(2360, 2190, q) - hp, s=1.0 + 0.35 * q, ang=8 * math.sin(t * 6), shadow=False, anchor='c')
        return cam(w, 810, 1840, 1.16 + 0.06 * p_(t, tb, 0.6)), {'warm': 0.4}
    on = t >= tp - 0.02
    hearts(w, 900, 1750, p_(t, tp + 0.1, 1.4), n=5, seed=6, size=1.9)
    folk(w, t, 900, 2720, 1.0, 'dad', 'sing' if on and int(t * 8) % 2 else ('laugh' if on else 'shock'), boxers=not on, hop=80 * abs(math.sin((t - tp) * 8)) if on else 0)
    if not on:
        q = p_(t, t2, tp - t2)
        draw_pants(w, t, lerp(40, 860, q), 2740, 1.0, run=1.0, hop=520 * math.sin(p_(t, tp - 0.4, 0.45) * math.pi * 0.5))
    poof(w, 900, 2450, p_(t, tp - 0.05, 0.55), 0.8, seed=4)
    c = camlerp(t, [(t2 - 0.12, 760, 2000, 1.15), (tp, 880, 1900, 1.2), (BOUNDS[17], 900, 1900, 1.24)])
    return cam(w, *c), {'warm': 0.4}


def S18(t):
    th, ts, td, tw, tc = wt(18, 'houses'), wt(18, 'sat'), wt(18, 'down'), wt(18, 'whole'), wt(18, 'cheered')
    w = bg_town('day', False).copy()
    lg = 1 - ease_io(p_(t, ts, td - ts + 0.1))
    for i in (2, 0, 1):
        x, yb, s, c_ = HS[i]
        sq = math.sin(p_(t, td + 0.1, 0.3) * math.pi)
        draw_house(w, t, x, yb, s, HOUSE_COLS[c_], c_, legs=lg, mood='cheer', run=0)
        if sq > 0:
            for sd in (-1, 1):
                put(w, puff_spr((240, 232, 214)), x + sd * (200 + 120 * sq) * s, yb - 20, s=0.7, alpha=1 - p_(t, td + 0.1, 0.5), shadow=False, anchor='c')
    if t >= tw - 0.25:
        for i, (x, k, s, yb) in enumerate(((260, 'mom', 0.62, 2700), (560, 'baker', 0.62, 2760), (1060, 'dad', 0.62, 2760), (1370, 'grandma', 0.62, 2700))):
            q = ease_out(p_(t, tw - 0.25 + i * 0.05, 0.35))
            folk(w, t, x + (-900 if i < 2 else 900) * (1 - q), yb, s, k, 'laugh', hop=90 * abs(math.sin(t * 7 + i)) if t >= tc - 0.2 else 0)
        q = ease_out(p_(t, tw - 0.2, 0.35))
        if q > 0.02:
            draw_nico(w, t, 810, 2790, 0.75 * q, 'happy', (150, 150), dy=70 * abs(math.sin(t * 7.5)) if t >= tc - 0.2 else 0)
    c = camlerp(t, [(BOUNDS[17], 810, 1850, 1.1), (td, 810, 1900, 1.12), (tw, 810, 1990, 1.06), (BOUNDS[18], 810, 1990, 1.1)])
    return cam(w, *c, shake=0.2 if td <= t < td + 0.3 else 0, t=t), {'confetti': tc - 0.1} if t >= tc - 0.1 else {}


def S19(t): return side_closeup(t, ls(19), 'cheer', 'day')


def S20(t):
    tb, tl, te, to, tp = wt(20, 'Blank'), wt(20, 'lifted'), wt(20, 'eraser'), wt(20, 'one'), wt(20, 'Boop')
    w = desat(bg_town('dusk'), 0.4).copy()
    nx, nyb, ns = 480, 2760, 0.95
    sq = math.sin(p_(t, tp, 0.3) * math.pi)
    face = 'happy' if t < tl + 0.2 else ('shock' if t < tp else 'blank')
    draw_nico(w, t, nx, nyb + 0, ns, face, (10, 10) if t < tl + 0.2 else (60, 60))
    if t < tp:
        draw_mitt(w, t, 170, 2790, 0.5, 'happy' if t < tl + 0.3 else 'shock', hop=40 * abs(math.sin(t * 8)) if t > te else 0)
    x, yb, s = 1190, 2740, 0.92
    tgt = (nx, nyb - 1210 * ns - 60)
    a, pa, rc = boop(t, tp, x, yb, s, -1, tgt, pre=tp - tl)
    draw_blank(w, t, x, yb, s, 'smug', (a, 12), pen=(pa, rc), side=-1)
    boop_fx(w, t, tp, tgt[0], tgt[1] + 60, 1.0)
    c = camlerp(t, [(BOUNDS[19], 1100, 1650, 1.6), (tl + 0.1, 830, 1700, 1.08), (te + 0.2, 820, 1650, 1.04), (to + 0.3, 760, 1720, 1.15), (tp, 640, 1800, 1.35), (BOUNDS[20], 560, 1830, 1.45)])
    fl = p_(t, tp + 0.35, BOUNDS[20] - tp - 0.35) if BOUNDS[20] > tp + 0.4 else 0
    return vig(cam(w, *c, shake=0.1 if tp <= t < tp + 0.2 else 0, t=t), 0.4), {'flash': fl}


def S21(t):
    tr, tu, tm, ta, ts, tw, ty = wt(21, 'red'), wt(21, 'ran'), wt(21, 'me'), wt(21, 'and'), wt(21, 'sorry'), wt(21, 'who'), wt(21, 'you')
    fl = {'flash': 1 - p_(t, BOUNDS[20], 0.5)} if t < BOUNDS[20] + 0.5 else {}
    if t < ts - 0.2:
        w = bg_town('dusk').copy()
        q = ease_out(p_(t, tr - 0.2, tm - tr + 0.25))
        x = lerp(1800, 1120, q)
        draw_nico(w, t, 470, 2740, 1.0, 'blank' if t < tm else 'polite', (8, 8))
        dizzy(w, t, BOUNDS[20], 470, 1440, 0.9) if t < tm else None
        draw_mitt(w, t, x, 2730, 0.85, 'cheer' if t < tm + 0.2 else 'happy', run=1.0 if t < tm + 0.15 else 0, face=-1, hop=90 * abs(math.sin((t - tm) * 7)) if t >= tm + 0.15 else 0, wave=int(3 * math.sin(t * 12)) * 5)
        c = camlerp(t, [(BOUNDS[20], 560, 1980, 1.4), (tr, 700, 2000, 1.25), (tm, 800, 2050, 1.18), (ts, 800, 2050, 1.3)])
        return cam(w, *c), fl
    if t < ty + 0.1:
        w = blur_of('dusk').copy()
        draw_nico(w, t, 810, 2780, 1.2, 'polite', (8, 8), tilt=6 * ease_io(p_(t, tw - 0.2, 0.4)), shadow=False)
        return cam(w, 810, 1860, 1.36 + 0.12 * p_(t, ts, 1.6)), {}
    w = desat(blur_of('dusk'), 0.5).copy()
    d = t - ty - 0.1
    draw_mitt(w, t, 780, 2560, 1.7, 'shock' if d < 0.45 else 'sad', shadow=False)
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.12 else {}
    return vig(cam(w, 810, 1830, 1.15 + 0.25 * p_(d, 0, 1.2), lift=0.0), 0.5), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'forget'), 'tick', 0.3); a(wt(1, 'grows'), 'pop', 0.6); a(wt(1, 'legs'), 'sparkle', 0.4); a(wt(1, 'comes'), 'rolling', 0.35); a(wt(1, 'looking'), 'whoosh', 0.35)
    a(wt(2, 'Nico'), 'pop', 0.35); a(wt(2, 'Mitt'), 'pop', 0.5); a(wt(2, 'Mitt'), 'sparkle', 0.35); a(wt(2, 'bus'), 'rolling', 0.35, -0.6)
    for i in (3, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'followed'), 'rolling', 0.35); a(wt(4, 'school'), 'pop', 0.4); a(wt(4, 'out'), 'tickle', 0.22); a(wt(4, 'disappointed'), 'trombone', 0.32)
    a(wt(5, 'pants'), 'pop', 0.5); a(wt(5, 'pants'), 'stinger', 0.25); a(wt(5, 'They'), 'whoosh', 0.45, -0.3); a(wt(5, 'chased'), 'rolling', 0.4); a(wt(5, 'work'), 'pop', 0.4, -0.5)
    a(wt(6, 'teeth'), 'pop', 0.5, -0.1); a(wt(6, 'They'), 'rolling', 0.35); a(wt(6, 'bakery'), 'sparkle', 0.3)
    a(wt(6, 'ate'), 'munch', 0.6); a(wt(6, 'donuts'), 'munch', 0.5); a(wt(6, 'donuts'), 'trombone', 0.2, 0.5)
    a(ls(7), 'wind', 0.5); a(wt(7, 'white'), 'stinger', 0.35)
    for k in range(4):
        a(wt(7, 'walked'), 'tick', 0.35, k * 0.42)
    a(wt(8, 'Blank'), 'stinger', 0.45); a(wt(8, 'biggest'), 'whoosh', 0.45); a(wt(8, 'eraser'), 'boom', 0.45)
    for i in (9, 10, 20):
        a(wt(i, 'Boop'), 'whoosh', 0.4, -0.2); a(wt(i, 'Boop'), 'poof', 0.6); a(wt(i, 'Boop'), 'pop', 0.6)
    a(wt(9, 'bread'), 'tickle', 0.25, -0.2); a(wt(10, 'lives'), 'pop', 0.35); a(wt(10, 'pigeons'), 'tickle', 0.4); a(wt(10, 'Now'), 'sparkle', 0.3)
    a(wt(11, 'forgot'), 'tick', 0.3); a(wt(11, 'houses'), 'pop', 0.4); a(wt(11, 'got'), 'rumble', 0.55); a(wt(11, 'went'), 'boom', 0.45); a(wt(11, 'went'), 'boom', 0.4, 0.4); a(wt(11, 'went'), 'boom', 0.4, 0.8)
    a(ls(12), 'trombone', 0.2, 0.3)
    a(wt(13, 'everything'), 'tickle', 0.25)
    for k in range(5):
        a(wt(13, 'paper'), 'pop', 0.25, -0.2 + k * 0.1)
    a(wt(13, 'arms'), 'pop', 0.45); a(wt(13, 'dog'), 'pop', 0.5); a(wt(13, 'dog'), 'sparkle', 0.3)
    a(wt(14, 'smiled'), 'stinger', 0.3); a(wt(14, 'erased'), 'whoosh', 0.45); a(wt(14, 'erased'), 'whoosh', 0.45, 0.35); a(wt(14, "dog's"), 'whoosh', 0.35); a(wt(14, 'spots'), 'poof', 0.5); a(wt(14, 'spots'), 'trombone', 0.28, 0.25)
    a(wt(15, 'one'), 'pop', 0.35); a(wt(15, "Grandma's"), 'pop', 0.45); a(wt(15, 'pancakes'), 'sparkle', 0.55)
    a(wt(16, 'floated'), 'wind', 0.4); a(wt(16, 'floated'), 'sparkle', 0.35, 0.3); a(wt(16, 'stopped'), 'pop', 0.45)
    a(wt(17, 'bread'), 'sparkle', 0.5); a(wt(17, 'bread'), 'pop', 0.45); a(wt(17, 'pants'), 'poof', 0.5); a(wt(17, 'pants'), 'sparkle', 0.4); a(wt(17, 'pants'), 'whoosh', 0.4, -0.4)
    a(wt(18, 'sat'), 'whoosh', 0.35); a(wt(18, 'down'), 'boom', 0.55, 0.1); a(wt(18, 'cheered'), 'cheer', 0.55)
    a(wt(20, 'lifted'), 'whoosh', 0.4); a(wt(20, 'eraser'), 'rumble', 0.5); a(wt(20, 'Boop'), 'flash', 0.4, 0.3)
    a(wt(21, 'ran'), 'rolling', 0.3, -0.3); a(wt(21, 'me'), 'pop', 0.4); a(wt(21, 'you'), 'stinger', 0.4, 0.15); a(wt(21, 'you'), 'trombone', 0.2, 0.6)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
