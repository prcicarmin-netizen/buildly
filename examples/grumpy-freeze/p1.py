"""Part one: when you get grumpy, you freeze into an ice cube."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from icelib import *


def S1(t):
    w = snowy(t)
    tg, tf, tc = wt(1, 'grumpy'), wt(1, 'freeze'), wt(1, 'cube')
    # a snowball hits Max, he gets grumpy and freezes
    if t < tg + 0.1:
        u = p_(t, tg - 0.6, 0.6)
        put(w, ellipse(120, 120, (255, 255, 255), bevel=30), lerp(1700, 650, u), lerp(1500, 1700, u) - 200 * math.sin(u * math.pi), s=1, shadow=False, anchor='c')
    else:
        poof(w, 650, 1700, p_(t, tg + 0.1, 0.5), size=0.6, seed=1)
    face = 'annoyed' if t > tg + 0.1 else 'happy'
    draw_max(w, t, 600, GY, 0.85, face, (30, 30) if t > tg + 0.1 else (8, 8), q=fz(t, tf, 0.6))
    big_word(w, 'BRRR!', 600, 1150, p_(t, tc, 1.0), size=200, col=(150, 220, 255), rot=-6)
    c = camlerp(t, [(0, 810, 1950, 1.05), (tg, 700, 1950, 1.2), (tf, 620, 1900, 1.35), (BOUNDS[1], 620, 1900, 1.4)])
    return cam(w, *c, shake=0.2 if 0 < t - tf < 0.3 else 0, t=t), {}


def S2(t):
    w = snowy(t)
    tm, tc, tti, tmu = wt(2, 'Max'), wt(2, 'Cocoa'), wt(2, 'tiniest'), wt(2, 'mug')
    wave = (150 + 22 * math.sin(t * 10)) if tm - 0.3 <= t < tc - 0.2 else 8
    draw_max(w, t, 560, GY, 1.0, 'happy', (8, wave))
    hop = drop_in(t, tc, 0.35, 1500)
    if t > tc - 0.35:
        draw_cocoa(w, t, 1150, GY, 0.55, 'cheer' if t > tc + 0.2 else 'shock', hop=hop, sy=1 - 0.2 * boing(t, tc))
        poof(w, 1150, GY - 60, p_(t, tc, 0.5), size=0.5, seed=2)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tc - 0.3, 700, 1980, 1.2), (tc + 0.2, 900, 2200, 1.3), (tti, 1120, 2440, 1.8), (BOUNDS[2], 1140, 2460, 1.85)])
    return cam(w, *c), {}


def S3(t): return cside(t, ls(3), 'cheer')


def S4(t):
    w = snowy(t, houses=False)
    ts, ttr, tf, tic, tmu = wt(4, 'stuck'), wt(4, 'traffic'), wt(4, 'froze'), wt(4, 'icicle'), wt(4, 'mustache')
    for k, col in enumerate(((230, 80, 80), (120, 200, 120), (240, 200, 70))):   # the traffic jam
        put(w, car_spr(col), 300 + k * 560, 2350 - (k % 2) * 30, s=0.6, shadow=True)
    if t > ttr:
        for k in range(3):
            big_word(w, 'BEEP!', 300 + k * 560, 1950 - k * 40, p_(t, ttr + k * 0.15, 0.9), size=110, col=(255, 240, 120), rot=(k - 1) * 8)
    q = fz(t, tf)
    sz = folk_i(w, t, 810, GY, 0.95, 'dad', 'sad' if t > ts else 'happy', q=q)
    hx, hy = 810, GY - sz[1] * 0.95 * 0.74
    if t > tic - 0.2:
        put(w, icicle_mustache(), hx, hy + 140 - drop_in(t, tmu, 0.3, 500), s=1.0, shadow=False)
        sparkles(w, hx, hy + 120, p_(t, tmu, 0.9), spread=200, seed=4, n=5)
    c = camlerp(t, [(BOUNDS[3], 810, 1900, 1.0), (ttr, 810, 2000, 1.05), (tf - 0.1, 810, 2050, 1.2), (tic, 810, hy + 250, 1.7), (BOUNDS[4], 810, hy + 250, 1.8)])
    return cam(w, *c), {}


def S5(t):
    w = bg_class().copy() if 'bg_class' in globals() else snowy(t)
    tse, tmo, thw, tcu, tgl = wt(5, 'saw'), wt(5, 'mountain'), wt(5, 'homework'), wt(5, 'cube'), wt(5, 'glasses')
    n = int(clamp01(p_(t, tmo - 0.1, thw - tmo + 0.4)) * 7)
    for k in range(n):   # the homework pile grows
        put(w, homework('pant'), 1120 + (k % 2) * 30 - 15, GY - k * 230, s=0.55, ang=(k % 3 - 1) * 5, shadow=k == 0)
    q = fz(t, tcu - 0.25)
    sz = folk_i(w, t, 480, GY, 1.0, 'teacher', 'sad' if t > tmo else 'happy', q=q)
    hy = GY - sz[1] * 0.74
    if t > tgl - 0.15:
        put(w, glasses_spr(), 480, hy + 40 - drop_in(t, tgl, 0.25, 600), s=0.75, shadow=False)
        sparkles(w, 480, hy, p_(t, tgl, 0.9), spread=200, seed=5, n=5)
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.05), (tmo, 1000, 1800, 1.1), (thw + 0.3, 900, 1800, 1.0), (tcu - 0.2, 520, 1950, 1.25), (tgl, 480, hy + 250, 1.6), (BOUNDS[5], 480, hy + 250, 1.65)])
    return cam(w, *c), {}


def S6(t):
    w = snowy(t)
    tl, tch, ttu, tic, tsl = wt(6, 'lost'), wt(6, 'checkers'), wt(6, 'turned'), wt(6, 'ice'), wt(6, 'slippers')
    put(w, checkers(), 810, GY - 300, s=0.9, shadow=False)
    put(w, rrect(80, 300, 20, (140, 90, 50), bevel=20), 810, GY, s=1.0)
    folk_i(w, t, 1250, GY, 0.85, 2, 'happy', hop=60 * abs(math.sin(t * 7)) if t > tl else 0)
    if t < tic:
        spr = grandpa('happy' if t < tl else 'sad')
        ground_shadow(w, 380, GY, 400, 60)
        put(w, icify(spr, fz(t, ttu, 0.4)), 380, GY, s=0.85, shadow=False)
    else:
        put(w, ice_pop_grandpa(), 380, GY, s=0.95 * (1 + 0.15 * boing(t, tic)), shadow=True)
        poof(w, 380, GY - 600, p_(t, tic, 0.6), size=0.9, seed=6)
    if t > tl:
        big_word(w, 'I WIN!', 1250, 1600, p_(t, tl + 0.1, 1.0), size=130, col=(255, 214, 60), rot=6)
    c = camlerp(t, [(BOUNDS[5], 810, 1950, 1.05), (tch, 810, 2150, 1.1), (tic, 450, 2050, 1.25), (tsl, 420, 2600, 1.5), (BOUNDS[6], 420, 2620, 1.55)])
    return cam(w, *c), {}


def S7(t):
    w = snowy(t)
    tgi, tme, td1, td2, tta = wt(7, 'giggle'), wt(7, 'melts'), wt(7, 'drip'), wt(7, 'drip', 1), wt(7, 'ta')
    face = 'giggle' if t > tgi else 'annoyed'
    arms = (150, 150) if t > tta else (30, 30)
    draw_max(w, t, 620, GY, 0.85, face, arms, q=1.0, melt=ml(t, tme, td2 - tme + 0.3), hop=80 * boing(t, tta) if t > tta else 0)
    # Cocoa tells him something funny
    draw_cocoa(w, t, 1200, GY, 0.55, 'cheer', hop=50 * abs(math.sin(t * 6)))
    if t > tgi:
        big_word(w, 'hee hee', 900, 1300, p_(t, tgi, 1.0), size=120, col=(255, 200, 220), rot=5)
    for k, tt in enumerate((td1, td2)):
        big_word(w, 'drip', 400 + k * 420, 2200 - k * 80, p_(t, tt, 0.8), size=110, col=(150, 210, 255), rot=(k * 2 - 1) * 8)
    if t > tta:
        sparkles(w, 620, 1700, p_(t, tta, 0.9), spread=520, seed=7, n=8, size=1.2)
    c = camlerp(t, [(BOUNDS[6], 760, 1950, 1.15), (tgi, 680, 1900, 1.3), (tme, 680, 2000, 1.2), (tta, 760, 1950, 1.1), (BOUNDS[7], 760, 1950, 1.1)])
    return cam(w, *c), ({'confetti': tta} if t > tta else {})


def S8(t): return cside(t, ls(8), 'cheer')


def S9(t):
    w = snowy(t)
    tfr, tmo, tic, twi, tbl = wt(9, 'frosty'), wt(9, 'morning'), wt(9, 'icy'), wt(9, 'wind'), wt(9, 'blew')
    g = ease_io(p_(t, tic, 0.8))
    draw_max(w, t, 500, GY, 0.75, 'shock' if t > twi else 'happy', (40, 40) if t > twi else (8, 8), ang=-4 * g)
    draw_cocoa(w, t, 960, GY, 0.45, 'shock' if t > twi else 'happy', ang=-6 * g, hop=30 * g * abs(math.sin(t * 9)))
    folk_i(w, t, 1360, GY, 0.7, 'baker', 'sad' if t > twi else 'happy')
    gusts(w, t, g, seed=9)
    c = camlerp(t, [(BOUNDS[8], 810, 1850, 1.0), (twi, 810, 1900, 1.05), (BOUNDS[9], 810, 1950, 1.1)])
    img = gloom(cam(w, *c, shake=0.12 * g, t=t), g)
    return img, {'snow': 0.4 + 0.6 * g}


def S10(t):
    w = snowy(t)
    tms, tha, tsn, tne, tsm = wt(10, 'Madame'), wt(10, 'hat'), wt(10, 'snowflake'), wt(10, 'never'), wt(10, 'smiled')
    draw_shiver(w, t, 810, GY, 0.95, 'frown', (12, 12))
    gusts(w, t, 0.6, seed=10)
    hx, hy = shiver_head(810, GY, 0.95)
    if t > tsn:
        sparkles(w, 810, hy - 470, p_(t, tsn, 1.0), spread=360, seed=10, n=8, size=1.1)
    c = camlerp(t, [(BOUNDS[9], 810, 2050, 1.0), (tms + 0.3, 810, 2000, 1.0), (tha - 0.1, 810, hy - 100, 1.3), (tne - 0.1, 810, hy - 60, 1.35), (tne + 0.2, 810, hy + 60, 2.0), (BOUNDS[10], 810, hy + 60, 2.1)])
    return gloom(vig(cam(w, *c, shake=0.15 if 0 < t - tms < 0.25 else 0, t=t), 0.3), 0.6), {'snow': 0.6}


def S11(t):
    w = snowy(t)
    tsl = wt(11, 'sleds')
    tf = [wt(11, 'froze', k) for k in range(3)]
    draw_shiver(w, t, 1330, GY, 0.62, 'frown', (12, 100) if t > tsl - 0.4 else (12, 12))
    # sleds fly to her
    for k in range(3):
        u = ease_io(p_(t, tsl - 0.3 + k * 0.12, 0.7))
        put(w, sled_spr(((230, 60, 60), (60, 140, 230), (250, 190, 40))[k]), lerp(250 + k * 300, 1600, u), lerp(GY - 20, GY - k * 70, u) - 500 * math.sin(u * math.pi), s=0.45, shadow=u < 0.1 or u > 0.95)
    folk_i(w, t, 230, GY, 0.62, 'baker', 'sad' if t > tsl else 'happy', q=fz(t, tf[0]))
    folk_i(w, t, 610, GY, 0.62, 'mayor', 'sad' if t > tsl else 'happy', q=fz(t, tf[1]))
    folk_i(w, t, 960, GY, 0.55, 'dog', q=fz(t, tf[2]))
    c = camlerp(t, [(BOUNDS[10], 810, 1950, 1.0), (tf[0] - 0.2, 400, 2150, 1.4), (tf[1] - 0.2, 650, 2150, 1.4), (tf[2] - 0.3, 900, 2350, 1.55), (BOUNDS[11], 900, 2350, 1.6)])
    return gloom(cam(w, *c), 0.5), {'snow': 0.5}


def S12(t): return cside(t, ls(12), 'shock', confetti=False)


def S13(t):
    w = snowy(t)
    tca, tsn, tfe, tfr = wt(13, 'cancelled'), wt(13, 'snow'), wt(13, 'feet'), wt(13, 'freeze')
    put(w, calendar_spr(), 1150, 1900, s=0.9, shadow=False)
    if t > tca:
        put(w, no_x(), 1150, 1750, s=0.85 * ease_out_back(p_(t, tca, 0.3)), shadow=False, anchor='c')
    draw_shiver(w, t, 1250, GY, 0.55, 'frown')
    q = 0.32 * fz(t, tfe, 1.0)
    draw_max(w, t, 480, GY, 0.85, 'shock' if t > tfe else 'annoyed', (30, 30), q=q)
    c = camlerp(t, [(BOUNDS[12], 1100, 1850, 1.3), (tsn + 0.3, 1100, 1850, 1.35), (tfe - 0.3, 520, 2200, 1.3), (tfr, 480, 2500, 1.5), (BOUNDS[13], 480, 2500, 1.55)])
    return gloom(cam(w, *c, shake=0.15 if 0 < t - tca < 0.25 else 0, t=t), 0.4), {}


def S14(t):
    w = snowy(t)
    tho, tsa, tsn, tsu, tpu = wt(14, 'hopped'), wt(14, 'said'), wt(14, 'snowman'), wt(14, 'summer'), wt(14, 'puddle')
    draw_max(w, t, 380, GY, 0.75, 'shock', (30, 30), q=0.32)
    hop = 260 * math.sin(p_(t, tho - 0.1, 0.5) * math.pi)
    draw_cocoa(w, t, 760, GY - 260, 0.6, 'talk' if tsa < t < tpu else 'cheer', hop=hop, shadow=False)
    put(w, rrect(300, 260, 60, (240, 246, 255), bevel=50, spec=0.3), 760, GY, s=1, shadow=True)   # snow pile he hops on
    # the joke acted out
    if t > tsn - 0.2:
        sm = ease_out_back(p_(t, tsn - 0.2, 0.3))
        melt = ease_io(p_(t, tsu + 0.2, tpu - tsu))
        if melt < 1:
            put(w, snowman(), 1250, GY, s=0.9 * sm, sy=1 - 0.85 * melt, shadow=False)
        put(w, puddle_spr(520), 1250, GY + 20, s=melt, alpha=min(1, melt * 3), shadow=False)
        if t > tpu:
            eyes_spr = Image.new('RGBA', (300, 120), (0, 0, 0, 0))
            eyes(eyes_spr, 150, 60, 60, 60, 'happy')
            put(w, eyes_spr, 1250, GY - 30, s=0.9, shadow=False)
    if t > tsu - 0.1:
        sq = ease_out_back(p_(t, tsu - 0.1, 0.3))
        put(w, ellipse(300, 300, (255, 210, 60), bevel=60, spec=0.8), 1350, 1250, s=sq, shadow=False, anchor='c')
    big_word(w, 'A PUDDLE!', 900, 1900, p_(t, tpu, 1.2), size=170, col=(150, 210, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[13], 600, 2150, 1.2), (tho, 650, 2150, 1.25), (tsn - 0.2, 850, 2150, 1.05), (tpu, 850, 2150, 1.05), (BOUNDS[14], 850, 2150, 1.08)])
    return cam(w, *c), {}


def S15(t):
    w = snowy(t)
    tgi, tha, tme, tfe = wt(15, 'giggled'), wt(15, 'hard'), wt(15, 'melted'), wt(15, 'feet')
    face = 'giggle' if t > tgi else 'shock'
    draw_max(w, t, 620, GY, 0.85, face, (150, 150) if t > tfe else (30, 30), q=0.32, melt=ml(t, tme, 0.8), tilt=6 * math.sin(t * 12) if t > tgi else 0, hop=60 * boing(t, tfe + 0.2) if t > tfe else 0)
    draw_cocoa(w, t, 1200, GY, 0.55, 'cheer', hop=50 * abs(math.sin(t * 6)))
    if t > tgi:
        big_word(w, 'ha ha ha', 700, 1250, p_(t, tgi, 1.2), size=120, col=(255, 200, 220), rot=-5)
    c = camlerp(t, [(BOUNDS[14], 700, 1950, 1.25), (tme - 0.2, 650, 2300, 1.45), (tfe, 650, 2400, 1.5), (BOUNDS[15], 720, 2000, 1.15)])
    return cam(w, *c), ({'confetti': tfe} if t > tfe else {})


def S16(t): return cside(t, ls(16), 'cheer')


def S17(t):
    w = snowy(t)
    tto, tba, td1, tma, td2, td3 = wt(17, 'told'), wt(17, 'baker'), wt(17, 'drip'), wt(17, 'mayor'), wt(17, 'drip', 1), wt(17, 'drip', 2)
    folk_i(w, t, 700, GY, 0.75, 'baker', 'happy' if t > td1 else 'sad', q=1.0, melt=ml(t, td1 - 0.1, 0.7))
    folk_i(w, t, 1330, GY, 0.75, 'mayor', 'happy' if t > td2 else 'sad', q=1.0, melt=ml(t, td2 - 0.1, td3 - td2 + 0.4))
    draw_max(w, t, 250, GY, 0.7, 'talk' if t < td1 else 'giggle', (8, 100) if t < td1 else (8, 8))
    for k, (tt, x) in enumerate(((td1, 700), (td2, 1200), (td3, 1450))):
        big_word(w, 'drip', x, 1900 - k * 60, p_(t, tt, 0.8), size=120, col=(150, 210, 255), rot=(k % 2 * 2 - 1) * 8)
    c = camlerp(t, [(BOUNDS[16], 500, 2050, 1.3), (tba, 600, 2050, 1.35), (td1 + 0.4, 650, 2050, 1.3), (tma - 0.1, 1200, 2050, 1.3), (BOUNDS[17], 1250, 2050, 1.3)])
    return cam(w, *c), {}


def S18(t):
    w = snowy(t)
    tgi, tpu, tev = wt(18, 'giggling'), wt(18, 'puddles'), wt(18, 'everywhere')
    kinds = ['mom', 0, 'baker', 'dog', 'mayor', 1, 'teacher']
    for k, kd in enumerate(kinds):
        x = 160 + k * 215
        yb = 2800 if k % 2 == 0 else 2700
        if t > tpu - 0.2 + 0.07 * k:
            put(w, puddle_spr(260), x, yb + 20, s=ease_out_back(p_(t, tpu - 0.2 + 0.07 * k, 0.3)), shadow=False)
        folk_i(w, t, x, yb, 0.55 if kd != 'dog' else 0.45, kd, 'happy', hop=50 * abs(math.sin(t * 7 + k)) if t > tgi else 0)
    draw_max(w, t, 810, 2850, 0.7, 'giggle', (150, 150))
    big_word(w, 'hee hee', 500, 1600, p_(t, tgi, 1.2), size=120, col=(255, 200, 220), rot=-6)
    big_word(w, 'ha ha', 1150, 1550, p_(t, tgi + 0.3, 1.2), size=120, col=(255, 230, 120), rot=6)
    c = camlerp(t, [(BOUNDS[17], 810, 2050, 1.05), (tev, 810, 2150, 1.0), (BOUNDS[18], 810, 2150, 1.0)])
    return cam(w, *c), {'confetti': tgi} if t > tgi else {}


def S19(t):
    w = snowy(t)
    tst, tca, tfi, twa, tth = wt(19, 'stomped'), wt(19, 'cane'), wt(19, 'Fine'), wt(19, 'warmest'), wt(19, 'thing')
    draw_shiver(w, t, 810, GY, 0.95, 'talk' if tfi < t < twa else 'frown', hop=60 * (1 - boing(t, tst)) if t < tst else 0)
    if t > tst:
        shockwave(w, 1100, GY, p_(t, tst, 0.6)) if 'shockwave' in globals() else None
    draw_cocoa(w, t, 300, GY, 0.55, 'shock' if t > twa else 'happy')
    hx, hy = shiver_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[18], 810, 2100, 1.0), (tst, 810, 2100, 1.0), (tfi - 0.2, 810, hy + 250, 1.6), (twa - 0.1, 810, hy + 250, 1.65), (twa + 0.4, 330, 2600, 1.7), (BOUNDS[19], 330, 2600, 1.8)])
    return gloom(vig(cam(w, *c, shake=0.3 if 0 < t - tst < 0.3 else 0, t=t), 0.3), 0.4), {}


def S20(t):
    w = snowy(t)
    tpo, tco, tli, tfr, tso = wt(20, 'pointed'), wt(20, 'Cocoa'), wt(20, 'little'), wt(20, 'froze'), wt(20, 'solid')
    draw_shiver(w, t, 1250, GY, 0.7, 'frown', point=t > tpo)
    q = fz(t, tfr, 0.5)
    draw_max(w, t, 110, GY, 0.6, 'shock', (40, 40))
    draw_cocoa(w, t, 480, GY, 0.6, 'cold' if t > tfr else 'shock', q=q)
    hx, hy = shiver_head(1250, GY, 0.7)
    ice_beam(w, 1250 + 440, hy + 100, 480, GY - 250, p_(t, tco - 0.1, tfr - tco + 0.5), seed=20)
    c = camlerp(t, [(BOUNDS[19], 900, 2050, 1.05), (tpo, 900, 2050, 1.05), (tli, 500, 2450, 1.4), (tso, 450, 2600, 1.75), (BOUNDS[20], 450, 2600, 1.8)])
    img = ice_tint(cam(w, *c, shake=0.2 if 0 < t - tfr < 0.3 else 0, t=t), ease_io(p_(t, tfr, 0.6)))
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tso, 0.5)), fx


def CARD(t): return icard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def fr(tt, g=0.45): a(tt, 'flash', g * 0.6); a(tt, 'pop', g); a(tt, 'wind', g * 0.4, 0.05)
    def mt(tt, g=0.45): a(tt, 'sparkle', g); a(tt, 'pop', g * 0.5)
    a(wt(1, 'grumpy') - 0.3, 'whoosh', 0.3); a(wt(1, 'grumpy') + 0.1, 'poof', 0.4); fr(wt(1, 'freeze')); a(wt(1, 'cube'), 'trombone', 0.3)
    a(wt(2, 'Max'), 'pop', 0.3); a(wt(2, 'Cocoa'), 'whoosh', 0.35, -0.3); a(wt(2, 'Cocoa'), 'pop', 0.5)
    for i in (3, 8, 16):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    a(ls(12), 'trombone', 0.3, 0.2)
    a(wt(4, 'traffic'), 'tick', 0.4); fr(wt(4, 'froze')); a(wt(4, 'mustache'), 'pop', 0.5)
    a(wt(5, 'mountain'), 'rolling', 0.3); fr(wt(5, 'cube') - 0.25); a(wt(5, 'glasses'), 'pop', 0.5)
    a(wt(6, 'lost'), 'cheer', 0.2); fr(wt(6, 'turned')); a(wt(6, 'ice'), 'poof', 0.5); a(wt(6, 'slippers'), 'trombone', 0.3)
    a(wt(7, 'giggle'), 'tickle', 0.4); mt(wt(7, 'drip')); mt(wt(7, 'drip', 1)); a(wt(7, 'ta'), 'cheer', 0.3); a(wt(7, 'ta'), 'sparkle', 0.5)
    a(wt(9, 'icy'), 'wind', 0.5); a(wt(9, 'blew'), 'rumble', 0.3)
    a(wt(10, 'Madame'), 'boom', 0.4); a(wt(10, 'Madame'), 'stinger', 0.3); a(wt(10, 'snowflake'), 'sparkle', 0.4); a(wt(10, 'never'), 'wind', 0.25)
    a(wt(11, 'sleds'), 'whoosh', 0.4, -0.2)
    for k in range(3): fr(wt(11, 'froze', k), 0.4)
    a(wt(13, 'cancelled'), 'boom', 0.35); fr(wt(13, 'feet'), 0.35)
    a(wt(14, 'hopped'), 'pop', 0.4); a(wt(14, 'snowman'), 'pop', 0.4); a(wt(14, 'summer'), 'sparkle', 0.3); a(wt(14, 'puddle'), 'trombone', 0.35)
    a(wt(15, 'giggled'), 'tickle', 0.45); mt(wt(15, 'melted'), 0.5); a(wt(15, 'feet') + 0.2, 'cheer', 0.25)
    mt(wt(17, 'drip')); mt(wt(17, 'drip', 1)); mt(wt(17, 'drip', 2))
    a(wt(18, 'giggling'), 'cheer', 0.4); a(wt(18, 'giggling'), 'tickle', 0.3)
    for k in range(7): a(wt(18, 'puddles') - 0.2 + 0.07 * k, 'pop', 0.25)
    a(wt(19, 'stomped'), 'boom', 0.45); a(wt(19, 'warmest'), 'stinger', 0.35)
    a(wt(20, 'Cocoa') - 0.1, 'whoosh', 0.45); fr(wt(20, 'froze'), 0.55); a(wt(20, 'solid'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
