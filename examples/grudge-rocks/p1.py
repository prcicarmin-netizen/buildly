"""Part one: when you stay mad at someone, a rock drops into your backpack."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from grlib import *

SIS = 2   # little sister (kid sprite)


def town(t):
    return bg_town().copy()


def pack_xy(x, yb, s, rw, flip=False, bend=0.0):
    sd = 1 if flip else -1
    return x + sd * (150 * s + rw * 0.4 * s), yb - (640 + 150 * bend) * s


def fall(w, t, t0, x, y, rw, seed=3, col=ROCK, d=0.4, h=1700, label=None):
    """Rock falling so that its bottom lands at y exactly at t0. Returns True once landed."""
    if t < t0 - d:
        return False
    if t < t0:
        q = p_(t, t0 - d, d)
        put(w, rock(int(rw), seed, col, label), x, y - h * (1 - q * q), s=1.0, ang=20 * (1 - q), shadow=False)
        return False
    return True


def grow(t, keys):
    """Piecewise rock width from [(time, width), ...] with a springy ease."""
    v = keys[0][1]
    for (t0, w0), (t1, w1) in zip(keys, keys[1:]):
        if t >= t0:
            v = lerp(w0, w1, ease_out_back(p_(t, t0, max(0.01, min(0.35, t1 - t0)))))
    if t >= keys[-1][0]:
        v = keys[-1][1]
    return v


def fry_box(w, x, y, s=1.0, n=5):
    for k in range(n):
        put(w, rrect(34, 200, 12, (255, 214, 80), angle=-14 + 7 * k, bevel=10, spec=0.6), x - 60 + 30 * k, y - 120, s=s, shadow=False)
    put(w, rrect(200, 170, 30, (230, 50, 60), bevel=24, spec=0.7), x, y, s=s, shadow=False)


def S1(t):
    w = town(t)
    tma, tro, tdr, tba = wt(1, 'mad'), wt(1, 'rock'), wt(1, 'drops'), wt(1, 'backpack')
    face = 'annoyed' if t > tma else tface(t, ls(1), tma, 'happy', 'talk')
    rw = 300
    px, py = pack_xy(810, GY, 1.0, rw)
    landed = fall(w, t, tba, px, py, rw)
    draw_eli(w, t, 810, GY, 1.0, face if t < tba else 'shock', (40, 40) if t > tba else (8, 8), rockw=rw if landed else 0, rock_q=1.0,
             bend=0.25 * ease_out(p_(t, tba, 0.3)))
    if t > tma:
        big_word(w, 'Grrr...', 1200, GY - 1450, p_(t, tma, 1.0), size=110, col=(255, 140, 120), rot=6)
    if landed:
        big_word(w, 'Bonk!', px, py - 520, p_(t, tba, 0.9), size=160, col=(255, 230, 90), rot=-8)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tma, 810, 2050, 1.2), (tro, 760, 1950, 1.15), (BOUNDS[1], 760, 2000, 1.2)])
    return cam(w, *c, shake=0.15 if 0 < t - tba < 0.3 else 0, t=t), {}


def S2(t):
    w = town(t)
    tbi, tev, tfo = wt(2, 'bigger'), wt(2, 'every'), wt(2, 'forgive')
    rw = grow(t, [(0, 300), (tbi, 460), (tev + 0.3, 560), (tfo, 680)])
    bend = 0.25 + 0.75 * ease_out(p_(t, tbi, 1.4))
    draw_eli(w, t, 900, GY, 1.0, 'sad' if t > tbi else 'shock', (30, 30), rockw=rw, bend=bend, ang=2 * math.sin(t * 9) if t > tfo else 0)
    if t > tbi:
        big_word(w, 'Heavier...', 900, GY - 1600, p_(t, tbi, 1.4), size=110, col=(255, 255, 255), rot=-5)
    if t > tfo:
        big_word(w, 'Oof!', 1350, GY - 900, p_(t, tfo, 1.0), size=140, col=(255, 230, 90), rot=8)
    c = camlerp(t, [(BOUNDS[1], 760, 2000, 1.2), (tbi, 760, 1900, 1.05), (BOUNDS[2], 800, 1950, 1.05)])
    return cam(w, *c), {}


def S3(t):
    w = bg_home().copy()
    tel, twi, tti, tli = wt(3, 'Eli'), wt(3, 'Wisp'), wt(3, 'tiniest'), wt(3, 'lightest')
    wave = (150 + 22 * math.sin(t * 10)) if tel - 0.3 <= t < twi - 0.2 else 8
    draw_eli(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > twi - 1.0:
        q = ease_out(p_(t, twi - 1.0, 1.0))
        hop = 900 * (1 - q)
        draw_wisp(w, t, 1150 + 160 * math.sin((1 - q) * 6), GY - 460, 0.55, 'cheer' if t > twi + 0.2 else 'happy', hop=hop, shadow=q > 0.9)
        if t > tti:
            sparkles(w, 1150, GY - 800, p_(t, tti, 0.8), spread=220, seed=5, n=6, size=0.7)
        if t > tli:
            big_word(w, 'So light!', 1150, GY - 1100, p_(t, tli, 1.2), size=100, col=(255, 200, 230), rot=-6)
    c = camlerp(t, [(BOUNDS[2], 660, 1980, 1.15), (twi - 0.6, 760, 1980, 1.15), (twi + 0.2, 900, 2100, 1.3), (tti, 1140, 2250, 1.8), (BOUNDS[3], 1150, 2250, 1.85)])
    return cam(w, *c), {}


def S4(t): return wside(t, ls(4), 'cheer', bg='home')


def S5(t):
    w = bg_home().copy()
    tsi, tat, tfr, tbo, tpo = wt(5, 'sister'), wt(5, 'ate'), wt(5, 'fry'), wt(5, 'bonk'), wt(5, 'potato')
    sx_ = 430
    folk_n(w, t, sx_, GY, 1.1, SIS, 'happy')
    if t < tat + 0.3:
        put(w, rrect(34, 200, 12, (255, 214, 80), angle=-30, bevel=10, spec=0.6), sx_ + 150, GY - 520 - 120 * ease_out(p_(t, tsi, 0.4)), s=1.0, shadow=False)
    elif t < tat + 1.0:
        big_word(w, 'Munch!', sx_, GY - 1050, p_(t, tat + 0.3, 0.8), size=110, col=(255, 230, 90), rot=-6)
    rw = 260
    px, py = pack_xy(1150, GY, 0.95, rw, flip=True)
    landed = fall(w, t, tbo, px, py, rw, seed=4)
    face = 'happy' if t < tat + 0.3 else ('annoyed' if t < tbo else 'shock')
    draw_eli(w, t, 1150, GY, 0.95, face, (30, 30) if t > tfr else (8, 8), flip=True, rockw=rw if landed else 0)
    if landed:
        big_word(w, 'Bonk!', px, py - 450, p_(t, tbo, 0.9), size=150, col=(255, 230, 90), rot=8)
    if t > tpo:
        put(w, ellipse(300, 190, (190, 140, 90), angle=-10, bevel=40, spec=0.5), 600, GY - 1400 + 30 * math.sin(t * 4), s=1.0, shadow=False)
        big_word(w, 'Potato size!', 600, GY - 1650, p_(t, tpo, 1.3), size=95, col=(255, 255, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.0), (tat, 600, 2100, 1.25), (tfr, 900, 2000, 1.05), (tbo - 0.1, 1100, 2150, 1.25), (tpo, 900, 2050, 1.05), (BOUNDS[5], 900, 2050, 1.05)])
    return cam(w, *c, shake=0.12 if 0 < t - tbo < 0.3 else 0, t=t), {}


def S6(t):
    w = town(t)
    tst, twe, twa, tgr = wt(6, 'stayed'), wt(6, 'week'), wt(6, 'walk'), wt(6, 'grandpa')
    rw = grow(t, [(0, 260), (twe, 520)])
    bend = ease_out(p_(t, twa - 0.3, 0.6))
    x = lerp(350, 1250, p_(t, ls(6), le(6) - ls(6)))
    step = abs(math.sin(t * (3 if t > twa else 6)))
    for k, (dd, nm) in enumerate(((0, 'Mon'), (0.5, 'Tue'), (1.0, 'Wed'))):
        if twe - 1.0 + dd < t < twa:
            big_word(w, nm, 300 + 400 * k, 1200, p_(t, twe - 1.0 + dd, 0.9), size=110, col=(255, 255, 255), rot=-6 + 6 * k)
    draw_eli(w, t, x, GY, 0.95, 'annoyed' if t < twa else 'sad', (30, 30) if t > twa else (8, 8), hop=20 * step, rockw=rw, bend=bend,
             flip=True)
    if t > twa:
        put(w, rrect(30, 560, 14, (150, 100, 60), bevel=10, spec=0.6), x + 260, GY, s=1.0, ang=-8, shadow=False)
        put(w, rrect(110, 30, 14, (150, 100, 60), bevel=10, spec=0.6), x + 230, GY - 550, s=1.0, shadow=False)
    if t > tgr:
        big_word(w, 'Creak...', x - 50, GY - 1500, p_(t, tgr, 1.2), size=110, col=(255, 230, 160), rot=5)
    c = camlerp(t, [(BOUNDS[5], 600, 2000, 1.05), (twa, 900, 2050, 1.1), (BOUNDS[6], 1050, 2100, 1.15)])
    return cam(w, *c), {}


def S7(t):
    w = town(t)
    tda, tgn, tro, tfr = wt(7, "dad"), wt(7, 'gnome'), wt(7, 'rock'), wt(7, 'fridge')
    put(w, house((120, 200, 230)), 1300, GY - 200, s=1.2, shadow=False)
    if t > tgn - 0.3:
        put(w, gnome(), 1120, GY - 20, s=0.95 * ease_out_back(p_(t, tgn - 0.3, 0.3)), shadow=True)
    rw = 700
    landed = fall(w, t, tro, 330, GY - 520, rw, seed=6, h=2400)
    if landed:
        sq = 1 - 0.1 * math.exp(-(t - tro) * 6)
        put(w, rock(rw, 6), 330, GY - 520, s=1.0, sy=sq, shadow=False)
    folk_n(w, t, 620, GY, 1.0, 'dad', 'grump' if t > tgn else 'happy')
    if landed:
        poof(w, 330, GY - 600, p_(t, tro, 0.5), size=1.2, col=(220, 210, 200), seed=7)
        big_word(w, 'Thud!', 330, GY - 1250, p_(t, tro, 0.9), size=150, col=(255, 230, 90), rot=-8)
    if t > tfr - 0.2:
        put(w, fridge(), 1450, GY, s=0.55 * ease_out_back(p_(t, tfr - 0.2, 0.3)), shadow=False)
    if t > tgn:
        big_word(w, 'Hmph!', 1120, GY - 650, p_(t, tgn, 0.9), size=100, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.0), (tgn, 950, 2150, 1.2), (tro - 0.2, 600, 1950, 1.0), (tfr, 810, 1950, 1.0), (BOUNDS[7], 810, 1950, 1.0)])
    return cam(w, *c, shake=0.2 if 0 < t - tro < 0.35 else 0, t=t), {}


def S8(t): return wside(t, ls(8), 'cheer', bg='town')


def S9(t):
    w = town(t)
    tpi, tni, tro, tsh = wt(9, 'pie'), wt(9, 'nine'), wt(9, 'rolls'), wt(9, 'shops')
    put(w, rrect(520, 600, 40, (255, 222, 180), bevel=40, spec=0.4), 1380, GY - 30, s=1.0, shadow=False)
    put(w, rrect(560, 140, 50, (90, 170, 230), bevel=30, spec=0.6), 1380, GY - 640, s=1.0, shadow=False)
    big_word(w, 'Shop', 1380, GY - 710, 0.5, size=90, col=(255, 255, 255), rot=0)
    rolling = t > tro
    gx = 380 + (500 * ease_io(p_(t, tro, le(9) - tro + 0.3)) if rolling else 0)
    rx = gx + 450
    put(w, rock(620, 8), rx, GY - 20, s=1.0, ang=-(gx - 380) * 0.25, shadow=True)
    folk_n(w, t, gx, GY, 1.0, 'grandma', 'grump', ang=-8 if rolling else 0)
    if tpi - 0.2 < t < tro:
        q = ease_out_back(p_(t, tpi - 0.2, 0.35))
        for k, (dx, dy, r) in enumerate(((150, -1480, 50), (230, -1600, 70))):
            put(w, ellipse(r, r, (255, 255, 255), bevel=10, spec=0.3), gx + dx, GY + dy, s=q, shadow=False, anchor='c')
        put(w, ellipse(560, 380, (255, 255, 255), bevel=30, spec=0.3), gx + 520, GY - 1850, s=q, shadow=False, anchor='c')
        put(w, pie(), gx + 520, GY - 1800, s=0.95 * q, shadow=False)
        put(w, rrect(120, 50, 20, (255, 210, 60), bevel=10, spec=0.8), gx + 520, GY - 1720, s=q, shadow=False)
        if t > tni:
            big_word(w, 'Second place?!', gx + 520, GY - 2120, p_(t, tni, 1.2), size=80, col=(255, 140, 140), rot=-5)
    if rolling:
        big_word(w, 'Rumble rumble', 1000, GY - 1750, p_(t, tro, 1.5), size=95, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[8], 600, 2000, 1.05), (tpi, 700, 1750, 1.1), (tro, 810, 2000, 1.0), (BOUNDS[9], 900, 2000, 1.0)])
    return cam(w, *c), {}


def S10(t):
    w = town(t)
    tmi, tla, tbo, tho = wt(10, 'Mister'), wt(10, 'lamp'), wt(10, 'boulder'), wt(10, 'house')
    gx = lerp(-600, 700, ease_out(p_(t, tmi - 0.3, 0.9)))
    if t > tla - 0.3:
        put(w, lamp_post(), 1350, GY, s=1.7, shadow=False)
    if t > tho - 0.2:
        put(w, house((250, 190, 120)), 1300, GY - 30, s=0.9 * ease_out_back(p_(t, tho - 0.2, 0.3)), shadow=False)
    hx, hy = draw_grudge(w, t, gx, GY, 0.95, 'frown', (12, 12), bq=ease_out_back(p_(t, tbo - 0.2, 0.4)) if t > tbo - 0.2 else 0.55)
    if t > tbo:
        big_word(w, 'Thud!', gx, GY - 2300, p_(t, tbo, 0.9), size=150, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.0), (tmi + 0.2, 700, hy + 400, 1.3), (tla, 800, 1700, 1.0), (tbo, 810, 1650, 1.0), (BOUNDS[10], 810, 1700, 1.0)])
    img = cam(w, *c, shake=0.2 if (0 < t - tmi < 0.3 or 0 < t - tbo < 0.3) else 0, t=t)
    return vig(img, 0.3), {}


def S11(t):
    w = town(t)
    tdo, twh, tre = wt(11, 'door'), wt(11, 'whispered'), wt(11, 'remember')
    put(w, house((240, 150, 170)), 1150, GY - 30, s=1.6, shadow=False)
    bx = 1150
    folk_n(w, t, bx, GY, 0.9, 'baker', 'shock' if t > tre else 'happy')
    hx, hy = draw_grudge(w, t, 420, GY, 0.8, 'whisper' if t > twh else 'frown', (12, 70))
    if t > twh:
        whisper_lines(w, hx + 220, hy + 60, ((t - twh) * 0.8) % 1, sd=1)
    if t > tre:
        big_word(w, 'Remember...?', 810, 1350, p_(t, tre, 1.6), size=120, col=(200, 200, 255), rot=-4)
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.0), (twh, hx + 250, hy + 350, 1.25), (tre, 810, 2000, 1.0), (BOUNDS[11], 900, 2050, 1.05)])
    return vig(cam(w, *c), 0.3), {}


ROW = [(230, 'mom', 0), (560, 'dad', 1), (890, 'baker', 2), (1220, 'teacher', 3), (1500, 'cook', 4)]


def S12(t):
    w = town(t)
    tb = [wt(12, 'Bonk'), wt(12, 'bonk', 1), wt(12, 'bonk', 2)]
    tst = wt(12, 'street')
    for k, (x, kind, ci) in enumerate(ROW):
        t0 = tb[k] if k < 3 else tst + 0.15 * (k - 3)
        rw = 220 + 40 * (k % 2)
        sink = 40 * ease_out(p_(t, t0, 0.2))
        hx_, hy_ = folk_n(w, t, x, GY + sink, 0.72, kind, 'shock' if t > t0 else 'happy')
        landed = fall(w, t, t0, x, hy_ + 30, rw, seed=10 + k)
        if landed:
            put(w, rock(rw, 10 + k), x, hy_ + 30, s=1.0, sy=1 - 0.15 * math.exp(-(t - t0) * 8), shadow=False)
        if landed:
            big_word(w, 'Bonk!', x, GY - 1450, p_(t, t0, 0.6), size=90, col=(255, 230, 90), rot=-8 + 5 * k)
    c = camlerp(t, [(BOUNDS[11], 810, 2050, 1.05), (tst, 810, 2100, 1.1), (BOUNDS[12], 810, 2100, 1.12)])
    return cam(w, *c, shake=0.08 if any(0 < t - x < 0.2 for x in tb) else 0, t=t), {}


def S13(t): return wside(t, ls(13), 'flat', bg='town', pop=False)


def S14(t):
    w = town(t)
    tdo, tro, tpi = wt(14, 'dog'), wt(14, 'rock'), wt(14, 'pigeons')
    put(w, lamp_post(), 1300, GY, s=1.5, shadow=False)
    put(w, dog(), 650, GY, s=1.0)
    if fall(w, t, tro, 820, GY - 330, 220, seed=14):
        put(w, rock(220, 14), 820, GY - 330, s=1.0, shadow=False)
        big_word(w, 'Woof?', 650, GY - 650, p_(t, tro + 0.2, 1.0), size=110, col=(255, 255, 255), rot=-6)
    for k in range(3):
        px = 1060 + k * 190
        put(w, pigeon(int(t * 6) % 2 if t < tpi else 0), px, GY, s=0.55)
        if fall(w, t, tpi + 0.15 * k, px + 40, GY - 210, 100, seed=15 + k):
            put(w, rock(100, 15 + k), px + 40, GY - 210, s=1.0, shadow=False)
    c = camlerp(t, [(BOUNDS[13], 750, 2200, 1.25), (tro + 0.4, 750, 2250, 1.25), (tpi - 0.2, 1200, 2300, 1.35), (BOUNDS[14], 1250, 2300, 1.4)])
    return cam(w, *c), {}


def S15(t):
    w = town(t)
    twh, tfr, tba, the = wt(15, 'whispered'), wt(15, 'fries'), wt(15, 'backpack'), wt(15, 'heavy')
    hx, hy = draw_grudge(w, t, 330, GY, 0.85, 'whisper' if t > twh else 'frown', (12, 60))
    rw = grow(t, [(0, 260), (tfr, 420), (tba, 560), (the, 820)])
    bend = ease_out(p_(t, tfr, 1.5))
    face = 'happy' if t < twh else ('annoyed' if t < tba else 'sad')
    draw_eli(w, t, 1150, GY, 0.95, face, (30, 30), flip=True, rockw=rw, bend=bend, ang=3 * math.sin(t * 20) if t > the else 0)
    if t > twh:
        whisper_lines(w, hx + 220, hy + 60, ((t - twh) * 0.8) % 1, sd=1)
    if t > tfr:
        big_word(w, 'My fries...', 1150, GY - 1700, p_(t, tfr, 1.3), size=110, col=(255, 160, 120), rot=-5)
    if t > the:
        big_word(w, 'Heavy!', 1150, GY - 1650, p_(t, the, 1.0), size=130, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[14], 810, 2000, 1.0), (twh, 700, 1900, 1.05), (tfr, 1050, 2100, 1.2), (the, 1050, 2050, 1.1), (BOUNDS[15], 1050, 2050, 1.1)])
    return cam(w, *c, shake=0.08 if t > the else 0, t=t), {}


def S16(t):
    w = town(t)
    twi, tti, tea = wt(16, 'Wisp'), wt(16, 'tickled'), wt(16, 'ear')
    hx, hy = draw_eli(w, t, 900, GY, 1.0, 'giggle' if t > tti + 0.2 else 'sad', (30, 30), rockw=820, bend=1.0)
    q = ease_out(p_(t, twi - 0.3, 0.9))
    wx, wy = lerp(1600, hx + 280, q), lerp(GY - 1800, hy + 80, q)
    draw_wisp(w, t, wx, wy + 250, 0.4, 'cheer' if t > tti else 'happy', ang=(-50 + 25 * math.sin(t * 16)) if t > tti else -20, shadow=False)
    if t > tti:
        big_word(w, 'Tickle tickle!', 900, hy - 520, p_(t, tti, 1.2), size=100, col=(255, 200, 230), rot=-6)
    c = camlerp(t, [(BOUNDS[15], 950, 2100, 1.15), (twi + 0.3, 1000, hy + 100, 1.6), (BOUNDS[16], 1020, hy + 100, 1.7)])
    return cam(w, *c), {}


def S17(t): return wside(t, ls(17), 'cheer', bg='town')


def S18(t):
    w = bg_home().copy()
    tsi, tfo, tha, tfr = wt(18, 'sister'), wt(18, 'forgive'), wt(18, 'have'), wt(18, 'fries')
    folk_n(w, t, 450, GY, 1.1, SIS, 'happy' if t > tfr else ('shock' if t > tfo else 'sad'), hop=60 * abs(math.sin(t * 8)) if t > tfr + 0.2 else 0)
    draw_eli(w, t, 1150, GY, 0.95, 'happy' if t > tfo else 'sad', (30, 70 if t > tha else 30), flip=True, rockw=820 * (1 - 0.3 * ease_out(p_(t, tfo, 0.6))), bend=1 - 0.6 * ease_out(p_(t, tfo, 0.8)))
    if t > tfo:
        hearts(w, 800, GY - 1400, p_(t, tfo, 1.6), n=5, seed=18)
    if t > tha - 0.3:
        fx = lerp(1000, 650, ease_out(p_(t, tha - 0.3, 0.6)))
        fry_box(w, fx, GY - 600, 1.0)
    if t > tfr:
        big_word(w, 'Yay!', 450, GY - 1350, p_(t, tfr + 0.2, 1.0), size=140, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[17], 810, 2000, 1.0), (tfo, 1050, 2050, 1.2), (tha, 810, 2000, 1.0), (BOUNDS[18], 750, 2000, 1.0)])
    return cam(w, *c), ({'confetti': tfr + 0.2} if t > tfr + 0.2 else {})


def S19(t):
    w = bg_home().copy()
    tpo, tfe, tfl, tba = wt(19, 'Poof'), wt(19, 'feather'), wt(19, 'floated'), wt(19, 'balloon')
    folk_n(w, t, 400, GY, 1.0, SIS, 'happy', hop=50 * abs(math.sin(t * 7)))
    hop = float_up(t, tfl, 700, 1.4)
    if t < tpo:
        draw_eli(w, t, 1050, GY, 0.95, 'happy', (30, 30), rockw=570, bend=0.4)
    else:
        draw_eli(w, t, 1050, GY, 0.95, 'giggle' if t > tfl else 'shock', (150, 150) if t > tfl else (40, 40), hop=hop, feather=ease_out_back(p_(t, tpo, 0.4)),
                 bend=0.4 * (1 - p_(t, tpo, 0.3)))
        px, py = pack_xy(1050, GY - hop, 0.95, 570)
        poof(w, px, py - 200, p_(t, tpo, 0.6), size=1.3, seed=19)
        if t > tfe:
            sparkles(w, px, py - 300, p_(t, tfe, 1.0), spread=300, seed=19, n=7)
    if t > tba:
        big_word(w, 'Wheee!', 1050, 900, p_(t, tba, 1.2), size=150, col=(160, 230, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[18], 900, 2050, 1.1), (tpo, 950, 2100, 1.2), (tfl, 900, 1800, 1.0), (BOUNDS[19], 900, 1700, 1.0)])
    return cam(w, *c), ({'confetti': tpo} if t > tpo else {})


def S20(t):
    w = town(t)
    tso, tfl, tgr = wt(20, 'Soon'), wt(20, 'floating'), wt(20, 'Grudgeworth')
    for k, (x, kind, ci) in enumerate(ROW[1:]):
        hop = float_up(t, tso + 0.25 * k, 500 + 120 * (k % 2), 1.5)
        xx = x - 60 + 60 * k
        put(w, big_feather(), xx + 120, GY - 900 - hop, s=0.35, ang=-15 + 5 * math.sin(t * 3 + k), shadow=False)
        folk_n(w, t, xx, GY, 0.62, kind, 'laugh', hop=hop)
    draw_eli(w, t, 1450, GY, 0.7, 'giggle', (150, 150), hop=float_up(t, BOUNDS[19], 900, 0.6), feather=1.0)
    hx, hy = draw_grudge(w, t, 260, GY, 0.85, 'frown', (60, 60))
    if t > tgr:
        big_word(w, 'Hmph.', hx + 80, hy - 400, p_(t, tgr, 0.9), size=130, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[19], 900, 1800, 1.0), (tfl, 950, 1800, 1.0), (tgr, 420, hy + 420, 1.3), (BOUNDS[20], 400, hy + 420, 1.35)])
    return vig(cam(w, *c), 0.3 * p_(t, tgr, 0.4)), ({'confetti': tso} if tso < t < tgr else {})


def S21(t):
    w = town(t)
    tgr, twi, tst, tbo, tcl = wt(21, 'grabbed'), wt(21, 'Wisp'), wt(21, 'stuffed'), wt(21, 'boulder'), wt(21, 'Clonk')
    gx = 450
    on_back = t < tst
    hx, hy = draw_grudge(w, t, gx, GY, 0.85, 'frown', (12, 120 if tgr < t < tst + 0.4 else 40), boulder=on_back)
    if not on_back:
        q = ease_in(p_(t, tst, 0.5))
        by_ = lerp(GY - 900 * 0.85 - 200, GY + 40, q)
        bx = lerp(gx, 1150, ease_out(p_(t, tst, 0.5)))
    wx = 1150 if t < tgr else lerp(1150, gx + 340, ease_out(p_(t, tgr, 0.4)))
    wy = GY if t < tgr else lerp(GY, GY - 1450, ease_out(p_(t, tgr, 0.4)))
    if t < tst + 0.3:
        if t > tst:
            wx = lerp(gx + 340, 1150, ease_out(p_(t, tst, 0.3))); wy = lerp(GY - 1450, GY, ease_in(p_(t, tst, 0.3)))
        draw_wisp(w, t, wx, wy, 0.4, 'shock' if t > tgr else 'happy', shadow=t < tgr, ang=(30 * math.sin(t * 14)) if t > tgr else 0)
    if not on_back:
        put(w, rock(900, 11, ROCK_D), bx, by_, s=0.9, shadow=False)
        if t > tst + 0.5:
            poof(w, 1150, GY - 50, p_(t, tst + 0.5, 0.6), size=1.4, col=(220, 210, 200), seed=21)
    if t > tcl:
        big_word(w, 'Clonk!', 1150, GY - 1100, p_(t, tcl, 1.0), size=170, col=(255, 230, 90), rot=-8)
    c = camlerp(t, [(BOUNDS[20], 810, 2000, 1.0), (tgr, 800, 1900, 1.0), (tst, 900, 2000, 1.0), (tcl, 1050, 2150, 1.15), (BOUNDS[21], 1050, 2150, 1.2)])
    return cam(w, *c, shake=0.25 if 0 < t - tst - 0.5 < 0.35 else 0, t=t), {}


def S22(t):
    w = town(t)
    tfr, tst, the = wt(22, 'friend'), wt(22, 'stuck'), wt(22, 'heaviest')
    put(w, rock(900, 11, ROCK_D), 1100, GY + 40, s=0.9, shadow=True)
    put(w, with_alpha(leaf(150, 190, F_PINK), 1.0), 1100 + 330, GY - 10, s=0.8, ang=-70 + 6 * math.sin(t * 5), shadow=False)
    draw_eli(w, t, 500, GY, 0.95, 'sad', (30, 30), feather=1.0)
    if t > the:
        big_word(w, 'Wisp?', 1100, GY - 1000, p_(t, the, 1.2), size=120, col=(255, 255, 255), rot=-5)
    img = cam(w, 830, GY - 650, 1.15 + 0.35 * ease_io(p_(t, ls(22), le(22) - ls(22))))
    img = gloom(img, 0.35 * p_(t, tst, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tfr, 0.5)), fx


def CARD(t): return gcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'mad'), 'rumble', 0.25); a(wt(1, 'backpack'), 'whoosh', 0.3, -0.4); a(wt(1, 'backpack'), 'boom', 0.45)
    a(wt(2, 'bigger'), 'rumble', 0.3); a(wt(2, 'every'), 'rumble', 0.25, 0.3); a(wt(2, 'forgive'), 'trombone', 0.3)
    a(wt(3, 'Eli'), 'pop', 0.3); a(wt(3, 'Wisp'), 'whoosh', 0.3, -0.8); a(wt(3, 'tiniest'), 'sparkle', 0.4); a(wt(3, 'lightest'), 'sparkle', 0.3)
    for i in (4, 8, 17):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(ls(13), 'trombone', 0.3, 0.2)
    a(wt(5, 'ate') + 0.3, 'munch', 0.5); a(wt(5, 'bonk'), 'whoosh', 0.3, -0.4); a(wt(5, 'bonk'), 'boom', 0.45); a(wt(5, 'potato'), 'pop', 0.35)
    a(wt(6, 'week'), 'tick', 0.3); a(wt(6, 'week'), 'tick', 0.3, 0.5); a(wt(6, 'grandpa'), 'trombone', 0.3)
    a(wt(7, 'gnome'), 'pop', 0.4); a(wt(7, 'rock'), 'whoosh', 0.35, -0.4); a(wt(7, 'rock'), 'boom', 0.55); a(wt(7, 'fridge'), 'pop', 0.4)
    a(wt(9, 'pie'), 'pop', 0.35); a(wt(9, 'nine'), 'tick', 0.3); a(wt(9, 'rolls'), 'rolling', 0.4)
    a(wt(10, 'Mister'), 'boom', 0.45); a(wt(10, 'Mister'), 'stinger', 0.3); a(wt(10, 'boulder'), 'boom', 0.5); a(wt(10, 'boulder'), 'rumble', 0.35)
    a(wt(11, 'whispered'), 'wind', 0.3); a(wt(11, 'remember'), 'stinger', 0.3)
    for k in range(3):
        a(wt(12, 'bonk', k), 'boom', 0.4)
    a(wt(12, 'street'), 'boom', 0.35, 0.0); a(wt(12, 'street'), 'boom', 0.35, 0.15)
    a(wt(14, 'rock'), 'boom', 0.35); a(wt(14, 'pigeons'), 'pop', 0.35); a(wt(14, 'pigeons'), 'pop', 0.35, 0.15); a(wt(14, 'pigeons'), 'pop', 0.35, 0.3)
    a(wt(15, 'whispered'), 'wind', 0.3); a(wt(15, 'fries'), 'rumble', 0.3); a(wt(15, 'heavy'), 'boom', 0.45)
    a(wt(16, 'Wisp'), 'whoosh', 0.3); a(wt(16, 'tickled'), 'tickle', 0.4)
    a(wt(18, 'forgive'), 'sparkle', 0.4); a(wt(18, 'fries'), 'cheer', 0.4, 0.2)
    a(wt(19, 'Poof'), 'poof', 0.5); a(wt(19, 'Poof'), 'sparkle', 0.4, 0.1); a(wt(19, 'floated'), 'whoosh', 0.35); a(wt(19, 'balloon'), 'cheer', 0.35)
    a(wt(20, 'floating'), 'cheer', 0.4); a(wt(20, 'Grudgeworth'), 'stinger', 0.35)
    a(wt(21, 'grabbed'), 'whoosh', 0.4); a(wt(21, 'stuffed') + 0.5, 'boom', 0.55); a(wt(21, 'Clonk'), 'boom', 0.35)
    a(wt(22, 'stuck'), 'stinger', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
