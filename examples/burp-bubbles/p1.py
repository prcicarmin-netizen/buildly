"""Part one: when you burp, you blow a bubble."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from blib import *


def purple_head(spr, q, frac=0.28):
    """Tint the top part (the head) of a sprite purple."""
    if q <= 0:
        return spr
    c = spr.copy()
    h = int(c.size[1] * frac)
    top = c.crop((0, 0, c.size[0], h))
    col = Image.new('RGBA', top.size, (150, 70, 200, 255))
    mixed = Image.blend(top, col, 0.5 * q)
    mixed.putalpha(top.getchannel('A'))
    c.paste(mixed, (0, 0))
    return c


def S1(t):
    w = snowy(t)
    tbu, tbl, tbb = wt(1, 'burp'), wt(1, 'blow'), wt(1, 'bubble')
    put(w, snow_tree(1), 1250, GY, s=2.0)
    hx, hy = draw_ben(w, t, 760, GY, 0.9, 'shock' if tbu < t < tbl else 'happy', (40, 40) if t > tbb else (8, 8))
    burp_bubble(w, t, hx + 200, hy + 60, tbu, r=200, rise=420, dur=2.0, dx=200, seed=1)
    c = camlerp(t, [(0, 810, 2050, 1.1), (tbu, 760, 1950, 1.35), (tbb, 800, 1700, 1.05), (BOUNDS[1], 820, 1650, 1.0)])
    return cam(w, *c), {}


def S2(t):
    w = bg_home().copy()
    tb, tf, tti = wt(2, 'Ben'), wt(2, 'Fizz'), wt(2, 'tiniest')
    wave = (150 + 22 * math.sin(t * 10)) if tb - 0.3 <= t < tf - 0.2 else 8
    draw_ben(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tf - 0.35:
        hop = drop_in(t, tf, 0.35, 1500)
        draw_fizz(w, t, 1150, GY - 460, 0.55, 'cheer' if t > tf + 0.2 else 'shock', hop=hop, shadow=False)
        poof(w, 1150, GY - 500, p_(t, tf, 0.5), size=0.5, seed=2)
        if t > tti:
            burp_bubble(w, t, 1150, GY - 460 - 380, tti + 0.2, r=70, rise=400, seed=3)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tf - 0.3, 700, 1980, 1.2), (tf + 0.2, 900, 2100, 1.3), (tti, 1130, 2250, 1.9), (BOUNDS[2], 1140, 2250, 1.9)])
    return cam(w, *c), {}


def S3(t): return fside(t, ls(3), 'cheer')


def S4(t):
    w = bg_home().copy()
    tdi, tbu, tca, tha, taw = wt(4, 'dinner'), wt(4, 'burped'), wt(4, 'carried'), wt(4, 'hat'), wt(4, 'away')
    hx, hy = folk_n(w, t, 760, GY, 0.95, 'dad', 'shock' if tbu < t < tbu + 0.6 else 'happy')
    put(w, table_spr(1500), 810, GY + 60, s=1.0)
    put(w, platter(), 500, GY - 450, s=0.7, shadow=False)
    put(w, platter(), 1150, GY - 450, s=0.6, shadow=False)
    # the bubble blows out, swallows the hat and drifts away with it
    hat_y = hy + 40
    if t < tca:
        bb = burp_bubble(w, t, hx + 60, hy + 260, tbu, r=150, rise=200, dur=1.2, seed=4)
        put(w, hat(), hx, hat_y, s=0.7, shadow=False, anchor='b')
    else:
        u = ease_io(p_(t, tca, 1.6))
        bx, by = lerp(hx + 60, hx + 380, u), lerp(hy - 250, hy - 1300, u)
        hy2 = lerp(hat_y, by + 90, ease_out(p_(t, tca, 0.4)))
        hx2 = lerp(hx, bx, ease_out(p_(t, tca, 0.4)))
        put(w, hat(), hx2, hy2, s=0.7, shadow=False, anchor='b', ang=15 * math.sin(t * 3))
        bub(w, bx, by, 160 + 40 * ease_out(p_(t, tca, 0.4)), t=t)
    c = camlerp(t, [(BOUNDS[3], 810, 2150, 1.0), (tbu, hx, 2000, 1.25), (tca, hx + 100, 1800, 1.1), (taw, hx + 250, 1500, 1.0), (BOUNDS[4], hx + 300, 1400, 1.0)])
    return cam(w, *c), {}


def S5(t):
    w = bg_home().copy()
    tbu, tpo, tsi, tte = wt(5, 'burped'), wt(5, 'politely'), wt(5, 'size'), wt(5, 'teacup')
    hx, hy = folk_n(w, t, 700, GY, 0.95, 'grandma', 'happy')
    put(w, table_spr(900), 1150, GY + 60, s=1.0)
    put(w, teacup(), 1150, GY - 470, s=0.5, shadow=False)
    burp_bubble(w, t, hx + 40, hy + 280, tbu, r=46, rise=160, dur=2.2, dx=380, seed=5)
    if t > tpo:
        sparkles(w, hx + 200, hy + 150, p_(t, tpo, 0.8), spread=160, seed=6, n=4, size=0.6)
    c = camlerp(t, [(BOUNDS[4], 810, 2100, 1.05), (tbu, hx + 100, 2000, 1.4), (tsi, 1000, 2050, 1.6), (tte, 1080, 2150, 2.0), (BOUNDS[5], 1080, 2150, 2.0)])
    return cam(w, *c), {}


def S6(t):
    w = bg_home().copy()
    tdr, tju, tfa, tfl, tin, tbu = wt(6, 'drank'), wt(6, 'juice'), wt(6, 'fast'), wt(6, 'floated'), wt(6, 'inside'), wt(6, 'bubble')
    up = ease_io(p_(t, tfl, 2.2))
    hop = 1100 * up
    sx, syb = 810, GY
    hx, hy = folk_n(w, t, sx, syb, 0.75, 1, 'shock' if t > tfl else 'happy', hop=hop, ang=6 * math.sin(t * 2) * up)
    if t < tfl:
        a = -60 * ease_out(p_(t, tdr, 0.4)) * (1 if t < tfa + 0.4 else 0)
        put(w, juice_glass(), sx + 150, syb - 560, s=0.9, ang=a, shadow=False)
    else:
        put(w, juice_glass(), sx + 260, GY - 20, s=0.8, ang=90, shadow=True)
    if t > tfa:
        r = 560 * ease_out_back(p_(t, tfa + 0.15, 0.5))
        bub(w, sx, syb - hop - 520, max(30, r), t=t)
    draw_ben(w, t, 300, GY, 0.7, 'shock' if t > tfl else 'happy', (150, 150) if t > tfl else (8, 8))
    c = camlerp(t, [(BOUNDS[5], 810, 2200, 1.2), (tdr, 900, 2250, 1.5), (tfa, 810, 2150, 1.2), (tfl, 810, 2050, 1.0), (BOUNDS[6], 810, 1500, 1.0)])
    return cam(w, *c), {}


def S7(t):
    w = snowy(t)
    tso, tst, tbu, tfi, tta = wt(7, 'Soon'), wt(7, 'street'), wt(7, 'bubbles'), wt(7, 'fish'), wt(7, 'tank')
    bubble_cloud(w, t, n=10, seed=7, ylo=500, yhi=1800, rmin=50, rmax=130, rise=60)
    people = [('mom', 300, 1650), ('baker', 800, 1350), ('dog', 1300, 1750), ('mayor', 1050, 1950), (2, 520, 2100)]
    for k, (kd, x, y) in enumerate(people):
        tk = tso + 0.25 * k
        if t < tk:
            continue
        u = ease_out(p_(t, tk, 1.0))
        yy = lerp(GY, y, u) + 30 * math.sin(t * 2 + k)
        s = 0.42 if kd != 'dog' else 0.55
        spr = folk_spr(kd)
        put(w, spr, x, yy, s=s, shadow=False, ang=8 * math.sin(t * 1.5 + k))
        bub(w, x, yy - spr.size[1] * s * 0.5, spr.size[1] * s * 0.62, wob=k, t=t)
    c = camlerp(t, [(BOUNDS[6], 810, 2300, 1.2), (tst, 810, 1900, 1.0), (tfi, 810, 1750, 1.0), (BOUNDS[7], 810, 1700, 1.0)])
    img = cam(w, *c)
    if t > tfi - 0.1:
        q = p_(t, tfi - 0.1, 0.5)
        img = Image.blend(img, Image.new('RGBA', img.size, (40, 150, 230, 255)), 0.28 * q)
        for k in range(8):
            bx, by = 120 + k * 120, 1700 - ((t - tfi) * 300 + k * 140) % 1500
            d = ImageDraw.Draw(img)
            d.ellipse([bx - 16, by - 16, bx + 16, by + 16], outline=(230, 250, 255, 220), width=4)
    return img, {}


def S8(t): return fside(t, ls(8), 'cheer', bg='snow')


def S9(t):
    w = snowy(t)
    tpo = [wt(9, 'pop', k) for k in range(4)]
    tti = wt(9, 'tiny')
    pos = [(560, 1500, 150), (1100, 1300, 170), (400, 1100, 130), (1250, 1750, 150), (810, 900, 200)]
    for k, (x, y, r) in enumerate(pos):
        pt = tpo[min(k, 3)] + (0.15 if k == 4 else 0)
        if t < pt:
            bub(w, x + 30 * math.sin(t + k), y + 20 * math.sin(t * 1.3 + k), r, wob=k, t=t)
        else:
            popburst(w, x, y, p_(t, pt, 0.45), size=r / 150, seed=k)
    draw_ben(w, t, 810, GY, 0.85, 'shock' if t > tpo[0] else 'happy', (40, 40) if t > tpo[1] else (8, 8))
    for k in range(4):
        if t > tpo[k]:
            big_word(w, 'POP!' if k else 'pop', pos[k][0], pos[k][1], p_(t, tpo[k], 0.6), size=120 + 30 * k, col=(255, 230, 90), rot=(k - 1.5) * 8)
    c = camlerp(t, [(BOUNDS[8], 810, 1900, 1.0), (tti, 810, 1900, 1.0), (tpo[0], 600, 1700, 1.15), (tpo[1], 1000, 1600, 1.1), (tpo[3], 810, 1700, 1.0), (BOUNDS[9], 810, 1750, 1.0)])
    return cam(w, *c, shake=0.12 if any(0 < t - x < 0.2 for x in tpo) else 0, t=t), {}


def S10(t):
    w = snowy(t)
    tma, tha, tpi, tpo, tum = wt(10, 'Madame'), wt(10, 'hat'), wt(10, 'pins'), wt(10, 'pointiest'), wt(10, 'umbrella')
    hop = drop_in(t, tma, 0.35, 1800)
    hx, hy = draw_needle(w, t, 810, GY, 0.95, 'frown', hop=hop)
    if t > tma:
        poof(w, 810, GY - 40, p_(t, tma, 0.6), size=1.0, seed=10)
    if t > tpi:
        sparkles(w, hx, hy - 380, p_(t, tpi, 0.8), spread=260, seed=11, n=7, size=0.9)
    tip = (810 + 215 * 0.95, GY - (1260 + 470) * 0.95)
    if t > tpo:
        sparkles(w, tip[0], tip[1], p_(t, tpo, 0.7), spread=90, seed=12, n=5, size=0.8)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.0), (tma + 0.3, 810, 1900, 1.0), (tha, 810, hy - 50, 1.6), (tpi + 0.3, 810, hy - 150, 1.7), (tpo, tip[0] - 60, tip[1] + 250, 1.5), (BOUNDS[10], tip[0] - 60, tip[1] + 260, 1.55)])
    img = cam(w, *c, shake=0.25 if 0 < t - tma - 0.3 < 0.3 else 0, t=t)
    return vig(img, 0.3), {}


def S11(t):
    w = snowy(t)
    tpo, tev, tbu, tno, tbur, tEv = wt(11, 'popped'), wt(11, 'every'), wt(11, 'bubble'), wt(11, 'no'), wt(11, 'burping'), wt(11, 'Ever')
    ys = [(300, 1400, 150), (600, 1100, 120), (1000, 1300, 160), (1300, 1000, 130), (1450, 1500, 120)]
    for k, (x, y, r) in enumerate(ys):
        pt = tpo + 0.3 * k
        if t < pt:
            bub(w, x, y + 20 * math.sin(t + k), r, wob=k, t=t)
        else:
            popburst(w, x, y, p_(t, pt, 0.45), size=r / 150, seed=20 + k)
    jab = any(0 < t - (tpo + 0.3 * k) < 0.2 for k in range(5))
    hx, hy = draw_needle(w, t, 810, GY, 0.85, 'talk' if t > tno else 'frown', umb='jab' if jab else 'hold', point=t > tEv)
    c = camlerp(t, [(BOUNDS[10], 810, 1800, 1.0), (tpo + 1.4, 810, 1800, 1.0), (tno, 810, hy + 150, 1.5), (tEv, 810, hy + 120, 1.9), (BOUNDS[11], 810, hy + 120, 1.95)])
    return vig(cam(w, *c, shake=0.2 if 0 < t - tEv < 0.3 else 0, t=t), 0.3), {}


def S12(t): return fside(t, ls(12), 'flat', bg='snow', pop=False)


def S13(t):
    w = bg_home().copy()
    the, tbu, tch, tpu = wt(13, 'held'), wt(13, 'burp'), wt(13, 'cheeks'), wt(13, 'purple')
    spr = purple_head(adult('dad', False, 'happy' if t < the else 'shock'), ease_io(p_(t, tpu - 0.1, 0.6)))
    ground_shadow(w, 810, GY, 400, 60)
    b = 1 + 0.03 * math.sin(t * 9) * p_(t, the, 0.3)
    put(w, spr, 810, GY, s=1.0, sx=b, sy=2 - b, shadow=False)
    hy = GY - top_of(spr)
    FACES.append((810, hy + 0.2 * top_of(spr)))
    if t > the:
        for sd in (-1, 1):
            r = 38 + 16 * ease_out_back(p_(t, tbu, 0.4))
            put(w, ellipse(int(r * 2), int(r * 1.8), mixc((236, 178, 138), (150, 70, 200), 0.6 * p_(t, tpu - 0.1, 0.6)), bevel=20, spec=0.6), 810 + sd * 118, hy + 0.21 * top_of(spr) + 100, s=1.0, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[12], 810, 2100, 1.0), (the, 810, 2000, 1.3), (tch, 810, hy + 520, 2.0), (BOUNDS[13], 810, hy + 520, 2.1)])
    return cam(w, *c, shake=0.06 if t > tpu else 0, t=t), {}


def S14(t):
    w = bg_home().copy()
    the, tgl, tfo, tup = wt(14, 'held'), wt(14, 'glasses'), wt(14, 'fogged'), wt(14, 'up')
    spr = adult('grandma', False, 'happy' if t < the else 'shock')
    ground_shadow(w, 810, GY, 400, 60)
    b = 1 + 0.03 * math.sin(t * 9) * p_(t, the, 0.3)
    put(w, spr, 810, GY, s=1.0, sx=b, sy=2 - b, shadow=False)
    top = top_of(spr)
    hy = GY - top
    FACES.append((810, hy + 0.2 * top))
    ey = hy + 0.21 * top
    g = glasses_spr()
    put(w, g, 810, ey, s=1.0, shadow=False, anchor='c')
    if t > tfo:
        q = ease_out(p_(t, tfo, 0.7))
        for sd in (-1, 1):
            put(w, ellipse(110, 90, (245, 248, 255), bevel=10, spec=0.2), 810 + sd * 62, ey, s=1.0, shadow=False, anchor='c', alpha=0.85 * q)
        poof(w, 810, ey - 80, p_(t, tfo, 0.8), size=0.4, seed=14)
    c = camlerp(t, [(BOUNDS[13], 810, 2100, 1.0), (the, 810, 2000, 1.3), (tgl, 810, ey + 330, 2.0), (BOUNDS[14], 810, ey + 330, 2.2)])
    return cam(w, *c), {}


def S15(t):
    w = bg_home().copy()
    ttr, tst, tsh, tup = wt(15, 'tripped'), wt(15, 'stairs'), wt(15, 'shaken'), wt(15, 'up', end=True)
    put(w, stairs_spr(), 1100, GY, s=1.0)
    # Fizz bounces down the steps
    u = p_(t, ttr, 1.4)
    steps = [(1440, GY - 750), (1330, GY - 600), (1220, GY - 450), (1110, GY - 300), (1000, GY - 150), (760, GY)]
    if t < ttr:
        x, y, a = steps[0][0], steps[0][1], 0
    else:
        k = min(4, int(u * 5)); f = u * 5 - k
        (x0, y0), (x1, y1) = steps[k], steps[k + 1]
        x, y = lerp(x0, x1, f), lerp(y0, y1, f) - 120 * math.sin(f * math.pi)
        a = -u * 720
    shake = 0
    if t > tsh:
        x, y, a = 760, GY, 18 * math.sin(t * 40)
        shake = 1
    draw_fizz(w, t, x, y, 0.6, 'shock' if t > ttr else 'happy', ang=a, shadow=t > tsh)
    if t > tsh:
        for k in range(8):
            put(w, ellipse(26, 26, (220, 255, 230), bevel=6, spec=1.0), 760 + 120 * math.sin(t * 13 + k), GY - 300 - (k * 60 + t * 500) % 400, s=1, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[14], 1300, 2300, 1.3), (ttr, 1300, 2300, 1.3), (ttr + 1.0, 900, 2350, 1.3), (tsh, 760, 2450, 1.8), (BOUNDS[15], 760, 2450, 1.85)])
    return cam(w, *c, shake=0.15 if shake else 0, t=t), {}


def S16(t):
    w = bg_home().copy()
    tca, tfl, tou, tbi, tse = wt(16, 'cap'), wt(16, 'flew'), wt(16, 'out'), wt(16, 'biggest'), wt(16, 'seen')
    x, y = 810, GY
    if t > tbi:
        r = 900 * ease_out_back(p_(t, tbi - 0.2, 1.0))
        bub(w, x, y - 200 - r, max(60, r), t=t)
    draw_fizz(w, t, x, y, 0.6, 'cheer' if t > tou else 'shock', cap=t < tca, shadow=True)
    if t > tca:
        u = p_(t, tca, 0.8)
        put(w, bottle_cap(), x + 200 * u, y - 400 - 1400 * ease_out(u), s=1.0, ang=u * 900, shadow=False, anchor='c')
        poof(w, x, y - 400, p_(t, tca, 0.5), size=0.5, seed=16)
    c = camlerp(t, [(BOUNDS[15], 810, 2400, 1.7), (tca, 810, 2350, 1.6), (tfl, 810, 1900, 1.2), (tbi, 810, 1900, 1.0), (tse, 810, 1600, 1.0), (BOUNDS[16], 810, 1550, 1.0)])
    return cam(w, *c, shake=0.2 if 0 < t - tca < 0.3 else 0, t=t), ({'confetti': tbi} if t > tbi else {})


def S17(t): return fside(t, ls(17), 'cheer')


def family(w, t, x, yb, s, hop=0.0, happy=True, fizz_mood='cheer', cork=False):
    """Ben, Dad, Grandma, little sister and Fizz in a row."""
    f = 'happy' if happy else 'shock'
    folk_n(w, t, x - 430 * s, yb, 0.8 * s, 'dad', f, hop=hop)
    folk_n(w, t, x + 430 * s, yb, 0.8 * s, 'grandma', f, hop=hop)
    folk_n(w, t, x + 180 * s, yb, 0.62 * s, 1, f, hop=hop)
    draw_ben(w, t, x - 120 * s, yb, 0.75 * s, 'happy' if happy else 'shock', (150, 150) if happy else (40, 40), hop=hop)
    draw_fizz(w, t, x + 60 * s, yb - 0 * s, 0.36 * s, fizz_mood, cap=False, cork=cork, hop=hop)


def S18(t):
    w = snowy(t)
    tch, tfa, tfl, tup = wt(18, 'cheered'), wt(18, 'family'), wt(18, 'floated'), wt(18, 'up')
    hop = 1300 * ease_io(p_(t, tfl, 2.0))
    family(w, t, 810, GY - 100, 1.0, hop=hop + 100)
    bub(w, 810, GY - hop - 650, 820, t=t)
    folk_n(w, t, 150, GY, 0.5, 'mom', 'happy', hop=60 * abs(math.sin(t * 6)) if t > tch else 0)
    folk_n(w, t, 1480, GY, 0.5, 'baker', 'happy', hop=60 * abs(math.sin(t * 6 + 1)) if t > tch else 0)
    c = camlerp(t, [(BOUNDS[17], 810, 2000, 1.0), (tfl, 810, 1950, 1.0), (BOUNDS[18], 810, 1450, 1.0)])
    return cam(w, *c), ({'confetti': tch} if t > tch else {})


def S19(t):
    w = snowy(t)
    tre, tyo, tfu, tsa = wt(19, 'red'), wt(19, 'You'), wt(19, 'funny'), wt(19, 'said')
    hx, hy = draw_needle(w, t, 810, GY, 0.95, 'talk' if tyo < t < tsa + 0.3 else 'frown', (12, 60), red=ease_io(p_(t, tre - 0.1, 0.6)), point=t > tfu)
    bub(w, 810, 500, 420, t=t)
    c = camlerp(t, [(BOUNDS[18], 810, 1900, 1.0), (tre, 810, hy + 250, 1.6), (BOUNDS[19], 810, hy + 250, 1.7)])
    return vig(cam(w, *c, shake=0.2 if 0 < t - tre < 0.3 else 0, t=t), 0.3), {}


def S20(t):
    w = snowy(t)
    tpo, tum, tpu, tco, tfi = wt(20, 'popped'), wt(20, 'umbrella'), wt(20, 'pushed'), wt(20, 'cork'), wt(20, 'Fizz')
    # the family's bubble hangs low; the umbrella jabs it; they drop into the snow
    if t < tpo:
        hop = 300 + 30 * math.sin(t * 2)
    else:
        hop = 300 * (1 - ease_in(p_(t, tpo, 0.35)))
    sx = 1000
    if t < tpu:
        family(w, t, sx, GY, 0.7, hop=hop, happy=t < tpo)
        if t < tpo:
            bub(w, sx, GY - hop - 420, 560, t=t)
        else:
            popburst(w, sx, GY - 420, p_(t, tpo, 0.5), size=3.0, seed=40)
        draw_needle(w, t, 300, GY, 0.8, 'frown', umb='jab' if tpo - 0.3 < t < tpo + 0.5 else 'hold')
        c = camlerp(t, [(BOUNDS[19], 700, 1900, 1.0), (tpo, 700, 1900, 1.0), (tum, 800, 1950, 1.0), (BOUNDS[20], 800, 1950, 1.0)])
        img = cam(w, *c, shake=0.2 if 0 < t - tpo < 0.3 else 0, t=t)
    else:
        draw_needle(w, t, 520, GY, 0.85, 'frown', umb='hold', point=True)
        u = ease_in(p_(t, tco - 0.3, 0.4))
        x0 = 1150
        hx, hy = draw_fizz(w, t, x0, GY, 0.7, 'shock' if t > tco else 'happy', cap=False, cork=t > tco + 0.05)
        if t < tco + 0.05:
            put(w, rrect(130, 120, 30, (196, 150, 100), bevel=30, spec=0.4), lerp(x0 - 300, x0, u), lerp(hy - 300, hy + 40, u), s=0.7, shadow=False, anchor='c')
        else:
            poof(w, x0, hy, p_(t, tco + 0.05, 0.5), size=0.4, seed=41)
        c = camlerp(t, [(tpu, 850, 2100, 1.1), (tco, x0, 2300, 1.6), (BOUNDS[20], x0, 2350, 1.8)])
        img = cam(w, *c, shake=0.2 if 0 < t - tco < 0.3 else 0, t=t)
    return img, {}


def S21(t):
    w = snowy(t)
    tno, tca, tfi, tal = wt(21, 'Now'), wt(21, "can't"), wt(21, 'fizz'), wt(21, 'all')
    draw_fizz(w, t, 810, GY, 0.9, 'flat', cap=False, cork=True, sy=0.97 + 0.02 * math.sin(t * 2))
    img = cam(w, 810, 2350, 1.6 + 0.2 * p_(t, tno, 2.0))
    img = desat(img, 0.5 * p_(t, tno, 0.6))
    img = gloom(img, 0.3 * p_(t, tfi, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tal, 0.5)), fx


def CARD(t): return bcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def burp(tt, g=0.4): a(tt, 'tickle', g * 0.6); a(tt + 0.25, 'pop', g * 0.6); a(tt + 0.3, 'sparkle', g * 0.4)
    burp(wt(1, 'burp'))
    a(wt(2, 'Ben'), 'pop', 0.3); a(wt(2, 'Fizz'), 'whoosh', 0.35, -0.3); a(wt(2, 'Fizz'), 'pop', 0.5); a(wt(2, 'tiniest'), 'sparkle', 0.4)
    for i in (3, 8, 17):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i) + 0.15, 'pop', 0.35); a(ls(i) + 0.3, 'pop', 0.3); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i), 'sparkle', 0.4)
    a(ls(12), 'trombone', 0.3, 0.2)
    burp(wt(4, 'burped')); a(wt(4, 'carried'), 'whoosh', 0.35); a(wt(4, 'away'), 'sparkle', 0.3)
    burp(wt(5, 'burped'), 0.2); a(wt(5, 'teacup'), 'tick', 0.4)
    a(wt(6, 'drank'), 'munch', 0.3); burp(wt(6, 'fast')); a(wt(6, 'floated'), 'whoosh', 0.4); a(wt(6, 'floated'), 'stinger', 0.25)
    a(wt(7, 'Soon'), 'cheer', 0.3); a(wt(7, 'fish'), 'sparkle', 0.4)
    for k in range(4): a(wt(9, 'pop', k), 'pop', 0.45 + 0.05 * k)
    a(wt(9, 'pop', 3) + 0.15, 'pop', 0.4)
    a(wt(10, 'Madame'), 'boom', 0.45); a(wt(10, 'Madame'), 'stinger', 0.3); a(wt(10, 'pins'), 'sparkle', 0.4); a(wt(10, 'pointiest'), 'flash', 0.3)
    for k in range(5): a(wt(11, 'popped') + 0.3 * k, 'pop', 0.4)
    a(wt(11, 'Ever'), 'rumble', 0.4)
    a(wt(13, 'held'), 'tick', 0.3); a(wt(13, 'purple'), 'trombone', 0.3)
    a(wt(14, 'held'), 'tick', 0.3); a(wt(14, 'fogged'), 'poof', 0.35)
    for k in range(5): a(wt(15, 'tripped') + 0.28 * k, 'tick', 0.45)
    a(wt(15, 'shaken'), 'rolling', 0.4)
    a(wt(16, 'cap'), 'pop', 0.6); a(wt(16, 'cap'), 'whoosh', 0.4); a(wt(16, 'biggest'), 'sparkle', 0.5); a(wt(16, 'biggest'), 'cheer', 0.3)
    a(wt(18, 'cheered'), 'cheer', 0.45); a(wt(18, 'floated'), 'whoosh', 0.4)
    a(wt(19, 'red'), 'rumble', 0.35); a(wt(19, 'funny'), 'stinger', 0.3)
    a(wt(20, 'popped'), 'pop', 0.6); a(wt(20, 'popped') + 0.35, 'boom', 0.4); a(wt(20, 'cork'), 'pop', 0.45); a(wt(20, 'Fizz'), 'stinger', 0.4)
    a(wt(21, 'fizz'), 'trombone', 0.2)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'pop', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
