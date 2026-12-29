"""Part two: Madame Glare's tower, the shy little girl in the photo, and Bean comes out."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from shlib import *

BS = (150, 110, 70)


def town(t):
    return bg_town().copy()


def lair(t):
    w = bg_lair().copy()
    for k, x in enumerate((200, 1420)):
        put(w, lamp_post(), x, GY - 300, s=1.2, shadow=False)
    return w


def S1(t):
    w = town(t)
    tgl, tsp, tlo, tsh = wt(1, 'Glare'), wt(1, 'spotlight'), wt(1, 'locked'), wt(1, 'shell')
    lx, ly = draw_spot(w, 150, GY - 100, 0.55)
    beam(w, lx, ly, 1050, GY - 10, 50, 240, 0.35 * (1 - p_(t, tsh, 1.0)))
    draw_shell(w, t, 1050, GY, 0.6, BS, False, 520, thick=True)
    draw_jade(w, t, 1420, GY, 0.85, 'sad', (30, 30), flip=True)
    if t > tlo:
        big_word(w, 'Clonk.', 1050, GY - 600, p_(t, tlo, 0.9), size=120, col=(255, 230, 90), rot=-6)
    c = camlerp(t, [(0, 810, 2000, 1.0), (tsp, 800, 2050, 1.05), (tlo, 1150, 2300, 1.4), (BOUNDS[1], 1150, 2300, 1.45)])
    return cam(w, *c), {}


def S2(t): return bside(t, ls(2), 'flat', bg='town', shelled=True)


def S3(t):
    w = town(t)
    w = Image.blend(w, Image.new('RGBA', w.size, (60, 50, 120, 255)), 0.35)
    tfo, tbr, tli, tto, tla = wt(3, 'followed'), wt(3, 'bright'), wt(3, 'light'), wt(3, 'tower'), wt(3, 'lamps')
    put(w, lamp_tower(), 1150, GY - 380, s=1.1, shadow=False)
    beam(w, 1150, GY - 1650, 300, GY - 20, 50, 380, 0.3 + 0.05 * math.sin(t * 4))
    jx = lerp(250, 650, p_(t, ls(3), le(3) - ls(3)))
    draw_jade(w, t, jx, GY, 0.85, 'determined', (8, 8), hop=25 * abs(math.sin(t * 7)))
    if t > tla:
        sparkles(w, 1150, GY - 1300, p_(t, tla, 1.0), spread=400, seed=31, n=8)
    c = camlerp(t, [(BOUNDS[2], 600, 2050, 1.05), (tli, 700, 2000, 1.0), (tto, 1050, 1750, 1.15), (BOUNDS[3], 1100, 1750, 1.2)])
    return cam(w, *c), {}


def S4(t):
    w = lair(t)
    tin, tgl, tev, tto, tsp = wt(4, 'Inside'), wt(4, 'glowing'), wt(4, 'Even'), wt(4, 'toaster'), wt(4, 'spotlight')
    put(w, table_spr(1200), 810, GY, s=1.0)
    put(w, toaster(True), 810, GY - 560, s=1.2, shadow=False)
    if t > tsp - 0.3:
        beam(w, 810 + 96, GY - 1000, 1300, GY - 560, 30, 160, 0.45)
    for k, x in enumerate((200, 1420)):
        put(w, with_alpha(ellipse(300, 300, (255, 240, 160), bevel=10, spec=0.0), 0.25 + 0.1 * math.sin(t * 5 + k)), x, GY - 1520, s=1.0, shadow=False, anchor='c')
    if t > tto:
        big_word(w, 'Ding!', 810, GY - 1400, p_(t, tto, 0.9), size=130, col=(255, 240, 150), rot=6)
    c = camlerp(t, [(BOUNDS[3], 810, 1900, 1.0), (tev, 810, 2100, 1.2), (tto, 810, GY - 800, 1.6), (BOUNDS[4], 810, GY - 800, 1.65)])
    return cam(w, *c), {}


def stage_scene(t, lit=True):
    w = bg_lair().copy()
    put(w, stage(), 810, GY - 40, s=1.5, shadow=False)
    return w


def S5(t):
    w = stage_scene(t)
    tbe, tti, tsh, tbi, tst = wt(5, 'Bean'), wt(5, 'tiny'), wt(5, 'shell'), wt(5, 'big'), wt(5, 'stage')
    beam(w, 810, -100, 810, GY - 250, 40, 300, 0.35)
    draw_shell(w, t, 810, GY - 250, 0.5, BS, False, 520, thick=True)
    draw_jade(w, t, 1350, GY, 0.8, 'shock' if t > tbe else 'happy', (40, 40) if t > tbe else (8, 8), flip=True)
    c = camlerp(t, [(BOUNDS[4], 810, 1900, 1.0), (tbe, 900, 2200, 1.3), (tti, 810, GY - 420, 1.9), (tbi, 810, 2000, 1.0), (BOUNDS[5], 810, 2000, 1.0)])
    return cam(w, *c), {}


def S6(t):
    w = stage_scene(t)
    tkn, tkn2, tsa, tno, tho = wt(6, 'knocked'), wt(6, 'Knock'), wt(6, 'said'), wt(6, 'nobody'), wt(6, 'home')
    draw_shell(w, t, 700, GY - 250, 0.5, BS, False, 520, thick=True)
    knock = t > tkn and int((t - tkn) * 5) % 2 == 0 and t < tsa
    hx, hy = draw_jade(w, t, 1050, GY - 250, 0.8, 'blank' if t > tho else 'happy', (8, 70 if knock else 40), flip=True)
    if tkn2 < t < tno:
        big_word(w, 'Knock knock!', 900, GY - 1550, p_(t, tkn2, 0.8), size=120, col=(255, 255, 255), rot=-5)
    if t > tno:
        big_word(w, "Nobody's home!", 700, GY - 750, p_(t, tno, 1.0), size=110, col=(255, 230, 120), rot=6)
    c = camlerp(t, [(BOUNDS[5], 880, 2150, 1.2), (tno, 760, 2100, 1.3), (BOUNDS[6], 820, 2100, 1.25)])
    return cam(w, *c), {}


def S7(t):
    w = stage_scene(t)
    tti, tsi, tro = wt(7, 'tickling'), wt(7, 'singing'), wt(7, 'rocked')
    rock = 10 * math.sin(t * 9) if t > tro else 0
    draw_shell(w, t, 700, GY - 250, 0.5, BS, False, 520, thick=True, ang=rock)
    sing = t > tsi
    arms = (8, int(110 + 40 * math.sin(t * 20))) if tti < t < tsi else ((150, 150) if sing else (8, 8))
    draw_jade(w, t, 1050, GY - 250, 0.8, ('sing' if int(t * 6) % 2 else 'happy') if sing else 'giggle' if t > tti else 'happy', arms, flip=True)
    if tti < t < tsi:
        put(w, ellipse(60, 240, (255, 120, 170), angle=30 + 20 * math.sin(t * 20), bevel=20, spec=0.8), 840, GY - 520, s=1.0, shadow=False)
        big_word(w, 'Tickle tickle!', 850, GY - 1500, p_(t, tti, 0.8), size=110, col=(255, 200, 230), rot=-5)
    if sing:
        big_word(w, 'La la laaa!', 1000, GY - 1500, p_(t, tsi, 0.8), size=120, col=(160, 230, 255), rot=5)
    c = camlerp(t, [(BOUNDS[6], 860, 2150, 1.2), (tro, 760, 2350, 1.5), (BOUNDS[7], 760, 2350, 1.5)])
    return cam(w, *c), {}


def S8(t):
    w = bg_lair().copy()
    tph, tli, tsh, tba = wt(8, 'photo'), wt(8, 'little'), wt(8, 'shell'), wt(8, 'back')
    draw_jade(w, t, 1250, GY, 0.9, 'shock' if t > tph else 'happy', (60, 40), flip=True)
    put(w, glare_photo(), 700, GY - 700, s=1.5, shadow=False)
    if t > tsh:
        sparkles(w, 700, GY - 1250, p_(t, tsh, 0.9), spread=200, seed=41, n=6, size=0.7)
    c = camlerp(t, [(BOUNDS[7], 900, 2000, 1.0), (tph, 750, GY - 1150, 1.5), (tsh, 700, GY - 1300, 1.9), (BOUNDS[8], 700, GY - 1250, 1.85)])
    return cam(w, *c), {}


def S9(t):
    w = bg_lair().copy()
    tth, tgl, tsh, tye = wt(9, "That"), wt(9, 'Glare'), wt(9, 'shell'), wt(9, 'year')
    gx = lerp(-400, 450, ease_out(p_(t, ls(9) - 0.2, 0.7)))
    hx, hy = draw_glare(w, t, gx, GY, 0.9, 'soft')
    draw_jade(w, t, 1300, GY, 0.85, 'shock', (40, 40), flip=True)
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.0), (tgl, 600, hy + 320, 1.4), (BOUNDS[9], 560, hy + 320, 1.5)])
    return cam(w, *c), {}


def S10(t):
    w = bg_lair().copy()
    tno, tgo = wt(10, 'nobody'), wt(10, 'gone')
    hx, hy = draw_glare(w, t, 700, GY, 0.95, 'cry' if t > tno else 'soft')
    img = cam(w, 700, hy + 300, 1.5 + 0.2 * ease_io(p_(t, ls(10), le(10) - ls(10))))
    return gloom(img, 0.3 * p_(t, tgo, 0.6)), {}


def S11(t):
    w = town(t)
    tma, tlo, tmi = wt(11, 'make'), wt(11, 'looked'), wt(11, 'missed')
    hx, hy = draw_glare(w, t, 380, GY, 0.85, 'talk' if int(t * 7) % 2 == 0 else 'soft', (12, 70))
    lx, ly = draw_spot(w, 600, GY, 0.55)
    tx = 1200 + 250 * math.sin(t * 2.2)
    beam(w, lx, ly, tx, GY - 20, 50, 260, 0.35)
    for k, (x, kind) in enumerate(((1000, 'mom'), (1300, 'dad'), (1550, 'baker'))):
        folk_n(w, t, x, GY, 0.6, kind, 'shock' if abs(x - tx) < 200 else 'happy')
    c = camlerp(t, [(BOUNDS[10], 810, 2000, 1.0), (tmi, 810, 2000, 1.0), (BOUNDS[11], 810, 2000, 1.0)])
    return cam(w, *c), {}


def S12(t):
    w = bg_lair().copy()
    tsa, tse, tsp, tne, tfr = wt(12, 'said'), wt(12, 'seen'), wt(12, 'spotlight'), wt(12, 'needs'), wt(12, 'friend')
    hx, hy = draw_glare(w, t, 400, GY, 0.85, 'soft')
    jx, jy = draw_jade(w, t, 1150, GY, 0.9, tface(t, tsa, le(12), 'happy', 'talk'), (8, 8), flip=True)
    if t > tfr:
        sparkles(w, 1150, jy - 300, p_(t, tfr, 1.0), spread=300, seed=51, n=7)
        put(w, with_alpha(ellipse(160, 140, (255, 120, 150), bevel=30, spec=0.6), 0.9 * p_(t, tfr, 0.3)), 800, GY - 1500, s=1.0, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[11], 810, 2000, 1.0), (tse, 1100, jy + 300, 1.4), (tfr, 810, 2000, 1.0), (BOUNDS[12], 810, 2000, 1.0)])
    return cam(w, *c), {}


def S13(t):
    w = bg_lair().copy()
    ttu, tof, tli, tlo, tsm = wt(13, 'turned'), wt(13, 'off'), wt(13, 'light'), wt(13, 'looked'), wt(13, 'smiled')
    on = t < tof
    lx, ly = draw_spot(w, 250, GY, 0.55, on=on)
    if on:
        beam(w, lx, ly, 750, GY - 20, 50, 300, 0.4)
    hx, hy = draw_glare(w, t, 750, GY, 0.85, 'shock' if not on else 'soft')
    draw_jade(w, t, 1300, GY, 0.9, 'happy' if t > tsm else 'determined', (8, 60) if ttu < t < tof + 0.3 else (8, 8), flip=True)
    if t > tof:
        big_word(w, 'Click.', 300, GY - 900, p_(t, tof, 0.8), size=120, col=(255, 255, 255), rot=-6)
    c = camlerp(t, [(BOUNDS[12], 810, 2000, 1.0), (tof, 600, 2050, 1.1), (tsm, 1050, 2050, 1.2), (BOUNDS[13], 1100, 2050, 1.2)])
    img = cam(w, *c)
    if not on:
        img = Image.blend(img, Image.new('RGBA', img.size, (255, 200, 150, 255)), 0.1)
    return img, {}


def S14(t):
    w = bg_lair().copy()
    tse = wt(14, 'see')
    hx, hy = draw_jade(w, t, 810, GY, 1.0, 'happy', (8, 8))
    if t > tse:
        big_word(w, 'I see you.', 810, hy - 480, p_(t, tse, 1.0), size=150, col=(255, 220, 80), rot=-3)
        sparkles(w, 810, hy - 480, p_(t, tse, 1.2), spread=350, seed=61, n=6, size=0.8)
    c = camlerp(t, [(BOUNDS[13], 810, hy + 150, 1.3), (BOUNDS[14], 810, hy + 150, 1.4)])
    return cam(w, *c), {}


def S15(t):
    w = bg_lair().copy()
    tch, tpi, tpo, tsh, tpe = wt(15, 'cheeks'), wt(15, 'pink'), wt(15, 'pop'), wt(15, 'shell'), wt(15, 'peeked')
    gx = 810
    if t < tpo or t > tpe:
        hx, hy = draw_glare(w, t, gx, GY, 0.9, 'shy' if t > tpe else 'soft', red=0.5 * p_(t, tpi, 0.4) if t < tpo else 0)
        if t < tpo:
            blush(w, gx, GY - GLARE_HEAD * 0.9 + 60, 0.9, p_(t, tch, 0.4))
        else:
            poof(w, gx, GY - 700, p_(t, tpe, 0.5), size=1.2, seed=71)
            blush(w, gx, GY - GLARE_HEAD * 0.9 + 60, 0.9, 1.0)
    else:
        draw_shell(w, t, gx, GY, 1.4, GOWN, True, 700, sx=0.6 + 0.4 * ease_out_back(p_(t, tpo, 0.3)), ang=5 * math.sin(t * 14))
        poof(w, gx, GY - 300, p_(t, tpo, 0.5), size=1.2, seed=72)
        big_word(w, 'Pop!', gx, GY - 1000, p_(t, tpo, 0.8), size=150, col=(255, 230, 90), rot=6)
    if t < tpo:
        c = (gx, GY - 1300, 1.5)
    elif t < tpe:
        c = (gx, 2250, 1.3)
    else:
        c = (gx, GY - 1300, 1.5)
    return cam(w, *c), {}


def S16(t):
    w = bg_lair().copy()
    tsm = wt(16, 'smiled')
    hx, hy = draw_glare(w, t, 810, GY, 0.9, 'smile' if t > tsm else 'shy')
    blush(w, 810, GY - GLARE_HEAD * 0.9 + 60, 0.9, 1.0 - 0.5 * p_(t, tsm, 0.5))
    if t > tsm:
        sparkles(w, 810, hy - 200, p_(t, tsm, 1.0), spread=350, seed=81, n=8)
    return cam(w, 810, hy + 300, 1.6 + 0.1 * p_(t, ls(16), le(16) - ls(16))), {}


def S17(t):
    w = stage_scene(t)
    tsh, tst, twi, tpo, tbe = wt(17, 'shell'), wt(17, 'stage'), wt(17, 'wiggled'), wt(17, 'popped'), wt(17, 'Bean')
    if t < tpo:
        wig = 12 * math.sin(t * 30) if t > twi else 0
        draw_shell(w, t, 810, GY - 250, 0.5, BS, False, 520, thick=True, ang=wig)
    else:
        draw_bean(w, t, 810, GY - 250, 0.55, 'cheer', hop=300 * boing(t, tpo))
        poof(w, 810, GY - 400, p_(t, tpo, 0.5), size=0.8, seed=91)
        sparkles(w, 810, GY - 700, p_(t, tpo, 1.0), spread=300, seed=92, n=7)
    draw_jade(w, t, 1350, GY, 0.8, 'cheer' if t > tpo else 'shock', (150, 150) if t > tpo else (40, 40), flip=True)
    c = camlerp(t, [(BOUNDS[16], 900, 2100, 1.1), (twi, 810, GY - 450, 1.7), (BOUNDS[17], 850, 2250, 1.3)])
    return cam(w, *c), ({'confetti': tpo} if t > tpo else {})


def S18(t): return bside(t, ls(18), 'cheer', bg='lair')


def S19(t):
    w = bg_lair().copy()
    tru, tpu, tso, tni = wt(19, 'runs'), wt(19, 'puppet'), wt(19, 'soft'), wt(19, 'night')
    put(w, puppet_stage(), 810, GY - 300, s=1.2, shadow=False)
    put(w, with_alpha(ellipse(520, 520, (255, 190, 130), bevel=10, spec=0.0), 0.3), 810, GY - 900, s=1.0, shadow=False, anchor='c')
    draw_bean(w, t, 810, GY - 1000, 0.3, 'cheer', hop=40 * abs(math.sin(t * 6)), shadow=False)
    draw_glare(w, t, 1420, GY, 0.7, 'smile', (12, 12))
    for k, (x, kid_) in enumerate(((300, 0), (560, 3), (1060, 1))):
        folk_n(w, t, x, GY, 0.6, kid_, 'laugh', hop=30 * abs(math.sin(t * 6 + k)))
    if t > tni:
        put(w, spotlight(True, True), 150, GY - 1200, s=0.25, shadow=False)
    c = camlerp(t, [(BOUNDS[18], 810, 2000, 1.0), (tpu, 810, 1950, 1.05), (BOUNDS[19], 810, 1950, 1.05)])
    return cam(w, *c), {}


def S20(t): return bside(t, ls(20), 'cheer', bg='lair')


def S21(t):
    w = bg_bedroom().copy()
    tba, tme, tpu, tsh = wt(21, 'baby'), wt(21, 'met'), wt(21, 'puppy'), wt(21, 'shy')
    put(w, baby('happy'), 600, GY, s=1.6, shadow=True)
    if t > tpu - 0.3:
        px = lerp(1800, 1150, ease_out(p_(t, tpu - 0.3, 0.5)))
        put(w, puppy(), px, GY, s=1.4, shadow=True)
    if t > tsh:
        blush(w, 600, GY - 1000, 1.5, p_(t, tsh, 0.3))
        shy_lines(w, 600, GY - 1350, p_(t, tsh, 1.2))
    c = camlerp(t, [(BOUNDS[20], 810, 2150, 1.1), (tpu, 900, 2250, 1.2), (tsh, 700, 2250, 1.35), (BOUNDS[21], 700, 2250, 1.35)])
    return cam(w, *c), {}


def S22(t):
    w = bg_bedroom().copy()
    tsh, tca, tdo = wt(22, 'shell'), wt(22, 'came'), wt(22, 'doorbell')
    put(w, puppy(), 1150, GY, s=1.3, shadow=True)
    if t < tsh:
        put(w, baby('happy'), 600, GY, s=1.6, shadow=True)
    else:
        put(w, doorbell_shell(), 600, GY + 30, s=1.0, sx=0.6 + 0.4 * ease_out_back(p_(t, tsh, 0.3)), shadow=False)
        poof(w, 600, GY - 200, p_(t, tsh, 0.5), size=0.9, seed=101)
    if t > tdo:
        big_word(w, 'Ding dong!', 700, GY - 700, p_(t, tdo, 1.0), size=140, col=(255, 230, 90), rot=-6)
        sparkles(w, 770, GY - 150, p_(t, tdo, 0.8), spread=150, seed=102, n=5, size=0.6)
    c = camlerp(t, [(BOUNDS[21], 810, 2300, 1.3), (tdo, 700, 2400, 1.6), (BOUNDS[22], 700, 2400, 1.65)])
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return cam(w, *c), fx


def CARD(t): return jcard(t, 'lair')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'spotlight'), 'flash', 0.35); a(wt(1, 'locked'), 'boom', 0.35)
    a(ls(2), 'trombone', 0.25, 0.2)
    a(wt(3, 'bright'), 'flash', 0.3); a(wt(3, 'tower'), 'sparkle', 0.4)
    a(wt(4, 'glowing'), 'sparkle', 0.35); a(wt(4, 'toaster'), 'tick', 0.45); a(wt(4, 'spotlight'), 'flash', 0.35)
    a(wt(5, 'Bean'), 'stinger', 0.25)
    a(wt(6, 'knocked'), 'tick', 0.5); a(wt(6, 'Knock'), 'tick', 0.5); a(wt(6, 'knock', 1), 'tick', 0.5); a(wt(6, 'home'), 'trombone', 0.35)
    a(wt(7, 'tickling'), 'tickle', 0.4); a(wt(7, 'singing'), 'sparkle', 0.3); a(wt(7, 'rocked'), 'rolling', 0.35)
    a(wt(8, 'photo'), 'stinger', 0.25); a(wt(8, 'shell'), 'sparkle', 0.3)
    a(wt(9, 'Glare'), 'whoosh', 0.3)
    a(wt(12, 'friend'), 'sparkle', 0.4)
    a(wt(13, 'off'), 'tick', 0.55)
    a(wt(14, 'see'), 'sparkle', 0.45)
    a(wt(15, 'pink'), 'tickle', 0.25); a(wt(15, 'pop'), 'pop', 0.55); a(wt(15, 'peeked'), 'pop', 0.45)
    a(wt(16, 'smiled'), 'sparkle', 0.45)
    a(wt(17, 'wiggled'), 'rolling', 0.35); a(wt(17, 'popped'), 'pop', 0.6); a(wt(17, 'Bean'), 'cheer', 0.4)
    for i in (18, 20):
        a(ls(i), 'pop', 0.45, -0.05); a(ls(i) + 0.2, 'sparkle', 0.4); a(ls(i), 'cheer', 0.25, 0.1); a(ls(i) + 0.3, 'whoosh', 0.3)
    a(wt(19, 'puppet'), 'cheer', 0.3); a(wt(19, 'night'), 'sparkle', 0.3)
    a(wt(21, 'puppy'), 'whoosh', 0.3); a(wt(21, 'shy'), 'tickle', 0.3)
    a(wt(22, 'shell'), 'pop', 0.55); a(wt(22, 'doorbell'), 'tick', 0.5); a(wt(22, 'doorbell'), 'tick', 0.5, 0.3); a(wt(22, 'doorbell'), 'stinger', 0.3, 0.6)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b + 0.4, 'sparkle', 0.4); a(b + 0.9, 'sparkle', 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
