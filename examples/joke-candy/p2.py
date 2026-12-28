"""Part two: Mister Sour's secret, and his very first joke."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from tlib import *
from base_cast import baby


def talk_face(t, t0, t1, base='happy', talk='talk'):
    return talk if t0 <= t < t1 and int(t * 7) % 2 == 0 else base


def room(t, photo=True):
    w = sour_room()
    if photo:
        put(w, photo_frame(), 1250, 1500, s=0.75, shadow=False)
    return w


def sepia(img, q=1.0):
    g = img.convert('L').convert('RGBA')
    g = Image.blend(g, Image.new('RGBA', img.size, (200, 160, 110, 255)), 0.25)
    return Image.blend(img.convert('RGBA'), g, q)


def S1(t):
    w = snowy(t)
    tso, tsu, tsw, tva = wt(1, 'Sour'), wt(1, 'sucked'), wt(1, 'Swirl'), wt(1, 'vacuum')
    draw_vac(w, t, 250, GY - 60, 0.5, noz=None, flip=True)
    nzx, nzy = 950, GY - 450
    hose(w, 250 + 470 * 0.5, GY - 60 - 520 * 0.5, nzx, nzy - 75, 0.5, sag=150)
    put(w, nozzle(), nzx, nzy + 30, s=0.5, shadow=False)
    draw_sour(w, t, 520, GY, 0.75, 'sour', (12, 60))
    u = ease_in(p_(t, tsu, 0.6))
    if u < 1:
        draw_swirl(w, t, lerp(1300, nzx + 40, u), lerp(GY, nzy + 100, u), 0.55 * (1 - 0.7 * u), 'shock' if t > tsu else 'happy', ang=400 * u, shadow=u < 0.1)
    if t > tsu:
        suck_lines(w, nzx, nzy - 60, p_(t, tsu, 2.0), sd=1, n=8, reach=600, seed=1)
    if t > tva:
        big_word(w, 'Slurp!', 1000, 1600, p_(t, tva, 1.0), size=160, col=(255, 120, 150), rot=-6)
    c = camlerp(t, [(0, 810, 1950, 1.0), (tsu, 1000, 2150, 1.15), (BOUNDS[1], 1000, 2150, 1.2)])
    img = cam(w, *c)
    return Image.blend(img, Image.new('RGBA', img.size, (250, 230, 90, 255)), 0.1), {}


def S2(t):
    """Inside the vacuum: Swirl squished behind the glass."""
    w = snowy(t)
    put(w, vac_tank(True, 'swirl'), 810, GY, s=1.0, shadow=True)
    img = cam(w, 960, GY - 470, 3.0 + 0.2 * p_(t, ls(2), 1.5))
    return desat(img, 0.3), {}


def S3(t):
    w = snowy(t)
    tfo, tle, tpe, tho, tsh, tle2 = wt(3, 'followed'), wt(3, 'lemon'), wt(3, 'peels'), wt(3, 'house'), wt(3, 'shaped'), wt(3, 'lemon', 1)
    if t > tho - 0.2:
        q = ease_out_back(p_(t, tho - 0.2, 0.5))
        put(w, lemon_house(), 1250, GY + 20, s=0.75 * q, shadow=True)
    for k in range(6):
        if t > tpe - 0.2 + k * 0.08:
            put(w, peel(), 200 + k * 160, GY - 10 + (k % 2) * 30, s=0.9, ang=k * 50, shadow=False)
    x = lerp(150, 700, ease_io(p_(t, tfo, tho - tfo)))
    draw_toby(w, t, x, GY, 0.7, 'determined' if t < tho else 'shock', (8, 8), hop=25 * abs(math.sin(t * 9)) if tfo < t < tho else 0)
    c = camlerp(t, [(BOUNDS[2], 600, 2150, 1.3), (tpe, 700, 2300, 1.4), (tho, 900, 2050, 1.0), (tle2, 1100, 2000, 1.05), (BOUNDS[3], 1100, 2000, 1.05)])
    return cam(w, *c), {}


def S4(t):
    w = room(t, photo=False)
    tin, tmi, tso, tca = wt(4, 'Inside'), wt(4, 'milk'), wt(4, 'soup'), wt(4, 'cat')
    put(w, table_spr(1500), 810, GY + 60, s=1.0)
    put(w, milk_glass(), 400, GY - 470, s=1.2, shadow=False)
    put(w, soup_bowl(), 800, GY - 470, s=1.1, shadow=False)
    put(w, sour_cat('sour'), 1230, GY - 470, s=1.0, shadow=False)
    if t > tmi:
        big_word(w, 'Blech!', 400, GY - 900, p_(t, tmi, 1.0), size=120, col=(220, 240, 120), rot=-6)
    if t > tso:
        poof(w, 800, GY - 650, p_(t, tso, 0.9), size=0.4, col=(220, 230, 140), seed=4)
    if t > tca + 0.2:
        big_word(w, 'Hmph.', 1230, GY - 1100, p_(t, tca + 0.2, 1.0), size=120, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[3], 810, 2100, 1.0), (tmi, 420, 2300, 1.9), (tso, 800, 2300, 1.9), (tca, 1200, 2280, 1.9), (BOUNDS[4], 1210, 2280, 2.0)])
    return cam(w, *c), {}


def S5(t):
    w = room(t, photo=False)
    tsw, tst, tgl = wt(5, 'Swirl'), wt(5, 'stuck'), wt(5, 'glass')
    put(w, vac_tank(True, 'swirl'), 1000, GY, s=1.0, shadow=True)
    draw_toby(w, t, 330, GY, 0.85, 'shock' if t > tsw else 'happy', (8, 60) if t > tgl else (8, 8))
    if t > tgl:
        big_word(w, 'Tap tap', 1150, 1950, p_(t, tgl, 1.0), size=110, col=(255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[4], 810, 2100, 1.0), (tsw, 1150, GY - 470, 1.9), (tgl, 1100, GY - 470, 2.1), (BOUNDS[5], 1100, GY - 470, 2.15)])
    return cam(w, *c), {}


def S6(t):
    w = room(t)
    tjo, teg, tcr, tup = wt(6, 'joke'), wt(6, 'eggs'), wt(6, 'crack'), wt(6, 'up')
    draw_toby(w, t, 450, GY, 0.85, 'cheer' if t > tcr else talk_face(t, ls(6), tcr, 'happy', 'talk'), (8, 110) if t > teg else (8, 8))
    hx, hy = draw_sour(w, t, 1150, GY, 0.85, 'sour', (12, 12), flip=True)
    if t > teg:
        put(w, ellipse(140, 180, (255, 250, 240), bevel=40, spec=0.8), 450 + 300, GY - 1100, s=1.0, shadow=False)
    if t > tcr:
        big_word(w, 'Crack!', 700, GY - 1450, p_(t, tcr, 1.2), size=150, col=(255, 230, 90), rot=-6)
        sparkles(w, 750, GY - 1200, p_(t, tcr, 0.6), spread=150, seed=6, n=5, size=0.7)
    c = camlerp(t, [(BOUNDS[5], 810, 2000, 1.0), (teg, 600, 2150, 1.3), (tcr, 700, 2100, 1.2), (BOUNDS[6], 760, 2050, 1.1)])
    return cam(w, *c), {}


def S7(t):
    w = room(t)
    tca, the, tsm = wt(7, 'Candy'), wt(7, 'head'), wt(7, 'smile')
    candy_rain(w, t, tca - 0.1, 250, 650, GY + 10, n=22, dur=1.6, seed=7, pile=30)
    draw_toby(w, t, 450, GY, 0.85, 'cheer', (150, 150))
    hx, hy = draw_sour(w, t, 1150, GY, 0.85, 'sour', (12, 12), flip=True)
    c = camlerp(t, [(BOUNDS[6], 600, 2100, 1.2), (the, 500, 2200, 1.3), (tsm - 0.4, 1150, hy + 280, 1.9), (BOUNDS[7], 1150, hy + 280, 2.0)])
    return cam(w, *c), {}


def S8(t):
    w = room(t)
    tbe, tca, tpi, tce = wt(8, 'best'), wt(8, 'candy'), wt(8, 'piled'), wt(8, 'ceiling')
    face = 'cheer' if t > tca else talk_face(t, ls(8), tca, 'happy', 'talk')
    hx, hy = draw_sour(w, t, 1250, GY, 0.85, 'sour', (12, 12), flip=True)
    # a candy mountain grows up to the ceiling
    q = ease_io(p_(t, tca, (le(8) - tca)))
    hgt = 2100 * q
    rnd = random.Random(8)
    for k in range(int(260 * q)):
        y = GY - rnd.uniform(0, hgt) * (1 - abs(rnd.gauss(0, 0.3)))
        span = 520 * (1 - (GY - y) / 2400) + 60
        x = 470 + rnd.uniform(-span, span)
        put(w, candy_spr(k), x, y, s=1.0, ang=rnd.uniform(0, 360), shadow=False)
    candy_rain(w, t, tca - 0.1, 200, 750, GY - hgt * 0.8, n=30, dur=3.0, seed=9)
    draw_toby(w, t, 470, GY, 0.85, face, (150, 150), hop=hgt * 0.8, shadow=False)
    if t > tce:
        big_word(w, 'Bonk!', 1000, 330, p_(t, tce, 0.9), size=150, col=(255, 230, 90), rot=6)
    c = camlerp(t, [(BOUNDS[7], 700, 2050, 1.05), (tca, 700, 2000, 1.0), (BOUNDS[8], 810, 1700, 1.0)])
    return cam(w, *c), {}


def S9(t):
    w = room(t)
    tph, tli, tbr = wt(9, 'photo'), wt(9, 'little'), wt(9, 'broccoli')
    draw_toby(w, t, 450, GY, 0.85, 'shock' if t > tph else 'happy', (8, 8))
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.0), (tph, 1250, 1300, 1.8), (tbr, 1250, 1220, 2.5), (BOUNDS[9], 1250, 1220, 2.6)])
    return cam(w, *c), {}


def S10(t):
    w = room(t)
    tme, tfi, tsc = wt(10, 'me'), wt(10, 'first'), wt(10, 'school')
    hx, hy = draw_sour(w, t, 900, GY, 0.95, 'sigh' if t > tme else 'soft', (12, 12))
    c = camlerp(t, [(BOUNDS[9], 900, hy + 400, 1.3), (tme, 900, hy + 320, 1.8), (BOUNDS[10], 900, hy + 320, 1.95)])
    img = cam(w, *c)
    return vig(img, 0.25), {}


def S11(t):
    """Flashback, in sepia: little Sour at school, broccoli, everyone laughing."""
    w = E.bg_class().copy() if hasattr(E, 'bg_class') else bg_home().copy()
    w = w.resize((1620, 2880)) if w.size != (1620, 2880) else w
    tbr, the, tla = wt(11, 'broccoli'), wt(11, 'head'), wt(11, 'laughed')
    for k, x in enumerate((230, 1390)):
        folk_n(w, t, x, GY, 0.85, (2, 3)[k], 'happy', hop=30 * abs(math.sin(t * 8 + k)) if t > tla else 0)
    hx, hy = folk_n(w, t, 810, GY, 1.0, 0, 'sad' if t > the else 'happy')
    candy_rain(w, t, tbr - 0.2, 600, 1020, hy + 30, n=7, dur=1.0, seed=11, bro=True)
    if t > tla:
        big_word(w, 'Ha ha ha!', 810, 900, p_(t, tla, 1.4), size=150, col=(255, 255, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[10], 810, 2050, 1.0), (the, 810, hy + 350, 1.35), (tla, 810, 1900, 1.0), (BOUNDS[11], 810, 1900, 1.0)])
    img = sepia(cam(w, *c), 0.85)
    return vig(img, 0.45), {}


def S12(t):
    w = room(t)
    tba, tno, tag = wt(12, 'banned'), wt(12, 'nobody'), wt(12, 'again')
    hx, hy = draw_sour(w, t, 900, GY, 0.95, 'cry' if t > tno else 'sigh', (12, 12))
    c = camlerp(t, [(BOUNDS[11], 900, hy + 380, 1.5), (tno, 900, hy + 300, 2.0), (BOUNDS[12], 900, hy + 300, 2.1)])
    return vig(cam(w, *c), 0.3), {}


def S13(t):
    w = room(t)
    tsa, tte, tjo = wt(13, 'sat'), wt(13, 'Tell'), wt(13, 'joke')
    hx, hy = draw_sour(w, t, 1050, GY, 0.85, 'sigh', (12, 12), flip=True)
    x = lerp(250, 650, ease_io(p_(t, tsa - 0.4, 0.9)))
    draw_toby(w, t, x, GY, 0.85, talk_face(t, tte, le(13), 'happy', 'talk'), (8, 60) if t > tte else (8, 8))
    c = camlerp(t, [(BOUNDS[12], 810, 2050, 1.0), (tte, 830, 2150, 1.2), (BOUNDS[13], 830, 2150, 1.25)])
    return cam(w, *c), {}


def S14(t):
    w = room(t)
    twh, tle, tst, tro, tju = wt(14, 'whispered'), wt(14, 'lemon'), wt(14, 'stop'), wt(14, 'rolling'), wt(14, 'juice')
    hx, hy = draw_sour(w, t, 1050, GY, 0.85, talk_face(t, twh, le(14), 'smile', 'talk'), (12, 12), flip=True)
    draw_toby(w, t, 650, GY, 0.85, 'happy', (8, 8))
    if t > tle - 0.2:
        u = ease_out(p_(t, tle - 0.2, max(0.5, tju - tle)))
        lx = lerp(1550, 900, u)
        put(w, lemon(), lx, GY + 10, s=0.7, ang=-u * 720, shadow=True)
        if t > tju:
            put(w, custom(200, 40, lambda d, s: d.ellipse([0, 0, 200 * s, 40 * s], fill=180), (250, 230, 90), flat_=True), lx, GY + 30, s=1.0, shadow=False)
            big_word(w, 'Out of juice!', 810, 1700, p_(t, tju, 1.4), size=110, col=(255, 230, 90), rot=-4)
    c = camlerp(t, [(BOUNDS[13], 1000, hy + 400, 1.4), (tle, 1100, 2200, 1.2), (tju, 900, 2300, 1.3), (BOUNDS[14], 900, 2300, 1.3)])
    return cam(w, *c), {}


def S15(t):
    w = room(t)
    tla, tfe, tch = wt(15, 'laughed'), wt(15, 'fell'), wt(15, 'chair')
    put(w, rrect(420, 60, 20, (170, 110, 60), bevel=20, spec=0.6), 700, GY - 420, s=1.0, shadow=True)
    for sd in (-1, 1):
        put(w, rrect(40, 420, 16, (140, 90, 50), bevel=12), 700 + sd * 160, GY, s=1.0, shadow=False)
    u = ease_in(p_(t, tfe, 0.45))
    ang = 85 * u
    yb = GY - 420 * (1 - u) + 20 * u
    draw_toby(w, t, 700 - 250 * u, yb, 0.8, 'cheer', (150, 150), hop=30 * abs(math.sin(t * 10)) if t < tfe else 0, ang=ang, shadow=False)
    if t > tfe + 0.45:
        big_word(w, 'Thud!', 500, GY - 800, p_(t, tfe + 0.45, 0.9), size=150, col=(255, 255, 255), rot=8)
    c = camlerp(t, [(BOUNDS[14], 700, 2100, 1.3), (tfe, 650, 2250, 1.3), (BOUNDS[15], 600, 2350, 1.4)])
    return cam(w, *c, shake=0.15 if 0 < t - tfe - 0.45 < 0.25 else 0, t=t), ({'confetti': tla} if t > tla else {})


def S16(t):
    w = room(t)
    tfi, tra, tca, tso = wt(16, 'first'), wt(16, 'rained'), wt(16, 'candy'), wt(16, 'Sour')
    candy_rain(w, t, tra - 0.1, 700, 1400, GY + 10, n=28, dur=2.0, seed=16, pile=30)
    hx, hy = draw_sour(w, t, 1050, GY, 0.85, 'shock' if t < tso else 'smile', (12, 12) if t < tso else (40, 40), flip=True)
    if t > tso:
        sparkles(w, hx, hy + 100, p_(t, tso, 1.0), spread=300, seed=17, n=8, size=1.0)
    c = camlerp(t, [(BOUNDS[15], 1000, 2000, 1.0), (tca, 1050, hy + 500, 1.3), (tso, 1050, hy + 330, 1.7), (BOUNDS[16], 1050, hy + 330, 1.75)])
    return cam(w, *c), {}


def S17(t):
    w = room(t)
    tla, tva, tpo, tou, tsw = wt(17, 'laughed'), wt(17, 'vacuum'), wt(17, 'popped'), wt(17, 'out'), wt(17, 'Swirl')
    hx, hy = draw_sour(w, t, 450, GY, 0.8, 'laugh', (150, 150) if t > tla else (12, 12))
    vx = 1150
    opened = t > tpo
    put(w, vac_tank(not opened, 'swirl' if not opened else None), vx, GY, s=0.7, shadow=True)
    if opened:
        poof(w, vx, GY - 620, p_(t, tpo, 0.6), size=0.8, seed=18)
        u = ease_out(p_(t, tou, 1.0))
        if t > tou:
            draw_swirl(w, t, lerp(vx + 100, 800, u), GY, 0.5, 'cheer', ang=-u * 360, shadow=True)
        else:
            draw_swirl(w, t, vx + 100, GY - 800 + 400 * p_(t, tpo, 0.4), 0.5, 'shock', shadow=False)
    c = camlerp(t, [(BOUNDS[16], 700, hy + 500, 1.4), (tva, vx, 2200, 1.2), (tou, 950, 2300, 1.3), (BOUNDS[17], 850, 2350, 1.4)])
    return cam(w, *c), ({'confetti': tpo} if t > tpo else {})


def S18(t): return sside(t, ls(18), 'cheer', bg='home')


def S19(t):
    w = snowy(t)
    tru, tcl, tfr, tca = wt(19, 'runs'), wt(19, 'club'), wt(19, 'Friday'), wt(19, 'candy')
    sg = joke_sign().copy()
    d = ImageDraw.Draw(sg)
    f = ImageFont.truetype(FONT, 110)
    d.text((350, 120), 'Joke Club', font=f, fill=(120, 70, 30), anchor='mm')
    put(w, sg, 810, GY - 1350, s=1.2, shadow=False)
    candy_rain(w, t, tfr - 0.3, 100, 1550, GY + 10, n=40, dur=2.5, seed=19, pile=40)
    draw_sour(w, t, 810, GY, 0.75, 'laugh', (150, 150) if t > tfr else (40, 40))
    for k, (x, kind) in enumerate(((260, 'baker'), (1360, 'mayorb'))):
        folk_n(w, t, x, GY, 0.7, kind, 'laugh', hop=30 * abs(math.sin(t * 8 + k)) if t > tfr else 0)
    draw_toby(w, t, 470, GY + 40, 0.6, 'cheer', (150, 150))
    draw_swirl(w, t, 1130, GY + 40, 0.4, 'cheer')
    if t > tfr:
        big_word(w, 'Friday!', 810, 900, p_(t, tfr, 1.2), size=170, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[18], 810, 1700, 1.15), (tcl, 810, 1700, 1.2), (tfr, 810, 1950, 1.0), (BOUNDS[19], 810, 1950, 1.0)])
    return cam(w, *c), ({'confetti': tca} if t > tca else {})


def S20(t): return sside(t, ls(20), 'cheer', bg='snow')


def S21(t):
    w = bg_home().copy()
    tto, tba, tjo = wt(21, 'tonight'), wt(21, 'baby'), wt(21, 'joke')
    draw_toby(w, t, 450, GY, 0.85, 'happy', (8, 8))
    draw_swirl(w, t, 800, GY, 0.45, 'happy')
    bx, by = folk_n(w, t, 1200, GY - 20, 1.0, 'baby', 'happy', hop=20 * abs(math.sin(t * 8)) if t > tjo else 0)
    if t > tjo:
        big_word(w, 'Hee hee!', 1200, by - 120, p_(t, tjo, 1.2), size=130, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[20], 810, 2050, 1.0), (tba, 1150, by + 300, 1.6), (BOUNDS[21], 1150, by + 300, 1.7)])
    return night(cam(w, *c), 0.35), {}


def S22(t):
    w = bg_home().copy()
    tra, tpu = wt(22, 'raining'), wt(22, 'puppies')
    rnd = random.Random(22)
    for k in range(14):
        tk = tra - 0.2 + rnd.uniform(0, 1.2)
        if t < tk:
            continue
        x = rnd.uniform(150, 1470)
        y, a, landed = fall_pos(t, tk, x, 200 - rnd.uniform(0, 300), GY + 10 - rnd.uniform(0, 80), g=3200, spin=rnd.choice((-1, 1)) * 60)
        put(w, puppy(k), x, y, s=1.0, ang=a if not landed else 0, shadow=False)
    draw_toby(w, t, 500, GY, 0.85, 'shock' if t > tra else 'happy', (40, 40) if t > tra else (8, 8))
    folk_n(w, t, 1150, GY - 20, 0.9, 'baby', 'happy')
    if t > tpu:
        big_word(w, 'Woof!', 810, 1150, p_(t, tpu, 1.3), size=180, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[21], 810, 2150, 1.15), (tpu, 810, 1900, 1.0), (BOUNDS[22], 810, 1900, 1.0)])
    img = night(cam(w, *c), 0.3)
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return img, fx


def CARD(t): return tcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def rain(tt, n=6, g=0.25):
        for k in range(n): a(tt + 0.15 * k, 'pop', g)
    a(wt(1, 'sucked'), 'whoosh', 0.6); a(wt(1, 'vacuum'), 'pop', 0.35)
    a(ls(2), 'trombone', 0.25, 0.2)
    a(wt(3, 'peels'), 'tick', 0.3); a(wt(3, 'house'), 'pop', 0.4); a(wt(3, 'lemon', 1), 'sparkle', 0.3)
    a(wt(4, 'milk'), 'trombone', 0.25); a(wt(4, 'soup'), 'poof', 0.3); a(wt(4, 'cat'), 'stinger', 0.25)
    a(wt(5, 'Swirl'), 'sparkle', 0.3); a(wt(5, 'glass'), 'tick', 0.45); a(wt(5, 'glass'), 'tick', 0.45, 0.25)
    a(wt(6, 'eggs'), 'pop', 0.3); a(wt(6, 'crack'), 'pop', 0.5)
    rain(wt(7, 'Candy'), 7, 0.22); a(wt(7, 'smile'), 'stinger', 0.25)
    rain(wt(8, 'candy'), 10, 0.2); a(wt(8, 'piled'), 'rumble', 0.35); a(wt(8, 'ceiling'), 'boom', 0.35)
    a(wt(9, 'photo'), 'sparkle', 0.3); a(wt(9, 'broccoli'), 'tick', 0.3)
    a(wt(11, 'broccoli'), 'boom', 0.25); a(wt(11, 'laughed'), 'cheer', 0.2)
    a(wt(13, 'Tell'), 'sparkle', 0.2)
    a(wt(14, 'lemon'), 'rolling', 0.35); a(wt(14, 'juice'), 'pop', 0.4)
    a(wt(15, 'laughed'), 'cheer', 0.3); a(wt(15, 'fell'), 'whoosh', 0.35); a(wt(15, 'chair'), 'boom', 0.4)
    rain(wt(16, 'rained'), 8, 0.22); a(wt(16, 'Sour'), 'sparkle', 0.45)
    a(wt(17, 'laughed'), 'cheer', 0.35); a(wt(17, 'popped'), 'boom', 0.45); a(wt(17, 'popped'), 'pop', 0.5); a(wt(17, 'rolled'), 'rolling', 0.35)
    for i in (18, 20):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(wt(19, 'club'), 'cheer', 0.3); rain(wt(19, 'Friday'), 8, 0.2)
    a(wt(21, 'joke'), 'tickle', 0.3)
    a(wt(22, 'raining'), 'stinger', 0.3); rain(wt(22, 'puppies'), 6, 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
