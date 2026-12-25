"""Part one: when you get surprised, your hair shoots fireworks."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from elib import *


def S1(t):
    w = snowy(t)
    tsu, tha, tfi = wt(1, 'surprised'), wt(1, 'hair'), wt(1, 'fireworks')
    put(w, snow_tree(1), 1180, GY, s=2.2)
    # a clump of snow drops from the tree onto Ella's head
    if t < tsu:
        y = lerp(1300, GY - ELLA_TOP * 0.9 - 50, ease_in(p_(t, tsu - 0.45, 0.45)))
        put(w, ellipse(200, 140, (250, 252, 255), bevel=50, spec=0.4), 760 + 0 * y, y, s=1.0, shadow=False, anchor='c')
    face = 'shock' if t > tsu else 'happy'
    hx, hy = draw_ella(w, t, 760, GY, 0.9, face, (150, 150) if t > tfi else ((40, 40) if t > tsu else (8, 8)))
    if t > tsu:
        poof(w, hx, hy + 40, p_(t, tsu, 0.5), size=0.5, seed=1)
    fw_at(w, t, hx, hy + 30, tfi - 0.15, size=1.4, cycles=3, per=0.8, n=4, seed=2)
    c = camlerp(t, [(0, 810, 2050, 1.1), (tsu, 760, 1950, 1.25), (tfi, 760, 1700, 1.0), (BOUNDS[1], 760, 1650, 1.0)])
    return cam(w, *c, shake=0.15 if 0 < t - tfi < 0.3 else 0, t=t), {}


def S2(t):
    w = snowy(t)
    te, tr, tti, tpr = wt(2, 'Ella'), wt(2, 'Ribbon'), wt(2, 'tiniest'), wt(2, 'present')
    wave = (150 + 22 * math.sin(t * 10)) if te - 0.3 <= t < tr - 0.2 else 8
    draw_ella(w, t, 560, GY, 1.0, 'happy', (8, wave))
    put(w, rrect(380, 500, 90, (240, 246, 255), bevel=70, spec=0.3), 1150, GY + 20, s=1, shadow=True)
    if t > tr - 0.35:
        hop = drop_in(t, tr, 0.35, 1500)
        lid = 90 * boing(t, tpr) if t > tpr else 0
        draw_rib(w, t, 1150, GY - 480, 0.6, 'cheer' if t > tr + 0.2 else 'shock', lid=lid, hop=hop, shadow=False)
        poof(w, 1150, GY - 540, p_(t, tr, 0.5), size=0.5, seed=2)
    c = camlerp(t, [(BOUNDS[1], 660, 1980, 1.15), (tr - 0.3, 700, 1980, 1.2), (tr + 0.2, 900, 2100, 1.3), (tti, 1130, 2160, 1.9), (BOUNDS[2], 1140, 2160, 1.9)])
    return cam(w, *c), {}


def S3(t): return rside(t, ls(3), 'cheer')


def S4(t):
    w = bg_kitchen().copy()
    top, tfr, tca, tju = wt(4, 'opened'), wt(4, 'fridge'), wt(4, 'cat'), wt(4, 'jumped')
    tp = [wt(4, 'pop', k) for k in range(3)]
    opened = t > top + 0.1
    put(w, fridge(opened), 1150, GY, s=1.1)
    if not opened:
        pass
    else:
        put(w, fridge_door(), 1150 - 330 * 1.1 - 60, GY, s=1.1, sx=0.6)
    # the cat leaps out at Dad
    if t > tca - 0.1:
        u = ease_out(p_(t, tca - 0.1, 0.6))
        cx = lerp(1150, 720, u); cy = lerp(GY - 800, GY - 1250, math.sin(u * math.pi * 0.9))
        put(w, cat_nt(), cx, cy, s=0.9, ang=20 * (1 - u), shadow=False)
    face = 'shock' if t > tca else 'happy'
    hx, hy = folk_f(w, t, 560, GY, 0.95, 'dad', face)
    for k in range(3):
        fw_at(w, t, hx, hy + 30, tp[k] - 0.12, size=1.1, cycles=1, n=2, spread=200, seed=10 + k)
        big_word(w, 'POP!', 420 + k * 240, 900 + (k % 2) * 140, p_(t, tp[k], 0.6), size=140, col=FW_COLS[k], rot=(k - 1) * 9)
    c = camlerp(t, [(BOUNDS[3], 900, 2000, 1.1), (top, 1000, 2000, 1.15), (tca, 800, 1900, 1.05), (tp[0], 700, 1600, 1.0), (BOUNDS[4], 700, 1600, 1.0)])
    return cam(w, *c, shake=0.15 if 0 < t - tca < 0.25 else 0, t=t), {}


@lru_cache(maxsize=1)
def cat_nt():
    c = cat_spr().copy()
    return c


def S5(t):
    w = bg_class().copy()
    tfo, tfr, tco, tfi, tsp, too = wt(5, 'found'), wt(5, 'frog'), wt(5, 'coffee'), wt(5, 'fireworks'), wt(5, 'spelled'), wt(5, 'oops')
    face = 'shock' if t > tfr else 'happy'
    hx, hy = folk_f(w, t, 900, GY, 0.95, 'teacher', face)
    put(w, mug(), 1250, GY - 640, s=0.8, shadow=False)
    if t > tfr - 0.2:
        u = ease_out(p_(t, tfr - 0.2, 0.5))
        put(w, frog(), 1220, GY - 860 - 260 * math.sin(u * math.pi * 0.7), s=0.7 * (0.3 + 0.7 * u), shadow=False)
    fw_at(w, t, hx, hy + 30, tfi - 0.15, size=1.2, cycles=2, per=0.9, n=3, seed=20)
    big_word(w, 'OOPS', 810, 700, p_(t, too, 1.4), size=260, col=(255, 214, 60), rot=-4)
    if t > too:
        sparkles(w, 810, 700, p_(t, too, 1.2), spread=420, seed=21, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[4], 1000, 2000, 1.2), (tfr, 1100, 2000, 1.4), (tfi, 900, 1600, 1.0), (too, 810, 1300, 1.0), (BOUNDS[5], 810, 1300, 1.0)])
    return cam(w, *c), {}


def S6(t):
    w = bg_home().copy()
    tlo, tmi, tgl, tsu, taf = wt(6, 'looked'), wt(6, 'mirror'), wt(6, 'glasses'), wt(6, 'surprised'), wt(6, 'afternoon')
    put(w, mirror_spr(), 1180, GY - 300, s=1.4)
    spr = grandpa_bare('shock' if t > tsu else 'happy')
    put(w, flipx(spr).resize((spr.size[0] // 2, spr.size[1] // 2)), 1180, GY - 600, s=1.0, shadow=False, alpha=0.75)
    hx, hy = folk_f(w, t, 560, GY, 0.95, 'grandpa', 'shock' if t > tsu else 'happy', flip=False)
    if t > tgl - 0.1:
        put(w, glasses_spr(), 300, GY - 30, s=1.0, shadow=False)
        qmark(w, 560, hy - 120, 0.8, p_(t, tgl, 0.4) * (1 - p_(t, tsu, 0.2)))
    fw_at(w, t, hx, hy + 30, tsu - 0.1, size=1.2, cycles=4, per=0.8, n=3, seed=30)
    fx = {}
    img = None
    c = camlerp(t, [(BOUNDS[5], 810, 2000, 1.05), (tmi, 1000, 2000, 1.15), (tgl, 450, 2400, 1.3), (tsu, 700, 1800, 1.0), (BOUNDS[6], 700, 1800, 1.0)])
    img = cam(w, *c)
    if t > taf - 0.2:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 140, 80, 255)), 0.3 * p_(t, taf - 0.2, 0.8))
        paste_caption(img, '...still going', 90, (255, 255, 255), 1500, ease_out_back(p_(t, taf, 0.35)))
    return img, fx


def S7(t):
    w = snowy(t)
    tba, tpl, tpe, tli, tst = wt(7, 'baby'), wt(7, 'played'), wt(7, 'peekaboo'), wt(7, 'lit'), wt(7, 'street')
    put(w, stroller(), 980, GY, s=1.0)
    by = GY - 330
    put(w, baby('happy'), 980, by, s=0.8, shadow=False)
    hide = tpl - 0.1 < t < tpe + 0.25
    hx, hy = draw_ella(w, t, 520, GY, 0.85, 'happy' if not hide else 'giggle', (150, 150) if hide else (40, 40))
    fw_at(w, t, 980, by - 330, tpe + 0.3, size=1.0, cycles=1, n=2, seed=40)
    if t > tli:
        for k in range(6):
            fw_at(w, t, 150 + k * 270, 1300 + (k % 2) * 150, tli + k * 0.12, size=1.0, cycles=2, per=1.0, n=2, seed=41 + k)
    c = camlerp(t, [(BOUNDS[6], 800, 2050, 1.15), (tpe, 900, 2250, 1.3), (tli, 810, 1700, 1.0), (BOUNDS[7], 810, 1600, 1.0)])
    img = cam(w, *c)
    return img, ({'confetti': tli} if t > tli else {})


def S8(t): return rside(t, ls(8), 'cheer')


def S9(t):
    w = snowy(t)
    tch, tmo, tkn, tdo = wt(9, 'Christmas'), wt(9, 'morning'), wt(9, 'knocked'), wt(9, 'door')
    put(w, xmas_tree(), 810, GY - 40, s=0.9)
    draw_ella(w, t, 1250, GY, 0.7, 'shock' if t > tkn else 'happy', (40, 40) if t > tkn else (8, 8))
    draw_rib(w, t, 1450, GY, 0.4, 'shock' if t > tkn else 'happy')
    for k in range(3):
        big_word(w, 'KNOCK', 400 + k * 140, 1500 + k * 260, p_(t, tkn + k * 0.22, 0.8), size=120, col=(255, 255, 255), rot=(k - 1) * 8)
    c = camlerp(t, [(BOUNDS[8], 810, 1700, 1.0), (tkn, 900, 2000, 1.05), (BOUNDS[9], 900, 2050, 1.1)])
    return gloom(cam(w, *c), 0.25 * p_(t, tkn, 0.6)), {}


def S10(t):
    w = snowy(None)
    tms, tbi, tba, tha, tsu = wt(10, 'Mister'), wt(10, 'binoculars'), wt(10, 'bathtub'), wt(10, 'hated'), wt(10, 'surprises')
    x = lerp(1900, 810, ease_out(p_(t, ls(10) - 0.2, 0.9)))
    up = tbi - 0.1 < t < tha - 0.1
    draw_peek(w, t, x, GY, 1.0, 'frown' if not (tha < t) else 'talk', (12, 12), bino='eyes' if up else 'chest')
    if up:
        # the binoculars puff up to bathtub size
        g = 1.0 + 0.9 * ease_out_back(p_(t, tba - 0.15, 0.4))
        put(w, binoculars(520), x, GY - PK_HEAD * 1.0 + 300 * (g - 1), s=g, shadow=False, anchor='c')
    hx, hy = peek_head(x, GY, 1.0)
    if t > tba:
        put(w, rrect(700, 260, 120, (250, 250, 255), bevel=60, spec=0.8), 300, GY + 20, s=0.0001 + 0.6 * ease_out_back(p_(t, tba, 0.35)), shadow=False)
    c = camlerp(t, [(BOUNDS[9], 810, 2100, 1.0), (tms + 0.3, 810, 1900, 1.0), (tbi, 810, hy + 250, 1.5), (tba, 810, hy + 250, 1.2), (tha - 0.1, 810, hy + 120, 1.7), (BOUNDS[10], 810, hy + 100, 2.0)])
    return gloom(vig(cam(w, *c, lift=0.0, shake=0.15 if 0 < t - tms < 0.25 else 0, t=t), 0.3), 0.35), {}


def S11(t):
    w = snowy(t)
    tpe, tpr, tsh = wt(11, 'peeked'), wt(11, 'present'), wt(11, 'shouted')
    tso, ttr, tsw, tdo = wt(11, 'Socks'), wt(11, 'train'), wt(11, 'sweater'), wt(11, 'dog')
    cols = ((90, 170, 250), (130, 220, 110), (255, 150, 60))
    owners = (('mom', 330), (1, 810), ('dog', 1290))
    for k, (kd, x) in enumerate(owners):
        tk = (tso, ttr, tsw)[k]
        folk_f(w, t, x, GY, 0.55 if kd != 'dog' else 0.5, kd, 'sad' if t > tk else 'happy')
        put(w, gift(cols[k]), x + 150, GY, s=0.8)
    # Peek walks behind the presents, peeking with binoculars
    xs = [(tpe, 330), (tso, 330), (ttr, 810), (tsw, 1290)]
    px = 330
    for (ta, xa), (tb, xb) in zip(xs, xs[1:]):
        if t > ta:
            px = lerp(xa, xb, ease_io(p_(t, ta + 0.2, max(0.2, tb - ta - 0.3))))
    put(w, peek('frown', (12, 12), 'eyes'), px + 150, GY - 140, s=0.55, shadow=False)
    for k, (wd, tw) in enumerate((('SOCKS!', tso), ('TRAIN!', ttr), ('SWEATER!', tsw))):
        big_word(w, wd, owners[k][1] + 80, 1500 - k * 60, p_(t, tw, 0.8), size=120, col=(255, 255, 255), rot=(k - 1) * 6)
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.0), (tso, 500, 2150, 1.3), (ttr, 860, 2150, 1.3), (tsw, 1200, 2150, 1.3), (BOUNDS[11], 1200, 2150, 1.35)])
    return gloom(cam(w, *c), 0.2), {}


def S12(t): return rside(t, ls(12), 'sad', pop=False)


def S13(t):
    w = snowy(None)
    tpe, tpr, tya, tbo = wt(13, 'peeked'), wt(13, 'present'), wt(13, 'yawned'), wt(13, 'box')
    hx, hy = draw_ella(w, t, 420, GY, 0.8, 'happy' if t < tya else 'sad', (40, 40))
    put(w, plain_box((230, 60, 70), 420), 830, GY, s=0.9)
    up = tpe < t < tya - 0.1
    face = 'yawn' if tya - 0.1 < t < tbo else 'frown'
    draw_peek(w, t, 1250, GY, 0.85, face, (12, 12), bino='eyes' if up else 'chest')
    big_word(w, 'just a box', 1000, 1100, p_(t, tbo, 0.9), size=110, col=(200, 204, 215), rot=-3)
    c = camlerp(t, [(BOUNDS[12], 900, 2050, 1.0), (tpe, 1050, 1750, 1.2), (tya, 1250, 1620, 1.35), (tbo, 800, 2000, 1.05), (BOUNDS[13], 800, 2000, 1.05)])
    return desat(cam(w, *c), 0.25), {}


def S14(t):
    w = snowy(None)
    tin, tbo = wt(14, 'inside'), wt(14, 'box')
    ta = [wt(14, 'another', k) for k in range(3)]
    draw_ella(w, t, 330, GY, 0.75, 'shock' if t > ta[0] else 'happy', (40, 40) if t > ta[0] else (60, 60))
    # each box pops out of the one before and lands on a growing stack
    put(w, plain_box((230, 60, 70), 420, True), 850, GY, s=0.9)
    cols = ((90, 170, 250), (130, 220, 110), (200, 130, 255))
    sizes = (330, 250, 180)
    yb = GY - 420 * 0.9 * 0.8
    for k in range(3):
        tk = (ta[0] - 0.15, ta[1] - 0.15, ta[2] - 0.15)[k]
        if t < tk:
            break
        u = ease_out_back(p_(t, tk, 0.35))
        hop = 250 * math.sin(p_(t, tk, 0.35) * math.pi)
        put(w, plain_box(cols[k], sizes[k], k < 2 and t > (ta[k + 1] - 0.15 if k < 2 else 99)), 850, yb - hop, s=0.9 * (0.4 + 0.6 * u))
        poof(w, 850, yb, p_(t, tk, 0.4), size=0.3, seed=k)
        yb -= sizes[k] * 0.9 * 0.8
    c = camlerp(t, [(BOUNDS[13], 700, 2100, 1.1), (ta[0], 800, 2000, 1.1), (ta[2], 820, 1750, 1.0), (BOUNDS[14], 820, 1700, 1.0)])
    return cam(w, *c), {}


def S15(t):
    w = snowy(None)
    tla, tno, tgr, tgo = wt(15, 'last'), wt(15, 'note'), wt(15, 'Grandma'), wt(15, 'Gotcha')
    put(w, plain_box((200, 130, 255), 260, True), 810, GY, s=1.6)
    if t > tno - 0.2:
        u = ease_out_back(p_(t, tno - 0.2, 0.4))
        put(w, note_card(), 810, GY - 460 - 300 * u, s=0.4 + 0.9 * u, ang=4 * math.sin(t * 2), shadow=False)
    if t > tgr - 0.3:
        gx = lerp(1900, 1360, ease_out(p_(t, tgr - 0.3, 0.5)))
        folk_f(w, t, gx, GY, 0.75, 'grandma', 'happy')
    big_word(w, 'GOTCHA!', 810, 1200, p_(t, tgo, 1.0), size=200, col=(255, 90, 120), rot=-6)
    c = camlerp(t, [(BOUNDS[14], 810, 2300, 1.4), (tno, 810, 1950, 1.5), (tgr, 1000, 2000, 1.1), (BOUNDS[15], 1000, 1900, 1.05)])
    return cam(w, *c), {}


def S16(t):
    w = snowy(t)
    tha, tbo, tfi, tev = wt(16, 'hair'), wt(16, 'boom'), wt(16, 'Fireworks'), wt(16, 'everywhere')
    hx, hy = draw_ella(w, t, 810, GY, 0.95, 'shock' if t < tbo + 0.4 else 'giggle', (150, 150) if t > tbo else (40, 40))
    draw_rib(w, t, 1300, GY, 0.45, 'cheer' if t > tbo else 'shock')
    fw_at(w, t, hx, hy + 30, tbo - 0.12, size=2.0, cycles=4, per=0.8, n=4, spread=420, seed=50)
    if t > tev:
        for k in range(5):
            fw_at(w, t, 200 + k * 300, 900 + (k % 2) * 200, tev + k * 0.1, size=1.1, cycles=2, per=0.9, n=2, seed=60 + k)
    big_word(w, 'BOOM!', 810, 600, p_(t, tbo, 0.9), size=240, col=(255, 214, 60), rot=5)
    c = camlerp(t, [(BOUNDS[15], 810, 2200, 1.3), (tbo, 810, 1800, 1.0), (BOUNDS[16], 810, 1700, 1.0)])
    return cam(w, *c, shake=0.3 if 0 < t - tbo < 0.35 else 0, t=t), ({'flash': 0.5 * (1 - p_(t, tbo, 0.25))} if t > tbo else {})


def S17(t): return rside(t, ls(17), 'cheer')


def S18(t):
    w = snowy(t)
    tla, tha, tof, tto = wt(18, 'laughed'), wt(18, 'hair'), wt(18, 'off'), wt(18, 'too')
    kinds = [('baker', 0.55), ('mayor', 0.55), ('dad', 0.55), ('grandma', 0.55), (0, 0.5), ('teacher', 0.55), (1, 0.5)]
    for k, (kd, s) in enumerate(kinds):
        x = 140 + k * 225
        t0 = tof + k * 0.1
        folk_f(w, t, x, GY, s, kd, 'happy', fw=t0, seed=70 + k, fsize=0.9, cycles=2)
    c = camlerp(t, [(BOUNDS[17], 810, 2200, 1.1), (tof, 810, 1800, 1.0), (BOUNDS[18], 810, 1750, 1.0)])
    return cam(w, *c), ({'confetti': tof} if t > tof else {})


def S19(t):
    w = snowy(t)
    tre, tfi, tno, tsu, tev = wt(19, 'red'), wt(19, 'Fine'), wt(19, 'nobody'), wt(19, 'surprised'), wt(19, 'ever')
    draw_peek(w, t, 810, GY, 0.95, 'talk' if tfi < t < tev + 0.3 else 'frown', (12, 60), point=t > tno, red=ease_io(p_(t, tre - 0.1, 0.6)))
    draw_rib(w, t, 250, GY, 0.5, 'shock' if t > tno else 'happy')
    hx, hy = peek_head(810, GY, 0.95)
    c = camlerp(t, [(BOUNDS[18], 810, 2100, 1.0), (tre, 810, hy + 250, 1.6), (tno - 0.1, 810, hy + 250, 1.65), (tno + 0.4, 330, 2520, 1.6), (BOUNDS[19], 330, 2520, 1.7)])
    return vig(cam(w, *c, shake=0.2 if 0 < t - tre < 0.3 else 0, t=t), 0.3), {}


def S20(t):
    w = snowy(t)
    tgr, tri, tlo, tbi, tgy, tbo = wt(20, 'grabbed'), wt(20, 'Ribbon'), wt(20, 'locked'), wt(20, 'big'), wt(20, 'gray'), wt(20, 'box')
    draw_ella(w, t, 1350, GY, 0.6, 'shock' if t > tgr else 'happy', (40, 40))
    draw_peek(w, t, 560, GY, 0.85, 'frown', (12, 60), point=t > tgr)
    # Ribbon is pulled over and the gray box slams down
    if t < tlo:
        u = ease_io(p_(t, tgr, 0.6))
        draw_rib(w, t, lerp(1000, 900, u), GY - 0 * u, 0.45, 'shock' if t > tgr else 'happy', arms=40 if t > tgr else 0)
    else:
        bh = lerp(1400, 0, ease_in(p_(t, tlo, 0.3)))
        put(w, gray_box(t > tlo + 0.4, 520), 900, GY - bh, s=0.8)
        if t > tlo + 0.3:
            poof(w, 900, GY, p_(t, tlo + 0.3, 0.5), size=0.6, seed=9)
    c = camlerp(t, [(BOUNDS[19], 900, 2050, 1.0), (tlo, 900, 2050, 1.0), (tlo + 0.4, 900, 2350, 1.5), (tbo, 900, 2400, 1.9), (BOUNDS[20], 900, 2400, 2.0)])
    img = cam(w, *c, shake=0.25 if 0 < t - tlo - 0.3 < 0.3 else 0, t=t)
    img = gloom(img, 0.4 * p_(t, tlo + 0.3, 0.5))
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return vig(img, 0.4 * p_(t, tgy, 0.5)), fx


def CARD(t): return ecard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def fw(tt, g=0.45): a(tt, 'whoosh', g * 0.5, -0.12); a(tt, 'pop', g); a(tt, 'sparkle', g * 0.6, 0.15)
    a(wt(1, 'surprised'), 'poof', 0.35); fw(wt(1, 'fireworks')); fw(wt(1, 'fireworks') + 0.8, 0.35); fw(wt(1, 'fireworks') + 1.6, 0.3)
    a(wt(2, 'Ella'), 'pop', 0.3); a(wt(2, 'Ribbon'), 'whoosh', 0.35, -0.3); a(wt(2, 'Ribbon'), 'pop', 0.5); a(wt(2, 'present'), 'sparkle', 0.4)
    for i in (3, 8, 17):
        a(ls(i), 'pop', 0.5, -0.05); fw(ls(i) + 0.05, 0.4); a(ls(i), 'cheer', 0.25, 0.1)
    a(ls(12), 'trombone', 0.3, 0.2)
    a(wt(4, 'opened'), 'whoosh', 0.3); a(wt(4, 'cat'), 'poof', 0.4); a(wt(4, 'cat'), 'stinger', 0.25)
    for k in range(3): fw(wt(4, 'pop', k), 0.45)
    a(wt(5, 'frog'), 'pop', 0.4); fw(wt(5, 'fireworks'), 0.45); fw(wt(5, 'fireworks') + 0.9, 0.35); a(wt(5, 'oops'), 'sparkle', 0.5)
    a(wt(6, 'glasses'), 'tick', 0.4); fw(wt(6, 'surprised'), 0.45)
    for k in range(1, 4): fw(wt(6, 'surprised') + 0.8 * k, 0.3)
    a(wt(7, 'peekaboo'), 'tickle', 0.3); fw(wt(7, 'peekaboo') + 0.3, 0.4); a(wt(7, 'lit'), 'cheer', 0.3)
    for k in range(6): fw(wt(7, 'lit') + 0.12 * k, 0.25)
    for k in range(3): a(wt(9, 'knocked') + 0.22 * k, 'tick', 0.55)
    a(wt(9, 'door'), 'stinger', 0.3)
    a(wt(10, 'Mister'), 'boom', 0.4); a(wt(10, 'Mister'), 'stinger', 0.3); a(wt(10, 'bathtub'), 'pop', 0.45); a(wt(10, 'hated'), 'rumble', 0.35)
    for w_ in ('Socks', 'train', 'sweater'): a(wt(11, w_), 'trombone', 0.2); a(wt(11, w_), 'pop', 0.3)
    a(wt(13, 'yawned'), 'wind', 0.3); a(wt(13, 'box'), 'trombone', 0.3)
    for k in range(3): a(wt(14, 'another', k) - 0.15, 'pop', 0.4 + 0.05 * k); a(wt(14, 'another', k) - 0.1, 'poof', 0.25)
    a(wt(15, 'note'), 'sparkle', 0.4); a(wt(15, 'Grandma'), 'whoosh', 0.3); a(wt(15, 'Gotcha'), 'cheer', 0.35)
    a(wt(16, 'boom'), 'boom', 0.55); a(wt(16, 'boom'), 'flash', 0.4)
    for k in range(4): fw(wt(16, 'boom') + 0.8 * k, 0.5 - 0.05 * k)
    for k in range(5): a(wt(16, 'everywhere') + 0.1 * k, 'pop', 0.3)
    a(wt(18, 'laughed'), 'cheer', 0.4)
    for k in range(7): fw(wt(18, 'off') + 0.1 * k, 0.25)
    a(wt(19, 'red'), 'rumble', 0.35); a(wt(19, 'nobody'), 'stinger', 0.35)
    a(wt(20, 'grabbed'), 'whoosh', 0.45); a(wt(20, 'locked'), 'whoosh', 0.4); a(wt(20, 'locked') + 0.3, 'boom', 0.5); a(wt(20, 'box'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); fw(b + 0.15, 0.4); fw(b + 1.05, 0.35)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
