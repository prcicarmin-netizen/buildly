"""Part one: when you feel shy, you grow a shell."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from shlib import *

JS = HOOD          # Jade's shell is lavender
DS = (90, 150, 220)
GS = (150, 160, 190)


def town(t):
    return bg_town().copy()


def S1(t):
    w = town(t)
    tsh, tgr, tse, ttu = wt(1, 'shy'), wt(1, 'grow'), wt(1, 'shell'), wt(1, 'turtle')
    face = 'shock' if t > tsh else tface(t, ls(1), tsh, 'happy', 'talk')
    hx, hy = shell_pop(w, t, tgr, 810, GY, 1.25, JS, 620, lambda: draw_jade(w, t, 810, GY, 0.95, face, (40, 40) if t > tsh else (8, 8), ang=3 * math.sin(t * 30) if t > tsh else 0), seed=1, size=1.1)
    if t < tgr:
        blush(w, 810, GY - JADE_FACE * 0.95, 0.95, p_(t, tsh, 0.3))
        shy_lines(w, 810, GY - 1350, p_(t, tsh, 1.0))
    if t > ttu:
        big_word(w, 'Like a turtle!', 810, GY - 1200, p_(t, ttu, 1.2), size=120, col=(150, 230, 150), rot=-5)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tsh, 810, 2050, 1.3), (tse, 810, 2250, 1.4), (BOUNDS[1], 810, 2250, 1.35)])
    return cam(w, *c), {}


def S2(t):
    w = town(t)
    tca, tou, tbr = wt(2, 'can'), wt(2, 'out'), wt(2, 'brave')
    if t < tbr:
        ang = 6 * math.sin(t * 20) if tou - 0.3 < t < tou + 0.6 else 0
        draw_shell(w, t, 810, GY, 1.25, JS, True, 620, ang=ang)
        if t > tou:
            big_word(w, 'Stuck...', 810, GY - 800, p_(t, tou, 1.0), size=110, col=(255, 255, 255), rot=4)
    else:
        draw_jade(w, t, 810, GY, 0.95, 'cheer', (150, 150), hop=200 * ease_out(p_(t, tbr, 0.3)) * (1 - p_(t, tbr + 0.3, 0.4)))
        poof(w, 810, GY - 250, p_(t, tbr, 0.6), size=1.2, seed=2)
        sparkles(w, 810, GY - 1100, p_(t, tbr, 1.0), spread=400, seed=3, n=7)
    c = camlerp(t, [(BOUNDS[1], 810, 2250, 1.35), (tbr - 0.1, 810, 2300, 1.4), (tbr + 0.2, 810, 2050, 1.15), (BOUNDS[2], 810, 2050, 1.1)])
    return cam(w, *c), ({'confetti': tbr} if t > tbr else {})


def S3(t):
    w = bg_home().copy()
    tja, tbe, tti, tac = wt(3, 'Jade'), wt(3, 'Bean'), wt(3, 'tiniest'), wt(3, 'acorn')
    wave = (150 + 22 * math.sin(t * 10)) if tja - 0.3 <= t < tbe - 0.2 else 8
    draw_jade(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tbe - 0.35:
        hop = drop_in(t, tbe, 0.35, 1500)
        draw_bean(w, t, 1150, GY - 460, 0.6, 'cheer' if t > tbe + 0.2 else 'shock', hop=hop, shadow=False)
        poof(w, 1150, GY - 480, p_(t, tbe, 0.5), size=0.5, seed=4)
        if t > tti:
            sparkles(w, 1150, GY - 800, p_(t, tti, 0.8), spread=220, seed=5, n=6, size=0.7)
    c = camlerp(t, [(BOUNDS[2], 660, 1980, 1.15), (tbe - 0.3, 700, 1980, 1.2), (tbe + 0.2, 900, 2100, 1.3), (tti, 1140, 2250, 1.8), (BOUNDS[3], 1150, 2250, 1.85)])
    return cam(w, *c), {}


def S4(t): return bside(t, ls(4), 'cheer', bg='home')


def S5(t):
    w = bg_class().copy()
    tte, tna, tpo, tsh = wt(5, 'teacher'), wt(5, 'name'), wt(5, 'pop'), wt(5, 'shell')
    hx, hy = folk_n(w, t, 450, GY, 1.0, 'teacher', 'happy' if t < tna else 'shock' if t > tpo + 0.2 else 'sing')
    if tna < t < tpo + 0.3:
        big_word(w, 'Jade?', hx + 250, hy + 50, p_(t, tna, 0.8), size=130, col=(255, 255, 255), rot=-6)
    face = 'shock' if t > tna else 'happy'
    jx, jy = shell_pop(w, t, tpo, 1180, GY, 1.1, JS, 620, lambda: draw_jade(w, t, 1180, GY, 0.9, face, (40, 40) if t > tna else (8, 8), flip=True, ang=3 * math.sin(t * 30) if t > tna else 0), seed=5)
    if tna < t < tpo:
        blush(w, 1180, GY - JADE_FACE * 0.9, 0.9, p_(t, tna, 0.3))
    if t > tpo:
        big_word(w, 'Pop!', 1180, GY - 900, p_(t, tpo, 0.9), size=160, col=(255, 230, 90), rot=6)
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.0), (tna, 900, 2050, 1.1), (tpo, 1100, 2200, 1.3), (BOUNDS[5], 1150, 2250, 1.35)])
    return cam(w, *c), {}


def S6(t):
    w = bg_class().copy()
    tbo, tre, tin, tec = wt(6, 'book'), wt(6, 'report'), wt(6, 'in'), wt(6, 'echoey')
    hx, hy = folk_n(w, t, 380, GY, 0.95, 'teacher', 'shock' if t > tec else 'blank')
    put(w, rrect(300, 380, 20, (230, 90, 80), bevel=30, spec=0.7), 1050, GY - 520, s=1.0, ang=-10, shadow=False)
    draw_shell(w, t, 1180, GY, 1.1, JS, True, 620, ang=2 * math.sin(t * 6))
    if t > tbo:
        for k in range(4):
            tk = tbo + 0.5 * k
            if t > tk:
                q = p_(t, tk, 1.6)
                big_word(w, 'blah...' if k < 3 else 'echo...', 1100 - 110 * k, GY - 650 - 170 * k, q, size=int(150 - 12 * k), col=(255, 255, 255), rot=-6 + 4 * k)
    c = camlerp(t, [(BOUNDS[5], 900, 2100, 1.1), (tre, 1000, 2050, 1.05), (tec, 700, 2050, 1.0), (BOUNDS[6], 700, 2050, 1.0)])
    return cam(w, *c), {}


def S7(t):
    w = town(t)
    tsh, tba, tsh2, tst, tdo = wt(7, 'shy'), wt(7, 'bakery'), wt(7, 'shell'), wt(7, 'stuck'), wt(7, 'door')
    put(w, rrect(1100, 1500, 40, (255, 222, 180), bevel=50, spec=0.4), 810, GY - 40, s=1.0, shadow=False)
    put(w, rrect(1200, 220, 60, (230, 100, 120), bevel=40, spec=0.6), 810, GY - 1400, s=1.0, shadow=False)
    big_word(w, 'Bakery', 810, GY - 1530, 1.0, size=110, col=(255, 255, 255), rot=0)
    put(w, rrect(560, 900, 30, (60, 40, 40), bevel=20), 810, GY - 40, s=1.0, shadow=False)
    if t < tsh2:
        folk_n(w, t, 810, GY, 1.0, 'dad', 'shock' if t > tsh else 'happy')
        if t > tsh:
            blush(w, 810, GY - 1250, 1.0, p_(t, tsh, 0.3))
    else:
        sq = 1.0 - 0.08 * abs(math.sin((t - tst) * 18)) if t > tst else 1.0
        draw_shell(w, t, 810 + (8 * math.sin(t * 40) if t > tst else 0), GY, 1.3, DS, True, 700, sx=sq * (0.6 + 0.4 * ease_out_back(p_(t, tsh2, 0.3))))
        poof(w, 810, GY - 300, p_(t, tsh2, 0.5), size=1.2, seed=7)
        for sd in (-1, 1):
            put(w, rrect(70, 900, 20, (250, 240, 230), bevel=14, spec=0.6), 810 + sd * 300, GY - 40, s=1.0, shadow=False)
        if t > tst:
            big_word(w, 'Stuck!', 810, GY - 1000, p_(t, tst, 1.0), size=150, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.0), (tsh, 810, 2000, 1.15), (tsh2, 810, 2250, 1.3), (BOUNDS[7], 810, 2250, 1.3)])
    return cam(w, *c, shake=0.12 if 0 < t - tst < 0.6 else 0, t=t), {}


def S8(t): return bside(t, ls(8), 'cheer', bg='town')


def S9(t):
    w = bg_home().copy()
    tsh, tbi, tus, tca, tta = wt(9, 'shy'), wt(9, 'birthday'), wt(9, 'used'), wt(9, 'cake'), wt(9, 'table')
    if t < tbi:
        folk_n(w, t, 810, GY, 1.0, 'mayorb', 'shock' if t > tsh else 'happy')
        blush(w, 810, GY - 1250, 1.0, p_(t, tsh, 0.3))
    else:
        draw_shell(w, t, 810, GY, 1.4, GS, False, 700, sx=0.6 + 0.4 * ease_out_back(p_(t, tbi, 0.3)))
        poof(w, 810, GY - 300, p_(t, tbi, 0.5), size=1.3, seed=8)
        if t > tca - 0.4:
            ytop = GY - 700 * 0.72 * 1.4 + 20
            yy = lerp(ytop - 900, ytop, ease_out(p_(t, tca - 0.4, 0.4)))
            put(w, cake(), 810, yy, s=0.9, shadow=False)
    for k, (x, kid_) in enumerate(((260, 0), (1360, 3))):
        folk_n(w, t, x, GY, 0.75, kid_, 'happy', flip=(k == 1), hop=40 * abs(math.sin(t * 7 + k)) if t > tta else 0)
    if t > tta:
        big_word(w, 'Happy birthday!', 810, GY - 1650, p_(t, tta, 1.2), size=110, col=(255, 200, 230), rot=-4)
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.05), (tbi, 810, 2050, 1.1), (tca, 810, 1900, 1.0), (BOUNDS[9], 810, 1900, 1.0)])
    return cam(w, *c), ({'confetti': tta} if t > tta else {})


def glare_in(t, t0, x0, x1, d=0.6):
    return lerp(x0, x1, ease_out(p_(t, t0, d)))


def S10(t):
    w = town(t)
    tma, tla, tpo, tsp, tca = wt(10, 'Madame'), wt(10, 'lamp'), wt(10, 'post'), wt(10, 'spotlight'), wt(10, 'car')
    gx = glare_in(t, tma - 0.2, -500, 500)
    hx, hy = draw_glare(w, t, gx, GY, 0.95, 'stern', (12, 60))
    if t > tla - 0.3:
        put(w, lamp_post(), 150 if gx > 0 else -400, GY, s=1.6, shadow=False)
    sx = glare_in(t, tsp - 0.3, 2400, 1150)
    lx, ly = draw_spot(w, sx, GY, 0.7)
    if t > tsp + 0.2:
        beam(w, lx, ly, 1550, GY - 20, 60, 300, 0.35 * p_(t, tsp + 0.2, 0.3))
    if t > tca:
        big_word(w, 'Bzzzt!', sx, GY - 900, p_(t, tca, 1.0), size=130, col=(255, 240, 150), rot=-6)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.0), (tma + 0.2, 600, 1900, 1.0), (tla, 550, hy + 350, 1.25), (tsp, 800, 2000, 1.0), (BOUNDS[10], 850, 2000, 1.0)])
    img = cam(w, *c, shake=0.2 if 0 < t - tma < 0.3 else 0, t=t)
    return vig(img, 0.3), {}


def S11(t):
    w = town(t)
    tsh, tpe, tye, tev, tlo = wt(11, 'shined'), wt(11, 'people'), wt(11, 'yelled'), wt(11, 'everybody'), wt(11, 'look')
    hx, hy = draw_glare(w, t, 260, GY, 0.85, 'talk' if tye <= t < le(11) and int(t * 7) % 2 == 0 else 'stern', (12, 70))
    lx, ly = draw_spot(w, 560, GY, 0.55)
    bx = 1250
    folk_n(w, t, bx, GY, 0.95, 'baker', 'shock' if t > tsh + 0.3 else 'happy')
    if t > tsh:
        beam(w, lx, ly, bx, GY - 30, 60, 340, 0.38 * p_(t, tsh, 0.3))
        blush(w, bx, GY - 1230, 1.0, p_(t, tsh + 0.4, 0.4))
    if t > tev:
        big_word(w, 'Everybody, look!', 810, 1350, p_(t, tev, 1.4), size=120, col=(255, 240, 120), rot=-4)
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.0), (tsh, 900, 2000, 1.0), (tye, hx + 200, hy + 350, 1.2), (tev, 810, 2000, 1.0), (BOUNDS[11], 810, 2000, 1.0)])
    return vig(cam(w, *c), 0.25), {}


ROW = [(230, 'mom', 0), (560, 'dad', 1), (890, 'baker', 2), (1220, 'teacher', 3), (1500, 'cook', 4)]


def S12(t):
    w = town(t)
    tp = [wt(12, 'Pop'), wt(12, 'pop', 1), wt(12, 'pop', 2)]
    tsh = wt(12, 'shells')
    tst = wt(12, 'street')
    beam(w, -200, GY - 1500, 810, GY - 20, 80, 800, 0.25)
    for k, (x, kind, ci) in enumerate(ROW):
        t0 = tp[k] if k < 3 else tst + 0.15 * (k - 3)
        shell_pop(w, t, t0, x, GY, 0.75, SHELL_COLS[ci], 520, lambda: folk_n(w, t, x, GY, 0.72, kind, 'shock'), seed=10 + k, size=0.7)
        if t > t0:
            big_word(w, 'Pop!', x, GY - 600, p_(t, t0, 0.6), size=90, col=(255, 230, 90), rot=-8 + 5 * k)
    c = camlerp(t, [(BOUNDS[11], 810, 2050, 1.05), (tsh, 810, 2100, 1.1), (BOUNDS[12], 810, 2100, 1.12)])
    return cam(w, *c), {}


def S13(t): return bside(t, ls(13), 'flat', bg='town', pop=False)


def S14(t):
    w = town(t)
    tdo, tsh, tpi = wt(14, 'dog'), wt(14, 'shell'), wt(14, 'pigeons')
    put(w, lamp_post(), 1250, GY, s=1.5, shadow=False)
    if t < tsh:
        put(w, dog(), 700, GY, s=1.0)
    else:
        draw_shell(w, t, 700, GY, 1.0, (200, 150, 90), True, 560, sx=0.6 + 0.4 * ease_out_back(p_(t, tsh, 0.3)))
        put(w, rrect(30, 110, 14, (200, 150, 90), angle=-30 + 25 * math.sin(t * 14), bevel=10), 1000, GY - 60, s=1.0, shadow=False)
        poof(w, 700, GY - 200, p_(t, tsh, 0.5), size=0.9, seed=14)
        big_word(w, 'Woof?', 700, GY - 650, p_(t, tsh + 0.2, 1.0), size=110, col=(255, 255, 255), rot=-6)
    for k in range(3):
        px = 1060 + k * 190
        if t < tpi + 0.15 * k:
            put(w, pigeon(int(t * 6) % 2), px, GY, s=0.55)
        else:
            draw_shell(w, t, px, GY, 0.42, (160, 165, 185), True, 420)
            poof(w, px, GY - 80, p_(t, tpi + 0.15 * k, 0.4), size=0.4, seed=15 + k)
    c = camlerp(t, [(BOUNDS[13], 750, 2200, 1.25), (tsh + 0.4, 750, 2250, 1.25), (tpi - 0.2, 1200, 2300, 1.35), (BOUNDS[14], 1250, 2300, 1.4)])
    return cam(w, *c), {}


def S15(t):
    w = town(t)
    tli, tla, tkn, two = wt(15, 'light'), wt(15, 'landed'), wt(15, 'knees'), wt(15, 'wobbly')
    lx, ly = draw_spot(w, 100, GY - 100, 0.55)
    face = 'shock' if t > tla else 'happy'
    wob = 8 * math.sin(t * 28) if t > two - 0.2 else 0
    draw_jade(w, t, 1000, GY, 1.0, face, (30, 30), ang=wob, flip=True)
    if t > tla - 0.2:
        beam(w, lx, ly, 1000, GY - 30, 60, 380, 0.4 * p_(t, tla - 0.2, 0.3))
        blush(w, 1000, GY - JADE_FACE, 1.0, p_(t, tla, 0.4))
        shy_lines(w, 1000, GY - 1400, p_(t, tla + 0.2, 1.5))
    if t > two:
        big_word(w, 'Wobble wobble', 1000, GY - 50, p_(t, two, 1.0), size=90, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[14], 810, 2000, 1.0), (tla, 950, 2050, 1.15), (tkn, 1000, 2350, 1.5), (BOUNDS[15], 1000, 2300, 1.45)])
    return cam(w, *c, shake=0.06 if t > two else 0, t=t), {}


def S16(t):
    w = town(t)
    tbe, twh, tea = wt(16, 'Bean'), wt(16, 'whispered'), wt(16, 'ear')
    beam(w, -300, GY - 1200, 900, GY - 30, 80, 400, 0.3)
    hx, hy = draw_jade(w, t, 900, GY, 1.0, 'shock', (30, 30), ang=4 * math.sin(t * 20))
    hop = drop_in(t, tbe, 0.35, 900)
    draw_bean(w, t, 1230, GY - 820, 0.5, 'whisper' if t > twh else 'happy', hop=hop, shadow=False)
    if t > twh:
        big_word(w, 'psst...', 1350, GY - 1450, p_(t, twh, 1.0), size=90, col=(255, 255, 255), rot=-8)
    c = camlerp(t, [(BOUNDS[15], 950, 2100, 1.2), (tbe + 0.3, 1050, hy + 120, 1.7), (BOUNDS[16], 1080, hy + 120, 1.8)])
    return cam(w, *c), {}


def S17(t): return bside(t, ls(17), 'cheer', bg='town')


def S18(t):
    w = town(t)
    tsi, tda, tsp = wt(18, 'silliest'), wt(18, 'dance'), wt(18, 'spotlight')
    lx, ly = draw_spot(w, 100, GY - 100, 0.55)
    beam(w, lx, ly, 900, GY - 30, 60, 420, 0.4)
    dancing = t > tsi - 0.2
    arms = dance_arms(t) if dancing else (8, 8)
    hop = 120 * abs(math.sin(t * 8)) if dancing else 0
    draw_jade(w, t, 900, GY, 1.0, 'cheer' if dancing else 'determined', arms, hop=hop, tilt=int(12 * math.sin(t * 8)) // 4 * 4 if dancing else 0, ang=10 * math.sin(t * 4) if dancing else 0)
    if t > tda:
        big_word(w, 'Wiggle!', 450, GY - 1500, p_(t, tda, 0.8), size=120, col=(255, 200, 230), rot=-10)
    if t > tsp:
        big_word(w, 'Shimmy!', 1300, GY - 1300, p_(t, tsp, 0.8), size=110, col=(160, 230, 255), rot=8)
    c = camlerp(t, [(BOUNDS[17], 900, 2050, 1.1), (tda, 900, 2000, 1.05), (BOUNDS[18], 900, 2000, 1.0)])
    return cam(w, *c), {}


def S19(t):
    w = town(t)
    tgi, tpo, tou, tan = wt(19, 'giggled'), wt(19, 'pop'), wt(19, 'out'), wt(19, 'another')
    for k, (x, kind, ci) in enumerate(ROW):
        t0 = tpo if k == 1 else tan if k == 3 else 99
        if t < t0:
            draw_shell(w, t, x, GY, 0.75, SHELL_COLS[ci], True, 520, ang=(4 * math.sin(t * 20 + k)) if t > tgi else 0)
        else:
            folk_n(w, t, x, GY, 0.72, kind, 'laugh', hop=80 * abs(math.sin(t * 7)))
            poof(w, x, GY - 300, p_(t, t0, 0.5), size=0.7, seed=20 + k)
    if t > tgi:
        big_word(w, 'Hee hee!', 810, 1500, p_(t, tgi, 1.0), size=130, col=(255, 230, 120), rot=-5)
    c = camlerp(t, [(BOUNDS[18], 810, 2100, 1.1), (tpo, 560, 2150, 1.3), (tan, 1100, 2150, 1.25), (BOUNDS[19], 1100, 2150, 1.25)])
    return cam(w, *c), ({'confetti': tpo} if t > tpo else {})


def S20(t):
    w = town(t)
    tso, tda, tgl = wt(20, 'Soon'), wt(20, 'dancing'), wt(20, 'Glare')
    for k, (x, kind, ci) in enumerate(ROW[1:]):
        folk_n(w, t, x - 60 + 40 * k, GY, 0.68, kind, 'laugh', hop=90 * abs(math.sin(t * 7 + k)))
    draw_jade(w, t, 1500, GY, 0.8, 'cheer', dance_arms(t, 1), hop=100 * abs(math.sin(t * 8)))
    hx, hy = draw_glare(w, t, 180, GY, 0.9, 'stern', (60, 60))
    if t > tgl:
        big_word(w, 'Hmph.', hx + 80, hy - 200, p_(t, tgl, 0.8), size=130, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[19], 900, 2000, 1.0), (tda, 950, 2000, 1.0), (tgl, 350, hy + 330, 1.3), (BOUNDS[20], 330, hy + 330, 1.35)])
    return vig(cam(w, *c), 0.3 * p_(t, tgl, 0.4)), ({'confetti': tso} if tso < t < tgl else {})


def S21(t):
    w = town(t)
    tpo, tbe, tgr, tth, tcl = wt(21, 'pointed'), wt(21, 'Bean'), wt(21, 'grew'), wt(21, 'thick'), wt(21, 'clonk')
    hx, hy = draw_glare(w, t, 200, GY, 0.85, 'stern', (12, 70))
    lx, ly = draw_spot(w, 480, GY, 0.55)
    bx = 1200
    draw_jade(w, t, 1400, GY, 0.75, 'shock' if t > tbe else 'happy', (40, 40) if t > tgr else (8, 8), flip=True)
    if t > tpo:
        beam(w, lx, ly, bx, GY - 10, 50, 220, 0.4 * p_(t, tpo, 0.3))
    shell_pop(w, t, tgr, bx, GY, 0.55, (150, 110, 70), 520, lambda: draw_bean(w, t, bx, GY, 0.45, 'shock' if t > tbe else 'happy'), peek=False, thick=True, seed=21, size=0.6)
    if t > tth:
        sq = 1 + 0.15 * math.sin((t - tth) * 20) * (1 - p_(t, tth, 0.6))
        put(w, with_alpha(ellipse(300, 60, (90, 70, 50), bevel=10), 0.25), bx, GY + 10, s=sq, shadow=False, anchor='c')
    if t > tcl:
        big_word(w, 'Clonk!', bx, GY - 650, p_(t, tcl, 1.0), size=160, col=(255, 230, 90), rot=-8)
    c = camlerp(t, [(BOUNDS[20], 810, 2000, 1.0), (tbe, 1100, 2200, 1.25), (tgr, 1200, 2400, 1.6), (BOUNDS[21], 1200, 2400, 1.65)])
    return cam(w, *c, shake=0.2 if 0 < t - tcl < 0.3 else 0, t=t), {}


def S22(t):
    w = town(t)
    tfr, tlo, two = wt(22, 'friend'), wt(22, 'locked'), wt(22, "won")
    draw_shell(w, t, 1050, GY, 0.55, (150, 110, 70), False, 520, thick=True)
    draw_jade(w, t, 600, GY, 1.0, 'sad', (30, 30))
    if t > two:
        big_word(w, 'Bean?', 1050, GY - 500, p_(t, two, 1.0), size=110, col=(255, 255, 255), rot=-5)
    img = cam(w, 830, GY - 600, 1.3 + 0.5 * ease_io(p_(t, ls(22), le(22) - ls(22))))
    img = gloom(img, 0.35 * p_(t, tlo, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tfr, 0.5)), fx


def CARD(t): return jcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'shy'), 'tickle', 0.25); a(wt(1, 'grow'), 'pop', 0.55); a(wt(1, 'grow'), 'poof', 0.35); a(wt(1, 'turtle'), 'sparkle', 0.35)
    a(wt(2, 'out'), 'trombone', 0.3); a(wt(2, 'brave'), 'pop', 0.5); a(wt(2, 'brave'), 'cheer', 0.3, 0.1)
    a(wt(3, 'Jade'), 'pop', 0.3); a(wt(3, 'Bean'), 'whoosh', 0.35, -0.3); a(wt(3, 'Bean'), 'pop', 0.5); a(wt(3, 'tiniest'), 'sparkle', 0.4)
    for i in (4, 8, 17):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(ls(13), 'trombone', 0.3, 0.2)
    a(wt(5, 'name'), 'tick', 0.4); a(wt(5, 'pop'), 'pop', 0.6); a(wt(5, 'pop'), 'poof', 0.35)
    a(wt(6, 'book'), 'tickle', 0.2); a(wt(6, 'echoey'), 'stinger', 0.2)
    a(wt(7, 'shy'), 'tickle', 0.25); a(wt(7, 'shell'), 'pop', 0.5); a(wt(7, 'stuck'), 'boom', 0.4); a(wt(7, 'door'), 'rumble', 0.3)
    a(wt(9, 'shy'), 'tickle', 0.25); a(wt(9, 'birthday'), 'pop', 0.5); a(wt(9, 'cake'), 'whoosh', 0.35, -0.3); a(wt(9, 'table'), 'cheer', 0.4)
    a(wt(10, 'Madame'), 'boom', 0.45); a(wt(10, 'Madame'), 'stinger', 0.3); a(wt(10, 'spotlight'), 'rumble', 0.35); a(wt(10, 'spotlight'), 'flash', 0.4, 0.2); a(wt(10, 'car'), 'tick', 0.35)
    a(wt(11, 'shined'), 'flash', 0.45); a(wt(11, 'everybody'), 'stinger', 0.3)
    a(wt(12, 'Pop'), 'pop', 0.5); a(wt(12, 'pop', 1), 'pop', 0.5); a(wt(12, 'pop', 2), 'pop', 0.5); a(wt(12, 'street'), 'pop', 0.45, 0.15); a(wt(12, 'street'), 'pop', 0.45, 0.3)
    a(wt(14, 'shell'), 'pop', 0.5); a(wt(14, 'pigeons'), 'pop', 0.35); a(wt(14, 'pigeons'), 'pop', 0.35, 0.15); a(wt(14, 'pigeons'), 'pop', 0.35, 0.3)
    a(wt(15, 'landed'), 'flash', 0.45); a(wt(15, 'wobbly'), 'tickle', 0.35)
    a(wt(16, 'Bean'), 'whoosh', 0.3); a(wt(16, 'whispered'), 'sparkle', 0.3)
    a(wt(18, 'silliest'), 'rolling', 0.3); a(wt(18, 'dance'), 'tickle', 0.35); a(wt(18, 'spotlight'), 'sparkle', 0.35)
    a(wt(19, 'giggled'), 'tickle', 0.35); a(wt(19, 'pop'), 'pop', 0.5); a(wt(19, 'another'), 'pop', 0.5); a(wt(19, 'another'), 'cheer', 0.3, 0.2)
    a(wt(20, 'dancing'), 'cheer', 0.4); a(wt(20, 'Glare'), 'stinger', 0.35)
    a(wt(21, 'pointed'), 'flash', 0.45); a(wt(21, 'grew'), 'pop', 0.5); a(wt(21, 'clonk'), 'boom', 0.5)
    a(wt(22, 'locked'), 'stinger', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
