"""Part two: Hop floats away; Mister Gotcha is scared of everything."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from plib import *
from base_cast import pigeon
from lh_cast import sock

GY = 2760


def square(w):
    for k, x in enumerate((140, 1480)):
        put(w, lamp_post(True), x, 2500, s=0.8, shadow=False)
    return w


def hop_wave(w, t, x, yb, s, mood='happy', puff=1.0, wave=False, ang=0.0):
    draw_hop(w, t, x, yb, s, mood, puff=puff, ang=ang, shadow=False)
    if wave:
        a = 40 * math.sin(t * 12)
        put(w, rrect(60, 220, 28, FROG_D, bevel=16), x + 420 * s, yb - 620 * s, s=s, ang=-30 + a, shadow=False, anchor='c')


@lru_cache(maxsize=4)
def butterfly(flap=0, col=(255, 150, 200)):
    c = Image.new('RGBA', (220, 180), (0, 0, 0, 0))
    an = (8, 40)[flap]
    for sd in (-1, 1):
        paste(c, ellipse(100, 120, col, angle=sd * an, bevel=24, spec=0.6), 110 + sd * 52, 80)
    paste(c, ellipse(30, 110, INK, bevel=8), 110, 90)
    return c


def S1(t):
    w = square(bg_town('day').copy())
    tl, tg, tsc, th, tfl, ta = wt(1, 'Last'), wt(1, 'Gotcha'), wt(1, 'scared'), wt(1, 'Hop'), wt(1, 'floated'), wt(1, 'away')
    top = 2700 - 790 * 0.85
    put(w, spring_spr(8, 650), 1150, top + 40, s=0.85, shadow=False)
    put(w, spider('grin', blink=int(t * 3) % 5 == 0), 1150, top - 650 * 0.85 - 250, s=0.95, ang=6 * math.sin(t * 3), shadow=False, anchor='c')
    put(w, box_spr(True), 1150 + 100 * 0.85, 2700, s=0.85)
    draw_june(w, t, 380, 2840, 0.8, 'shock' if t < tfl else 'sad', (8, 150) if t > tfl else (60, 60), shoes=False)
    pf = 0.4 + 0.6 * ease_out_back(p_(t, tsc - 0.1, 0.5))
    rise = ease_io(p_(t, tfl - 0.2, ta - tfl + 1.4))
    draw_hop(w, t, 720, 2840 - 2600 * rise, 0.55 + 0.35 * pf, 'scared', puff=pf, shadow=rise < 0.05)
    c = camlerp(t, [(0, 900, 2000, 1.05), (tg, 1050, 1700, 1.05), (th, 750, 2200, 1.25), (tfl, 700, 1700, 1.0), (BOUNDS[1], 700, 1450, 1.0)])
    return sepia(cam(w, *c)) if t < tl + 0.6 else cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tp, th, tb, tho, tba = wt(2, 'puff'), wt(2, 'Hop'), wt(2, 'big'), wt(2, 'hot'), wt(2, 'balloon')
    for k, (x, kind) in enumerate(((300, 'baker'), (700, 'grandma'), (1100, 'mayorb'), (1400, 'teacher'))):
        pfolk(w, t, x, 2840, 0.4, kind, 'shock', puff=0.0 if t < tp else ease_out_back(p_(t, tp - 0.1 + k * 0.08, 0.4)))
    hx = 810 + 120 * math.sin(t * 0.6)
    hop_wave(w, t, hx, 1150 + 40 * math.sin(t * 1.3), 1.0, 'scared', 1.0, ang=6 * math.sin(t * 0.9))
    q = ease_out(p_(t, tho - 0.3, 0.8))
    if q > 0:   # a real hot air balloon drifts in for scale
        bx = lerp(1900, 1350, q)
        put(w, ellipse(560, 640, (255, 120, 90), bevel=120, spec=0.8), bx, 600, s=1.0, shadow=False, anchor='c')
        for k in range(3):
            put(w, rrect(70, 640, 30, (255, 220, 90), bevel=20, spec=0.5), bx - 160 + k * 160, 600, s=1.0, shadow=False, anchor='c')
        put(w, rrect(160, 120, 20, (160, 110, 70), bevel=16), bx, 1080, s=1.0, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[1], 810, 2300, 1.15), (th, 810, 1800, 1.0), (tb, 810, 1300, 1.05), (tho, 1000, 1100, 1.05), (BOUNDS[2], 1000, 1100, 1.05)])
    return cam(w, *c), {}


def S3(t): return hside(t, ls(3), 'scared', 'day', confetti=False, puff=1.0)


def S4(t):
    w = bg_town('day', houses=True).copy()
    tc, tt, th, td, tp, tw = wt(4, 'climbed'), wt(4, 'tower'), wt(4, 'Hop'), wt(4, 'drifted'), wt(4, 'past'), wt(4, 'waved')
    put(w, clock_tower(), 810, 2850, s=1.0, shadow=False)
    q = ease_io(p_(t, tc - 0.2, tt - tc + 0.6))
    draw_june(w, t, 1000 - 190 * q, lerp(2850, 1050, q), 0.42, 'determined' if t < tw else 'giggle', (150, 150) if t > tw else (60, 140), shoes=False, shadow=False)
    hx = lerp(-500, 2200, p_(t, th - 0.3, BOUNDS[4] - th + 0.6))
    hop_wave(w, t, hx, 900, 0.7, 'happy' if t > tw else 'scared', 1.0, wave=t > tw - 0.1)
    c = camlerp(t, [(BOUNDS[3], 810, 2300, 1.0), (tc, 850, 2100, 1.0), (tt, 810, 1200, 1.0), (td, 810, 1000, 1.05), (BOUNDS[4], 810, 1000, 1.05)])
    return cam(w, *c), {}


def S5(t):
    w = bg_town('day').copy()
    tb, tt, tr, ts, th, tbo, tpi = wt(5, 'baker'), wt(5, 'threw'), wt(5, 'rope'), wt(5, 'sausages'), wt(5, 'Hop'), wt(5, 'bounced'), wt(5, 'pigeon')
    pfolk(w, t, 500, 2840, 0.62, 'baker', 'happy' if t < ts else 'shock')
    q = p_(t, tt - 0.1, 1.1)
    if q > 0:
        sy = 2100 - 1300 * math.sin(min(1, q) * math.pi * 0.8) + 600 * max(0, q - 0.6)
        put(w, sausages(7), 700 + 200 * q, sy, s=0.8, ang=-40 + 80 * q, shadow=False, anchor='c')
    else:
        put(w, sausages(7), 560, 2200, s=0.5, ang=-70, shadow=False, anchor='c')
    hit = tbo
    hx = 900 + 80 * math.sin(t * 0.7) + (600 * p_(t, hit, 1.2))
    hy = 700 - 300 * p_(t, hit, 1.2) + 200 * math.sin(p_(t, hit, 0.4) * math.pi) * -1
    hop_wave(w, t, hx, hy + 600, 0.7, 'scared', 1.0, ang=-30 * p_(t, hit, 0.6))
    if t < hit:
        px = lerp(1900, hx, ease_io(p_(t, th - 0.6, hit - th + 0.6)))
        put(w, pigeon(int(t * 8) % 2), px, 500, s=0.8, shadow=False, anchor='c')
    else:
        q2 = p_(t, hit, 1.0)
        put(w, pigeon(int(t * 16) % 2), hx - 300 - 600 * q2, 500 + 900 * q2 ** 2, s=0.8, ang=360 * q2, shadow=False, anchor='c')
        big_word(w, 'BOING!', hx - 100, 200, p_(t, hit, 0.7), size=140)
    c = camlerp(t, [(BOUNDS[4], 700, 2000, 1.0), (tr, 800, 1600, 1.0), (th, 1000, 1000, 1.0), (tpi, 1000, 1000, 1.0), (BOUNDS[5], 1050, 1000, 1.0)])
    return cam(w, *c), {}


def gotcha_house(w):
    put(w, puffy_house(0, (130, 90, 170)), 1000, 2860, s=1.6, shadow=False)
    put(w, window_spr(), 1000, 1700, s=0.75, shadow=False, anchor='c')
    return w


def S6(t):
    w = gotcha_house(bg_town('dusk', houses=True).copy())
    tw, tbl, tr, tm, twi = wt(6, 'wind'), wt(6, 'blew'), wt(6, 'right'), wt(6, 'Mister'), wt(6, 'window')
    q = ease_in(p_(t, tbl - 0.2, twi - tbl + 0.5)) if 'ease_in' in globals() else p_(t, tbl - 0.2, twi - tbl + 0.5) ** 2
    hx, hy = lerp(-300, 1000, q), lerp(900, 1700, q)
    squish = p_(t, twi + 0.25, 0.2)
    if squish <= 0:
        draw_hop(w, t, hx, hy + 450, 0.75 - 0.35 * q, 'scared', puff=1.0, ang=-20 * q, shadow=False)
    else:
        put(w, hop_frog('shock', 4), 1000, 1700 + 330 * 0.42, s=0.42, sx=0.8, sy=1.1, shadow=False)
        big_word(w, 'SQUEAK!', 1000, 1150, p_(t, twi + 0.25, 0.8), size=130)
    c = camlerp(t, [(BOUNDS[5], 700, 1500, 1.0), (tbl, 700, 1500, 1.0), (twi, 1000, 1650, 1.3), (BOUNDS[6], 1000, 1650, 1.35)])
    return cam(w, *c), ({'wind': True} if t < twi + 0.3 else {})


def lair():
    return bg_lair().copy()


GX, GB, GS = 1100, 2800, 0.8


def S7(t):
    w = lair()
    tg, ty, tbu, tv, tsh = wt(7, 'Gotcha'), wt(7, 'yelled'), wt(7, 'But'), wt(7, 'voice'), wt(7, 'shaking')
    ext = scare_ext(t, tg + 0.1, 0.7) if t < tbu else 0.75
    jit = 14 * math.sin(t * 50) if t > tsh - 0.2 else 0
    face = 'yell' if t < tbu else 'worried'
    draw_gotcha(w, t, GX + jit, GB, GS, face, (130, 30) if t < tbu else (40, 40), ext=ext)
    hx, hy = GX - 420, 1100 + 30 * math.sin(t * 1.5)
    hpos = got_head(GX, GB, GS, ext)
    put(w, rrect(6, 900, 3, (240, 240, 240)), hx + 60, hy + 700, s=1.0, ang=-25, shadow=False, anchor='c')
    draw_hop(w, t, hx, hy + 300, 0.42, 'scared', puff=1.0, shadow=False)
    draw_june(w, t, 360, GB, 0.82, 'shock' if t < tbu else 'soft', (60, 60), shoes=False)
    if tg - 0.1 < t < tbu:
        gasp(w, t, tg - 0.1, 760, 900, 'GOTCHA!', 140, (255, 120, 120), -5)
    c = camlerp(t, [(BOUNDS[6], 810, 1800, 1.0), (tg, 900, 1700, 1.05), (tbu, 1000, 1500, 1.2), (tsh, GX, 1250, 1.55), (BOUNDS[7], GX, 1250, 1.6)])
    return cam(w, *c), {}


def S8(t):
    w = lair()
    ts, tu, tc, tp = wt(8, 'saw'), wt(8, 'Under'), wt(8, 'coat'), wt(8, 'puffed')
    puffed = t > tp - 0.1
    jit = 10 * math.sin(t * 50)
    draw_gotcha(w, t, GX + jit, GB, GS, 'scared' if puffed else 'worried', (40, 40), ext=0.75, puffed=puffed)
    if puffed:
        poof(w, GX, 1500, p_(t, tp - 0.1, 0.6), size=0.6)
    draw_june(w, t, 360, GB, 0.82, 'shock' if t > ts else 'soft', (8, 8), shoes=False)
    draw_hop(w, t, GX - 420, 1400 + 30 * math.sin(t * 1.5), 0.42, 'shock', puff=1.0, shadow=False)
    c = camlerp(t, [(BOUNDS[7], 600, 1900, 1.25), (ts, 450, 1800, 1.6), (tu, 900, 1800, 1.05), (tc, GX, 1700, 1.3), (tp, GX, 1650, 1.25), (BOUNDS[8], GX, 1650, 1.25)])
    return cam(w, *c), {}


def S9(t):
    w = lair()
    tw, tsc, tth, tso, tbu = wt(9, 'whispered'), wt(9, 'scared'), wt(9, 'Thunder'), wt(9, 'Socks'), wt(9, 'Butterflies')
    jumps = [k for k in (tth, tso, tbu) if t > k]
    jump = 0.85 + 0.15 * max([math.sin(min(1, p_(t, k, 0.4)) * math.pi) for k in jumps] or [0])
    jit = 10 * math.sin(t * 50) * (1 + len(jumps) * 0.5)
    draw_gotcha(w, t, GX + jit, GB, GS, 'scared' if t < tth else 'shock', (40, 40) if not jumps else (150, 150), ext=0.65 * jump, puffed=True)
    if t > tth:
        gasp(w, t, tth, 450, 900, 'BOOM!', 150, (255, 240, 120), -8)
    if t > tso:
        q = ease_out_back(p_(t, tso - 0.1, 0.4))
        put(w, sock(), 420, 2300, s=0.9 * q, ang=10 * math.sin(t * 3), shadow=False, anchor='c')
    if t > tbu - 0.2:
        for k in range(4):
            a = t * 2 + k * 1.6
            put(w, butterfly(int(t * 12 + k) % 2, ((255, 150, 200), (150, 200, 255), (255, 210, 90), (180, 140, 255))[k]),
                GX + math.cos(a) * 420, 1300 + math.sin(a * 1.3) * 300, s=0.9 * p_(t, tbu - 0.2 + k * 0.1, 0.3), shadow=False, anchor='c')
    flash = 0.7 * (1 - p_(t, tth, 0.35)) if t > tth else 0
    c = camlerp(t, [(BOUNDS[8], GX, 1500, 1.4), (tsc, GX, 1450, 1.5), (tth, 900, 1600, 1.15), (tso, 800, 1800, 1.05), (tbu, 1000, 1600, 1.05), (BOUNDS[9], 1000, 1600, 1.08)])
    return cam(w, *c, shake=0.25 if tth <= t < tth + 0.3 else 0, t=t), ({'flash': flash} if flash > 0.01 else {})


def S10(t):
    w = lair()
    tsc, tfi, tb, tme = wt(10, 'scare'), wt(10, 'first'), wt(10, 'before'), wt(10, 'me', 0)
    ext = 0.65 + 0.3 * math.sin(min(1, p_(t, tsc - 0.1, 0.5)) * math.pi) - 0.5 * ease_io(p_(t, tb, 0.8))
    draw_gotcha(w, t, GX, GB, GS, 'grin' if tsc - 0.1 < t < tfi + 0.2 else 'sad', (130, 130) if tsc - 0.1 < t < tfi + 0.2 else (20, 20), ext=ext, puffed=True)
    draw_june(w, t, 360, GB, 0.82, 'sad', (8, 8), shoes=False)
    c = camlerp(t, [(BOUNDS[9], GX, 1500, 1.3), (tfi, GX, 1500, 1.3), (tb, GX, 1900, 1.25), (BOUNDS[10], GX, 2000, 1.3)])
    return cam(w, *c), {}


def S11(t):
    w = lair()
    ts, te, tg, th, thu = wt(11, 'said'), wt(11, 'everybody'), wt(11, 'gets'), wt(11, 'That'), wt(11, 'hugs')
    draw_gotcha(w, t, GX, GB, GS, 'sad' if t < thu else 'worried', (20, 20), ext=0.3 + 0.25 * ease_io(p_(t, th, 1.0)), puffed=True)
    jx = lerp(360, 640, ease_io(p_(t, ts, 1.0)))
    draw_june(w, t, jx, GB, 0.82, 'soft' if t < thu else 'happy', (8, 8) if t < thu else (150, 150), shoes=False)
    if t > thu:
        hug_fx(w, t, thu, jx, 1700, 1.0)
    c = camlerp(t, [(BOUNDS[10], 600, 1900, 1.4), (te, 640, 1800, 1.5), (th, 850, 1900, 1.15), (BOUNDS[11], 850, 1900, 1.15)])
    return cam(w, *c), {}


def S12(t):
    w = lair()
    tl, td, tn, th = wt(12, 'looked'), wt(12, 'down'), wt(12, 'nobody'), wt(12, 'hugged')
    draw_gotcha(w, t, GX, GB, GS, 'sad', (20, 20), ext=0.55, puffed=True, sway=False)
    fx, fy = got_head(GX, GB, GS, 0.55)

    if t > tn:
        q = p_(t, tn, 1.4)
        put(w, ellipse(40, 56, (120, 190, 255), bevel=8, spec=1.0), fx + 60, fy + 170 + 260 * q, s=1.0, alpha=1 - q, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[11], GX, fy + 300, 1.6), (tn, GX, fy + 200, 2.0), (BOUNDS[12], GX, fy + 200, 2.1)])
    return cam(w, *c), {}


def S13(t):
    w = lair()
    th1, tho, th2, ts, th3 = wt(13, 'hugged'), wt(13, 'Hop'), wt(13, 'hugged', 1), wt(13, 'spider'), wt(13, 'hugged', 2)
    draw_gotcha(w, t, GX, GB, GS, 'worried' if t < th1 else 'happy', (20, 20) if t < th2 else (60, 60), ext=0.55, puffed=True)
    jx = 820
    draw_june(w, t, jx, GB, 0.82, 'giggle', (150, 150) if t > th1 else (60, 60), shoes=False)
    hug_fx(w, t, th1, jx + 150, 1600)
    q = ease_io(p_(t, tho - 0.2, th2 - tho + 0.3))
    draw_hop(w, t, lerp(GX - 420, GX + 380, q), lerp(1400, 1700, q), 0.42, 'calm' if t > th2 else 'scared', puff=1.0, shadow=False)
    hug_fx(w, t, th2, GX + 380, 1300)
    qs = ease_out_back(p_(t, ts - 0.25, 0.5))
    if qs > 0:
        put(w, spider('hug'), lerp(1900, GX + 320, qs), 2350, s=0.6, ang=-15, shadow=False, anchor='c')
        hug_fx(w, t, th3, GX + 320, 1900)
    c = camlerp(t, [(BOUNDS[12], 900, 1900, 1.2), (tho, 1050, 1800, 1.2), (ts, 1150, 1950, 1.05), (BOUNDS[13], 1050, 1950, 1.02)])
    return cam(w, *c), {}


def S14(t):
    w = lair()
    tw, tz, tr, tc, tl = ls(14), wt(14, 'zoomed'), wt(14, 'room'), wt(14, 'crashed'), wt(14, 'lamp')
    hit = tl
    put(w, lamp_spr(t > hit), 1400, 2800, s=1.3, shadow=False)
    draw_june(w, t, 360, GB, 0.82, 'shock', (150, 150), shoes=False)
    put(w, box_spr(True), GX + 100 * GS - 300, GB, s=GS)
    if t < hit:
        x, y, a, _ = zoom_path(t, tw - 0.05, GX - 300, 1500, hit - tw + 0.4, 520, 2.2, (1400, 1600))
        put(w, gotcha('laugh' if t < tc else 'shock', (150, 150), puffed=t < tr), x, y + 500, s=0.6, ang=a, shadow=False)
        air_puffs(w, t, tw, x, y, hit - tw, 12, 2)
    else:
        q = p_(t, hit, 0.7)
        put(w, gotcha('shock', (150, 150)), 1300 - 200 * q, lerp(1900, 2850, q ** 2), s=0.6, ang=lerp(40, 90, q), shadow=False)
        gasp(w, t, hit, 1200, 1100, 'CRASH!', 150, (255, 160, 90), 8)
        for k in range(5):
            put(w, star_spr(), 1200 + 160 * math.cos(t * 4 + k * 1.25), 2300 + 70 * math.sin(t * 4 + k * 1.25), s=0.5, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[13], 810, 1700, 1.0), (hit, 1000, 1800, 1.0), (BOUNDS[14], 1100, 2000, 1.05)])
    return cam(w, *c, shake=0.35 if hit <= t < hit + 0.35 else 0, t=t), {}


def S15(t):
    w = lair()
    ts, tl, tf, ty = wt(15, 'sat'), wt(15, 'laughed'), wt(15, 'first'), wt(15, 'years')
    put(w, lamp_spr(True), 1500, 2800, s=1.3, shadow=False)
    up = ease_out(p_(t, ts - 0.2, 0.6))
    face = 'shock' if t < tl - 0.1 else 'laugh'
    hopv = 30 * abs(math.sin(t * 9)) if t > tl else 0
    put(w, gotcha(face, (150, 150) if t > tl else (40, 40)), 1050, 2850 - hopv, s=0.68, ang=lerp(70, 0, up), shadow=False)
    draw_june(w, t, 420, GB, 0.82, 'giggle' if t > tl else 'happy', (150, 150) if t > tl else (8, 8), shoes=False)
    if t > tl:
        notes(w, 1150, 1300, t, tl, seed=4, size=1.2)
        sparkles(w, 1050, 1400, p_(t, ty, 0.9), spread=400, seed=9)
    c = camlerp(t, [(BOUNDS[14], 900, 2000, 1.15), (tl, 1000, 1800, 1.25), (BOUNDS[15], 900, 1900, 1.1)])
    return cam(w, *c), {}


def S16(t): return hside(t, ls(16), 'cheer', 'lair', puff=1.0)


def S17(t):
    w = lair()
    ta, tt, ts, tb, th = wt(17, 'air'), wt(17, 'too'), wt(17, 'shrank'), wt(17, 'back'), wt(17, 'hand')
    pf = 1 - ease_io(p_(t, ts - 0.1, 0.6))
    q = ease_io(p_(t, tb - 0.1, th - tb + 0.4))
    hx, hy = lerp(810, 980, q), lerp(1700, 2060, q)
    draw_june(w, t, 760, GB, 1.0, 'happy' if t < th else 'giggle', (8, 140) if t > tb - 0.3 else (8, 8), shoes=False)
    draw_hop(w, t, hx, hy + 360 * (0.55 if pf > 0.1 else 0.5), 0.55 if pf > 0.1 else 0.32, 'calm' if t > th else 'shock', puff=pf, ang=20 * math.sin(t * 20) * (pf > 0.1 and t > ta), shadow=False)
    if t > ta:
        air_puffs(w, t, ta, hx, hy, ts - ta + 0.6, 8, 5)
    if t > th:
        hug_fx(w, t, th, hx, hy - 250, 0.7)
    c = camlerp(t, [(BOUNDS[16], 810, 1800, 1.1), (ts, 850, 1900, 1.3), (th, 940, 2000, 1.8), (BOUNDS[17], 940, 2000, 1.9)])
    return cam(w, *c), {}


def S18(t):
    w = bg_home().copy()
    tn, tg, ts, tp, th = wt(18, 'Now'), wt(18, 'Gotcha'), wt(18, 'surprise'), wt(18, 'parties'), wt(18, 'hugs')
    put(w, party_banner(), 810, 1200, s=1.1, shadow=False, anchor='c')
    ext = ease_out_back(p_(t, ts - 0.15, 0.45), 2.0)
    draw_gotcha(w, t, 810, 2560, 0.72, 'grin' if t < th else 'happy', (150, 150) if t > ts else (30, 30), ext=max(0.0, ext), open_=ext > 0.02)
    for k, (x, kind) in enumerate(((220, 'mayorb'), (520, 'baker'), (1120, 'grandma'), (1420, 'teacher'))):
        pfolk(w, t, x, 2860, 0.55, kind, 'shock' if ts < t < tp else ('laugh' if t > ts else 'happy'), hop=60 * abs(math.sin(t * 6 + k)) * (t > tp))
    draw_june(w, t, 680, 2860, 0.5, 'giggle', (150, 150), shoes=True)
    if t > th:
        hug_fx(w, t, th, 810, 900, 1.2)
    if ts < t < tp + 0.4:
        gasp(w, t, ts, 810, 700, 'SURPRISE!', 130, (255, 200, 80), 0)
    c = camlerp(t, [(BOUNDS[17], 810, 1900, 1.0), (ts, 810, 1700, 1.05), (th, 810, 1700, 1.05), (BOUNDS[18], 810, 1750, 1.05)])
    return cam(w, *c), ({'confetti': ts} if t >= ts else {})


def S19(t): return hside(t, ls(19), 'cheer', 'home')


def storm_town():
    w = darken(bg_night(False).copy(), 0.3)
    return w


def S20(t):
    w = storm_town()
    tn, tg, tt = wt(20, 'night'), wt(20, 'giant'), wt(20, 'thunderstorm')
    put(w, puffy_house(0, (190, 225, 255)), 810, 2800, s=1.0, shadow=False)
    flash = 0.75 * (1 - p_(t, tt, 0.4)) if t > tt else 0
    if t > tt:
        gasp(w, t, tt, 810, 700, 'KABOOM!', 150, (255, 250, 160), -6)
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.1), (tt, 810, 1900, 1.0), (BOUNDS[20], 810, 1900, 1.02)])
    return cam(w, *c, shake=0.3 if tt <= t < tt + 0.4 else 0, t=t), ({'rain': True, 'flash': flash} if flash > 0.01 else {'rain': True})


def S21(t):
    w = storm_town()
    tw, th, tp = wt(21, 'whole'), wt(21, 'house'), wt(21, 'puffed')
    q = p_(t, tp - 0.1, 0.6)
    lv = 0 if q <= 0 else max(1, min(4, int(1 + q * 3.99)))
    sx = 1 + 0.03 * math.sin(t * 20) * (lv > 0)
    put(w, puffy_house(lv, (190, 225, 255)), 810, 2800, s=1.0, sx=sx, shadow=False)
    if lv:
        gasp(w, t, tp, 810, 650, 'PUFF!', 170, (255, 255, 255), 4)
    c = camlerp(t, [(BOUNDS[20], 810, 1900, 1.02), (tp, 810, 1850, 1.0), (BOUNDS[21], 810, 1850, 1.0)])
    fx = {'rain': True}
    if t >= BOUNDS[21] - 0.1:
        fx['black'] = 1.0
    return vig(cam(w, *c, shake=0.2 if tp <= t < tp + 0.4 else 0, t=t), 0.4), fx


def CARD(t): return pcard(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'scared'), 'pop', 0.45); a(wt(1, 'floated'), 'whoosh', 0.4); a(wt(1, 'away'), 'wind', 0.3)
    a(wt(2, 'puff'), 'pop', 0.4); a(wt(2, 'puff'), 'pop', 0.35, 0.15); a(wt(2, 'hot'), 'whoosh', 0.35); a(wt(2, 'balloon'), 'tickle', 0.3)
    a(ls(3), 'trombone', 0.25, 0.3)
    for i in (16, 19):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'climbed'), 'whoosh', 0.3); a(wt(4, 'drifted'), 'wind', 0.35); a(wt(4, 'waved'), 'sparkle', 0.4)
    a(wt(5, 'threw'), 'whoosh', 0.45); a(wt(5, 'sausages'), 'trombone', 0.3, 0.3); a(wt(5, 'bounced'), 'pop', 0.55); a(wt(5, 'pigeon'), 'tickle', 0.3)
    a(wt(6, 'wind'), 'wind', 0.5); a(wt(6, 'window'), 'boom', 0.4, 0.25); a(wt(6, 'window'), 'tickle', 0.35, 0.35)
    a(wt(7, 'Gotcha'), 'stinger', 0.45); a(wt(7, 'shaking'), 'tick', 0.3)
    a(wt(8, 'saw'), 'stinger', 0.3); a(wt(8, 'puffed'), 'pop', 0.55)
    a(wt(9, 'Thunder'), 'boom', 0.5); a(wt(9, 'Socks'), 'pop', 0.4); a(wt(9, 'Socks'), 'tickle', 0.3, 0.1); a(wt(9, 'Butterflies'), 'sparkle', 0.4)
    a(wt(10, 'scare'), 'whoosh', 0.3)
    a(wt(11, 'hugs'), 'sparkle', 0.4)
    a(wt(12, 'nobody'), 'tick', 0.2)
    a(wt(13, 'hugged'), 'sparkle', 0.35); a(wt(13, 'hugged', 1), 'sparkle', 0.35); a(wt(13, 'spider'), 'pop', 0.4); a(wt(13, 'hugged', 2), 'sparkle', 0.4)
    a(ls(14), 'whoosh', 0.6); a(wt(14, 'room'), 'whoosh', 0.45); a(wt(14, 'lamp'), 'boom', 0.55); a(wt(14, 'lamp'), 'pop', 0.4, 0.05)
    a(wt(15, 'laughed'), 'tickle', 0.45); a(wt(15, 'years'), 'sparkle', 0.4)
    a(wt(17, 'air'), 'wind', 0.4); a(wt(17, 'shrank'), 'whoosh', 0.4); a(wt(17, 'hand'), 'pop', 0.4)
    a(wt(18, 'surprise'), 'pop', 0.55); a(wt(18, 'surprise'), 'cheer', 0.55, 0.1); a(wt(18, 'hugs'), 'sparkle', 0.4)
    a(ls(20), 'rumble', 0.4); a(wt(20, 'thunderstorm'), 'boom', 0.6); a(wt(20, 'thunderstorm'), 'flash', 0.4)
    a(wt(21, 'puffed'), 'pop', 0.6); a(wt(21, 'puffed'), 'boom', 0.4, 0.1); a(wt(21, 'puffed'), 'stinger', 0.4, 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
