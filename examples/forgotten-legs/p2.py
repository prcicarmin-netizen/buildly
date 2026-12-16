"""Part two: the mitten who never stopped looking."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *


def S1(t):
    tb, tm, tf, tr = wt(1, 'Blank'), wt(1, 'me'), wt(1, 'forget'), wt(1, 'best')
    if t < tr - 0.1:
        w = bg_town('dusk').copy()
        nx, nyb, ns = 480, 2760, 0.95
        draw_nico(w, t, nx, nyb, ns, 'shock' if t < tf else 'blank', (60, 60))
        x, yb, s = 1190, 2740, 0.92
        tgt = (nx, nyb - 1210 * ns - 60)
        a, pa, rc = boop(t, tf, x, yb, s, -1, tgt, pre=0.8)
        draw_blank(w, t, x, yb, s, 'smug', (a, 12), pen=(pa, rc), side=-1)
        boop_fx(w, t, tf, tgt[0], tgt[1] + 60, 1.0)
        c = camlerp(t, [(0, 1000, 1700, 1.3), (tb + 0.2, 830, 1750, 1.05), (tf, 640, 1800, 1.35), (tr, 620, 1830, 1.4)])
        return sepia(cam(w, *c, shake=0.1 if tf <= t < tf + 0.2 else 0, t=t)), {}
    w = blur_of('dusk').copy()
    draw_mitt(w, t, 790, 2560, 1.7, 'sad', shadow=False)
    fl = {'flash': 0.7 * (1 - p_(t, tr - 0.1, 0.3))} if t < tr + 0.2 else {}
    return sepia(cam(w, 810, 1830, 1.15 + 0.15 * p_(t, tr, 1.2), lift=0.0)), fl


def S2(t):
    tt, tf, tn, tl = wt(2, 'town'), wt(2, 'forgotten'), wt(2, 'never'), wt(2, 'looking')
    w = bg_snow().copy()
    for i, (spr, s, y, off, shoe) in enumerate([(umbrella((255, 150, 60), 'cheer'), 0.62, 2300, 0, (90, 190, 250)), (teddy('cheer'), 0.6, 2330, -480, (255, 90, 90)), (donut(), 0.85, 2290, -900, (140, 220, 120)), (book_face(), 1.0, 2320, -1260, (255, 200, 60))]):
        x = 560 + off + 420 * max(0, t - tf + 0.6)
        if t >= tf - 0.7:
            thing(w, t, spr, x, y, s, run=1, shoe=shoe, seed=i * 1.7, ln=110, sink=90 if i == 0 else 18)
    q = p_(t, tn - 0.2, BOUNDS[2] - tn + 0.2)
    if t >= tf - 0.7:
        draw_mitt(w, t, lerp(560, 820, p_(t, tf - 0.7, 2.6)), 2700, 1.0, 'happy', run=1.0)
    else:
        draw_mitt(w, t, 560, 2700, 1.0, 'worried' if t < tt else 'happy', ang=8 * math.sin(t * 3))
    c = camlerp(t, [(BOUNDS[1], 560, 2250, 1.6), (tf - 0.6, 600, 2230, 1.5), (tf + 0.3, 760, 2080, 1.12), (tn, 780, 2080, 1.12), (BOUNDS[2], 820, 2180, 1.45)])
    return cam(w, *c), {'snow': 0.8}


def S3(t):
    img, fx = side_closeup(t, ls(3), 'cheer', 'snow')
    fx['snow'] = 0.8
    return img, fx


def S4(t):
    ts, t2, td, te, tr = wt(4, 'school'), wt(4, 'To', 1), wt(4, 'dentist'), wt(4, 'even'), wt(4, 'tree')
    if t < t2 - 0.12:
        w = bg_class().copy()
        folk(w, t, 1300, 2230, 0.62, 'teacher', 'happy')
        draw_nico(w, t, 560, 2600, 0.95, 'polite' if t < ts + 0.1 else 'nervous', (8, 8), shadow=False)
        put(w, desk(), 560, 2790, s=0.95)
        q = ease_out_back(p_(t, ts - 0.5, 0.35))
        hop = 260 * (1 - q)
        draw_mitt(w, t, 1150, 2790 - 30, 0.82 * max(0.05, q), 'cheer', hop=50 * abs(math.sin(t * 8)), wave=int(3 * math.sin(t * 12)) * 5)
        return cam(w, 830, 2020, 1.14 + 0.05 * p_(t, BOUNDS[3], 1.5), lift=0.1), {}
    if t < te - 0.12:
        w = bg_kitchen().copy()
        put(w, tooth_sign(), 1280, 1500, s=0.9, shadow=False)
        put(w, dentist_chair(), 720, 2760, s=1.25)
        # Nico lying back, mouth wide open
        spr = nico('shock', (20, 20)).rotate(36, expand=True, resample=Image.BICUBIC)
        safe_paste(w, spr.resize((int(spr.size[0] * 0.82), int(spr.size[1] * 0.82)), Image.BILINEAR), 620, 2110)
        q = ease_out_back(p_(t, td - 0.2, 0.35))
        my = 2740
        draw_mitt(w, t, 1330, my, 0.95 * max(0.05, q), 'happy', hop=20 * abs(math.sin(t * 6)), wave=int(3 * math.sin(t * 9)) * 5)
        if q > 0.5:  # dentist lamp on his head
            hy = my - 690 * 0.95 - 20 * abs(math.sin(t * 6))
            put(w, rrect(250, 40, 18, (70, 80, 110), bevel=10), 1320, hy + 70, s=1.0 * q, shadow=False, anchor='c')
            put(w, ellipse(110, 110, (235, 240, 250), bevel=20, spec=1.0), 1320, hy + 50, s=q, shadow=False, anchor='c')
            put(w, ellipse(70, 70, (255, 246, 170), bevel=10, amb=1.0), 1320, hy + 50, s=q, shadow=False, anchor='c')
        return cam(w, 860, 1980, 1.08 + 0.06 * p_(t, t2, 1.5), lift=0.1), {}
    w = bg_snow().copy()
    put(w, tree(0), 810, 2900, s=5.2)
    for x, y, rx in ((560, 1250, 330), (900, 980, 420), (1120, 1380, 300)):
        put(w, ellipse(rx, 90, (248, 251, 255), bevel=24, spec=0.1, amb=0.7), x, y, shadow=False, anchor='c')
    up = p_(t, te - 0.1, 0.5)
    put(w, rrect(1150, 80, 36, (130, 85, 50), angle=-3, bevel=22), 830, 2180, shadow=False, anchor='c')
    draw_nico(w, t, 610, 2160, 0.82, 'nervous' if t < tr else 'shock', (70, 70), ang=3 * math.sin(t * 9), shadow=False)
    q = ease_out_back(p_(t, tr - 0.2, 0.35))
    if q > 0.02:
        draw_mitt(w, t, 1130, 2150, 0.85 * q, 'cheer', hop=50 * abs(math.sin(t * 8)), shadow=False, wave=int(3 * math.sin(t * 12)) * 5)
    c = camlerp(t, [(te - 0.12, 700, 1750, 1.35), (tr, 830, 1730, 1.15), (BOUNDS[4], 840, 1730, 1.2)])
    return cam(w, *c), {'snow': 0.8}


def S5(t):
    tp, ts, tf, tk = wt(5, 'please'), wt(5, 'stop'), wt(5, 'following'), wt(5, 'sock')
    w = bg_snow().copy()
    draw_nico(w, t, 440, 2720, 1.0, 'polite', (8, 70 if t >= ts - 0.1 and t < tk - 0.2 else 12))
    mood = 'cheer' if t < tp else ('happy' if t < tk else ('shock' if t < tk + 0.45 else 'sad'))
    draw_mitt(w, t, 1130, 2720, 0.85, mood, hop=60 * abs(math.sin(t * 8)) if t < tp else 60 * math.sin(p_(t, tk, 0.3) * math.pi))
    think(w, 860, 1180, 0.72, p_(t, tk - 0.35, 0.3), sock(), 1.1, tail=-1)
    c = camlerp(t, [(BOUNDS[4], 800, 2050, 1.15), (tp, 720, 2040, 1.25), (tf, 720, 2040, 1.27), (tk - 0.2, 800, 1800, 1.08), (tk + 0.2, 800, 1800, 1.08), (BOUNDS[5], 1060, 2150, 1.5)])
    return cam(w, *c), {'snow': 0.8}


def S6(t):
    tm, ts, tn, ta = wt(6, 'Mitt'), wt(6, 'sat'), wt(6, 'snow'), wt(6, 'alone')
    w = bg_snow().copy()
    far = p_(t, BOUNDS[5], 2.6)
    if far < 1:  # Nico walks away up the road
        draw_nico(w, t, 830, lerp(2350, 1960, far), lerp(0.55, 0.24, far), 'back', (8, 8), dy=0, run=0.3)
    sit = t >= ts
    draw_mitt(w, t, 700, 2640, 1.0, 'sad', sit=sit, hop=0 if sit else 0)
    if sit:
        for sd in (-1, 1):
            q = p_(t, ts, 0.5)
            put(w, puff_spr((250, 252, 255)), 700 + sd * (180 + 90 * q), 2640 - 30 * math.sin(q * 3), s=0.6, alpha=(1 - q) * 0.9, shadow=False, anchor='c')
        if t > tn:
            put(w, ellipse(170, 60, (250, 252, 255), bevel=18, spec=0.1, amb=0.72), 694, 2640 - 34 - 515, s=min(1, 0.3 + 0.5 * (t - tn)), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[5], 700, 2280, 1.75), (tn, 710, 2270, 1.6), (BOUNDS[6], 780, 2080, 1.12)])
    return vig(desat(cam(w, *c), 0.18), 0.35), {'snow': 1.5}


def S7(t):
    th, tc, td, tk, ty = wt(7, 'hand'), wt(7, 'cold'), wt(7, 'know'), wt(7, 'know'), wt(7, 'why')
    w = blur_of('snow').copy()
    up = ease_io(p_(t, th - 0.4, 0.5))
    draw_nico(w, t, 760, 2760, 1.15, 'soft' if t < tc else 'sad', (8, lerp(8, 148, up)), ang=1.2 * math.sin(t * 34) if tc <= t < tc + 0.9 else 0, shadow=False)
    r = math.radians(148); hx, hy = 760 + (158 + math.sin(r) * 215) * 1.15, 2760 - (780 - 330 - 40) * 1.15 + math.cos(r) * 215 * 1.15 - 60
    if up >= 1:
        for k in range(3):  # frosty puffs
            pp = ((t * 0.9 + k / 3) % 1)
            put(w, puff_spr((235, 245, 255)), hx + 60 * math.sin(k * 2 + t), hy - 70 - 190 * pp, s=0.25 + 0.4 * pp, alpha=0.75 * (1 - pp), shadow=False, anchor='c')
        for k in range(3):
            d = ImageDraw.Draw(w)
            for sd in (-1, 1):
                a0 = math.radians(-30 + k * 30)
                x1, y1 = hx + sd * math.cos(a0) * 90, hy + math.sin(a0) * 90
                j = 6 * math.sin(t * 30 + k)
                d.line([(x1 + j, y1), (x1 + sd * math.cos(a0) * 46 + j, y1 + math.sin(a0) * 46)], fill=(120, 190, 255, 255), width=13)
    qmark(w, 400, 1330, 0.55, p_(t, ty - 0.1, 0.35))
    c = camlerp(t, [(BOUNDS[6], 780, 2000, 1.25), (th, 860, 2000, 1.4), (tc + 0.4, 860, 2000, 1.45), (ty, 780, 1900, 1.18), (BOUNDS[7], 780, 1900, 1.2)])
    return cam(w, *c), {'snow': 1.2}


def S8(t):
    tp, tu, tf, tq = wt(8, 'picked'), wt(8, 'up'), wt(8, 'fit'), wt(8, 'perfectly')
    w = bg_snow().copy()
    x, yb, s = 600, 2720, 1.0
    on = t >= tf
    up = ease_io(p_(t, tp - 0.1, 0.6))
    if not on:
        draw_nico(w, t, x, yb, s, 'soft', (8, lerp(20, 112, up)))
        mx, my = lerp(1130, 1010, up), lerp(2700, 2420, up)
        slide = ease_io(p_(t, tf - 0.35, 0.35))
        draw_mitt(w, t, lerp(mx, 960, slide), lerp(my, 2280, slide), 0.72 * (1 - 0.45 * slide), 'sad' if t < tp else ('shock' if t < tu + 0.25 else 'happy'), sit=t < tp, shadow=t < tp, legs=1.0 if slide < 0.1 else max(0.15, 1 - slide))
    else:
        draw_nico(w, t, x, yb, s, 'shock' if t < tq + 0.25 else 'happy', (8, 112), worn=False)
        worn_mitt(w, t, x, yb, s, 112, 'cheer' if t >= tq else 'happy', size=0.52 + 0.14 * math.sin(p_(t, tf, 0.35) * math.pi))
        sparkles(w, 960, 2160, p_(t, tf, 1.2), spread=300, seed=7, n=9, size=1.2)
    c = camlerp(t, [(BOUNDS[7], 850, 2120, 1.2), (tu, 830, 2060, 1.3), (tf, 860, 2060, 1.5), (BOUNDS[8], 860, 2040, 1.55)])
    return cam(w, *c), {'snow': 0.9, 'warm': p_(t, tf, 0.6)}


def worn_mitt(w, t, x, yb, s, a, mood='happy', size=0.52, sway=0.0):
    """Mitt pulled over Nico's right hand (viewer's right), fingers pointing along the arm."""
    r = math.radians(a)
    hx = x + (158 + math.sin(r) * 200) * s
    hy = yb - 400 * s + math.cos(r) * 200 * s
    spr = mitt_body(mood)
    ang = a - 180 if a > 90 else a - 180
    up = (a - 180) * 0.35   # keep his face readable
    img = spr.resize((int(500 * size * s), int(600 * size * s)), Image.BILINEAR).rotate(up + sway, expand=True, resample=Image.BICUBIC)
    rr = math.radians(up + sway)
    d = 190 * size * s
    safe_paste(w, img, hx - math.sin(rr) * d, hy - math.cos(rr) * d)


def S9(t):
    tw, tb, tp, tu = wt(9, 'whoosh'), wt(9, 'bus'), wt(9, 'pancakes'), wt(9, 'Us')
    w = blur_of('snow').copy()
    dy = 0
    draw_nico(w, t, 740, 2800, 1.05, 'shock' if t < tb - 0.4 else ('happy' if t < tu else 'calm'), (8, 140), shadow=False)
    worn_mitt(w, t, 740, 2800, 1.05, 140, 'cheer', size=0.6, sway=5 * math.sin(t * 6))
    if t < tu - 0.2:
        for i, (t0, x, y, spr, ss) in enumerate(((tb, 470, 1270, bus(), 0.52), (tp, 1130, 1130, pancakes(), 0.85))):
            think(w, x, y, 0.80, p_(t, t0 - 0.1, 0.3), spr, ss, tail=1 if i == 0 else -1)
    else:
        hearts(w, 810, 1650, p_(t, tu, 1.6), n=7, seed=3, size=2.2)
        sparkles(w, 810, 1500, p_(t, tu, 1.4), spread=560, seed=8, n=10, size=1.3)
    c = camlerp(t, [(BOUNDS[8], 820, 1950, 1.35), (tw + 0.2, 820, 1950, 1.3), (tb - 0.1, 810, 1700, 1.05), (tu - 0.2, 810, 1700, 1.05), (tu + 0.2, 840, 1920, 1.35), (BOUNDS[9], 840, 1920, 1.42)])
    fx = {'warm': 1.0}
    if tw - 0.1 <= t < tw + 0.9:
        fx['wind'] = 1.0
    fl = 0.8 * (1 - p_(t, tw + 0.05, 0.45)) if t >= tw + 0.05 else 0
    if fl > 0:
        fx['flash'] = fl
    return cam(w, *c), fx


def S10(t):
    img, fx = side_closeup(t, ls(10), 'cheer', 'snow')
    fx['warm'] = 0.6
    return img, fx


@lru_cache(maxsize=1)
def white_house():
    h = np.array(house((250, 251, 255), False, 0)); g = h[..., :3].astype(np.float32).mean(2, keepdims=True)
    h[..., :3] = np.clip(118 + g * 0.6, 0, 253).astype(np.uint8)
    return Image.fromarray(h)


def S11(t):
    tt, tb, te, tw, tv, tc = wt(11, 'Together'), wt(11, "Blank's"), wt(11, 'Everything'), wt(11, 'white'), wt(11, 'Even'), wt(11, 'cat')
    if t < tv - 0.1:
        w = bg_whitetown().copy()
        put(w, white_house(), 810, 2010, s=1.9)
        q = p_(t, BOUNDS[10], te - BOUNDS[10])
        bobv = abs(math.sin(t * 8)) if q < 1 else 0
        x, yb, s = lerp(380, 560, q), lerp(2800, 2700, q), lerp(0.85, 0.75, q)
        draw_nico(w, t, x, yb, s, 'happy' if t < te else 'shock', (8, 8), dy=30 * bobv)
        draw_mitt(w, t, x + 430, yb + 10, s * 0.75, 'happy' if t < te else 'shock', run=0.8 if q < 1 else 0)
        c = camlerp(t, [(BOUNDS[10], 700, 2050, 1.25), (tb, 800, 1900, 1.06), (tw, 810, 1800, 1.1), (tv, 810, 1780, 1.15)])
        return cam(w, *c), {'snow': 0.5}
    w = blur_of('white').copy()
    q = ease_out_back(p_(t, tv - 0.1, 0.4))
    bl = p_(t, tc + 0.15, 0.12) * (1 - p_(t, tc + 0.35, 0.12))
    put(w, white_cat(), 810, 2560, s=1.75 * (0.75 + 0.25 * q), sy=1 + 0.02 * math.sin(t * 4), shadow=False)
    big_word(w, 'meow', 1130, 1180, p_(t, tc - 0.05, 1.6), 150, (190, 205, 235), rot=-8)
    return cam(w, 810, 1860, 1.15 + 0.1 * p_(t, tv, 1.2), lift=0.0), {}


@lru_cache(maxsize=4)
def book_face(i=1):
    c = book_spr(i).copy()
    eyes(c, 96, 130, 34, 46, 'happy'); mouth(c, 96, 180, 40, 'happy')
    return c


@lru_cache(maxsize=1)
def white_shelf():
    c = Image.new('RGBA', (1560, 1000), (0, 0, 0, 0))
    paste(c, rrect(1550, 990, 30, (236, 240, 250), bevel=20, spec=0.2, amb=0.6), 780, 500)
    for y in (260, 590, 920):
        paste(c, rrect(1490, 280, 16, (214, 220, 236), bevel=14, spec=0.0, amb=0.6), 780, y - 110)
        paste(c, rrect(1520, 40, 14, (252, 253, 255), bevel=10, spec=0.3), 780, y + 40)
    things = [(umbrella((255, 150, 60), 'sad'), 0.34), (teddy('sad'), 0.4), (book_face(0), 0.85), (donut(), 0.75), (sock(), 0.6), (umbrella((90, 190, 120), 'happy'), 0.34), (homework('sad'), 0.4), (teddy('happy'), 0.4), (cupcake(), 0.7), (umbrella((230, 80, 120), 'sad'), 0.34), (book_face(2), 0.85), (pants(), 0.5), (teeth(0.0), 0.45), (teddy('sad'), 0.38), (book_face(1), 0.8)]
    for k, (spr, s) in enumerate(things):
        im = spr.resize((int(spr.size[0] * s), int(spr.size[1] * s)), Image.LANCZOS)
        paste(c, im, 170 + (k % 5) * 305, (260, 590, 920)[k // 5] + 22 - im.size[1] / 2)
    return c


def room(shelf_=True):
    w = bg_whiteroom().copy()
    if shelf_:
        put(w, white_shelf(), 810, 2060, shadow=False)
    return w


def S12(t):
    tf, tu, tt, to, ta, ts = wt(12, 'full'), wt(12, 'Umbrellas'), wt(12, 'teddy'), wt(12, 'one'), wt(12, 'angry'), wt(12, 'sandwich')
    if t < to - 0.12:
        w = room()
        if t >= tu - 0.2:
            for i, (x, col) in enumerate(((330, (255, 150, 60)), (640, (90, 190, 120)))):
                q = ease_out_back(p_(t, tu - 0.2 + i * 0.12, 0.35))
                thing(w, t, umbrella(col, 'happy'), x, 2760, 0.95 * max(0.05, q), run=0, ln=120, th=28, sh=86, gap=52, sink=105, hop=70 * abs(math.sin(t * 7 + i)))
        if t >= tt - 0.15:
            for i, x in enumerate((1010, 1340)):
                q = ease_out_back(p_(t, tt - 0.15 + i * 0.12, 0.35))
                thing(w, t, teddy('cheer' if i else 'happy'), x, 2770, 0.85 * max(0.05, q), run=0, ln=50, th=40, sh=90, gap=70, shoe=(90, 190, 250), hop=60 * abs(math.sin(t * 7 + i + 1)))
        c = camlerp(t, [(BOUNDS[11], 810, 1580, 1.2), (tu - 0.3, 810, 1620, 1.1), (tu + 0.2, 700, 1980, 1.12), (tt, 810, 1980, 1.08), (to, 820, 1980, 1.1)])
        return cam(w, *c, lift=0.1), {}
    w = blur_of('room').copy()
    q = ease_out_back(p_(t, to - 0.12, 0.35))
    sh = 8 * math.sin(t * 45) if t >= ta else 0
    stomp = 60 * abs(math.sin(t * 11)) if t >= ts - 0.1 else 0
    thing(w, t, sandwich(), 810 + sh, 2480, 1.75 * max(0.1, q), run=0, ln=100, th=30, sh=90, gap=80, shoe=(240, 70, 80), hop=stomp, shadow=False, sink=110)
    if t >= ta:
        for k in range(4):
            pp = ((t * 1.5 + k / 4) % 1)
            put(w, puff_spr((255, 255, 255)), 810 + (-1 if k % 2 else 1) * (470 + 110 * pp), 1500 - 160 * pp, s=0.5 + 0.6 * pp, alpha=0.9 * (1 - pp), shadow=False, anchor='c')
    return cam(w, 810, 1800, 1.12 + 0.18 * p_(t, ta - 0.1, 0.4), shake=0.08 if t >= ta else 0, t=t, lift=0.0), {}


def S13(t):
    ta, tw, th, ts = wt(13, 'asked'), wt(13, 'why'), wt(13, 'He'), wt(13, 'shoes')
    w = room()
    f = 'smug' if t < tw else ('shock' if t < th else 'down')
    draw_blank(w, t, 1130, 2730, 0.92, f, (REST[0], 12), pen=REST[1:], side=1) if False else draw_blank(w, t, 1130, 2730, 0.92, f, (10, 10))
    draw_nico(w, t, 440, 2750, 0.9, 'talk' if ta <= t < th and int(t * 7) % 2 else 'soft', (8, 40 if t < th else 10))
    draw_mitt(w, t, 760, 2780, 0.5, 'worried')
    c = camlerp(t, [(BOUNDS[12], 780, 1900, 1.12), (tw, 720, 1950, 1.2), (th - 0.1, 1090, 1700, 1.6), (ts - 0.1, 1120, 1700, 1.7), (ts + 0.4, 1120, 1800, 1.45), (BOUNDS[13], 1120, 1760, 1.5)])
    return cam(w, *c, lift=0.1), {}


@lru_cache(maxsize=1)
def small_cake():
    W_, H_ = 420, 400
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, ellipse(400, 80, (240, 242, 250), bevel=18, spec=0.6), 210, 350)
    paste(c, rrect(290, 170, 30, (255, 190, 200), bevel=30), 210, 260)
    paste(c, ellipse(290, 70, (255, 250, 250), bevel=18), 210, 180)
    paste(c, rrect(22, 100, 10, (90, 170, 250), bevel=7), 210, 120)
    paste(c, ellipse(30, 46, (255, 200, 70), bevel=8, spec=0.9, amb=0.95), 210, 48)
    return c


def S14(t):
    tl, te, tf, tb = wt(14, 'little'), wt(14, 'everyone'), wt(14, 'forgot'), wt(14, 'birthday')
    w = bg_home().copy()
    for k, x in enumerate((250, 1370)):  # balloons
        put(w, rrect(6, 420, 3, (230, 230, 240), bevel=2), x + 10 * math.sin(t * 1.5 + k), 1650, shadow=False, anchor='c')
        put(w, ellipse(230, 280, ((255, 120, 130), (110, 180, 250))[k], bevel=60, spec=0.8), x + 10 * math.sin(t * 1.5 + k), 1330, shadow=False, anchor='c')
    for x in (300, 1320):  # empty chairs
        put(w, rrect(230, 520, 40, (190, 130, 90), bevel=24), x, 2560)
        put(w, rrect(170, 260, 30, (222, 170, 126), bevel=18), x, 2340, shadow=False)
    put(w, little_blank('happy' if t < tf else 'sad'), 810, 2640, s=1.02)
    put(w, table_spr(1300), 810, 2830, s=0.8, sx=1.25)
    put(w, small_cake(), 810 if True else 0, 2420 + 40, s=0.7, shadow=False)
    c = camlerp(t, [(BOUNDS[13], 810, 1950, 1.4), (te, 810, 1950, 1.3), (tb, 810, 1900, 1.04), (BOUNDS[14], 810, 1900, 1.02)])
    fl = {'flash': 1 - p_(t, BOUNDS[13], 0.35)} if t < BOUNDS[13] + 0.35 else {}
    return vig(sepia(cam(w, *c, lift=0.1)), 0.5), fl


def S15(t):
    tw, td, ta, tn, tm = wt(15, 'waited'), wt(15, 'door'), wt(15, 'all'), wt(15, 'nobody'), wt(15, 'me')
    w = bg_home(False).copy()
    put(w, door(), 1110, 2080, s=1.0, shadow=False)
    # wall clock racing through the day
    cx, cy = 430, 1150
    put(w, ellipse(330, 330, (150, 100, 70), bevel=30, spec=0.5), cx, cy, shadow=False, anchor='c')
    put(w, ellipse(280, 280, (255, 252, 244), bevel=12, spec=0.2), cx, cy, shadow=False, anchor='c')
    d = ImageDraw.Draw(w)
    h = 10 * ease_io(p_(t, td, tn - td + 0.4))
    for a, ln, wd in ((h * 2 * math.pi, 108, 12), (h / 12 * 2 * math.pi + 1, 72, 18)):
        d.line([(cx, cy), (cx + math.sin(a) * ln, cy - math.cos(a) * ln)], fill=(60, 50, 60, 255), width=wd)
    sit = 0
    put(w, little_blank('happy' if t < ta else 'sad'), 640, 2640, s=1.0)
    c = camlerp(t, [(BOUNDS[14], 800, 1950, 1.1), (td, 800, 1900, 1.08), (tn, 760, 1950, 1.2), (BOUNDS[15], 680, 2010, 1.55)])
    dark = 0.5 * ease_io(p_(t, td, tn - td + 0.5))
    return vig(tint(sepia(cam(w, *c, lift=0.1)), (20, 22, 60), dark), 0.6), {}


def S16(t):
    tw, th, tk = wt(16, 'walked'), wt(16, 'held'), wt(16, 'hand')
    w = blur_of('room').copy()
    q = ease_io(p_(t, tw - 0.2, th - tw))
    s = 1.45
    bx, byb = 1110, 3350
    draw_blank(w, t, bx, byb, s, 'down' if t < tk else 'soft', (lerp(10, 18, p_(t, th - 0.2, 0.3)), 10), shadow=False)
    hx, hy = blank_hand(bx, byb, s, -1, 14)
    mx = lerp(60, hx - 215, q)
    hop = 0
    draw_mitt(w, t, mx, hy + 440, 0.95, 'worried' if t < th else ('happy' if t < tk else 'calm' if False else 'happy'), run=1 if 0 < q < 1 else 0, hop=hop if q < 1 else 0, wave=-8 if t >= th else 0)
    if t >= th:  # his thumb closes around the fingers
        hearts(w, hx, hy - 160, p_(t, tk, 1.5), n=4, seed=2, size=1.1)
    c = camlerp(t, [(BOUNDS[15], 800, 1620, 1.03), (th, 800, 1620, 1.07), (BOUNDS[16], 810, 1640, 1.12)])
    return cam(w, *c, lift=0.0), {'warm': p_(t, th, 0.6)}


def S17(t):
    ta, tw, tb, th, ts, tt = wt(17, 'asked'), wt(17, 'when'), wt(17, 'birthday'), wt(17, 'He'), wt(17, 'whispered'), wt(17, 'today')
    w = room()
    if t < th - 0.15:
        draw_blank(w, t, 1180, 2730, 0.9, 'soft', (10, 10))
        draw_nico(w, t, 520, 2740, 1.0, 'talk' if t >= tw - 0.1 and t < tb + 0.5 and int(t * 7) % 2 else 'soft', (8, 60))
        return cam(w, 800, 1930, 1.12 + 0.06 * p_(t, BOUNDS[16], 2), lift=0.1), {'warm': 0.4}
    w = blur_of('room').copy()
    f = 'down' if t < ts else ('talk' if t < tt + 0.12 else ('sad' if t < tt + 0.5 else 'soft'))
    draw_blank(w, t, 810, 3000, 1.25, f, (10, 10), shadow=False)
    c = camlerp(t, [(th - 0.15, 810, 1500, 1.35), (tt, 810, 1480, 1.7), (BOUNDS[17], 810, 1480, 1.8)])
    return vig(cam(w, *c, lift=0.0), 0.35), {'warm': 0.6}


def S18(t):
    tr, tw, tt, tn, tf = wt(18, 'ran'), wt(18, 'whole'), wt(18, 'this'), wt(18, 'nobody'), wt(18, 'forgot')
    w = bg_snow().copy()
    if t < tt - 0.35:
        x = lerp(120, 1080, p_(t, BOUNDS[17], tt - BOUNDS[17]))
        for i, (fx_, k, s, yb) in enumerate(((330, 'mom', 0.58, 2350), (800, 'mayor', 0.58, 2330), (1280, 'baker', 0.58, 2350))):
            lit = x > fx_ - 150
            folk(w, t, fx_, yb, s, k, 'shock' if lit else 'happy', hop=60 * abs(math.sin(t * 8 + i)) if lit else 0)
        draw_nico(w, t, x, 2740, 0.95, 'shock' if int(t * 7) % 2 else 'happy', (130, 130), run=1.0)
        draw_mitt(w, t, x - 420, 2760, 0.6, 'cheer', run=1.0)
        return cam(w, lerp(700, 900, p_(t, BOUNDS[17], 1.6)), 2030, 1.15), {'snow': 0.6}
    q = ease_out(p_(t, tt - 0.35, 0.5))
    rows = [(250, 'mom', 0.6, 2420), (620, 'teacher', 0.6, 2400), (1010, 'librarian', 0.6, 2400), (1380, 'mayor', 0.6, 2420), (360, 'baker', 0.66, 2640), (1270, 'grandma', 0.66, 2640)]
    cols = [(90, 170, 250), (255, 110, 130), (130, 210, 120), (190, 120, 250), (255, 180, 70), (90, 200, 200)]
    for i, (x, k, s, yb) in enumerate(rows):
        hp = 70 * abs(math.sin(t * 7.5 + i)) if t >= tf - 0.1 else 14 * abs(math.sin(t * 8 + i))
        xx = x + (-700 if x < 810 else 700) * (1 - q)
        folk(w, t, xx, yb, s, k, 'laugh' if t >= tn else 'happy', hop=hp)
        up = ease_out_back(p_(t, tn - 0.15 + i * 0.08, 0.3))
        if up > 0.02:
            put(w, gift(cols[i], (255, 240, 140) if i % 2 else (255, 255, 255)), xx, yb - 560 * s - hp, s=0.85 * up, shadow=False)
    draw_nico(w, t, 780, 2760, 0.85, 'happy', (150, 150), dy=50 * abs(math.sin(t * 7)))
    draw_mitt(w, t, 1080, 2790, 0.5, 'cheer', hop=70 * abs(math.sin(t * 8)))
    c = camlerp(t, [(tt - 0.35, 810, 2000, 1.25), (tn, 810, 1980, 1.1), (BOUNDS[18], 810, 1980, 1.06)])
    fx = {'snow': 0.6}
    if t >= tf:
        fx['confetti'] = tf
    return cam(w, *c), fx


@lru_cache(maxsize=1)
def garland():
    img = bg_snow(False).copy()
    for k in range(11):
        col = [(255, 110, 130), (255, 210, 70), (110, 200, 255), (140, 220, 130), (200, 130, 255)][k % 5]
        safe_paste(img, poly([(0, 0), (130, 0), (65, 150)], col, bevel=12)[0], 60 + k * 150, 1080 + 110 * math.sin(k / 10 * math.pi))
    return img


def S19(t):
    tc, tm, te, th, td = wt(19, 'cake'), wt(19, 'music'), wt(19, 'Even'), wt(19, 'houses'), wt(19, 'danced')
    w = garland().copy()
    dance = t >= th - 0.15
    for i, (x, yb, s, c_) in enumerate([(810, 2080, 0.95, 1), (300, 2200, 1.05, 0), (1320, 2200, 1.05, 3)]):
        q = ease_out_back(p_(t, te - 0.1 + i * 0.1, 0.45)) if t < te + 1.2 else 1
        if t < te - 0.1:
            draw_house(w, t, x, yb, s, HOUSE_COLS[c_], c_, legs=0, mood='cheer')
        else:
            draw_house(w, t, x + (70 * math.sin(t * 5 + i) if dance else 0), yb, s, HOUSE_COLS[c_], c_, legs=max(0, q), mood='cheer', run=0.5 if dance else 0, ang=9 * math.sin(t * 5 + i * 1.5) if dance else 0)
    by = 90 * abs(math.sin(t * 6)) if t >= tm else 0
    fly = p_(t, te - 0.2, 0.4)
    draw_blank(w, t, 1140, 2700, 0.72, 'laugh' if t >= tc else 'shock', (140, 140) if t >= tc else (20, 20), party=True, hop=by * 0.5)
    draw_nico(w, t, 350, 2740, 0.78, 'happy', (140, 140) if t >= tm else (8, 70), dy=by * 0.7)
    put(w, cake(), 740, 2790, s=0.62 * (1 + 0.12 * math.sin(p_(t, tc, 0.35) * math.pi)))
    draw_mitt(w, t, 1420, 2790, 0.5, 'cheer', hop=80 * abs(math.sin(t * 7)), wave=int(3 * math.sin(t * 12)) * 5)
    notes(w, 480, 1750, t, tm - 0.1, seed=1, size=1.2); notes(w, 1180, 1650, t, tm, seed=2, size=1.2)
    c = camlerp(t, [(BOUNDS[18], 820, 2080, 1.12), (tc + 0.3, 820, 2080, 1.14), (tm, 820, 2000, 1.12), (te, 810, 1900, 1.06), (BOUNDS[19], 810, 1900, 1.04)])
    return cam(w, *c, shake=0.08 if t >= td else 0, t=t), {'confetti': tc, 'warm': 0.4} if t < tc + 2.4 else {'warm': 0.4, 'confetti': te + 0.4}


def S20(t): return side_closeup(t, ls(20), 'cheer', 'snow')


def S21(t):
    tr, tl, tf, tn, tg = wt(21, 'runs'), wt(21, 'lost'), wt(21, 'found'), wt(21, 'never'), wt(21, 'name')
    w = bg_home().copy()
    put(w, white_shelf(), 810, 1800, s=0.9, shadow=False)
    put(w, sign(), 810, 740, s=1.35 * max(0.3, ease_out_back(p_(t, tl - 0.15, 0.4))), shadow=False, anchor='c') if t >= tl - 0.15 else None
    draw_blank(w, t, 810, 2760, 0.98, 'happy', (14, 135 if t >= tn - 0.1 else 14), shadow=False)
    put(w, rrect(1640, 900, 40, (206, 150, 100), bevel=40, spec=0.3), 810, 3080, shadow=False)
    put(w, rrect(1560, 80, 34, (236, 186, 130), bevel=24, spec=0.4), 810, 2240, shadow=False)
    items = [(340, teddy('happy'), 0.75, 'TED'), (1270, umbrella((255, 150, 60), 'happy'), 0.75, 'UMA')]
    for i, (x, spr, s, nm) in enumerate(items):
        put(w, spr, x, 2195, s=s, ang=4 * math.sin(t * 5 + i), shadow=False)
        q = ease_out_back(p_(t, tn - 0.1 + i * 0.35, 0.3))
        if q > 0.02:
            put(w, tag(nm), x, 2090, s=1.0 * q, shadow=False, anchor='c')
    draw_mitt(w, t, 600, 2200, 0.46, 'cheer', hop=40 * abs(math.sin(t * 7)))
    if t >= tg - 0.1:
        put(w, tag('MITT'), 596, 2150, s=0.62 * ease_out_back(p_(t, tg - 0.1, 0.3)), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[20], 810, 1850, 1.35), (tl, 810, 1500, 1.04), (tf + 0.4, 810, 1560, 1.03), (tn + 0.2, 810, 1880, 1.1), (BOUNDS[21], 810, 1890, 1.11)])
    return cam(w, *c, lift=0.12), {}


@lru_cache(maxsize=4)
def tag(nm):
    c = Image.new('RGBA', (290, 130), (0, 0, 0, 0))
    paste(c, rrect(280, 120, 24, (255, 255, 250), bevel=12, spec=0.2, amb=0.66), 145, 65)
    paste(c, rrect(280, 40, 18, (240, 80, 100), bevel=8, spec=0.4), 145, 24)
    f = ImageFont.truetype(FONT, 60); d = ImageDraw.Draw(c); bb = d.textbbox((0, 0), nm, font=f)
    d.text((145 - (bb[0] + bb[2]) / 2, 83 - (bb[1] + bb[3]) / 2), nm, font=f, fill=(50, 60, 110, 255))
    return c


@lru_cache(maxsize=1)
def bg_doorroom():
    img = sky_grad((90, 80, 150), (60, 55, 110))
    for k in range(0, W, 160):
        paste(img, rrect(8, 1950, 4, (104, 94, 166), bevel=3, spec=0.0), k + 80, 975)
    img.alpha_composite(sky_grad((120, 90, 110), (95, 70, 90), h=H - 1950), (0, 1950))
    paste(img, rrect(W + 40, 50, 10, (150, 130, 170), bevel=12), W // 2, 1950)
    paste(img, ellipse(1100, 300, (150, 110, 170), bevel=40, spec=0.05), 810, 2400)
    return Image.blend(img, Image.new('RGBA', img.size, (10, 10, 40, 255)), 0.25)


def S22(t):
    tn, th, tt, tf, td = wt(22, 'night'), wt(22, 'heard'), wt(22, 'tiny'), wt(22, 'footsteps'), wt(22, 'door')
    if t < tf - 0.1:
        from ys_cast import bed
        w = bg_bedroom(True).copy()
        put(w, bed(), 720, 2560, s=1.15)
        up = ease_out_back(p_(t, th - 0.1, 0.35))
        spr = nico('calm' if t < th else 'shock', (8, 8)).crop((0, 0, 1000, 1020))
        put(w, spr, 560, 2330 + 190 * (1 - up), s=0.72, shadow=False)
        put(w, bed(True), 720, 2560, s=1.15, shadow=False)
        draw_mitt(w, t, 960, 2330, 0.42, 'cheer' if t < th else 'shock', shadow=False, hop=0)
        return cam(w, 720, 1980, 1.3 + 0.12 * p_(t, th, 0.8), lift=0.1), {}
    w = bg_doorroom().copy()
    put(w, door(), 810, 2080, s=1.0, shadow=False)
    strip = rrect(540, 26, 8, (255, 222, 130), bevel=4, spec=0.0, amb=1.1)
    put(w, strip, 810, 2078, shadow=False)
    k = int((t - tf) * 6)
    for sd in (-1, 1):  # two little shoes' shadows
        st = 18 if (k % 2 == (sd > 0)) else 0
        put(w, rrect(84, 30, 8, (40, 26, 40), bevel=4, spec=0), 810 + sd * 70 + (k * 8 if k < 9 else 72) - 60, 2078 - st * 0.3, shadow=False)
    for i in range(3):
        tk = tf + i * 0.33
        big_word(w, 'tap', (370, 1250, 370)[i], (1600, 1480, 1350)[i], p_(t, tk, 0.9), 130, (255, 255, 255), rot=(10, -6, 8)[i])
    c = camlerp(t, [(tf - 0.1, 810, 1600, 1.15), (td, 810, 1750, 1.35), (BOUNDS[22], 810, 1780, 1.5)])
    return vig(cam(w, *c), 0.5), {}


def S23(t):
    to, tm, ta, tf = wt(23, 'other'), wt(23, 'mitten'), wt(23, 'and'), wt(23, 'furious')
    w = bg_doorroom().copy()
    o = ease_io(p_(t, BOUNDS[22] + 0.1, 0.5))
    # doorway light
    put(w, rrect(620, 1300, 30, (105, 67, 42), bevel=26, spec=0.2), 810, 2080, shadow=False)
    lit = sky_grad((255, 214, 130), (255, 236, 180), h=1250, w=540)
    w.alpha_composite(lit, (540, 830))
    ang_ = t >= ta + 0.2
    sh = 9 * math.sin(t * 48) if t >= tf - 0.1 else 0
    step = p_(t, ta, 0.4)
    stomp = 70 * abs(math.sin(t * 10)) if t >= tf else 0
    draw_mitt(w, t, 810 + sh, lerp(2090, 2330, step), lerp(1.05, 1.5, step), 'angry', other=True, hop=stomp)
    if o < 1:
        dr = door().resize((max(2, int(620 * (1 - o))), 1300), Image.BILINEAR)
        w.alpha_composite(dr, (500, 780))
    if t < tf - 0.1 and step < 0.1:
        pass
    if t >= tf - 0.1:
        for k in range(6):
            pp = ((t * 1.5 + k / 6) % 1)
            put(w, puff_spr((255, 240, 240)), 810 + (-1 if k % 2 else 1) * (330 + 220 * pp), 1480 - 200 * pp, s=0.5 + 0.7 * pp, alpha=0.9 * (1 - pp), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[22], 810, 1600, 1.15), (tm, 810, 1700, 1.35), (ta, 810, 1700, 1.35), (tf, 800, 1760, 1.3), (BOUNDS[23], 800, 1700, 1.55)])
    fx = {'black': 1.0} if t >= BOUNDS[23] - 0.12 else {}
    img = cam(w, *c, shake=0.12 if t >= tf else 0, t=t, lift=0.0)
    return vig(tint(img, (200, 20, 30), 0.12 * p_(t, tf - 0.1, 0.3)), 0.5), fx


def CARD(t): return card_scene(t, 'snow')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'forget'), 'whoosh', 0.4, -0.2); a(wt(1, 'forget'), 'poof', 0.6); a(wt(1, 'forget'), 'pop', 0.5); a(wt(1, 'best'), 'flash', 0.3)
    a(wt(2, 'forgotten'), 'rolling', 0.35); a(wt(2, 'never'), 'whoosh', 0.35); a(wt(2, 'looking'), 'sparkle', 0.3)
    for i in (3, 10, 20):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'school'), 'pop', 0.5, -0.15); a(wt(4, 'dentist'), 'pop', 0.5, -0.1); a(wt(4, 'dentist'), 'tickle', 0.2, 0.2); a(wt(4, 'tree'), 'pop', 0.5, -0.1); a(wt(4, 'even'), 'whoosh', 0.35)
    a(wt(5, 'sock'), 'pop', 0.5, -0.3); a(wt(5, 'sock'), 'trombone', 0.32, 0.1)
    a(wt(6, 'sat'), 'poof', 0.3); a(ls(6), 'wind', 0.4)
    a(wt(7, 'hand'), 'whoosh', 0.22, -0.3); a(wt(7, 'cold'), 'tick', 0.35); a(wt(7, 'cold'), 'wind', 0.35); a(wt(7, 'why'), 'pop', 0.35)
    a(wt(8, 'picked'), 'whoosh', 0.3); a(wt(8, 'fit'), 'pop', 0.55); a(wt(8, 'perfectly'), 'sparkle', 0.5)
    a(wt(9, 'whoosh'), 'whoosh', 0.6); a(wt(9, 'whoosh'), 'flash', 0.4, 0.05); a(wt(9, 'bus'), 'pop', 0.45, -0.1); a(wt(9, 'pancakes'), 'pop', 0.45, -0.1); a(wt(9, 'Us'), 'sparkle', 0.6)
    a(wt(11, 'went'), 'tick', 0.25); a(wt(11, 'white'), 'sparkle', 0.35); a(wt(11, 'cat'), 'pop', 0.45, -0.3)
    a(wt(12, 'full'), 'sparkle', 0.3); a(wt(12, 'Umbrellas'), 'pop', 0.45, -0.15); a(wt(12, 'teddy'), 'pop', 0.45, -0.1); a(wt(12, 'one'), 'whoosh', 0.35); a(wt(12, 'angry'), 'rumble', 0.45); a(wt(12, 'sandwich'), 'boom', 0.4)
    a(wt(13, 'why'), 'tick', 0.3)
    a(ls(14), 'flash', 0.3, -0.2); a(wt(14, 'birthday'), 'trombone', 0.2, 0.2)
    for k in range(6):
        a(wt(15, 'door'), 'tick', 0.35, k * 0.28)
    a(wt(15, 'nobody'), 'wind', 0.3)
    for k in range(3):
        a(wt(16, 'walked'), 'tick', 0.3, k * 0.22)
    a(wt(16, 'hand'), 'sparkle', 0.5)
    a(wt(17, 'today'), 'sparkle', 0.35, 0.3)
    a(wt(18, 'ran'), 'rolling', 0.35); a(wt(18, 'this'), 'whoosh', 0.35, -0.3); a(wt(18, 'nobody'), 'pop', 0.45); a(wt(18, 'nobody'), 'pop', 0.4, 0.2); a(wt(18, 'forgot'), 'cheer', 0.5)
    a(wt(19, 'cake'), 'pop', 0.5); a(wt(19, 'cake'), 'cheer', 0.35); a(wt(19, 'music'), 'sparkle', 0.5); a(wt(19, 'Even'), 'rumble', 0.4); a(wt(19, 'houses'), 'boom', 0.4); a(wt(19, 'danced'), 'boom', 0.4); a(wt(19, 'danced'), 'boom', 0.35, 0.45)
    a(wt(21, 'lost'), 'pop', 0.5, -0.1); a(wt(21, 'never'), 'pop', 0.4); a(wt(21, 'never'), 'pop', 0.4, 0.35); a(wt(21, 'name'), 'sparkle', 0.4)
    a(wt(22, 'heard'), 'pop', 0.3)
    for k in range(5):
        a(wt(22, 'footsteps'), 'tick', 0.5, k * 0.3)
    a(ls(23), 'whoosh', 0.35); a(wt(23, 'other'), 'stinger', 0.45); a(wt(23, 'furious'), 'boom', 0.55); a(wt(23, 'furious'), 'rumble', 0.5)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
