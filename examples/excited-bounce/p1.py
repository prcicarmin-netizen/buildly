"""Part one: when you get excited, you bounce like a rubber ball."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from klib import *


def S1(t):
    w = snowy(t)
    tex, tbo, tru, tba = wt(1, 'excited'), wt(1, 'bounce'), wt(1, 'rubber'), wt(1, 'ball')
    # a present lands in front of Kai, he gets excited and bounces
    if t > tex - 0.6:
        put(w, gold_box(), 1150, GY - drop_in(t, tex - 0.2, 0.4, 1600), s=0.55)
    face = 'shock' if tex - 0.2 < t < tbo else ('giggle' if t > tbo else 'happy')
    hop = bnc(t, tbo, 520, 0.6)
    draw_kai(w, t, 560, GY, 0.85, face, (150, 150) if t > tex else (8, 8), hop=hop, sq=sq_of(t, tbo, 0.6))
    big_word(w, 'BOING!', 600, 900, p_(t, tru, 1.0), size=200, col=(255, 110, 150), rot=-6)
    c = camlerp(t, [(0, 810, 1950, 1.05), (tex, 760, 1950, 1.15), (tbo, 700, 1700, 1.05), (BOUNDS[1], 700, 1700, 1.05)])
    return cam(w, *c, t=t), {}


def S2(t):
    w = snowy(t)
    tk, tg, tti, tbo = wt(2, 'Kai'), wt(2, 'Gumdrop'), wt(2, 'tiniest'), wt(2, 'bounciest')
    wave = (150 + 22 * math.sin(t * 10)) if tk - 0.3 <= t < tg - 0.2 else 8
    draw_kai(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 500, 90, (240, 246, 255), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)   # snow mound
    if t > tg - 0.35:
        hop = drop_in(t, tg, 0.35, 1500) + bnc(t, tbo, 300, 0.4, 4)
        draw_gum(w, t, 1150, GY - 480, 0.6, 'cheer' if t > tg + 0.2 else 'shock', hop=hop, sy=sq_of(t, tbo, 0.4, 4) - 0.2 * boing(t, tg), shadow=False)
        poof(w, 1150, GY - 540, p_(t, tg, 0.5), size=0.5, seed=2)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tg - 0.3, 700, 1980, 1.2), (tg + 0.2, 900, 2100, 1.3), (tti, 1120, 2122, 1.9), (BOUNDS[2], 1140, 2122, 1.9)])
    return cam(w, *c), {}


def S3(t): return gside(t, ls(3), 'cheer')


def S4(t):
    w = snowy(t, houses=False)
    tsa, tso, tbo, tca = wt(4, 'sale'), wt(4, 'socks'), wt(4, 'bounced'), wt(4, 'car')
    put(w, sale_sign(), 1250, 1900 - 60 * ease_out_back(p_(t, tsa - 0.2, 0.3)), s=0.9 * ease_out_back(p_(t, tsa - 0.2, 0.3)) + 0.01, shadow=False)
    if t > tso:
        for k in range(5):
            u = p_(t, tso + k * 0.08, 0.9)
            put(w, sock_spr(((255, 120, 160), (120, 200, 255), (255, 220, 70), (150, 230, 120), (200, 140, 255))[k]),
                1250 + (k - 2) * 160 * u, 1800 - 500 * math.sin(u * math.pi * 0.8), s=0.7, ang=k * 50 * u, shadow=False, anchor='c')
    put(w, car_spr((90, 150, 220)), 810, GY, s=0.85)
    u = ease_io(p_(t, tbo, 1.3))
    x = lerp(250, 1350, u)
    hop = 1200 * math.sin(u * math.pi) if 0 < u < 1 else 0
    folk_b(w, t, x, GY, 0.85, 'dad', 'happy', hop=hop, sq=1 - 0.15 * boing(t, tbo + 1.3))
    if t > tbo:
        big_word(w, 'BOING!', 810, 1000, p_(t, tbo + 0.3, 1.0), size=170, col=(255, 110, 150), rot=5)
    c = camlerp(t, [(BOUNDS[3], 900, 1900, 1.15), (tso + 0.4, 1000, 1800, 1.15), (tbo, 810, 1850, 1.0), (BOUNDS[4], 900, 1950, 1.05)])
    return cam(w, *c), {}


def S5(t):
    w = bg_class().copy()
    tsa, tho, tcl, tbo, tce = wt(5, 'said'), wt(5, 'homework'), wt(5, 'class'), wt(5, 'bounced'), wt(5, 'ceiling')
    folk_b(w, t, 1330, GY, 0.85, 'teacher', 'happy')
    if t > tho:
        big_word(w, 'NO HOMEWORK!', 1100, 1300, p_(t, tho, 1.2), size=110, col=(255, 214, 60), rot=-4)
    for k in range(4):
        x = 200 + k * 260
        tb = tbo + k * 0.07
        hop = 0
        if t > tb:
            u = (t - tb) / 0.9
            hop = 1500 * math.sin(min(1, u) * math.pi / 2) if u < 1 else 1500 - 60 * abs(math.sin((t - tb) * 6))
            hop = min(hop, 1500)
        folk_b(w, t, x, GY, 0.6, k, 'happy', hop=hop)
    if t > tce:
        big_word(w, 'BONK!', 500, 520, p_(t, tce, 0.8), size=150, col=(255, 255, 255), rot=8)
    c = camlerp(t, [(BOUNDS[4], 900, 2000, 1.15), (tho, 1150, 1900, 1.2), (tbo, 700, 1700, 1.0), (BOUNDS[5], 700, 1440, 1.0)])
    return cam(w, *c, shake=0.25 if 0 < t - tce < 0.3 else 0, t=t), {}


def S6(t):
    w = snowy(t)
    twon, tbi, tbo, tro = wt(6, 'won'), wt(6, 'bingo'), wt(6, 'bounced'), wt(6, 'roof')
    put(w, bakery(), 1150, GY, s=1.0)
    if tbi - 0.2 < t < tbo + 0.2:
        put(w, bingo_card(), 420, 1700, s=0.8 * ease_out_back(p_(t, tbi - 0.2, 0.3)), ang=6 * math.sin(t * 8), shadow=False, anchor='c')
    u = ease_io(p_(t, tbo, 1.6))
    x = lerp(420, 1150, u)
    base = lerp(GY, GY - 680, u)
    hop = 1100 * math.sin(u * math.pi) if 0 < u < 1 else 0
    folk_b(w, t, x, base, 0.7, 'grandma', 'happy', hop=hop)
    if t > twon:
        big_word(w, 'BINGO!', 420, 1250, p_(t, twon + 0.2, 1.0), size=150, col=(255, 214, 60), rot=-6)
    c = camlerp(t, [(BOUNDS[5], 600, 2050, 1.2), (tbo, 800, 1900, 1.0), (tro, 1100, 1600, 1.15), (BOUNDS[6], 1100, 1600, 1.2)])
    return cam(w, *c), {}


def S7(t):
    w = snowy(t)
    tsq = wt(7, 'squirrel')
    tb = [wt(7, 'boing', k) for k in range(3)]
    ttr = wt(7, 'tree')
    put(w, snow_tree(1), 1180, GY, s=2.6)
    put(w, squirrel(), 1180, 1250, s=0.8, shadow=False)
    # dog bounces higher and higher, then lands in the tree
    if t < tb[0]:
        x, hop = 450, 0
    else:
        k = min(2, sum(1 for b in tb if t >= b) - 1)
        u = clamp01((t - tb[k]) / 0.45)
        x = 450 + k * 150 + (150 * u if k < 2 else 0)
        hop = (400 + k * 350) * math.sin(u * math.pi)
        if t > ttr - 0.3:
            v = ease_io(p_(t, ttr - 0.3, 0.6))
            x = lerp(750, 1100, v); hop = lerp(0, GY - 1550, v) + 300 * math.sin(v * math.pi)
    folk_b(w, t, x, GY, 0.55, 'dog', hop=hop)
    for k in range(3):
        big_word(w, 'boing', 450 + k * 200, 2000 - k * 300, p_(t, tb[k], 0.7), size=120, col=(255, 110, 150), rot=(k - 1) * 8)
    c = camlerp(t, [(BOUNDS[6], 800, 2000, 1.1), (tsq, 1000, 1700, 1.1), (tb[0], 700, 2000, 1.05), (ttr, 1000, 1700, 1.05), (BOUNDS[7], 1050, 1600, 1.2)])
    return cam(w, *c), {}


def S8(t): return gside(t, ls(8), 'cheer')


def S9(t):
    w = snowy(None)
    tsn, tlo, tst, tso = wt(9, 'snowy'), wt(9, 'long'), wt(9, 'sticky'), wt(9, 'sound')
    face = 'shock' if t > tst else 'happy'
    draw_kai(w, t, 450, GY, 0.8, face, (40, 40) if t > tst else (8, 8))
    draw_gum(w, t, 900, GY, 0.5, 'shock' if t > tst else 'happy')
    # a long strip of tape unrolls across the street from the right
    u = ease_out(p_(t, tlo - 0.2, 1.4))
    if u > 0:
        ln = int(40 + u * 1400) // 20 * 20
        put(w, rrect(ln, 60, 10, TAPE, bevel=10, spec=0.6), 1620 - ln / 2, GY + 40, s=1, shadow=False)
    big_word(w, 'SHHHRRIP!', 1100, 1500, p_(t, tso, 1.2), size=130, col=TAPE, rot=-4)
    c = camlerp(t, [(BOUNDS[8], 700, 2000, 1.1), (tlo, 810, 2050, 1.05), (BOUNDS[9], 900, 2100, 1.1)])
    return gloom(cam(w, *c), 0.3 * p_(t, tst, 0.6)), {}


def S10(t):
    w = snowy(None)
    tms, tta, tti, tne, tsm = wt(10, 'Mister'), wt(10, 'tape'), wt(10, 'tire'), wt(10, 'never'), wt(10, 'smiled')
    rx = lerp(2200, 1240, ease_out(p_(t, ls(10) - 0.2, 1.2)))
    put(w, tape_roll(900), rx, GY + 20, s=1.0 + 0.1 * boing(t, tti), ang=(rx - 1240) * 0.2, shadow=True)
    draw_stick(w, t, 560, GY, 0.95, 'frown', (12, 12))
    hx, hy = stick_head(560, GY, 0.95)
    c = camlerp(t, [(BOUNDS[9], 810, 2150, 1.0), (tms + 0.3, 700, 2100, 1.0), (tta, 1000, 2100, 1.0), (tti + 0.3, 1100, 2200, 1.1), (tne - 0.1, 560, hy + 100, 1.4), (tsm, 560, hy + 80, 2.0), (BOUNDS[10], 560, hy + 80, 2.1)])
    return gloom(vig(cam(w, *c, shake=0.15 if 0 < t - tms < 0.25 else 0, t=t), 0.3), 0.4), {}


def S11(t):
    w = snowy(None)
    tb, tm, td = wt(11, "baker's"), wt(11, "mayor's"), wt(11, "dog's")
    draw_stick(w, t, 1380, GY, 0.62, 'frown', (12, 60), roll=True)
    for (x, kind, s, tt) in ((260, 'baker', 0.62, tb), (640, 'mayor', 0.62, tm), (1060, 'dog', 0.5, td)):
        taped = t > tt + 0.1
        folk_b(w, t, x, GY, s, kind, 'sad' if taped else 'happy', taped=False)
        if t > tt - 0.1:
            q = ease_out_back(p_(t, tt - 0.1, 0.25))
            put(w, tape_strip(int(320 * s / 0.62), 80), x, GY + 20 - 600 * (1 - q), s=1, shadow=False)
            poof(w, x, GY, p_(t, tt + 0.1, 0.5), size=0.4, seed=int(x))
    c = camlerp(t, [(BOUNDS[10], 810, 2050, 1.0), (tb, 400, 2250, 1.4), (tm - 0.2, 650, 2250, 1.4), (td - 0.2, 830, 2400, 1.45), (BOUNDS[11], 830, 2400, 1.5)])
    return gloom(cam(w, *c), 0.4), {}


def S12(t): return gside(t, ls(12), 'sad', confetti=False)


def S13(t):
    w = snowy(None)
    tta, tdo, tsq = wt(13, 'taped'), wt(13, 'down'), wt(13, 'squish')
    draw_stick(w, t, 1250, GY, 0.7, 'frown', (12, 60), roll=True)
    sq = 1 - 0.18 * ease_out(p_(t, tsq, 0.2)) + 0.05 * boing(t, tsq + 0.2)
    draw_kai(w, t, 480, GY, 0.85, 'shock' if t > tta else 'happy', (40, 40), sq=sq)
    if t > tta - 0.1:
        q = ease_out_back(p_(t, tta - 0.1, 0.3))
        put(w, tape_strip(420, 90), 480, GY + 20 - 700 * (1 - q), s=1, shadow=False)
    big_word(w, 'squish', 480, 2300, p_(t, tsq, 1.0), size=130, col=TAPE, rot=-5)
    c = camlerp(t, [(BOUNDS[12], 900, 2000, 1.05), (tta, 600, 2300, 1.3), (tsq, 480, 2550, 1.6), (BOUNDS[13], 480, 2550, 1.6)])
    return gloom(cam(w, *c), 0.4), {}


def S14(t):
    tla, tno, tsn = wt(14, 'landed'), wt(14, 'nose'), wt(14, 'snowing')
    w = snowy(t if t > tsn - 0.3 else None)
    face = 'shock' if t > tno else 'sad'
    if t > tsn:
        face = 'giggle'
    draw_kai(w, t, 700, GY, 1.0, face, (150, 150) if t > tsn else (20, 20))
    hx, hy = kai_head_xy(700, GY, 1.0)
    u = p_(t, ls(14), tno - ls(14))
    fx_, fy_ = lerp(1200, hx, u) + 80 * math.sin(u * 9), lerp(900, hy + 60, u)
    if t < tsn:
        put(w, star_spr((235, 245, 255)), fx_, fy_, s=0.5, ang=t * 60, shadow=False, anchor='c')
    if t > tno:
        sparkles(w, hx, hy + 60, p_(t, tno, 0.8), spread=200, seed=14, n=5)
    big_word(w, "IT'S SNOWING!", 810, 1200, p_(t, tsn, 1.2), size=120, col=(220, 240, 255), rot=-4)
    c = camlerp(t, [(BOUNDS[13], 800, 2000, 1.1), (tla, hx, hy + 200, 1.6), (tno, hx, hy + 150, 2.0), (tsn, 750, 1800, 1.1), (BOUNDS[14], 750, 1800, 1.1)])
    return gloom(cam(w, *c), 0.3 * (1 - p_(t, tsn, 0.5))), {}


def S15(t):
    w = snowy(t)
    tex, tbo, tsh = wt(15, 'excited'), wt(15, 'bounced'), wt(15, 'shoes')
    put(w, shoes_spr(True), 700, GY + 10, s=0.9, shadow=False)
    out = t > tbo
    hop = bnc(t, tbo, 1100, 0.9)
    draw_kai(w, t, 700, GY - 30, 0.85, 'giggle' if t > tex else 'shock', (150, 150), hop=hop, shoes=not out, sq=sq_of(t, tbo, 0.9))
    if out:
        poof(w, 700, GY, p_(t, tbo, 0.5), size=0.6, seed=15)
        big_word(w, 'POP!', 700, 2300, p_(t, tbo, 0.8), size=170, col=(255, 214, 60), rot=6)
    c = camlerp(t, [(BOUNDS[14], 750, 2000, 1.15), (tbo, 750, 1700, 1.0), (tsh, 750, 1600, 1.0), (BOUNDS[15], 750, 1650, 1.0)])
    return cam(w, *c), ({'confetti': tbo} if out else {})


def S16(t): return gside(t, ls(16), 'cheer')


def S17(t):
    w = snowy(t)
    tsh, tlo, tup, tsn = wt(17, 'shouted'), wt(17, 'look'), wt(17, 'up'), wt(17, 'snowing')
    for (x, kind, s) in ((1000, 'baker', 0.6), (1350, 'mayor', 0.6)):
        folk_b(w, t, x, GY, s, kind, 'happy' if t > tup else 'sad', taped=True)
    draw_kai(w, t, 420, GY - 30, 0.85, 'talk' if tsh < t < tsn + 0.5 else 'giggle', (150, 150) if t > tlo else (40, 100), shoes=False, hop=bnc(t, tup, 200, 0.5))
    big_word(w, 'LOOK UP!', 810, 1300, p_(t, tlo, 1.2), size=160, col=(255, 214, 60), rot=-5)
    c = camlerp(t, [(BOUNDS[16], 600, 2050, 1.2), (tlo, 810, 1900, 1.0), (BOUNDS[17], 810, 1900, 1.0)])
    return cam(w, *c), {}


def S18(t):
    w = snowy(t)
    tp = [wt(18, 'Pop', k) for k in range(3)]
    tto, tbo, tso = wt(18, 'town'), wt(18, 'bounced'), wt(18, 'socks')
    kinds = [('baker', 0.55), ('mayor', 0.55), ('dog', 0.45), ('mom', 0.55), (0, 0.5), ('teacher', 0.55), (1, 0.5)]
    for k, (kd, s) in enumerate(kinds):
        x = 140 + k * 225
        t0 = tp[k] if k < 3 else tbo + (k - 3) * 0.12
        put(w, shoes_spr(True), x, GY + 20, s=0.5, shadow=False)
        hop = bnc(t, t0, 650 + 80 * (k % 3), 0.7)
        folk_b(w, t, x, GY - 20, s, kd, 'happy' if t > t0 else 'sad', hop=hop)
        if t > t0:
            poof(w, x, GY, p_(t, t0, 0.5), size=0.35, seed=k)
    for k in range(3):
        big_word(w, 'POP!', 140 + k * 225, 1700 - k * 80, p_(t, tp[k], 0.7), size=130, col=(255, 214, 60), rot=(k - 1) * 8)
    big_word(w, 'SOCKS!', 810, 1300, p_(t, tso, 1.2), size=160, col=(255, 120, 160), rot=5)
    c = camlerp(t, [(BOUNDS[17], 400, 2250, 1.4), (tp[2], 620, 2250, 1.4), (tbo, 810, 2000, 1.0), (BOUNDS[18], 810, 2000, 1.0)])
    return cam(w, *c), ({'confetti': tbo} if t > tbo else {})


def S19(t):
    w = snowy(t)
    tre, tfi, tst, tbo, tto = wt(19, 'red'), wt(19, 'Fine'), wt(19, 'stick'), wt(19, 'bounciest'), wt(19, 'town')
    draw_stick(w, t, 810, GY, 0.95, 'talk' if tfi < t < tbo else 'frown', (12, 60), roll=True, red=ease_io(p_(t, tre - 0.1, 0.6)))
    draw_gum(w, t, 250, GY, 0.55, 'shock' if t > tbo else 'happy', hop=bnc(t, ls(19), 120, 0.5) if t < tbo else 0)
    hx, hy = stick_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[18], 810, 2100, 1.0), (tre, 810, hy + 250, 1.6), (tbo - 0.1, 810, hy + 250, 1.65), (tbo + 0.4, 330, 2550, 1.6), (BOUNDS[19], 330, 2550, 1.7)])
    return vig(cam(w, *c, shake=0.2 if 0 < t - tre < 0.3 else 0, t=t), 0.3), {}


def S20(t):
    w = snowy(t)
    tsw, tst, ttop, ttr, tsa, tsta = wt(20, 'swung'), wt(20, 'stuck'), wt(20, 'top'), wt(20, 'tree'), wt(20, 'sad'), wt(20, 'star')
    tx, ty = town_tree(w, 1150, GY - 40, 1.1)
    draw_stick(w, t, 300, GY, 0.7, 'frown', (12, 60), roll=True, point=t > tsw)
    draw_kai(w, t, 680, GY, 0.55, 'shock' if t > tst else 'happy', (40, 40), shoes=False)
    # Gumdrop flies from the ground to the treetop with a tape strip
    u = ease_io(p_(t, tsw + 0.2, ttop - tsw))
    if u < 1:
        gx, gy = lerp(800, tx, u), lerp(GY, ty + 80, u) - 500 * math.sin(u * math.pi)
        draw_gum(w, t, gx, gy, 0.45, 'shock', ang=u * 360, shadow=u < 0.05)
        if t > tsw:
            put(w, tape_strip(260, 60, int(t * 200) % 360), gx, gy - 100, s=1, shadow=False, anchor='c')
    else:
        taped_gum(w, t, tx, ty - 120, 0.45, 'flat' if t < tsa else 'sad')
        sparkles(w, tx, ty + 80, p_(t, ttop, 0.8), spread=200, seed=20, n=5)
    c = camlerp(t, [(BOUNDS[19], 700, 2050, 1.0), (tsw, 700, 2050, 1.0), (ttop, 1000, 1500, 1.0), (ttr, tx, ty + 250, 1.5), (tsta, tx, ty + 80, 2.0), (BOUNDS[20], tx, ty + 80, 2.1)])
    img = cam(w, *c, shake=0.2 if 0 < t - ttop < 0.3 else 0, t=t)
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tsa, 0.5)), fx


def CARD(t): return kcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def bo(tt, g=0.4): a(tt, 'pop', g); a(tt, 'whoosh', g * 0.6, 0.02)
    a(wt(1, 'excited') - 0.2, 'poof', 0.3); bo(wt(1, 'bounce')); bo(wt(1, 'bounce') + 0.6); a(wt(1, 'rubber'), 'sparkle', 0.3); bo(wt(1, 'bounce') + 1.2)
    a(wt(2, 'Kai'), 'pop', 0.3); a(wt(2, 'Gumdrop'), 'whoosh', 0.35, -0.3); a(wt(2, 'Gumdrop'), 'pop', 0.5)
    for k in range(4): a(wt(2, 'bounciest') + 0.4 * k, 'pop', 0.3)
    for i in (3, 8, 16):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
        for k in range(1, 3): a(ls(i) + 0.32 * k, 'pop', 0.3)
    a(ls(12), 'trombone', 0.3, 0.2)
    a(wt(4, 'sale'), 'pop', 0.4); a(wt(4, 'socks'), 'sparkle', 0.4); bo(wt(4, 'bounced'), 0.5); a(wt(4, 'bounced') + 1.3, 'pop', 0.4)
    a(wt(5, 'homework'), 'cheer', 0.35); bo(wt(5, 'bounced'), 0.5); a(wt(5, 'ceiling'), 'boom', 0.4)
    a(wt(6, 'bingo'), 'cheer', 0.3); bo(wt(6, 'bounced'), 0.5); a(wt(6, 'roof'), 'pop', 0.4)
    for k in range(3): bo(wt(7, 'boing', k), 0.35 + 0.05 * k)
    a(wt(7, 'tree'), 'whoosh', 0.4); a(wt(7, 'tree') + 0.3, 'pop', 0.4)
    a(wt(9, 'long'), 'rolling', 0.35); a(wt(9, 'sticky'), 'wind', 0.25); a(wt(9, 'sound'), 'stinger', 0.3)
    a(wt(10, 'Mister'), 'boom', 0.4); a(wt(10, 'Mister'), 'stinger', 0.3); a(wt(10, 'tire'), 'rumble', 0.35); a(wt(10, 'never'), 'wind', 0.25)
    for w_ in ("baker's", "mayor's", "dog's"): a(wt(11, w_), 'poof', 0.4); a(wt(11, w_) + 0.1, 'pop', 0.3)
    a(wt(13, 'taped'), 'poof', 0.4); a(wt(13, 'squish'), 'trombone', 0.35)
    a(wt(14, 'landed'), 'sparkle', 0.3); a(wt(14, 'nose'), 'tick', 0.4); a(wt(14, 'snowing'), 'sparkle', 0.5)
    bo(wt(15, 'bounced'), 0.55); a(wt(15, 'bounced'), 'cheer', 0.3); bo(wt(15, 'bounced') + 0.9, 0.4); bo(wt(15, 'bounced') + 1.8, 0.35)
    a(wt(17, 'look'), 'whoosh', 0.3); a(wt(17, 'snowing'), 'sparkle', 0.4)
    for k in range(3): a(wt(18, 'Pop', k), 'pop', 0.55); a(wt(18, 'Pop', k), 'poof', 0.3)
    a(wt(18, 'bounced'), 'cheer', 0.45)
    for k in range(4): a(wt(18, 'bounced') + 0.12 * k, 'pop', 0.3)
    a(wt(19, 'red'), 'rumble', 0.35); a(wt(19, 'bounciest'), 'stinger', 0.35)
    a(wt(20, 'swung'), 'whoosh', 0.45); a(wt(20, 'top'), 'pop', 0.5); a(wt(20, 'stuck'), 'poof', 0.35); a(wt(20, 'star'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
