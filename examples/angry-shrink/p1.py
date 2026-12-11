"""Part one: when you get angry, you shrink."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from lib import *


def S1(t):
    w = bg_town('day').copy()
    ta, ts = wt(1, 'angry'), wt(1, 'shrink')
    face = 'angry' if t >= ta else 'happy'
    k = shrink_k(t, ts, 0.35, 0.7)
    draw_lucy(w, t + angry_shake(t, ta <= t < ts, 0.002), 810 + angry_shake(t, ta <= t < ts + 0.3, 8), 2720, 1.15 * k, face, (8, 8))
    if ta <= t:
        steam(w, 810, 2720 - 1100 * 1.15 * k, p_(t, ta, 2.0), size=k)
    poof(w, 810, 2600, p_(t, ts, 0.6), size=0.6, seed=1)
    c = camlerp(t, [(0, 810, 1850, 1.9), (ts, 810, 1850, 1.9), (ts + 0.6, 810, 2300, 2.0), (BOUNDS[1], 810, 2300, 2.0)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tg, ti, tm, tt = wt(2, 'grumpy'), wt(2, 'inch'), wt(2, 'mad'), wt(2, 'teacup')
    k0 = shrink_k(t, ti, 0.88, 0.4)
    put(w, kid(0), 430 + angry_shake(t, tg <= t < ti + 0.2, 5), 2650, s=0.95 * k0)
    put(w, teacup(), 1150, 2700, s=1.0)
    if t < tt:
        k = shrink_k(t, tm + 0.15, 0.25, 0.5)
        put(w, kid(2), 1150 + angry_shake(t, tm <= t, 8), 2700 - 380 * ease_io(p_(t, tt - 0.4, 0.4)), s=0.95 * k, ang=0)
        poof(w, 1150, 2400, p_(t, tm + 0.15, 0.6), size=0.6, seed=2)
    else:
        put(w, kid(2), 1150, 2600, s=0.22, shadow=False, ang=6 * math.sin(t * 3))
        put(w, teacup_front(), 1150, 2700, s=1.0, shadow=False)
        sparkles(w, 1150, 2420, p_(t, tt, 1.0), spread=200, seed=2)
    c = camlerp(t, [(BOUNDS[1], 700, 2150, 1.3), (tm, 800, 2150, 1.3), (tt, 1100, 2400, 1.9), (BOUNDS[2], 1120, 2420, 2.0)])
    return cam(w, *c), {}


def S3(t):
    w = bg_town('day').copy()
    tl, tp, tc = wt(3, 'Lucy'), wt(3, 'Puff'), wt(3, 'calmest')
    wave = 140 + 25 * math.sin(t * 9) if tl <= t < tp else 8
    draw_lucy(w, t, 580, 2750, 1.0, 'happy', (8, wave))
    q = p_(t, tp - 0.1, 0.4)
    if q > 0:
        draw_puff(w, t, 1130, 2750, 1.1 * ease_out_back(q), 'calm' if t >= tc else 'happy', breathe=math.sin(clamp01((t - tc) / 1.2) * math.pi))
    sparkles(w, 1130, 2450, p_(t, tp, 1.0), spread=220, seed=3)
    c = camlerp(t, [(BOUNDS[2], 760, 2050, 1.35), (tp - 0.2, 760, 2050, 1.35), (tp + 0.3, 860, 2150, 1.45), (BOUNDS[3], 900, 2150, 1.5)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'calm')


def S5(t):
    w = bg_living().copy()
    tl, ts, tc = wt(5, 'lost'), wt(5, 'shrank'), wt(5, 'couch')
    put(w, couch(), 810, 2600, s=1.0)
    put(w, remote(), 1350, 2780, s=1.0, ang=70, shadow=False)
    angry = t >= tl
    k = shrink_k(t, ts, 0.18, 0.5)
    sink = 220 * ease_io(p_(t, tc - 0.1, 0.5))
    if t < tc + 0.3:
        put(w, dad('angry' if angry else 'happy'), 810 + angry_shake(t, angry and t < ts + 0.3, 8), 2330 + sink * 0.5, s=1.0 * k, shadow=False)
    else:
        # only a tiny waving hand and hair between the cushions
        put(w, dad('angry'), 810, 2420 + 30 * math.sin(t * 5), s=0.18, shadow=False)
    paste(w, rrect(520, 200, 60, (225, 115, 135), bevel=50, spec=0.5), 540, 2470)
    paste(w, rrect(520, 200, 60, (225, 115, 135), bevel=50, spec=0.5), 1080, 2470)
    if t >= tl:
        steam(w, 810, 2330 - 1150 * k, p_(t, tl, 2.0), size=max(0.3, k))
    poof(w, 810, 2100, p_(t, ts, 0.6), size=0.6, seed=5)
    qmark(w, 1350, 2500, 0.6, p_(t, tl, 0.3) * (t < ts))
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.25), (ts, 810, 2000, 1.25), (tc + 0.2, 810, 2300, 1.8), (BOUNDS[5], 810, 2320, 1.85)])
    return cam(w, *c), {}


def S6(t):
    w = bg_class().copy()
    ty, tf, tt = wt(6, 'yelled'), wt(6, 'fell'), wt(6, 'tray')
    paste(w, rrect(1000, 60, 20, (170, 110, 70), bevel=16), 1000, 2160)
    for dx in (-420, 420):
        paste(w, rrect(50, 560, 18, (150, 95, 60), bevel=12), 1000 + dx, 2460)
    put(w, printer(), 1050, 2140, s=1.0, shadow=False)
    k = shrink_k(t, tf - 0.25, 0.12, 0.5)
    if t < tt:
        jx = lerp(420, 1110, ease_io(p_(t, tf, 0.6)))
        jy = lerp(2750, 2050, ease_io(p_(t, tf, 0.6)))
        put(w, teacher(False), jx + angry_shake(t, ty <= t < tf, 10), jy, s=0.85 * k, shadow=t < tf, ang=-20 * p_(t, tf, 0.5))
        if ty <= t < tf:
            steam(w, 420, 2750 - 1100 * 0.85, p_(t, ty, 2.0))
            honk_wave(w, 600, 1900, p_(t, ty, 0.8), 400)
    else:
        put(w, teacher(False), 1050 + 40 * math.sin(t * 4), 2120, s=0.1, shadow=False, ang=-70)
        sparkles(w, 1050, 2050, p_(t, tt, 1.0), spread=150, seed=6)
    c = camlerp(t, [(BOUNDS[5], 760, 2050, 1.2), (tf, 760, 2050, 1.2), (tt, 1050, 2050, 1.9), (BOUNDS[6], 1050, 2050, 2.0)])
    return cam(w, *c), {}


def S7(t):
    def extra(w):
        put(w, dad('happy'), 1350, 2350, s=0.6, shadow=False)
    return side_closeup(t, ls(7), 'calm', extra=extra)


def S8(t):
    w = bg_town('day').copy()
    tst, tto, tp, ta = wt(8, 'stubbed'), wt(8, 'toe'), wt(8, 'pigeon'), wt(8, 'adopt')
    put(w, rock(), 980, 2780, s=0.6)
    angry = t >= tto
    hop = abs(math.sin((t - tst) * 9)) * 60 if tst <= t < tto + 0.3 else 0
    k = shrink_k(t, tto + 0.2, 0.17, 0.5)
    draw_lucy(w, t, 810, 2780 - hop, 1.0 * k, 'angry' if angry else ('shock' if t >= tst else 'happy'), (8, 8))
    poof(w, 810, 2550, p_(t, tto + 0.2, 0.6), size=0.6, seed=8)
    if t >= tp - 0.3:
        q = ease_out(p_(t, tp - 0.3, 0.6))
        px, py = lerp(1700, 1050, q), lerp(1700, 2790, q)
        put(w, pigeon(0 if q >= 1 else 40 * math.sin(t * 30)), px, py, s=0.75, shadow=q >= 1)
    if t >= ta:
        hearts(w, 900, 2500, p_(t, ta, 1.5), seed=8, size=0.6)
    c = camlerp(t, [(BOUNDS[7], 810, 2100, 1.3), (tto, 810, 2100, 1.3), (tp, 900, 2450, 2.1), (BOUNDS[8], 920, 2450, 2.2)])
    return cam(w, *c), {}


def S9(t):
    w = bg_town('day').copy()
    td, tp = wt(9, 'deep'), wt(9, 'pop')
    calm = t >= td - 0.1
    br = math.sin(clamp01((t - td) / 1.0) * math.pi)
    k = shrink_k(t, tp - 0.05, 1.0, 0.5, k_from=0.17)
    draw_lucy(w, t, 810, 2780, 1.0 * k, 'calm' if calm and t < tp + 0.3 else 'happy', (8, 8) if t < tp else (150, 150), breathe=br)
    poof(w, 810, 2650, p_(t, tp, 0.6), size=0.8, seed=9)
    sparkles(w, 810, 2000, p_(t, tp, 1.2), spread=320, seed=9)
    c = camlerp(t, [(BOUNDS[8], 810, 2560, 2.7), (tp, 810, 2560, 2.7), (tp + 0.5, 810, 2050, 1.3), (BOUNDS[9], 810, 2050, 1.3)])
    return cam(w, *c), {}


def S10(t):
    tg = wt(10, 'giant')
    q = ease_io(p_(t, tg - 0.2, 1.0))
    w = blend_bg('day', 'gray', q)
    sx = lerp(2600, 810, ease_io(p_(t, tg - 0.2, 1.4)))
    sh = soft_shadow(1600, 500, alpha=0.65, blur=80)
    w.alpha_composite(sh, (int(sx - sh.size[0] / 2), int(2650 - sh.size[1] / 2)))
    sc = t > tg + 0.3
    draw_lucy(w, t, 650, 2750, 0.9, 'shock' if sc else 'happy')
    draw_puff(w, t, 1050, 2750, 0.9, 'scared' if sc else 'happy')
    c = camlerp(t, [(BOUNDS[9], 810, 2050, 1.25), (BOUNDS[10], 810, 2000, 1.35)])
    return vig(cam(w, *c, shake=0.2 if t > wt(10, 'stomped') else 0, t=t), q * 0.8), {}


def S11(t):
    w = bg_town('gray').copy()
    tm, tt = wt(11, 'Mister'), wt(11, 'tallest')
    q = p_(t, BOUNDS[10], max(0.6, tm - BOUNDS[10] + 0.4))
    x = lerp(1900, 900, ease_io(q))
    st = abs(math.sin(q * 4 * math.pi))
    draw_grumble(w, t, x, 2800, 1.0, 'grump', horn=True, sq=(1 + 0.02 * st, 1 - 0.02 * st))
    draw_lucy(w, t, 380, 2850, 0.45, 'shock')
    draw_puff(w, t, 560, 2850, 0.4, 'scared')
    c = camlerp(t, [(BOUNDS[10], 810, 2200, 1.2), (tt - 0.2, 810, 2200, 1.2), (tt + 0.8, 880, 1050, 1.35), (BOUNDS[11], 880, 1000, 1.35)])
    return vig(cam(w, *c), 0.8), {}


def S12(t):
    w = bg_town('gray').copy()
    th = wt(12, 'honked')
    tk = [wt(12, 'Honk', 0), wt(12, 'Honk', 1), wt(12, 'Honk', 2)]
    hits = [th] + tk
    honk = any(a <= t < a + 0.25 for a in hits)
    draw_town_folk(w, t, 2750, ks=(0.8, 0.8, 0.8, 0.8), xs=[150, 400, 1250, 1500])
    draw_grumble(w, t, 810, 2850, 0.9, 'grin', honk=honk)
    hx, hy = horn_pos(810, 2850, 0.9)
    for a in hits:
        honk_wave(w, hx + 60, hy, p_(t, a, 0.7), 600)
    c = camlerp(t, [(BOUNDS[11], 900, 1900, 1.1), (BOUNDS[12], 950, 1850, 1.15)])
    return vig(cam(w, *c, shake=0.2 if honk else 0, t=t), 0.6), {}


def S13(t):
    w = bg_town('gray').copy()
    ta = wt(13, 'angry')
    t1, t2 = wt(13, 'shrank', 0), wt(13, 'shrank', 1)
    k = shrink_k(t, t1, 0.6, 0.4) * shrink_k(t, t2, 0.5, 0.4)
    draw_town_folk(w, t, 2700, ks=(k, k, k, k), shake=8 if t >= ta else 0, angry=t >= ta)
    for x in (260, 520, 1110, 1370):
        poof(w, x, 2600, p_(t, t1, 0.5), size=0.4, seed=x)
        poof(w, x, 2650, p_(t, t2, 0.5), size=0.3, seed=x + 1)
        if t >= ta:
            steam(w, x, 2700 - 850 * 0.7 * k, p_(t, ta, 2.5), size=0.6 * k)
    c = camlerp(t, [(BOUNDS[12], 810, 2200, 1.2), (BOUNDS[13], 810, 2400, 1.45)])
    return vig(cam(w, *c), 0.6), {}


def S14(t):
    w = bg_town('gray').copy()
    tb, tl = wt(14, 'biggest'), wt(14, 'loved')
    draw_town_folk(w, t, 2800, ks=(0.3, 0.3, 0.3, 0.3), xs=[400, 560, 1060, 1220])
    sq = 1 + 0.05 * math.sin(clamp01((t - tb) / 0.5) * math.pi)
    draw_grumble(w, t, 810, 2780, 1.0, 'grin', sq=(sq, sq))
    sparkles(w, 810, 900, p_(t, tl, 1.2), spread=400, seed=14)
    c = camlerp(t, [(BOUNDS[13], 810, 2400, 1.3), (tb, 810, 2300, 1.3), (BOUNDS[14], 810, 1500, 1.05)])
    return vig(cam(w, *c), 0.5), {}


def S15(t): return side_closeup(t, ls(15), 'scared', bg='gray', confetti=False, gray=0.4)


def S16(t):
    w = bg_town('gray').copy()
    th, tp2, ts, tpea = wt(16, 'honked'), wt(16, 'Puff', 1), wt(16, 'shrank'), wt(16, 'pea')
    honk = th <= t < th + 0.35
    draw_grumble(w, t, 360, 2850, 0.75, 'grin', honk=honk)
    hx, hy = horn_pos(360, 2850, 0.75)
    honk_wave(w, hx + 40, hy, p_(t, th, 0.8), 700)
    k = shrink_k(t, ts, 0.1, 0.6)
    mood = 'angry' if t >= tp2 - 0.1 else ('scared' if t >= th else 'happy')
    draw_puff(w, t, 1180 + angry_shake(t, tp2 - 0.1 <= t < ts + 0.2, 8), 2850, 0.9 * k, mood)
    poof(w, 1180, 2750, p_(t, ts, 0.5), size=0.5, seed=16)
    if t >= tpea:
        sparkles(w, 1180, 2800, p_(t, tpea, 0.9), spread=90, seed=16, size=0.5)
    c = camlerp(t, [(BOUNDS[15], 810, 2050, 1.15), (ts, 950, 2350, 1.45), (tpea, 1180, 2750, 2.6), (BOUNDS[16], 1180, 2760, 2.7)])
    return vig(cam(w, *c), 0.6), {}


def S17(t):
    w = bg_town('gray').copy()
    ta, ts = wt(17, 'angry'), wt(17, 'shrink')
    k = shrink_k(t, ts - 0.1, 0.65, 0.9)
    draw_lucy(w, t, 810 + angry_shake(t, t >= ta, 7), 2800, 1.25 * k, 'angry' if t >= ta else 'sad', (8, 8))
    if t >= ta:
        steam(w, 810, 2800 - 1100 * 1.25 * k, p_(t, ta, 2.0), size=k)
    poof(w, 810, 2700, p_(t, ts, 0.6), size=0.6, seed=17)
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.4), (ta, 810, 1850, 1.7), (BOUNDS[17], 810, 2250, 1.7)])
    img = cam(w, *c)
    if t >= ta:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 60, 40, 255)), 0.12 * p_(t, ta, 0.4))
    return vig(img, 0.9), {}


def S18(t):
    w = bg_town('gray').copy()
    tc, ti, to = wt(18, 'closed'), wt(18, 'in'), wt(18, 'out')
    calm = t >= tc
    br = 0.0
    if t >= ti:
        br = math.sin(clamp01((t - ti) / max(0.6, to - ti + 0.6)) * math.pi)
    draw_lucy(w, t, 810, 2800, 1.25 * 0.65, 'calm' if calm else 'angry', (8, 8), breathe=br * 1.5)
    if t >= to:
        puff_q = p_(t, to, 1.0)
        put(w, puff_spr(), 870 + 300 * puff_q, 2800 - 760 * 0.81, s=0.5 * (1 - puff_q) + 0.2, alpha=1 - puff_q, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[17], 810, 2250, 1.7), (BOUNDS[18], 810, 2200, 1.9)])
    return vig(cam(w, *c), 0.7 * (1 - p_(t, to, 1.0))), {}


def S19(t):
    tg, tp, th = wt(19, 'grew'), wt(19, 'picked'), wt(19, 'hug')
    w = blend_bg('gray', 'day', 0.3 * p_(t, th, 1.0))
    k = shrink_k(t, tg - 0.05, 1.0, 0.5, k_from=0.65)
    hugging = t >= th
    draw_lucy(w, t, 810, 2800, 1.1 * k, 'happy' if t >= tg else 'calm', (8, 8) if t < tp else (120, 120), hug=hugging)
    poof(w, 810, 2700, p_(t, tg, 0.6), size=0.7, seed=19)
    if tp <= t:
        pk = 0.09 if t < th else shrink_k(t, th + 0.2, 0.45, 0.6, k_from=0.09)
        put(w, puff('sad' if t < th else 'cheer'), 810, 2800 - 1.1 * 520, s=pk, shadow=False)
        if hugging:
            hearts(w, 810, 2800 - 1.1 * 900, p_(t, th, 1.6), seed=19)
    c = camlerp(t, [(BOUNDS[18], 810, 2200, 1.7), (tg + 0.4, 810, 2000, 1.4), (tp, 810, 2050, 1.5), (BOUNDS[19], 810, 2150, 1.9)])
    return cam(w, *c), {}


def S20(t): return side_closeup(t, ls(20), 'cheer', bg='gray')


def S21(t):
    tb, tp = wt(21, 'breathed'), wt(21, 'popped')
    w = blend_bg('gray', 'day', p_(t, tp, 0.8))
    ks = [shrink_k(t, tp + k * 0.1, 1.0, 0.5, k_from=0.3) for k in range(4)]
    draw_town_folk(w, t, 2650, ks=ks)
    for k, (kind, i, x, s) in enumerate(TOWN):
        poof(w, x, 2550, p_(t, tp + k * 0.1, 0.6), size=0.6, seed=k + 21)
    draw_lucy(w, t, 810, 2850, 0.75, 'calm' if t < tp else 'happy', (8, 8) if t < tp else (150, 150), breathe=math.sin(clamp01((t - tb) / 1.0) * math.pi))
    draw_puff(w, t, 1000, 2850, 0.45, 'calm' if t < tp else 'cheer')
    c = camlerp(t, [(BOUNDS[20], 810, 2350, 1.4), (tp, 810, 2350, 1.4), (BOUNDS[21], 810, 2100, 1.15)])
    return cam(w, *c), ({'confetti': tp} if t >= tp else {})


def S22(t):
    w = bg_town('day').copy()
    tl, tr = wt(22, 'looked'), wt(22, 'red')
    red = 0.8 * p_(t, tr - 0.2, 0.8)
    draw_grumble(w, t, 810, 3300, 1.2, 'angry' if t >= tr else 'grump', horn=False, red=red)
    c = camlerp(t, [(BOUNDS[21], 810, 1500, 1.15), (tl, 810, 1300, 1.35), (BOUNDS[22], 810, 1150, 1.9)])
    return vig(cam(w, *c), 0.5 + 0.4 * p_(t, tr, 0.6)), {}


def S23(t):
    w = bg_town('gray').copy()
    ta, tg = wt(23, 'angry'), wt(23, 'grew')
    k = shrink_k(t, tg - 0.05, 2.3, 1.2)
    draw_grumble(w, t, 810, 2850, 0.7 * k, 'angry', horn=False, red=0.8)
    draw_lucy(w, t, 330, 2880, 0.4, 'shock')
    draw_puff(w, t, 500, 2880, 0.35, 'scared')
    c = camlerp(t, [(BOUNDS[22], 810, 2050, 1.2), (tg, 810, 2050, 1.2), (tg + 1.0, 810, 1600, 1.0), (BOUNDS[23], 810, 1500, 1.0)])
    fx = {}
    if t >= le(23) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c, shake=0.3 if tg <= t < tg + 1.2 else 0, t=t), 0.8), fx


def CARD(t): return card_scene(t)


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'angry'), 'rumble', 0.3)); a((wt(1, 'shrink'), 'poof', 0.5)); a((wt(1, 'shrink') + 0.1, 'whoosh', 0.4))
    a((wt(2, 'inch'), 'pop', 0.4)); a((wt(2, 'mad') + 0.15, 'poof', 0.5)); a((wt(2, 'teacup'), 'pop', 0.5)); a((wt(2, 'teacup'), 'sparkle', 0.4))
    a((wt(3, 'Puff'), 'sparkle', 0.5))
    for i in (4, 7, 20):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(5, 'lost'), 'stinger', 0.3)); a((wt(5, 'shrank'), 'poof', 0.5)); a((wt(5, 'couch'), 'whoosh', 0.4))
    a((wt(6, 'yelled'), 'rumble', 0.4)); a((wt(6, 'fell'), 'whoosh', 0.5)); a((wt(6, 'tray'), 'pop', 0.5))
    a((wt(8, 'stubbed'), 'boom', 0.3)); a((wt(8, 'toe') + 0.2, 'poof', 0.5)); a((wt(8, 'pigeon'), 'whoosh', 0.45)); a((wt(8, 'adopt'), 'sparkle', 0.5))
    a((wt(9, 'deep'), 'wind', 0.3)); a((wt(9, 'pop'), 'pop', 0.7)); a((wt(9, 'pop'), 'sparkle', 0.4))
    a((wt(10, 'giant'), 'rumble', 0.6)); a((wt(10, 'stomped'), 'boom', 0.5))
    for k in range(3):
        a((wt(11, 'Mister') - 0.6 + k * 0.45, 'boom', 0.35))
    a((wt(11, 'tallest'), 'stinger', 0.55))
    a((wt(12, 'honked'), 'trombone', 0.45))
    for k in range(3):
        a((wt(12, 'Honk', k), 'trombone', 0.5))
    a((wt(13, 'shrank', 0), 'poof', 0.5)); a((wt(13, 'shrank', 1), 'poof', 0.5))
    a((wt(14, 'loved'), 'sparkle', 0.4))
    a((wt(16, 'honked'), 'trombone', 0.55)); a((wt(16, 'shrank'), 'poof', 0.5)); a((wt(16, 'pea'), 'pop', 0.5))
    a((wt(17, 'angry'), 'rumble', 0.4)); a((wt(17, 'shrink'), 'whoosh', 0.4))
    a((wt(18, 'in'), 'wind', 0.35)); a((wt(18, 'out'), 'wind', 0.3))
    a((wt(19, 'grew'), 'pop', 0.6)); a((wt(19, 'hug'), 'sparkle', 0.5))
    a((wt(21, 'popped'), 'pop', 0.6)); a((wt(21, 'popped') + 0.15, 'pop', 0.5)); a((wt(21, 'popped') + 0.1, 'cheer', 0.45))
    a((wt(22, 'red'), 'stinger', 0.5))
    a((wt(23, 'grew'), 'rumble', 0.7)); a((wt(23, 'grew'), 'boom', 0.5))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
