"""Part two: the drawing without a face."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from ptlib import *


def S1(t):
    w = snowy(t)
    tm, tt, tw, ti = wt(2 - 1, 'Madame'), wt(1, 'turned'), wt(1, 'Twirl'), wt(1, 'tiny')
    put(w, giant_book(), 860, 2480, s=1.02)
    draw_beige(w, t, 1390, 2780, 0.66, 'dull', (12, 70))
    blah(w, t, 1150, 1500, -1, 1.1, 5, 900)
    draw_finn(w, t, 230, 2830, 0.62, 'shock')
    t0 = ti - 0.05
    if t < t0:
        draw_twirl(w, t, 700, 2800, 0.6, 'bored', spin=0.3 * (1 - p_(t, tw, 0.5)))
    else:
        draw_pot(w, t, 700, 2790, 0.72, 'twirl', 'sad' if t > t0 + 0.4 else 'shock', sq=boing(t, t0 + 0.05))
        poof(w, 700, 2600, p_(t, t0, 0.55), size=0.8, col=(236, 214, 178))
        big_word(w, 'PLOP!', 700, 2080, p_(t, t0, 0.9), size=170, col=(255, 214, 90), rot=-6)
    c = camlerp(t, [(0, 810, 2180, 1.0), (tt, 810, 2230, 1.05), (ti, 700, 2350, 1.45), (BOUNDS[1], 700, 2440, 1.65)])
    img = cam(w, *c)
    return (sepia(img) if t < tm - 0.1 else img), {}


def S2(t):
    w = snowy(t)
    tb, tp, tl, tk = wt(2, 'boredom'), wt(2, 'potato'), wt(2, 'laugh'), wt(2, 'back')
    for k, (x, y, s, kd) in enumerate(((1020, 2720, 0.68, 'mom'), (1380, 2640, 0.62, 'teacher'))):
        tk_ = tk - 0.1 + k * 0.15
        if t < tl - 0.2:
            plop(w, t, tp + k * 0.15, x, y, s, lambda sq, x=x, y=y, s=s, kd=kd: folk_sq(w, t, x, y, s, kd, 'sad' if t > tb else 'happy', sq), kd, ps=1.2, seed=k, word=k == 0, wx=1150, wsize=170)
        else:
            unplop(w, t, tk_, x, y, s, lambda hop, x=x, y=y, s=s, kd=kd: folk_sq(w, t, x, y, s, kd, 'laugh', 0, hop), kd, ps=1.2, seed=k, word=k == 0, laugh0=tl - 0.1, wsize=170)
    draw_finn(w, t, 430, GY, 0.84, 'determined' if tp < t < tl else 'happy', (8, 60 if t > tp else 8))
    c = camlerp(t, [(BOUNDS[1], 850, 2000, 1.08), (tp, 850, 2000, 1.08), (tp + 0.3, 880, 2250, 1.1), (tk - 0.2, 880, 2250, 1.1), (tk + 0.2, 850, 1950, 1.03), (BOUNDS[2], 850, 1950, 1.05)])
    return cam(w, *c), {}


@lru_cache(maxsize=8)
def silly_finn(k=0):
    """Cross-eyed, tongue out."""
    c = finn('happy', (150, 150), 0).copy()
    cx, cy = 500, 1480 - 790 + 80
    paste(c, rrect(330, 210, 90, F_SKIN, bevel=16, spec=0.1), cx, cy + 45)
    for sd in (-1, 1):
        r = 66 if sd * (1 if k else -1) > 0 else 88
        paste(c, ellipse(r * 1.5, r * 1.5, (255, 255, 255), bevel=14), cx + sd * 78, cy - 6)
        paste(c, ellipse(38, 42, INK, bevel=6, spec=1.0), cx + sd * 46, cy + 10)
    paste(c, ellipse(54, 42, mixc(F_SKIN, (240, 140, 120), 0.5), bevel=12, spec=0.6), cx, cy + 62)
    paste(c, ellipse(130, 60, MOUTH, bevel=8), cx, cy + 116)
    paste(c, rrect(70, 120, 34, (250, 120, 140), angle=14 if k else -14, bevel=18, spec=0.7), cx + (12 if k else -12), cy + 160)
    return c


def S3(t):
    w = square(snowy(t))
    ts, tf, ti, tp, th = wt(3, 'silliest'), wt(3, 'face'), wt(3, 'I', 1), wt(3, 'pants'), wt(3, 'head')
    if t < ti - 0.1:
        k = int(t * 5) % 2
        if t > ts - 0.1:
            ground_shadow(w, 700, 2800, 460, 60)
            put(w, silly_finn(k), 700, 2800, s=1.05, ang=6 * math.sin(t * 9), shadow=False)
        else:
            draw_finn(w, t, 700, 2800, 1.05, 'determined')
    else:
        dx, dh, da = dance(t, 0.7)
        draw_finn(w, t, 700 + dx, 2800, 1.05, 'giggle', (120, 150), hop=dh, ang=da, hat=True, pants=t < tp - 0.05)
        poof(w, 700, 2000, p_(t, tp - 0.05, 0.45), size=0.8)
    draw_pot(w, t, 1330, 2790, 0.6, 'twirl', 'sad' if t < ti else 'bored')
    c = camlerp(t, [(BOUNDS[2], 800, 1950, 1.15), (ts, 720, 1880, 1.5), (ti, 760, 1900, 1.35), (th, 810, 1900, 1.1), (BOUNDS[3], 850, 1950, 1.12)])
    return cam(w, *c), {}


def S4(t): return tside(t, ls(4), 'sad', confetti=False, pot=True)


def S5(t):
    w = snowy(t)
    tr, tc, ts = wt(5, 'rolled'), wt(5, 'circle'), wt(5, 'stopped')
    q = p_(t, tr - 0.1, ts - tr)
    q = 1 - (1 - q) ** 1.6
    a = q * 2 * math.pi
    x = 810 - 260 * math.cos(a) + 260 * 0
    y = 2700 - 110 * math.sin(a)
    s = 0.86 + 0.0009 * (y - 2700)
    d = ImageDraw.Draw(w)   # the trail in the snow
    pts = [(810 - 260 * math.cos(a * j / 40), 2712 - 110 * math.sin(a * j / 40)) for j in range(41)]
    if q > 0.02:
        d.line(pts, fill=(176, 190, 216, 255), width=34, joint='curve')
    rot = -360 * 2 * q
    ground_shadow(w, x, y, 420 * s, 46 * s)
    spr = potato('twirl', 'sad')
    im = spr.crop((100, 100, 700, 890)).resize((int(600 * s), int(790 * s)), Image.BILINEAR)
    if abs(rot) % 360 > 1:   # rotate round the potato's belly
        big = Image.new('RGBA', (int(1200 * s), int(1200 * s)), (0, 0, 0, 0))
        big.alpha_composite(im, (int(300 * s), int(600 * s - 575 * s)))
        im = big.rotate(rot, resample=Image.BICUBIC)
        put(w, im, x, y - 215 * s, s=1.0, shadow=False, anchor='c')
    else:
        draw_pot(w, t, x, y, s, 'twirl', 'sad', shadow=False)
    draw_finn(w, t, 1330, 2560, 0.66, 'sad')
    c = camlerp(t, [(BOUNDS[4], 850, 2260, 1.15), (ts, 780, 2280, 1.3), (BOUNDS[5], 680, 2380, 1.6)])
    return vig(desat(cam(w, *c), 0.3), 0.3), {}


def S6(t):
    w = snowy(t, houses=False)
    tk, te, th, tb, tp = wt(6, 'kept'), wt(6, 'Even'), wt(6, 'houses'), wt(6, 'bored'), wt(6, 'plop')
    for k, (x, y) in enumerate(((330, 2250), (850, 2180), (1370, 2250))):
        t0 = tp + k * 0.14
        if t < t0:
            sq = ease_in(p_(t, t0 - 0.16, 0.16))
            put(w, face_house(HC[k], 'worried' if t > tb - 0.2 else 'happy', k), x, y, s=1.3, sx=1 + 0.3 * sq, sy=1 - 0.4 * sq, ang=3 * math.sin(t * 4 + k) if t > tb else 0)
        else:
            draw_pot(w, t, x, y, 1.05, 'house%d' % k, 'bored' if t > t0 + 0.4 else 'shock', sq=boing(t, t0 + 0.05))
            poof(w, x, y - 250, p_(t, t0, 0.6), size=1.1, col=(236, 214, 178), seed=k)
    big_word(w, 'PLOP!', 850, 1430, p_(t, tp, 1.0), size=260, col=(255, 214, 90), rot=-6)
    draw_beige(w, t, 810, 2830, 0.62, 'dull', book='open') if t < te - 0.1 else draw_beige(w, t, 1330, 2800, 0.5, 'dull', book='open')
    blah(w, t, 900, 1950, 1 if int(t) % 2 else 1, 0.9, 5, 700)
    hx, hy = beige_xy(810, 2830, 0.62)
    if t < te - 0.1:
        c = camlerp(t, [(BOUNDS[5], hx, hy + 200, 1.3), (te - 0.1, hx, hy + 170, 1.55)])
    else:
        c = camlerp(t, [(te - 0.1, 810, 1850, 1.05), (tp, 850, 1880, 1.0), (BOUNDS[6], 850, 1880, 1.03)])
    return cam(w, *c, shake=0.35 if 0 < t - tp < 0.6 else 0, t=t), {}


def S7(t):
    w = snowy(t)
    th, tg, tb, tt, td, tf = wt(7, 'half'), wt(7, 'grabbed'), wt(7, 'book'), wt(7, 'tiny'), wt(7, 'drawing'), wt(7, 'fell')
    got = t > tg
    draw_beige(w, t, 1200, 2800, 0.86, 'dull' if not got else 'shock', (40, 40), book=None if got else 'open')
    q = ease_out(p_(t, tg, 0.35))
    draw_finn(w, t, 480, 2800, 0.92, 'determined', (8, 70 + 40 * p_(t, tg - 0.4, 0.3) + 20 * q), q=1.0 if t < th - 0.05 and False else 0.5)
    if got:
        bx, by = lerp(1200, 800, q), lerp(2080, 1830, q)
        put(w, book_open(), bx, by, s=0.62, ang=-14 * q + 5 * math.sin(t * 8), shadow=False, anchor='c')
        u = p_(t, tt - 0.1, 1.5)
        if u > 0:
            put(w, drawing(0), lerp(800, 850, u) + 120 * math.sin(u * 9), lerp(1900, 2480, u), s=0.34, ang=24 * math.sin(u * 9), shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[6], 560, 2030, 1.35), (th + 0.4, 560, 2030, 1.4), (tg, 850, 1950, 1.08), (tt, 850, 1950, 1.1), (BOUNDS[7], 830, 2380, 1.5)])
    return cam(w, *c, shake=0.3 if 0 < t - tg < 0.3 else 0, t=t), {}


def paper_scene(t, stage, c, seed=0, extra=None):
    w = blur_of('snow').copy()
    w = tint(w, (120, 96, 70), 0.25)
    put(w, drawing(stage), 810, 1330, s=1.7, ang=1.2 * math.sin(t * 1.5), shadow=False, anchor='c')
    if extra:
        extra(w)
    return cam(w, *c), {}


# drawing at s=1.7: paper centre (450, 350) -> world (810, 1330)
def pxy(x, y): return 810 + (x - 450) * 1.7, 1330 + (y - 350) * 1.7


def S8(t):
    tg, tb, tf, tn = wt(8, 'girl'), wt(8, 'ball'), wt(8, 'friend', 1), wt(8, 'face')
    gx, gy = pxy(220, 330); fx_, fy = pxy(640, 300)
    c = camlerp(t, [(BOUNDS[7], 810, 1480, 1.0), (tg, gx + 90, gy + 150, 1.5), (tb, 810, 1480, 1.02), (tf, 810, 1480, 1.05), (tn, fx_, fy + 60, 2.1), (BOUNDS[8], fx_, fy + 50, 2.25)])
    img, fx = paper_scene(t, 0, c)
    return vig(desat(img, 0.25 * p_(t, tn - 0.3, 0.6)), 0.4), fx


def S9(t):
    w = snowy(t)
    ts, td, tsv = wt(9, 'stopped'), wt(9, 'drew'), wt(9, 'seven')
    face = 'shock' if t < td - 0.1 else 'sad'
    draw_beige(w, t, 1080, 2800, 0.92, 'dull' if t < ts else face, (12, 12) if t > ts else (40, 40))
    draw_finn(w, t, 380, 2810, 0.78, 'soft', (8, 60))
    put(w, drawing(0), 610, 2430, s=0.32, ang=-6, shadow=False, anchor='c')
    hx, hy = beige_xy(1080, 2800, 0.92)
    c = camlerp(t, [(BOUNDS[8], 850, 1900, 1.08), (ts, 950, 1850, 1.2), (td, hx - 30, hy + 180, 1.45), (BOUNDS[9], hx - 20, hy + 150, 1.7)])
    return vig(cam(w, *c), 0.3), {}


def old_town(t0, t, d):
    return bg_town('day').copy()


def S10(t):
    w = bg_town('day').copy()
    tw, ts, tsb, tp = wt(10, 'waited'), wt(10, 'summer'), wt(10, 'somebody'), wt(10, 'play')
    b_ = abs(math.sin((t - BOUNDS[9]) * 4))
    put(w, bench(), 810, 2700, s=1.15)
    ground_shadow(w, 810, 2830, 380, 50)
    put(w, girl('happy' if t < tsb else 'worried'), 810, 2830, s=1.0, shadow=False)
    put(w, ball(), 1190, 2820 - 330 * b_, s=0.75, shadow=True)
    # leaves of the days going by
    q = (t - BOUNDS[9]) * 0.5
    d = ImageDraw.Draw(w)
    f = ImageFont.truetype(FONT, 90)
    for k, m in enumerate(('June', 'July', 'August')):
        tt = BOUNDS[9] + 0.25 + k * 0.75
        if t > tt:
            x = 330 + k * 480
            put(w, rrect(380, 250, 24, (255, 250, 236), bevel=16, spec=0.2), x, 1480, s=ease_out_back(p_(t, tt, 0.25)), ang=(-5, 3, -3)[k], shadow=False, anchor='c')
            put(w, word_spr(m, 84, (210, 90, 80)), x, 1480, s=ease_out_back(p_(t, tt, 0.25)), ang=(-5, 3, -3)[k], shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[9], 830, 1950, 1.02), (ts, 830, 1950, 1.05), (BOUNDS[10], 830, 1980, 1.12)])
    return sepia(cam(w, *c)), {}


def S11(t):
    w = bg_town('day').copy()
    tn, tb, tt, tp = wt(11, 'Nobody'), wt(11, 'noticed'), wt(11, 'turned'), wt(11, 'potato')
    for k in range(3):   # children running past in the back
        q = (t - BOUNDS[10]) * 0.42 - k * 0.14
        x = -200 + 2100 * q
        if -200 < x < 1900:
            put(w, skid(k), x, 2430 - 60 * abs(math.sin(t * 10 + k)), s=0.55, ang=4 * math.sin(t * 10 + k))
    put(w, bench(), 810, 2700, s=1.15)
    t0 = tt - 0.05

    def person(sq):
        ground_shadow(w, 810, 2830, 380, 50)
        put(w, girl('sad'), 810, 2830, s=1.0, sx=1 + 0.4 * sq, sy=1 - 0.5 * sq, shadow=False)
    plop(w, t, t0, 810, 2810, 1.0, person, 'girl', mood='sad', word=False)
    put(w, ball(), 1240, 2820, s=0.75, shadow=True)
    c = camlerp(t, [(BOUNDS[10], 830, 2100, 1.05), (tt, 820, 2200, 1.15), (BOUNDS[11], 830, 2530, 1.5)])
    return sepia(vig(cam(w, *c), 0.4)), {}


def S12(t):
    tf, th, tm, th2 = wt(12, 'face'), wt(12, 'hat'), wt(12, 'my'), wt(12, 'hat', 1)
    stage = 0 if t < tf - 0.05 else 1 if t < th - 0.05 else 2
    fx_, fy = pxy(655, 240)

    def ex(w):
        for tt, (px_, py_) in ((tf, (660, 280)), (th, (660, 150))):
            sparkles(w, *pxy(px_, py_), p_(t, tt, 0.8), spread=230, seed=int(tt), n=6)
        q = p_(t, BOUNDS[11], 0.3)
        tgt = (665, 300) if t < tf + 0.25 else (680, 150)
        wob = t < th + 0.15
        X, Y = pxy(tgt[0] + (34 * math.sin(t * 24) if wob else 130), tgt[1] + (18 * math.cos(t * 19) if wob else 130))
        put(w, crayon().transpose(Image.ROTATE_270).rotate(-40, resample=Image.BICUBIC, expand=True), X + 170, Y + 130 + 500 * (1 - ease_out(q)), s=0.95, shadow=False, anchor='c')
    if t < tm - 0.1:
        c = camlerp(t, [(BOUNDS[11], 810, 1450, 1.1), (tf, fx_, fy + 130, 1.75), (tm, fx_, fy + 90, 1.8)])
        return paper_scene(t, stage, c, extra=ex)
    w = snowy(t)
    draw_finn(w, t, 810, 2800, 1.05, 'happy', (8, 156))
    sparkles(w, 810, 1650, p_(t, tm, 1.0), spread=360, seed=4, n=8)
    c = camlerp(t, [(tm - 0.1, 810, 1950, 1.3), (th2, 810, 1900, 1.6), (BOUNDS[12], 810, 1900, 1.65)])
    return cam(w, *c), {}


def S13(t):
    w = snowy(t)
    tt, tm, ts, tl = wt(13, 'There'), wt(13, 'me'), wt(13, 'Sorry'), wt(13, 'late')
    draw_beige(w, t, 1190, 2800, 0.86, 'sad' if t < ts else 'soft', (12, 12))
    draw_finn(w, t, 470, 2800, 0.95, 'happy' if t < ts else 'soft', (8, 96))
    put(w, drawing(2), 830, 2130, s=0.46, ang=5 + 2 * math.sin(t * 2), shadow=False, anchor='c')
    if t > tl:
        hearts(w, 830, 1900, p_(t, tl, 1.3), n=5, seed=3)
    c = camlerp(t, [(BOUNDS[12], 780, 2000, 1.15), (tm, 760, 2020, 1.3), (ts, 520, 1950, 1.45), (tl, 540, 1950, 1.6), (BOUNDS[13], 760, 1920, 1.12)])
    img, fx = cam(w, *c), {'warm': 1.0}
    return img, fx


def S14(t):
    w = snowy(t)
    tl, tw, tg, th = wt(14, 'lip'), wt(14, 'wobbled'), wt(14, 'laughed'), wt(14, 'goose')
    goo = t > tg - 0.05
    wob = math.sin(t * 30) if t > tw and not goo else 0
    hop = 70 * abs(math.sin(t * 9)) if goo else 0
    draw_beige(w, t, 810 + 4 * wob, 2800, 0.95, 'goose' if goo else ('soft' if t < tw else 'sad'), (118 + 12 * math.sin(t * 14), 118 + 12 * math.cos(t * 14)) if goo else (12, 12), hop=hop, ang=5 * math.sin(t * 9) if goo else 0)
    hx, hy = beige_xy(810, 2800, 0.95)
    if goo:
        for k in range(3):
            t0 = tg + k * 0.42
            big_word(w, 'HONK!', (440, 1170, 450)[k], (1500, 1250, 1080)[k], p_(t, t0, 1.0), size=150, col=((255, 214, 90), (120, 230, 255), (255, 140, 180))[k], rot=(12, -10, 8)[k])
    c = camlerp(t, [(BOUNDS[13], hx, hy + 130, 1.7), (tw, hx, hy + 120, 2.0), (tg - 0.05, hx, hy + 120, 2.05), (tg + 0.2, 810, 1750, 1.05), (BOUNDS[14], 810, 1750, 1.1)])
    return cam(w, *c, shake=0.25 if goo else 0, t=t), {}


def S15(t):
    w = snowy(t)
    ts, tg, tp = wt(15, 'silly'), wt(15, 'giggle'), wt(15, 'Pop')
    draw_beige(w, t, 1330, 2700, 0.62, 'goose', (110 + 14 * math.sin(t * 14), 110 + 14 * math.cos(t * 14)), hop=50 * abs(math.sin(t * 9)))
    draw_finn(w, t, 280, 2800, 0.7, 'giggle' if t > ts else 'happy', (60, 60) if t > tp else (8, 8))

    def person(hop):
        draw_twirl(w, t, 800, 2800, 0.85, 'cheer', hop=hop * 1.4)
    unplop(w, t, tp, 800, 2790, 1.05, person, 'twirl', laugh0=wt(15, 'started'), mood='sad', word=False)
    if t > tp:
        big_word(w, 'POP!', 800, 1650, p_(t, tp, 0.9), size=260, col=(120, 230, 255), rot=6)
    c = camlerp(t, [(BOUNDS[14], 810, 2340, 1.05), (tg, 780, 2510, 1.5), (tp, 800, 2300, 1.2), (BOUNDS[15], 800, 2300, 1.22)])
    return cam(w, *c), {'confetti': tp} if t > tp else {}


def S16(t): return tside(t, ls(16), 'cheer')


def S17(t):
    p1_, th, p2_, tb, te, tg, tst, tf = wt(17, 'Pop'), wt(17, 'houses'), wt(17, 'Pop', 1), wt(17, 'baker'), wt(17, 'Even'), wt(17, 'Grandpa'), wt(17, 'stopped'), wt(17, 'french')
    if t < p2_ - 0.12:
        w = snowy(t, houses=False)
        for k, (x, y) in enumerate(((330, 2350), (850, 2280), (1370, 2350))):
            t0 = p1_ + 0.05 + k * 0.16
            if t < t0:
                draw_pot(w, t, x, y, 1.05, 'house%d' % k, 'laugh', seed=k)
            else:
                u = clamp01((t - t0) / 0.4)
                put(w, face_house(HC[k], 'cheer', k), x, y - 160 * math.sin(u * math.pi) - 50 * abs(math.sin(t * 7 + k)) * p_(t, t0 + 0.4, 0.2), s=1.3)
                poof(w, x, y - 250, p_(t, t0, 0.5), size=1.1, seed=k)
        big_word(w, 'POP!', 850, 1430, p_(t, p1_, 0.9), size=260, col=(120, 230, 255), rot=6)
        c = camlerp(t, [(BOUNDS[16], 850, 1950, 1.05), (p2_, 850, 1950, 1.0)])
        return cam(w, *c), {}
    if t < te - 0.12:
        w = snowy(t)
        unplop(w, t, p2_ + 0.08, 810, 2780, 0.95, lambda hop: folk_sq(w, t, 810, 2780, 0.9, 'baker', 'laugh', 0, hop + 40 * abs(math.sin(t * 7))), 'baker', ps=1.2, laugh0=0, wsize=230)
        return cam(w, 810, 2000, 1.05), {}
    w = bg_home(window=False).copy()
    t0 = tst - 0.02
    if t < t0:
        put(w, fries('laugh' if t > tg else 'bored'), 900, 2760, s=1.05, ang=4 * math.sin(t * 14) if t > tg else 0)
    else:
        u = clamp01((t - t0) / 0.5)
        folk_sq(w, t, 900, 2780, 0.95, 'grandpa', 'laugh', 0, 220 * math.sin(u * math.pi))
        poof(w, 900, 2300, p_(t, t0, 0.55), size=1.3, col=(255, 240, 200))
        flyers(w, [rrect(40, 260, 12, (255, 214, 90), bevel=10)] * 10, 900, 2100, t, t0, spread=900, up=1500, seed=5, s=0.8)
        big_word(w, 'POP!', 900, 1300, p_(t, t0, 0.9), size=230, col=(120, 230, 255), rot=6)
        if t > tf:   # one last fry behind his ear
            pass
        put(w, rrect(34, 200, 10, (255, 214, 90), angle=-20, bevel=9), 900 + 175, 2780 - 1190 * 0.95 - 220 * math.sin(u * math.pi) + 0, s=0.95, shadow=False)
    draw_twirl(w, t, 330, 2800, 0.5, 'laugh')
    c = camlerp(t, [(te - 0.12, 860, 2350, 1.15), (tst, 860, 2350, 1.2), (tst + 0.25, 860, 1950, 1.05), (BOUNDS[17], 860, 1950, 1.1)])
    return cam(w, *c), {}


@lru_cache(maxsize=1)
def dusk_bg():
    img = bg_snow(True, 'dusk').copy()
    return img


def S18(t):
    tp, tb, ts, tl, to = wt(18, 'played'), wt(18, 'ball'), wt(18, 'street'), wt(18, 'lamps'), wt(18, 'on')
    q = ease_io(p_(t, wt(18, 'until') - 0.2, 0.8))
    w = snowy() if q <= 0 else Image.blend(bg_snow(), dusk_bg(), q)
    w = snowfall(w.copy(), t)
    on = t > tl
    for x in (150, 1470):
        put(w, lamp_post(on), x, 2560, s=0.85, shadow=False)
        if on:
            halo(w, x, 2560 - 1200 * 0.85, 330, 0.9)
    draw_beige(w, t, 1260, 2760, 0.7, 'laugh', (120, 100), color=1, hop=40 * abs(math.sin(t * 6)))
    draw_finn(w, t, 380, 2780, 0.8, 'giggle', (110, 130), hop=40 * abs(math.sin(t * 6 + 1)))
    folk_sq(w, t, 820, 2560, 0.5, 'baker', 'laugh', 0, 30 * abs(math.sin(t * 6 + 2)))
    draw_twirl(w, t, 810, 2830, 0.36, 'cheer')
    ph = (t * 0.75) % 2
    u = ph if ph < 1 else 2 - ph
    put(w, ball(), lerp(560, 1060, u), 1980 - 480 * math.sin(u * math.pi), s=0.6, ang=t * 200, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[17], 820, 1980, 1.08), (BOUNDS[18], 820, 1930, 1.0)])
    return cam(w, *c), {}


@lru_cache(maxsize=2)
def sleepy_baby():
    c = baby('happy').copy()
    paste(c, rrect(200, 80, 30, (250, 210, 175), bevel=6, spec=0.0), 200, 160)
    paste(c, rrect(110, 70, 26, (250, 210, 175), bevel=6, spec=0.0), 200, 232)
    for sd in (-1, 1):
        paste(c, custom(56, 30, lambda d, s: d.arc([0, -22 * s, 56 * s, 28 * s], 20, 160, fill=255, width=int(8 * s)), INK, flat_=True), 200 + sd * 60, 166)
    paste(c, ellipse(32, 28, MOUTH, bevel=6), 200, 232)
    return c


def S19(t):
    w = bg_bedroom(False).copy()
    tn, tr, tb, tf, ta, t4 = wt(19, 'Now'), wt(19, 'reads'), wt(19, 'babies'), wt(19, 'fall'), wt(19, 'asleep'), wt(19, 'four')
    draw_beige(w, t, 810, 2580, 0.82, 'happy' if t < tr else 'laugh', book='open', color=1)
    if t > tr:
        blah(w, t, 950, 1500, 1, 0.8, 4, 600, ('carpet', 'sheep', 'carpet', 'moon'))
    for k, x in enumerate((230, 620, 1010, 1400)):
        sl = t > ta + k * 0.13
        ground_shadow(w, x, 2850, 300, 40)
        put(w, sleepy_baby() if sl else baby('happy'), x, 2850 - (0 if sl else 26 * abs(math.sin(t * 6 + k))), s=0.95, ang=(10 if k % 2 else -10) * p_(t, ta + k * 0.13, 0.3), shadow=False)
        if sl:
            zzz(w, t + k * 0.3, x + 90, 2420, 0.75)
    c = camlerp(t, [(BOUNDS[18], 810, 1800, 1.2), (tb, 810, 1850, 1.0), (tf, 810, 2250, 1.0), (BOUNDS[19], 810, 2330, 1.05)])
    return cam(w, *c), {}


def S20(t): return tside(t, ls(20), 'cheer', bg='bedroom')


def S21(t):
    w = bg_home().copy()
    tm, tb, tg, tl, te = wt(21, 'morning'), wt(21, 'baby'), wt(21, 'got'), wt(21, 'little'), wt(21, 'excited')
    put(w, rrect(620, 200, 60, (250, 200, 220), bevel=40, spec=0.5), 860, 2830, s=1.0)
    e = p_(t, tg - 0.3, te - tg + 0.3)
    draw_finn(w, t, 270, 2830, 0.78, 'happy' if t < te else 'shock')
    draw_twirl(w, t, 1420, 2820, 0.5, 'happy' if t < te else 'shock')
    hop = (60 + 260 * e) * abs(math.sin(t * (6 + 3 * e)))
    jig = 14 * e * math.sin(t * 40)
    put(w, baby('happy'), 860 + jig, 2790 - hop, s=1.55, ang=6 * e * math.sin(t * 33), sx=1 + 0.05 * e * math.sin(t * 30))
    if t > te:
        gasp(w, t, te, 860, 1500, 'WHEEE!', 190)
    c = camlerp(t, [(BOUNDS[20], 850, 2050, 1.05), (tb, 860, 2150, 1.2), (te, 860, 2100, 1.25), (BOUNDS[21], 860, 2100, 1.4)])
    return cam(w, *c, shake=0.25 * e, t=t), {}


def S22(t):
    w = bg_home().copy()
    ti, tt, tu, tp = wt(22, 'in'), wt(22, 'turns'), wt(22, 'into'), wt(22, 'popcorn')
    t0 = tp - 0.02
    put(w, rrect(620, 200, 60, (250, 200, 220), bevel=40, spec=0.5), 860, 2830, s=1.0)
    draw_finn(w, t, 270, 2830, 0.78, 'shock', (60, 60) if t > t0 else (8, 8))
    draw_twirl(w, t, 1420, 2820, 0.5, 'shock')
    if t < t0:
        q = p_(t, tt - 0.4, t0 - tt + 0.4)
        put(w, baby('happy'), 860 + 16 * math.sin(t * 45), 2790 - 60 * q, s=1.55 * (1 + 0.28 * q), sx=1 + 0.06 * math.sin(t * 38), ang=5 * math.sin(t * 40))
    else:
        u = t - t0
        put(w, popcorn('laugh'), 860, 2790 - 300 * math.sin(clamp01(u / 0.6) * math.pi), s=1.15 * ease_out_back(p_(t, t0, 0.25)), sx=1 + 0.2 * boing(t, t0 + 0.55), sy=1 - 0.2 * boing(t, t0 + 0.55))
        flyers(w, [kernel()] * 26, 860, 2350, t, t0, spread=1100, up=2000, seed=7, s=1.1)
        poof(w, 860, 2400, p_(t, t0, 0.4), size=1.2)
        big_word(w, 'POP!', 860, 1550, p_(t, t0, 1.1), size=300, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[21], 860, 2150, 1.35), (t0, 860, 2150, 1.45), (t0 + 0.2, 850, 2300, 1.05), (BOUNDS[22], 860, 2360, 1.15)])
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return cam(w, *c, shake=0.6 if 0 < t - t0 < 0.3 else 0.1, t=t), fx


def CARD(t): return tcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def pl(tt, g=0.5): a(tt, 'pop', g); a(tt, 'boom', g * 0.45, 0.12)
    def un(tt, g=0.5): a(tt, 'pop', g); a(tt, 'sparkle', g * 0.7, 0.05)
    a(wt(1, 'Madame'), 'stinger', 0.25); pl(wt(1, 'tiny'), 0.5)
    pl(wt(2, 'potato')); a(wt(2, 'laugh'), 'tickle', 0.35); un(wt(2, 'back'), 0.5)
    a(wt(3, 'silliest'), 'tickle', 0.4); a(wt(3, 'pants'), 'pop', 0.5); a(wt(3, 'head'), 'trombone', 0.25, 0.3)
    a(ls(4), 'trombone', 0.28, 0.2)
    a(wt(5, 'rolled'), 'rolling', 0.4); a(wt(5, 'stopped'), 'wind', 0.25)
    for k in range(3): pl(wt(6, 'plop') + k * 0.14, 0.55)
    a(wt(6, 'plop'), 'rumble', 0.3)
    a(wt(7, 'grabbed'), 'whoosh', 0.5, -0.05); a(wt(7, 'tiny'), 'tickle', 0.15); a(wt(7, 'fell'), 'sparkle', 0.3)
    a(wt(8, 'ball'), 'pop', 0.2); a(wt(8, 'face'), 'wind', 0.3)
    a(wt(9, 'stopped'), 'pop', 0.25)
    for k in range(3): a(BOUNDS[9] + 0.25 + k * 0.75, 'pop', 0.25)
    a(wt(11, 'Nobody'), 'wind', 0.25); pl(wt(11, 'turned'), 0.4)
    a(wt(12, 'face'), 'sparkle', 0.4); a(wt(12, 'hat'), 'sparkle', 0.4); a(wt(12, 'hat', 1), 'pop', 0.35)
    a(wt(13, 'me'), 'sparkle', 0.3); a(wt(13, 'late'), 'sparkle', 0.35, 0.1)
    a(wt(14, 'wobbled'), 'tickle', 0.2)
    for k in range(3): a(wt(14, 'laughed') + k * 0.42, 'trombone', 0.22); a(wt(14, 'laughed') + k * 0.42, 'pop', 0.4)
    a(wt(14, 'laughed'), 'tickle', 0.4)
    a(wt(15, 'giggle'), 'tickle', 0.4); un(wt(15, 'Pop'), 0.6); a(wt(15, 'Pop'), 'cheer', 0.35, 0.1)
    for i in (16, 20):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    for k in range(3): un(wt(17, 'Pop') + 0.05 + k * 0.16, 0.45)
    un(wt(17, 'Pop', 1) + 0.08, 0.6); un(wt(17, 'stopped'), 0.6); a(wt(17, 'stopped'), 'cheer', 0.35, 0.1)
    for k in range(3): a(wt(18, 'played') + k * 0.7, 'pop', 0.3)
    a(wt(18, 'lamps'), 'flash', 0.2); a(wt(18, 'lamps'), 'sparkle', 0.35)
    for k in range(4): a(wt(19, 'asleep') + k * 0.13, 'pop', 0.22)
    for k in range(6): a(wt(21, 'got') + k * 0.22, 'pop', 0.2 + 0.03 * k)
    a(wt(21, 'excited'), 'tickle', 0.4); a(wt(22, 'turns'), 'rumble', 0.3)
    a(wt(22, 'popcorn'), 'boom', 0.55); 
    for k in range(9): a(wt(22, 'popcorn') + k * 0.09, 'pop', 0.45)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
