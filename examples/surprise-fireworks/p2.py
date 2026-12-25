"""Part two: Ribbon is locked in a gray box; Ella gives Mister Peek one good surprise."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from elib import *


def shake_box(w, t, x, yb, s, locked=True, amp=1.0):
    put(w, gray_box(locked, 520), x + 8 * amp * math.sin(t * 31), yb, s=s, ang=2 * amp * math.sin(t * 23))


def S1(t):
    w = snowy(t)
    tla, tlo, tgr, tbo = wt(1, 'Last'), wt(1, 'locked'), wt(1, 'gray'), wt(1, 'box')
    draw_peek(w, t, 1300, GY, 0.75, 'frown', (12, 12))
    shake_box(w, t, 760, GY, 0.85, amp=0.6)
    draw_ella(w, t, 330, GY, 0.75, 'sad', (8, 8))
    c = camlerp(t, [(0, 900, 1900, 1.0), (tlo, 1100, 1800, 1.05), (tgr, 760, 2350, 1.5), (BOUNDS[1], 760, 2380, 1.6)])
    return gloom(cam(w, *c), 0.3), {}


def S2(t):
    w = snowy(t)
    top, tsa = wt(2, 'open'), wt(2, 'sad')
    shake_box(w, t, 900, GY, 0.9, amp=0.4)
    draw_ella(w, t, 470, GY, 0.95, 'sad', (60, 60))
    c = camlerp(t, [(BOUNDS[1], 700, 2100, 1.1), (tsa, 650, 2000, 1.35), (BOUNDS[2], 650, 2000, 1.4)])
    return desat(gloom(cam(w, *c), 0.25), 0.4), {}


def S3(t): return rside(t, ls(3), 'sad', gray=True)


def S4(t):
    w = snowy(None)
    tpi, tda, tma, tgo, tno = wt(4, 'piggy'), wt(4, 'Dad'), wt(4, 'mayor'), wt(4, 'golden'), wt(4, 'nope')
    put(w, gray_box(True, 520), 1050, GY, s=1.1)
    lx, ly = 1050, GY - 520 * 1.1 * 0.4
    draw_ella(w, t, 420, GY, 0.85, 'determined' if t < tno else 'sad', (90, 90))
    if tpi - 0.3 < t < tda:
        put(w, piggy(), 300, GY - 900, s=0.7 * ease_out_back(p_(t, tpi - 0.3, 0.3)) + 0.01, shadow=False)
    keys = ((tpi, (200, 200, 210), 0.5), (tda, (90, 150, 220), 0.6), (tma, GOLD, 1.4))
    for k, (tk, col, sz) in enumerate(keys):
        tend = keys[k + 1][0] if k < 2 else 99
        if tk + 0.1 < t < tend:
            u = ease_out(p_(t, tk + 0.1, 0.5))
            jig = 8 * math.sin(t * 40) if u >= 1 else 0
            put(w, key_spr(col), lerp(650, lx - 160 * sz, u) + jig, ly + 40, s=sz, shadow=False, anchor='c', ang=jig)
    big_word(w, 'NOPE', 810, 1300, p_(t, tno, 0.9), size=220, col=(255, 90, 110), rot=-6)
    c = camlerp(t, [(BOUNDS[3], 850, 2150, 1.2), (tma, 900, 2100, 1.05), (tno, 810, 1900, 1.0), (BOUNDS[4], 810, 1900, 1.0)])
    return cam(w, *c), {}


def S5(t):
    w = snowy(t, houses=False)
    tfo, tsn, tho, tli = wt(5, 'followed'), wt(5, 'snow'), wt(5, 'house'), wt(5, 'lights')
    put(w, dark_house(), 1150, GY - 200, s=0.9)
    put(w, footprints(), 700, GY + 60, s=0.8 * min(1, p_(t, tfo - 0.2, 1.0) + 0.01), shadow=False)
    x = lerp(200, 700, ease_io(p_(t, tfo, tho - tfo)))
    draw_ella(w, t, x, GY + 30, 0.6, 'determined', (20, 20), shadow=True)
    draw_rib(w, t, x - 180, GY + 50, 0.3, 'sad') if False else None
    c = camlerp(t, [(BOUNDS[4], 500, 2400, 1.3), (tsn, 600, 2300, 1.2), (tho, 1000, 1900, 1.0), (BOUNDS[5], 1100, 1800, 1.05)])
    return gloom(cam(w, *c), 0.25 + 0.2 * p_(t, tli, 0.5)), {}


def S6(t):
    w = gray_room().copy()
    tin, tal, top, tsu = wt(6, 'Inside'), wt(6, 'already'), wt(6, 'open'), wt(6, 'surprise')
    for k, (x, col) in enumerate(((230, (150, 150, 165)), (500, (140, 145, 160)), (1120, (160, 160, 175)), (1390, (145, 150, 165)))):
        put(w, plain_box(col, 300, True), x, GY - 20, s=0.95)
    draw_ella(w, t, 810, GY + 40, 0.7, 'sad', (8, 8))
    big_word(w, 'not one', 810, 1300, p_(t, tsu - 0.2, 1.0), size=140, col=(220, 222, 230), rot=-3)
    c = camlerp(t, [(BOUNDS[5], 810, 2000, 1.0), (top, 810, 2100, 1.1), (BOUNDS[6], 810, 2000, 1.05)])
    return desat(cam(w, *c), 0.4), {}


def S7(t):
    w = gray_room().copy()
    twa, tph, tbo, tfi, tHe = wt(7, 'wall'), wt(7, 'photo'), wt(7, 'boy'), wt(7, 'fireworks'), wt(7, 'head')
    put(w, boy_photo(), 560, 1700, s=1.2)
    draw_ella(w, t, 1250, GY, 0.85, 'shock' if t > tfi else 'sad', (8, 8))
    sparkles(w, 560, 1250, p_(t, tfi, 1.0), spread=250, seed=3, n=6, size=0.8)
    c = camlerp(t, [(BOUNDS[6], 900, 2000, 1.0), (tph, 600, 1450, 1.5), (tfi, 560, 1300, 1.8), (BOUNDS[7], 560, 1300, 1.85)])
    return cam(w, *c), {}


def S8(t):
    w = gray_room().copy()
    tme, tsa, tpa, tso = wt(8, 'me'), wt(8, 'said'), wt(8, 'party'), wt(8, 'surprised')
    put(w, boy_photo(), 300, 1700, s=0.9)
    x = lerp(1900, 1100, ease_out(p_(t, ls(8) - 0.3, 0.8)))
    draw_peek(w, t, x, GY, 0.95, 'soft', (12, 12))
    draw_ella(w, t, 450, GY, 0.7, 'shock' if t < tsa + 0.5 else 'sad', (8, 8))
    hx, hy = peek_head(1100, GY, 0.95)
    c = camlerp(t, [(BOUNDS[7], 810, 2000, 1.0), (tsa, 1000, 2000, 1.0), (tpa, 1100, hy + 250, 1.5), (BOUNDS[8], 1100, hy + 250, 1.6)])
    return vig(cam(w, *c), 0.3), {}


def S9(t):
    w = bg_home().copy()
    tfi, tbl, tca, twi, tev, tto = wt(9, 'fireworks'), wt(9, 'blew'), wt(9, 'cake'), wt(9, 'window'), wt(9, 'Everyone'), wt(9, 'too')
    put(w, rrect(420, 500, 30, (250, 250, 255), bevel=30), 1300, 1500, s=1.0, shadow=False)
    put(w, rrect(360, 440, 20, (150, 200, 250), bevel=20), 1300, 1470, s=1.0, shadow=False)
    put(w, table_spr(), 750, GY, s=1.0) if 'table_spr' in globals() else None
    hx, hy = folk_f(w, t, 420, GY, 0.85, 1, 'shock' if t > tfi - 0.2 else 'happy', fw=tfi - 0.15, cycles=2, fsize=1.3, seed=8)
    if t < tbl:
        put(w, cake(True), 800, GY - 700, s=0.8, shadow=False)
    else:
        u = ease_out(p_(t, tbl, 0.8))
        put(w, cake(False), lerp(800, 1350, u), GY - 700 - 1000 * math.sin(u * math.pi * 0.6), s=0.8 * (1 - 0.5 * u), ang=u * 200, shadow=False, anchor='c')
    for k, kd in enumerate(('mom', 'teacher', 'baker')):
        folk_f(w, t, 900 + k * 260, GY, 0.55, kd, 'sad' if t > tev else 'happy')
    big_word(w, 'too much!', 950, 1050, p_(t, tto, 1.0), size=130, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[8], 700, 2000, 1.05), (tbl, 900, 1800, 1.0), (tev, 1100, 2100, 1.1), (BOUNDS[9], 1000, 2000, 1.05)])
    return sepia(cam(w, *c)), {}


def S10(t):
    w = gray_room().copy()
    tno, tsu, tev = wt(10, 'nobody'), wt(10, 'surprised'), wt(10, 'even')
    draw_peek(w, t, 810, GY, 0.95, 'soft', (12, 12))
    hx, hy = peek_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[9], 810, hy + 400, 1.3), (tev, 810, hy + 220, 1.9), (BOUNDS[10], 810, hy + 220, 2.0)])
    return desat(vig(cam(w, *c), 0.4), 0.3), {}


def S11(t):
    w = gray_room().copy()
    tma, twa, tgo, tsu = wt(11, 'mad'), wt(11, 'wanted'), wt(11, 'good'), wt(11, 'surprise')
    face = 'soft' if t < twa else 'determined'
    hx, hy = draw_ella(w, t, 810, GY, 1.0, face, (8, 8) if t < twa else (90, 90))
    fx_, fy = ella_face_xy(810, GY, 1.0)
    if t > tsu:
        sparkles(w, 810, fy - 300, p_(t, tsu, 1.0), spread=300, seed=11, n=6, size=0.9)
    c = camlerp(t, [(BOUNDS[10], 810, fy + 300, 1.4), (tgo, 810, fy + 120, 2.0), (BOUNDS[11], 810, fy + 120, 2.1)])
    img = cam(w, *c)
    return Image.blend(img, Image.new('RGBA', img.size, (255, 200, 140, 255)), 0.15 * p_(t, twa, 0.6)), {}


def S12(t):
    w = snowy(t, houses=False)
    tca, tto, tve, tqu = wt(12, 'called'), wt(12, 'town'), wt(12, 'Very'), wt(12, 'quietly')
    put(w, dark_house(), 1250, GY - 150, s=0.75)
    kinds = [('baker', 0.5), ('mayor', 0.5), ('dad', 0.5), ('grandma', 0.5), (0, 0.45), ('teacher', 0.5)]
    for k, (kd, s) in enumerate(kinds):
        tk = tto + k * 0.15
        if t > tk:
            x = lerp(-200, 120 + k * 150, ease_out(p_(t, tk, 0.8)))
            folk_f(w, t, x, GY + 10, s, kd, 'happy', hop=30 * abs(math.sin((t - tk) * 6)) * (1 - p_(t, tk + 0.8, 0.2)))
    put(w, fence(), 600, GY + 60, s=0.6)
    draw_ella(w, t, 1000, GY + 60, 0.55, 'giggle' if t > tve else 'happy', (150, 30) if t > tve else (8, 8))
    big_word(w, 'shhh...', 600, 1500, p_(t, tve, 1.2), size=140, col=(255, 255, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[11], 900, 2000, 1.0), (tto, 700, 2100, 1.1), (tqu, 700, 2200, 1.3), (BOUNDS[12], 700, 2200, 1.35)])
    return gloom(cam(w, *c), 0.2), {}


def S13(t):
    w = snowy(t, houses=False)
    top, tdo, tju, tsh, tsu = wt(13, 'opened'), wt(13, 'door'), wt(13, 'jumped'), wt(13, 'shouted'), wt(13, 'surprise')
    put(w, dark_house(), 1100, GY - 150, s=1.0)
    if t > top:
        draw_peek(w, t, 1100, GY + 20, 0.6, 'shock' if t > tju else 'frown', (12, 12))
    kinds = [('baker', 0.45), ('mayor', 0.45), ('grandma', 0.45), (0, 0.4), ('teacher', 0.45), ('dad', 0.45)]
    for k, (kd, s) in enumerate(kinds):
        x = 120 + k * 135 if k < 3 else 1100 + (k - 2) * 160 + 120
        hop = 300 * math.sin(p_(t, tju + k * 0.05, 0.5) * math.pi) if t > tju else 0
        folk_f(w, t, x if k < 3 else min(x, 1560), GY + 60, s, kd, 'happy', hop=hop)
    draw_ella(w, t, 560, GY + 60, 0.5, 'giggle' if t > tju else 'happy', (150, 150) if t > tju else (8, 8), hop=300 * math.sin(p_(t, tju, 0.5) * math.pi) if t > tju else 0)
    put(w, fence(), 600, GY + 70, s=0.6 * (1 - p_(t, tju - 0.1, 0.15)) + 0.0001) if t < tju + 0.05 else None
    big_word(w, 'SURPRISE!', 810, 1100, p_(t, tsu, 1.0), size=200, col=(255, 214, 60), rot=-5)
    c = camlerp(t, [(BOUNDS[12], 1100, 2000, 1.2), (top, 1100, 1950, 1.25), (tju, 810, 2000, 1.0), (BOUNDS[13], 810, 1900, 1.0)])
    return cam(w, *c, shake=0.2 if 0 < t - tsu < 0.3 else 0, t=t), ({'confetti': tsu} if t > tsu else {})


def S14(t):
    w = snowy(t, houses=False)
    tey, twi, tmu, twg, tbo = wt(14, 'eyes'), wt(14, 'wide'), wt(14, 'mustache'), wt(14, 'wiggled'), wt(14, 'boom')
    face = 'shock' if t < tbo + 0.3 else 'laugh'
    sy = 1.0 + 0.02 * math.sin(t * 40) * (twg < t < tbo)
    hx, hy = draw_peek(w, t, 810, GY, 1.0, face, (12, 12) if t < tbo else (150, 150))
    hx2, hy2 = peek_head(810, GY, 1.0)
    fw_at(w, t, 840, hy + 60, tbo - 0.12, size=2.0, cycles=3, per=0.8, n=4, spread=400, seed=14)
    if t > twg - 0.05 and t < tbo:
        for sd in (-1, 1):
            big_word(w, '~', 810 + sd * 220, hy2 + 120, 1.0 * p_(t, twg, 0.3), size=120, col=(255, 255, 255), rot=sd * 20)
    c = camlerp(t, [(BOUNDS[13], 810, hy2 + 100, 1.8), (twi, 810, hy2 + 40, 2.3), (tmu, 810, hy2 + 140, 2.3), (tbo, 810, hy2 + 200, 1.0), (BOUNDS[14], 810, hy2 + 300, 1.0)])
    return cam(w, *c, shake=0.3 if 0 < t - tbo < 0.35 else 0, t=t), ({'flash': 0.5 * (1 - p_(t, tbo, 0.25))} if t > tbo else {})


def S15(t):
    w = snowy(t)
    tbi, tev, tlo, tbo, tpo = wt(15, 'biggest'), wt(15, 'ever'), wt(15, 'lock'), wt(15, 'box'), wt(15, 'popped')
    for k in range(7):
        fw_at(w, t, 120 + k * 230, 1400 + (k % 2) * 200, tbi - 0.2 + k * 0.1, size=1.4, cycles=4, per=0.9, n=2, spread=300, seed=150 + k)
    if t < tpo:
        shake_box(w, t, 810, GY, 0.9, amp=1.0 * p_(t, tlo, 0.3))
    else:
        put(w, gray_box(False, 520), 810, GY, s=0.9)
        u = ease_out_back(p_(t, tpo, 0.4))
        draw_rib(w, t, 810, GY - 300 * 0.9 * u, 0.5, 'cheer', lid=60, hop=0, shadow=False)
        put(w, rrect(150, 140, 30, (170, 176, 190), bevel=20, spec=0.9), 810 + 500 * u, GY - 700 * math.sin(u * 2), s=0.8, ang=u * 300, shadow=False, anchor='c')
        poof(w, 810, GY - 350, p_(t, tpo, 0.5), size=0.6, seed=4)
    c = camlerp(t, [(BOUNDS[14], 810, 1500, 1.0), (tev, 810, 1650, 1.0), (tlo, 810, 2350, 1.5), (BOUNDS[15], 810, 2350, 1.55)])
    return night(cam(w, *c), 0.35), ({'confetti': tpo} if t > tpo else {})


def S16(t): return rside(t, ls(16), 'cheer')


def S17(t):
    w = snowy(t)
    tla, tha, tbi, tfe = wt(17, 'laughed'), wt(17, 'hard'), wt(17, 'binoculars'), wt(17, 'fell')
    fell = t > tfe - 0.1
    draw_peek(w, t, 810, GY, 0.95, 'laugh', (150, 150) if t > tha else (40, 40), bino=None if fell else 'chest', hop=40 * abs(math.sin(t * 7)) if t > tla else 0)
    if fell:
        u = ease_in(p_(t, tfe - 0.1, 0.4))
        put(w, binoculars(360), 810 + 100 * u, lerp(GY - 980 * 0.95, GY - 120, u), s=0.95, ang=60 * u, shadow=False, anchor='c')
        if u >= 1:
            big_word(w, 'CLONK!', 1150, 2350, p_(t, tfe + 0.3, 0.8), size=110, col=(255, 255, 255), rot=8)
    draw_ella(w, t, 300, GY, 0.6, 'giggle', (150, 150))
    draw_rib(w, t, 1350, GY, 0.45, 'cheer', lid=50 * abs(math.sin(t * 5)))
    c = camlerp(t, [(BOUNDS[16], 810, 1700, 1.15), (tbi, 850, 2000, 1.1), (BOUNDS[17], 850, 2100, 1.15)])
    return cam(w, *c), {}


def S18(t):
    w = snowy(t)
    thi, tpr, tch, tne, tpe = wt(18, 'hides'), wt(18, 'presents'), wt(18, 'Christmas'), wt(18, 'never'), wt(18, 'peeks')
    put(w, xmas_tree(), 1250, GY - 40, s=0.8)
    # Peek tucks presents behind the tree, then covers his eyes
    cover = t > tne - 0.1
    draw_peek(w, t, 700, GY, 0.85, 'smile', (150, 150) if cover else (40, 40), bino=None)
    if cover:
        hx, hy = peek_head(700, GY, 0.85)
        for sd in (-1, 1):
            put(w, ellipse(150, 120, PK_SKIN, bevel=40, spec=0.5), 700 + sd * 80, hy + 20, s=0.85, shadow=False, anchor='c')
    for k, col in enumerate(((90, 170, 250), (130, 220, 110), (255, 150, 60))):
        tk = thi + k * 0.35
        u = ease_out(p_(t, tk, 0.6))
        put(w, gift(col), lerp(800, 1350 + (k - 1) * 160, u), GY - 20, s=0.6)
    for k, kd in enumerate((0, 1)):
        folk_f(w, t, 200 + k * 200, GY, 0.5, kd, 'happy', hop=60 * abs(math.sin(t * 5 + k)))
    c = camlerp(t, [(BOUNDS[17], 900, 2000, 1.0), (tch, 900, 2000, 1.0), (tne, 700, 1700, 1.4), (BOUNDS[18], 700, 1650, 1.5)])
    return cam(w, *c), {}


def S19(t): return rside(t, ls(19), 'cheer')


def S20(t):
    w = snowy(t)
    tni, tpr, twa, tdo = wt(20, 'night'), wt(20, 'present'), wt(20, 'waiting'), wt(20, 'doorstep')
    put(w, dark_house(True), 810, GY - 60, s=1.2)
    if t > tpr - 0.2:
        put(w, plain_box((120, 200, 120), 260), 810, GY + 60, s=1.0 * ease_out_back(p_(t, tpr - 0.2, 0.4)) + 0.01)
    c = camlerp(t, [(BOUNDS[19], 810, 1700, 1.0), (tpr, 810, 2300, 1.3), (BOUNDS[20], 810, 2500, 1.7)])
    return night(cam(w, *c), 0.7), {}


def S21(t):
    w = snowy(t)
    tgi = wt(21, 'giggling')
    put(w, dark_house(True), 810, GY - 60, s=1.2)
    wig = 1.0 if t > tgi - 0.1 else 0.3
    put(w, plain_box((120, 200, 120), 260), 810 + 10 * wig * math.sin(t * 30), GY + 60, s=1.0, ang=4 * wig * math.sin(t * 22))
    if t > tgi:
        for k in range(3):
            big_word(w, 'hee', 600 + k * 200, 2350 - k * 120, p_(t, tgi + k * 0.2, 0.7), size=90, col=(255, 230, 120), rot=(k - 1) * 12)
    c = camlerp(t, [(BOUNDS[20], 810, 2500, 1.7), (BOUNDS[21], 810, 2450, 2.1)])
    img = cam(w, *c)
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return night(img, 0.7), fx


def CARD(t): return ecard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def fw(tt, g=0.45): a(tt, 'whoosh', g * 0.5, -0.12); a(tt, 'pop', g); a(tt, 'sparkle', g * 0.6, 0.15)
    a(wt(1, 'locked'), 'stinger', 0.3); a(wt(1, 'box'), 'rumble', 0.25)
    a(wt(2, 'sad'), 'trombone', 0.25)
    a(ls(3), 'rumble', 0.3); a(ls(3), 'trombone', 0.3, 0.3)
    for w_ in ('piggy', 'Dad', 'mayor'): a(wt(4, w_) + 0.4, 'tick', 0.45); a(wt(4, w_) + 0.55, 'tick', 0.35)
    a(wt(4, 'nope'), 'trombone', 0.35)
    a(wt(5, 'followed'), 'wind', 0.25); a(wt(5, 'lights'), 'stinger', 0.3)
    a(wt(6, 'surprise'), 'wind', 0.2)
    a(wt(7, 'photo'), 'whoosh', 0.3); a(wt(7, 'fireworks'), 'sparkle', 0.35)
    a(wt(8, 'me'), 'whoosh', 0.25)
    fw(wt(9, 'fireworks'), 0.4); a(wt(9, 'blew'), 'boom', 0.4); a(wt(9, 'window'), 'pop', 0.4); a(wt(9, 'too'), 'trombone', 0.3)
    a(wt(11, 'wanted'), 'sparkle', 0.35); a(wt(11, 'surprise'), 'sparkle', 0.4)
    for k in range(6): a(wt(12, 'town') + 0.15 * k, 'tick', 0.2)
    a(wt(13, 'opened'), 'whoosh', 0.3); a(wt(13, 'jumped'), 'cheer', 0.5); a(wt(13, 'surprise'), 'pop', 0.5); fw(wt(13, 'surprise'), 0.3)
    a(wt(14, 'wide'), 'pop', 0.35); a(wt(14, 'wiggled'), 'tickle', 0.35); a(wt(14, 'boom'), 'boom', 0.55); a(wt(14, 'boom'), 'flash', 0.4)
    for k in range(3): fw(wt(14, 'boom') + 0.8 * k, 0.5 - 0.06 * k)
    for k in range(7): fw(wt(15, 'biggest') - 0.2 + 0.1 * k, 0.3)
    a(wt(15, 'popped'), 'pop', 0.6); a(wt(15, 'popped'), 'cheer', 0.4)
    for i in (16, 19):
        a(ls(i), 'pop', 0.5, -0.05); fw(ls(i) + 0.05, 0.4); a(ls(i), 'cheer', 0.25, 0.1)
    a(wt(17, 'laughed'), 'cheer', 0.3); a(wt(17, 'fell') + 0.3, 'boom', 0.3)
    for k in range(3): a(wt(18, 'hides') + 0.35 * k, 'whoosh', 0.25)
    a(wt(18, 'never'), 'tickle', 0.3)
    a(wt(20, 'present'), 'pop', 0.35); a(wt(20, 'doorstep'), 'stinger', 0.3)
    a(wt(21, 'giggling'), 'tickle', 0.5); a(wt(21, 'giggling'), 'stinger', 0.35, 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); fw(b + 0.15, 0.4); fw(b + 1.05, 0.35)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
