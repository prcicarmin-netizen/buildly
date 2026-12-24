"""Part two: Gumdrop is taped to the Christmas tree; Mister Stickler's lonely birthday."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from klib import *
from tr_cast import cake


def nsnow(t, houses=True):
    return snowy(t, houses)


def S1(t):
    w = nsnow(t)
    tst, tta, tgu, tto, ttr = wt(1, 'Stickler'), wt(1, 'taped'), wt(1, 'Gumdrop'), wt(1, 'top'), wt(1, 'tree')
    tx, ty = town_tree(w, 1100, GY - 40, 1.1)
    x = lerp(450, -300, ease_io(p_(t, tgu, 2.0)))
    draw_stick(w, t, x, GY, 0.7, 'frown', (12, 60), roll=True, flip=True)
    taped_gum(w, t, tx, ty - 120, 0.45, 'sad')
    if t > tta:
        sparkles(w, tx, ty + 80, p_(t, tta, 0.8), spread=200, seed=1, n=5)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tgu, 900, 1800, 1.0), (tto, tx, ty + 300, 1.5), (BOUNDS[1], tx, ty + 120, 1.9)])
    return cam(w, *c), {}


def S2(t):
    w = nsnow(t)
    tch, tev, tst, tsa = wt(2, 'Christmas'), wt(2, 'Eve'), wt(2, 'star'), wt(2, 'sad')
    tx, ty = town_tree(w, 1100, GY - 40, 1.1)
    taped_gum(w, t, tx, ty - 120, 0.45, 'sad')
    for (x, kind, s) in ((160, 'mom', 0.55), (380, 'mayor', 0.55), (560, 1, 0.5), (240, 'dog', 0.42)):
        folk_b(w, t, x, GY, s, kind, 'sad')
    draw_kai(w, t, 760, GY, 0.6, 'sad', (8, 8))
    c = camlerp(t, [(BOUNDS[1], 810, 1900, 1.0), (tst - 0.3, 810, 1900, 1.0), (tst + 0.2, tx, ty + 200, 1.6), (tsa, tx, ty + 120, 2.0), (BOUNDS[2], tx, ty + 120, 2.05)])
    return night(cam(w, *c), 0.8 * p_(t, tch - 0.3, 0.8)), {}


def S3(t): return gside(t, ls(3), 'sad', confetti=False, dark=0.8)


def S4(t):
    w = nsnow(t)
    tp = [wt(4, 'pulled', k) for k in range(3)]
    tta, ttw = wt(4, 'tape'), wt(4, 'twang')
    tx, ty = town_tree(w, 1250, GY - 40, 1.05)
    taped_gum(w, t, tx, ty - 120, 0.42, 'sad')
    fall = ease_out(p_(t, ttw, 0.4))
    pull = 0 if t > ttw else 4 * math.sin(t * 9)
    ends = [(560, 'kai'), (330, 'mayor'), (130, 'grandma')]
    ex = 560 + (40 * math.sin(t * 9) if tp[0] < t < ttw else 0)
    if t < ttw + 0.05:   # the tape strand from the treetop down to the hands
        ln = math.hypot(tx - ex, ty + 60 - (GY - 600))
        ang = math.degrees(math.atan2((GY - 600) - (ty + 60), tx - ex))
        put(w, rrect(int(ln), 40, 10, TAPE, bevel=8, spec=0.6).rotate(ang, resample=Image.BICUBIC, expand=True), (tx + ex) / 2, (ty + 60 + GY - 600) / 2, s=1, shadow=False, anchor='c')
    for k, (x, kind) in enumerate(ends):
        if t < tp[k] - 0.2:
            continue
        a = -12 - pull - 60 * fall
        if kind == 'kai':
            draw_kai(w, t, x, GY, 0.6, 'determined' if t < ttw else 'shock', (100, 100), ang=a)
        else:
            put(w, adult(kind, False, 'happy' if t < ttw else 'sad'), x, GY, s=0.55, ang=a)
    big_word(w, 'TWANG!', 1000, 1500, p_(t, ttw, 1.0), size=180, col=TAPE, rot=-6)
    c = camlerp(t, [(BOUNDS[3], 700, 2100, 1.2), (tp[1], 550, 2150, 1.2), (tp[2], 450, 2150, 1.15), (ttw - 0.2, 810, 1900, 1.0), (BOUNDS[4], 810, 1900, 1.0)])
    return night(cam(w, *c, shake=0.25 if 0 < t - ttw < 0.3 else 0, t=t), 0.8), {}


def S5(t):
    w = nsnow(t, houses=False)
    tfo, ttr, tho = wt(5, 'followed'), wt(5, 'tracks'), wt(5, 'house')
    put(w, chimney_house(), 1250, GY, s=0.95)
    put(w, tape_x(220), 1250, GY - 900, s=0.8, shadow=False)
    for k in range(6):
        put(w, tape_strip(160, 50, 20 * (k % 2) - 10), 150 + k * 170, GY + 30 - (k % 2) * 30, s=1, shadow=False)
    x = lerp(120, 900, ease_io(p_(t, tfo - 0.3, tho - tfo + 0.4)))
    walk = 30 * abs(math.sin(t * 8)) if tfo - 0.3 < t < tho else 0
    draw_kai(w, t, x, GY, 0.6, 'sad', (8, 8), hop=walk)
    c = camlerp(t, [(BOUNDS[4], 500, 2100, 1.2), (ttr, 600, 2100, 1.15), (tho, 1000, 2000, 1.05), (BOUNDS[5], 1050, 2000, 1.05)])
    return night(cam(w, *c), 0.8), {}


def S6(t):
    w = room_bg().copy()
    tta, tch, tcu, tca = wt(6, 'taped'), wt(6, 'chairs'), wt(6, 'cups'), wt(6, 'cat')
    put(w, taped_chair(), 330, GY, s=1.1 * ease_out_back(p_(t, tch - 0.15, 0.3)) + 0.001)
    put(w, taped_cup(), 810, GY, s=1.3 * ease_out_back(p_(t, tcu - 0.15, 0.3)) + 0.001)
    put(w, cat_spr(), 1270, GY, s=1.2 * ease_out_back(p_(t, tca - 0.15, 0.3)) + 0.001)
    if t > tca:
        big_word(w, 'mew?', 1270, 2150, p_(t, tca + 0.2, 1.0), size=110, col=(255, 200, 150), rot=6)
    c = camlerp(t, [(BOUNDS[5], 810, 2000, 1.05), (tch, 400, 2250, 1.4), (tcu, 810, 2300, 1.4), (tca, 1200, 2300, 1.4), (BOUNDS[6], 1220, 2300, 1.45)])
    return cam(w, *c), {}


def S7(t):
    w = room_bg().copy()
    tsh, tsq, tha = wt(7, 'shelf'), wt(7, 'squashed'), wt(7, 'hat')
    put(w, party_hat(), 810, 1470, s=0.9, shadow=False)
    draw_kai(w, t, 400, GY, 0.85, 'sad' if t > tha else 'happy', (8, 8))
    if t > tha:
        sparkles(w, 810, 1350, p_(t, tha, 0.9), spread=200, seed=7, n=5, size=0.8)
    c = camlerp(t, [(BOUNDS[6], 700, 2000, 1.05), (tsh, 810, 1600, 1.3), (tha, 810, 1520, 1.9), (BOUNDS[7], 810, 1520, 2.0)])
    return cam(w, *c), {}


def S8(t):
    w = room_bg().copy()
    tmi, tbi, tex = wt(8, 'mine'), wt(8, 'birthday'), wt(8, 'excited')
    put(w, party_hat(), 810, 1470, s=0.9, shadow=False)
    draw_stick(w, t, 1080, GY, 0.85, 'talk' if t > tmi - 0.3 else 'soft', (12, 12))
    draw_kai(w, t, 330, GY, 0.7, 'sad', (8, 8))
    hx, hy = stick_head(1080, GY, 0.85)
    c = camlerp(t, [(BOUNDS[7], 810, 2000, 1.0), (tmi, 1000, hy + 400, 1.3), (tex, 1060, hy + 300, 1.6), (BOUNDS[8], 1060, hy + 300, 1.65)])
    return cam(w, *c), {}


def S9(t):
    w = snowy(None, houses=False)
    tbo, tro, tca, tno, tdo = wt(9, 'bounced'), wt(9, 'roof'), wt(9, 'cake'), wt(9, 'nobody'), wt(9, 'down')
    put(w, chimney_house(), 1000, GY, s=1.0)
    rx, ry = 1000, GY - 1300 + 430
    put(w, cake(), 420, GY, s=0.9)
    for k, kd in enumerate((0, 2, 3)):
        folk_b(w, t, 180 + k * 200 + (k > 0) * 240, GY + 20, 0.5, kd, 'happy', hop=40 * abs(math.sin(t * 7 + k)) if t > tca else 0)
    u = ease_io(p_(t, tbo, 1.0))
    bx = lerp(700, rx - 120, u)
    by = lerp(GY, ry, u) - 700 * math.sin(u * math.pi)
    put(w, skid(1, sad=t > tca), bx, by, s=0.5, shadow=u < 0.05)
    put(w, party_hat(False), bx, by - 860 * 0.5, s=0.45, shadow=False)
    c = camlerp(t, [(BOUNDS[8], 810, 1900, 1.0), (tro, 900, 1700, 1.05), (tca - 0.2, 600, 2100, 1.25), (tno, rx - 120, ry - 150, 1.6), (BOUNDS[9], rx - 120, ry - 150, 1.75)])
    img = cam(w, *c)
    img = Image.blend(desat(img, 0.7), Image.new('RGBA', img.size, (200, 160, 110, 255)), 0.25)
    return vig(img, 0.5), {}


def S10(t):
    w = room_bg().copy()
    tsc, tsa = wt(10, 'scared'), wt(10, 'sad')
    draw_stick(w, t, 1080, GY, 0.85, 'cry', (12, 12))
    draw_kai(w, t, 380, GY, 0.85, 'soft' if t > tsa - 0.4 else 'sad', (8, 8))
    hx, hy = kai_head_xy(380, GY, 0.85)
    c = camlerp(t, [(BOUNDS[9], 810, 2000, 1.0), (tsc, 810, 2000, 1.0), (tsa - 0.3, 450, hy + 400, 1.5), (BOUNDS[10], 450, hy + 380, 1.6)])
    return cam(w, *c), {}


def S11(t):
    w = nsnow(t)
    tra, tba, tcu, tca = wt(11, 'ran'), wt(11, 'bakery'), wt(11, 'cupcake'), wt(11, 'candle')
    put(w, bakery(), 1200, GY, s=1.0)
    if t < tcu - 0.3:
        x = lerp(300, 1150, ease_io(p_(t, tra - 0.2, tba - tra + 0.5)))
    else:
        x = lerp(1150, 500, ease_io(p_(t, tcu - 0.3, 1.3)))
    run = 40 * abs(math.sin(t * 10))
    has = t > tcu - 0.3
    draw_kai(w, t, x, GY, 0.7, 'determined', (100, 8) if has else (40, 40), hop=run, flip=has)
    if has:
        put(w, candle_cupcake(), x - 170, GY - run - 600, s=0.8, shadow=False)
        if t > tca:
            sparkles(w, x - 170, GY - run - 900, p_(t, tca, 0.9), spread=160, seed=11, n=5, size=0.8)
    c = camlerp(t, [(BOUNDS[10], 700, 2000, 1.1), (tba, 1000, 2000, 1.1), (tcu, 800, 2100, 1.3), (BOUNDS[11], 600, 2100, 1.3)])
    return night(cam(w, *c), 0.8), {}


def S12(t):
    w = room_bg().copy()
    tha, tla, tbi = wt(12, 'Happy'), wt(12, 'late'), wt(12, 'birthday')
    draw_stick(w, t, 1120, GY, 0.85, 'soft' if t > tbi else 'cry', (12, 12))
    draw_kai(w, t, 450, GY, 0.85, 'happy', (100, 100))
    put(w, candle_cupcake(), 640, GY - 900 * 0.85 + 120, s=0.9 + 0.03 * math.sin(t * 12), shadow=False)
    sparkles(w, 640, GY - 900 * 0.85 - 160, p_(t, tha, 1.2), spread=180, seed=12, n=5, size=0.8)
    c = camlerp(t, [(BOUNDS[11], 810, 2000, 1.05), (tbi, 800, 1950, 1.25), (BOUNDS[12], 800, 1950, 1.3)])
    return cam(w, *c), {}


def S13(t):
    w = room_bg().copy()
    tmu, tto, tsh, tpo = wt(13, 'mustache'), wt(13, 'toes'), wt(13, 'shoes'), wt(13, 'pop')
    wig = 6 * math.sin(t * 25) if tmu < t < tpo + 0.4 else 0
    popped = t > tpo
    sq = 1 - 0.1 * boing(t, tto) if tto < t < tpo else 1
    draw_stick(w, t, 810, GY, 0.95, 'giggle' if popped else 'soft', (12, 12), shoes=not popped, ang=wig * 0.3, sq=sq)
    hx, hy = stick_head(810, GY, 0.95)
    if popped:
        for sd in (-1, 1):
            u = p_(t, tpo, 0.8)
            put(w, rrect(200, 90, 40, (40, 36, 40), bevel=24, spec=0.9), 810 + sd * (110 + 400 * u), GY - 45 - 600 * math.sin(u * math.pi), s=0.95, ang=sd * 300 * u, shadow=False, anchor='c')
        poof(w, 810, GY, p_(t, tpo, 0.5), size=0.6, seed=13)
        big_word(w, 'POP!', 810, 2200, p_(t, tpo, 0.9), size=170, col=(255, 214, 60), rot=6)
    c = camlerp(t, [(BOUNDS[12], 810, hy + 300, 1.7), (tmu + 0.5, 810, hy + 300, 1.8), (tto - 0.1, 810, 2400, 1.5), (tpo, 810, 2300, 1.2), (BOUNDS[13], 810, 2200, 1.1)])
    return cam(w, *c), ({'confetti': tpo} if popped else {})


def S14(t):
    w = nsnow(t)
    tbo, tho, ttr = wt(14, 'bounced'), wt(14, 'houses'), wt(14, 'tree')
    tx, ty = town_tree(w, 1300, GY - 40, 0.85)
    hop = 0
    if t > tbo:
        k = int((t - tbo) / 1.1)
        u = ((t - tbo) / 1.1) % 1
        hop = (900 if k == 0 else 1500) * math.sin(u * math.pi)
    draw_stick(w, t, 650, GY, 0.6, 'giggle', (150, 150), shoes=False, hop=hop, sq=sq_of(t, tbo, 1.1))
    draw_kai(w, t, 250, GY, 0.5, 'giggle', (150, 150), shoes=False)
    taped_gum(w, t, tx, ty - 100, 0.36, 'shock')
    big_word(w, 'WHEEE!', 650, 500, p_(t, ttr, 1.2), size=160, col=(255, 214, 60), rot=-6)
    c = camlerp(t, [(BOUNDS[13], 700, 2000, 1.2), (tbo, 810, 1700, 1.0), (BOUNDS[14], 810, 1600, 1.0)])
    return night(cam(w, *c, t=t), 0.6), ({'confetti': tbo} if t > tbo else {})


def S15(t):
    w = nsnow(t)
    tev, tle, tgo, tgu = wt(15, 'every'), wt(15, 'let'), wt(15, 'go'), wt(15, 'Gumdrop')
    tx, ty = town_tree(w, 1250, GY - 40, 0.9)
    hop = 600 * (1 - ease_in(p_(t, BOUNDS[14], 0.5)))
    draw_stick(w, t, 600, GY, 0.6, 'giggle', (150, 150), shoes=False, hop=hop, notape=t > tle + 0.1)
    if t > tle - 0.2:   # tape strips flutter away
        rnd = random.Random(15)
        for k in range(10):
            u = p_(t, tle - 0.2 + k * 0.05, 1.4)
            if 0 < u < 1:
                put(w, tape_strip(180, 50), 600 + rnd.uniform(-300, 300) + 400 * u * rnd.choice((-1, 1)), 1900 - 900 * u + rnd.uniform(-200, 200), s=1, ang=600 * u * rnd.choice((-1, 1)), alpha=1 - u, shadow=False, anchor='c')
    kx = 1000
    draw_kai(w, t, kx, GY, 0.6, 'shock' if t < tgu + 0.6 else 'giggle', (150, 150) if t > tgu + 0.3 else (40, 40), shoes=False)
    if t < tgu:
        taped_gum(w, t, tx, ty - 100, 0.4, 'shock')
    else:
        u = ease_in(p_(t, tgu, 0.7))
        gx, gy = lerp(tx, kx, u), lerp(ty + 80, GY - 900 * 0.6 + 80, u)
        q = p_(t, tgu, 1)
        if q < 1:
            put(w, tape_x(300), tx + 300 * q, ty - 300 * q, s=0.44, ang=500 * q, alpha=1 - q, shadow=False, anchor='c')
        draw_gum(w, t, gx, gy, 0.4, 'cheer', shadow=False, ang=(1 - u) * 200)
        if u >= 1:
            sparkles(w, kx, gy - 100, p_(t, tgu + 0.7, 0.9), spread=300, seed=16, n=6)
    c = camlerp(t, [(BOUNDS[14], 810, 1900, 1.0), (tgo, 810, 1900, 1.0), (tgu - 0.2, tx, ty + 300, 1.5), (tgu + 0.4, 1100, 2000, 1.25), (BOUNDS[15], 1050, 2000, 1.3)])
    return night(cam(w, *c), 0.6 * (1 - 0.5 * p_(t, tgu, 1.0))), ({'confetti': tgu + 0.7} if t > tgu + 0.7 else {})


def S16(t): return gside(t, ls(16), 'cheer', dark=0.3)


def S17(t):
    w = snowy(t)
    tno, tst, tbo, tca = wt(17, 'Now'), wt(17, 'Stickler'), wt(17, 'bouncy'), wt(17, 'castle')
    put(w, bouncy_castle(), 810, GY, s=1.15)
    for k, kd in enumerate((0, 1, 2, 3)):
        folk_b(w, t, 330 + k * 320, GY - 280, 0.45, kd, 'happy', hop=bnc(t + k * 0.2, ls(17), 350, 0.7))
    draw_stick(w, t, 810, GY - 300, 0.55, 'giggle', (150, 150), shoes=False, hop=bnc(t, ls(17) + 0.3, 500, 0.8), notape=True)
    draw_kai(w, t, 1350, GY, 0.5, 'giggle', (150, 150), shoes=False, hop=bnc(t, tca, 200, 0.6))
    draw_gum(w, t, 1500, GY, 0.35, 'cheer', hop=bnc(t, tca, 300, 0.4))
    c = camlerp(t, [(BOUNDS[16], 810, 2000, 1.15), (tbo, 810, 1900, 1.0), (BOUNDS[17], 810, 1900, 1.0)])
    return cam(w, *c), ({'confetti': tca} if t > tca else {})


def S18(t): return gside(t, ls(18), 'cheer')


def S19(t):
    w = nsnow(t, houses=False)
    tni, tgr, the, tsl, tro = wt(19, 'night'), wt(19, 'Grandma'), wt(19, 'heard'), wt(19, 'sleigh'), wt(19, 'roof')
    put(w, chimney_house(), 950, GY, s=1.0)
    if t > tsl - 0.2:
        put(w, sleigh_bells(), 1250, GY - 1300 + 470 + 30 * math.sin(t * 20), s=0.9, ang=8 * math.sin(t * 18), shadow=False)
        sparkles(w, 1250, GY - 900, p_(t, tsl, 1.0), spread=260, seed=19, n=6, size=0.8)
    folk_b(w, t, 380, GY, 0.7, 'grandma', 'happy')
    if t > the:
        big_word(w, 'jingle jingle', 1150, 1200, p_(t, tsl, 1.4), size=100, col=(255, 214, 60), rot=-5)
    c = camlerp(t, [(BOUNDS[18], 810, 2000, 1.05), (tgr, 500, 2100, 1.25), (tsl, 1050, 1700, 1.15), (BOUNDS[19], 1000, 1800, 1.05)])
    return night(cam(w, *c), 0.85), {}


def S20(t):
    w = nsnow(t, houses=False)
    tex, tbo, tup, tch = wt(20, 'excited'), wt(20, 'bounced'), wt(20, 'up'), wt(20, 'chimney')
    put(w, chimney_house(), 950, GY, s=1.0)
    cxm, cym = 950 + (760 - 550), GY - 1300 + 130    # chimney top
    u = ease_io(p_(t, tbo, tch - tbo + 0.3))
    if u < 0.85:
        gx = lerp(380, cxm, u)
        gy = lerp(GY, cym + 300, u) - 900 * math.sin(u * math.pi)
        folk_b(w, t, gx, gy, 0.7 * (1 - 0.4 * u), 'grandma', 'happy', hop=bnc(t, tex, 120, 0.4, 2) if t < tbo else 0)
    if t > tch:
        poof(w, cxm, cym - 50, p_(t, tch, 0.8), size=0.9, col=(90, 90, 100), seed=20)
        big_word(w, 'BOING!', cxm, cym - 400, p_(t, tch, 1.2), size=150, col=(255, 110, 150), rot=6)
    c = camlerp(t, [(BOUNDS[19], 800, 2000, 1.05), (tbo, 800, 1800, 1.0), (tch, cxm - 50, cym + 300, 1.5), (BOUNDS[20], cxm - 50, cym + 300, 1.7)])
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return night(vig(cam(w, *c, shake=0.2 if 0 < t - tch < 0.3 else 0, t=t), 0.3), 0.85), fx


def CARD(t): return kcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'taped'), 'poof', 0.35); a(wt(1, 'tree'), 'sparkle', 0.3)
    a(wt(2, 'Eve'), 'sparkle', 0.3); a(wt(2, 'sad'), 'trombone', 0.25)
    a(ls(3), 'trombone', 0.3, 0.2)
    for k in range(3): a(wt(4, 'pulled', k), 'whoosh', 0.25)
    a(wt(4, 'twang'), 'boom', 0.4); a(wt(4, 'twang'), 'pop', 0.4)
    a(wt(5, 'house'), 'tick', 0.3)
    for w_ in ('chairs', 'cups', 'cat'): a(wt(6, w_) - 0.1, 'pop', 0.4)
    a(wt(7, 'hat'), 'sparkle', 0.35)
    a(wt(8, 'mine'), 'stinger', 0.2)
    a(wt(9, 'bounced'), 'pop', 0.4); a(wt(9, 'bounced'), 'whoosh', 0.3); a(wt(9, 'cake'), 'cheer', 0.2); a(wt(9, 'nobody'), 'wind', 0.25)
    a(wt(11, 'bakery'), 'tick', 0.3); a(wt(11, 'cupcake'), 'pop', 0.4); a(wt(11, 'candle'), 'sparkle', 0.4)
    a(wt(12, 'birthday'), 'sparkle', 0.4)
    a(wt(13, 'mustache'), 'tickle', 0.35); a(wt(13, 'toes'), 'tickle', 0.35); a(wt(13, 'pop'), 'pop', 0.6); a(wt(13, 'pop'), 'poof', 0.4)
    tb = wt(14, 'bounced')
    for k in range(4): a(tb + 1.1 * k, 'pop', 0.45); a(tb + 1.1 * k, 'whoosh', 0.35, 0.05)
    a(tb, 'cheer', 0.35); a(wt(14, 'tree'), 'sparkle', 0.4)
    a(wt(15, 'let'), 'whoosh', 0.45); a(wt(15, 'Gumdrop'), 'pop', 0.5); a(wt(15, 'Gumdrop') + 0.7, 'cheer', 0.35)
    for i in (16, 18):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
        for k in range(1, 3): a(ls(i) + 0.32 * k, 'pop', 0.3)
    a(wt(17, 'bouncy'), 'cheer', 0.35)
    for k in range(5): a(ls(17) + 0.3 + 0.8 * k, 'pop', 0.25)
    a(wt(19, 'sleigh'), 'sparkle', 0.5); a(wt(19, 'bells'), 'tick', 0.35); a(wt(19, 'roof'), 'sparkle', 0.4)
    a(wt(20, 'bounced'), 'pop', 0.5); a(wt(20, 'bounced'), 'whoosh', 0.4); a(wt(20, 'chimney'), 'poof', 0.5); a(wt(20, 'chimney'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
