"""Part two: Madame Netty's secret."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from wlib import *


def sepia(img, q=1.0):
    g = img.convert('L').convert('RGBA')
    tint = Image.blend(g, Image.new('RGBA', img.size, (200, 150, 90, 255)), 0.3)
    return Image.blend(img, tint, q)


_ROOM = {}


def room():
    if 'r' not in _ROOM:
        w = bg_home(False).copy()
        w = Image.blend(w, Image.new('RGBA', w.size, (120, 150, 170, 255)), 0.35)
        for k, y in enumerate((900, 1400, 1900)):
            put(w, rrect(1500, 40, 14, (150, 100, 60), bevel=12, spec=0.4), 810, y + 20, s=1.0, shadow=False)
            for j in range(9):
                jar(w, 150 + j * 165, y, s=0.5, ci=j + k * 3)
        _ROOM['r'] = w
    return _ROOM['r'].copy()


def S1(t):
    w = snowy(t)
    tla, tca, tbi, tse = wt(1, 'Last'), wt(1, 'caught'), wt(1, 'biggest'), wt(1, 'secret')
    hx, hy, hoop = draw_netty(w, t, 520, GY, 0.85, 'frown', net='hold')
    nx, ny = 1150, GY
    draw_nib(w, t, nx, ny, 0.5, 'shock', hop=15 * abs(math.sin(t * 10)) if t > tca else 0)
    net_over(w, nx, ny - 170, 0.5)
    if t > tbi:
        g = 0.5 + 0.5 * math.sin(t * 6)
        put(w, ellipse(200, 50, (255, 240, 150), bevel=10, spec=0.0), nx, ny - 20, s=1.0, shadow=False, anchor='c', alpha=0.3 * g)
    c = camlerp(t, [(0, 810, 2000, 1.0), (tca, 810, 2000, 1.0), (tbi - 0.5, nx, ny - 100, 1.7), (BOUNDS[1], nx, ny - 120, 1.9)])
    return cam(w, *c), {}


def S2(t): return nside(t, ls(2), 'flat', bg='snow', pop=False, netted=True)


def S3(t):
    w = snowy(t)
    tfo, tja, tho, tne = wt(3, 'followed'), wt(3, 'jars'), wt(3, 'house'), wt(3, 'nets')
    put(w, net_house(), 1250, GY, s=1.0, shadow=False)
    for k in range(5):
        jar(w, 200 + k * 180, GY + 10 - k * 6, s=0.4, full=False, lid=False)
    u = ease_io(p_(t, tfo, 2.4))
    ax = lerp(120, 700, u)
    draw_ava(w, t, ax, GY, 0.65, 'happy', hop=25 * abs(math.sin(t * 8)) if 0 < u < 1 else 0)
    c = camlerp(t, [(BOUNDS[1], 400, 2300, 1.3), (tja, 500, 2350, 1.3), (tho, 950, 2050, 1.0), (tne, 1100, 2250, 1.15), (BOUNDS[3], 1100, 2250, 1.15)])
    return cam(w, *c), {}


def S4(t):
    w = room()
    tin, tev, tqu = wt(4, 'Inside'), wt(4, 'everywhere'), wt(4, 'quiet')
    draw_ava(w, t, 810, GY, 0.75, 'shock' if t > tev else 'happy')
    c = camlerp(t, [(BOUNDS[3], 810, 2200, 1.2), (tev, 810, 1950, 1.0), (tqu, 600, 1700, 1.3), (BOUNDS[4], 560, 1650, 1.4)])
    img = cam(w, *c)
    return vig(img, 0.25), {}


def S5(t):
    w = room()
    top_, tni, tfl, tse = wt(5, 'opened'), wt(5, 'Nib'), wt(5, 'flew'), wt(5, 'secret')
    hx, hy, _ = draw_netty(w, t, 520, GY, 0.85, 'frown', net=None, arms=(12, 70))
    nx, ny = 1050, GY - 900
    put(w, rrect(500, 40, 14, (150, 100, 60), bevel=12, spec=0.4), nx, ny + 20, s=1.0, shadow=True)
    draw_nib(w, t, nx, ny, 0.5, 'shock' if t > top_ else 'flat', flap=1 if t > top_ else 0, shadow=False)
    if t > tfl - 0.1:
        x, y = fly_path(t, tfl - 0.1, nx, ny - 150, nx - 50, ny - 650, dur=1.3, arc=100, seed=5)
        bfly(w, t, x, y, 0.3 + 0.6 * ease_out_back(p_(t, tfl - 0.1, 0.4)), ci=2, seed=5)
        sparkles(w, nx, ny - 150, p_(t, tfl - 0.1, 0.8), spread=160, seed=6, n=6, size=0.7)
    c = camlerp(t, [(BOUNDS[4], 810, 2000, 1.0), (top_, 850, 2000, 1.05), (tni, nx, ny + 350, 1.6), (tse, nx, ny, 1.4), (BOUNDS[5], nx, ny - 50, 1.4)])
    return cam(w, *c), {}


def S6(t):
    w = room()
    tla, tsh, twh = wt(6, 'landed'), wt(6, 'shoulder'), wt(6, 'whispered')
    hx, hy, _ = draw_netty(w, t, 810, GY, 0.95, 'frown' if t < twh else 'shock', net=None)
    sx, sy = hx + 200, hy + 330
    if t < tla:
        x, y = fly_path(t, BOUNDS[5], 1400, 1200, sx, sy, dur=max(0.4, tla - BOUNDS[5]), arc=150, seed=7)
    else:
        x, y = sx + 6 * math.sin(t * 7), sy
    bfly(w, t, x, y, 0.6, ci=2, seed=5, speed=14 if t > twh else 9)
    if t > twh:
        whisper_lines(w, sx - 80, sy - 60, p_(t, twh, 0.9), sd=-1)
        whisper_lines(w, sx - 80, sy - 60, p_(t, twh + 0.6, 0.9), sd=-1)
    c = camlerp(t, [(BOUNDS[5], 810, 1900, 1.0), (tla, sx - 50, sy + 200, 1.6), (twh, sx - 100, sy + 150, 1.9), (BOUNDS[6], sx - 100, sy + 150, 1.95)])
    return cam(w, *c), {}


def S7(t):
    w = bg_home(False).copy()
    tsl, tni, tdu = wt(7, 'sleeps'), wt(7, 'night'), wt(7, 'duck')
    put(w, rrect(1100, 260, 60, (150, 120, 200), bevel=40, spec=0.4), 810, GY - 200, s=1.0)
    put(w, rrect(1000, 160, 60, (255, 240, 250), bevel=40, spec=0.3), 810, GY - 420, s=1.0, shadow=False)
    spr = ava('calm', (8, 8)).rotate(90, expand=True, resample=Image.BICUBIC)
    put(w, spr, 820, GY - 400, s=0.6, shadow=False)
    FACES.append((560, GY - 600))
    put(w, rrect(800, 200, 60, (255, 180, 200), bevel=40, spec=0.4), 920, GY - 380, s=1.0, shadow=False)
    if t > tni:
        q = ease_out_back(p_(t, tni, 0.4))
        put(w, duck_light(), 1380, GY - 300, s=0.1 + 0.9 * q, shadow=False)
    img = cam(w, *camlerp(t, [(BOUNDS[6], 810, 2300, 1.2), (tsl, 750, 2350, 1.3), (tni, 1000, 2350, 1.2), (tdu, 1250, 2400, 1.6), (BOUNDS[7], 1250, 2400, 1.7)]))
    img = night(img, 0.55)
    if t > tdu:
        big_word(img, 'quack!', 760, 640, p_(t, tdu, 0.6), size=120, col=(255, 230, 90), rot=-8)
    return img, {}


def S8(t):
    w = room()
    tfa, tre, tbu, tla = wt(8, 'face'), wt(8, 'red'), wt(8, 'But'), wt(8, 'laugh')
    if t < tbu:
        draw_ava(w, t, 810, GY, 1.0, 'shock' if t > tre else 'happy', red=1 if t > tre else 0)
        img = cam(w, 810, GY - 640 + 260, 2.0, shake=0.06 if 0 < t - tre < 0.3 else 0, t=t)
    else:
        hx, hy, _ = draw_netty(w, t, 810, GY, 0.95, 'soft' if t > tla else 'frown', net=None)
        img = cam(w, *camlerp(t, [(tbu, 810, hy + 300, 1.4), (tla, 810, hy + 250, 1.8), (BOUNDS[8], 810, hy + 250, 1.85)]))
    return img, {}


def S9(t):
    w = room()
    tsh, tti, tol = wt(9, 'showed'), wt(9, 'tiny'), wt(9, 'old')
    hx, hy, _ = draw_netty(w, t, 650, GY, 0.95, 'soft', net=None, arms=(12, 80))
    jx, jy = hx + 420, hy + 900
    if t > tsh:
        put(w, tiny_jar_old(), jx, jy, s=1.2 * ease_out_back(p_(t, tsh, 0.4)) + 0.01, shadow=False)
    if t > tol:
        sparkles(w, jx, jy - 150, p_(t, tol, 0.8), spread=100, seed=9, n=4, size=0.5)
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.0), (tsh, 850, 2000, 1.1), (tti, jx - 60, jy + 100, 1.9), (BOUNDS[9], jx - 60, jy + 100, 2.0)])
    return cam(w, *c), {}


def S10(t):
    w = bg_home(False).copy()
    tli, tto, tse = wt(10, 'little'), wt(10, 'told'), wt(10, 'secret')
    gx, gy = folk_n(w, t, 600, GY, 0.95, 1, 'happy')
    folk_n(w, t, 1050, GY, 0.95, 2, 'happy', flip=True)
    if tto < t < tse:
        whisper_lines(w, gx + 200, gy + 250, p_(t, tto, 0.8))
    if t > tse:
        x, y = fly_path(t, tse, gx + 150, gy + 280, 1000, gy + 150, dur=1.2, arc=150, seed=10)
        bfly(w, t, x, y, 0.5, ci=3, seed=10)
    img = cam(w, *camlerp(t, [(BOUNDS[9], 810, 2300, 1.1), (tto, 820, 2300, 1.3), (BOUNDS[10], 850, 2250, 1.3)]))
    return vig(sepia(img, 0.75), 0.35), {}


def S11(t):
    w = bg_home(False).copy()
    tfl, tcl, tla = wt(11, 'flew'), wt(11, 'class'), wt(11, 'laughed')
    for k, x in enumerate((220, 520, 1100, 1400)):
        folk_n(w, t, x, GY, 0.75, (0, 2, 3, 0)[k], 'happy', hop=40 * abs(math.sin(t * 9 + k)) if t > tla else 0)
    folk_n(w, t, 810, GY, 0.8, 1, 'sad' if t > tla else 'happy')
    if t > tfl:
        a = (t - tfl) * 2.5
        bfly(w, t, 810 + 600 * math.cos(a), 1600 + 300 * math.sin(a * 1.3), 0.5, ci=3, seed=10)
    img = cam(w, *camlerp(t, [(BOUNDS[10], 810, 2100, 1.0), (tla, 810, 2100, 1.0), (BOUNDS[11], 810, 2300, 1.4)]))
    if t > tla:
        for k in range(4):
            big_word(img, 'ha ha', 180 + k * 240, 380 + (k % 2) * 160, p_(t, tla + 0.12 * k, 0.5), size=90, col=(255, 255, 255), rot=(k - 1.5) * 10)
    return vig(sepia(img, 0.75), 0.35), {}


def S12(t):
    w = room()
    tca, tno, tag = wt(12, 'catch'), wt(12, 'nobody'), wt(12, 'again')
    hx, hy, _ = draw_netty(w, t, 810, GY, 0.95, 'cry' if t > tno else 'soft', net='hold')
    c = camlerp(t, [(BOUNDS[11], 810, 1950, 1.0), (tno, 810, hy + 250, 1.6), (tag, 810, hy + 220, 1.8), (BOUNDS[12], 810, hy + 220, 1.85)])
    return cam(w, *c), {}


def S13(t):
    w = snowy(t)
    tde, tbr, tto, tse = wt(13, 'deep'), wt(13, 'breath'), wt(13, 'told'), wt(13, 'secret')
    for k, (kd, x) in enumerate((('baker', 200), ('mayorb', 450), ('mom', 1170), ('dad', 1420))):
        folk_n(w, t, x, GY, 0.55, kd, 'happy')
    b = 1 + 0.06 * ease_out(p_(t, tde, 0.6)) * (0 if t > tto else 1)
    hx, hy = draw_ava(w, t, 810, GY, 0.8, 'happy', (40, 40) if t > tto else (8, 8))
    if t > tse - 0.1:
        x, y = fly_path(t, tse - 0.1, hx, hy + 150, 810, 1100, dur=1.6, arc=200, seed=13)
        bfly(w, t, x, y, 0.4 + 0.5 * ease_out_back(p_(t, tse - 0.1, 0.4)), ci=2, seed=13)
    c = camlerp(t, [(BOUNDS[12], 810, hy + 250, 1.7), (tbr, 810, hy + 250, 1.75), (tto, 810, 2000, 1.0), (BOUNDS[13], 810, 1900, 1.0)])
    return cam(w, *c, shake=0.0), {}


def S14(t):
    w = snowy(t)
    tba, tme, tma, tme2 = wt(14, 'baker'), wt(14, 'me'), wt(14, 'mayor'), wt(14, 'me', 1)
    bx, by = folk_n(w, t, 450, GY, 0.85, 'baker', 'happy')
    mx, my = folk_n(w, t, 1170, GY, 0.85, 'mayorb', 'happy')
    for (px, py, tt, ci) in ((bx, by, tme, 0), (mx, my, tme2, 4)):
        if t > tt:
            x, y = fly_path(t, tt, px, py + 300, px, py - 250, dur=1.0, arc=50, seed=ci)
            bfly(w, t, x, y, 0.6, ci=ci, seed=ci)
            big_word(w, 'me too!', px, py - 120, p_(t, tt, 0.6), size=100, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(BOUNDS[13], 810, 2000, 1.0), (tba, 500, 2050, 1.3), (tma - 0.2, 500, 2050, 1.3), (tma + 0.3, 1120, 2050, 1.3), (BOUNDS[14], 1120, 2050, 1.3)])
    return cam(w, *c), {}


def S15(t):
    w = snowy(t)
    tsm, top_, tja = wt(15, 'smiled'), wt(15, 'opened'), wt(15, 'jar')
    hx, hy, _ = draw_netty(w, t, 700, GY, 0.95, 'smile' if t > tsm else 'soft', net=None, arms=(12, 80))
    jx, jy = hx + 420, hy + 900
    o = t > top_ + 0.2
    put(w, jar_spr(not o, 3, not o).resize((180, 236)), jx, jy, s=1.2, shadow=False)
    if o:
        put(w, rrect(230, 60, 20, (210, 160, 60), bevel=16, spec=0.8), jx + 200 * p_(t, top_ + 0.2, 0.5), jy - 330 - 200 * ease_out(p_(t, top_ + 0.2, 0.5)), s=0.85, shadow=False, anchor='c', ang=200 * p_(t, top_ + 0.2, 0.5))
    c = camlerp(t, [(BOUNDS[14], 810, 1950, 1.0), (tsm, 760, hy + 250, 1.6), (top_, jx - 100, jy - 50, 1.6), (BOUNDS[15], jx - 100, jy - 80, 1.6)])
    return cam(w, *c), {}


def S16(t):
    w = snowy(t)
    tfl, tte, twa = wt(16, 'flew'), wt(16, 'teddy'), wt(16, 'Waffles')
    hx, hy, _ = draw_netty(w, t, 620, GY, 0.85, 'smile', net=None)
    jx, jy = 1120, 1500
    if t > tfl - 0.1:
        x, y = fly_path(t, tfl - 0.1, hx + 380, hy + 800, jx, jy - 350, dur=1.2, arc=100, seed=16)
        bfly(w, t, x, y, 0.7, ci=3, seed=16, glasses=True, speed=5)
    if t > tte:
        put(w, teddy('happy'), jx, jy + 520, s=0.9 * ease_out_back(p_(t, tte, 0.4)) + 0.01, shadow=False)
        poof(w, jx, jy + 300, p_(t, tte, 0.5), size=0.6, seed=17)
    if t > twa:
        big_word(w, 'Waffles', jx, jy + 650, p_(t, twa, 0.6), size=120, col=(255, 230, 90), rot=-5)
    c = camlerp(t, [(BOUNDS[15], 810, 1950, 1.0), (tte, 900, 1800, 1.05), (twa, 1050, 1900, 1.2), (BOUNDS[16], 1050, 1900, 1.25)])
    return cam(w, *c), ({'confetti': twa} if t > twa else {})


def S17(t):
    w = snowy(t)
    two, tme = wt(17, 'whole'), wt(17, 'me')
    if t > tme:
        swarm(w, t, n=int(min(30, (t - tme) * 25)), seed=17, ylo=300, yhi=1700, s=0.55)
    ppl = [('baker', 180), ('mayorb', 420), ('mom', 1200), ('dad', 1440)]
    for k, (kd, x) in enumerate(ppl):
        folk_n(w, t, x, GY, 0.55, kd, 'happy', hop=60 * abs(math.sin(t * 6 + k)) if t > tme else 0)
    draw_netty(w, t, 810, GY, 0.6, 'laugh' if t > tme else 'smile', net=None)
    draw_ava(w, t, 630, GY, 0.45, 'happy', (150, 150) if t > tme else (8, 8))
    img = cam(w, *camlerp(t, [(BOUNDS[16], 810, 2100, 1.0), (tme, 810, 1900, 1.0), (BOUNDS[17], 810, 1850, 1.0)]))
    if t > tme:
        paste_caption(img, 'ME TOO!', 170, (255, 214, 0), 330, ease_out_back(p_(t, tme, 0.4)), rot=-4)
    return img, ({'confetti': tme} if t > tme else {})


def S18(t): return nside(t, ls(18), 'cheer', bg='snow')


def S19(t):
    w = snowy(t, houses=False)
    tga, tev, tsa = wt(19, 'garden'), wt(19, 'every'), wt(19, 'safe')
    for k in range(9):
        x = 100 + k * 180
        put(w, rrect(14, 220, 7, (80, 160, 80), bevel=6), x, GY - 20, s=1.0, shadow=False)
        put(w, ellipse(110, 110, BF_COLS[k % 6], bevel=30, spec=0.7), x, GY - 280, s=1.0, shadow=False)
        put(w, ellipse(40, 40, (255, 240, 150), bevel=10, spec=0.8), x, GY - 255, s=1.0, shadow=False)
    swarm(w, t, n=18, seed=19, ylo=700, yhi=2100, s=0.5)
    hx, hy, _ = draw_netty(w, t, 810, GY, 0.85, 'smile', net=None, hat=True)
    if t > tsa:
        sparkles(w, 810, 1500, p_(t, tsa, 1.0), spread=600, seed=20, n=8, size=1.0)
    c = camlerp(t, [(BOUNDS[18], 810, 2100, 1.0), (tga, 810, 1950, 1.0), (tev, 810, hy + 300, 1.4), (BOUNDS[19], 810, hy + 300, 1.45)])
    return cam(w, *c), {}


def S20(t): return nside(t, ls(20), 'cheer', bg='snow')


def S21(t):
    w = bg_home(False).copy()
    tni, tba, twh, tse = wt(21, 'night'), wt(21, 'baby'), wt(21, 'whispered'), wt(21, 'secret')
    put(w, rrect(700, 380, 40, (240, 230, 250), bevel=30, spec=0.4), 810, GY, s=1.0)
    put(w, baby('happy'), 810, GY - 300, s=1.0, shadow=False)
    FACES.append((810, GY - 650))
    d = ImageDraw.Draw(w)
    for k in range(9):
        d.rounded_rectangle([480 + k * 82, GY - 520, 500 + k * 82, GY - 300], radius=8, fill=(200, 180, 220, 255))
    if t > twh:
        whisper_lines(w, 930, GY - 650, p_(t, twh, 0.8))
        whisper_lines(w, 930, GY - 650, p_(t, twh + 0.6, 0.8))
    img = cam(w, *camlerp(t, [(BOUNDS[20], 810, 2300, 1.0), (tba, 810, 2450, 1.5), (tse, 860, 2400, 1.8), (BOUNDS[21], 860, 2400, 1.85)]))
    return night(img, 0.6), {}


def S22(t):
    w = bg_home(False).copy()
    twa, tbu, tdr = wt(22, "wasn't"), wt(22, 'butterfly'), wt(22, 'dragon')
    put(w, rrect(700, 380, 40, (240, 230, 250), bevel=30, spec=0.4), 810, GY, s=1.0)
    put(w, baby('happy'), 810, GY - 300, s=1.0, shadow=False)
    FACES.append((810, GY - 650))
    if t > tdr - 0.15:
        q = ease_out_back(p_(t, tdr - 0.15, 0.5))
        put(w, dragon_baby(), 1080, GY - 700 + 30 * math.sin(t * 4), s=0.15 + 0.85 * q, shadow=False, ang=6 * math.sin(t * 5))
        poof(w, 1080, GY - 950, p_(t, tdr - 0.15, 0.6), size=0.8, col=(255, 200, 120), seed=22)
    c = camlerp(t, [(BOUNDS[21], 860, 2400, 1.5), (tbu, 900, 2400, 1.5), (tdr, 980, 2250, 1.25), (BOUNDS[22], 1000, 2200, 1.25)])
    img = night(cam(w, *c, shake=0.15 if 0 < t - tdr < 0.3 else 0, t=t), 0.5)
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return img, fx


def CARD(t): return wcard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def flutter(tt, g=0.35): a(tt, 'sparkle', g); a(tt + 0.1, 'whoosh', g * 0.5)
    a(wt(1, 'caught'), 'whoosh', 0.35); a(wt(1, 'biggest'), 'sparkle', 0.35)
    a(ls(2), 'trombone', 0.3, 0.2)
    for i in (18, 20):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    for k in range(4): a(wt(3, 'followed') + 0.5 * k, 'tick', 0.25)
    a(wt(3, 'house'), 'rumble', 0.3)
    a(wt(4, 'everywhere'), 'stinger', 0.3)
    a(wt(5, 'opened'), 'pop', 0.4); flutter(wt(5, 'flew'))
    a(wt(6, 'landed'), 'pop', 0.3); a(wt(6, 'whispered'), 'tickle', 0.35)
    a(wt(7, 'night'), 'pop', 0.35); a(wt(7, 'duck'), 'tickle', 0.4)
    a(wt(8, 'red'), 'flash', 0.3); a(wt(8, 'laugh'), 'sparkle', 0.25)
    a(wt(9, 'showed'), 'tick', 0.3); a(wt(9, 'old'), 'sparkle', 0.25)
    flutter(wt(10, 'secret'), 0.25)
    a(wt(11, 'laughed'), 'trombone', 0.3)
    a(wt(13, 'breath'), 'wind', 0.3); flutter(wt(13, 'secret'))
    a(wt(14, 'me'), 'pop', 0.4); a(wt(14, 'me', 1), 'pop', 0.4)
    a(wt(15, 'opened'), 'pop', 0.45)
    flutter(wt(16, 'flew'), 0.3); a(wt(16, 'teddy'), 'poof', 0.4); a(wt(16, 'Waffles'), 'cheer', 0.3)
    a(wt(17, 'me'), 'cheer', 0.5); a(wt(17, 'me'), 'sparkle', 0.4)
    a(wt(19, 'garden'), 'sparkle', 0.35)
    a(wt(21, 'whispered'), 'tickle', 0.3)
    a(wt(22, 'dragon'), 'boom', 0.4); a(wt(22, 'dragon'), 'stinger', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
