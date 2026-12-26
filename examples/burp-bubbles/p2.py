"""Part two: Madame Needle's story, and the whole town floats with her."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from blib import *


def needle_in_bubble(w, t, x, y, s, face='laugh', hat=True, k=0):
    """Needle floating inside a bubble; (x, y) = bubble centre."""
    yb = y + 1100 * s
    draw_needle(w, t, x, yb, s, face, (120, 120), umb=None, hat=hat, shadow=False)
    bub(w, x, y - 100 * s, 1500 * s, wob=k, t=t)


def folk_in_bubble(w, t, kind, x, y, s, k=0):
    spr = folk_spr(kind)
    put(w, spr, x, y + spr.size[1] * s * 0.5, s=s, shadow=False, ang=8 * math.sin(t * 1.5 + k))
    bub(w, x, y, spr.size[1] * s * 0.62, wob=k, t=t)


def S1(t):
    w = snowy(t)
    tla, tma, tco, tfi = wt(1, 'Last'), wt(1, 'Madame'), wt(1, 'cork'), wt(1, 'Fizz')
    draw_needle(w, t, 500, GY, 0.85, 'frown', point=t > tma)
    x0 = 1150
    hx, hy = draw_fizz(w, t, x0, GY, 0.7, 'shock' if t > tco else 'happy', cap=False, cork=t > tco + 0.05)
    if t < tco + 0.05:
        u = ease_in(p_(t, tco - 0.3, 0.35))
        put(w, rrect(130, 120, 30, (196, 150, 100), bevel=30, spec=0.4), lerp(x0 - 300, x0, u), lerp(hy - 300, hy + 40, u), s=0.7, shadow=False, anchor='c')
    else:
        poof(w, x0, hy, p_(t, tco + 0.05, 0.5), size=0.4, seed=1)
    c = camlerp(t, [(0, 810, 1950, 1.0), (tma, 750, 1950, 1.0), (tco, x0, 2300, 1.6), (BOUNDS[1], x0, 2350, 1.75)])
    img = cam(w, *c, shake=0.2 if 0 < t - tco < 0.3 else 0, t=t)
    return sepia(img) if t < tco - 0.4 else img, {}


def S2(t):
    w = snowy(t)
    tso, tfi, tsa = wt(2, 'soda'), wt(2, 'fizz'), wt(2, 'sad')
    draw_fizz(w, t, 810, GY, 0.9, 'flat', cap=False, cork=True, sy=0.97 + 0.02 * math.sin(t * 2), ang=-4 * p_(t, tsa, 0.5))
    if t > tfi:
        for k in range(3):
            pt = tfi + 0.25 * k
            put(w, ellipse(30, 30, (220, 255, 230), bevel=6, spec=1.0), 810 + (k - 1) * 60, GY - 300 + 100 * p_(t, pt, 0.5), s=1, shadow=False, anchor='c', alpha=1 - p_(t, pt, 0.5))
    img = cam(w, 810, 2350, 1.5 + 0.3 * p_(t, tso, 3.0))
    return desat(img, 0.45 * p_(t, tsa, 0.5)), {}


def S3(t): return fside(t, ls(3), 'flat', bg='snow', pop=False, cork=True)


def S4(t):
    w = bg_home().copy()
    tp = [wt(4, 'pulled', k) for k in range(2)] + [wt(4, 'pulled', 2)]
    tp0 = wt(4, 'pulled')
    tpu = [wt(4, 'pulled', 0), wt(4, 'pulled', 1), wt(4, 'pulled', 2)]
    tte, tno = wt(4, 'teeth'), wt(4, 'nope')
    first_pull = ls(4) + 0.2
    who = 0 if t < tpu[0] - 0.2 else (1 if t < tpu[1] + 0.8 else 2)
    if t < tpu[0] - 0.2:
        who = 0
    elif t < tpu[1] - 0.2:
        who = 0
    elif t < tpu[2] - 0.6:
        who = 1
    else:
        who = 2
    tug = 18 * math.sin(t * 22)
    draw_fizz(w, t, 1000, GY, 0.75, 'shock', cap=False, cork=True, ang=-6 + 0.3 * tug)
    if who == 0:
        draw_ben(w, t, 560 + tug, GY, 0.9, 'determined', (110, 110), tilt=-6)
    elif who == 1:
        folk_n(w, t, 540 + tug, GY, 0.9, 'dad', 'shock', ang=-6)
    else:
        folk_n(w, t, 560 + tug, GY, 0.9, 'mayor', 'shock', ang=-8)
        if t > tte:
            put(w, rrect(60, 30, 14, (255, 255, 255), bevel=6), 880, GY - 1000, s=1, shadow=False, anchor='c')
    if t > tno:
        big_word(w, 'nope', 810, 1500, p_(t, tno, 0.7), size=200, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[3], 800, 2100, 1.15), (tpu[1], 780, 2050, 1.15), (tpu[2], 780, 2000, 1.15), (tno, 810, 1900, 1.0), (BOUNDS[4], 810, 1900, 1.0)])
    return cam(w, *c, shake=0.08, t=t), {}


def S5(t):
    w = snowy(t)
    tfo, ttr, tpo, tho, tpi, tca = wt(5, 'followed'), wt(5, 'trail'), wt(5, 'popped'), wt(5, 'house'), wt(5, 'pins'), wt(5, 'cactus')
    for k in range(14):
        x = 120 + k * 110
        put(w, ellipse(46, 18, (180, 225, 255), bevel=6, spec=1.0), x, GY + 40 - 10 * (k % 2), s=1, shadow=False, anchor='c')
    if t > tho - 0.3:
        put(w, pin_house(), 1250, GY - 20, s=1.0 * ease_out_back(p_(t, tho - 0.3, 0.5)) + 0.001)
    bx = lerp(420, 760, ease_io(p_(t, tfo, ls(6) - tfo - 1.5)))
    draw_ben(w, t, bx, GY + 40, 0.8, 'shock' if t > tho else 'happy', (8, 8), hop=40 * abs(math.sin(t * 7)) if t < tho else 0)
    c = camlerp(t, [(BOUNDS[4], 600, 2000, 1.0), (ttr, 600, 2300, 1.3), (tpo, 700, 2350, 1.4), (tho, 1000, 1950, 1.0), (tpi, 1150, 1900, 1.2), (tca, 1150, 1900, 1.1), (BOUNDS[5], 1100, 1900, 1.05)])
    return cam(w, *c), {}


@lru_cache(maxsize=1)
def pin_room():
    img = gray_room().copy()
    d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for k in range(70):
        x, y = rnd.uniform(40, W - 40), rnd.uniform(300, 1900)
        a = rnd.uniform(0, 2 * math.pi)
        x1, y1 = x + math.cos(a) * 60, y + math.sin(a) * 60
        d.line([(x, y), (x1, y1)], fill=(215, 220, 230, 255), width=7)
        d.ellipse([x1 - 13, y1 - 13, x1 + 13, y1 + 13], fill=((255, 214, 60), (90, 200, 255), (255, 120, 150))[k % 3] + (255,))
    return img


def S6(t):
    w = pin_room().copy()
    tin, tqu, tpo = wt(6, 'Inside'), wt(6, 'quiet'), wt(6, 'pointy')
    bx = lerp(400, 760, ease_io(p_(t, tin, 2.5)))
    draw_ben(w, t, bx, GY, 0.85, 'shock' if t > tpo else 'happy', (40, 40), hop=30 * abs(math.sin(t * 4)) * (t < tpo))
    if t > tpo:
        sparkles(w, 810, 1200, p_(t, tpo, 0.8), spread=500, seed=6, n=8, size=0.9)
    c = camlerp(t, [(BOUNDS[5], 700, 2050, 1.1), (tqu, 700, 2100, 1.25), (tpo, 810, 1700, 1.0), (BOUNDS[6], 810, 1650, 1.0)])
    img = cam(w, *c)
    return vig(img, 0.3), {}


def S7(t):
    w = pin_room().copy()
    twa, tph, tgi, tfl, tbu = wt(7, 'wall'), wt(7, 'photo'), wt(7, 'girl'), wt(7, 'floating'), wt(7, 'bubble')
    put(w, girl_photo(), 810, 1700, s=1.2)
    if t < tph:
        draw_ben(w, t, 300, GY, 0.85, 'happy', (8, 8))
    if t > tbu:
        sparkles(w, 810, 1250, p_(t, tbu, 0.8), spread=320, seed=7, n=7, size=0.9)
    c = camlerp(t, [(BOUNDS[6], 600, 2000, 1.0), (twa, 700, 1700, 1.0), (tph, 810, 1500, 1.5), (tgi, 810, 1450, 1.9), (BOUNDS[7], 810, 1450, 2.0)])
    return vig(cam(w, *c), 0.25), {}


def S8(t):
    tme, tsa, tpi, tbu = wt(8, 'me'), wt(8, 'said'), wt(8, 'piano'), wt(8, 'burped')
    if t < tpi - 0.2:
        w = pin_room().copy()
        hx, hy = draw_needle(w, t, 810, GY, 0.95, 'soft' if t > tsa else 'talk', umb=None)
        img = cam(w, 810, hy + 280, 1.6)
        return vig(img, 0.3), {}
    w = bg_home(False).copy()
    put(w, piano(), 900, GY, s=1.2)
    hx, hy = folk_n(w, t, 810, GY - 200, 0.7, 1, 'shock' if t > tbu else 'happy')
    burp_bubble(w, t, hx + 120, hy + 160, tbu, r=150, rise=300, seed=8)
    for k in range(5):
        folk_n(w, t, 150 + k * 330, GY + 380, 0.5, ['mom', 'dad', 'baker', 'teacher', 'mayor'][k], 'happy', flip=False)
    img = cam(w, 810, 2000, 1.1)
    return sepia(img), {}


def S9(t):
    w = bg_home(True).copy()
    tca, twi, tla, tno, tdo = wt(9, 'carried'), wt(9, 'window'), wt(9, 'laughed'), wt(9, 'nobody'), wt(9, 'down')
    u = ease_io(p_(t, tca, 1.8))
    gx, gy = lerp(810, 1250, u), lerp(1900, 900, u)
    if t < tno:
        for k in range(5):
            folk_n(w, t, 150 + k * 330, GY + 380, 0.5, ['mom', 'dad', 'baker', 'teacher', 'mayor'][k], 'happy', hop=40 * abs(math.sin(t * 8 + k)) if t > tla else 0)
        folk_in_bubble(w, t, 1, gx, gy, 0.42)
        c = camlerp(t, [(BOUNDS[8], 900, 1900, 1.0), (twi, 1150, 1400, 1.2), (tla, 810, 1900, 1.0), (BOUNDS[9], 810, 1900, 1.0)])
        img = cam(w, *c)
        if t > tla:
            big_word(img, 'ha ha', 540, 600, p_(t, tla, 0.6), size=150, col=(255, 240, 200), rot=-6)
    else:
        w = bg_night().copy()
        put(w, tree(2), 810, GY, s=2.4)
        folk_in_bubble(w, t, 1, 900, 1300 + 20 * math.sin(t), 0.35)
        img = cam(w, 860, 1500 + 200 * p_(t, tno, 2.0), 1.3)
        img = desat(img, 0.4)
    return sepia(img), {}


def S10(t):
    w = pin_room().copy()
    tno, tbu, tmi = wt(10, 'now'), wt(10, 'bubbles'), wt(10, 'mine')
    hx, hy = draw_needle(w, t, 810, GY, 0.95, 'cry' if t > tmi else 'soft', umb=None)
    img = cam(w, 810, hy + 260, 1.7 + 0.15 * p_(t, tno, 3.0))
    return vig(desat(img, 0.25), 0.35), {}


def S11(t):
    w = pin_room().copy()
    tma, tne, tfl = wt(11, 'mad'), wt(11, 'needed'), wt(11, 'float')
    hx, hy = draw_ben(w, t, 700, GY, 1.0, 'soft' if t < tne else 'happy', (8, 8))
    draw_needle(w, t, 1280, GY, 0.72, 'soft', umb=None)
    if t > tfl:
        hearts(w, 900, hy - 100, p_(t, tfl, 1.2), n=4, seed=11, size=0.9)
    c = camlerp(t, [(BOUNDS[10], 700, hy + 350, 1.6), (tne, 850, hy + 300, 1.3), (BOUNDS[11], 900, hy + 350, 1.2)])
    return cam(w, *c), {'warm': p_(t, tma, 1.0)}


def lineup(w, t, tdr=None, yb=GY, cheer=False):
    kinds = ['baker', 'mom', 'mayor', 'dad', 0, 'grandma', 'teacher']
    xs = [150, 380, 600, 1020, 1240, 1460, 810]
    out = []
    for k, (kd, x) in enumerate(zip(kinds, xs)):
        if kd == 'teacher':
            continue
        hx, hy = folk_n(w, t, x, yb, 0.5 if kd != 0 else 0.45, kd, 'happy', hop=30 * abs(math.sin(t * 6 + k)) if cheer else 0)
        drink = bool(tdr) and t > tdr + 0.1 * k
        put(w, lemonade(), x + (70 if drink else 130), hy + (330 if drink else 560), s=0.6, shadow=False, ang=(-40 if drink else 0))
        out.append((hx, hy))
    return out


def S12(t):
    w = snowy(t)
    tas, tto, tfi, tle = wt(12, 'asked'), wt(12, 'town'), wt(12, 'fizziest'), wt(12, 'lemonade')
    lineup(w, t)
    draw_ben(w, t, 810, GY + 60, 0.6, 'happy', (150, 8))
    if t > tfi:
        sparkles(w, 810, 2150, p_(t, tfi, 1.0), spread=700, seed=12, n=12, size=0.9)
    c = camlerp(t, [(BOUNDS[11], 810, 2300, 1.4), (tto, 810, 2050, 1.0), (tle, 810, 2150, 1.15), (BOUNDS[12], 810, 2150, 1.2)])
    return cam(w, *c), {}


def S13(t):
    w = snowy(t)
    tbu, tto, tsk, tbb = wt(13, 'burped'), wt(13, 'together'), wt(13, 'sky'), wt(13, 'bubbles')
    heads = lineup(w, t, tdr=ls(13) - 0.1, cheer=t > tsk)
    draw_ben(w, t, 810, GY + 60, 0.6, 'happy', (150, 150) if t > tbu else (8, 8))
    for k, (hx, hy) in enumerate(heads + [(810, GY - 500)]):
        for j in range(3):
            burp_bubble(w, t, hx, hy + 120, tbu + 0.05 * k + 0.5 * j, r=90 + 30 * ((k + j) % 3), rise=1400, dur=2.5, dx=((k + j) % 3 - 1) * 150, seed=k * 3 + j)
    if t > tsk:
        bubble_cloud(w, t, n=14, seed=13, ylo=300, yhi=1600, rmin=60, rmax=160, rise=80)
    c = camlerp(t, [(BOUNDS[12], 810, 2100, 1.05), (tbu, 810, 2000, 1.0), (tsk, 810, 1500, 1.0), (BOUNDS[13], 810, 1450, 1.0)])
    return cam(w, *c), ({'confetti': tsk} if t > tsk else {})


def S14(t):
    w = snowy(t)
    ttu, tru, the, the2, tbu = wt(14, 'tummy'), wt(14, 'rumbled'), wt(14, 'held'), wt(14, 'held', 1), wt(14, 'burped')
    face = 'shock' if t > tru else 'frown'
    if t > the:
        face = 'puff'
    if t > tbu:
        face = 'shock'
    hx, hy = draw_needle(w, t, 810, GY, 0.95, face, umb='hold')
    burp_bubble(w, t, hx + 160, hy + 200, tbu, r=200, rise=200, seed=14)
    c = camlerp(t, [(BOUNDS[13], 810, 1950, 1.0), (ttu, 810, 2000, 1.1), (the, 810, hy + 280, 1.7), (tbu, 860, hy + 200, 1.4), (BOUNDS[14], 860, hy + 150, 1.35)])
    return cam(w, *c, shake=0.15 if (0 < t - tru < 0.5) or (the2 < t < tbu) else 0, t=t), {}


def S15(t):
    w = snowy(t)
    tup, tth, tto, tfl, tne = wt(15, 'Up'), wt(15, 'this'), wt(15, 'town'), wt(15, 'floated'), wt(15, 'next')
    rise = 1300 * ease_io(p_(t, tup, 2.0))
    needle_in_bubble(w, t, 810, GY - 600 - rise, 0.42, 'shock' if t < tth else 'laugh')
    others = [('mom', 300), ('baker', 1330), (0, 520), ('mayor', 1120), ('dad', 180), ('grandma', 1460)]
    for k, (kd, x) in enumerate(others):
        tk = tfl + 0.15 * k - 0.6
        if t < tk:
            continue
        y = lerp(GY - 300, GY - 1500 - 250 * (k % 2), ease_io(p_(t, tk, 1.6)))
        folk_in_bubble(w, t, kd, x, y, 0.32, k)
    c = camlerp(t, [(BOUNDS[14], 810, 2100, 1.0), (tup + 1.0, 810, 1600, 1.0), (tne, 810, 1500, 1.0), (BOUNDS[15], 810, 1450, 1.0)])
    return cam(w, *c), {}


def S16(t):
    w = snowy(t)
    tla, tha, tfe, tco, tpo, tfi = wt(16, 'laughed'), wt(16, 'hat'), wt(16, 'fell'), wt(16, 'cork'), wt(16, 'popped'), wt(16, 'Fizz')
    if t < tco - 0.3:
        hatoff = t > tfe
        needle_in_bubble(w, t, 810, 1500, 0.55, 'laugh', hat=not hatoff)
        if hatoff:
            u = p_(t, tfe, 0.9)
            put(w, pin_hat(), 810 + 200 * u, 1500 - 900 * 0.55 + 1500 * ease_in(u), s=0.55, ang=u * 300, shadow=False, anchor='c')
        c = camlerp(t, [(BOUNDS[15], 810, 1500, 1.3), (tha, 810, 1300, 1.4), (tfe, 810, 1550, 1.1), (BOUNDS[16], 810, 1550, 1.1)])
        return cam(w, *c, shake=0.06, t=t), {}
    x0 = 810
    hx, hy = draw_fizz(w, t, x0, GY, 0.8, 'cheer' if t > tpo else 'shock', cap=False, cork=t < tpo)
    if t > tpo:
        u = p_(t, tpo, 0.8)
        put(w, rrect(130, 120, 30, (196, 150, 100), bevel=30, spec=0.4), x0 + 250 * u, hy - 1300 * ease_out(u), s=0.8, ang=u * 700, shadow=False, anchor='c')
        poof(w, x0, hy, p_(t, tpo, 0.5), size=0.5, seed=16)
        for k in range(6):
            burp_bubble(w, t, x0 + (k - 2.5) * 60, hy, tpo + 0.1 * k, r=70 + 20 * (k % 3), rise=900, dx=(k - 2.5) * 140, seed=k)
    c = camlerp(t, [(tco - 0.3, x0, 2350, 1.6), (tpo, x0, 2300, 1.5), (BOUNDS[16], x0, 2000, 1.1)])
    return cam(w, *c, shake=0.2 if 0 < t - tpo < 0.3 else 0, t=t), ({'confetti': tpo} if t > tpo else {})


def S17(t): return fside(t, ls(17), 'cheer', bg='snow')


def S18(t):
    w = snowy(t)
    tpl, tpi, tsu, tin, thi = wt(18, 'plays'), wt(18, 'piano'), wt(18, 'Sunday'), wt(18, 'inside'), wt(18, 'high')
    bubble_cloud(w, t, n=8, seed=18, ylo=300, yhi=1500, rmin=50, rmax=110, rise=50)
    by = 1250 + 30 * math.sin(t * 1.2)
    put(w, piano(), 810, by + 330, s=0.5, shadow=False)
    draw_needle(w, t, 660, by + 330, 0.32, 'smile', (120, 120), umb=None, hat=False, shadow=False)
    bub(w, 760, by + 30, 420, t=t)
    if t > tpl:
        notes(w, 900, by - 100, t, tpl, seed=18, size=0.9, n=4)
    c = camlerp(t, [(BOUNDS[17], 780, 1500, 1.4), (tsu, 780, 1500, 1.4), (thi, 810, 1800, 1.0), (BOUNDS[18], 810, 1850, 1.0)])
    return cam(w, *c), {'warm': 0.6}


def S19(t): return fside(t, ls(19), 'cheer', bg='snow')


def S20(t):
    w = bg_bedroom(True).copy()
    tni, tba, tbu = wt(20, 'night'), wt(20, 'baby'), wt(20, 'burped')
    put(w, stroller(), 810, GY, s=1.2)
    by = GY - 400
    put(w, baby('happy'), 810, by, s=0.95, shadow=False)
    if t > tbu:
        poof(w, 810, by - 400, p_(t, tbu, 0.5), size=0.4, seed=20)
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.0), (tba, 810, 2150, 1.4), (tbu, 810, 2100, 1.5), (BOUNDS[20], 810, 2050, 1.5)])
    return cam(w, *c), {}


def S21(t):
    w = bg_bedroom(True).copy()
    tan, tbu, tsq = wt(21, 'And'), wt(21, 'bubble'), wt(21, 'square')
    put(w, stroller(), 810, GY, s=1.2)
    by = GY - 400
    put(w, baby('happy'), 810, by, s=0.95, shadow=False)
    burp_bubble(w, t, 810, by - 250, ls(21) - 0.3, r=230, rise=500, dur=2.2, square=True, seed=21)
    if t > tsq:
        qmark(w, 1250, 1200, 1.0, p_(t, tsq, 0.4))
    c = camlerp(t, [(BOUNDS[20], 810, 2050, 1.4), (tbu, 810, 1800, 1.3), (tsq, 810, 1700, 1.5), (BOUNDS[21], 810, 1700, 1.55)])
    img = cam(w, *c, shake=0.1 if 0 < t - tsq < 0.3 else 0, t=t)
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return img, fx


def CARD(t): return bcard(t, bg='snow')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def burp(tt, g=0.4): a(tt, 'tickle', g * 0.6); a(tt + 0.25, 'pop', g * 0.6); a(tt + 0.3, 'sparkle', g * 0.4)
    a(wt(1, 'cork'), 'pop', 0.45); a(wt(1, 'Fizz'), 'stinger', 0.3)
    a(wt(2, 'sad'), 'trombone', 0.3)
    a(ls(3), 'trombone', 0.25, 0.2)
    for k in range(3): a(wt(4, 'pulled', k), 'rolling', 0.3)
    a(wt(4, 'nope'), 'trombone', 0.35)
    a(wt(5, 'followed'), 'tick', 0.2); a(wt(5, 'house'), 'stinger', 0.3); a(wt(5, 'cactus'), 'sparkle', 0.3)
    a(wt(6, 'quiet'), 'wind', 0.25); a(wt(6, 'pointy'), 'sparkle', 0.35)
    a(wt(7, 'photo'), 'flash', 0.3); a(wt(7, 'bubble'), 'sparkle', 0.35)
    burp(wt(8, 'burped'))
    a(wt(9, 'carried'), 'whoosh', 0.35); a(wt(9, 'laughed'), 'cheer', 0.25); a(wt(9, 'nobody'), 'wind', 0.3)
    a(wt(11, 'float'), 'sparkle', 0.35)
    a(wt(12, 'fizziest'), 'sparkle', 0.4)
    a(ls(13), 'munch', 0.3)
    for k in range(6): a(wt(13, 'burped') + 0.08 * k, 'pop', 0.3)
    a(wt(13, 'sky'), 'cheer', 0.4)
    a(wt(14, 'rumbled'), 'rumble', 0.5); a(wt(14, 'held'), 'tick', 0.3); a(wt(14, 'held', 1), 'tick', 0.35); burp(wt(14, 'burped'), 0.55)
    a(wt(15, 'Up'), 'whoosh', 0.45); a(wt(15, 'floated'), 'cheer', 0.4)
    a(wt(16, 'laughed'), 'cheer', 0.3); a(wt(16, 'fell'), 'whoosh', 0.35); a(wt(16, 'popped'), 'pop', 0.6); a(wt(16, 'popped'), 'sparkle', 0.45)
    for i in (17, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i) + 0.15, 'pop', 0.35); a(ls(i) + 0.3, 'pop', 0.3); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(18, 'piano'), 'sparkle', 0.3)
    burp(wt(20, 'burped'), 0.4)
    a(wt(21, 'square'), 'stinger', 0.45); a(wt(21, 'square'), 'boom', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'pop', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
