"""Part one: when you tell a secret, it turns into a butterfly."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from wlib import *


def kitchen(t):
    w = bg_home().copy()
    put(w, table_spr(1500), 810, GY + 60, s=1.0)
    return w


def S1(t):
    w = snowy(t)
    tse, tbu = wt(1, 'secret'), wt(1, 'butterfly')
    put(w, snow_tree(1), 1300, GY, s=2.0)
    hx, hy = draw_ava(w, t, 640, GY, 0.9, 'happy', (8, 120) if tse - 0.2 < t < tbu else (8, 8))
    # Ava whispers into her hand... and a butterfly flutters out
    if t > tse:
        whisper_lines(w, hx + 220, hy + 80, p_(t, tse, 0.8))
    if t > tbu - 0.15:
        x, y = fly_path(t, tbu - 0.15, hx + 200, hy + 80, 1150, 1500, dur=1.6, arc=250, seed=1)
        g = ease_out_back(p_(t, tbu - 0.15, 0.35))
        bfly(w, t, x, y, 0.4 + 0.8 * g, ci=0, seed=1)
        sparkles(w, hx + 200, hy + 60, p_(t, tbu - 0.15, 0.7), spread=140, seed=2, n=5, size=0.7)
    c = camlerp(t, [(0, 760, 2050, 1.1), (tse, 700, 1950, 1.35), (tbu, 820, 1800, 1.15), (BOUNDS[1], 900, 1700, 1.05)])
    return cam(w, *c), {}


def S2(t):
    w = snowy(t)
    tla, twh, tea = wt(2, 'lands'), wt(2, 'whispers'), wt(2, 'ear')
    hx, hy = folk_n(w, t, 600, GY, 0.95, 'mayorb', 'shock' if t > twh + 0.3 else 'happy')
    ex, ey = hx + 190, hy + 300
    if t < tla:
        x, y = fly_path(t, BOUNDS[1], 1400, 1300, ex + 20, ey - 60, dur=max(0.4, tla - BOUNDS[1]), arc=180, seed=3)
    else:
        x, y = ex + 20 + 10 * math.sin(t * 6), ey - 60 + 6 * math.sin(t * 9)
    bfly(w, t, x, y, 0.8, ci=1, seed=3, speed=14 if t > twh else 9)
    if t > twh:
        whisper_lines(w, ex - 10, ey - 40, p_(t, twh, 0.9), sd=1)
        whisper_lines(w, ex - 10, ey - 40, p_(t, twh + 0.6, 0.9), sd=1)
    if t > tea:
        big_word(w, 'psst...', ex + 250, ey - 300, p_(t, tea, 0.6), size=110, col=(255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[1], 900, 1900, 1.0), (tla, ex, ey + 250, 1.5), (twh, ex, ey + 200, 1.9), (BOUNDS[2], ex + 50, ey + 200, 2.0)])
    return cam(w, *c), {}


def S3(t):
    w = bg_home().copy()
    ta, tn, tti = wt(3, 'Ava'), wt(3, 'Nib'), wt(3, 'tiniest')
    wave = (150 + 22 * math.sin(t * 10)) if ta - 0.3 <= t < tn - 0.2 else 8
    draw_ava(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 480, 90, (250, 240, 245), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tn - 0.35:
        hop = drop_in(t, tn, 0.35, 1500)
        draw_nib(w, t, 1150, GY - 460, 0.55, 'cheer' if t > tn + 0.2 else 'shock', hop=hop, shadow=False)
        poof(w, 1150, GY - 500, p_(t, tn, 0.5), size=0.5, seed=4)
        if t > tti:
            sparkles(w, 1150, GY - 700, p_(t, tti, 0.8), spread=200, seed=5, n=6, size=0.7)
    c = camlerp(t, [(BOUNDS[2], 660, 1980, 1.15), (tn - 0.3, 700, 1980, 1.2), (tn + 0.2, 900, 2100, 1.3), (tti, 1140, 2300, 1.9), (BOUNDS[3], 1150, 2300, 1.95)])
    return cam(w, *c), {}


def S4(t): return nside(t, ls(4), 'cheer')


def S5(t):
    w = kitchen(t)
    tbr, twh, tco, tfl, tbu = wt(5, 'breakfast'), wt(5, 'whispered'), wt(5, 'cookie'), wt(5, 'flew'), wt(5, 'butterfly')
    put(w, cookie_jar(), 1250, GY - 450, s=0.9, shadow=False)
    hx, hy = folk_n(w, t, 700, GY, 0.95, 'dad', 'shock' if t > tfl else 'happy')
    put(w, crumbs(), hx + 10, hy + 380, s=1.0, shadow=False)
    if twh < t < tfl:
        whisper_lines(w, hx + 180, hy + 330, p_(t, twh, 0.8))
    if t > tfl - 0.1:
        x, y = fly_path(t, tfl - 0.1, hx + 40, hy + 380, hx + 450, hy - 100, dur=1.5, arc=200, seed=5)
        bfly(w, t, x, y, 0.3 + 0.5 * ease_out_back(p_(t, tfl - 0.1, 0.35)), ci=2, seed=5)
        poof(w, hx + 40, hy + 380, p_(t, tfl - 0.1, 0.5), size=0.3, seed=6)
    c = camlerp(t, [(BOUNDS[4], 900, 2150, 1.0), (twh, hx + 50, hy + 560, 1.5), (tco, hx + 50, hy + 600, 1.9), (tfl, hx + 150, hy + 450, 1.5), (BOUNDS[5], hx + 250, hy + 350, 1.3)])
    return cam(w, *c), {}


def S6(t):
    w = kitchen(t)
    tla, tno, tlo = wt(6, 'landed'), wt(6, 'nose'), wt(6, 'look')
    mx, my = folk_n(w, t, 1080, GY, 0.95, 'mom', 'happy')
    dface = 'shock' if t > tlo else 'happy'
    dx, dy = folk_n(w, t, 520, GY, 0.95, 'dad', dface, flip=True)
    nx, ny = mx, my + 360
    if t < tla:
        x, y = fly_path(t, BOUNDS[5], 300, 1600, nx, ny - 50, dur=max(0.4, tla - BOUNDS[5]), arc=150, seed=7)
    else:
        x, y = nx + 6 * math.sin(t * 7), ny - 50
    bfly(w, t, x, y, 0.55, ci=2, seed=5, speed=14 if t > tla + 0.3 else 9)
    if tla + 0.3 < t < tlo:
        whisper_lines(w, nx - 120, ny - 30, p_(t, tla + 0.3, 0.8), sd=-1)
    # the look: Mom's eyes narrow (stern brows), Dad sweats
    if t > tlo:
        q = ease_out(p_(t, tlo, 0.3))
        d = ImageDraw.Draw(w)
        for sd in (-1, 1):
            d.line([(mx + sd * 50 - 45, my + 260 - 10 * sd), (mx + sd * 50 + 45, my + 260 + 10 * sd)], fill=(60, 40, 40, int(255 * q)), width=16)
        put(w, ellipse(34, 52, (120, 200, 255), bevel=10, spec=1.0), dx - 120, dy + 220 + 40 * p_(t, tlo, 1.2), s=1.0, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[5], 810, 2100, 1.0), (tla, nx, ny + 250, 1.6), (tno, nx, ny + 220, 2.0), (tlo, 800, 2000, 1.15), (BOUNDS[6], 800, 2000, 1.15)])
    return cam(w, *c, shake=0.08 if 0 < t - tlo < 0.25 else 0, t=t), {}


def S7(t):
    w = kitchen(t)
    tse, tol, tgl = wt(7, 'secret'), wt(7, 'old'), wt(7, 'glasses')
    hx, hy = folk_n(w, t, 650, GY, 0.95, 'grandma', 'happy')
    if t > tse:
        x, y = fly_path(t, tse, hx + 100, hy + 380, 1100, hy + 150, dur=2.2, arc=120, seed=8)
        bfly(w, t, x, y, 0.9, ci=3, seed=8, glasses=True, speed=4)
        if t > tol:
            # old and slow: a tiny cane-like wobble and a puff of dust
            poof(w, x, y + 100, p_(t, tol, 0.8), size=0.3, col=(230, 220, 200), seed=9)
        if t > tgl:
            sparkles(w, x, y - 60, p_(t, tgl, 0.7), spread=80, seed=10, n=4, size=0.6)
    else:
        x, y = 1100, hy + 150
    c = camlerp(t, [(BOUNDS[6], 810, 2100, 1.0), (tse, hx + 200, 2000, 1.2), (tol, x, y + 200, 1.5), (tgl, 1060, hy + 380, 2.3), (BOUNDS[7], 1080, hy + 380, 2.4)])
    return cam(w, *c), {}


def S8(t):
    w = kitchen(t)
    tto, tse, tki, tzo = wt(8, 'told'), wt(8, 'secrets'), wt(8, 'kitchen'), wt(8, 'zoo')
    hx, hy = folk_n(w, t, 810, GY - 300, 0.7, 1, 'happy', hop=40 * abs(math.sin(t * 5)) if t > tto else 0)
    n = 0
    if t > tto:
        n = min(16, int((t - tto) * 6) + 1)
    for k in range(n):
        tk = tto + k / 6
        rnd = random.Random(k)
        tx, ty = rnd.uniform(150, 1470), rnd.uniform(900, 2500)
        x, y = fly_path(t, tk, hx + 30, hy + 300, tx, ty, dur=1.2, arc=150, seed=k)
        bfly(w, t, x, y, 0.55, ci=k, seed=k)
    if t > tzo:
        big_word(w, 'ZOO!', 810, 900, p_(t, tzo, 0.6), size=200, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[7], 810, 2300, 1.4), (tse, 810, 2200, 1.2), (tki, 810, 1800, 1.0), (BOUNDS[8], 810, 1750, 1.0)])
    return cam(w, *c), ({'confetti': tzo} if t > tzo else {})


def S9(t): return nside(t, ls(9), 'cheer')


def S10(t):
    w = snowy(t)
    tsh, tst = wt(10, 'shadow'), wt(10, 'street')
    swarm(w, t, n=8, seed=3, ylo=900, yhi=2000, s=0.5)
    draw_ava(w, t, 560, GY, 0.8, 'shock' if t > tsh else 'happy', (40, 40) if t > tsh else (8, 8))
    draw_nib(w, t, 1000, GY, 0.45, 'shock' if t > tsh else 'happy')
    img = cam(w, *camlerp(t, [(BOUNDS[9], 810, 1900, 1.0), (tsh, 760, 2050, 1.2), (BOUNDS[10], 760, 2100, 1.3)]))
    if t > tsh:
        q = ease_io(p_(t, tsh, 0.8))
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(sh)
        x = int(OW * (1.3 - 0.9 * q))
        d.ellipse([x - 900, -400, x + 500, OH + 300], fill=(20, 10, 40, 150))
        img = Image.alpha_composite(img, sh)
    return vig(img, 0.3 * p_(t, tsh, 0.6)), {}


def S11(t):
    w = snowy(t)
    tma, tha, tne, tgo = wt(11, 'Madame'), wt(11, 'hat'), wt(11, 'net'), wt(11, 'goal')
    hop = drop_in(t, tma, 0.35, 1800)
    hx, hy, hoop = draw_netty(w, t, 700, GY, 0.95, 'frown', hop=hop)
    if t > tma:
        poof(w, 700, GY - 40, p_(t, tma, 0.6), size=1.0, seed=11)
    if t > tha:
        sparkles(w, hx, hy - 320, p_(t, tha, 0.8), spread=260, seed=12, n=6, size=0.9)
    if t > tgo:
        big_word(w, 'GOAL!', hoop[0], hoop[1] - 300, p_(t, tgo, 0.6), size=150, col=(255, 230, 90), rot=8)
    c = camlerp(t, [(BOUNDS[10], 810, 1900, 1.0), (tma + 0.3, 810, 1900, 1.0), (tha, 700, hy - 20, 1.6), (tne, 860, hy - 250, 1.2), (tgo, 860, hy - 250, 1.0), (BOUNDS[11], 860, hy - 250, 1.0)])
    img = cam(w, *c, shake=0.25 if 0 < t - tma - 0.3 < 0.3 else 0, t=t)
    return vig(img, 0.3), {}


def S12(t):
    w = snowy(t)
    tsw, tca, tlo, tja = wt(12, 'Swoosh'), wt(12, 'caught'), wt(12, 'locked'), wt(12, 'jars')
    # the net sweeps across in an arc
    u = ease_io(p_(t, tsw, 1.4))
    ang = lerp(40, -110, u) if t > tsw else 40
    hx, hy, hoop = draw_netty(w, t, 500, GY, 0.8, 'frown', net='swing', net_ang=ang)
    rnd = random.Random(12)
    for k in range(10):
        bx, by = rnd.uniform(700, 1500), rnd.uniform(900, 1800)
        # a butterfly is caught when the hoop passes by it
        caught_t = tsw + 0.1 + 1.2 * (k / 10)
        if t < caught_t:
            bfly(w, t, bx + 40 * math.sin(t + k), by + 30 * math.sin(t * 1.3 + k), 0.5, ci=k, seed=k)
    if t > tlo:
        for k in range(5):
            tk = tlo + 0.18 * k
            if t > tk:
                jar(w, 820 + k * 150, GY, s=0.6 * ease_out_back(p_(t, tk, 0.3)) + 0.01, ci=k)
    c = camlerp(t, [(BOUNDS[11], 900, 1800, 1.0), (tca + 0.6, 900, 1800, 1.0), (tlo, 1100, 2400, 1.3), (tja, 1120, 2450, 1.5), (BOUNDS[12], 1120, 2450, 1.5)])
    return cam(w, *c, shake=0.15 if 0 < t - tsw < 0.3 else 0, t=t), {}


def S13(t): return nside(t, ls(13), 'flat', bg='snow', pop=False)


def S14(t):
    w = kitchen(t)
    tsh, thu, tea, twi = wt(14, 'shut'), wt(14, 'hummed'), wt(14, 'ears'), wt(14, 'wiggled')
    spr = adult('dad', False, 'happy')
    ground_shadow(w, 810, GY, 400, 60)
    hum = p_(t, thu, 0.3)
    b = 1 + 0.03 * math.sin(t * 25) * hum
    put(w, spr, 810, GY, s=1.0, sx=b, sy=2 - b, shadow=False)
    top = top_of(spr)
    hy = GY - top
    FACES.append((810, hy + 0.2 * top))
    # a zipped-shut mouth
    my = hy + 0.21 * top + 130
    if t > tsh:
        put(w, rrect(130, 26, 12, (110, 60, 60), bevel=6), 810, my, s=1.0, shadow=False, anchor='c')
        d = ImageDraw.Draw(w)
        for k in range(-2, 3):
            d.line([(810 + k * 24, my - 18), (810 + k * 24, my + 18)], fill=(90, 50, 50, 255), width=5)
    if t > thu:
        for k in range(3):
            q = p_(t, thu + 0.4 * k, 1.2)
            if 0 < q < 1:
                big_word(w, 'hmm', 810 + (k - 1) * 260, my - 200 - 300 * q, 1 - abs(2 * q - 1) * 0.5, size=70, col=(255, 255, 255), rot=(k - 1) * 10)
    if t > tea:
        wg = 16 * math.sin(t * 30) * p_(t, tea, 0.2)
        for sd in (-1, 1):
            put(w, ellipse(70, 92, (236, 178, 138), bevel=20), 810 + sd * 205, hy + 0.21 * top + 20, s=1.0, ang=wg * sd, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[13], 810, 2100, 1.0), (tsh, 810, my + 150, 1.9), (thu, 810, my + 100, 1.6), (tea, 810, my + 50, 1.9), (BOUNDS[14], 810, my + 50, 1.95)])
    return cam(w, *c, shake=0.05 if t > thu else 0, t=t), {}


def S15(t):
    w = kitchen(t)
    tco, tbu, tea = wt(15, 'covered'), wt(15, 'butterfly'), wt(15, 'ear')
    spr = adult('grandma', False, 'shock' if t > tbu else 'happy')
    ground_shadow(w, 810, GY, 400, 60)
    put(w, spr, 810, GY, s=1.0, shadow=False)
    top = top_of(spr)
    hy = GY - top
    FACES.append((810, hy + 0.2 * top))
    my = hy + 0.21 * top + 130
    if t > tco:
        q = ease_out(p_(t, tco, 0.3))
        for sd in (-1, 1):
            put(w, ellipse(110, 90, (245, 205, 180), bevel=26, spec=0.5), 810 + sd * 50, lerp(my + 300, my, q), s=1.0, shadow=False, anchor='c')
    ex, ey = 810 + 210, hy + 0.21 * top + 10
    if t > tbu - 0.1:
        x, y = fly_path(t, tbu - 0.1, ex, ey, ex + 350, ey - 400, dur=1.6, arc=120, seed=15)
        bfly(w, t, x, y, 0.2 + 0.4 * ease_out_back(p_(t, tbu - 0.1, 0.4)), ci=4, seed=15)
        poof(w, ex, ey, p_(t, tbu - 0.1, 0.5), size=0.25, seed=16)
    c = camlerp(t, [(BOUNDS[14], 810, 2100, 1.0), (tco, 810, my + 150, 1.8), (tbu, 900, my + 80, 1.6), (tea, 950, my, 1.5), (BOUNDS[15], 1000, my - 50, 1.4)])
    return cam(w, *c), {}


def jar_row(w, t, full=True, opened=None):
    for k in range(7):
        x = 250 + k * 190
        o = opened is not None and t > opened + 0.25 * k
        jar(w, x, GY - 20, s=0.75, full=full and not o, ci=k, lid=not o)


def S16(t):
    w = snowy(t)
    tti, tsl, tne = wt(16, 'tiny'), wt(16, 'slipped'), wt(16, 'net')
    # Netty holds her net low, rim on the snow... Nib tiptoes right under it
    u = ease_io(p_(t, tsl, 1.8))
    nx = lerp(150, 1500, u) if t > tsl else 150
    draw_nib(w, t, nx, GY, 0.3, 'happy', hop=30 * abs(math.sin(t * 9)) if tsl < t < tsl + 1.8 else 0)
    hx, hy, hoop = draw_netty(w, t, 520, GY, 0.85, 'frown', net='down', net_ang=-165)
    if t > tti:
        sparkles(w, nx, GY - 160, p_(t, tti, 0.6), spread=80, seed=17, n=4, size=0.5)
    c = camlerp(t, [(BOUNDS[15], 810, 2000, 1.0), (tti, 400, 2450, 1.6), (tsl, 650, 2150, 1.1), (tne, 810, 2050, 1.0), (BOUNDS[16], 900, 2050, 1.0)])
    return cam(w, *c), {}


def S17(t):
    w = snowy(t)
    top_, tth, tbu, tsk = wt(17, 'opened'), wt(17, 'thousand'), wt(17, 'burst'), wt(17, 'sky')
    jar_row(w, t, opened=top_)
    nx = 250 + min(6, max(0, int((t - top_) / 0.25))) * 190 if t > top_ else 250
    draw_nib(w, t, nx, GY - 330, 0.28, 'cheer', hop=40 * abs(math.sin(t * 8)), shadow=False)
    if t > top_:
        n = min(40, int((t - top_) * 14))
        for k in range(n):
            rnd = random.Random(k + 100)
            x0 = 250 + (k % 7) * 190
            tx, ty = rnd.uniform(0, 1620), rnd.uniform(300, 2100)
            x, y = fly_path(t, top_ + k / 14, x0, GY - 200, tx, ty, dur=1.4, arc=200, seed=k)
            bfly(w, t, x, y, 0.45 + 0.2 * (k % 3) * 0.5, ci=k, seed=k)
    if t > tbu:
        sparkles(w, 810, 1400, p_(t, tbu, 1.0), spread=700, seed=18, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[16], 400, 2450, 1.6), (top_, 400, 2450, 1.6), (tth, 810, 2100, 1.1), (tbu, 810, 1700, 1.0), (BOUNDS[17], 810, 1500, 1.0)])
    return cam(w, *c), ({'confetti': tbu} if t > tbu else {})


def S18(t): return nside(t, ls(18), 'cheer', bg='snow')


def S19(t):
    w = snowy(t)
    tch, tra = wt(19, 'cheered'), wt(19, 'rainbow')
    swarm(w, t, n=26, seed=19, ylo=300, yhi=1700, s=0.55)
    if t > tra:
        q = ease_out(p_(t, tra, 0.8))
        d = ImageDraw.Draw(w)
        cols = [(255, 90, 90), (255, 170, 60), (255, 230, 80), (120, 220, 120), (90, 170, 255), (160, 110, 240)]
        for k, col in enumerate(cols):
            r = 1100 - k * 60
            d.arc([810 - r, 1700 - r, 810 + r, 1700 + r], 180, 180 + 180 * q, fill=col + (200,), width=60)
    ppl = [('mom', 250), ('dad', 520), ('grandma', 1100), ('baker', 1380)]
    for k, (kd, x) in enumerate(ppl):
        folk_n(w, t, x, GY, 0.55, kd, 'happy', hop=70 * abs(math.sin(t * 6 + k)) if t > tch else 0)
    draw_ava(w, t, 810, GY, 0.6, 'happy', (150, 150) if t > tch else (8, 8), hop=70 * abs(math.sin(t * 6 + 2)) if t > tch else 0)
    c = camlerp(t, [(BOUNDS[18], 810, 2200, 1.0), (tch, 810, 2000, 1.0), (tra, 810, 1600, 1.0), (BOUNDS[19], 810, 1550, 1.0)])
    return cam(w, *c), ({'confetti': tch} if t > tch else {})


def S20(t):
    w = snowy(t)
    tpa, twh, tsa = wt(20, 'pale'), wt(20, 'Who'), wt(20, 'said')
    swarm(w, t, n=10, seed=20, ylo=300, yhi=1300, s=0.5)
    hx, hy, hoop = draw_netty(w, t, 810, GY, 0.95, 'pale' if t < twh else 'talk', (12, 60))
    if t > tpa:
        q = ease_io(p_(t, tpa, 0.6))
        # pale: a whitish wash over her face
        put(w, ellipse(360, 400, (255, 255, 255), bevel=10, spec=0.0), hx, hy, s=0.95, shadow=False, anchor='c', alpha=0.35 * q * (1 if t < twh else 0.5))
    if t > twh:
        big_word(w, '?!', hx + 330, hy - 300, p_(t, twh, 0.6), size=180, col=(255, 120, 120), rot=10)
    c = camlerp(t, [(BOUNDS[19], 810, 1900, 1.0), (tpa, 810, hy + 250, 1.6), (twh, 810, hy + 220, 1.8), (BOUNDS[20], 810, hy + 220, 1.85)])
    return vig(cam(w, *c, shake=0.2 if 0 < t - twh < 0.3 else 0, t=t), 0.3), {}


def S21(t):
    w = snowy(t)
    tsw, tca, tni = wt(21, 'swung'), wt(21, 'caught'), wt(21, 'Nib')
    u = ease_in(p_(t, tsw, 0.6))
    ang = lerp(30, -100, u) if t > tsw else 30
    hx, hy, hoop = draw_netty(w, t, 560, GY, 0.8, 'frown', net='swing', net_ang=ang)
    nx = 1250
    if t < tca:
        draw_nib(w, t, nx, GY, 0.45, 'shock' if t > tsw else 'happy')
    else:
        draw_nib(w, t, nx, GY, 0.45, 'shock', hop=20 * abs(math.sin(t * 12)), shadow=True)
        net_over(w, nx, GY - 160, 0.45)
        poof(w, nx, GY - 160, p_(t, tca, 0.5), size=0.6, seed=21)
    c = camlerp(t, [(BOUNDS[20], 810, 1950, 1.0), (tsw, 810, 1950, 1.0), (tca, 1150, 2400, 1.5), (tni, 1250, 2500, 1.9), (BOUNDS[21], 1250, 2500, 2.0)])
    return cam(w, *c, shake=0.25 if 0 < t - tca < 0.3 else 0, t=t), {}


def S22(t):
    w = snowy(t)
    tin, tbi, tse = wt(22, 'inside'), wt(22, 'biggest'), wt(22, 'secret')
    draw_nib(w, t, 810, GY, 0.9, 'flat', sy=0.97 + 0.02 * math.sin(t * 2))
    net_over(w, 810, GY - 300, 0.9)
    if t > tbi:
        # a faint glow of the secret inside the envelope
        g = 0.5 + 0.5 * math.sin(t * 6)
        put(w, ellipse(300, 70, (255, 240, 150), bevel=10, spec=0.0), 810, GY - 30, s=1.0, shadow=False, anchor='c', alpha=0.3 * g * p_(t, tbi, 0.4))
    img = cam(w, 810, 2450, 1.6 + 0.25 * p_(t, tin, 2.2))
    img = gloom(img, 0.3 * p_(t, tse, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tbi, 0.5)), fx


def CARD(t): return wcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def flutter(tt, g=0.35): a(tt, 'sparkle', g); a(tt + 0.1, 'whoosh', g * 0.5)
    flutter(wt(1, 'butterfly')); a(wt(1, 'secret'), 'tickle', 0.25)
    a(wt(2, 'lands'), 'pop', 0.3); a(wt(2, 'whispers'), 'tickle', 0.3); a(wt(2, 'ear'), 'sparkle', 0.25)
    a(wt(3, 'Ava'), 'pop', 0.3); a(wt(3, 'Nib'), 'whoosh', 0.35, -0.3); a(wt(3, 'Nib'), 'pop', 0.5); a(wt(3, 'tiniest'), 'sparkle', 0.4)
    for i in (4, 9, 18):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(ls(13), 'trombone', 0.3, 0.2)
    a(wt(5, 'whispered'), 'tickle', 0.3); a(wt(5, 'cookie'), 'munch', 0.4); a(wt(5, 'flew'), 'pop', 0.4); flutter(wt(5, 'butterfly'))
    a(wt(6, 'landed'), 'pop', 0.3); a(wt(6, 'look'), 'stinger', 0.35)
    flutter(wt(7, 'secret'), 0.25); a(wt(7, 'glasses'), 'tick', 0.4)
    for k in range(6): a(wt(8, 'told') + 0.25 * k, 'pop', 0.25)
    a(wt(8, 'zoo'), 'cheer', 0.35)
    a(wt(10, 'shadow'), 'rumble', 0.45)
    a(wt(11, 'Madame'), 'boom', 0.45); a(wt(11, 'Madame'), 'stinger', 0.3); a(wt(11, 'hat'), 'sparkle', 0.35); a(wt(11, 'goal'), 'flash', 0.3)
    a(wt(12, 'Swoosh'), 'whoosh', 0.6); a(wt(12, 'caught'), 'whoosh', 0.35)
    for k in range(5): a(wt(12, 'locked') + 0.18 * k, 'tick', 0.4)
    a(wt(14, 'shut'), 'tick', 0.3); a(wt(14, 'hummed'), 'tickle', 0.35); a(wt(14, 'wiggled'), 'trombone', 0.3)
    a(wt(15, 'covered'), 'tick', 0.3); a(wt(15, 'butterfly'), 'pop', 0.4); flutter(wt(15, 'butterfly') + 0.1, 0.25)
    a(wt(16, 'slipped'), 'rolling', 0.3)
    for k in range(7): a(wt(17, 'opened') + 0.25 * k, 'pop', 0.4)
    a(wt(17, 'burst'), 'whoosh', 0.5); a(wt(17, 'burst'), 'sparkle', 0.5); a(wt(17, 'sky'), 'cheer', 0.3)
    a(wt(19, 'cheered'), 'cheer', 0.45); a(wt(19, 'rainbow'), 'sparkle', 0.4)
    a(wt(20, 'pale'), 'rumble', 0.35); a(wt(20, 'Who'), 'stinger', 0.3)
    a(wt(21, 'swung'), 'whoosh', 0.55); a(wt(21, 'caught'), 'boom', 0.4); a(wt(21, 'Nib'), 'stinger', 0.4)
    a(wt(22, 'secret'), 'trombone', 0.2)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
