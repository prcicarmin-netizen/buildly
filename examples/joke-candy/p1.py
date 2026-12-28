"""Part one: when you tell a good joke, it rains candy."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from tlib import *


def kitchen(t):
    w = bg_home().copy()
    put(w, table_spr(1500), 810, GY + 60, s=1.0)
    return w


def talk_face(t, t0, t1, base='happy', talk='talk'):
    return talk if t0 <= t < t1 and int(t * 7) % 2 == 0 else base


def S1(t):
    w = snowy(t)
    tjo, tra, tca = wt(1, 'joke'), wt(1, 'rains'), wt(1, 'candy')
    candy_rain(w, t, tra - 0.1, 250, 1400, GY + 10, n=26, dur=1.8, seed=1, s=1.0, pile=20)
    face = 'cheer' if t > tca else talk_face(t, wt(1, 'tell'), tra, 'happy', 'talk')
    draw_toby(w, t, 810, GY, 0.95, face, (150, 150) if t > tca else (8, 8), hop=40 * abs(math.sin(t * 8)) if t > tca else 0)
    if t > tjo:
        big_word(w, 'Ha ha!', 1150, 1500, p_(t, tjo, 1.0), size=130, col=(255, 255, 255), rot=-8)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tjo, 810, 2000, 1.15), (tca, 810, 1850, 1.05), (BOUNDS[1], 810, 1850, 1.0)])
    return cam(w, *c), ({'confetti': tca} if t > tca else {})


def S2(t):
    w = snowy(t)
    tba, tra, tbr = wt(2, 'bad'), wt(2, 'rains'), wt(2, 'broccoli')
    hx, hy = 810, GY - TOBY_FACE * 0.95
    candy_rain(w, t, tbr - 0.05, 300, 1350, GY + 10, n=10, dur=1.2, seed=2, bro=True)
    face = 'shock' if t > tra else talk_face(t, ls(2), tba + 0.3, 'happy', 'talk')
    if t > tbr + 0.45:
        face = 'blank'
    draw_toby(w, t, 810, GY, 0.95, face, (40, 40) if t > tra else (8, 8))
    landed = one_drop(w, t, tbr - 0.45, 810, -300, hy - 330, broccoli(), s=0.75)
    if landed and t < tbr + 0.5:
        sparkles(w, 810, hy - 360, p_(t, tbr, 0.5), spread=160, seed=3, n=5, size=0.7)
    c = camlerp(t, [(BOUNDS[1], 810, 1900, 1.0), (tba, 810, 2000, 1.2), (tbr, 810, hy + 60, 1.6), (BOUNDS[2], 810, hy + 60, 1.7)])
    return cam(w, *c, shake=0.15 if 0 < t - tbr < 0.25 else 0, t=t), {}


def S3(t):
    w = bg_home().copy()
    tto, tsw, tti, tlo = wt(3, 'Toby'), wt(3, 'Swirl'), wt(3, 'tiniest'), wt(3, 'lollipop')
    wave = (150 + 22 * math.sin(t * 10)) if tto - 0.3 <= t < tsw - 0.2 else 8
    draw_toby(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tsw - 0.35:
        hop = drop_in(t, tsw, 0.35, 1500)
        draw_swirl(w, t, 1150, GY - 460, 0.6, 'cheer' if t > tsw + 0.2 else 'shock', hop=hop, shadow=False)
        poof(w, 1150, GY - 480, p_(t, tsw, 0.5), size=0.5, seed=4)
        if t > tti:
            sparkles(w, 1150, GY - 800, p_(t, tti, 0.8), spread=220, seed=5, n=6, size=0.7)
    c = camlerp(t, [(BOUNDS[2], 660, 1980, 1.15), (tsw - 0.3, 700, 1980, 1.2), (tsw + 0.2, 900, 2100, 1.3), (tti, 1140, 2250, 1.8), (BOUNDS[3], 1150, 2250, 1.85)])
    return cam(w, *c), {}


def S4(t): return sside(t, ls(4), 'cheer')


def S5(t):
    w = kitchen(t)
    tsl, tbu, tbd = wt(5, 'sleeping'), wt(5, 'bull'), wt(5, 'bulldozer')
    put(w, pancakes(), 1150, GY - 470, s=0.9, shadow=False)
    face = 'laugh' if t > tbd + 0.2 else ('happy' if t < ls(5) + 0.2 else 'sing' if int(t * 7) % 2 == 0 and t < tbd + 0.2 else 'happy')
    hx, hy = folk_n(w, t, 600, GY, 0.95, 'dad', face)
    if t > tsl:
        big_word(w, 'Zzz...', hx + 330, hy + 80, p_(t, tsl, 1.2), size=120, col=(200, 220, 255), rot=-6)
    if t > tbd:
        big_word(w, 'Bulldozer!', 810, hy - 150, p_(t, tbd, 1.3), size=150, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[4], 810, 2100, 1.0), (tsl, hx + 100, hy + 450, 1.45), (tbd, 810, hy + 400, 1.15), (BOUNDS[5], 810, hy + 400, 1.1)])
    return cam(w, *c), {}


def S6(t):
    w = kitchen(t)
    tje, tpa, tmo, tsn = wt(6, 'Jelly'), wt(6, 'pancakes'), wt(6, 'Mom'), wt(6, 'snorted')
    put(w, pancakes(), 1150, GY - 470, s=0.9, shadow=False)
    candy_rain(w, t, tje - 0.1, 950, 1350, GY - 560, n=22, kind='bean', dur=1.6, seed=6, s=1.0, pile=80)
    candy_rain(w, t, tje, 200, 1450, GY - 470, n=14, kind='bean', dur=1.6, seed=7, s=1.0)
    hx, hy = folk_n(w, t, 450, GY, 0.95, 'dad', 'laugh')
    mface = 'laugh' if t > tmo else 'happy'
    mx, my = folk_n(w, t, 800, GY, 0.95, 'mom', mface, hop=30 * abs(math.sin(t * 9)) if t > tsn else 0)
    if t > tsn:
        big_word(w, 'Snort!', mx + 80, my - 120, p_(t, tsn, 1.2), size=150, col=(255, 150, 190), rot=8)
        poof(w, mx, my + 330, p_(t, tsn, 0.5), size=0.35, seed=8)
    c = camlerp(t, [(BOUNDS[5], 1150, 2200, 1.4), (tpa, 1150, 2250, 1.6), (tmo, 800, 2050, 1.2), (tsn, mx, my + 300, 1.5), (BOUNDS[6], mx, my + 300, 1.55)])
    return cam(w, *c, shake=0.12 if 0 < t - tsn < 0.25 else 0, t=t), {}


def S7(t):
    w = kitchen(t)
    tjo, tol, tra, tni = wt(7, 'joke'), wt(7, 'old'), wt(7, 'rained'), wt(7, 'nineteen')
    face = 'laugh' if t > tra else talk_face(t, tjo - 0.2, tra, 'happy', 'sing')
    hx, hy = folk_n(w, t, 550, GY, 0.95, 'grandma', face)
    if t > tol:
        poof(w, hx + 250, hy + 300, p_(t, tol, 0.9), size=0.4, col=(220, 210, 190), seed=9)
        # cobweb in the corner of the joke
        d = ImageDraw.Draw(w)
        q = ease_out(p_(t, tol, 0.4))
        for k in range(5):
            d.line([(1400, 600), (1400 - 260 * q * math.cos(k * 0.39), 600 + 260 * q * math.sin(k * 0.39))], fill=(255, 255, 255, 170), width=5)
        for r in (90, 170, 250):
            d.arc([1400 - r * q, 600 - r * q, 1400 + r * q, 600 + r * q], 90, 180, fill=(255, 255, 255, 150), width=4)
    candy_rain(w, t, tra - 0.1, 250, 1450, GY + 10, n=22, kind='old', dur=1.6, seed=10, s=1.0, old=True, pile=20)
    if t > tni:
        big_word(w, '1950', 1050, 1300, p_(t, tni, 1.6), size=220, col=(230, 210, 160), rot=-4)
    c = camlerp(t, [(BOUNDS[6], 810, 2100, 1.0), (tjo, hx + 100, hy + 400, 1.4), (tol, hx + 100, hy + 380, 1.5), (tra, 900, 1900, 1.0), (BOUNDS[7], 900, 1900, 1.0)])
    img = cam(w, *c)
    if t > tra:
        img = Image.blend(img, Image.new('RGBA', img.size, (190, 160, 110, 255)), 0.18 * p_(t, tra, 0.4))
    return img, {}


def S8(t): return sside(t, ls(8), 'cheer')


def S9(t):
    w = snowy(t)
    tkn, tfo, tbo, tbr = wt(9, 'knock'), wt(9, 'forgot'), wt(9, 'Bonk'), wt(9, 'Broccoli')
    hx, hy = folk_n(w, t, 810, GY, 1.1, 1, 'happy', hop=0)
    put(w, rrect(520, 900, 60, (150, 95, 60), bevel=40, spec=0.4), 1350, GY, s=1.0)
    if t > tkn:
        big_word(w, 'Knock knock!', 810, hy - 120, p_(t, tkn, 1.2), size=120, col=(255, 255, 255), rot=-4)
    if t > tfo:
        big_word(w, '?', hx + 230, hy + 20, p_(t, tfo, 1.4), size=260, col=(255, 230, 90), rot=10)
    landed = one_drop(w, t, tbo - 0.4, 810, -300, hy - 30, broccoli(), s=0.7)
    if t > tbo:
        big_word(w, 'Bonk!', 1100, hy - 200, p_(t, tbo, 0.9), size=160, col=(140, 230, 120), rot=8)
        sparkles(w, 810, hy - 80, p_(t, tbo, 0.6), spread=160, seed=11, n=5, size=0.7)
    c = camlerp(t, [(BOUNDS[8], 810, 2050, 1.0), (tkn, 810, hy + 300, 1.35), (tfo, 810, hy + 300, 1.45), (tbo, 810, hy + 250, 1.55), (BOUNDS[9], 810, hy + 250, 1.6)])
    return cam(w, *c, shake=0.15 if 0 < t - tbo < 0.25 else 0, t=t), {}


def S10(t):
    w = snowy(t)
    tmi, tta, tla, tva, tfi = wt(10, 'Mister'), wt(10, 'Tall'), wt(10, 'lamp'), wt(10, 'vacuum'), wt(10, 'fire')
    # yellow lemony haze
    put(w, rrect(380, 1500, 40, (90, 90, 100), bevel=20), 1450, GY, s=1.0)
    put(w, ellipse(200, 140, (255, 240, 160), bevel=40, spec=0.8), 1450, GY - 1500, s=1.0, shadow=False)
    hop = drop_in(t, tmi, 0.35, 2400)
    hx, hy = draw_sour(w, t, 700, GY, 0.95, 'sour', hop=hop)
    if t > tmi:
        poof(w, 700, GY - 40, p_(t, tmi, 0.6), size=1.0, col=(255, 240, 150), seed=12)
    vx = lerp(2300, 1250, ease_out(p_(t, tva - 0.2, 0.6)))
    if t > tva - 0.3:
        draw_vac(w, t, vx, GY, 0.9, noz=sour_hand(700, GY, 0.95, 40), sag=300)
    if t > tfi:
        big_word(w, 'Vroom!', vx, GY - 1100, p_(t, tfi, 1.0), size=150, col=(255, 120, 110), rot=-6)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.0), (tmi + 0.3, 810, 1900, 1.0), (tta, 700, GY - 300, 1.3), (tla, 700, hy + 200, 1.3), (tva, 1000, 1900, 1.0), (BOUNDS[10], 1000, 1950, 1.0)])
    img = cam(w, *c, shake=0.25 if 0 < t - tmi - 0.3 < 0.3 else 0, t=t)
    img = Image.blend(img, Image.new('RGBA', img.size, (250, 230, 90, 255)), 0.12)
    return vig(img, 0.3), {}


def S11(t):
    w = snowy(t)
    twh, tsu, tca, tno = wt(11, 'Whoosh'), wt(11, 'sucked'), wt(11, 'candy'), wt(11, 'no')
    hx, hy = draw_sour(w, t, 450, GY, 0.85, 'talk' if tno <= t < le(11) else 'sour', (12, 40))
    nzx, nzy = 820, GY - 300
    draw_vac(w, t, 1300, GY, 0.75, noz=(nzx, nzy), shake=0.3 if t > twh else 0, sag=100)
    rnd = random.Random(13)
    for k in range(18):
        x0, y0 = rnd.uniform(950, 1550), GY - rnd.uniform(0, 300)
        if rnd.random() < 0.5:
            x0 = rnd.uniform(200, 700)
        tk = twh + 0.1 + k * 0.12
        u = ease_in(p_(t, tk, 0.5))
        if u >= 1:
            continue
        x, y = lerp(x0, nzx, u), lerp(y0, nzy - 60, u) - 200 * math.sin(math.pi * u)
        put(w, candy_spr(k), x, y, s=1.0 - 0.7 * u, ang=t * 400 + k * 40, shadow=False)
    if t > twh:
        suck_lines(w, nzx, nzy - 60, p_(t, twh, 3.0), sd=1, n=8, reach=600, seed=14)
        suck_lines(w, nzx, nzy - 60, p_(t, twh, 3.0), sd=-1, n=6, reach=500, seed=15)
    if t > tno:
        big_word(w, 'No more jokes!', 810, 1300, p_(t, tno, 1.4), size=130, col=(255, 240, 120), rot=-4)
    c = camlerp(t, [(BOUNDS[10], 900, 2000, 1.0), (twh, 900, 2050, 1.05), (tca, 900, 2100, 1.15), (tno, hx + 100, hy + 300, 1.25), (BOUNDS[11], hx + 150, hy + 300, 1.3)])
    return vig(cam(w, *c, shake=0.1 if t > twh and t < tno else 0, t=t), 0.25), {}


def S12(t): return sside(t, ls(12), 'flat', bg='snow', pop=False)


def S13(t):
    w = snowy(t)
    tba, the, tin, tpu, tbl = wt(13, 'baker'), wt(13, 'held'), wt(13, 'in'), wt(13, 'puffed'), wt(13, 'balloons')
    hx, hy = folk_n(w, t, 810, GY, 1.05, 'baker', 'happy' if t < the else 'blank')
    q = ease_out_back(p_(t, tpu - 0.2, 1.2))
    if t > the:
        # cheeks puff up like balloons, wobbling
        r = 60 + 120 * q + 6 * math.sin(t * 18) * q
        for sd in (-1, 1):
            put(w, ellipse(int(2 * r), int(1.8 * r), (255, 150, 160), bevel=r * 0.4, spec=0.9), hx + sd * (100 + 0.65 * r), hy + 470 + r * 0.4 + 0.9 * r, s=1.0, shadow=False)
        put(w, rrect(80, 26, 12, MOUTH, bevel=6), hx, hy + 500, s=1.0, shadow=False)
    if t > tbl:
        big_word(w, 'Mmmph!', 810, hy - 50, p_(t, tbl, 1.0), size=150, col=(255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[12], 810, 2100, 1.0), (tba, 810, hy + 500, 1.3), (tin, 810, hy + 420, 1.6), (tbl, 810, hy + 400, 1.8), (BOUNDS[13], 810, hy + 400, 1.85)])
    return cam(w, *c), {}


def S14(t):
    w = snowy(t)
    tst, tva, tsu, tmu = wt(14, 'started'), wt(14, 'vacuum'), wt(14, 'sucked'), wt(14, 'mustache')
    hx, hy = folk_n(w, t, 650, GY, 1.0, 'mayor', 'shock' if t > tsu + 0.3 else talk_face(t, tst, tva, 'happy', 'sing'))
    mx0, my0 = hx, hy + 455
    nzx = lerp(1700, 1050, ease_out(p_(t, tva - 0.2, 0.5)))
    nzy = my0 + 80
    draw_vac(w, t, 1900, GY, 0.7, noz=(nzx, nzy), sag=100)
    u = ease_in(p_(t, tsu, 0.5))
    if u < 1:
        put(w, mustache(), lerp(mx0, nzx, u), lerp(my0, nzy - 60, u) + 50, s=1.0 - 0.6 * u, ang=200 * u, shadow=False)
    if t > tsu:
        suck_lines(w, nzx, nzy - 60, p_(t, tsu, 2.0), sd=-1, n=7, reach=500, seed=16)
    if t > tmu + 0.2:
        big_word(w, 'Hey!', hx - 150, hy + 80, p_(t, tmu + 0.2, 1.0), size=150, col=(255, 255, 255), rot=8)
    c = camlerp(t, [(BOUNDS[13], 810, 2050, 1.0), (tst, hx + 50, hy + 450, 1.4), (tva, 850, hy + 450, 1.2), (tmu, hx + 150, hy + 450, 1.6), (BOUNDS[14], hx + 150, hy + 450, 1.65)])
    return cam(w, *c), {}


def S15(t):
    w = snowy(t)
    tto, two, two2 = wt(15, 'told'), wt(15, 'worst'), wt(15, 'world')
    draw_toby(w, t, 810, GY, 1.0, 'determined', (8, 8))
    draw_swirl(w, t, 1250, GY, 0.55, 'shock' if t > two else 'happy')
    if t > two:
        sparkles(w, 810, GY - 900, p_(t, two, 0.8), spread=300, seed=17, n=6, size=1.0)
    c = camlerp(t, [(BOUNDS[14], 900, 2000, 1.0), (two, 810, GY - 650, 1.6), (BOUNDS[15], 810, GY - 650, 1.8)])
    return cam(w, *c), {}


def S16(t):
    w = snowy(t)
    tgr, tbe, tbr, tli, tbe2 = wt(16, 'green'), wt(16, 'beep'), wt(16, 'Broccoli'), wt(16, 'lied'), wt(16, 'beep', 1)
    face = 'cheer' if t > tli else talk_face(t, ls(16), tbr + 0.5, 'happy', 'talk')
    hx, hy = draw_toby(w, t, 700, GY, 0.95, face, (8, 110) if tbr < t < tli else (8, 8))
    sx, sy = draw_swirl(w, t, 1200, GY, 0.55, 'shock' if tbr < t < tli + 0.3 else ('flat' if t > tli + 0.3 else 'happy'))
    if t > tbe:
        big_word(w, 'Beep?', 1150, hy - 100, p_(t, tbe, 1.0), size=140, col=(255, 255, 255), rot=8)
    if t > tbr:
        put(w, broccoli(), hx + 330, hy + 200, s=0.6 + 0.05 * math.sin(t * 10), shadow=False)
    if t > tli:
        big_word(w, 'Groan...', 1200, sy - 200, p_(t, tli, 1.5), size=120, col=(140, 230, 120), rot=-6)
    candy_rain(w, t, tbe2, 200, 1450, GY + 10, n=8, dur=0.8, seed=18, bro=True)
    c = camlerp(t, [(BOUNDS[15], 810, 2050, 1.0), (tgr, hx, hy + 350, 1.4), (tbr, hx + 150, hy + 350, 1.3), (tli, 950, 2050, 1.05), (BOUNDS[16], 950, 2000, 1.0)])
    return cam(w, *c), {}


def S17(t):
    w = snowy(t)
    tra, tmu, tva, tst = wt(17, 'rained'), wt(17, 'much'), wt(17, 'vacuum'), wt(17, 'stuck')
    hx, hy = draw_sour(w, t, 400, GY, 0.75, 'shock' if t > tst else 'sour', (12, 40))
    nzx, nzy = 820, GY - 500
    stuck = t > tst
    draw_vac(w, t, 1250, GY, 0.7, noz=(nzx, nzy), shake=0.6 if stuck else 0.2, sag=80)
    candy_rain(w, t, tra - 0.1, 100, 1550, GY + 10, n=40, dur=3.0, seed=19, bro=True, pile=60)
    if not stuck:
        rnd = random.Random(20)
        for k in range(12):
            tk = tmu + k * 0.15
            u = ease_in(p_(t, tk, 0.4))
            if 0 < u < 1:
                x0 = rnd.uniform(900, 1500)
                put(w, broccoli(), lerp(x0, nzx, u), lerp(1200, nzy - 80, u), s=0.5 * (1 - 0.5 * u), ang=t * 300, shadow=False)
        suck_lines(w, nzx, nzy - 60, p_(t, tmu, 3.0), sd=1, n=7, reach=500, seed=21)
    else:
        put(w, broccoli(), nzx, nzy - 40, s=0.7, ang=170, shadow=False)
        big_word(w, 'Clunk!', 1250, 1500, p_(t, tst, 1.2), size=170, col=(140, 230, 120), rot=-6)
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.0), (tva, 900, 2050, 1.1), (tst, nzx + 100, nzy + 100, 1.6), (BOUNDS[17], nzx + 100, nzy + 100, 1.65)])
    return cam(w, *c, shake=0.2 if stuck and t - tst < 0.4 else 0, t=t), {}


def S18(t):
    w = snowy(t)
    tsh, tra, tsp, tsk = wt(18, 'shook'), wt(18, 'rattled'), wt(18, 'spat'), wt(18, 'sky')
    hx, hy = draw_sour(w, t, 350, GY, 0.75, 'shock', (40, 40))
    sh = 0.5 if t < tra else 1.2
    if t > tsp:
        sh = 0.2
    vx, vy = 1150, GY
    draw_vac(w, t, vx, GY, 0.75, noz=(700, GY - 450), shake=sh, sag=80)
    for k in range(10):
        put(w, broccoli(), 200 + k * 140, GY + 20, s=0.45, ang=k * 37, shadow=False)
    if t > tsp:
        shockwave(w, vx, GY - 500, p_(t, tsp, 0.6))
        rnd = random.Random(22)
        for k in range(40):
            tk = tsp + rnd.uniform(0, 0.4)
            dt = t - tk
            if dt < 0:
                continue
            vx_ = rnd.uniform(-900, 900)
            vy_ = rnd.uniform(-3200, -2200)
            x = vx + vx_ * dt
            y = GY - 700 + vy_ * dt + 0.5 * 2000 * dt * dt
            put(w, candy_spr(k), x, y, s=1.1, ang=dt * 500 + k * 30, shadow=False)
        poof(w, vx, GY - 750, p_(t, tsp, 0.7), size=1.0, seed=23)
    if t > tsh:
        big_word(w, 'Rattle!', 1150, 1300, p_(t, tra, 1.0), size=150, col=(255, 255, 255), rot=8)
    c = camlerp(t, [(BOUNDS[17], vx, 2100, 1.2), (tra, vx, 2150, 1.35), (tsp, 900, 1800, 1.0), (tsk, 810, 1500, 1.0), (BOUNDS[18], 810, 1450, 1.0)])
    return cam(w, *c, shake=0.3 if tsh < t < tsp + 0.3 else 0, t=t), ({'confetti': tsp} if t > tsp else {})


def S19(t): return sside(t, ls(19), 'cheer', bg='snow')


def S20(t):
    w = snowy(t)
    tla, tso, tdi = wt(20, 'laughed'), wt(20, 'Sour'), wt(20, "didn")
    candy_rain(w, t, BOUNDS[19], 100, 1550, GY + 10, n=40, dur=3.0, seed=24, pile=40)
    face = 'laugh' if t > tla else 'happy'
    for k, (x, kind) in enumerate(((250, 'baker'), (600, 'mom'), (1000, 'dad'), (1380, 'grandma'))):
        folk_n(w, t, x, GY - 40, 0.75, kind, face, hop=40 * abs(math.sin(t * 8 + k)) if t > tla else 0)
    draw_toby(w, t, 450, GY + 40, 0.7, 'cheer' if t > tla else 'happy', (150, 150) if t > tla else (8, 8))
    img = cam(w, *camlerp(t, [(BOUNDS[19], 810, 1950, 1.0), (tso - 0.3, 810, 1950, 1.0)]))
    if t > tso - 0.1:
        # cut to Mister Sour, not laughing
        w2 = snowy(t)
        hx, hy = draw_sour(w2, t, 810, GY, 0.95, 'sour', (12, 12))
        img = cam(w2, 810, hy + 250, 1.6 + 0.15 * p_(t, tso, 2.0))
        img = vig(img, 0.35)
    return img, ({'confetti': tla} if tla < t < tso else {})


def S21(t):
    w = snowy(t)
    tpo, tva, tsu, tsw = wt(21, 'pointed'), wt(21, 'vacuum'), wt(21, 'sucked'), wt(21, 'Swirl')
    draw_vac(w, t, 250, GY - 60, 0.5, noz=None, flip=True)
    nzx = lerp(750, 950, ease_out(p_(t, tpo, 0.5)))
    nzy = GY - 450
    hose(w, 250 + 470 * 0.5, GY - 60 - 520 * 0.5, nzx, nzy - 75, 0.5, sag=150)
    put(w, nozzle(), nzx, nzy + 30, s=0.5, shadow=False)
    hx, hy = draw_sour(w, t, 520, GY, 0.75, 'sour', (12, 60))
    sx0, sy0 = 1300, GY
    u = ease_in(p_(t, tsu, 0.6))
    if u < 1:
        draw_swirl(w, t, lerp(sx0, nzx + 40, u), lerp(sy0, nzy + 100, u), 0.55 * (1 - 0.7 * u), 'shock' if t > tva else 'happy',
                   ang=400 * u, shadow=u < 0.1, arms=60 if t > tsu else 0)
    if t > tsu:
        suck_lines(w, nzx, nzy - 60, p_(t, tsu, 2.0), sd=1, n=8, reach=600, seed=25)
    if t > tsw + 0.3:
        big_word(w, 'Slurp!', 1000, 1600, p_(t, tsw + 0.1, 1.0), size=160, col=(255, 120, 150), rot=-6)
    c = camlerp(t, [(BOUNDS[20], 810, 1950, 1.0), (tpo, 860, 2000, 1.05), (tsu, 1000, 2200, 1.2), (BOUNDS[21], 1000, 2200, 1.25)])
    return vig(cam(w, *c, shake=0.15 if tsu < t < tsu + 0.5 else 0, t=t), 0.3), {}


def S22(t):
    w = snowy(t, mood='dusk') if False else snowy(t)
    tfr, tst, tso = wt(22, 'friend'), wt(22, 'stuck'), wt(22, 'sourest')
    put(w, vac_tank(True, 'swirl'), 810, GY, s=1.0, shadow=True)
    if t > tst:
        g = 0.5 + 0.5 * math.sin(t * 7)
        put(w, ellipse(300, 60, (255, 140, 190), bevel=10, spec=0.0), 960, GY - 330, s=1.0, shadow=False, anchor='c', alpha=0.3 * g)
    img = cam(w, 930, GY - 480, 1.3 + 0.6 * ease_io(p_(t, ls(22), le(22) - ls(22))))
    img = Image.blend(img, Image.new('RGBA', img.size, (250, 230, 90, 255)), 0.12)
    img = gloom(img, 0.35 * p_(t, tso, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tfr, 0.5)), fx


def CARD(t): return tcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def rain(tt, n=6, g=0.25):
        for k in range(n): a(tt + 0.15 * k, 'pop', g)
    a(wt(1, 'joke'), 'tickle', 0.25); rain(wt(1, 'rains')); a(wt(1, 'candy'), 'sparkle', 0.4)
    a(wt(2, 'bad'), 'trombone', 0.3); a(wt(2, 'broccoli'), 'boom', 0.3)
    a(wt(3, 'Toby'), 'pop', 0.3); a(wt(3, 'Swirl'), 'whoosh', 0.35, -0.3); a(wt(3, 'Swirl'), 'pop', 0.5); a(wt(3, 'tiniest'), 'sparkle', 0.4)
    for i in (4, 8, 19):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(ls(12), 'trombone', 0.3, 0.2)
    a(wt(5, 'sleeping'), 'tickle', 0.25); a(wt(5, 'bulldozer'), 'rumble', 0.35); a(wt(5, 'bulldozer'), 'cheer', 0.25, 0.3)
    rain(wt(6, 'Jelly'), 8, 0.22); a(wt(6, 'snorted'), 'trombone', 0.35)
    a(wt(7, 'old'), 'poof', 0.3); rain(wt(7, 'rained'), 6, 0.2); a(wt(7, 'nineteen'), 'sparkle', 0.35)
    a(wt(9, 'knock'), 'tick', 0.5); a(wt(9, 'knock', 1), 'tick', 0.5); a(wt(9, 'forgot'), 'stinger', 0.2); a(wt(9, 'Bonk'), 'boom', 0.35)
    a(wt(10, 'Mister'), 'boom', 0.45); a(wt(10, 'Mister'), 'stinger', 0.3); a(wt(10, 'vacuum'), 'rumble', 0.45); a(wt(10, 'fire'), 'whoosh', 0.3)
    a(wt(11, 'Whoosh'), 'whoosh', 0.6); a(wt(11, 'Whoosh'), 'wind', 0.45); rain(wt(11, 'sucked'), 6, 0.2)
    a(wt(13, 'puffed'), 'whoosh', 0.3); a(wt(13, 'balloons'), 'pop', 0.3)
    a(wt(14, 'vacuum'), 'rumble', 0.35); a(wt(14, 'sucked'), 'whoosh', 0.5); a(wt(14, 'mustache'), 'pop', 0.4)
    a(wt(15, 'worst'), 'stinger', 0.3)
    a(wt(16, 'beep'), 'tick', 0.45); a(wt(16, 'Broccoli'), 'pop', 0.4); a(wt(16, 'lied'), 'trombone', 0.35)
    rain(wt(17, 'rained'), 8, 0.22); a(wt(17, 'much'), 'wind', 0.4); a(wt(17, 'stuck'), 'boom', 0.45)
    a(wt(18, 'shook'), 'rumble', 0.45); a(wt(18, 'rattled'), 'rumble', 0.5); a(wt(18, 'spat'), 'boom', 0.55); a(wt(18, 'spat'), 'cheer', 0.3, 0.2); a(wt(18, 'sky'), 'sparkle', 0.4)
    a(wt(20, 'laughed'), 'cheer', 0.45); a(wt(20, 'Sour'), 'stinger', 0.35)
    a(wt(21, 'pointed'), 'rumble', 0.3); a(wt(21, 'sucked'), 'whoosh', 0.6); a(wt(21, 'Swirl'), 'pop', 0.4)
    a(wt(22, 'sourest'), 'stinger', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
