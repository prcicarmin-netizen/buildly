"""Part two: the giant who grew when angry."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *
from chars3 import tower


def sepia(img, q=0.8):
    g = desat(img, q)
    return Image.blend(g, Image.new('RGBA', g.size, (200, 150, 90, 255)), 0.18 * q)


def head_xy(x, yb, s):
    return x, yb - 1970 * s


def S1(t):
    w = bg_town('gray').copy()
    tg = wt(1, 'grew')
    k = shrink_k(t, tg - 0.05, 2.0, 1.0)
    draw_grumble(w, t, 810, 2850, 0.7 * k, 'angry', horn=False, red=0.8)
    draw_lucy(w, t, 330, 2880, 0.4, 'shock')
    draw_puff(w, t, 500, 2880, 0.35, 'scared')
    c = camlerp(t, [(0, 810, 2000, 1.2), (tg, 810, 2000, 1.2), (BOUNDS[1], 810, 1500, 1.0)])
    return vig(cam(w, *c, shake=0.25 if tg <= t < tg + 1.0 else 0, t=t), 0.7), {}


def S2(t):
    w = bg_town('gray').copy()
    ta, ts, tb = wt(2, 'angry'), wt(2, 'shrink'), wt(2, 'but')
    ks = [shrink_k(t, ts + k * 0.08, 0.45, 0.5) for k in range(4)]
    draw_grumble(w, t, 810, 2900, 1.4, 'angry', horn=False, red=0.7)
    draw_town_folk(w, t, 2850, ks=ks, angry=t >= ta, shake=6 if ta <= t < ts else 0)
    for k, (kind, i, x, s) in enumerate(TOWN):
        poof(w, x, 2750, p_(t, ts + k * 0.08, 0.5), size=0.4, seed=k)
    c = camlerp(t, [(BOUNDS[1], 810, 2300, 1.25), (tb, 810, 2300, 1.25), (tb + 0.8, 810, 1100, 1.0), (BOUNDS[2], 810, 1000, 1.0)])
    return vig(cam(w, *c), 0.6), {}


def S3(t):
    w = bg_town('gray').copy()
    tl, tp, th = wt(3, 'Lucy'), wt(3, 'Puff'), wt(3, 'hood')
    wave = 140 + 25 * math.sin(t * 9) if tl <= t < tp else 8
    draw_lucy(w, t, 810, 2800, 1.15, 'happy' if t < tp else 'nervous', (8, wave), hood=True)
    q = p_(t, th - 0.1, 0.4)
    if q > 0:
        peek = 150 * ease_out_back(q) * (0.7 + 0.3 * math.sin(t * 3))
        draw_puff(w, t, 810 + 200, 1900 - 0.8 * peek, 0.55, 'scared', shadow=False)
        put(w, lucy_head('nervous', True), 810, 2800 - 1.15 * 800 + 1.15 * 310, s=1.15, shadow=False)
    c = camlerp(t, [(BOUNDS[2], 810, 2050, 1.35), (th, 860, 1750, 1.8), (BOUNDS[3], 880, 1720, 1.9)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'scared', bg='gray', confetti=False, gray=0.3)


def S5(t):
    w = bg_town('gray').copy()
    tt, tc = wt(5, 'taller'), wt(5, 'tower')
    put(w, tower(), 1250, 2750, s=1.2)
    k = shrink_k(t, tt - 0.1, 1.0, 1.2, k_from=0.75)
    draw_grumble(w, t, 560, 2800, 1.0 * k, 'angry', horn=False, red=0.6)
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.1), (tc, 810, 1600, 1.0), (BOUNDS[5], 810, 1440, 1.0)])
    return vig(cam(w, *c, shake=0.15 if tt <= t < tt + 1.0 else 0, t=t), 0.6), {}


def S6(t):
    w = bg_town('gray').copy()
    ts, tr = wt(6, 'sneezed'), wt(6, 'roof')
    put(w, bakery(False), 1050, 2750, s=1.1)
    rq = p_(t, ts + 0.15, 1.2)
    if rq <= 0:
        put(w, bakery_roof(), 1050, 2750 - 1.1 * 650 + 20, s=1.1, shadow=False)
    else:
        put(w, bakery_roof(), 1050 + 900 * rq, 2750 - 1.1 * 650 + 20 - 1300 * rq, s=1.1 * (1 - 0.4 * rq), ang=-200 * rq, shadow=False)
    # giant legs and coat edge on the left
    draw_grumble(w, t, 120, 2850, 2.2, 'angry', horn=False, red=0.6)
    for k in range(3):
        put(w, puff_spr(), 300 + 600 * rq + k * 120, 1500 + k * 140, s=1.2 * (1 - rq) + 0.3, alpha=max(0, 0.9 * (1 - rq)), shadow=False, anchor='c') if rq > 0 else None
    c = camlerp(t, [(BOUNDS[5], 950, 2100, 1.15), (tr, 1050, 1900, 1.1), (BOUNDS[6], 1100, 1700, 1.05)])
    return cam(w, *c, shake=0.3 if ts <= t < ts + 0.5 else 0, t=t), ({'wind': 1.0} if ts <= t < ts + 1.5 else {})


def S7(t):
    w = bg_town('gray').copy()
    tm, ts, tsp = wt(7, 'music'), wt(7, 'stepped'), wt(7, 'speaker')
    sq = ease_out(p_(t, tsp - 0.05, 0.15))
    if sq < 1:
        put(w, speaker(), 810, 2700, s=1.0, sy=1 - 0.75 * sq)
    else:
        put(w, squashed_speaker(), 810, 2700, s=1.0)
    for k in range(3):
        q = ((t - tm) * 0.6 + k * 0.33) % 1.0 if tm <= t < tsp else 0
        if q > 0:
            put(w, music_note(), 700 + k * 120 + 60 * math.sin(q * 6), 2200 - 500 * q, s=0.8, alpha=math.sin(q * math.pi), shadow=False, anchor='c')
    for k in range(5):
        put(w, kid(k % 4), 200 + k * 140 if k < 2 else 1100 + (k - 2) * 170, 2850, s=0.35)
    fy = lerp(800, 2720, ease_io(p_(t, ts, max(0.4, tsp - ts))))
    put(w, rrect(700, 300, 60, (40, 35, 45), bevel=40, spec=0.7), 810, fy, s=1.0, shadow=False)
    put(w, rrect(260, 1200, 60, (50, 45, 60), bevel=40), 810, fy - 280, s=1.0, shadow=False)
    if tsp <= t:
        sparkles(w, 810, 2600, p_(t, tsp, 0.8), spread=400, seed=7)
    c = camlerp(t, [(BOUNDS[6], 810, 2250, 1.25), (BOUNDS[7], 810, 2250, 1.25)])
    return cam(w, *c, shake=0.4 if tsp <= t < tsp + 0.35 else 0, t=t), {}


def S8(t): return side_closeup(t, ls(8), 'sad', bg='gray', confetti=False, gray=0.4)


def S9(t):
    w = bg_town('gray').copy()
    ts, tt = wt(9, 'saw'), wt(9, 'tear')
    draw_grumble(w, t, 810, 3600, 1.4, 'sad' if t >= tt else 'grump', horn=False)
    c = camlerp(t, [(BOUNDS[8], 810, 1400, 1.4), (tt, 810, 950, 2.0), (BOUNDS[9], 860, 950, 2.2)])
    return vig(cam(w, *c), 0.5), {}


def S10(t):
    w = bg_town('gray').copy()
    tc, te = wt(10, 'climbed'), wt(10, 'ear')
    draw_grumble(w, t, 810, 2880, 1.25, 'sad', horn=False)
    q = ease_io(p_(t, tc, max(0.8, te - tc)))
    ly = lerp(2880, 2880 - 1.25 * 1900, q)
    lx = lerp(950, 1020, q) + 20 * math.sin(t * 12) * (0 < q < 1)
    draw_lucy(w, t, lx, ly, 0.2, 'determined', (150, 150) if 0 < q < 1 else (8, 8), shadow=False)
    c = camlerp(t, [(BOUNDS[9], 810, 2300, 1.4), (te, 900, 600, 1.5), (BOUNDS[10], 900, 550, 1.6)])
    return cam(w, *c), {}


def ear_scene(w, t, face):
    draw_grumble(w, t, 810, 3300, 1.4, face, horn=False)
    hx, hy = head_xy(810, 3300, 1.4)
    draw_lucy(w, t, hx + 330, hy - 0, 0.25, 'happy', shadow=False)
    return hx, hy


def S11(t):
    w = bg_town('gray').copy()
    ta = wt(11, 'asked')
    hx, hy = ear_scene(w, t, 'sad')
    qmark(w, hx + 360, hy - 380, 0.5, p_(t, wt(11, 'why'), 0.3))
    c = camlerp(t, [(BOUNDS[10], 900, 650, 1.8), (BOUNDS[11], 920, 650, 1.9)])
    return vig(cam(w, *c), 0.4), {}


def S12(t):
    w = bg_town('day').copy()
    tl, ts = wt(12, 'little'), wt(12, 'smallest')
    for k, (x, i) in enumerate([(300, 0), (600, 2), (1050, 3), (1330, 0)]):
        put(w, kid(i), x, 2750, s=0.95)
    q = p_(t, ts, 0.4)
    put(w, kid(1), 830, 2780, s=0.3)
    sparkles(w, 830, 2600, q * (q < 1), spread=100, seed=12, size=0.5)
    c = camlerp(t, [(BOUNDS[11], 810, 2050, 1.2), (ts, 810, 2050, 1.2), (ts + 0.5, 830, 2500, 2.0), (BOUNDS[12], 830, 2520, 2.0)])
    return vig(sepia(cam(w, *c)), 0.8), {}


def S13(t):
    w = bg_town('day').copy()
    tst, tn = wt(13, 'stepped'), wt(13, 'Nobody')
    put(w, kid(1), 810, 2800, s=0.3)
    for k, i in enumerate((0, 2, 3)):
        x = lerp(-300 - k * 400, 2000 - k * 400, p_(t, tst - 0.3 + k * 0.1, 2.4))
        hop = abs(math.sin(t * 8 + k)) * 40
        put(w, kid(i), x, 2850 - hop, s=0.95)
    c = camlerp(t, [(BOUNDS[12], 810, 2250, 1.4), (tn, 810, 2400, 1.6), (BOUNDS[13], 810, 2550, 2.2)])
    return vig(sepia(cam(w, *c)), 0.9), {}


def S14(t):
    w = bg_town('gray').copy()
    tm, ts = wt(14, 'made'), wt(14, 'seen')
    draw_town_folk(w, t, 2850, ks=(0.3, 0.3, 0.3, 0.3), xs=[300, 450, 1170, 1320])
    draw_grumble(w, t, 810, 2830, 0.95, 'grin', honk=tm <= t < tm + 0.3)
    hx, hy = horn_pos(810, 2830, 0.95)
    honk_wave(w, hx + 40, hy, p_(t, tm, 0.8), 500)
    img = cam(w, *camlerp(t, [(BOUNDS[13], 810, 1900, 1.1), (ts, 810, 1500, 1.15), (BOUNDS[14], 810, 1450, 1.2)]))
    return vig(desat(img, 0.5 - 0.4 * p_(t, ts, 0.6)), 0.6), {}


def S15(t):
    w = bg_town('day').copy()
    ts, tl = wt(15, 'see'), wt(15, 'looking')
    draw_grumble(w, t, 810, 2900, 1.0, 'shock' if t >= ts else 'sad', horn=False)
    hx, hy = head_xy(810, 2900, 1.0)
    draw_lucy(w, t, hx + 260, hy + 100, 0.22, 'happy', (8, 150), shadow=False)
    for k, x in enumerate((250, 420, 1200, 1380)):
        wave = 150 + 20 * math.sin(t * 9 + k) if t >= tl else 8
        put(w, kid(k), x, 2850, s=0.55)
        if t >= tl:
            sparkles(w, x, 2300, p_(t, tl + k * 0.1, 1.0), spread=80, seed=k, size=0.4)
    c = camlerp(t, [(BOUNDS[14], 810, 1200, 1.4), (tl, 810, 1200, 1.4), (BOUNDS[15], 810, 1900, 1.0)])
    return cam(w, *c), {}


def S16(t):
    w = bg_town('day').copy()
    th, tn = wt(16, 'hug'), wt(16, 'nose')
    draw_grumble(w, t, 810, 3600, 1.4, 'sad' if t < th + 0.6 else 'smile', horn=False)
    hx, hy = head_xy(810, 3600, 1.4)
    q = p_(t, th - 0.4, 0.5)
    draw_puff(w, t, hx, hy + 145 + 400 * (1 - ease_out(q)), 0.25, 'cheer', shadow=False)
    if t >= th:
        hearts(w, hx, hy, p_(t, th, 1.8), seed=16, size=0.6)
    c = camlerp(t, [(BOUNDS[15], 810, 1000, 1.8), (tn, 810, 900, 2.3), (BOUNDS[16], 810, 900, 2.4)])
    return cam(w, *c), {}


def S17(t): return side_closeup(t, ls(17), 'calm')


def S18(t):
    w = bg_town('day').copy()
    ti, to, tc = wt(18, 'in'), wt(18, 'out'), wt(18, 'came')
    k = shrink_k(t, tc - 0.1, 0.35, 1.2, k_from=1.0)
    br = math.sin(clamp01((t - ti) / max(0.8, to - ti + 0.5)) * math.pi)
    spr = grumble('smile', False)
    put(w, spr, 810, 2850, s=1.25 * k, sx=1 + 0.05 * br, sy=1 + 0.03 * br)
    draw_lucy(w, t, 380, 2880, 0.45, 'happy')
    draw_puff(w, t, 1250, 2880, 0.4, 'calm' if t < tc else 'cheer')
    sparkles(w, 810, 2000, p_(t, tc + 0.8, 1.0), spread=300, seed=18)
    c = camlerp(t, [(BOUNDS[17], 810, 1500, 1.0), (tc, 810, 1500, 1.0), (BOUNDS[18], 810, 2250, 1.3)])
    return cam(w, *c), {}


def S19(t):
    w = bg_town('day').copy()
    tch, th, tf = wt(19, 'cheered'), wt(19, 'hat'), wt(19, 'fit')
    draw_town_folk(w, t, 2850, ks=(0.9, 0.9, 0.9, 0.9), xs=[200, 420, 1200, 1420])
    s = 1.25 * 0.35
    put(w, grumble('smile', False), 810, 2850, s=s)
    hx, hy = head_xy(810, 2850, s)
    q = p_(t, th, max(0.4, tf - th))
    put(w, hat(), lerp(1450, hx, ease_io(q)), lerp(1600, hy - 230, ease_io(q)) - 200 * math.sin(q * math.pi), s=0.45, ang=360 * (1 - q) if q < 1 else 0, shadow=False, anchor='c')
    if t >= tf:
        sparkles(w, hx, hy - 250, p_(t, tf, 0.9), spread=150, seed=19)
    c = camlerp(t, [(BOUNDS[18], 810, 2200, 1.2), (th, 810, 2200, 1.2), (tf, 810, 1950, 1.6), (BOUNDS[19], 810, 1950, 1.65)])
    return cam(w, *c), ({'confetti': tch} if t >= tch else {})


def S20(t):
    w = bg_town('dusk').copy()
    tc, tf, tn = wt(20, 'calm'), wt(20, 'Free'), wt(20, 'No')
    s = 0.44
    put(w, grumble('smile', False), 810, 2800, s=s)
    put(w, hat(), 810, 2800 - 1970 * s - 230 + 90, s=0.45, shadow=False, anchor='c')
    for k, x in enumerate((420, 600, 1020, 1200)):
        put(w, kid(k), x, 2850, s=0.45)
    if t >= tf:
        hearts(w, 810, 1900, p_(t, tf, 1.6), seed=20, size=0.8)
    # the horn, crossed out
    if t >= tn:
        q = ease_out_back(p_(t, tn, 0.35))
        put(w, grumble('grin', True).crop((1150, 600, 1500, 1000)), 1250, 1650, s=0.9 * q, shadow=False, anchor='c')
        d = ImageDraw.Draw(w)
        d.line([(1060, 1480), (1440, 1820)], fill=(230, 40, 40, 255), width=int(34 * q))
        d.line([(1060, 1820), (1440, 1480)], fill=(230, 40, 40, 255), width=int(34 * q))
    for k in range(3):
        qq = ((t - tc) * 0.5 + k * 0.33) % 1.0 if t >= tc else 0
        if qq > 0:
            put(w, music_note(), 400 + k * 160, 2100 - 400 * qq, s=0.6, alpha=math.sin(qq * math.pi), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[19], 810, 2200, 1.3), (BOUNDS[20], 900, 2050, 1.35)])
    return cam(w, *c), {}


def S21(t): return side_closeup(t, ls(21), 'cheer', bg='dusk')


def S22(t):
    w = bg_town('dusk').copy()
    to = wt(22, 'overlooked')
    draw_town_folk(w, t, 2800, ks=(0.8, 0.8, 0.8, 0.8), xs=[180, 380, 1250, 1450])
    put(w, grumble('smile', False), 1000, 2850, s=0.42)
    draw_lucy(w, t, 640, 2880, 0.6, 'happy', (8, 150))
    draw_puff(w, t, 810, 2880, 0.35, 'cheer', hop=abs(math.sin(t * 5)) * 50)
    sparkles(w, 810, 2000, p_(t, to, 1.2), spread=500, seed=22, n=9)
    c = camlerp(t, [(BOUNDS[21], 810, 2300, 1.3), (BOUNDS[22], 810, 2250, 1.2)])
    return cam(w, *c), ({'warm': 1.0})


def S23(t):
    w = bg_kitchen().copy()
    tm, tsh, tc = wt(23, 'mad'), wt(23, 'shrank'), wt(23, 'cereal')
    put(w, bowl(), 1050, 1950, s=1.0, shadow=False)
    if t < tc:
        k = shrink_k(t, tsh, 0.2, 0.5)
        bx = lerp(600, 1050, ease_io(p_(t, tsh + 0.2, max(0.4, tc - tsh - 0.2))))
        by = lerp(1850, 1760, ease_io(p_(t, tsh + 0.2, max(0.4, tc - tsh - 0.2))))
        put(w, baby('angry' if t >= tm else 'happy'), bx + angry_shake(t, tm <= t < tsh + 0.2, 8), by - 150 * math.sin(p_(t, tsh + 0.2, 0.6) * math.pi) * (t > tsh), s=1.0 * k, shadow=False)
        poof(w, 600, 1700, p_(t, tsh, 0.5), size=0.5, seed=23)
    else:
        put(w, baby('angry'), 1050, 1840 + 10 * math.sin(t * 6), s=0.2, shadow=False)
        sparkles(w, 1050, 1780, p_(t, tc, 0.8), spread=120, seed=23, size=0.5)
    put(w, bowl_front(), 1050, 1950, s=1.0, shadow=False)
    draw_lucy(w, t, 430, 2900, 1.0, 'shock' if t >= tm else 'happy', (8, 8), hood=False)
    c = camlerp(t, [(BOUNDS[22], 810, 2100, 1.25), (tsh, 810, 2100, 1.25), (tc, 1000, 1850, 2.0), (BOUNDS[23], 1020, 1850, 2.1)])
    fx = {}
    if t >= le(23) + 0.6:
        fx['black'] = 1.0
    return cam(w, *c), fx


def CARD(t): return card_scene(t)


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'grew'), 'rumble', 0.6)); a((wt(1, 'grew'), 'boom', 0.4))
    a((wt(2, 'shrink'), 'poof', 0.5)); a((wt(2, 'but'), 'stinger', 0.45))
    a((wt(3, 'hood'), 'pop', 0.4))
    for i in (4, 8):
        a((ls(i), 'trombone', 0.3))
    for i in (17, 21):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(5, 'taller'), 'rumble', 0.6)); a((wt(5, 'tower'), 'boom', 0.35))
    a((wt(6, 'sneezed'), 'bigsneeze', 0.6)); a((wt(6, 'sneezed') + 0.2, 'wind', 0.5)); a((wt(6, 'roof'), 'whoosh', 0.5))
    a((wt(7, 'music'), 'sparkle', 0.35)); a((wt(7, 'speaker'), 'boom', 0.6)); a((wt(7, 'speaker') + 0.1, 'trombone', 0.4))
    a((wt(9, 'tear'), 'sparkle', 0.4))
    a((wt(10, 'climbed'), 'tick', 0.4)); a((wt(10, 'ear'), 'pop', 0.4))
    a((wt(12, 'smallest'), 'sparkle', 0.3))
    for k in range(3):
        a((wt(13, 'stepped') - 0.2 + k * 0.4, 'boom', 0.25))
    a((wt(14, 'made'), 'trombone', 0.4))
    a((wt(15, 'looking'), 'cheer', 0.3))
    a((wt(16, 'hug'), 'sparkle', 0.5))
    a((wt(18, 'in'), 'wind', 0.35)); a((wt(18, 'came'), 'whoosh', 0.5)); a((wt(18, 'came') + 1.0, 'sparkle', 0.4))
    a((wt(19, 'cheered'), 'cheer', 0.5)); a((wt(19, 'hat'), 'whoosh', 0.4)); a((wt(19, 'fit'), 'pop', 0.55))
    a((wt(20, 'Free'), 'sparkle', 0.4)); a((wt(20, 'No'), 'pop', 0.5))
    a((wt(22, 'overlooked'), 'sparkle', 0.5))
    a((wt(23, 'mad'), 'rumble', 0.35)); a((wt(23, 'shrank'), 'poof', 0.5)); a((wt(23, 'cereal'), 'pop', 0.5)); a((wt(23, 'cereal') + 0.2, 'stinger', 0.5))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
