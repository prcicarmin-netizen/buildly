"""Part two: Sandy in a jar, Mister Rush's lost New Year, the countdown together."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from llib import *

CCOL = [CLK, (70, 150, 240), (250, 170, 60), (120, 200, 110), (200, 110, 230)]


def pop_in(t, t0, d=0.3):
    return 0.0 if t < t0 else min(1.0, p_(t, t0, d))


def lair(t):
    return clock_room().copy()


@lru_cache(maxsize=2)
def big_jar(lid=True):
    c = Image.new('RGBA', (560, 720), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([30, 110, 530, 710], radius=90, fill=(200, 235, 255, 80), outline=(220, 245, 255, 235), width=12)
    d.rounded_rectangle([80, 170, 130, 620], radius=24, fill=(255, 255, 255, 110))
    if lid:
        paste(c, rrect(500, 110, 40, (210, 160, 60), bevel=26, spec=0.9), 280, 70)
    return c


def jar_sandy(w, t, x, yb, s, mood='flat', level=0.0, empty=True, lid=True, lid_q=0.0):
    draw_sandy(w, t, x, yb - 20 * s, 0.6 * s, mood, level=level, empty=empty, shadow=False, sway=False)
    put(w, big_jar(False), x, yb, s=s, shadow=False)
    if lid:
        put(w, rrect(500, 110, 40, (210, 160, 60), bevel=26, spec=0.9), x + 300 * lid_q * s, yb - 650 * s - 300 * lid_q * s, s=s, ang=40 * lid_q, shadow=False)


def S1(t):
    w = bg_town().copy()
    tla, tmr, tsh, tsa, tsy = wt(1, 'Last'), wt(1, 'Mister'), wt(1, 'shook'), wt(1, 'sand'), wt(1, 'Sandy')
    hx, hy = draw_rush(w, t, 520, GY, 0.85, 'shout', (12, 130))
    sx_, sy_ = 520 + 330, GY - 1550
    put(w, sandy('shock', 0.5, empty=t > tsy), sx_ + 30 * math.sin(t * 40), sy_, s=0.45, ang=180 + 25 * math.sin(t * 40), anchor='c', shadow=False)
    rnd = random.Random(1)
    if t < tsy + 0.5:
        for k in range(16):
            dt = (t + rnd.random()) % 1.0
            put(w, ellipse(22, 22, SAND, bevel=4), sx_ + rnd.uniform(-60, 60), sy_ + 150 + 1350 * dt * dt, shadow=False)
    put(w, ellipse(300, 60, SAND, bevel=20, spec=0.4), sx_, GY - 10, shadow=False)
    if t > tsh:
        big_word(w, 'Shake shake!', sx_, sy_ - 450, p_(t, tsh, 1.0), size=110, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(0, 810, 1900, 1.0), (tmr, 700, 1800, 1.1), (tsy, 800, 1700, 1.2), (BOUNDS[1], 800, 1700, 1.2)])
    img = cam(w, *c, shake=0.08 if t > tsh else 0, t=t)
    return vig(img, 0.3), {}


def S2(t): return sside(t, ls(2), 'flat', bg='town', pop=False, empty=True)


def S3(t):
    w = night_town().copy()
    tfo, ttr, tsa, tup, tto = wt(3, 'followed'), wt(3, 'trail'), wt(3, 'sand'), wt(3, 'up'), wt(3, 'tower')
    put(w, town_clock(59), 1150, GY - 50, s=1.0, shadow=False)
    for k in range(14):
        put(w, ellipse(40, 22, SAND, bevel=6, spec=0.5), 200 + k * 70, GY - 20 - (k > 9) * (k - 9) * 200, shadow=False)
    x = lerp(250, 900, ease_io(p_(t, tfo, tup - tfo)))
    hop = 0 if t < tup else 900 * ease_io(p_(t, tup, le(3) - tup + 0.3))
    draw_lily(w, t, x, GY, 0.8, 'determined', (8, 8), hop=hop + 20 * abs(math.sin(t * 7)))
    if t > ttr:
        big_word(w, 'Sand...', 500, GY - 1200, p_(t, ttr, 1.0), size=110, col=(255, 220, 140), rot=-5)
    c = camlerp(t, [(BOUNDS[2], 600, 2100, 1.1), (ttr, 700, 2200, 1.15), (tup, 900, 1900, 1.0), (tto, 1000, 1300, 1.0), (BOUNDS[3], 1000, 1200, 1.0)])
    return vig(cam(w, *c), 0.3), {}


def S4(t):
    w = lair(t)
    tin, tth, tri, tpi = wt(4, 'Inside'), wt(4, 'thousand'), wt(4, 'ringing'), wt(4, 'pigeons')
    ring = t > tri - 0.2
    for k in range(10):
        x = 120 + (k % 5) * 340
        y = GY - 40 - (k // 5) * 50
        put(w, alarm((int(t * 22 + k) % 2 + 1) if ring else 0, CCOL[k % 5]), x + (8 * math.sin(t * 80 + k) if ring else 0), y - (k // 5) * 400, s=0.5, shadow=False)
    draw_lily(w, t, 810, GY, 0.85, 'shock' if ring else 'happy', (150, 150) if ring else (8, 8))
    if t > tpi - 0.3:
        for k in range(3):
            px = 1150 + k * 160
            put(w, pigeon(int(t * 8) % 2), px, GY - 1300, s=0.5, shadow=False)
            head_clock(w, t, px, GY - 1300 - 260, 0.3, pop_in(t, tpi + 0.15 * k), ring=True, col=CCOL[k + 2])
    if ring:
        big_word(w, 'Brring brring brring!', 810, 1000, p_(t, tri, 1.2), size=100, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[3], 810, 2000, 1.0), (tri, 810, 1950, 1.0), (tpi, 1250, 1700, 1.3), (BOUNDS[4], 1250, 1700, 1.3)])
    return cam(w, *c, shake=0.1 if ring else 0, t=t), {}


def S5(t):
    w = lair(t)
    tsa, tem, tja = wt(5, 'Sandy'), wt(5, 'empty'), wt(5, 'jar')
    put(w, rrect(700, 80, 30, (160, 110, 70), bevel=20, spec=0.5), 1050, GY - 600, shadow=False)
    put(w, rrect(80, 560, 30, (140, 90, 60), bevel=20), 1050, GY - 20, shadow=False)
    jar_sandy(w, t, 1050, GY - 640, 0.9, 'flat')
    draw_lily(w, t, 420, GY, 0.9, 'sad' if t > tem else 'shock', (40, 40))
    if t > tja:
        big_word(w, 'Sandy!', 1050, GY - 1500, p_(t, tja, 1.0), size=130, col=(255, 255, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.0), (tsa, 1000, 2000, 1.3), (tem, 1050, 2050, 1.5), (BOUNDS[5], 1000, 2000, 1.4)])
    return gloom(cam(w, *c), 0.2), {}


def S6(t):
    w = lair(t)
    tmr, tsa, tlo, tph = wt(6, 'Mister'), wt(6, 'sat'), wt(6, 'looked'), wt(6, 'photo')
    sit = ease_out(p_(t, tsa, 0.5)) if t > tsa else 0
    put(w, rrect(420, 160, 40, (130, 80, 120), bevel=30, spec=0.5), 900, GY - 60, shadow=True)
    draw_rush(w, t, 900, GY + 380 * sit - 0, 0.85, 'soft' if t > tlo else 'frown', (12, 120 if t > tph - 0.3 else 12), shadow=False)
    if t > tph - 0.3:
        put(w, party_photo(), 1150, GY - 1450 + 380 * sit, s=0.7 * ease_out_back(p_(t, tph - 0.3, 0.3)), anchor='c', shadow=False)
    c = camlerp(t, [(BOUNDS[5], 810, 1900, 1.0), (tsa, 900, 1900, 1.0), (tph, 1000, 1600, 1.35), (BOUNDS[6], 1000, 1600, 1.4)])
    return vig(cam(w, *c), 0.35), {}


def flash(img, q=0.5):
    return Image.blend(desat(img, 0.6), Image.new('RGBA', img.size, (255, 230, 190, 255)), 0.18 * q)


def S7(t):
    w = night_town().copy()
    tli, tni, tne = wt(7, 'little'), wt(7, 'night'), wt(7, 'New')
    put(w, town_clock(50 + int(9 * p_(t, ls(7), le(7) - ls(7)))), 1300, GY - 50, s=0.75, shadow=False)
    folk_n(w, t, 650, GY, 1.1, 1, 'happy', hop=30 * abs(math.sin(t * 5)))
    put(w, ellipse(110, 110, (246, 206, 176), bevel=20), 650, 0, shadow=False) if False else None
    if t > tne:
        sparkles(w, 650, GY - 1300, p_(t, tne, 1.0), spread=300, seed=7, n=6)
        big_word(w, 'New Year!', 650, GY - 1500, p_(t, tne, 1.0), size=120, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.0), (tni, 810, 2050, 1.05), (BOUNDS[7], 800, 2050, 1.1)])
    return flash(vig(cam(w, *c), 0.4)), {}


def S8(t):
    w = night_town().copy()
    tmi, tbe, tfe, tas = wt(8, 'minute'), wt(8, 'before'), wt(8, 'fell'), wt(8, 'asleep')
    put(w, town_clock(59), 1300, GY - 50, s=0.75, shadow=False)
    lie = ease_io(p_(t, tfe, 0.6)) if t > tfe else 0
    spr = folk_spr(1, 'happy')
    put(w, spr, 650 + 150 * lie, GY - 60 * lie, s=1.1, ang=-80 * lie, shadow=False)
    if t > tas:
        for k in range(3):
            q = ((t - tas) * 0.6 + k * 0.33) % 1
            big_word(w, 'z', 750 + 140 * q + 60 * k, GY - 500 - 500 * q, 0.5, size=int(80 + 60 * q), col=(255, 255, 255), rot=-10)
    c = camlerp(t, [(BOUNDS[7], 800, 2050, 1.1), (tmi, 1200, 1500, 1.2), (tfe, 800, 2200, 1.2), (BOUNDS[8], 800, 2250, 1.3)])
    return flash(vig(cam(w, *c), 0.4)), {}


def S9(t):
    w = night_town().copy()
    tno, two, tmi, tal = wt(9, 'Nobody'), wt(9, 'woke'), wt(9, 'missed'), wt(9, 'all')
    for k in range(3):
        fireworks(w, 300 + 500 * k, 900, p_(t, tno - 0.6 + 0.35 * k, 1.3), seed=k + 3, size=1.2)
    spr = folk_spr(1, 'happy')
    put(w, spr, 800, GY - 60, s=1.1, ang=-80, shadow=False)
    if t > tmi:
        put(w, flipx(folk_spr(1, 'sad')), 800, GY, s=1.1, shadow=False) if False else None
    if t > two:
        big_word(w, 'Zzz...', 900, GY - 700, p_(t, two, 1.0), size=110, col=(255, 255, 255), rot=-8)
    c = camlerp(t, [(BOUNDS[8], 810, 1700, 1.0), (two, 810, 2100, 1.1), (BOUNDS[9], 810, 2150, 1.2)])
    return flash(vig(cam(w, *c), 0.4)), {}


def S10(t):
    w = lair(t)
    tno, twa, tbe, tmi = wt(10, 'nobody'), wt(10, 'waits'), wt(10, 'because'), wt(10, 'missing')
    put(w, rrect(420, 160, 40, (130, 80, 120), bevel=30, spec=0.5), 900, GY - 60, shadow=True)
    draw_rush(w, t, 900, GY + 380, 0.85, 'cry' if t > tmi else 'soft', (12, 12), shadow=False)
    if t > tmi:
        big_word(w, 'Sniff...', 1250, 1250, p_(t, tmi, 1.0), size=110, col=(200, 220, 255), rot=6)
    c = camlerp(t, [(BOUNDS[9], 900, 1700, 1.2), (BOUNDS[10], 900, 1550, 1.45)])
    return vig(gloom(cam(w, *c), 0.25), 0.4), {}


def S11(t):
    w = lair(t)
    tsa, tto, tws, tpr = wt(11, 'said'), wt(11, 'together'), wt(11, 'wake'), wt(11, 'Promise')
    put(w, rrect(420, 160, 40, (130, 80, 120), bevel=30, spec=0.5), 1050, GY - 60, shadow=True)
    draw_rush(w, t, 1050, GY + 380, 0.85, 'soft', (12, 12), shadow=False)
    draw_lily(w, t, 450, GY, 0.95, 'happy', (8, 120 if t > tto else 8))
    if t > tto:
        hearts(w, 750, GY - 1300, p_(t, tto, 1.4), n=4, seed=11)
    if t > tpr:
        big_word(w, 'Promise.', 450, GY - 1550, p_(t, tpr, 1.0), size=130, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[10], 750, 2000, 1.0), (tto, 650, 2000, 1.15), (tpr, 600, 1900, 1.2), (BOUNDS[11], 600, 1900, 1.2)])
    return cam(w, *c), {}


def S12(t):
    w = lair(t)
    tli, two, tno, tpr = wt(12, 'lip'), wt(12, 'wobbled'), wt(12, 'nobody'), wt(12, 'promised')
    put(w, rrect(420, 160, 40, (130, 80, 120), bevel=30, spec=0.5), 900, GY - 60, shadow=True)
    hx, hy = draw_rush(w, t, 900, GY + 380, 0.85, 'cry' if t < tpr else 'smile', (12, 12), shadow=False, ang=1.5 * math.sin(t * 20) if two < t < tpr else 0)
    if t > tpr:
        hearts(w, 900, hy - 300, p_(t, tpr, 1.4), n=5, seed=12)
    c = camlerp(t, [(BOUNDS[11], 900, 1700, 1.2), (tli, 900, hy + 250, 1.6), (BOUNDS[12], 900, hy + 250, 1.65)])
    return vig(cam(w, *c), 0.3), {}


def S13(t):
    w = lair(t)
    top, tja, tpo, tsa, tsy = wt(13, 'opened'), wt(13, 'jar'), wt(13, 'poured'), wt(13, 'sand'), wt(13, 'Sandy')
    put(w, rrect(700, 80, 30, (160, 110, 70), bevel=20, spec=0.5), 1050, GY - 600, shadow=False)
    put(w, rrect(80, 560, 30, (140, 90, 60), bevel=20), 1050, GY - 20, shadow=False)
    lvl = 0.0 if t < tpo else min(1.0, p_(t, tpo, 1.5))
    jar_sandy(w, t, 1050, GY - 640, 0.9, 'cheer' if t > tsy else 'flat', level=lvl, empty=t < tpo + 0.3, lid_q=ease_out(p_(t, top, 0.5)))
    draw_rush(w, t, 450, GY, 0.85, 'smile', (12, 110 if t > tpo - 0.3 else 12))
    if t > tpo:
        put(w, rrect(240, 160, 50, (150, 120, 90), bevel=24, spec=0.6), 820, GY - 1500, s=0.9, ang=-30, shadow=False)
        rnd = random.Random(13)
        for k in range(14):
            dt = (t + rnd.random()) % 0.6
            put(w, ellipse(20, 20, SAND, bevel=4), 900 + rnd.uniform(-20, 20) + 200 * dt, GY - 1420 + 900 * dt, shadow=False)
    if t > tsy:
        sparkles(w, 1050, GY - 1100, p_(t, tsy, 1.0), spread=300, seed=13, n=7)
    c = camlerp(t, [(BOUNDS[12], 810, 1900, 1.0), (tja, 900, 1800, 1.1), (tpo, 950, 1800, 1.2), (BOUNDS[13], 1000, 1900, 1.25)])
    return cam(w, *c), {}


def S14(t): return sside(t, ls(14), 'cheer', bg='lair', level=0.1)


def S15(t):
    w = night_town().copy()
    tti, tto, tbi, tst = wt(15, 'Tick'), wt(15, 'tock'), wt(15, 'big'), wt(15, 'started')
    mins = 59 if t < tst else 59
    put(w, town_clock(mins), 810, GY - 50, s=1.05, shadow=False)
    for k, (tt, nm) in enumerate(((tti, 'Tick'), (tto, 'Tock'))):
        if t > tt:
            big_word(w, nm, 450 + 720 * k, 900 + 80 * k, p_(t, tt, 0.9), size=140, col=(255, 230, 90), rot=-8 + 16 * k)
    if t > tst:
        sparkles(w, 810, 1350, p_(t, tst, 1.0), spread=300, seed=15, n=8)
    c = camlerp(t, [(BOUNDS[14], 810, 1300, 1.3), (tbi, 810, 1400, 1.1), (BOUNDS[15], 810, 1500, 1.0)])
    return vig(cam(w, *c), 0.3), {}


TOWNIES = [(180, 'mom'), (420, 'grandma'), (1200, 'baker'), (1450, 'teacher')]


def S16(t):
    w = night_town().copy()
    twh, tbl, tco, two = wt(16, 'whole'), wt(16, 'blankets'), wt(16, 'cocoa'), wt(16, 'together')
    put(w, town_clock(59), 810, GY - 1300, s=0.5, shadow=False)
    for k, (x, kind) in enumerate(TOWNIES):
        q = ease_out(p_(t, twh + 0.2 * k, 0.6))
        xx = lerp(-300 if x < 810 else 1900, x, q)
        folk_n(w, t, xx, GY, 0.68, kind, 'happy')
        if t > tbl:
            put(w, blanket(((120, 180, 240), (240, 150, 180), (150, 210, 140), (250, 200, 100))[k]), xx, GY - 350, s=0.45 * ease_out_back(p_(t, tbl + 0.1 * k, 0.3)), shadow=False)
        if t > tco:
            put(w, mug(), xx + 120, GY - 700, s=0.45 * ease_out_back(p_(t, tco + 0.1 * k, 0.3)), shadow=False)
    draw_rush(w, t, 810, GY, 0.68, 'smile', (12, 12), watch=True, hand=0)
    draw_lily(w, t, 620, GY, 0.55, 'happy', (8, 8))
    if t > two:
        hearts(w, 810, GY - 1700, p_(t, two, 1.4), n=5, seed=16)
    c = camlerp(t, [(BOUNDS[15], 810, 2000, 1.0), (tco, 810, 2050, 1.0), (BOUNDS[16], 810, 2000, 1.0)])
    return cam(w, *c), {}


def S17(t):
    w = night_town().copy()
    tey, the, tha, tsq = wt(17, 'eyes'), wt(17, 'heavy'), wt(17, 'hand'), wt(17, 'squeeze')
    face = 'sleepy' if the < t < tsq + 0.3 else 'smile'
    hx, hy = draw_rush(w, t, 1000, GY, 0.85, face, (12, 40 if t > tha else 12), ang=-3 * p_(t, the, 0.8) if t < tsq else 0)
    draw_lily(w, t, 450, GY, 0.85, 'happy', (8, 60 if t > tha else 8))
    if the < t < tsq + 0.3:
        big_word(w, 'Yaaawn...', 1000, hy - 300, p_(t, the, 1.0), size=110, col=(255, 255, 255), rot=6)
    if t > tsq:
        hearts(w, 720, GY - 900, p_(t, tsq, 1.2), n=4, seed=17)
        big_word(w, 'Squeeze!', 600, GY - 1400, p_(t, tsq, 1.0), size=110, col=(255, 200, 220), rot=-6)
    c = camlerp(t, [(BOUNDS[16], 810, 2000, 1.0), (the, 1000, hy + 300, 1.4), (tha, 750, 2000, 1.15), (BOUNDS[17], 750, 2000, 1.15)])
    return cam(w, *c), {}


def S18(t):
    w = night_town().copy()
    nums = [(wt(18, 'Ten'), 'Ten!'), (wt(18, 'nine'), 'Nine!'), (wt(18, 'eight'), 'Eight!')]
    tco = wt(18, 'counted')
    put(w, town_clock(59), 810, GY - 1250, s=0.5, shadow=False)
    for k, (x, kind) in enumerate(TOWNIES):
        folk_n(w, t, x, GY, 0.62, kind, 'laugh' if t > tco else 'happy', hop=40 * abs(math.sin(t * 5 + k)) if t > tco else 0)
    draw_rush(w, t, 900, GY, 0.68, 'laugh', (120, 120), hand=0)
    draw_lily(w, t, 660, GY, 0.55, 'happy', (150, 150))
    for k, (tt, nm) in enumerate(nums):
        if tt < t < (nums[k + 1][0] if k < 2 else le(18) + 0.5):
            big_word(w, nm, 810, 900, p_(t, tt, 0.6), size=220, col=(255, 230, 90), rot=-6 + 6 * k)
    c = camlerp(t, [(BOUNDS[17], 810, 1900, 1.0), (BOUNDS[18], 810, 1900, 1.0)])
    return cam(w, *c), {}


def S19(t):
    w = night_town().copy()
    tmi, tst, tbo, tfi = wt(19, 'midnight'), wt(19, 'stopwatch'), wt(19, 'boom'), wt(19, 'fireworks')
    put(w, town_clock(60 if t > tmi else 59, lit=t > tmi), 810, GY - 1250, s=0.5, shadow=False)
    for k, (x, kind) in enumerate(TOWNIES):
        folk_n(w, t, x, GY, 0.62, kind, 'laugh' if t > tbo else 'happy', hop=60 * abs(math.sin(t * 6 + k)) if t > tbo else 0)
    draw_rush(w, t, 900, GY, 0.68, 'laugh' if t > tbo else 'shock', (150, 150) if t > tbo else (12, 12), watch=t < tbo, hand=0)
    draw_lily(w, t, 660, GY, 0.55, 'happy', (150, 150))
    if t > tbo:
        poof(w, 870, GY - 780, p_(t, tbo, 0.6), size=1.3, seed=19)
        for k in range(6):
            fireworks(w, 200 + 250 * k, 1100 - 200 * (k % 2), p_(t, tbo + 0.25 * k, 1.3), seed=k, size=1.4)
            if t > tbo + 1.4:
                fireworks(w, 300 + 220 * k, 900, p_(t, tbo + 1.4 + 0.2 * k, 1.3), seed=k + 10, size=1.2)
    if t > tfi:
        big_word(w, 'Happy New Year!', 810, 600, p_(t, tfi, 1.2), size=120, col=(255, 230, 90), rot=-4)
    c = camlerp(t, [(BOUNDS[18], 810, 1900, 1.0), (tst, 870, 2000, 1.25), (tbo, 810, 1600, 1.0), (BOUNDS[19], 810, 1500, 1.0)])
    return cam(w, *c, shake=0.15 if 0 < t - tbo < 0.4 else 0, t=t), ({'confetti': tbo} if t > tbo else {})


def S20(t): return sside(t, ls(20), 'cheer', bg='nightt', level=0.5)


def S21(t):
    w = bg_town().copy()
    tru, tco, tna, tca = wt(21, 'runs'), wt(21, 'countdown'), wt(21, 'naps'), wt(21, 'case')
    put(w, rrect(700, 220, 40, (90, 170, 230), bevel=30, spec=0.6), 810, 900, shadow=False)
    big_word(w, 'Countdown Club', 810, 900, 0.5, size=80, col=(255, 255, 255), rot=0)
    nap = t > tna
    if not nap:
        draw_rush(w, t, 810, GY, 0.85, 'smile', (12, 120), hand=0)
    else:
        put(w, rrect(900, 200, 50, (130, 80, 120), bevel=30, spec=0.5), 810, GY - 60, shadow=True)
        put(w, rush('sleepy', (12, 12)), 820, GY - 260, s=0.7, ang=-86, shadow=False)
        put(w, blanket(), 760, GY - 320, s=0.9, shadow=False)
        for k in range(3):
            q = ((t - tna) * 0.6 + k * 0.33) % 1
            big_word(w, 'z', 1100 + 100 * q + 50 * k, GY - 700 - 400 * q, 0.5, size=int(80 + 50 * q), col=(255, 255, 255), rot=-10)
    draw_sandy(w, t, 1350, GY, 0.45, 'cheer', level=0.5)
    if t > tca:
        big_word(w, 'Just in case!', 700, 1300, p_(t, tca, 1.0), size=110, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[20], 810, 1700, 1.0), (tna, 900, 2200, 1.15), (BOUNDS[21], 900, 2200, 1.15)])
    return cam(w, *c), {}


def S22(t):
    w = bg_home().copy()
    tba, tbr, twa, tbo = wt(22, 'baby'), wt(22, 'brother'), wt(22, 'waited'), wt(22, 'bottle')
    folk_n(w, t, 1050, GY, 1.6, 'baby', 'happy')
    put(w, rrect(90, 200, 40, (240, 245, 255), bevel=24, spec=0.8), 1450, GY - 400, shadow=False)
    put(w, rrect(70, 70, 30, (255, 180, 200), bevel=16, spec=0.8), 1450, GY - 530, shadow=False)
    draw_lily(w, t, 420, GY, 0.95, 'happy', (8, 8))
    if t > tbo:
        big_word(w, 'Uh oh...', 1050, GY - 1300, p_(t, tbo, 1.0), size=110, col=(255, 255, 255), rot=-5)
    c = camlerp(t, [(BOUNDS[21], 810, 2000, 1.0), (tba, 1000, 2250, 1.2), (BOUNDS[22], 1050, 2250, 1.3)])
    return cam(w, *c), {}


def S23(t):
    w = bg_home().copy()
    tal, tcl, tre, tro = wt(23, 'alarm'), wt(23, 'clock'), wt(23, 'real'), wt(23, 'rooster')
    hx, hy = folk_n(w, t, 900, GY, 1.6, 'baby', 'happy')
    if t > tro - 0.2:
        q = ease_out_back(p_(t, tro - 0.2, 0.35))
        put(w, rooster(), 900, hy + 80, s=1.5 * q, ang=6 * math.sin(t * 12), shadow=False)
        poof(w, 900, hy - 100, p_(t, tro - 0.2, 0.5), size=0.9, seed=23)
    if t > tro + 0.3:
        big_word(w, 'Cock-a-doodle-doo!', 810, 900, p_(t, tro + 0.3, 1.0), size=95, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[22], 900, 2100, 1.1), (tro, 900, 1750, 1.15), (BOUNDS[23], 900, 1750, 1.15)])
    fx = {'black': 1.0} if t >= BOUNDS[23] - 0.1 else {}
    return cam(w, *c, shake=0.12 if 0 < t - tro - 0.3 < 0.5 else 0, t=t), fx


def CARD(t): return lcard(t, bg='nightt')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'shook'), 'rumble', 0.35); a(wt(1, 'Sandy'), 'rolling', 0.3)
    a(ls(2), 'trombone', 0.3, 0.2)
    for i in (14, 20):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1)
    a(wt(3, 'trail'), 'sparkle', 0.25); a(wt(3, 'up'), 'whoosh', 0.35)
    a(wt(4, 'ringing') - 0.2, 'tickle', 0.45); a(wt(4, 'pigeons'), 'pop', 0.3); a(wt(4, 'pigeons'), 'pop', 0.3, 0.15)
    a(wt(5, 'jar'), 'stinger', 0.3)
    a(wt(6, 'sat'), 'pop', 0.25); a(wt(6, 'photo'), 'sparkle', 0.3)
    a(wt(7, 'New'), 'sparkle', 0.35)
    a(wt(8, 'fell'), 'whoosh', 0.25); a(wt(8, 'asleep'), 'tick', 0.25)
    a(wt(9, 'Nobody') - 0.6, 'boom', 0.25); a(wt(9, 'Nobody') - 0.25, 'boom', 0.2); a(wt(9, 'missed'), 'trombone', 0.2)
    a(wt(11, 'Promise'), 'sparkle', 0.4)
    a(wt(12, 'promised'), 'sparkle', 0.35)
    a(wt(13, 'opened'), 'pop', 0.4); a(wt(13, 'poured'), 'rolling', 0.3); a(wt(13, 'Sandy'), 'sparkle', 0.45)
    a(wt(15, 'Tick'), 'tick', 0.5); a(wt(15, 'tock'), 'tick', 0.5); a(wt(15, 'started'), 'sparkle', 0.4)
    a(wt(16, 'blankets'), 'pop', 0.3); a(wt(16, 'cocoa'), 'pop', 0.3); a(wt(16, 'together'), 'cheer', 0.25)
    a(wt(17, 'heavy'), 'wind', 0.2); a(wt(17, 'squeeze'), 'sparkle', 0.4)
    a(wt(18, 'Ten'), 'tick', 0.45); a(wt(18, 'nine'), 'tick', 0.45); a(wt(18, 'eight'), 'tick', 0.45); a(wt(18, 'counted'), 'cheer', 0.3)
    a(wt(19, 'boom'), 'boom', 0.55); a(wt(19, 'boom'), 'poof', 0.4); a(wt(19, 'fireworks'), 'cheer', 0.45)
    for k in range(5):
        a(wt(19, 'boom') + 0.3 + 0.3 * k, 'pop', 0.35)
    a(wt(21, 'naps'), 'pop', 0.3); a(wt(21, 'case'), 'sparkle', 0.3)
    a(wt(22, 'bottle'), 'stinger', 0.3)
    a(wt(23, 'rooster') - 0.2, 'poof', 0.45); a(wt(23, 'rooster') + 0.3, 'trombone', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
