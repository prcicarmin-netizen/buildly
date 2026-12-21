"""Part one: when you get bored, you turn into a potato."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from ptlib import *

OFFICE = (112, 146, 200)


def S1(t):
    w = snowy(t)
    tb, tp = wt(1, 'bored'), wt(1, 'potato')
    for k, (x, y, s, kd) in enumerate(((1330, 2640, 0.62, 'mom'), (960, 2740, 0.68, 'dad'))):
        t0 = tp + 0.02 + k * 0.22
        plop(w, t, t0, x, y, s, lambda sq, x=x, y=y, s=s, kd=kd: folk_sq(w, t, x, y, s, kd, 'sad' if t > tb - 0.2 else 'happy', sq), kd, ps=1.15, seed=k, word=(k == 1), wx=1130, wsize=170)
    draw_finn(w, t, 370, GY, 0.8, 'shock' if t > tp else 'happy', (60, 60) if t > tp else (8, 30))
    c = camlerp(t, [(0, 900, 1950, 1.15), (tb, 1000, 1950, 1.2), (tp + 0.1, 850, 2200, 1.05), (BOUNDS[1], 850, 2250, 1.08)])
    return cam(w, *c, shake=0.15 if 0 < t - tp < 0.3 else 0, t=t), {}


def S2(t):
    w = snowy(t)
    tr, tw, td, ts = wt(2, 'Finn'), wt(2, 'Twirl'), wt(2, 'dizziest'), wt(2, 'spinning')
    wave = (150 + 22 * math.sin(t * 10)) if tr - 0.4 <= t < tw - 0.2 else 8
    draw_finn(w, t, 560, GY, 1.0, 'happy', (8, wave))
    q = p_(t, tw - 0.25, 0.35)
    if q > 0:
        x = 1160 + (120 * math.sin(t * 5) if t > ts else 0)
        draw_twirl(w, t, x, GY - 20, 0.72, 'dizzy' if t > td else 'cheer', hop=900 * (1 - ease_in(q)) + 60 * abs(math.sin((t - tw) * 7)) * (1 - p_(t, tw, 1.0)))
        sparkles(w, 1160, GY - 400, p_(t, tw + 0.1, 1.0), spread=260, seed=3)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tw - 0.3, 660, 1980, 1.2), (tw + 0.2, 950, 2200, 1.3), (td, 1140, 2410, 1.6), (BOUNDS[2], 1160, 2420, 1.65)])
    return cam(w, *c), {}


def S3(t): return tside(t, ls(3), 'cheer')


def S4(t):
    w = bg_comma().copy()
    tc, th, tw, tp = wt(4, 'commas'), wt(4, 'hour'), wt(4, 'whole'), wt(4, 'plop')
    folk_sq(w, t, 270, 2330, 0.82, 'teacher', 'happy')
    if t > tc - 0.1:
        blah(w, t, 420, 1600, 1, 1.0, 5, 900, (',', 'comma', ',', 'comma', ','))
    for k, x in enumerate((250, 620, 1000, 1370)):
        t0 = tp + (k * 0.09)
        yb = 2790 if k % 2 == 0 else 2700
        plop(w, t, t0, x, yb, 0.72, lambda sq, x=x, k=k, yb=yb: folk_sq(w, t, x, yb, 0.78, k, 'sad' if t > tc else 'happy', sq), k, ps=0.98, seed=k, word=False)
    big_word(w, 'PLOP!', 860, 1700, p_(t, tp, 1.0), size=230, col=(255, 214, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[3], 600, 1640, 1.2), (tc + 0.4, 700, 1640, 1.15), (tw, 810, 1600, 1.0), (tp - 0.15, 810, 1600, 1.0), (tp + 0.2, 810, 2280, 1.0), (BOUNDS[4], 810, 2310, 1.03)])
    fx = {'clock': (lerp(0, 12, p_(t, tc, th - tc + 0.7)), p_(t, th - 0.4, 0.3))}
    return cam(w, *c), fx


def S5(t):
    w = bg_home().copy()
    td, th, tp, tq, tl = wt(5, 'Dad'), wt(5, 'hold'), wt(5, 'phone'), wt(5, "he's"), wt(5, 'lunch')
    put(w, rrect(760, 420, 90, (120, 170, 220), bevel=60, spec=0.4), 810, 2620, s=1.35, shadow=True)

    def dad(sq):
        folk_sq(w, t, 810, 2760, 0.95, 'dad', 'sad' if t > th else 'happy', sq)
        put(w, phone_spr(), 990, 2760 - 1070 * 0.95 + 190, s=0.62, ang=78, shadow=False)
    plop(w, t, tq, 810, 2700, 0.95, dad, 'dad', ps=1.25, seed=2, wsize=190, wx=810)
    if t >= tq:
        put(w, phone_spr(), 1130, 2700 - 250, s=0.62, ang=78 + 3 * math.sin(t * 9), shadow=False)
    note_stream(w, t, 1050 if t < tq else 1190, 1850 if t < tq else 2350, 0.8, 1, 4)
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.2), (tp, 830, 1900, 1.35), (tq, 810, 2100, 1.1), (tl, 850, 2300, 1.35), (BOUNDS[5], 850, 2300, 1.38)])
    return cam(w, *c), {'clock': (lerp(0, 9, p_(t, th, tl - th)), p_(t, th, 0.3))}


@lru_cache(maxsize=1)
def office():
    img = sky_grad((226, 232, 240), (204, 212, 224))
    paste(img, rrect(1100, 640, 30, (250, 250, 252), bevel=20), 810, 1080)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 90)
    d.text((810 - f.getlength('MEETING') / 2, 800), 'MEETING', font=f, fill=(70, 90, 140, 255))
    f = ImageFont.truetype(FONT, 56)
    for k, tx in enumerate(('about the next', 'meeting')):
        d.text((810 - f.getlength(tx) / 2, 930 + k * 74), tx, font=f, fill=(120, 130, 160, 255))
    d.line([(360, 1330), (560, 1260), (760, 1300), (980, 1180), (1240, 1230)], fill=(230, 90, 90, 255), width=12)
    img.alpha_composite(sky_grad((150, 158, 176), (120, 128, 146), h=H - 2050), (0, 2050))
    return img


def S6(t):
    tg, tm, tc, tf = wt(6, 'Grandpa'), wt(6, 'meeting'), wt(6, 'came'), wt(6, 'french')
    if t < tc - 0.12:
        w = office().copy()
        for k, (x, kd) in enumerate(((250, 'mom'), (1370, 'librarian'))):
            folk_sq(w, t, x, 2640, 0.72, kd, 'sad')
        folk_sq(w, t, 810, 2720, 0.86, 'grandpa', 'sad' if t > wt(6, 'very') else 'happy')
        put(w, rrect(1560, 420, 40, (150, 100, 70), bevel=36, spec=0.5), 810, 2880, s=1.0, shadow=False)
        c = camlerp(t, [(BOUNDS[5], 810, 1750, 1.05), (tm, 810, 1950, 1.3), (tc, 810, 1960, 1.4)])
        return cam(w, *c), {'clock': (lerp(0, 24, p_(t, BOUNDS[5], tc - BOUNDS[5])), 1.0)}
    w = bg_home(window=False).copy()
    put(w, rrect(560, 1150, 30, (150, 96, 60), bevel=30), 1130, 2160, s=1.0, shadow=False)
    put(w, rrect(440, 1030, 20, (255, 244, 220), bevel=8, spec=0.1), 1130, 2120, s=1.0, shadow=False)
    q = p_(t, tf - 0.05, 0.25)
    if q > 0:
        u = t - tf - 0.2
        put(w, fries('bored'), 1080, 2740 - 500 * (1 - ease_in(q)), s=0.98, sx=1 + 0.25 * boing(t, tf + 0.2), sy=1 - 0.25 * boing(t, tf + 0.2))
        poof(w, 1080, 2600, p_(t, tf + 0.18, 0.4), size=0.6, col=(255, 236, 190))
    else:   # hat rack shadow: grandpa in the doorway
        put(w, tint_dark(grandpa('sad')), 1130, 2160, s=0.62, shadow=False)
    draw_finn(w, t, 400, GY, 0.84, 'shock' if t > tf else 'happy', (60, 60) if t > tf else (8, 8))
    c = camlerp(t, [(tc - 0.12, 810, 1950, 1.05), (tf, 830, 2000, 1.05), (tf + 0.5, 960, 2270, 1.25), (BOUNDS[6], 980, 2300, 1.32)])
    return cam(w, *c), {}


def tint_dark(spr):
    a = np.array(spr).copy()
    a[..., :3] = (a[..., :3] * 0.35).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')


def S7(t):
    w = bg_home().copy()
    tg, tl, tp, tb = wt(7, 'good'), wt(7, 'laugh'), wt(7, 'pop'), wt(7, "You're")
    put(w, rrect(760, 420, 90, (120, 170, 220), bevel=60, spec=0.4), 960, 2620, s=1.25, shadow=True)
    unplop(w, t, tp, 960, 2720, 0.92, lambda hop: folk_sq(w, t, 960, 2720, 0.9, 'dad', 'laugh', 0, hop), 'dad', ps=1.2, laugh0=tl - 0.1, wsize=200)
    if t < tp:
        # Twirl spins on his head and tickles
        q = p_(t, BOUNDS[6], tl - BOUNDS[6] - 0.1)
        draw_twirl(w, t, lerp(500, 960, ease_io(q)), lerp(2700, 2230, ease_io(q)) - 420 * math.sin(q * math.pi), 0.42, 'laugh', shadow=False)
    else:
        draw_twirl(w, t, 1400, 2780, 0.42, 'cheer', hop=60 * abs(math.sin(t * 7)))
    draw_finn(w, t, 330, GY, 0.8, 'giggle' if t > tl else 'happy', (8, 150) if t > tp else (8, 8))
    c = camlerp(t, [(BOUNDS[6], 850, 2280, 1.2), (tl, 900, 2330, 1.35), (tp, 860, 1950, 1.05), (BOUNDS[7], 860, 1950, 1.08)])
    return cam(w, *c), {'confetti': tp} if t > tp else {}


def S8(t):
    w = square(snowy(t))
    ts, tl, tb, tm = wt(8, 'snowy'), wt(8, 'lady'), wt(8, 'beige'), wt(8, 'marched')
    q = p_(t, tl - 0.7, tm - tl + 1.5)
    x = lerp(2000, 1090, ease_out(q))
    step = 34 * abs(math.sin(t * 6)) if 0 < q < 1 else 0
    draw_beige(w, t, x, 2790, 0.76, 'smug', book='closed', hop=step, ang=3 * math.sin(t * 6) if q < 1 else 0)
    draw_finn(w, t, 330, 2820, 0.66, 'polite' if t > tl else 'happy')
    draw_twirl(w, t, 600, 2830, 0.36, 'happy' if t < tb else 'shock', spin=0.7)
    c = camlerp(t, [(BOUNDS[7], 500, 2150, 1.35), (tl - 0.2, 600, 2100, 1.2), (tb, 850, 2000, 1.0), (BOUNDS[8], 850, 2000, 1.03)])
    return cam(w, *c), {}


def S9(t):
    tm, tb, tmost, tw, tt, tc = wt(9, 'Madame'), wt(9, 'Beige'), wt(9, 'most'), wt(9, 'world'), wt(9, 'The', 2), wt(9, 'Carpet')
    if t < tt - 0.15:
        w = square(snowy(t))
        draw_beige(w, t, 810, 2790, 0.95, 'smug', book='closed')
        hx, hy = beige_xy(810, 2790, 0.95)
        c = camlerp(t, [(BOUNDS[8], hx, hy + 150, 1.35), (tb + 0.3, hx, hy + 130, 1.6), (tmost, 810, 1850, 1.35), (tt - 0.15, 810, 1880, 1.5)])
        return cam(w, *c), {}
    w = blur_of('snow').copy()
    q = ease_out_back(p_(t, tt - 0.15, 0.35))
    d = ImageDraw.Draw(w)
    for k in range(14):
        a = k / 14 * 2 * math.pi + t * 0.25
        d.polygon([(810, 1450)] + [(810 + 2200 * math.cos(a + e), 1450 + 2200 * math.sin(a + e)) for e in (-0.1, 0.1)], fill=(250, 238, 214, 255))
    put(w, book_closed(), 810, 1330, s=1.35 * q * (1 + 0.05 * p_(t, tt, 3)), ang=-4 + 2 * math.sin(t * 2), shadow=False, anchor='c')
    c = camlerp(t, [(tt, 810, 1480, 1.0), (tc, 810, 1500, 1.08), (BOUNDS[9], 810, 1500, 1.1)])
    return cam(w, *c), {}


def S10(t):
    w = square(snowy(t))
    tr, tb, tp1, tm, tp2, td, tp3 = wt(10, 'read'), wt(10, 'baker'), wt(10, 'plop'), wt(10, 'mayor'), wt(10, 'plop', 1), wt(10, 'dog'), wt(10, 'plop', 2)
    draw_beige(w, t, 330, 2740, 0.74, 'dull', book='open')
    if t > tr - 0.3:
        blah(w, t, 480, 1700, 1, 0.95, 5, 950)
    for k, (x, y, s, kd, pk, t0, tn) in enumerate(((860, 2700, 0.66, 'baker', 'baker', tp1, tb), (1330, 2700, 0.66, 'mayorb', 'mayor', tp2, tm), (1090, 2840, 0.72, 'dog', 'dog', tp3, td))):
        def person(sq, x=x, y=y, s=s, kd=kd, tn=tn):
            folk_sq(w, t, x, y, s, kd, 'sad' if t > tn - 0.3 else 'happy', sq)
            if kd == 'mayorb':
                put(w, top_hat(), x, y - (1500 - 330) * s * (1 - 0.5 * sq) + 30, s=0.68, shadow=False)
        plop(w, t, t0, x, y, s, person, pk, ps=1.0 if kd != 'dog' else 0.8, seed=k, wsize=170)
    c = camlerp(t, [(BOUNDS[9], 420, 1950, 1.35), (tr + 0.4, 480, 1950, 1.3), (tb, 860, 2080, 1.25), (tp1 + 0.5, 900, 2250, 1.25), (tm, 1180, 2080, 1.25), (tp2 + 0.5, 1150, 2260, 1.25), (td, 1090, 2380, 1.3), (BOUNDS[10], 1090, 2440, 1.35)])
    return cam(w, *c), {}


def S11(t):
    w = snowy(t)
    tn, tw, tp = wt(11, 'noon'), wt(11, 'whole'), wt(11, 'potato')
    kinds = ['mom', 'baker', 0, 'mayor', 'grandma', 1, 'dad', 'dog', 2, 'teacher', 3, 'plain']
    rnd = random.Random(8)
    spots = []
    for r in range(6):
        n = 8 - r if r < 5 else 3
        y = 1960 + r * 165
        for k in range(n):
            spots.append((W * (k + 0.5) / n + (60 if r % 2 else -30), y, 0.26 + r * 0.095))
    for k, (x, y, s) in enumerate(spots):
        t0 = BOUNDS[10] + 0.1 + ((k * 7) % len(spots)) / len(spots) * 1.3
        q = p_(t, t0, 0.22)
        if q > 0:
            draw_pot(w, t, x, y, s, kinds[(k * 5) % 12], 'bored', hop=300 * (1 - ease_in(q)), sq=boing(t, t0 + 0.2) * 0.8, ang=3 * math.sin(k))
    c = camlerp(t, [(BOUNDS[10], 810, 2150, 1.35), (tp, 810, 1950, 1.0), (BOUNDS[11], 810, 1950, 1.0)])
    return cam(w, *c), {}


def S12(t): return tside(t, ls(12), 'worried', confetti=False)


def S13(t):
    w = square(snowy(t))
    tl, tw, tn, tg = wt(13, 'leaned'), wt(13, 'whispered'), wt(13, 'now'), wt(13, 'glue')
    q = ease_io(p_(t, tl - 0.2, 0.8))
    draw_beige(w, t, lerp(1220, 1160, q), 2800, 0.95, 'smug' if t < tn else 'dull', book='open', ang=lerp(0, 9, q))
    draw_finn(w, t, 480, 2800, 0.98, 'blank' if t > tn else 'shock', (8, 8))
    if t > tn:
        blah(w, t, 980, 1560, -1, 0.9, 4, 700, ('glue', 'sticky', 'glue', 'more glue'))
    c = camlerp(t, [(BOUNDS[12], 850, 1950, 1.05), (tw, 820, 1850, 1.12), (BOUNDS[13], 800, 1850, 1.18)])
    return desat(cam(w, *c), 0.15 * p_(t, tn, 1)), {}


def S14(t):
    w = square(snowy(t))
    ta, tl, tn, tb = wt(14, 'arms'), wt(14, 'lumpy'), wt(14, 'nose'), wt(14, 'brown')
    q = 0.5 * p_(t, tl - 0.05, 0.3) + 0.5 * p_(t, tb - 0.05, 0.3)
    a = 60 if t > ta - 0.1 else 20
    draw_finn(w, t, 810, 2800, 1.15, 'shock', (a, a), q=q)
    for tt in (tl, tb):
        poof(w, 810, 2100, p_(t, tt - 0.12, 0.35), size=0.8, col=(226, 200, 160), seed=int(tt))
    c = camlerp(t, [(BOUNDS[13], 810, 2150, 1.25), (tl, 810, 2150, 1.35), (tn, 810, 1950, 1.6), (tb, 810, 1900, 1.9), (BOUNDS[14], 810, 1900, 1.95)])
    return cam(w, *c, shake=0.1 if t > ta else 0, t=t), {}


def S15(t):
    w = square(snowy(t))
    tw, tc, ts, tg, tk = wt(15, 'Twirl'), wt(15, 'crashed'), wt(15, 'snowman'), wt(15, 'got'), wt(15, 'carrot')
    hit = ts - 0.05
    draw_finn(w, t, 300, 2810, 0.72, 'shock', (40, 40), q=1.0)
    if t < hit:
        put(w, snowman(True), 1130, 2790, s=1.05)
        q = p_(t, BOUNDS[14], hit - BOUNDS[14])
        draw_twirl(w, t, lerp(420, 1060, ease_in(q)), 2800 - 160 * abs(math.sin(q * 9)), 0.5, 'dizzy')
    else:
        put(w, snowman(False), 1130, 2790, s=1.05, ang=-12 * ease_out(p_(t, hit, 0.3)) + 4 * boing(t, hit), shadow=True)
        poof(w, 1100, 2420, p_(t, hit, 0.7), size=1.5)
        q = p_(t, tg - 0.15, 0.45)
        if q > 0:
            draw_twirl(w, t, lerp(1100, 760, ease_out(q)), 2810, 0.72, 'laugh' if t > tk else 'dizzy', carrot=True, hop=500 * math.sin(q * math.pi) * 0.8, spin=1.0 if t < tk else 0.4)
        if t > tk:
            sparkles(w, 780, 2450, p_(t, tk, 0.9), spread=260, seed=8)
    c = camlerp(t, [(BOUNDS[14], 720, 2130, 1.1), (hit, 980, 2180, 1.2), (tk, 800, 2330, 1.6), (BOUNDS[15], 790, 2330, 1.65)])
    return cam(w, *c, shake=0.5 if 0 < t - hit < 0.3 else 0, t=t), {}


def S16(t):
    w = square(snowy(t))
    tl, th, tp, tb = wt(16, 'laughed'), wt(16, 'hard'), wt(16, 'pop'), wt(16, 'back')
    done = t > tp
    sh = 8 * math.sin(t * 26) if tl - 0.1 < t < tp else 0
    hop = 260 * math.sin(clamp01((t - tp) / 0.5) * math.pi) if done else 0
    draw_finn(w, t, 720 + sh, 2800, 1.0, 'giggle' if t > tl - 0.15 else 'blank', (150, 150) if done else (40, 40), q=0.0 if done else 1.0, hop=hop)
    draw_twirl(w, t, 1270, 2810, 0.5, 'laugh', carrot=True, hop=50 * abs(math.sin(t * 7)))
    if t > tl and not done:
        big_word(w, 'HA HA!', 760, 1330, p_(t, tl, 1.6), size=170, rot=8)
    if done:
        poof(w, 720, 2200, p_(t, tp, 0.55), size=1.3)
        sparkles(w, 720, 2000, p_(t, tp, 1.0), spread=460, seed=6, n=9)
        big_word(w, 'POP!', 720, 1330, p_(t, tp, 0.9), size=240, col=(120, 230, 255), rot=6)
    c = camlerp(t, [(BOUNDS[15], 760, 2000, 1.4), (th, 740, 1980, 1.5), (tp, 850, 1900, 1.05), (BOUNDS[16], 850, 1930, 1.12)])
    return cam(w, *c), {}


def S17(t): return tside(t, ls(17), 'cheer', carrot=True)


def S18(t):
    w = square(snowy(t))
    tj, tm, tv = wt(18, 'juggled'), wt(18, 'mayor'), wt(18, 'Very')
    draw_finn(w, t, 810, 2800, 0.8, 'giggle', (134 + 10 * math.sin(t * 9), 134 + 10 * math.cos(t * 9)), tilt=4 * math.sin(t * 4))
    for k, kd in enumerate(('mayor', 'baker', 'dog')):
        ph = (t * 0.55 + k / 3) % 1
        x = 810 + 430 * math.cos(ph * 2 * math.pi)
        y = 1730 - (640 * math.sin(ph * 2 * math.pi) if ph < 0.5 else 0)
        draw_pot(w, t, x, y, 0.62 if kd != 'mayor' else 0.72, kd, 'shock' if t < tv else 'happy', shadow=False, ang=20 * math.sin(t * 4 + k))
    if t > tv:
        sparkles(w, 810, 1350, p_(t, tv, 1.0), spread=500, seed=4)
    c = camlerp(t, [(BOUNDS[17], 810, 2000, 1.1), (tm, 810, 1950, 1.0), (BOUNDS[18], 810, 1950, 1.05)])
    return cam(w, *c), {}


def S19(t):
    w = square(snowy(t))
    tg, tb = wt(19, 'giggled'), wt(19, 'back')
    pops = [wt(19, 'pop', k) for k in range(3)]
    for k, (x, y, s, kd, pk) in enumerate(((330, 2690, 0.62, 'baker', 'baker'), (810, 2690, 0.62, 'mayorb', 'mayor'), (1290, 2760, 0.75, 'dog', 'dog'))):
        def person(hop, x=x, y=y, s=s, kd=kd, k=k):
            hop += 60 * abs(math.sin(t * 8 + k)) if t > tb else 0
            folk_sq(w, t, x, y, s, kd, 'laugh', 0, hop)
            if kd == 'mayorb':
                put(w, top_hat(), x, y - hop - (1500 - 330) * s + 30, s=0.64, shadow=False)
        unplop(w, t, pops[k], x, y, s, person, pk, ps=1.25 if kd != 'dog' else 1.0, seed=k, laugh0=tg - 0.15, wsize=170)
    c = camlerp(t, [(BOUNDS[18], 810, 2340, 1.1), (pops[0], 810, 2300, 1.03), (tb, 810, 1950, 1.0), (BOUNDS[19], 810, 1950, 1.0)])
    if t > tb - 0.3:
        draw_finn(w, t, 580, 2850, 0.55, 'giggle', (150, 150), hop=50 * abs(math.sin(t * 7)))
        draw_twirl(w, t, 1040, 2850, 0.34, 'cheer', carrot=True)
    return cam(w, *c), {'confetti': tb} if t > tb else {}


def S20(t):
    w = square(snowy(t))
    ts, tt, tv = wt(20, 'smiled'), wt(20, 'That'), wt(20, 'short')
    draw_beige(w, t, 810, 2790, 0.95, 'smug', (12, 128) if t > tt - 0.2 else (12, 12))
    if t > tt - 0.2:
        q = ease_out_back(p_(t, tt - 0.2, 0.3))
        put(w, book_closed(), 1215, 1580, s=0.42 * q, ang=-8 + 3 * math.sin(t * 5), shadow=False, anchor='c')
    hx, hy = beige_xy(810, 2790, 0.95)
    c = camlerp(t, [(BOUNDS[19], hx, hy + 330, 1.2), (ts, hx, hy + 110, 1.75), (tt - 0.1, hx + 100, hy + 180, 1.3), (tv, hx + 180, hy + 170, 1.5), (BOUNDS[20], hx + 180, hy + 170, 1.55)])
    return vig(cam(w, *c), 0.4), {}


def S21(t):
    w = snowy(t)
    to, tb, th, tw, ts, tsp = wt(21, 'opened'), wt(21, 'big'), wt(21, 'house'), wt(21, 'Twirl'), wt(21, 'stopped'), wt(21, 'spinning')
    q = ease_in(p_(t, to - 0.1, 0.4))
    put(w, giant_book(), 860, 2480 - 1900 * (1 - q), s=1.02, shadow=q > 0.9, sy=1 - 0.08 * boing(t, to + 0.3))
    poof(w, 300, 2480, p_(t, to + 0.28, 0.7), size=1.1, seed=1); poof(w, 1400, 2480, p_(t, to + 0.28, 0.7), size=1.1, seed=2)
    draw_beige(w, t, 1390, 2780, 0.66, 'dull' if t > th else 'smug', (12, 100) if t < th else (12, 70))
    if t > th:
        blah(w, t, 1150, 1500, -1, 1.1, 5, 900)
    sp = 1 - p_(t, tw, ts - tw + 0.2)
    draw_twirl(w, t, 560, 2800, 0.62, 'shock' if t < tw else 'worried' if t < ts else 'bored', spin=sp, ang=14 * p_(t, ts, 0.4) * math.sin(t * 5) , carrot=False)
    c = camlerp(t, [(BOUNDS[20], 810, 1850, 1.0), (th, 810, 1850, 1.0), (tw, 620, 2350, 1.4), (BOUNDS[21], 580, 2450, 1.55)])
    return desat(cam(w, *c, shake=0.7 if 0 < t - to - 0.28 < 0.35 else 0, t=t), 0.3 * p_(t, tw, 0.8)), {}


def S22(t):
    w = snowy(t)
    tb, tf, tw, tt, tp = wt(22, 'best'), wt(22, 'friend'), wt(22, 'was'), wt(22, 'tiny'), wt(22, 'potato')
    draw_finn(w, t, 470, 2800, 0.95, 'shock' if t < tt else 'sad', (30, 40), tilt=-8 if t > tt else 0)
    t0 = tw - 0.02
    if t < t0:
        draw_twirl(w, t, 1080, 2810, 0.55, 'bored', spin=0.05, ang=60 * ease_in(p_(t, tf, t0 - tf)))
    else:
        draw_pot(w, t, 1080, 2800, 0.6, 'twirl', 'sad' if t > tt else 'shock', sq=boing(t, t0 + 0.05))
        poof(w, 1080, 2620, p_(t, t0, 0.55), size=0.7, col=(236, 214, 178))
        big_word(w, 'plop.', 1080, 2160, p_(t, t0, 1.0), size=130, col=(255, 214, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[21], 780, 2100, 1.2), (tw, 880, 2380, 1.3), (tp, 1000, 2540, 1.75), (BOUNDS[22], 1020, 2550, 1.85)])
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(desat(cam(w, *c), 0.3), 0.4), fx


def CARD(t): return tcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def pl(tt, g=0.5): a(tt, 'pop', g); a(tt, 'boom', g * 0.45, 0.12)
    def un(tt, g=0.5): a(tt, 'pop', g); a(tt, 'sparkle', g * 0.7, 0.05)
    pl(wt(1, 'potato')); pl(wt(1, 'potato') + 0.24, 0.4)
    a(wt(2, 'Finn'), 'pop', 0.3); a(wt(2, 'Twirl'), 'whoosh', 0.35, -0.3); a(wt(2, 'Twirl'), 'pop', 0.5); a(wt(2, 'spinning'), 'rolling', 0.3)
    for i in (3, 17):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    a(ls(12), 'trombone', 0.3, 0.2)
    for k in range(7): a(wt(4, 'commas') + k * 0.25, 'tick', 0.3)
    for k in range(4): pl(wt(4, 'plop') + k * 0.09, 0.42)
    for k in range(5): a(wt(5, 'hold') + k * 0.25, 'tick', 0.25)
    pl(wt(5, "he's"))
    for k in range(8): a(BOUNDS[5] + 0.2 + k * 0.25, 'tick', 0.25)
    a(wt(6, 'french'), 'whoosh', 0.35, -0.1); a(wt(6, 'french'), 'pop', 0.5, 0.2); a(wt(6, 'fries'), 'trombone', 0.28, 0.3)
    a(wt(7, 'laugh'), 'tickle', 0.45); un(wt(7, 'pop'), 0.6); a(wt(7, "You're"), 'cheer', 0.3)
    a(wt(8, 'snowy'), 'wind', 0.25); a(wt(8, 'lady'), 'stinger', 0.35)
    for k in range(5): a(wt(8, 'marched') - 0.7 + k * 0.45, 'tick', 0.35)
    a(wt(9, 'Beige'), 'boom', 0.35); a(wt(9, 'The', 2), 'whoosh', 0.35, -0.15); a(wt(9, 'The', 2), 'boom', 0.35, 0.05)
    for k in range(3): pl(wt(10, 'plop', k), 0.55)
    for k in range(9): a(BOUNDS[10] + 0.25 + k * 0.15, 'pop', 0.3)
    a(wt(13, 'leaned'), 'whoosh', 0.2); a(wt(13, 'glue'), 'stinger', 0.3)
    a(wt(14, 'lumpy'), 'pop', 0.45); a(wt(14, 'lumpy'), 'pop', 0.4, 0.15); a(wt(14, 'brown'), 'pop', 0.5)
    a(wt(15, 'Twirl'), 'rolling', 0.35); a(wt(15, 'snowman'), 'boom', 0.5, -0.05); a(wt(15, 'snowman'), 'poof', 0.4); a(wt(15, 'carrot'), 'pop', 0.45); a(wt(15, 'carrot'), 'tickle', 0.3, 0.2)
    a(wt(16, 'laughed'), 'tickle', 0.4); un(wt(16, 'pop'), 0.6)
    for k in range(6): a(BOUNDS[17] + 0.15 + k * 0.45, 'whoosh', 0.18)
    a(wt(18, 'politely'), 'sparkle', 0.35)
    a(wt(19, 'giggled'), 'tickle', 0.4)
    for k in range(3): un(wt(19, 'pop', k), 0.55)
    a(wt(19, 'back'), 'cheer', 0.5)
    a(wt(20, 'smiled'), 'stinger', 0.3); a(wt(20, 'That'), 'pop', 0.3, -0.15)
    a(wt(21, 'opened'), 'whoosh', 0.45, -0.15); a(wt(21, 'opened'), 'boom', 0.65, 0.28); a(wt(21, 'opened'), 'rumble', 0.3, 0.3)
    a(wt(21, 'stopped'), 'tick', 0.4); a(wt(21, 'stopped'), 'wind', 0.25)
    a(wt(22, 'was'), 'pop', 0.55); a(wt(22, 'potato'), 'trombone', 0.35, 0.1)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
