"""Part one: when you get impatient, an alarm clock pops up on your head."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from llib import *
from chars import bus
from ptcast import popcorn, kernel


def town(t):
    return bg_town().copy()


def pop_in(t, t0, d=0.3):
    return 0.0 if t < t0 else min(1.0, p_(t, t0, d) * 1.0001)


def ytop(yb, s, hop=0.0):
    return yb - hop - LILY_TOP * s


def S1(t):
    w = town(t)
    tim, tal, tpo, the = wt(1, 'impatient'), wt(1, 'alarm'), wt(1, 'pops'), wt(1, 'head')
    face = 'annoyed' if t > tim else tface(t, ls(1), tim, 'happy', 'talk')
    if t > tpo:
        face = 'shock'
    draw_lily(w, t, 810, GY, 1.0, face, (40, 40) if t > tpo else (8, 8), clock=pop_in(t, tpo), ring=t > the,
              shake=0.4 if t > the else 0)
    if t > tim:
        for k in range(3):
            tt = tim + 0.25 * k
            if tt < t < tpo:
                big_word(w, 'Tap', 380 + 420 * k, GY - 1500 - 60 * k, p_(t, tt, 0.6), size=100, col=(255, 255, 255), rot=-8 + 8 * k)
    if t > tpo:
        poof(w, 810, GY - 1250, p_(t, tpo, 0.5), size=0.8, seed=1)
    if t > the:
        big_word(w, 'Brring!', 810, GY - 1850, p_(t, the, 1.0), size=170, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tim, 810, 2050, 1.15), (tpo, 810, 1750, 1.2), (BOUNDS[1], 810, 1800, 1.15)])
    return cam(w, *c, shake=0.12 if t > the else 0, t=t), {}


def S2(t):
    w = town(t)
    tri, tca, tdo = wt(2, 'rings'), wt(2, 'calm'), wt(2, 'down')
    ringing = t < tca + 0.2
    face = 'shock' if ringing else ('calm' if t < tdo + 0.5 else 'happy')
    q = 1.0 if t < tdo else 1 - p_(t, tdo, 0.3)
    draw_lily(w, t, 810, GY, 1.0, face, (150, 150) if ringing else (8, 8), clock=q, ring=ringing, shake=0.6 if ringing else 0)
    if t > tri and ringing:
        big_word(w, 'Brring brring!', 810, GY - 1900, p_(t, tri, 1.4), size=130, col=(255, 230, 90), rot=5)
    if t > tca:
        big_word(w, 'Ahh...', 1250, GY - 1400, p_(t, tca, 1.2), size=120, col=(200, 230, 255), rot=-6)
    if t > tdo:
        sparkles(w, 810, GY - 1350, p_(t, tdo, 0.9), spread=260, seed=2, n=6)
    c = camlerp(t, [(BOUNDS[1], 810, 1800, 1.15), (tca, 810, 2000, 1.05), (BOUNDS[2], 810, 2000, 1.05)])
    return cam(w, *c, shake=0.1 if ringing else 0, t=t), {}


def S3(t):
    w = bg_home().copy()
    tli, tsa, tti, tho = wt(3, 'Lily'), wt(3, 'Sandy'), wt(3, 'tiniest'), wt(3, 'hourglass')
    wave = (150 + 22 * math.sin(t * 10)) if tli - 0.3 <= t < tsa - 0.2 else 8
    draw_lily(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tsa - 1.0:
        q = ease_out(p_(t, tsa - 1.0, 0.8))
        draw_sandy(w, t, 1150, GY - 460, 0.55, 'cheer' if t > tsa + 0.2 else 'happy', level=0.5, hop=900 * (1 - q), shadow=q > 0.9)
        if t > tti:
            sparkles(w, 1150, GY - 800, p_(t, tti, 0.8), spread=220, seed=5, n=6, size=0.7)
        if t > tho:
            big_word(w, 'Tiny!', 1150, GY - 1100, p_(t, tho, 1.2), size=110, col=(255, 220, 120), rot=-6)
    c = camlerp(t, [(BOUNDS[2], 660, 1980, 1.15), (tsa - 0.6, 760, 1980, 1.15), (tsa + 0.2, 900, 2100, 1.3), (tti, 1140, 2250, 1.8), (BOUNDS[3], 1150, 2250, 1.85)])
    return cam(w, *c), {}


def S4(t): return sside(t, ls(4), 'cheer', bg='home')


def S5(t):
    w = bg_kitchen().copy()
    tpo, tbr, tlo, tju, tbo = wt(5, 'popcorn'), wt(5, 'brring'), wt(5, 'loud'), wt(5, 'jumped'), wt(5, 'bowl')
    put(w, rrect(700, 80, 30, (200, 150, 100), bevel=20, spec=0.5), 1150, GY - 700, shadow=False)
    put(w, rrect(80, 640, 30, (170, 120, 80), bevel=20), 1150, GY - 20, shadow=False)
    bx, by = 1150, GY - 740
    put(w, bowl(), bx, by, s=1.0, shadow=False)
    if t < tju:
        put(w, popcorn('laugh' if t > tbr else 'bored'), bx, by - 150, s=0.55, shadow=False)
    else:
        rnd = random.Random(5)
        for k in range(14):
            vx, vy = rnd.uniform(-900, 900), rnd.uniform(-2300, -1500)
            dt = t - tju
            x = bx + vx * dt
            y = by - 200 + vy * dt + 2200 * dt * dt
            put(w, kernel(), x, min(y, GY - 30), s=0.9, ang=dt * 400 * (1 if k % 2 else -1), shadow=False)
        big_word(w, 'Pop pop pop!', 1100, GY - 1700, p_(t, tju, 1.3), size=110, col=(255, 255, 255), rot=6)
    face = 'happy' if t < tpo + 0.6 else ('annoyed' if t < tbr else 'shock')
    tcl = tpo + 0.6
    draw_lily(w, t, 450, GY, 1.0, face, (40, 40) if t > tbr else (8, 8), clock=pop_in(t, tcl), ring=t > tbr, shake=0.5 if t > tbr else 0)
    if t > tbr:
        big_word(w, 'Brring!', 450, GY - 1800, p_(t, tbr, 0.9), size=150, col=(255, 230, 90), rot=-8)
    if t > tbo:
        big_word(w, 'My popcorn!', 700, 1150, p_(t, tbo, 1.2), size=100, col=(255, 200, 120), rot=-4)
    c = camlerp(t, [(BOUNDS[4], 700, 2000, 1.05), (tpo, 950, 2150, 1.25), (tcl, 600, 2000, 1.15), (tbr, 600, 1900, 1.1), (tju, 810, 1800, 1.0), (BOUNDS[5], 810, 1800, 1.0)])
    return cam(w, *c, shake=0.12 if t > tbr else 0, t=t), {}


def S6(t):
    w = town(t)
    tda, tbu, tmi, tbi, tpi = wt(6, 'Dad'), wt(6, 'bus'), wt(6, 'minute'), wt(6, 'big'), wt(6, 'pizza')
    put(w, lamp_post(), 1350, GY, s=1.3, shadow=False)
    put(w, rrect(300, 90, 30, (90, 170, 230), bevel=20, spec=0.6), 1350, GY - 1150, shadow=False)
    big_word(w, 'Bus', 1350, GY - 1180, 0.5, size=70, col=(255, 255, 255), rot=0)
    hx, hy = folk_n(w, t, 760, GY, 1.0, 'dad', 'grump' if t > tmi else 'happy')
    size = 1.0 if t < tbi else 1.0 + 1.6 * ease_out_back(p_(t, tbi, 0.5))
    head_clock(w, t, 760, hy + 40, 1.0, pop_in(t, tmi), ring=t > tmi + 0.3, size=size, col=(250, 170, 60) if t > tpi - 0.3 else CLK)
    if t > tmi:
        for k, nm in enumerate(('Tick', 'Tock')):
            if tmi + 0.3 * k < t < tbi:
                big_word(w, nm, 350 + 800 * k, GY - 1500, p_(t, tmi + 0.3 * k, 0.8), size=110, col=(255, 255, 255), rot=-6 + 12 * k)
    if t > tpi:
        big_word(w, 'Pizza size!', 760, 700, p_(t, tpi, 1.2), size=120, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[5], 900, 2000, 1.0), (tbu, 1000, 2050, 1.05), (tmi, 800, 1900, 1.1), (tbi, 810, 1600, 1.0), (BOUNDS[6], 810, 1550, 1.0)])
    return cam(w, *c, shake=0.1 if t > tbi else 0, t=t), {}


def S7(t): return sside(t, ls(7), 'cheer', bg='town', level=0.7)


def S8(t):
    w = bg_kitchen().copy()
    tgr, tco, tcl, tha, tgl, tfl = wt(8, 'Grandma'), wt(8, 'cookies'), wt(8, 'cool'), wt(8, 'hard'), wt(8, 'glasses'), wt(8, 'flew')
    put(w, rrect(600, 80, 30, (200, 150, 100), bevel=20, spec=0.5), 1150, GY - 700, shadow=False)
    put(w, rrect(80, 640, 30, (170, 120, 80), bevel=20), 1150, GY - 20, shadow=False)
    if t > tco - 0.3:
        put(w, cookie_tray(), 1150, GY - 740, s=ease_out_back(p_(t, tco - 0.3, 0.3)), shadow=False)
        for k in range(3):
            yy = GY - 900 - 120 * (((t * 0.8) + k * 0.33) % 1)
            put(w, with_alpha(ellipse(60, 80, (255, 255, 255), bevel=10), 0.5), 1050 + k * 100, yy, shadow=False)
    hx, hy = folk_n(w, t, 520, GY, 1.0, 'grandma', 'shock' if t > tha else 'happy', ang=3 * math.sin(t * 60) if t > tha else 0)
    head_clock(w, t, 520, hy + 40, 1.0, pop_in(t, tcl), ring=t > tha - 0.3, size=1.3)
    if t < tfl:
        put(w, glasses(), 520, hy + 300, s=0.8, shadow=False)
    else:
        dt = t - tfl
        put(w, glasses(), 520 + 1200 * dt, hy + 300 - 1400 * dt + 1200 * dt * dt, s=0.8, ang=dt * 720, shadow=False)
        big_word(w, 'Whoosh!', 1000, 1100, p_(t, tfl, 1.0), size=130, col=(255, 255, 255), rot=8)
    if t > tha - 0.3:
        big_word(w, 'Brring!', 520, hy - 600, p_(t, tha - 0.3, 0.9), size=140, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[7], 810, 2000, 1.0), (tco, 950, 2100, 1.15), (tcl, 650, 1900, 1.1), (tfl, 810, 1800, 1.0), (BOUNDS[8], 810, 1800, 1.0)])
    return cam(w, *c, shake=0.12 if t > tha else 0, t=t), {}


def S9(t):
    w = town(t)
    tmi, tla, tst, twh = wt(9, 'Mister'), wt(9, 'lamp'), wt(9, 'stopwatch'), wt(9, 'wheel')
    gx = lerp(-700, 700, ease_out(p_(t, tmi - 0.4, 0.6)))
    if t > tla - 0.3:
        put(w, lamp_post(), 1350, GY, s=1.7, shadow=False)
    hx, hy = draw_rush(w, t, gx, GY, 0.95, 'shout' if t > tmi else 'frown', (12, 12), watch=t > tst - 0.2)
    if t < tmi:
        speed_lines(w, gx - 200, GY - 1200, t * 2, sd=1, s=1.2)
    if t > tst - 0.2:
        sparkles(w, gx - 40, GY - 1100, p_(t, tst - 0.2, 0.8), spread=360, seed=9, n=6)
    if t > twh:
        big_word(w, 'Tick tick tick!', gx, GY - 2350, p_(t, twh, 1.0), size=110, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[8], 810, 1900, 1.0), (tmi + 0.2, 700, hy + 400, 1.3), (tla, 800, 1700, 1.0), (tst, 700, GY - 1150, 1.4), (twh, 810, 1650, 1.0), (BOUNDS[9], 810, 1650, 1.0)])
    img = cam(w, *c, shake=0.2 if 0 < t - tmi < 0.3 else 0, t=t)
    return vig(img, 0.3), {}


def S10(t):
    w = town(t)
    tzo, tdo, tsh, thu, tth = wt(10, 'zoomed'), wt(10, 'door'), wt(10, 'shouted'), wt(10, 'hurry'), wt(10, 'there')
    put(w, house((240, 150, 170)), 1150, GY - 30, s=1.6, shadow=False)
    folk_n(w, t, 1150, GY, 0.9, 'baker', 'shock' if t > thu else 'happy')
    gx = lerp(-400, 430, ease_out(p_(t, tzo, 0.6)))
    hx, hy = draw_rush(w, t, gx, GY, 0.8, 'shout' if t > tsh else 'frown', (12, 120 if t > thu else 12))
    if tzo < t < tzo + 0.7:
        speed_lines(w, gx - 200, GY - 1100, t * 2, sd=1)
    if t > thu:
        big_word(w, 'Hurry up!', 810, 1250, p_(t, thu, 1.0), size=150, col=(255, 120, 110), rot=-4)
    if t > tth:
        big_word(w, 'Are we there yet?', 810, 1500, p_(t, tth - 0.3, 1.0), size=90, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[9], 810, 2000, 1.0), (tsh, hx + 150, hy + 400, 1.25), (thu, 810, 1900, 1.0), (BOUNDS[10], 810, 1900, 1.0)])
    return vig(cam(w, *c, shake=0.15 if 0 < t - thu < 0.4 else 0, t=t), 0.3), {}


ROW = [(230, 'mom'), (560, 'dad'), (890, 'baker'), (1220, 'teacher'), (1500, 'cook')]
CCOL = [CLK, (70, 150, 240), (250, 170, 60), (120, 200, 110), (200, 110, 230)]


def S11(t):
    w = town(t)
    tb = [wt(11, 'brring'), wt(11, 'brring', 1), wt(11, 'brring', 2)]
    tst = wt(11, 'street')
    for k, (x, kind) in enumerate(ROW):
        t0 = tb[k] if k < 3 else wt(11, 'clocks') + 0.2 * (k - 3)
        hx_, hy_ = folk_n(w, t, x, GY, 0.72, kind, 'shock' if t > t0 else 'happy', ang=3 * math.sin(t * 50 + k) if t > t0 else 0)
        head_clock(w, t, x, hy_ + 30, 0.72, pop_in(t, t0), ring=True, col=CCOL[k])
    for k in range(3):
        if t > tb[k]:
            big_word(w, 'Brring!', 300 + 500 * k, 1150 + 80 * k, p_(t, tb[k], 0.7), size=110, col=(255, 230, 90), rot=-8 + 7 * k)
    c = camlerp(t, [(BOUNDS[10], 810, 2050, 1.05), (tst, 810, 2000, 1.05), (BOUNDS[11], 810, 2000, 1.08)])
    return cam(w, *c, shake=0.1 if t > tb[0] else 0, t=t), {}


def S12(t): return sside(t, ls(12), 'flat', bg='town', pop=False, level=0.5)


def S13(t):
    w = town(t)
    tdo, tcl, tpi = wt(13, 'dog'), wt(13, 'clock'), wt(13, 'pigeons')
    put(w, lamp_post(), 1300, GY, s=1.5, shadow=False)
    put(w, dog(), 600, GY, s=1.0)
    head_clock(w, t, 720, GY - 330, 0.75, pop_in(t, tcl), ring=True)
    if t > tcl:
        big_word(w, 'Woof?!', 600, GY - 1150, p_(t, tcl + 0.2, 1.0), size=110, col=(255, 255, 255), rot=-6)
    for k in range(3):
        px = 1060 + k * 190
        put(w, pigeon(int(t * 6) % 2 if t < tpi else 1), px, GY, s=0.55)
        head_clock(w, t, px, GY - 260, 0.3, pop_in(t, tpi + 0.15 * k), ring=True, col=CCOL[k + 1])
    c = camlerp(t, [(BOUNDS[12], 700, 2200, 1.25), (tcl + 0.4, 700, 2150, 1.25), (tpi - 0.2, 1200, 2300, 1.35), (BOUNDS[13], 1250, 2300, 1.4)])
    return cam(w, *c), {}


def S14(t):
    w = town(t)
    tsh, thu, tcl, tlo, tsk = wt(14, 'shouted'), wt(14, 'hurry'), wt(14, 'clock'), wt(14, 'loud'), wt(14, 'shake')
    hx, hy = draw_rush(w, t, 330, GY, 0.85, 'shout' if t > tsh else 'frown', (12, 110 if t > thu else 30))
    face = 'happy' if t < thu else ('annoyed' if t < tlo else 'shock')
    big = 1.0 + 0.5 * ease_out_back(p_(t, tlo, 0.4)) if t > tlo else 1.0
    draw_lily(w, t, 1150, GY, 0.95, face, (40, 40) if t > tlo else (8, 8), flip=True, clock=pop_in(t, tcl - 0.2), ring=t > tcl,
              csize=big, shake=1.2 if t > tsk else (0.4 if t > tcl else 0))
    if t > thu:
        big_word(w, 'Hurry up!', 700, 1200, p_(t, thu, 0.9), size=140, col=(255, 120, 110), rot=-5)
    if t > tlo:
        big_word(w, 'Brring!', 1150, GY - 1800, p_(t, tlo, 1.0), size=160, col=(255, 230, 90), rot=6)
    if t > tsk:
        big_word(w, 'Shake shake!', 1150, GY - 2150, p_(t, tsk, 1.0), size=100, col=(255, 255, 255), rot=-4)
    c = camlerp(t, [(BOUNDS[13], 810, 2000, 1.0), (tsh, 600, 1800, 1.0), (tcl, 1050, 2000, 1.15), (tsk, 1100, 2000, 1.2), (BOUNDS[14], 1100, 2000, 1.2)])
    return cam(w, *c, shake=0.25 if t > tsk else (0.1 if t > tcl else 0), t=t), {}


def S15(t):
    w = town(t)
    tsa, ttu, tup, tdo = wt(15, 'Sandy'), wt(15, 'turned'), wt(15, 'upside'), wt(15, 'down')
    draw_lily(w, t, 600, GY, 1.0, 'shock', (40, 40), clock=1.0, ring=True, csize=1.5, shake=0.8)
    q = ease_out(p_(t, tsa - 0.3, 0.6))
    sx_, sy_ = lerp(1700, 1150, q), GY
    rot = 180 * ease_io(p_(t, ttu, 0.8))
    lvl = 0.9
    hop = 260 * math.sin(math.pi * p_(t, ttu, 0.8)) if t > ttu else 0
    put(w, sandy('cheer' if t > tdo else 'happy', lvl), sx_, sy_ - 300 - hop, s=0.6, ang=rot, anchor='c', shadow=False)
    ground_shadow(w, sx_, GY, 200, 30)
    if t > tdo:
        for k in range(6):
            yy = GY - 500 + 300 * (((t - tdo) * 1.2 + k / 6) % 1)
            put(w, ellipse(20, 20, SAND, bevel=4), sx_ + 4 * math.sin(k), yy, shadow=False)
        big_word(w, 'Shhh...', sx_, GY - 1000, p_(t, tdo, 1.0), size=120, col=(255, 220, 140), rot=-6)
    c = camlerp(t, [(BOUNDS[14], 810, 2000, 1.0), (tsa, 900, 2050, 1.05), (ttu, 1100, 2300, 1.4), (BOUNDS[15], 1100, 2300, 1.45)])
    return cam(w, *c, shake=0.06, t=t), {}


def S16(t): return sside(t, ls(16), 'calm', bg='town', level=0.8)


def S17(t):
    w = town(t)
    tde, tbr, twa, tcl, tfl = wt(17, 'deep'), wt(17, 'breath'), wt(17, 'watched'), wt(17, 'cloud'), wt(17, 'float')
    calm = t > tbr
    sw = 1.0 + 0.08 * math.sin(math.pi * p_(t, tde, 1.2)) if t > tde else 1.0
    draw_lily(w, t, 700, GY, 1.0, 'calm' if calm else 'shock', (8, 8) if calm else (40, 40), clock=1.0, ring=t < tbr,
              csize=1.5 - 0.5 * p_(t, tbr, 1.0), shake=0 if calm else 0.6, sx=sw, sy=sw)
    draw_sandy(w, t, 1200, GY, 0.5, 'calm', level=0.3 + 0.4 * p_(t, tde, 3.0))
    cx_ = lerp(300, 1300, p_(t, twa - 0.5, le(17) - twa + 1.0))
    if t > twa - 0.5:
        put(w, cloud_spr(), cx_, 750, s=0.9, anchor='c', shadow=False)
    if t > tde:
        big_word(w, 'In...', 1150, GY - 1550, p_(t, tde, 0.9), size=110, col=(200, 230, 255), rot=-5)
    if t > tbr + 0.4:
        big_word(w, '...and out.', 400, GY - 1650, p_(t, tbr + 0.4, 1.0), size=100, col=(200, 230, 255), rot=4)
    c = camlerp(t, [(BOUNDS[16], 800, 2050, 1.1), (tbr, 800, 2050, 1.1), (twa, 810, 1500, 1.0), (BOUNDS[17], 810, 1500, 1.0)])
    return cam(w, *c), {}


def S18(t):
    w = town(t)
    tdi, tsp, tqu = wt(18, 'Ding'), wt(18, 'sparkles'), wt(18, 'quiet')
    for k, (x, kind) in enumerate(ROW[:2] + ROW[3:]):
        xx = [200, 450, 1180, 1430][k]
        hx_, hy_ = folk_n(w, t, xx, GY, 0.62, kind, 'happy' if t > tqu else 'shock')
        tk = tqu + 0.15 * k
        head_clock(w, t, xx, hy_ + 30, 0.62, 1.0 - p_(t, tk, 0.25), ring=True, col=CCOL[k])
        if t > tk:
            sparkles(w, xx, hy_ - 100, p_(t, tk, 0.8), spread=150, seed=40 + k, n=4, size=0.6)
    draw_lily(w, t, 810, GY, 1.0, 'happy', (150, 150) if t > tsp else (8, 8), clock=1.0 - p_(t, tdi, 0.25), ring=False)
    if t > tdi:
        sparkles(w, 810, GY - 1350, p_(t, tdi, 1.2), spread=320, seed=18, n=9, size=1.1)
        big_word(w, 'Ding!', 810, GY - 1800, p_(t, tdi, 0.9), size=170, col=(255, 230, 90), rot=-6)
    if t > tqu:
        big_word(w, 'Shhh...', 810, 1100, p_(t, tqu, 1.2), size=110, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[17], 810, 1950, 1.2), (tdi + 0.3, 810, 2000, 1.15), (tqu, 810, 2000, 1.0), (BOUNDS[18], 810, 2000, 1.0)])
    return cam(w, *c), ({'confetti': tdi} if t > tdi else {})


def S19(t):
    w = town(t)
    tso, twa, tni, tmr, tno = wt(19, 'Soon'), wt(19, 'waiting'), wt(19, 'nicely'), wt(19, 'Rush'), wt(19, 'not')
    for k, (x, kind) in enumerate(ROW[1:]):
        xx = 560 + 260 * k
        folk_n(w, t, xx, GY, 0.62, kind, 'happy', hop=10 * abs(math.sin(t * 2 + k)))
    draw_lily(w, t, 1480, GY, 0.62, 'happy', (8, 8))
    hx, hy = draw_rush(w, t, 220, GY, 0.85, 'shout' if t > tno else 'frown', (12, 12), ang=3 * math.sin(t * 30) if t > tno else 0)
    if t > tni:
        hearts(w, 1000, GY - 1200, p_(t, tni, 1.4), n=4, seed=19)
    if t > tno:
        big_word(w, 'Hmph!', hx + 100, hy - 300, p_(t, tno, 0.9), size=140, col=(255, 120, 110), rot=6)
    c = camlerp(t, [(BOUNDS[18], 900, 2000, 1.0), (twa, 1000, 2100, 1.1), (tmr, 400, hy + 450, 1.3), (BOUNDS[19], 380, hy + 450, 1.35)])
    return vig(cam(w, *c), 0.3 * p_(t, tmr, 0.4)), {}


def S20(t):
    w = town(t)
    tgr, tsa, tsh, tsd, tra = wt(20, 'grabbed'), wt(20, 'Sandy'), wt(20, 'shook'), wt(20, 'sand'), wt(20, 'ran')
    hx, hy = draw_rush(w, t, 450, GY, 0.85, 'shout' if t > tgr else 'frown', (12, 130 if t > tgr else 30))
    draw_lily(w, t, 1250, GY, 0.85, 'shock' if t > tgr else 'happy', (40, 40) if t > tgr else (8, 8), flip=True)
    if t < tgr:
        draw_sandy(w, t, 1000, GY, 0.45, 'happy', level=0.5)
    else:
        q = ease_out(p_(t, tgr, 0.35))
        sx_ = lerp(1000, 450 + 330, q)
        sy_ = lerp(GY - 150, GY - 1550, q)
        shake = 30 * math.sin(t * 40) if t > tsh else 0
        lvl = 1.0 - p_(t, tsh + 0.2, 1.2) if t > tsh else 0.5
        put(w, sandy('shock', 0.5, empty=t > tra + 0.3), sx_ + shake, sy_, s=0.45, ang=180 + 25 * math.sin(t * 40) if t > tsh else 0, anchor='c', shadow=False)
        if t > tsh:
            rnd = random.Random(20)
            for k in range(18):
                dt = (t - tsh + rnd.random()) % 1.0
                put(w, ellipse(22, 22, SAND, bevel=4), sx_ + rnd.uniform(-60, 60), sy_ + 150 + 1350 * dt * dt, shadow=False)
            pile = 120 * p_(t, tsh, 2.0)
            put(w, ellipse(int(200 + 2 * pile), int(30 + pile * 0.5), SAND, bevel=20, spec=0.4), sx_, GY - 10, shadow=False)
        if t > tsd:
            big_word(w, 'Shake shake!', sx_, sy_ - 450, p_(t, tsd - 0.3, 1.0), size=110, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.0), (tgr, 810, 1900, 1.0), (tsh, 750, 1700, 1.2), (BOUNDS[20], 760, 1800, 1.15)])
    return cam(w, *c, shake=0.1 if t > tsh else 0, t=t), {}


def S21(t):
    w = night_town().copy()
    tbi, tst, tmi, tmd = wt(21, 'big'), wt(21, 'stopped'), wt(21, 'minute'), wt(21, 'midnight')
    put(w, town_clock(59 if t > tst else 57 + int(2 * p_(t, ls(21), tst - ls(21)))), 810, GY - 50, s=1.05, shadow=False)
    if t > tst:
        big_word(w, 'Clunk.', 1300, 1000, p_(t, tst, 1.0), size=140, col=(255, 255, 255), rot=8)
    if t > tmd:
        big_word(w, 'Eleven fifty nine...', 810, 400, p_(t, tmd, 1.2), size=90, col=(255, 230, 90), rot=-4)
    c = camlerp(t, [(BOUNDS[20], 810, 1700, 1.0), (tbi, 810, 1600, 1.0), (tst, 810, 1300, 1.3), (BOUNDS[21], 810, 1250, 1.4)])
    return vig(cam(w, *c, shake=0.15 if 0 < t - tst < 0.3 else 0, t=t), 0.35), {}


def S22(t):
    w = night_town().copy()
    tne, tye, tev = wt(22, 'New'), wt(22, "Year"), wt(22, 'Eve')
    put(w, town_clock(59), 1250, GY - 50, s=0.75, shadow=False)
    draw_lily(w, t, 500, GY, 0.95, 'shock' if t < tev else 'sad', (40, 40))
    put(w, ellipse(200, 40, SAND, bevel=14), 850, GY - 10, shadow=False)
    if t > tne:
        big_word(w, 'Oh no...', 500, GY - 1500, p_(t, tev, 1.0), size=130, col=(255, 255, 255), rot=-5)
    img = cam(w, 830, GY - 800, 1.0 + 0.3 * ease_io(p_(t, ls(22), le(22) - ls(22) + 0.8)))
    img = gloom(img, 0.3 * p_(t, tev, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4), fx


def CARD(t): return lcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'impatient'), 'tick', 0.3); a(wt(1, 'impatient'), 'tick', 0.3, 0.25); a(wt(1, 'pops'), 'pop', 0.45); a(wt(1, 'head'), 'tickle', 0.35)
    a(wt(2, 'rings'), 'tickle', 0.35); a(wt(2, 'calm'), 'wind', 0.2); a(wt(2, 'down'), 'sparkle', 0.4)
    a(wt(3, 'Lily'), 'pop', 0.3); a(wt(3, 'Sandy'), 'whoosh', 0.3, -0.8); a(wt(3, 'tiniest'), 'sparkle', 0.4)
    for i in (4, 7, 16):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1)
    a(ls(12), 'trombone', 0.3, 0.2)
    a(wt(5, 'popcorn') + 0.6, 'pop', 0.4); a(wt(5, 'brring'), 'tickle', 0.4); a(wt(5, 'jumped'), 'pop', 0.4); a(wt(5, 'jumped'), 'pop', 0.35, 0.15); a(wt(5, 'jumped'), 'pop', 0.35, 0.3)
    a(wt(6, 'minute'), 'tick', 0.35); a(wt(6, 'minute'), 'tick', 0.35, 0.3); a(wt(6, 'big'), 'whoosh', 0.3); a(wt(6, 'pizza'), 'pop', 0.4)
    a(wt(8, 'cool'), 'pop', 0.4); a(wt(8, 'hard') - 0.3, 'tickle', 0.4); a(wt(8, 'flew'), 'whoosh', 0.45)
    a(wt(9, 'Mister'), 'boom', 0.45); a(wt(9, 'Mister'), 'stinger', 0.3); a(wt(9, 'Mister') - 0.4, 'whoosh', 0.4); a(wt(9, 'wheel'), 'tick', 0.4)
    a(wt(10, 'zoomed'), 'whoosh', 0.45); a(wt(10, 'hurry'), 'stinger', 0.3)
    for k in range(3):
        a(wt(11, 'brring', k), 'tickle', 0.35); a(wt(11, 'brring', k), 'pop', 0.3)
    a(wt(13, 'clock'), 'pop', 0.4); a(wt(13, 'pigeons'), 'pop', 0.3); a(wt(13, 'pigeons'), 'pop', 0.3, 0.15); a(wt(13, 'pigeons'), 'pop', 0.3, 0.3)
    a(wt(14, 'hurry'), 'stinger', 0.3); a(wt(14, 'loud'), 'tickle', 0.45); a(wt(14, 'shake'), 'rumble', 0.35)
    a(wt(15, 'Sandy'), 'whoosh', 0.3); a(wt(15, 'upside'), 'whoosh', 0.3); a(wt(15, 'down'), 'sparkle', 0.4)
    a(wt(17, 'deep'), 'wind', 0.25); a(wt(17, 'cloud'), 'sparkle', 0.3)
    a(wt(18, 'Ding'), 'sparkle', 0.5); a(wt(18, 'Ding'), 'pop', 0.4); a(wt(18, 'quiet'), 'sparkle', 0.3)
    a(wt(19, 'nicely'), 'cheer', 0.3); a(wt(19, 'Rush'), 'stinger', 0.35)
    a(wt(20, 'grabbed'), 'whoosh', 0.4); a(wt(20, 'shook'), 'rumble', 0.4); a(wt(20, 'ran'), 'rolling', 0.3)
    a(wt(21, 'stopped'), 'boom', 0.45); a(wt(21, 'midnight'), 'stinger', 0.35)
    a(wt(22, 'Eve'), 'trombone', 0.25)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
