"""Part two: the heaviest grudge in town."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from grlib import *
from tr_cast import cookie
from wcast import cookie_jar

BX, BW = 1050, 1000      # the big boulder in the lair


def lair():
    return rock_room().copy()


def sepia(img, q=1.0):
    g = img.convert('L').convert('RGBA')
    tint = Image.new('RGBA', img.size, (200, 160, 110, 255))
    s_ = Image.blend(g, tint, 0.35)
    return Image.blend(img, s_, q)


def boulder(w, t, label=None, s=1.0, wisp_peek=True, x=BX, sq=1.0):
    if wisp_peek:
        put(w, wisp('flat'), x - BW * 0.46 * s, GY + 20, s=0.42 * s, sx=1.3, sy=0.45, ang=80, shadow=False)
    put(w, rock(BW, 11, ROCK_D, label), x, GY + 40, s=s, sy=sq, shadow=True)


def S1(t):
    w = town(t) if False else bg_town().copy()
    tla, tgr, ttr, tbo = wt(1, 'Last'), wt(1, 'Grudgeworth'), wt(1, 'trapped'), wt(1, 'boulder')
    boulder(w, t, s=0.85, x=1150)
    draw_grudge(w, t, 380, GY, 0.85, 'frown', (12, 60), boulder=False)
    if t > ttr:
        big_word(w, 'Clonk!', 1150, GY - 1000, p_(t, ttr, 1.0), size=150, col=(255, 230, 90), rot=-6)
    if t > tbo:
        big_word(w, 'Wisp!', 1150, GY - 1250, p_(t, tbo, 1.3), size=110, col=(255, 255, 255), rot=5)
    c = camlerp(t, [(0, 810, 1950, 1.0), (tgr, 500, 1800, 1.15), (ttr, 1100, 2200, 1.25), (BOUNDS[1], 1100, 2200, 1.3)])
    return vig(cam(w, *c), 0.3), {}


def S2(t): return wside(t, ls(2), 'flat', bg='town', squashed=True)


def S3(t):
    w = bg_town().copy()
    tfo, ttr, tcr, tho, tro = wt(3, 'followed'), wt(3, 'trail'), wt(3, 'cracks'), wt(3, 'house'), wt(3, 'rocks')
    d = ImageDraw.Draw(w)
    pts = [(200 + k * 90, GY - 30 + 25 * math.sin(k * 1.7)) for k in range(16)]
    n = int(16 * p_(t, ttr - 0.2, 1.4))
    if n > 1:
        d.line(pts[:n], fill=(70, 60, 60, 255), width=18)
    x = lerp(300, 900, p_(t, ls(3), le(3) - ls(3)))
    if t > tho - 0.3:
        put(w, rock_house(), 1350, GY - 10, s=0.9 * ease_out_back(p_(t, tho - 0.3, 0.4)), shadow=False)
    draw_eli(w, t, x, GY, 0.9, 'determined', (30, 30), hop=25 * abs(math.sin(t * 7)), feather=1.0, flip=True)
    if t > tcr:
        big_word(w, 'Crack...', 600, GY - 300, p_(t, tcr, 1.0), size=90, col=(255, 255, 255), rot=-4)
    img = cam(w, *camlerp(t, [(BOUNDS[2], 600, 2050, 1.1), (tho, 1050, 1900, 1.0), (BOUNDS[3], 1050, 1900, 1.0)]))
    return night(img, 0.25), {}


NAMES = [('Mondays', 180, 2300, 330), ('Lost sock', 520, 2150, 380), ('Rain', 900, 2350, 300), ('Ted', 1250, 2200, 330), ('Homework', 1450, 2420, 360)]


def S4(t):
    w = lair()
    tin, tna, tto, tli = wt(4, 'Inside'), wt(4, 'name'), wt(4, 'toaster'), wt(4, 'little')
    for k, (nm, x, y, r) in enumerate(NAMES):
        if t > tna - 0.6 + 0.15 * k:
            put(w, rock(r, 60 + k, ROCK if k % 2 else ROCK_L, nm), x, y, s=ease_out_back(p_(t, tna - 0.6 + 0.15 * k, 0.3)), shadow=False)
    if t > tto - 0.3:
        put(w, toaster(False), 810, GY, s=1.1, shadow=True)
        rx = 810
        if fall(w, t, tli, rx, GY - 250, 170, seed=70):
            put(w, rock(170, 70, ROCK, None), rx, GY - 250, s=1.0, sy=1 - 0.15 * math.exp(-(t - tli) * 8), shadow=False)
            big_word(w, 'Ding?', 1080, GY - 300, p_(t, tli, 1.0), size=100, col=(255, 255, 255), rot=6)
    c = camlerp(t, [(BOUNDS[3], 810, 2000, 1.0), (tna, 810, 2050, 1.0), (tto, 810, 2350, 1.35), (BOUNDS[4], 810, 2350, 1.4)])
    return cam(w, *c), {}


def fall(w, t, t0, x, y, rw, seed=3, col=ROCK, d=0.4, h=1700):
    if t < t0 - d:
        return False
    if t < t0:
        q = p_(t, t0 - d, d)
        put(w, rock(int(rw), seed, col), x, y - h * (1 - q * q), s=1.0, ang=20 * (1 - q), shadow=False)
        return False
    return True


def S5(t):
    w = lair()
    twi, tfl, tpa, tbi = wt(5, 'Wisp'), wt(5, 'flat'), wt(5, 'pancake'), wt(5, 'biggest')
    boulder(w, t)
    draw_eli(w, t, 330, GY, 0.85, 'shock' if t > twi else 'sad', (40, 40), feather=1.0, flip=True)
    if t > tpa:
        put(w, ellipse(260, 70, (230, 180, 110), bevel=20, spec=0.5), BX - BW * 0.46 - 40, GY - 260, s=1.0, shadow=False)
        big_word(w, 'Pancake!', BX - 420, GY - 500, p_(t, tpa, 1.0), size=110, col=(255, 230, 160), rot=-6)
    if t > tbi:
        big_word(w, 'Biggest!', BX, GY - 1000, p_(t, tbi, 1.0), size=130, col=(255, 255, 255), rot=5)
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.0), (twi, 650, 2450, 1.6), (tbi, 810, 2050, 1.0), (BOUNDS[5], 810, 2050, 1.0)])
    return cam(w, *c), {}


def S6(t):
    w = lair()
    tpu, tpl, tpe, tmo = wt(6, 'pushed'), wt(6, 'pulled'), wt(6, 'please'), wt(6, 'move')
    boulder(w, t, sq=1.0)
    ex, flip, ang, arms, face = 380, True, 0, (40, 40), 'determined'
    if tpu <= t < tpl:
        ex, ang, arms = 450, -12, (150, 150)
        face = 'determined'
    elif tpl <= t < tpe:
        ex, ang, arms, flip = 300, 10, (100, 100), False
    elif t >= tpe:
        ex, arms, face = 360, (150, 150), ('sad' if t > tmo else 'happy')
    draw_eli(w, t, ex, GY, 0.85, face, arms, flip=flip, ang=ang + (3 * math.sin(t * 30) if tpu < t < tpe else 0), feather=1.0)
    for t0, word, x in ((tpu, 'Hnnng!', 500), (tpl, 'Grrrk!', 420), (tpe, 'Please?', 360)):
        if t > t0:
            big_word(w, word, x, GY - 1250, p_(t, t0, 0.9), size=110, col=(255, 255, 255), rot=-5)
    if t > tmo:
        big_word(w, 'Nope.', BX, GY - 950, p_(t, tmo, 1.0), size=130, col=(200, 200, 210), rot=4)
    c = camlerp(t, [(BOUNDS[5], 700, 2050, 1.05), (tpl, 650, 2100, 1.15), (tmo, 810, 2050, 1.0), (BOUNDS[6], 810, 2050, 1.0)])
    return cam(w, *c, shake=0.05 if tpu < t < tpe else 0, t=t), {}


def S7(t):
    w = lair()
    tsa, tna, tbe = wt(7, 'saw'), wt(7, 'name'), wt(7, 'Benny')
    boulder(w, t, label='Benny' if t > tbe - 0.1 else None)
    draw_eli(w, t, 330, GY, 0.85, 'shock' if t > tbe else 'happy', (40, 40), feather=1.0, flip=True)
    if t > tbe - 0.1:
        sparkles(w, BX, GY - 450, p_(t, tbe, 0.9), spread=300, seed=7, n=6)
    c = camlerp(t, [(BOUNDS[6], 810, 2050, 1.0), (tna, BX, GY - 400, 1.4), (tbe, BX, GY - 400, 1.7), (BOUNDS[7], BX, GY - 400, 1.75)])
    return cam(w, *c), {}


def S8(t):
    w = lair()
    tbe, tfr, tmo, tgo = wt(8, 'Benny'), wt(8, 'friend'), wt(8, 'moved'), wt(8, 'goodbye')
    boulder(w, t, label='Benny', x=1250, s=0.8)
    face = 'soft' if t < tgo else 'cry'
    hx, hy = draw_grudge(w, t, 520, GY, 0.9, face, (12, 12), boulder=False)
    if t > tfr - 0.2:
        q = ease_out_back(p_(t, tfr - 0.2, 0.35))
        put(w, tree_house_photo(), 1000, hy + 200, s=0.9 * q, ang=-6, shadow=False)
    if t > tmo:
        tx = lerp(1700, -400, p_(t, tmo, 2.2))
        put(w, rrect(360, 200, 40, (230, 90, 70), bevel=30, spec=0.6), tx, GY - 60, s=1.0, shadow=False)
        put(w, rrect(160, 150, 30, (250, 250, 250), bevel=20, spec=0.6), tx - 240, GY - 90, s=1.0, shadow=False)
        for dx in (-200, 80):
            put(w, ellipse(90, 90, (40, 40, 50), bevel=14, spec=0.6), tx + dx, GY + 10, s=1.0, shadow=False)
    c = camlerp(t, [(BOUNDS[7], 810, 2000, 1.0), (tfr, 750, hy + 450, 1.2), (tmo, 810, 2050, 1.0), (tgo, 560, hy + 380, 1.4), (BOUNDS[8], 560, hy + 380, 1.45)])
    return vig(cam(w, *c), 0.25), {}


def flash_park(t, rockw=0, sun=0.0):
    w = bg_park().copy()
    put(w, tree_house_photo().resize((1200, 1371)), 1050, GY - 50, s=1.0, shadow=False)
    return w


@lru_cache(maxsize=1)
def tree_house():
    c = Image.new('RGBA', (1000, 1600), (0, 0, 0, 0))
    paste(c, rrect(110, 900, 40, (130, 90, 60), bevel=30, spec=0.5), 500, 1150)
    paste(c, ellipse(950, 600, (90, 180, 90), bevel=80, spec=0.5), 500, 420)
    paste(c, rrect(480, 320, 30, (190, 130, 80), bevel=30, spec=0.5), 500, 650)
    paste(c, rrect(140, 160, 20, (70, 50, 40), bevel=14), 500, 700)
    paste(c, poly([(0, 160), (270, 0), (540, 160)], (200, 70, 70), bevel=20)[0], 500, 420)
    for k in range(5):
        paste(c, rrect(160, 22, 10, (150, 100, 60), bevel=6), 500, 900 + k * 120)
    return c


def S9(t):
    w = bg_park().copy()
    twa, ttr, tsu = wt(9, 'waited'), wt(9, 'tree'), wt(9, 'summer')
    put(w, tree_house(), 1000, GY, s=1.2, shadow=False)
    put(w, ellipse(260, 260, (255, 220, 90), bevel=40, spec=0.8), lerp(200, 1400, p_(t, ls(9), le(9) - ls(9) + 0.8)), 500 + 150 * math.sin(t * 1.3), s=1.0, shadow=False, anchor='c')
    folk_n(w, t, 450, GY, 0.85, 1, 'sad', flip=False)
    if t > tsu:
        big_word(w, 'Tick tock...', 600, GY - 1150, p_(t, tsu, 1.3), size=100, col=(255, 255, 255), rot=-5)
    img = cam(w, *camlerp(t, [(BOUNDS[8], 810, 2000, 1.0), (ttr, 800, 1900, 1.0), (BOUNDS[9], 650, 2100, 1.15)]))
    return vig(sepia(img, 0.55), 0.35), {}


def S10(t):
    w = bg_park().copy()
    tev, tda, tro, tbi = wt(10, 'every'), wt(10, 'day'), wt(10, 'rock'), wt(10, 'bigger')
    put(w, tree_house(), 1150, GY, s=1.2, shadow=False)
    rw = 180 + 520 * ease_io(p_(t, tev, le(10) - tev))
    put(w, rock(int(rw), 20), 640, GY - 20, s=1.0, shadow=False)
    folk_n(w, t, 400, GY, 0.85, 1, 'sad')
    if t > tbi:
        big_word(w, 'Bigger...', 650, GY - 1300, p_(t, tbi, 1.0), size=110, col=(255, 255, 255), rot=5)
    img = cam(w, *camlerp(t, [(BOUNDS[9], 600, 2100, 1.15), (tro, 600, 2050, 1.05), (BOUNDS[10], 650, 2000, 1.0)]))
    return vig(sepia(img, 0.55), 0.35), {}


def S11(t):
    w = lair()
    tno, tfo, thu, tag = wt(11, 'nobody'), wt(11, 'forgets'), wt(11, 'hurt'), wt(11, 'again')
    boulder(w, t, label='Benny', x=1250, s=0.8)
    hx, hy = draw_grudge(w, t, 560, GY, 0.9, 'frown' if t < thu else 'soft', (60, 60) if t < thu else (12, 12), boulder=False)
    if t > tfo:
        big_word(w, 'Never forget!', hx, hy - 330, p_(t, tfo, 1.2), size=110, col=(200, 200, 255), rot=-4)
    if t > tag:
        big_word(w, '...again.', hx, hy - 200, p_(t, tag, 1.2), size=100, col=(255, 255, 255), rot=4)
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.0), (tno, 650, hy + 450, 1.25), (thu, 600, hy + 380, 1.4), (BOUNDS[11], 600, hy + 380, 1.45)])
    return vig(cam(w, *c), 0.3), {}


def S12(t):
    w = lair()
    tsa, tso, tdu, ten = wt(12, 'saw'), wt(12, 'something'), wt(12, 'dusty'), wt(12, 'envelope')
    boulder(w, t, label='Benny', x=1150, s=0.9)
    ex = lerp(1150 - 330, 1150 - 700, ease_out(p_(t, tdu - 0.4, 0.6)))
    if t > tso - 0.3:
        put(w, envelope(), ex, GY - 20, s=0.55, ang=-8, shadow=False)
        if t > tdu:
            poof(w, ex, GY - 120, p_(t, tdu, 0.8), size=0.9, col=(200, 190, 170), seed=12)
    draw_eli(w, t, 300, GY, 0.8, 'shock' if t > tso else 'happy', (40, 70 if t > ten else 40), feather=1.0, flip=True, bend=0.5)
    if t > ten:
        big_word(w, 'A letter?', ex + 150, GY - 800, p_(t, ten, 1.0), size=100, col=(255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[11], 810, 2050, 1.0), (tso, 700, 2350, 1.35), (BOUNDS[12], 600, 2350, 1.4)])
    return cam(w, *c, shake=0.04 if tso - 0.3 < t < tdu else 0, t=t), {}


def S13(t):
    w = bgb2('lair').copy()
    tso, tfa, twr, tbe = wt(13, 'sorry'), wt(13, 'fast'), wt(13, 'write'), wt(13, 'Benny')
    put(w, envelope(True), 810, 2200, s=2.0, shadow=False)
    for t0, word, y, col in ((tso, 'Sorry!', 1350, (255, 200, 200)), (twr, 'Write to me!', 1550, (255, 240, 150)), (tbe, '- Benny', 2350, (255, 255, 255))):
        if t > t0:
            q = p_(t, t0, 30.0)
            big_word(w, word, 810, y, min(0.69, q * 30), size=120, col=col, rot=-3)
    if t > tbe:
        hearts(w, 810, 1200, p_(t, tbe, 1.5), n=4, seed=13)
    c = camlerp(t, [(BOUNDS[12], 810, 1900, 1.05), (BOUNDS[13], 810, 1900, 1.15)])
    return cam(w, *c), {}


def S14(t):
    w = lair()
    tli, two, tgo, tlo = wt(14, 'lip'), wt(14, 'wobbled'), wt(14, 'goodbye'), wt(14, 'looked')
    put(w, envelope(True), 900, GY - 1150, s=0.45, ang=-6, shadow=False)
    hx, hy = draw_grudge(w, t, 620, GY, 0.95, 'cry' if t > two else 'shock', (12, 110), boulder=False)
    if t > two:
        put(w, with_alpha(ellipse(40, 60, (120, 200, 255), bevel=10, spec=1.0), 1.0), hx - 90, hy + 60 + 200 * ((t - two) % 1), s=1.0, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[13], 700, hy + 500, 1.2), (tli, hx, hy + 300, 1.6), (BOUNDS[14], hx, hy + 300, 1.65)])
    return cam(w, *c, shake=0.03 if t > two else 0, t=t), {}


def S15(t):
    w = lair()
    tsa, tla, twr, tba = wt(15, 'said'), wt(15, 'late'), wt(15, 'write'), wt(15, 'back')
    hx, hy = draw_grudge(w, t, 450, GY, 0.85, 'soft', (12, 12), boulder=False)
    draw_eli(w, t, 1150, GY, 0.9, 'happy', (30, 100 if t > twr - 0.2 else 30), flip=True, feather=1.0)
    if t > twr - 0.2:
        put(w, rrect(26, 260, 10, (255, 200, 60), angle=-30, bevel=8, spec=0.6), 900, GY - 800, s=1.0, shadow=False)
        put(w, envelope(), 860, GY - 600, s=0.4, shadow=False)
    if t > tba:
        hearts(w, 800, GY - 1300, p_(t, tba, 1.4), n=4, seed=15)
    c = camlerp(t, [(BOUNDS[14], 810, 2050, 1.0), (tla, 950, 2100, 1.15), (BOUNDS[15], 800, 2000, 1.0)])
    return cam(w, *c), {}


def S16(t):
    w = lair()
    tbr, tfo, tbe = wt(16, 'breath'), wt(16, 'forgive'), wt(16, 'Benny')
    boulder(w, t, label='Benny', x=1250, s=0.8)
    inflate = 1 + 0.06 * math.sin(math.pi * p_(t, tbr - 0.2, 1.2))
    face = 'soft' if t < tfo else 'smile'
    spr = grudge(face, (12, 12))
    ground_shadow(w, 520, GY, 700 * 0.9, 63)
    put(w, spr, 520, GY, s=0.9, sx=inflate, sy=inflate, shadow=False)
    hy = GY - GRUDGE_HEAD * 0.9
    FACES.append((520, hy))
    if t > tfo:
        sparkles(w, 520, hy - 200, p_(t, tfo, 1.2), spread=400, seed=16, n=8)
        hearts(w, 520, hy - 300, p_(t, tfo, 1.6), n=4, seed=16)
    c = camlerp(t, [(BOUNDS[15], 700, 2000, 1.0), (tbr, 560, hy + 400, 1.3), (tfo, 700, hy + 600, 1.1), (BOUNDS[16], 760, 2000, 1.0)])
    return cam(w, *c), {}


def S17(t):
    w = lair()
    tpo, tfe, tfl, twi = wt(17, 'Poof'), wt(17, 'feather'), wt(17, 'floated'), wt(17, 'Wisp')
    draw_grudge(w, t, 380, GY, 0.8, 'laugh' if t > tfe else 'shock', (60, 150) if t > tfe else (40, 40), boulder=False)
    if t < tpo:
        boulder(w, t, label='Benny', x=1150, s=0.9)
    else:
        q = ease_out_back(p_(t, tpo, 0.5))
        put(w, big_feather(), 1150, GY + 20 - 40 * math.sin(t * 2), s=1.3 * q, ang=-8 + 4 * math.sin(t * 2.2), shadow=True)
        poof(w, 1150, GY - 500, p_(t, tpo, 0.7), size=2.0, seed=17)
        if t > tfl - 0.3:
            hop = float_up(t, tfl - 0.3, 900, 1.3)
            draw_wisp(w, t, 1150 - 420, GY + 10, 0.55, 'cheer', hop=hop, shadow=False)
    if t > twi:
        big_word(w, 'Wisp!', 760, 900, p_(t, twi, 1.2), size=140, col=(255, 200, 230), rot=-5)
    c = camlerp(t, [(BOUNDS[16], 800, 2050, 1.0), (tpo, 900, 1850, 1.0), (tfl, 850, 1800, 1.0), (BOUNDS[17], 850, 1750, 1.0)])
    return cam(w, *c), ({'confetti': tpo} if t > tpo else {})


def S18(t): return wside(t, ls(18), 'cheer', bg='lair')


def S19(t):
    w = bg_park().copy()
    twr, tbe, twe, tki = wt(19, 'writes'), wt(19, 'Benny'), wt(19, 'week'), wt(19, 'kite')
    hx, hy = draw_grudge(w, t, 500, GY, 0.85, 'smile', (12, 150) if t > tki else (12, 70), boulder=False)
    if t > twr:
        q = p_(t, twr, 2.0)
        put(w, envelope(), lerp(hx + 300, 1700, q), lerp(hy + 400, 300, q), s=0.4, ang=20 * math.sin(t * 6), shadow=False)
    if t > tki - 0.3:
        for k, (x, col) in enumerate(((800, (240, 80, 110)), (1150, (90, 190, 240)), (1450, (250, 200, 60)))):
            yy = lerp(GY - 500, 700 + 180 * k, ease_out(p_(t, tki - 0.3 + 0.15 * k, 1.0)))
            put(w, kite(col), x + 40 * math.sin(t * 2 + k), yy, s=0.8, ang=10 * math.sin(t * 1.5 + k), shadow=False)
        for k, x in enumerate((900, 1250)):
            folk_n(w, t, x, GY, 0.62, k, 'laugh', hop=40 * abs(math.sin(t * 6 + k)))
    c = camlerp(t, [(BOUNDS[18], 600, hy + 500, 1.2), (twe, 700, 2000, 1.0), (tki, 900, 1700, 1.0), (BOUNDS[19], 900, 1700, 1.0)])
    return cam(w, *c), {}


def S20(t): return wside(t, ls(20), 'cheer', bg='park')


def S21(t):
    w = bg_home().copy()
    tto, tgr, tfo, tco = wt(21, 'tonight'), wt(21, 'Grandma'), wt(21, 'found'), wt(21, 'cookie')
    put(w, rrect(700, 60, 20, (170, 120, 80), bevel=20, spec=0.5), 1150, GY - 700, s=1.0, shadow=False)
    put(w, cookie_jar(), 1150, GY - 730, s=0.9, shadow=False)
    folk_n(w, t, 500, GY, 1.0, 'grandma', 'shock' if t > tfo else 'happy')
    if t > tco:
        for k in range(5):
            put(w, ellipse(30, 24, (190, 130, 70), bevel=6), 1060 + k * 40, GY - 740 - (k % 2) * 10, s=1.0, shadow=False)
        big_word(w, 'Empty!', 1150, GY - 1450, p_(t, tco, 1.0), size=120, col=(255, 255, 255), rot=6)
    img = cam(w, *camlerp(t, [(BOUNDS[20], 810, 2000, 1.0), (tgr, 650, 1950, 1.1), (tco, 1050, 2050, 1.2), (BOUNDS[21], 1050, 2050, 1.2)]))
    return night(img, 0.35), {}


def S22(t):
    w = bg_home().copy()
    tlo, tri, tme = wt(22, 'looked'), wt(22, 'right'), wt(22, 'me')
    folk_n(w, t, 450, GY, 1.0, 'grandma', 'grump' if t > tlo else 'shock')
    hx, hy = draw_eli(w, t, 1150, GY, 0.95, 'shock' if t > tlo else 'happy', (40, 40), flip=True, feather=1.0)
    for k in range(4):
        put(w, ellipse(26, 22, (190, 130, 70), bevel=6), hx - 60 + k * 40, hy + 120 + (k % 2) * 12, s=1.0, shadow=False)
    if t > tme:
        q = ease_out(p_(t, tme, 0.6))
        ov = Image.new('RGBA', w.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        r = 300 + 500 * q
        d.ellipse([hx - r, GY - 40 - r * 0.25, hx + r, GY - 40 + r * 0.25], fill=(20, 10, 30, int(170 * q)))
        w.alpha_composite(ov.filter(ImageFilter.GaussianBlur(20)))
        put(w, rock(1000, 33, ROCK_D), hx, lerp(-200, hy - 420, q), s=1.0, shadow=False)
    img = cam(w, *camlerp(t, [(BOUNDS[21], 810, 2000, 1.0), (tlo, 500, 1950, 1.2), (tri, 1100, 2050, 1.3), (tme, 1150, 2050, 1.45), (BOUNDS[22], 1150, 2000, 1.4)]))
    img = night(img, 0.35)
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tme, 0.5)), fx


def CARD(t): return gcard(t, bg='park')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'Grudgeworth'), 'stinger', 0.3); a(wt(1, 'trapped'), 'boom', 0.45)
    a(ls(2), 'trombone', 0.3, 0.2)
    a(wt(3, 'cracks'), 'rumble', 0.3); a(wt(3, 'house'), 'boom', 0.4); a(wt(3, 'house'), 'stinger', 0.25)
    a(wt(4, 'name'), 'pop', 0.3); a(wt(4, 'name'), 'pop', 0.3, 0.3); a(wt(4, 'toaster'), 'pop', 0.3); a(wt(4, 'little'), 'tick', 0.45)
    a(wt(5, 'Wisp'), 'stinger', 0.25); a(wt(5, 'pancake'), 'trombone', 0.3)
    a(wt(6, 'pushed'), 'rumble', 0.3); a(wt(6, 'pulled'), 'rumble', 0.3); a(wt(6, 'please'), 'tick', 0.3); a(wt(6, 'move'), 'trombone', 0.35)
    a(wt(7, 'Benny'), 'sparkle', 0.4); a(wt(7, 'Benny'), 'stinger', 0.25)
    a(wt(8, 'moved'), 'whoosh', 0.3); a(wt(8, 'goodbye'), 'wind', 0.25)
    a(wt(9, 'summer'), 'tick', 0.3); a(wt(9, 'summer'), 'tick', 0.3, 0.5)
    a(wt(10, 'rock'), 'rumble', 0.35); a(wt(10, 'bigger'), 'rumble', 0.35)
    a(wt(11, 'forgets'), 'stinger', 0.25)
    a(wt(12, 'something'), 'rumble', 0.25); a(wt(12, 'dusty'), 'poof', 0.4); a(wt(12, 'envelope'), 'sparkle', 0.4)
    a(wt(13, 'sorry'), 'pop', 0.3); a(wt(13, 'write'), 'pop', 0.3); a(wt(13, 'Benny'), 'sparkle', 0.4)
    a(wt(14, 'wobbled'), 'wind', 0.25)
    a(wt(15, 'back'), 'sparkle', 0.35)
    a(wt(16, 'breath'), 'wind', 0.3); a(wt(16, 'forgive'), 'sparkle', 0.45)
    a(wt(17, 'Poof'), 'poof', 0.55); a(wt(17, 'Poof'), 'sparkle', 0.4, 0.1); a(wt(17, 'feather'), 'cheer', 0.3); a(wt(17, 'floated'), 'whoosh', 0.35)
    for i in (18, 20):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(wt(19, 'writes'), 'whoosh', 0.3); a(wt(19, 'kite'), 'whoosh', 0.35); a(wt(19, 'kite'), 'cheer', 0.3, 0.2)
    a(wt(21, 'found'), 'stinger', 0.25); a(wt(21, 'cookie'), 'tick', 0.35)
    a(wt(22, 'looked'), 'stinger', 0.3); a(wt(22, 'me'), 'rumble', 0.45); a(wt(22, 'me'), 'whoosh', 0.35, 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
