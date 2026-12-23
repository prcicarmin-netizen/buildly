"""Part two: Cocoa is frozen; Madame Shiver's story; a tiny giggle melts everything."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from icelib import *


@lru_cache(maxsize=1)
def scarf_wrap():
    c = Image.new('RGBA', (700, 300), (0, 0, 0, 0))
    paste(c, rrect(660, 110, 50, SCARF_P, bevel=30, spec=0.5), 350, 120)
    for x in (150, 300, 450):
        paste(c, rrect(16, 100, 7, SCARF_PD, bevel=4), x, 120)
    paste(c, ellipse(150, 120, SCARF_PD, bevel=30, spec=0.5), 560, 110)
    paste(c, rrect(80, 200, 34, SCARF_P, angle=-18, bevel=20, spec=0.5), 600, 200)
    paste(c, rrect(80, 180, 34, SCARF_P, angle=14, bevel=20, spec=0.5), 520, 210)
    return c


def frozen_cocoa(w, t, x, yb, s, scarf=False, melt=0.0, mood='cold'):
    draw_cocoa(w, t, x, yb, s, mood if melt < 0.5 else 'cheer', q=1.0, melt=melt)
    if scarf:
        put(w, scarf_wrap(), x - 10 * s, yb - 470 * s, s=s, shadow=False)


def night(img, q=1.0):
    return Image.blend(img, Image.new('RGBA', img.size, (30, 35, 90, 255)), 0.35 * q)


def S1(t):
    w = snowy(t)
    tl, tms, tfr, tgi = wt(1, 'Last'), wt(1, 'Madame'), wt(1, 'froze'), wt(1, 'giggle')
    draw_shiver(w, t, 1300, GY, 0.65, 'frown', point=t > tms)
    hx, hy = shiver_head(1300, GY, 0.65)
    ice_beam(w, 1300 + 400, hy + 100, 520, GY - 250, p_(t, tms + 0.2, tfr - tms + 0.3), seed=1)
    draw_cocoa(w, t, 520, GY, 0.6, 'cold' if t > tfr else 'shock', q=fz(t, tfr, 0.4))
    draw_max(w, t, 150, GY, 0.6, 'sad' if t > tgi - 0.5 else 'shock', (40, 40))
    c = camlerp(t, [(0, 900, 2050, 1.05), (tfr, 800, 2100, 1.1), (tgi - 0.6, 420, 2450, 1.6), (BOUNDS[1], 420, 2450, 1.65)])
    return ice_tint(cam(w, *c, shake=0.2 if 0 < t - tfr < 0.3 else 0, t=t), 0.4 * ease_io(p_(t, tfr, 0.5))), {}


def S2(t):
    w = snowy(t)
    twr, tsc, tlo, tfa, tcu = wt(2, 'wrapped'), wt(2, 'scarf'), wt(2, 'looked'), wt(2, 'fancy'), wt(2, 'cube')
    frozen_cocoa(w, t, 900, GY, 0.85, scarf=t > tsc)
    if t > tsc:
        poof(w, 900, GY - 300, p_(t, tsc, 0.5), size=0.6, seed=2, col=(220, 190, 255))
    if t > tfa:
        sparkles(w, 900, GY - 400, p_(t, tfa, 1.0), spread=380, seed=3, n=8, size=1.1)
    draw_max(w, t, 380, GY, 0.85, 'happy' if t < tlo else 'soft', (8, 100) if twr < t < tsc + 0.3 else (8, 8))
    c = camlerp(t, [(BOUNDS[1], 700, 2050, 1.2), (tsc, 800, 2200, 1.35), (tfa, 880, 2400, 1.6), (BOUNDS[2], 880, 2420, 1.65)])
    return cam(w, *c), {}


def S3(t):
    w = snowy(t)
    tto, tpu, tno, tdr = wt(3, 'told'), wt(3, 'puddle'), wt(3, 'nothing'), wt(3, 'drip')
    frozen_cocoa(w, t, 1000, GY, 0.75, scarf=True)
    draw_max(w, t, 430, GY, 0.85, 'talk' if t < tno else 'sad', (8, 100) if t < tno else (8, 8))
    if t > tno:
        big_word(w, '...', 1000, 1900, p_(t, tno, 1.3), size=200, col=(200, 220, 255))
    c = camlerp(t, [(BOUNDS[2], 700, 2050, 1.2), (tno - 0.1, 850, 2250, 1.35), (tdr, 950, 2400, 1.55), (BOUNDS[3], 950, 2420, 1.6)])
    return desat(cam(w, *c), 0.2 * p_(t, tno, 0.5)), {}


def S4(t): return cside(t, ls(4), 'cold', confetti=False, q=1.0, faint=True)


def S5(t):
    w = snowy(t)
    tgr, tno, tfr, tic = wt(5, 'grumpy'), wt(5, 'nose'), wt(5, 'froze'), wt(5, 'icicle')
    nose = t > tfr
    draw_max(w, t, 810, GY, 1.0, 'annoyed' if t > tgr else 'sad', (30, 30), nose=nose)
    hx, hy = max_head_xy(810, GY, 1.0)
    if t > tfr:
        sparkles(w, 810, hy + 220, p_(t, tfr, 0.9), spread=180, seed=5, n=6)
    c = camlerp(t, [(BOUNDS[4], 810, 2050, 1.15), (tgr, 810, hy + 300, 1.5), (tno, 810, hy + 250, 1.9), (BOUNDS[5], 810, hy + 250, 2.0)])
    return cam(w, *c, shake=0.15 if 0 < t - tfr < 0.25 else 0, t=t), {}


def S6(t):
    w = palace_bg().copy()
    tma, tpa, tsl, tdo = wt(6, 'marched'), wt(6, 'palace'), wt(6, 'slipped'), wt(6, 'door')
    if t < tsl:
        x = lerp(200, 420, ease_io(p_(t, tma, tsl - tma)))
        draw_max(w, t, x, GY, 0.6, 'determined', (30, 30), nose=True, hop=25 * abs(math.sin(t * 9)))
    else:
        u = ease_out(p_(t, tsl, tdo - tsl + 0.2))
        x = lerp(420, 790, u)
        draw_max(w, t, x, GY - 60 * math.sin(min(1, u * 3) * math.pi) * 0, 0.6, 'shock', (150, 150), nose=True, ang=-70 * math.sin(min(1, u * 1.4) * math.pi / 2) if u < 0.95 else -70, shadow=True)
        gusts(w, t, 1 - p_(t, tsl + 0.6, 0.5), seed=6)
    if t > tdo:
        big_word(w, 'BONK!', 810, 1950, p_(t, tdo + 0.1, 0.9), size=160, col=(150, 210, 255), rot=6)
    c = camlerp(t, [(BOUNDS[5], 810, 1700, 1.0), (tpa, 810, 1750, 1.0), (tsl, 600, 2300, 1.3), (tdo, 800, 2350, 1.35), (BOUNDS[6], 800, 2350, 1.4)])
    return cam(w, *c, shake=0.25 if 0 < t - tdo - 0.1 < 0.3 else 0, t=t), {'snow': 0.5}


def S7(t):
    w = palace_room().copy()
    tqu, tch, tmu, tfr = wt(7, 'quiet'), wt(7, 'chair'), wt(7, 'mug'), wt(7, 'frozen')
    put(w, ice_chair(), 450, GY, s=0.9, shadow=True)
    put(w, shelf_mug(), 1170, 2050, s=1.4, shadow=False)
    draw_max(w, t, 820, GY, 0.55, 'sad', (8, 8), nose=True)
    if t > tfr:
        sparkles(w, 1170, 1850, p_(t, tfr, 1.0), spread=240, seed=7, n=6)
    c = camlerp(t, [(BOUNDS[6], 810, 1950, 1.0), (tqu + 0.3, 810, 1950, 1.05), (tch - 0.1, 500, 2300, 1.35), (tmu - 0.5, 1130, 2050, 1.7), (BOUNDS[7], 1160, 2050, 1.9)])
    return vig(cam(w, *c), 0.3), {}


def flash_room(t, girl_face='happy', spill=0.0, freeze=0.0, laugh=0.0, leave=0.0):
    w = snowy(t)
    put(w, stall_spr(), 1250, GY - 300, s=0.7, shadow=False)
    for k, kd in enumerate((0, 1, 3)):
        x = lerp(1000 + k * 200, 1900 + k * 200, ease_in(leave)) if leave > 0 else 1000 + k * 200
        folk_i(w, t, x, GY, 0.5, kd, 'happy', hop=40 * abs(math.sin(t * 8 + k)) * laugh)
    # the little girl who would become Madame Shiver
    g = skid(2)
    g = icify(g, freeze)
    ground_shadow(w, 480, GY, 260, 40)
    put(w, g, 480, GY, s=0.6, shadow=False)
    put(w, icify(flake_hat(), freeze), 480, GY - g.size[1] * 0.6 + 40, s=0.22, shadow=False)
    if freeze > 0:
        frost(w, 480, GY, 0.6, g.size[0] * 1.1, g.size[1] * 1.05, freeze)
    mx, my = 480 + 120, GY - 330
    if spill <= 0:
        put(w, plain_mug(), mx, my, s=0.5, shadow=False)
    else:
        put(w, plain_mug(), mx + 60 * spill, my + 250 * ease_in(spill), s=0.5, ang=-100 * spill, shadow=False)
        if spill >= 1:
            put(w, ellipse(300, 60, (110, 60, 40), bevel=14, spec=0.8), mx + 70, GY + 10, s=1, shadow=False)
    return w


def S8(t):
    tth, tsa, tli, tsp, tfa = wt(8, 'That'), wt(8, 'said'), wt(8, 'little'), wt(8, 'spilled'), wt(8, 'fair')
    if t < tli - 0.2:
        w = palace_room().copy()
        put(w, shelf_mug(), 1170, 1900, s=1.0, shadow=False)
        draw_shiver(w, t, 700, GY, 0.7, 'talk' if t > tth else 'frown', cane=True)
        draw_max(w, t, 1250, GY, 0.5, 'sad', nose=True)
        hx, hy = shiver_head(700, GY, 0.7)
        c = camlerp(t, [(BOUNDS[7], 900, 2000, 1.15), (tsa, 800, hy + 400, 1.35), (tli, 800, hy + 400, 1.35)])
        return vig(cam(w, *c), 0.3), {}
    w = flash_room(t, spill=ease_in(p_(t, tsp - 0.1, 0.4)))
    if t > tsp + 0.3:
        big_word(w, 'SPLASH!', 650, 2000, p_(t, tsp + 0.3, 0.8), size=140, col=(200, 140, 90), rot=-6)
    c = camlerp(t, [(tli - 0.2, 810, 2150, 1.05), (tsp - 0.2, 650, 2300, 1.35), (BOUNDS[8], 650, 2300, 1.4)])
    return vig(sepia(cam(w, *c)), 0.35), {}


def S9(t):
    tev, tla, tfr, tno, tgi = wt(9, 'Everybody'), wt(9, 'laughed'), wt(9, 'froze'), wt(9, 'Nobody'), wt(9, 'giggle')
    w = flash_room(t, spill=1.0, freeze=fz(t, tfr), laugh=1.0 if tla < t < tno else 0.0, leave=ease_io(p_(t, tno, 1.4)))
    if tla < t < tno + 0.3:
        big_word(w, 'ha ha!', 1200, 1900, p_(t, tla, 1.2), size=130, col=(255, 240, 200), rot=6)
    c = camlerp(t, [(BOUNDS[8], 810, 2150, 1.05), (tfr - 0.2, 600, 2300, 1.3), (tno, 600, 2300, 1.3), (BOUNDS[9], 520, 2350, 1.5)])
    return vig(sepia(cam(w, *c)), 0.35 + 0.2 * p_(t, tno, 1.0)), {}


def S10(t):
    w = palace_room().copy()
    tdi, tan, tsa, tfo = wt(10, 'didn'), wt(10, 'anymore'), wt(10, 'sad'), wt(10, 'her')
    nose_on = t < tan
    draw_max(w, t, 810, GY, 1.0, 'soft' if t > tsa else 'sad', (8, 8), nose=nose_on)
    hx, hy = max_head_xy(810, GY, 1.0)
    if not nose_on:   # the icicle nose melts away
        u = p_(t, tan, 0.8)
        if u < 1:
            put(w, ellipse(50, 70, (150, 210, 255), bevel=14, spec=1.0), 810, hy + 260 + u * 700, s=1, alpha=1 - u, shadow=False, anchor='c')
        poof(w, 810, hy + 180, p_(t, tan, 0.5), size=0.3, seed=10, col=(200, 230, 255))
    c = camlerp(t, [(BOUNDS[9], 810, hy + 300, 1.5), (tan, 810, hy + 260, 1.9), (BOUNDS[10], 810, hy + 260, 2.0)])
    return vig(cam(w, *c), 0.25), {}


def S11(t):
    w = palace_room().copy()
    tsa, tne, twa, two, tjo = wt(11, 'sat'), wt(11, 'next'), wt(11, 'want'), wt(11, 'worst'), wt(11, 'joke')
    put(w, ice_chair(), 560, GY, s=0.9, shadow=True)
    draw_shiver(w, t, 560, GY - 120, 0.62, 'cry' if t < twa else 'frown', cane=False, shadow=False)
    x = lerp(1400, 1070, ease_io(p_(t, tsa - 0.3, tne - tsa + 0.6)))
    draw_max(w, t, x, GY, 0.6, 'talk' if t > twa else 'soft', (8, 100) if t > two else (8, 8), hop=30 * abs(math.sin(t * 8)) if t < tne else 0)
    c = camlerp(t, [(BOUNDS[10], 810, 2050, 1.0), (tne, 810, 2100, 1.1), (two, 830, 2150, 1.25), (BOUNDS[11], 830, 2150, 1.28)])
    return vig(cam(w, *c), 0.25), {}


def S12(t):
    w = palace_room().copy()
    tsn, tsu, tbl, tpu = wt(12, 'snowman'), wt(12, 'summer'), wt(12, 'blinked'), wt(12, 'puddle')
    put(w, ice_chair(), 560, GY, s=0.9, shadow=True)
    face = 'blink' if tbl < t < tpu else ('talk' if t > tpu else 'frown')
    draw_shiver(w, t, 560, GY - 120, 0.62, face, cane=False, shadow=False)
    draw_max(w, t, 1070, GY, 0.6, 'talk' if t < tbl else 'happy', (8, 100) if t < tbl else (8, 8))
    if t > tsn - 0.2 and t < tbl + 0.3:   # a little thought bubble with the joke
        q = ease_out_back(p_(t, tsn - 0.2, 0.3))
        BX, BY = 1150, 1700
        put(w, ellipse(460, 400, (255, 255, 255), bevel=60, spec=0.2), BX, BY, s=q, shadow=False, anchor='c')
        for k in range(2):
            put(w, ellipse(70 - k * 25, 60 - k * 20, (255, 255, 255), bevel=10), BX - 40 + k * 10, BY + 240 + k * 70, s=q, shadow=False, anchor='c')
        if t < tsu:
            put(w, snowman(), BX, BY + 150, s=0.35 * q, shadow=False)
        else:
            m = ease_io(p_(t, tsu, 0.6))
            put(w, snowman(), BX, BY + 150, s=0.35, sy=max(0.05, 1 - m), shadow=False)
            put(w, puddle_spr(260), BX, BY + 160, s=m, shadow=False)
            put(w, ellipse(110, 110, (255, 210, 60), bevel=30), BX + 130, BY - 120, s=1, shadow=False, anchor='c')
    hx, hy = shiver_head(560, GY - 120, 0.62)
    c = camlerp(t, [(BOUNDS[11], 830, 2000, 1.15), (tsn, 900, 2050, 1.15), (tsu + 0.4, 900, 2050, 1.15), (tbl, 600, hy + 330, 1.6), (BOUNDS[12], 600, hy + 330, 1.7)])
    return vig(cam(w, *c), 0.25), {}


def S13(t):
    w = palace_room().copy()
    tli, twi, tgi, tti, tsq = wt(13, 'lip'), wt(13, 'wiggled'), wt(13, 'giggled'), wt(13, 'tiny'), wt(13, 'squeaky')
    put(w, ice_chair(), 560, GY, s=0.9, shadow=True)
    if t < twi:
        face = 'frown'
    elif t < tgi:
        face = 'soft' if int(t * 10) % 2 else 'frown'
    else:
        face = 'giggle'
    draw_shiver(w, t, 560, GY - 120, 0.62, face, cane=False, shadow=False, ang=2 * math.sin(t * 20) if t > tgi else 0)
    hx, hy = shiver_head(560, GY - 120, 0.62)
    if t > tgi:
        big_word(w, 'hee!', 820, hy - 120, p_(t, tgi, 1.0), size=90, col=(255, 190, 220), rot=8)
    if t > tsq:
        big_word(w, 'hee hee!', 360, hy - 80, p_(t, tsq, 1.0), size=80, col=(255, 190, 220), rot=-8)
        sparkles(w, 560, hy, p_(t, tsq, 1.0), spread=300, seed=13, n=6)
    c = camlerp(t, [(BOUNDS[12], 560, hy + 200, 1.9), (twi, 560, hy + 230, 2.3), (tgi, 560, hy + 250, 2.0), (BOUNDS[13], 560, hy + 250, 2.0)])
    img = cam(w, *c)
    warm = 0.15 * ease_io(p_(t, tgi, 1.0))
    return Image.blend(img, Image.new('RGBA', img.size, (255, 200, 150, 255)), warm), {}


def S14(t):
    w = palace_room().copy()
    tha, tdr, tdo, tfe, tco = wt(14, 'hat'), wt(14, 'drip'), wt(14, 'drop'), wt(14, 'fell'), wt(14, 'Cocoa')
    put(w, ice_chair(), 560, GY, s=0.9, shadow=True)
    draw_shiver(w, t, 560, GY - 120, 0.62, 'giggle', cane=False, drip=t > tdr, shadow=False)
    hx, hy = shiver_head(560, GY - 120, 0.62)
    draw_max(w, t, 1250, GY, 0.6, 'happy', (8, 8))
    frozen_cocoa(w, t, 960, GY, 0.55, scarf=True)
    # one warm drop falls from the hat onto Cocoa
    u = p_(t, tdo, tco - tdo + 0.15)
    if 0 < u < 1:
        put(w, ellipse(56, 80, (255, 200, 140), bevel=16, spec=1.0), lerp(560 + 200, 960, u), lerp(hy - 300, GY - 420, ease_in(u)), s=1.2, shadow=False, anchor='c')
    if t > tco + 0.15:
        sparkles(w, 960, GY - 420, p_(t, tco + 0.15, 0.8), spread=200, seed=14, n=6)
    c = camlerp(t, [(BOUNDS[13], 600, hy - 50, 1.5), (tdr, 600, hy - 100, 1.6), (tdo, 700, hy + 300, 1.25), (tco - 0.2, 950, 2350, 1.45), (BOUNDS[14], 950, 2400, 1.6)])
    return cam(w, *c), {}


def S15(t):
    w = palace_room().copy()
    tcr, tsp, top, tst, tag = wt(15, 'Crack'), wt(15, 'split'), wt(15, 'open'), wt(15, 'steaming'), wt(15, 'again')
    m = ml(t, tsp, top - tsp + 0.4)
    if m < 0.5:
        frozen_cocoa(w, t, 810, GY, 0.95, scarf=True, melt=m)
    else:
        draw_cocoa(w, t, 810, GY, 0.95, 'cheer', q=1.0, melt=m, hop=120 * boing(t, tst) if t > tst else 0)
    if t > tcr:
        big_word(w, 'CRACK!', 810, 1750, p_(t, tcr, 0.9), size=190, col=(200, 235, 255), rot=-6)
        for k in range(6):
            a = k * 1.05 + 0.3
            uu = ease_out(p_(t, tsp, 0.6))
            if 0 < uu < 1:
                put(w, icicle_spr(90, 50), 810 + math.cos(a) * 700 * uu, 2300 - math.sin(a) * 500 * uu + 600 * uu * uu, s=1, ang=k * 50, alpha=1 - uu, shadow=False, anchor='c')
    if t > tst:
        steam_curls(w, t, 780, GY - 640, 1.4, n=4)
    c = camlerp(t, [(BOUNDS[14], 810, 2300, 1.4), (tcr, 810, 2300, 1.45), (tst, 810, 2250, 1.3), (BOUNDS[15], 810, 2250, 1.3)])
    return cam(w, *c, shake=0.3 if 0 < t - tcr < 0.3 else 0, t=t), ({'confetti': tst} if t > tst else {})


def S16(t): return cside(t, ls(16), 'cheer', bg='room')


def S17(t):
    w = snowy(t)
    tno, tms, tru, tfa, tco = wt(17, 'Now'), wt(17, 'Madame'), wt(17, 'runs'), wt(17, 'fair'), wt(17, 'cocoa')
    draw_shiver(w, t, 810, GY - 100, 0.6, 'smile' if t < tco else 'giggle', (12, 100), cane=False, shadow=False)
    put(w, stall_spr().crop((0, 520, 900, 1000)), 810, GY - 100, s=1.0, shadow=True)   # counter in front of her
    for k, kd in enumerate((0, 'mom', 1, 'dad', 3)):
        x = 140 + k * 240 if k < 3 else 140 + (k - 3) * 240 + 120
        folk_i(w, t, x, 2790 if k % 2 == 0 else 2740, 0.5 if isinstance(kd, int) else 0.45, kd, 'happy', hop=40 * abs(math.sin(t * 6 + k)) if t > tco else 0)
        if t > tco - 0.2 + 0.08 * k:
            put(w, plain_mug(), x + 90, (2790 if k % 2 == 0 else 2740) - 300, s=0.35, shadow=False)
    draw_max(w, t, 1280, 2790, 0.5, 'happy', (8, 150))
    draw_cocoa(w, t, 1460, 2790, 0.35, 'cheer', hop=40 * abs(math.sin(t * 6)))
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.0), (tfa, 810, 1950, 1.05), (tco, 810, 2150, 1.0), (BOUNDS[17], 810, 2150, 1.0)])
    return cam(w, *c), ({'confetti': tco} if t > tco else {})


def S18(t): return cside(t, ls(18), 'cheer')


def S19(t):
    w = bg_home().copy()
    tni, tba, tsa, tpe, tpl = wt(19, 'night'), wt(19, 'baby'), wt(19, 'saw'), wt(19, 'peas'), wt(19, 'plate')
    put(w, table_spr(900), 810, GY + 40, s=1.0, shadow=True)
    put(w, baby('happy' if t < tpe else 'angry'), 700, GY - 470, s=1.6, shadow=False)
    if t > tpe - 0.2:
        put(w, peas_plate(), 900, GY - 500, s=1.0 * ease_out_back(p_(t, tpe - 0.2, 0.3)), shadow=False)
    draw_cocoa(w, t, 1180, GY, 0.45, 'happy')
    c = camlerp(t, [(BOUNDS[18], 810, 1950, 1.0), (tba, 760, 2050, 1.25), (tpe, 820, 2200, 1.55), (BOUNDS[19], 820, 2200, 1.6)])
    return night(cam(w, *c), 0.6), {}


def S20(t):
    w = bg_home().copy()
    tgr, tfr, two, tig = wt(20, 'grumpy'), wt(20, 'froze'), wt(20, 'whole'), wt(20, 'igloo')
    put(w, table_spr(900), 810, GY + 40, s=1.0, shadow=True)
    if t < tfr:
        put(w, icify(baby('angry'), 0.5 * fz(t, tgr, 0.6)), 700, GY - 470, s=1.6 * (1 + 0.05 * math.sin(t * 14) * (t > tgr)), shadow=False)
    else:
        q = ease_out_back(p_(t, tfr, 0.4))
        put(w, igloo(), 760, GY - 380, s=0.85 * q, sy=1 - 0.15 * boing(t, tig), shadow=False)
        poof(w, 760, GY - 600, p_(t, tfr, 0.6), size=1.0, seed=20)
    put(w, peas_plate(), 1050, GY - 500, s=1.0, shadow=False)
    draw_cocoa(w, t, 1180, GY, 0.45, 'shock' if t > tfr else 'happy')
    c = camlerp(t, [(BOUNDS[19], 820, 2200, 1.5), (tgr, 760, 2200, 1.55), (tfr, 810, 2150, 1.2), (tig, 810, 2150, 1.15), (BOUNDS[20], 810, 2150, 1.15)])
    img = night(cam(w, *c, shake=0.25 if 0 < t - tfr < 0.3 else 0, t=t), 0.6)
    fx = {'black': 1.0} if t >= BOUNDS[20] - 0.1 else {}
    return img, fx


def CARD(t): return icard(t)


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    def fr(tt, g=0.45): a(tt, 'flash', g * 0.6); a(tt, 'pop', g); a(tt, 'wind', g * 0.4, 0.05)
    def mt(tt, g=0.45): a(tt, 'sparkle', g); a(tt, 'pop', g * 0.5)
    a(wt(1, 'Madame') + 0.2, 'whoosh', 0.45); fr(wt(1, 'froze'), 0.5)
    a(wt(2, 'scarf'), 'poof', 0.4); a(wt(2, 'fancy'), 'sparkle', 0.45)
    a(wt(3, 'nothing'), 'wind', 0.3); a(wt(3, 'drip'), 'trombone', 0.3)
    a(ls(4), 'wind', 0.3)
    for i in (16, 18):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.35, 0.05); a(ls(i), 'sparkle', 0.4)
    a(wt(5, 'grumpy'), 'trombone', 0.3); fr(wt(5, 'froze'), 0.45)
    a(wt(6, 'marched'), 'tick', 0.3); a(wt(6, 'slipped'), 'whoosh', 0.5); a(wt(6, 'door') + 0.1, 'boom', 0.45)
    a(wt(7, 'quiet'), 'wind', 0.25); a(wt(7, 'frozen'), 'sparkle', 0.3)
    a(wt(8, 'little') - 0.2, 'whoosh', 0.3); a(wt(8, 'spilled') + 0.2, 'pop', 0.4)
    a(wt(9, 'laughed'), 'cheer', 0.25); fr(wt(9, 'froze'), 0.4); a(wt(9, 'Nobody'), 'wind', 0.25)
    a(wt(10, 'anymore'), 'pop', 0.3); a(wt(10, 'anymore'), 'sparkle', 0.3)
    a(wt(11, 'sat'), 'tick', 0.25)
    a(wt(12, 'summer'), 'sparkle', 0.3); a(wt(12, 'blinked'), 'pop', 0.25)
    a(wt(13, 'wiggled'), 'tick', 0.3); a(wt(13, 'giggled'), 'tickle', 0.45); a(wt(13, 'squeaky'), 'sparkle', 0.4)
    a(wt(14, 'drip'), 'pop', 0.3); a(wt(14, 'drop'), 'whoosh', 0.3); a(wt(14, 'Cocoa') + 0.15, 'sparkle', 0.5)
    a(wt(15, 'Crack'), 'boom', 0.5); a(wt(15, 'split'), 'flash', 0.3); mt(wt(15, 'steaming'), 0.55); a(wt(15, 'again'), 'cheer', 0.3)
    a(wt(17, 'cocoa'), 'cheer', 0.4); a(wt(17, 'cocoa'), 'sparkle', 0.4)
    a(wt(19, 'peas'), 'pop', 0.4)
    a(wt(20, 'grumpy'), 'rumble', 0.4); fr(wt(20, 'froze'), 0.55); a(wt(20, 'igloo'), 'stinger', 0.45)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
