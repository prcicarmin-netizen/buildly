"""Part two: the man under the hair."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *


def sepia(img):
    return Image.blend(desat(img, 1.0), Image.new('RGBA', img.size, (205, 160, 105, 255)), 0.28)


def S1(t):
    w = bg_town('dusk').copy()
    tl, th, ts = wt(1, 'lie'), wt(1, 'hair'), wt(1, 'swallowed')
    if t >= th - 0.1:
        shoot(w, 810, 1500, t, th - 0.05, n=13, reach=1700, col=GOLD, width=190, d=0.9, a0=-215, a1=35)
    draw_duke(w, t, 810, 2740, 0.9, 'fake' if t < th else 'scared', (20, 20) if t < th else (140, 140), tiers=8, grow=1 + 0.2 * p_(t, tl, 0.8), sway=1 + 3 * p_(t, tl, 0.8))
    q = ease_io(p_(t, ts - 0.15, 1.1))
    if q > 0:
        rise(w, 1250, 2960, 1900, 2300, (214, 148, 36), q, 5, 1, t)
        rise(w, 350, 3000, 1900, 1900, (232, 164, 42), q, 6, 1, t)
        rise(w, 900, 3150, 2300, 1500, GOLD, q, 7, 1, t)
    c = camlerp(t, [(0, 810, 2050, 1.6), (tl, 810, 2050, 1.8), (th, 810, 1700, 1.1), (BOUNDS[1], 810, 1560, 1.0)])
    return sepia(cam(w, *c, shake=0.15 if t >= th else 0, t=t)), {}


def S2(t):
    w = bg_town('dusk').copy()
    tg, tp, ts = wt(2, 'grow'), wt(2, 'Pinch'), wt(2, 'stuck')
    hair_town(w, 1, t, 0.6 if tg <= t < tg + 0.6 else 0)
    draw_zoe(w, t, 560, 2760, 0.85, 'sad' if t >= tp - 0.2 else 'nervous', (8, 8))
    think(w, 1030, 1480, 0.82, p_(t, tp - 0.1, 0.35), pinch('scared', 2, True), 0.7, tail=-1)
    c = camlerp(t, [(BOUNDS[1], 810, 1700, 1.02), (tg, 810, 1750, 1.05), (tp, 780, 1900, 1.2), (BOUNDS[2], 780, 1900, 1.25)])
    return vig(cam(w, *c), 0.3), {}


@lru_cache(maxsize=1)
def hole():
    return flat(mask(520, 700, lambda d, s: (d.ellipse([0, 0, 520 * s, 520 * s], fill=255), d.rectangle([0, 260 * s, 520 * s, 700 * s], fill=255))), (38, 22, 10))


def S3(t):
    w = bg_town('dusk').copy()
    tf, tc, ti = wt(3, 'flashlight'), wt(3, 'climbed'), wt(3, 'in')
    hair_town(w, 1)
    put(w, hole(), 810, 2030, s=1.0, shadow=False)
    for sd in (-1, 1):  # curtain of hair around the entrance
        hair_flow(w, [(810 - sd * 60, 1330), (810 + sd * 120, 1330), (810 + sd * 270, 1470), (810 + sd * 320, 1750), (810 + sd * 290, 2040), (810 + sd * 380, 2120)], 170, (230, 162, 42), seed=sd + 5, t=t)
    q = ease_io(p_(t, tc - 0.05, ti - tc + 0.15))
    s = lerp(0.95, 0.40, q); x = lerp(640, 810, q); yb = lerp(2780, 2040, q) - 160 * math.sin(q * math.pi)
    on = t >= tf - 0.05
    if q < 1:
        draw_zoe(w, t, x, yb, s, 'determined' if on else 'nervous', (8, 95) if on else (8, 8), shadow=q < 0.05)
        if on:
            qq = ease_out_back(p_(t, tf - 0.1, 0.3))
            hx, hy = x + 400 * s, yb - 480 * s
            beam, off = poly([(0, 130), (900, 0), (900, 420), (0, 190)], (255, 246, 190), bevel=10, spec=0.0, amb=1.0)
            a = np.array(beam); a[..., 3] = (a[..., 3] * np.linspace(0.6, 0.0, a.shape[1])[None]).astype(np.uint8)
            if q < 0.6:
                put(w, Image.fromarray(a), hx + 560 * s, hy, s=s, ang=14, shadow=False, anchor='c')
            put(w, flashlight(), hx, hy, s=1.0 * s * qq, ang=8, shadow=False, anchor='c')
    else:
        for sd in (-1, 1):
            put(w, ellipse(34, 44, (255, 255, 255), amb=1.0), 810 + sd * 30, 1780, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[2], 720, 2060, 1.4), (tc, 760, 2020, 1.25), (ti, 810, 1750, 1.5), (BOUNDS[3], 810, 1750, 1.9)])
    return vig(cam(w, *c), 0.35), {'black': 1.0} if t > BOUNDS[3] - 0.05 else {}


def S4(t):
    tb, tc, td, tl = wt(4, 'bus'), wt(4, 'cow'), wt(4, 'Dad'), wt(4, 'lost')
    w = bg_tunnel().copy()
    cols = ((214, 148, 36), GOLD)
    if t < tc - 0.5:
        put(w, bus(), 900, 2420, s=1.15, ang=-7, shadow=False)
        for k in range(5):
            hair_flow(w, [(380 + k * 260, -60), (400 + k * 260, 1500), (330 + k * 270, 2120), (420 + k * 260, 2560)], 120, cols[k % 2], t=t, seed=k)
        tgt, tt = (900, 2050), tb
    elif t < td - 0.4:
        put(w, cow(), 900, 2600, s=1.15, shadow=False)
        hair_flow(w, [(1250, -60), (1380, 1700), (1300, 2500), (1150, 2640)], 150, cols[0], t=t, seed=3)
        hair_flow(w, [(500, 2700), (800, 2560), (1200, 2640), (1600, 2560)], 130, cols[1], t=t, seed=4)
        tgt, tt = (760, 2100), tc
    else:
        L = 200 + 1100 * ease_out(p_(t, tl - 0.1, 0.5))
        folk(w, t, 900, 2620, 0.95, 'dad', 'sing' if t >= wt(4, 'who') and int(t * 8) % 2 else 'happy', hair=L, hop=60 * math.sin(p_(t, tl, 0.4) * math.pi))
        mp = rrect(330, 230, 10, (250, 240, 205), bevel=8, spec=0.1).copy()
        d = ImageDraw.Draw(mp); d.line([(40, 190), (110, 80), (190, 150), (280, 50)], fill=(230, 70, 80, 255), width=12); d.ellipse([262, 32, 298, 68], fill=(230, 70, 80, 255))
        put(w, mp.transpose(Image.FLIP_TOP_BOTTOM), 900, 2110, s=1.0, shadow=False, ang=4 * math.sin(t * 3), anchor='c')
        tgt, tt = (900, 1800), td
    draw_zoe(w, t, 210, 2800, 0.72, 'shock' if t >= tt else 'nervous', (8, 95), shadow=False)
    put(w, flashlight(), 210 + 290, 2800 - 350, s=0.75, ang=18, shadow=False, anchor='c')
    z = 1.12 + 0.12 * p_(t, tt - 0.2, 0.8)
    r = 330 + 260 * ease_out(p_(t, tt - 0.25, 0.3))
    return lit_cam(w, (760, 1960, z), tgt[0], tgt[1], r, 0.30, t), {}


def S5(t):
    w = bg_tunnel().copy()
    td, tv = wt(5, 'deep'), wt(5, 'voice')
    draw_zoe(w, t, 620, 2740, 0.72, 'shock' if t >= tv - 0.2 else 'nervous', (8, 95), shadow=False, tilt=-6 if t >= tv else 0)
    put(w, flashlight(), 910, 2390, s=0.75, ang=18, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[4], 700, 2000, 1.5), (tv, 810, 1900, 1.15), (BOUNDS[5], 830, 1950, 1.2)])
    img = lit_cam(w, c, 680, 2200, 330, 0.16, t)
    if t >= tv - 0.1 and int((t - tv) * 3) % 4 != 3:  # two little eyes in the dark
        ox, oy = to_out(*c, 1310, 1900)
        for sd in (-1, 1):
            put(img, ellipse(66, 72, (255, 255, 255), bevel=10, amb=0.9), ox + sd * 40, oy, shadow=False, anchor='c')
            put(img, ellipse(32, 38, (28, 22, 30), bevel=6, spec=1.0), ox + sd * 40 - 8, oy + 4, shadow=False, anchor='c')
    return img, {}


def S6(t):
    img, fx = side_closeup(t, ls(6), 'worried', 'tunnel', confetti=False)
    return img, fx


def tunnel_duke(w, t, x, yb, s, face, tiers=9, **k):
    draw_duke(w, t, x, yb, s, face, tiers=tiers, **k)


def S7(t):
    w = bg_tunnel().copy()
    th, tr, ts, ta = wt(7, 'hugged'), wt(7, 'right'), wt(7, 'sat'), wt(7, 'alone')
    tunnel_duke(w, t, 1180, 2600, 0.72, 'sad')
    hair_flow(w, [(-100, 2740), (500, 2640), (1100, 2580), (1750, 2540)], 170, (200, 138, 36), t=t, seed=2)
    q = ease_out(p_(t, th - 0.25, 0.35))
    draw_zoe(w, t, 430, 2780, 0.9, 'calm' if t >= th and t < tr else ('shock' if t >= tr else 'happy'), (8, 8), shadow=False)
    draw_pinch(w, t, lerp(800, 440, q), lerp(2600, 2490, q), 0.46, 'calm' if t < tr else 'worried', shadow=False, up=True, snip=0)
    if q > 0.7:  # arms wrapped around him
        for sd in (-1, 1):
            arm = arm_sprite(200, 90, COAT_D, -sd * 42, Z_SKIN, 48)[0]
            put(w, arm, 430 + sd * 165 * 0.9, 2780 - 455 * 0.9, s=0.9, shadow=False, anchor='c')
    hearts(w, 440, 1850, p_(t, th, 1.5), seed=5, n=5)
    c = camlerp(t, [(BOUNDS[6], 480, 2000, 1.6), (tr, 480, 2000, 1.6), (ts, 1000, 1950, 1.35), (ta, 1120, 1950, 1.6), (BOUNDS[7], 1120, 1900, 1.35)])
    f = ease_io(p_(t, tr, 0.7))
    return lit_cam(w, c, lerp(440, 1180, f), lerp(2200, 2000, f), 480, 0.3, t), {}


def S8(t):
    w = bg_tunnel().copy()
    tg, tf, ta, tm = wt(8, 'Go'), wt(8, 'fine'), wt(8, 'grew'), wt(8, 'mile')
    if t >= ta - 0.15:
        shoot(w, 810, 1500, t, ta - 0.1, n=11, reach=1500, col=GOLD, width=180, d=1.2, a0=-215, a1=35)
    f = 'sad' if t < tf - 0.1 else ('fake' if t < ta else 'shock')
    tunnel_duke(w, t, 810, 2680, 0.95, f, arms=(20, 100) if t < tf - 0.3 else (20, 20), grow=1 + 0.35 * ease_out(p_(t, ta, 1.0)), sway=1 + 3 * p_(t, ta, 0.4))
    hair_flow(w, [(-60, 2700), (450, 2640), (1100, 2700), (1700, 2640)], 170, (200, 138, 36), t=t, seed=2)
    c = camlerp(t, [(BOUNDS[7], 810, 1950, 1.5), (tf, 810, 1900, 1.9), (ta - 0.1, 810, 1900, 1.9), (tm, 810, 1600, 1.05), (BOUNDS[8], 810, 1600, 1.0)])
    return lit_cam(w, c, 810, 1850 - 250 * p_(t, ta, 0.8), 470 + 250 * p_(t, ta, 0.8), 0.34, t, shake=0.2 if ta <= t < tm else 0), {}


def sit_pair(w, t, zf, df, zarms=(8, 8), darms=(20, 20), tiers=9, grow=1.0, buttons=3, pm='calm', zx=520, sway=0.7, **k):
    """Zoe and the Duke sitting side by side on the hair."""
    tunnel_duke(w, t, 1090, 2760, 0.85, df, arms=darms, tiers=tiers, grow=grow, sway=sway, **k)
    draw_zoe(w, t, zx, 2800, 0.85, zf, zarms, shadow=False, buttons=buttons)
    for i, (y, c) in enumerate(((2650, (190, 130, 34)), (2740, (214, 148, 36)), (2840, (196, 136, 34)))):
        hair_flow(w, [(-60, y + 20), (420, y - 20), (820, y + 16), (1250, y - 16), (1700, y + 20), (2150, y)], 150, c, t=t * 0.4, seed=20 + i, taper=0.02, root=1)
    if pm:
        draw_pinch(w, t, 805, 2610, 0.4, pm, shadow=False, snip=0)


def S9(t):
    w = bg_tunnel().copy()
    ts, tt, t2 = wt(9, 'sat'), wt(9, 'tell'), wt(9, 'too')
    q = ease_io(p_(t, ts - 0.2, 0.6))
    sit_pair(w, t, 'soft', 'sad' if t < t2 else 'soft', zx=lerp(200, 520, q), zarms=(8, 30 if t >= tt else 8))
    c = camlerp(t, [(BOUNDS[8], 780, 1980, 1.1), (tt - 0.3, 780, 1980, 1.18), (t2, 800, 1980, 1.3), (BOUNDS[9], 800, 1980, 1.32)])
    return lit_cam(w, c, 800, 2130, 620, 0.36, t), {}


def flash_class(w, t, df, tiers=0, kids='bored', x=810, yb=2640):
    draw_duke(w, t, x, yb, 0.6, df, tiers=tiers, sway=0.6)


def S10(t):
    ts, tw_, tb = wt(10, 'sniffed'), wt(10, 'when'), wt(10, 'boring')
    if t < tw_ - 0.15:
        w = bg_tunnel().copy()
        sit_pair(w, t, 'soft', 'sad')
        return lit_cam(w, (1080, 1980, 1.75), 1080, 2040, 420, 0.36, t), {}
    w = bg_class().copy()
    draw_duke(w, t, 810, 2560, 0.62, 'sad' if t >= tb - 0.1 else 'soft', tiers=0)
    for i, (x, k) in enumerate([(230, 0), (500, 2), (1150, 3), (1410, 1)]):
        put(w, skid(k, asleep=t >= tb - 0.3), x, 2790, s=0.75, ang=(8 if i % 2 else -8) * ease_out(p_(t, tb - 0.3, 0.4)))
        if t >= tb - 0.3:
            zzz(w, x + 60, 2150, t, tb - 0.25 + 0.1 * i, 0.8, seed=i)
    big_word(w, 'boring!', 810, 1560, p_(t, tb, 1.6), 200, (90, 50, 40), rot=-5)
    z = 1.12 + 0.1 * p_(t, tb, 1.0)
    return vig(sepia(cam(w, 810, 2000, z)), 0.4), {}


def S11(t):
    tm, tp, tl, tb, tn = wt(11, 'made'), wt(11, 'people'), wt(11, 'listened'), wt(11, 'But'), wt(11, 'real')
    if t < tb - 0.12:
        w = bg_class().copy()
        n = 0 if t < tm else 1 if t < tp else 2 if t < tl else 3
        g = 1 + 0.12 * math.sin(p_(t, (tm, tm, tp, tl)[n], 0.4) * math.pi)
        draw_duke(w, t, 810, 2560, 0.62, 'happy' if t >= tm else 'soft', arms=(20, 130) if t >= tm else (20, 20), tiers=n, grow=g)
        for i, (x, k) in enumerate([(230, 0), (480, 2), (1170, 3), (1410, 1)]):
            put(w, skid(k), x, 2790 - (70 * abs(math.sin(t * 7 + i)) if t >= tp else 0), s=0.75)
        think(w, 1200, 1330, 0.75, p_(t, tm, 0.3), whale(), 0.65, tail=-1)
        sparkles(w, 810, 1700, p_(t, tl, 1.0), spread=420, seed=12, n=8)
        return vig(sepia(cam(w, 810, 1950, 1.1)), 0.35), {}
    w = bg_tunnel().copy()
    sit_pair(w, t, 'sad', 'sad')
    c = camlerp(t, [(tb - 0.12, 1000, 1960, 1.4), (tn, 1080, 1950, 1.8), (BOUNDS[11], 1085, 1950, 1.95)])
    return lit_cam(w, c, 1060, 2030, 460, 0.34, t), {}


def S12(t):
    w = bg_tunnel().copy()
    ta, tr, tl = wt(12, 'asked'), wt(12, 'real'), wt(12, 'like')
    sit_pair(w, t, 'soft' if t < tr else 'happy', 'sad' if t < tr else 'shock', zarms=(8, 95 if t >= tr - 0.2 else 20))
    qmark(w, 800, 1640, 0.62, p_(t, tr, 0.4))
    c = camlerp(t, [(BOUNDS[11], 600, 2000, 1.6), (tr - 0.3, 600, 2000, 1.6), (tr + 0.3, 800, 1960, 1.2), (BOUNDS[12], 800, 1960, 1.26)])
    return lit_cam(w, c, 780, 2060, 620, 0.38, t), {}


def S13(t):
    w = bg_tunnel().copy()
    tt, tb, ts, tg = wt(13, 'thought'), wt(13, 'buttons'), wt(13, 'scared'), wt(13, 'geese')
    f = 'soft' if t < tb - 0.2 else ('happy' if t < ts - 0.1 else 'scared')
    sit_pair(w, t, 'happy' if t >= tb and t < tg else ('shock' if t >= tg else 'soft'), f, darms=(20, 150) if tt - 0.3 < t < tb - 0.3 else ((130, 130) if t >= tg else (20, 20)), pm='shock' if t >= tg else 'happy')
    if tb - 0.15 <= t < ts - 0.1:
        think(w, 620, 1380, 0.85, p_(t, tb - 0.15, 0.3), button_spr(), 1.7, tail=1)
    if t >= tg - 0.15:
        q = ease_out_back(p_(t, tg - 0.12, 0.35))
        g = goose(int((t - tg) * 5) % 2 == 0)
        put(w, flipx(g), 520, 1925 - 260 * (1 - q), s=0.85 * max(0.05, q), shadow=False, ang=4 * math.sin(t * 16))  # lands on Zoe's head
        big_word(w, "honk!", 500, 1170, p_(t, tg + 0.02, 1.4), 190, (255, 255, 255), rot=-7)
    c = camlerp(t, [(BOUNDS[12], 1050, 1980, 1.6), (tb - 0.4, 1050, 1980, 1.6), (tb, 800, 1850, 1.12), (tg - 0.2, 800, 1800, 1.08), (BOUNDS[13], 810, 1780, 1.08)])
    return lit_cam(w, c, 800, 1850, 760, 0.45, t, shake=0.12 if tg <= t < tg + 0.4 else 0), {}


def S14(t):
    w = bg_tunnel().copy()
    th, tl, ts = wt(14, 'hair'), wt(14, 'little'), wt(14, 'shorter')
    n = 9 if t < tl else 8 if t < ts else 6
    t0 = BOUNDS[13] if t < tl else tl if t < ts else ts
    g = 1 + (0.0 if n == 9 else 0.14 * (1 - ease_out_back(p_(t, t0, 0.45))))
    sit_pair(w, t, 'shock' if t < ts else 'happy', 'shock' if t < ts + 0.2 else 'happy', tiers=n, grow=g, pm='shock' if t < ts else 'cheer')
    poof(w, 1090, 1180 if t < ts else 1300, p_(t, t0, 0.6) if n < 9 else 0, size=0.7, col=(255, 225, 140))
    sparkles(w, 1090, 1500, p_(t, ts, 1.1), spread=330, seed=4, n=8)
    c = camlerp(t, [(BOUNDS[13], 1000, 1800, 1.25), (tl, 960, 1500, 1.15), (BOUNDS[14], 900, 1650, 1.08)])
    return lit_cam(w, c, 950, 1750, 760, 0.45, t), {}


def S15(t): return side_closeup(t, ls(15), 'cheer', 'tunnel')


def S16(t):
    w = bg_town('day').copy()
    tk, tr, to = wt(16, 'telling'), wt(16, 'rolled'), wt(16, 'town')
    q = 1 - 0.3 * p_(t, tk, tr - tk) - 0.7 * ease_io(p_(t, tr - 0.1, to + 0.25 - tr))
    if q > 0.03:
        hair_town(w, q, t, 0.5)
    put(w, bus(), 330 , 2330, s=0.62); put(w, cow(False), 1330, 2420, s=0.6)
    folk(w, t, 1010, 2300, 0.45, 'dad', 'happy', hair=600 * (1 - ease_out(p_(t, to - 0.2, 0.5))), spread=0.4, hop=50 * abs(math.sin(t * 7)) if t >= to else 0)
    if t < tr + 0.6:  # the hair rolls away like a carpet
        pass
    qq = ease_io(p_(t, tr - 0.2, 1.3))
    if 0 < qq < 1:
        x = lerp(200, 1900, qq)
        put(w, big_lobe(520, 520, GOLD), x, 2560, s=1 - 0.45 * qq, ang=-720 * qq)
        hair_flow(w, [(x, 2500), (x + 500, 2520), (x + 1100, 2500), (x + 1900, 2520)], 260 * (1 - 0.4 * qq), (230, 162, 42), t=t, seed=3, taper=0.01, root=1)
    sparkles(w, 810, 1700, p_(t, to, 1.0), spread=600, seed=5, n=12)
    c = camlerp(t, [(BOUNDS[15], 810, 1750, 1.02), (tr, 810, 1750, 1.02), (BOUNDS[16], 810, 1800, 1.1)])
    return cam(w, *c, shake=0.1 if 0 < qq < 1 else 0, t=t), {'confetti': to} if t >= to else {}


def S17(t):
    w = bg_town('day').copy()
    tu, tm, tsm, ts = wt(17, 'under'), wt(17, 'small'), wt(17, 'shiny'), wt(17, 'shiny')
    q = 1 - ease_io(p_(t, tu, tm - tu))
    x, yb, s = 810, 2700, 0.95
    if t >= tu + 0.2:
        draw_duke(w, t, x, yb, s, 'shock' if t < tm + 0.5 else ('soft' if t < ts + 0.3 else 'happy'), bald=True)
    if q > 0.02:
        spr = hair_pile(1250, 1350, GOLD, 15)
        put(w, spr, x, yb + 60, sx=0.35 + 0.65 * q, sy=q, shadow=False)
    if t >= ts - 0.1:
        gx, gy = x - 80, yb - 1040 * s
        qg = p_(t, ts - 0.05, 0.9)
        for k, a in enumerate((20, 65, 110, 155)):
            ln = 330 * math.sin(qg * math.pi)
            if ln > 8:
                put(w, rrect(int(ln) + 8, 16, 8, (255, 255, 255), bevel=4, amb=1.0), gx, gy, ang=a + 40 * qg, shadow=False, anchor='c')
        put(w, star_spr((255, 255, 230)), gx, gy, s=2.2 * math.sin(qg * math.pi) + 0.01, ang=60 * qg, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.2), (tm, 810, 2000, 1.3), (ts - 0.1, 810, 1950, 1.7), (BOUNDS[17], 810, 1950, 1.75)])
    return cam(w, *c), {'flash': 0.6 * max(0, 1 - abs(t - ts - 0.35) / 0.2)}


def S18(t):
    w = bg_town('day').copy()
    tg, tb, tw_, th = wt(18, 'gave'), wt(18, 'button'), wt(18, 'And'), wt(18, 'hug')
    got = t >= tb + 0.15
    q = ease_io(p_(t, tw_, th - tw_))
    if t >= tw_ - 0.1:
        for i, (x0, x1, k, s, yb) in enumerate([(-300, 690, 'mom', 0.62, 2560), (1900, 1190, 'mayor', 0.62, 2560), (-500, 220, 'baker', 0.62, 2640), (2100, 1420, 'grandma', 0.62, 2640)]):
            folk(w, t, lerp(x0, x1, q), yb, s, k, 'happy', hop=26 * abs(math.sin(t * 9 + i)))
    dx = lerp(1080, 900, q); zx = lerp(480, 470, q)
    draw_duke(w, t, dx, 2740, 0.85, 'soft' if t < tb else 'happy', (20, 20) if t < th else (60, 60), bald=True, button=got)
    draw_zoe(w, t, zx, 2790, 0.8, 'happy' if t < th else 'calm', (8, 85) if t < tb + 0.3 else ((8, 60) if t >= th - 0.2 else (8, 8)), buttons=2)
    if not got:
        qb = ease_io(p_(t, tg, tb + 0.15 - tg))
        put(w, button_spr(), lerp(zx + 260, dx - 128, qb), lerp(2330, 2340, qb) - 320 * math.sin(qb * math.pi), s=0.75 - 0.25 * qb, ang=200 * qb, shadow=False, anchor='c')
    sparkles(w, dx - 128, 2340, p_(t, tb + 0.15, 0.9), spread=180, seed=6, size=0.8)
    draw_pinch(w, t, lerp(780, 1060, q), 2850, 0.42, 'cheer', up=True)
    hearts(w, 810, 1700, p_(t, th - 0.1, 1.6), seed=8, n=8, size=1.6)
    c = camlerp(t, [(BOUNDS[17], 780, 2030, 1.3), (tb, 860, 2030, 1.4), (tw_, 830, 2030, 1.3), (th, 810, 2000, 1.08), (BOUNDS[18], 810, 2020, 1.14)])
    return cam(w, *c), {'confetti': th} if t >= th else {}


def S19(t): return side_closeup(t, ls(19), 'cheer', 'day')


def S20(t):
    w = bg_library().copy()
    tb, tl, tk = wt(20, 'bedtime'), wt(20, 'library'), wt(20, 'every')
    put(w, rrect(760, 900, 120, (190, 70, 90), bevel=80, spec=0.4), 810, 2520)
    draw_duke(w, t, 810, 2560, 0.78, 'happy' if int(t * 1.2) % 3 else 'soft', (50, 50), bald=True, button=True)
    put(w, storybook(), 810, 2330 + 8 * math.sin(t * 2), s=0.62, shadow=False)
    for i, (x, k, yb, s) in enumerate([(210, 0, 2740, 0.62), (430, 2, 2860, 0.62), (1190, 3, 2860, 0.62), (1410, 1, 2740, 0.62)]):
        put(w, skid(k), x, yb - (46 * abs(math.sin(t * 6 + i)) if t >= tk else 0), s=s)
    qg = ease_out_back(p_(t, tk + 0.35, 0.4))
    if qg > 0:
        put(w, goose(), 1420, 2330, s=0.5 * qg)
    draw_pinch(w, t, 810, 2880, 0.4, 'calm', shadow=True)
    think(w, 810, 1060, 0.72, p_(t, tb, 0.35), moon_spr(int(t) % 2 == 0), 0.85)
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.35), (tb, 810, 1900, 1.15), (tk, 810, 1950, 1.05), (BOUNDS[20], 810, 1950, 1.07)])
    img = cam(w, *c)
    return img, {'warm': 0.8}


@lru_cache(maxsize=1)
def bed_front():
    from ys_cast import bed
    return bed(True)


def S21(t):
    from ys_cast import bed
    w = bg_bedroom(False).copy()
    tn, ts, ta = wt(21, 'night'), wt(21, 'scared'), wt(21, 'anything')
    put(w, bed(), 780, 2760, s=1.25, shadow=True)
    draw_zoe(w, t, 620, 2800, 0.9, 'happy' if t < wt(21, "I'm") - 0.1 else 'proud' if t < ta + 0.35 else 'fib', (8, 8) if t < ts - 0.2 else (130, 130), shadow=False)
    put(w, bed_front(), 780, 2760, s=1.25, shadow=False)
    draw_pinch(w, t, 1210, 2440, 0.5, 'happy' if t < ta else 'worried', shadow=False)
    c = camlerp(t, [(BOUNDS[20], 800, 1850, 1.1), (ts, 760, 1980, 1.3), (ta, 680, 1980, 1.5), (BOUNDS[21], 680, 1980, 1.55)])
    return cam(w, *c), {}


def S22(t):
    from ys_cast import bed
    w = bg_bedroom(False).copy()
    tb, tg, ti, tgi = wt(22, 'But'), wt(22, 'grow'), wt(22, 'It'), wt(22, 'giggled')
    put(w, bed(), 780, 2760, s=1.25, shadow=True)
    zx, zb, zs = 620, 2800, 0.9
    q = ease_out_back(p_(t, tgi - 0.15, 0.4))
    wig = 60 * math.sin(t * 16) if t >= tgi else 0
    if q > 0.05:  # one lock lifts up, opens its eyes and giggles
        tx, ty = zx + 150 + wig * 0.5, zb - 1330 * zs - 330 * q
        hair_flow(w, [(zx + 10, zb - 900 * zs), (zx - 70 + wig * 0.3, zb - 1300 * zs - 40 * q), (zx + 20 - wig * 0.4, zb - 1330 * zs - 250 * q), (tx, ty)], 250 * q, Z_HAIR, t=t, seed=2, taper=0.25, root=1)
    draw_zoe(w, t, zx, zb, zs, 'nervous' if t < tgi else 'shock', (8, 8) if t < tgi else (60, 60), shadow=False)
    if q > 0.05:
        ex, ey = zx + 45 - wig * 0.15, zb - 1330 * zs - 190 * q
        for sd in (-1, 1):
            put(w, ellipse(74, 80, (255, 255, 255), bevel=12), ex + sd * 46, ey, s=q, shadow=False, anchor='c')
            e = custom(52, 30, lambda d, s: d.arc([4 * s, 4 * s, 48 * s, 50 * s], 200, 340, fill=255, width=int(9 * s)), (30, 20, 25), flat_=True)
            put(w, e, ex + sd * 46, ey + 2, s=q, shadow=False, anchor='c')
        put(w, custom(84, 50, lambda d, s: d.chord([0, -50 * s, 84 * s, 50 * s], 0, 180, fill=255), MOUTH, flat_=True), ex, ey + 84, s=q * (1 + 0.15 * math.sin(t * 26)), shadow=False, anchor='c')
        big_word(w, 'hee hee!', 1010, 1180, p_(t, tgi + 0.02, 1.9), 150, (255, 190, 230), rot=9)
    put(w, bed_front(), 780, 2760, s=1.25, shadow=False)
    draw_pinch(w, t, 1210, 2440, 0.5, 'shock' if t >= tgi else 'worried', shadow=False, up=t >= tgi, hop=100 * math.sin(p_(t, tgi, 0.4) * math.pi))
    c = camlerp(t, [(BOUNDS[21], 640, 1880, 1.7), (tg, 640, 1880, 1.75), (tgi - 0.2, 660, 1800, 1.5), (tgi + 0.25, 780, 1640, 1.16), (BOUNDS[22], 780, 1640, 1.2)])
    fx = {}
    if t >= le(22) + 0.7:
        fx['black'] = 1.0
    return cam(w, *c), fx


def CARD(t): return card_scene(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'lie'), 'tick', 0.3); a(wt(1, 'hair'), 'boom', 0.4); a(wt(1, 'swallowed'), 'rumble', 0.5); a(wt(1, 'hair'), 'whoosh', 0.4)
    a(wt(2, 'grow'), 'rumble', 0.35); a(wt(2, 'Pinch'), 'pop', 0.4)
    a(wt(3, 'flashlight'), 'tick', 0.5); a(wt(3, 'flashlight'), 'sparkle', 0.3); a(wt(3, 'climbed'), 'whoosh', 0.45); a(wt(3, 'in'), 'pop', 0.4)
    a(wt(4, 'bus'), 'pop', 0.4, -0.2); a(wt(4, 'cow'), 'pop', 0.4, -0.2); a(wt(4, 'Dad'), 'pop', 0.4, -0.2); a(wt(4, 'lost'), 'whoosh', 0.45); a(wt(4, 'lost'), 'trombone', 0.3, 0.1)
    a(wt(5, 'deep'), 'wind', 0.3); a(wt(5, 'voice'), 'tick', 0.35)
    for i in (15, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'tick', 0.6); a(ls(i), 'tick', 0.6, 0.26); a(ls(i), 'sparkle', 0.4)
    a(wt(7, 'hugged'), 'sparkle', 0.45); a(wt(7, 'sat'), 'stinger', 0.3)
    a(wt(8, 'fine'), 'tick', 0.3); a(wt(8, 'grew'), 'whoosh', 0.5); a(wt(8, 'grew'), 'rumble', 0.5)
    a(wt(9, 'too'), 'sparkle', 0.25)
    a(wt(10, 'boring'), 'trombone', 0.3)
    a(wt(11, 'made'), 'pop', 0.35); a(wt(11, 'people'), 'pop', 0.35); a(wt(11, 'listened'), 'cheer', 0.3); a(wt(11, 'listened'), 'pop', 0.35)
    a(wt(12, 'real'), 'pop', 0.35)
    a(wt(13, 'buttons'), 'pop', 0.4); a(wt(13, 'buttons'), 'sparkle', 0.35); a(wt(13, 'geese'), 'stinger', 0.4); a(wt(13, 'geese'), 'pop', 0.4, -0.1)
    a(wt(14, 'little'), 'pop', 0.4); a(wt(14, 'shorter'), 'poof', 0.45); a(wt(14, 'shorter'), 'sparkle', 0.4)
    a(wt(16, 'rolled'), 'rolling', 0.5, -0.1); a(wt(16, 'rolled'), 'whoosh', 0.4); a(wt(16, 'town'), 'cheer', 0.45)
    a(wt(17, 'under'), 'whoosh', 0.35); a(wt(17, 'small'), 'pop', 0.4); a(wt(17, 'shiny'), 'flash', 0.4); a(wt(17, 'shiny'), 'sparkle', 0.5)
    a(wt(18, 'gave'), 'whoosh', 0.3); a(wt(18, 'button'), 'pop', 0.45, 0.15); a(wt(18, 'button'), 'sparkle', 0.4, 0.15); a(wt(18, 'hug'), 'cheer', 0.5)
    a(wt(20, 'bedtime'), 'sparkle', 0.4); a(wt(20, 'kid'), 'cheer', 0.25); a(wt(20, 'every'), 'pop', 0.35, 0.35)
    a(wt(21, 'scared'), 'pop', 0.3); a(wt(21, 'anything'), 'tick', 0.35, 0.35)
    a(wt(22, 'giggled'), 'tickle', 0.5); a(wt(22, 'giggled'), 'pop', 0.5, -0.1); a(wt(22, 'giggled'), 'stinger', 0.35, 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
