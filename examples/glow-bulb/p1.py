"""Part one: when you get embarrassed, you glow like a light bulb."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from glib import *


def S1(t):
    w = bg_town('day').copy()
    te, tg, tl, tb = wt(1, 'embarrassed'), wt(1, 'glow'), wt(1, 'light'), wt(1, 'bulb')
    g = ease_out(p_(t, tg - 0.1, 0.5))
    gfolk(w, t, 260, 2600, 0.6, 1, 'laugh' if t > te else 'happy')
    gfolk(w, t, 1380, 2600, 0.6, 2, 'laugh' if t > te else 'happy')
    face = 'happy' if t < te - 0.1 else ('nervous' if t < tl else 'giggle')
    draw_leo(w, t, 810, 2760, 1.0, face, (8, 8) if t < te else (40, 40), glow=g)
    if t >= tl - 0.1:
        put(w, bulb_spr(), 1260, 1700, s=0.9 * ease_out_back(p_(t, tl - 0.1, 0.35)), ang=8 * math.sin(t * 4), shadow=False, anchor='c')
        sparkles(w, 1260, 1600, p_(t, tb, 0.8), spread=300, seed=2)
    c = camlerp(t, [(0, 810, 1900, 1.02), (te, 810, 1950, 1.2), (tg, 860, 1950, 1.3), (tb, 960, 1900, 1.25), (BOUNDS[1], 960, 1900, 1.28)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tl, tw, tt, tc, tp = wt(2, 'Leo'), wt(2, 'Wick'), wt(2, 'tiny'), wt(2, 'candle'), wt(2, 'pocket')
    wave = (140 + 22 * math.sin(t * 10)) if tl - 0.2 <= t < tw - 0.3 else 8
    out = ease_out_back(p_(t, tw - 0.2, 0.4))
    draw_leo(w, t, 810, 2760, 1.0, 'happy', (8, wave), wick_mood=('happy' if t < tp else 'cheer') if out > 0 else None)
    if out <= 0:
        pass
    sparkles(w, 810 - 70, 2760 - 400, p_(t, tw, 0.8), spread=200, seed=3)
    c = camlerp(t, [(BOUNDS[1], 810, 1950, 1.2), (tw - 0.3, 810, 1950, 1.25), (tw + 0.2, 760, 2300, 1.9), (tp, 760, 2340, 2.2), (BOUNDS[2], 760, 2340, 2.3)])
    return cam(w, *c), {}


def S3(t): return gside(t, ls(3), 'cheer', 'day')


@lru_cache(maxsize=1)
def classroom():
    img = bg_class().copy()
    paste(img, chalkboard(), 1010, 900)
    return img


def S4(t):
    w = classroom().copy()
    tc, tm, tg, tb, tcl, ts = wt(4, 'called'), wt(4, 'mom'), wt(4, 'glowed'), wt(4, 'bright'), wt(4, 'class'), wt(4, 'sunglasses')
    gfolk(w, t, 1250, 2500, 0.8, 'teacher', 'happy' if t < tm else ('shock' if t < tg + 0.6 else 'laugh'))
    g = ease_out(p_(t, tg - 0.1, 0.5)) * (1 + 0.6 * p_(t, tb, 0.4))
    draw_leo(w, t, 520, 2620, 0.92, 'happy' if t < tm else ('nervous' if t < tg else 'giggle'), (8, 150 if tc - 0.2 < t < tm + 0.3 else 8), glow=g)
    if tm - 0.1 < t < tg:
        speech(w, 820, 1300, 0.8, p_(t, tm - 0.1, 0.2), ss=1.4)
    for i, x in enumerate((260, 620, 980, 1340)):   # classmates in front, backs to us... facing us
        yb = 2860
        gfolk(w, t, x, yb, 0.62, i, 'happy' if t < tg else 'laugh', glow=0.25 * g, shadow=False)
        q = p_(t, ts - 0.15 + i * 0.07, 0.3)
        if q > 0:
            put(w, sunglasses(), x, yb - 620 * 0.62 - 10 + (1 - ease_out(q)) * -300, s=0.62 * 1.1, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[3], 810, 1950, 1.05), (tm, 700, 1900, 1.25), (tg, 600, 1900, 1.2), (tcl, 810, 2150, 1.02), (ts, 810, 2350, 1.15), (BOUNDS[4], 810, 2400, 1.2)])
    return cam(w, *c), {}


def S5(t):
    td, tk, tmo, tw, tn, tl = wt(5, 'danced'), wt(5, 'kitchen'), wt(5, 'Mom'), wt(5, 'walked'), wt(5, 'now'), wt(5, 'light')
    dark = p_(t, tn - 0.1, 0.4)
    w = darken(bg_kitchen().copy(), 0.75 * dark, (20, 20, 50))
    dance = t >= td - 0.2
    g = ease_out(p_(t, tw + 0.15, 0.4))
    hop = 70 * abs(math.sin(t * 7)) if dance else 0
    ang = 10 * math.sin(t * 7) if dance else 0
    gfolk(w, t, 700, 2720, 0.95, 'dad', 'laugh' if t < tw + 0.1 else ('shock' if t < tn else 'happy'), glow=g * (1 + dark), hop=hop * (1 - dark), ang=ang * (1 - dark))
    if dance and t < tn:
        notes(w, 700, 1500, t, td, seed=2)
    mx = lerp(1900, 1250, ease_out(p_(t, tw - 0.2, 0.6)))
    gfolk(w, t, mx, 2720, 0.92, 'mom', 'happy' if t < tw + 0.2 else ('shock' if t < tn else 'happy'))
    if dark > 0:
        draw_leo(w, t, 260, 2760, 0.7, 'happy', (8, 8))
        put(w, storybook(), 1250, 2000, s=0.6, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[4], 700, 1950, 1.25), (tk, 750, 1950, 1.15), (tw, 900, 1950, 1.05), (tn, 800, 1950, 1.05), (tl, 760, 1900, 1.12), (BOUNDS[5], 760, 1900, 1.15)])
    return cam(w, *c), {}


def moth_swarm(w, t, cx, cy, p, n=14, r=340, seed=1):
    rnd = random.Random(seed)
    for k in range(n):
        q = p_(p, k / n * 0.5, 0.5)
        if q <= 0:
            continue
        a = rnd.uniform(0, 6.28) + t * rnd.uniform(1.5, 3) * (1 if k % 2 else -1)
        rr = r * rnd.uniform(0.5, 1.1)
        sx = cx + math.cos(a) * rr + (1 - q) * rnd.choice((-1, 1)) * 900
        sy = cy + math.sin(a) * rr * 0.7 - (1 - q) * 600
        put(w, moth(int(t * 14 + k) % 2), sx, sy, s=0.55, shadow=False, anchor='c')


def S6(t):
    w = bg_town('dusk').copy()
    tm, tf, ts, tmo, twa = wt(6, 'mayor'), wt(6, 'forgot'), wt(6, 'speech'), wt(6, 'moth'), wt(6, 'watch')
    put(w, stage_spr(), 810, 2500, s=1.0, shadow=False)
    g = ease_out(p_(t, tf + 0.1, 0.5))
    gfolk(w, t, 810, 2300, 0.85, 'mayorb', 'happy' if t < tf else ('shock' if t < twa else 'cry'), glow=g)
    if t < ts + 0.2:
        put(w, sign('Hello...', 520, (255, 255, 240), (60, 60, 60), 90), 810, 1020, s=0.7, shadow=False, anchor='c')
    moth_swarm(w, t, 810, 1500, p_(t, tmo - 0.4, 1.0), n=16, r=420)
    for k, x in enumerate((260, 560, 1060, 1360)):   # moths in the audience
        q = p_(t, twa - 0.3 + k * 0.08, 0.3)
        if q > 0:
            put(w, moth(int(t * 8 + k) % 2), x, 2820 - 40 * ease_out_back(q), s=0.9 * ease_out_back(q), shadow=False)
    c = camlerp(t, [(BOUNDS[5], 810, 1800, 1.2), (tf, 810, 1700, 1.35), (tmo, 810, 1900, 1.0), (twa, 810, 2100, 1.0), (BOUNDS[6], 810, 2100, 1.05)])
    return cam(w, *c), {}


def S7(t):
    td = wt(7, 'dark')
    q = p_(t, td - 0.1, 0.3)
    w = bg_night(True).copy()
    for x in (300, 1320):
        put(w, lamp_post(t < td), x, 2700, s=1.0, shadow=False)
        if t < td:
            halo(w, x, 1530, 260, 0.8)
    w = darken(w, 0.65 * q)
    c = camlerp(t, [(BOUNDS[6], 810, 1700, 1.0), (BOUNDS[7], 810, 1800, 1.08)])
    return cam(w, *c), {}


def S8(t):
    tw, tg, tc, ts, th = wt(8, 'walked'), wt(8, 'giant'), wt(8, 'candle'), wt(8, 'snuffer'), wt(8, 'hat')
    w = bg_dark(0.6, True).copy()
    x = lerp(1900, 900, ease_out(p_(t, BOUNDS[7], tw - BOUNDS[7] + 0.8)))
    stepping = t < tw + 0.8
    draw_snuff(w, t, x, 2800, 0.95, 'smug', (12, 12), hop=30 * abs(math.sin(t * 6)) if stepping else 0)
    if t >= tg:
        sparkles(w, x, 2800 - 0.95 * SNF_HAT + 200, p_(t, ts, 0.8), spread=260, seed=4)
    c = camlerp(t, [(BOUNDS[7], 900, 2200, 1.0), (tw + 0.4, 900, 2000, 1.08), (tg, 900, 1300, 1.25), (ts, 900, 1100, 1.4), (BOUNDS[8], 900, 1100, 1.42)])
    return cam(w, *c), {}


def snuff_hit(w, t, t0, td, x, yb, s, kind, face0='happy'):
    """Townsperson glowing until td (ding): snuffer comes down from t0, lifts again after."""
    lit = t < td
    gfolk(w, t, x, yb, s, kind, face0 if lit else ('shock' if t < td + 0.5 else 'sad'), glow=1.0 if lit else 0)
    top = yb - (TOPS.get(kind, 1272) - 40) * s
    down = p_(t, t0, td - t0)
    up = p_(t, td + 0.35, 0.4)
    snuffer_on(w, t, x, top + 120 * s, s * 1.1, down * (1 - up))
    if not lit:
        smoke_wisp(w, t, x, top, 1.5, 1 - p_(t, td + 1.5, 0.6))
        ding_fx(w, t, td, x, top - 200)


def S9(t):
    tg, ts, tsn, tm, td = wt(9, 'Glowing'), wt(9, 'silly'), wt(9, 'snuffed'), wt(9, 'mayor'), wt(9, 'ding')
    w = bg_dark(0.6, True).copy()
    draw_snuff(w, t, 520, 2780, 0.85, 'talk' if t < tsn and int(t * 7) % 2 else 'smug', (14, 60 if t > tsn - 0.2 else 14), hat=t < tsn - 0.1)
    snuff_hit(w, t, tsn - 0.1, td, 1150, 2760, 0.85, 'mayorb', 'happy')
    c = camlerp(t, [(BOUNDS[8], 650, 1800, 1.15), (tsn, 810, 1850, 1.02), (tm, 950, 1700, 1.15), (td, 1000, 1650, 1.2), (BOUNDS[9], 1000, 1650, 1.22)])
    return cam(w, *c), {}


def S10(t):
    tdad, td1, tm, tmo = wt(10, 'dad'), wt(10, 'ding'), wt(10, 'even'), wt(10, 'moths')
    w = bg_dark(0.6, True).copy()
    cut = td1 + 0.7
    if t < cut:
        draw_snuff(w, t, 380, 2780, 0.8, 'smug', (14, 60), hat=False)
        snuff_hit(w, t, wt(10, 'snuffed') - 0.05, td1, 1050, 2760, 0.9, 'dad', 'laugh')
        c = camlerp(t, [(BOUNDS[9], 900, 1800, 1.1), (td1, 1000, 1650, 1.2), (cut, 1000, 1650, 1.22)])
        return cam(w, *c), {}
    # the moths: a little glowing cloud, then the cone slams down on all of them
    land = wt(10, 'moths') + 0.15
    lit = t < land
    if lit:
        halo(w, 810, 2300, 500, 0.9)
        moth_swarm(w, t, 810, 2300, 1.0, n=14, r=300, seed=5)
    else:
        smoke_wisp(w, t, 810, 2200, 2.0)
        ding_fx(w, t, land, 810, 2000, 1.2)
        for k in range(3):
            put(w, moth(1), 700 + k * 110, 2780, s=0.5, ang=180, shadow=False, alpha=p_(t, land + 0.8, 0.4))
    q = p_(t, tm - 0.1, land - tm + 0.1)
    put(w, snuffer_spr(), 810, lerp(1600, 2760, ease_io(q) ** 2), s=1.4, shadow=False)
    draw_snuff(w, t, 1350, 2800, 0.7, 'smug', (60, 14), hat=False)
    c = camlerp(t, [(cut, 810, 2000, 1.15), (land, 810, 2150, 1.25), (BOUNDS[10], 810, 2150, 1.3)])
    return cam(w, *c, shake=0.3 if land <= t < land + 0.3 else 0, t=t), {}


def S11(t):
    tn, tb, tt, td, tv = wt(11, 'nobody'), wt(11, 'embarrassed'), wt(11, 'town'), wt(11, 'dark'), wt(11, 'boring')
    g = p_(t, td - 0.2, 0.6)
    w = desat(bg_dark(0.6, True), 0.3 + 0.5 * g).copy()
    for k, (x, kind) in enumerate(((250, 'grandma'), (620, 'baker'), (1000, 'teacher'), (1370, 'driver'))):
        gfolk(w, t, x, 2700, 0.62, kind, 'blank' if t < tv else ('sleep' if kind != 'baker' else 'blank'))
    if t > tv:
        for x in (250, 1000, 1370):
            zzz(w, t, x + 120, 1800, 1.0)
    w = desat(w, 0.5 * g)
    c = camlerp(t, [(BOUNDS[10], 810, 1950, 1.0), (td, 810, 1950, 1.05), (tv, 810, 1950, 1.12), (BOUNDS[11], 810, 1950, 1.15)])
    return cam(w, *c), {}


def S12(t): return gside(t, ls(12), 'sad', 'night', confetti=False)


def square_bg(lit=0.0):
    w = bg_dark(0.6, True).copy()
    put(w, stage_spr(), 810, 2380, s=1.0, shadow=False)
    return w


def S13(t):
    tc, ts, tsa, tw, two = wt(13, 'climbed'), wt(13, 'stage'), wt(13, 'sang'), wt(13, 'worst'), wt(13, 'world')
    w = square_bg()
    q = ease_io(p_(t, tc - 0.1, ts - tc + 0.3))
    x = lerp(300, 810, q); yb = lerp(2780, 2200, q) - 120 * math.sin(q * math.pi)
    singing = t >= tsa - 0.1
    face = 'determined' if not singing else ('talk' if int(t * 6) % 2 else 'nervous')
    draw_leo(w, t, x, yb, 0.85, face, (150, 150) if singing else (30, 30), glow=0.15 * p_(t, tw, 0.4), wick_mood='happy')
    if singing:
        notes(w, x + 200, yb - 1100, t, tsa, seed=3, size=1.3)
    for k, (fx, kind) in enumerate(((240, 'grandma'), (1380, 'baker'))):
        gfolk(w, t, fx, 2850, 0.62, kind, 'blank' if t < tw else 'shock')
    c = camlerp(t, [(BOUNDS[12], 600, 2000, 1.05), (ts, 810, 1800, 1.1), (tsa, 810, 1700, 1.25), (two, 810, 1800, 1.05), (BOUNDS[13], 810, 1800, 1.05)])
    return cam(w, *c), {}


def S14(t):
    tv, tc, tp, tr, tg, ts = wt(14, 'voice'), wt(14, 'cracked'), wt(14, 'pants'), wt(14, 'ripped'), wt(14, 'glowed'), wt(14, 'sun')
    w = square_bg()
    g = 0.25 * p_(t, tc, 0.3) + 0.35 * p_(t, tr, 0.3) + 1.4 * ease_out(p_(t, tg - 0.05, 0.6))
    face = 'talk' if t < tc else ('shock' if t < tg else 'giggle')
    draw_leo(w, t, 810, 2200, 0.85, face, (150, 150) if t < tp else (40, 40), glow=g, ripped=t >= tr - 0.05, wick_mood='cheer' if t > tg else 'shock')
    big_word(w, 'SQUEAK!', 900, 950, p_(t, tc, 0.7), size=130, rot=-8)
    big_word(w, 'RIIIP!', 520, 1800, p_(t, tr - 0.05, 0.7), size=150, col=(255, 120, 120), rot=6)
    c = camlerp(t, [(BOUNDS[13], 810, 1500, 1.4), (tc, 810, 1450, 1.5), (tp, 810, 1850, 1.4), (tr, 810, 1900, 1.45), (tg, 810, 1700, 1.15), (ts, 810, 1700, 1.0), (BOUNDS[14], 810, 1750, 1.0)])
    return cam(w, *c, shake=0.2 if tg <= t < tg + 0.3 else 0, t=t), {}


def S15(t): return gside(t, ls(15), 'cheer', 'night')


def S16(t):
    tsw, th, tb, tbr, tf, ti = wt(16, 'swung'), wt(16, 'hat'), wt(16, 'but'), wt(16, 'bright'), wt(16, 'fit'), wt(16, 'inside')
    w = square_bg()
    draw_leo(w, t, 1050, 2200, 0.8, 'giggle', (40, 40), glow=2.0, ripped=True)
    hit = tbr
    if t < hit:
        q = ease_io(p_(t, tsw - 0.2, hit - tsw + 0.2))
        hx, hy, ang = lerp(500, 1050, q), lerp(1900, 1250, q), lerp(60, 0, q)
    else:
        q = p_(t, hit, 1.2)
        hx, hy, ang = 1050 - 900 * q, 1250 - 900 * q + 1600 * q * q, 720 * q
    draw_snuff(w, t, 330, 2800, 0.8, 'yell' if t < hit else 'shock', (150, 14), hat=False)
    put(w, snuffer_spr(), hx, hy + 400, s=0.6, ang=ang, shadow=False)
    if t >= hit:
        big_word(w, 'BOING!', 1050, 900, p_(t, hit, 0.7), size=150)
    c = camlerp(t, [(BOUNDS[15], 700, 1900, 1.0), (tsw, 700, 1850, 1.05), (hit, 900, 1700, 1.15), (ti, 700, 1850, 1.0), (BOUNDS[16], 700, 1850, 1.0)])
    return cam(w, *c, shake=0.25 if hit <= t < hit + 0.3 else 0, t=t), {}


def S17(t):
    tj, tda, tmo, tsn, twh, tl = wt(17, 'jumped'), wt(17, 'danced'), wt(17, 'Mom'), wt(17, 'snorted'), wt(17, 'whole'), wt(17, 'lit')
    w = square_bg()
    dance = t >= tj
    gd = ease_out(p_(t, tda, 0.4))
    gm = ease_out(p_(t, tsn, 0.4))
    gl = ease_out(p_(t, tl - 0.1, 0.5))
    for k, (x, kind) in enumerate(((150, 'grandma'), (470, 'baker'), (1150, 'teacher'), (1470, 'driver'))):
        gfolk(w, t, x, 2850, 0.6, kind, 'blank' if t < tl - 0.1 else 'laugh', glow=gl, hop=60 * abs(math.sin(t * 6 + k)) * gl)
    draw_leo(w, t, 450, 2200, 0.62, 'giggle', (150, 150), glow=1.0, ripped=True)
    gfolk(w, t, 900, 2200, 0.62, 'dad', 'laugh', glow=gd, hop=60 * abs(math.sin(t * 7)) if dance else 0, ang=10 * math.sin(t * 7) if dance else 0)
    gfolk(w, t, 820, 2850, 0.64, 'mom', 'laugh' if t > tsn - 0.1 else 'happy', glow=gm)
    if tsn - 0.05 < t < tsn + 0.6:
        big_word(w, 'SNORT!', 820, 1800, p_(t, tsn - 0.05, 0.65), size=120, col=(255, 160, 200))
    c = camlerp(t, [(BOUNDS[16], 900, 1700, 1.3), (tda + 0.4, 900, 1700, 1.3), (tmo, 820, 2200, 1.3), (tsn + 0.5, 820, 2200, 1.3), (twh, 810, 2000, 1.0), (BOUNDS[17], 810, 2000, 1.0)])
    return cam(w, *c), {'confetti': tl} if t >= tl else {}


def S18(t): return gside(t, ls(18), 'cheer', 'night')


def S19(t):
    tg, tc = wt(19, 'glowed'), wt(19, 'cake')
    w = bg_dark(0.4, True).copy()
    put(w, cake(True), 810, 2850, s=2.6, shadow=False)
    j = lambda k: 50 * abs(math.sin(t * 6 + k))
    rows = (((300, 'grandma'), (810, 'mayorb'), (1320, 'baker')), ((480, 'dad'), (1140, 'mom')))
    for r, row in enumerate(rows):
        for k, (x, kind) in enumerate(row):
            gfolk(w, t, x, 2050 + r * 300, 0.5, kind, 'laugh', glow=1.0, hop=j(k + r))
    draw_leo(w, t, 1380, 2850, 0.55, 'giggle', (150, 150), glow=1.0, ripped=True, wick_mood='cheer')
    c = camlerp(t, [(BOUNDS[18], 810, 2200, 1.2), (tc, 810, 2000, 1.0), (BOUNDS[19], 810, 2000, 1.0)])
    return cam(w, *c), {'confetti': tc} if t >= tc else {}


def S20(t):
    tsn, tg, tw, tsd, tt, tf = wt(20, 'Snuff'), wt(20, 'grabbed'), wt(20, 'Wick'), wt(20, 'snuffed'), wt(20, 'tiny'), wt(20, 'flame')
    w = bg_dark(0.6, True).copy()
    grab = p_(t, tg - 0.1, 0.5)
    draw_leo(w, t, 520, 2780, 0.95, 'happy' if t < tg else 'shock', (8, 8) if t < tg else (60, 60), glow=0.9 * (1 - p_(t, tg, 0.6)), wick_mood='happy' if grab <= 0 else None)
    if grab > 0:
        px, py = 520 - 70 * 0.95, 2780 - 280
        wx, wy = lerp(px, 1080, ease_io(grab)), lerp(py, 1900, ease_io(grab)) - 200 * math.sin(grab * math.pi)
        lit = t < tf
        draw_wick(w, t, wx, wy, 0.6, 'shock' if t < tsd else ('sad' if not lit else 'scared'), lit=lit, gray=not lit, shadow=False)
        if t >= tsd - 0.1:
            snuffer_on(w, t, wx, wy - 300 * 0.6, 0.6, p_(t, tsd - 0.1, tf - tsd + 0.1) * (1 - p_(t, tf + 0.5, 0.4)))
    draw_snuff(w, t, 1250, 2800, 0.85, 'smug', (14, 120 if grab > 0 else 14), hat=False)
    c = camlerp(t, [(BOUNDS[19], 810, 1950, 1.0), (tg, 850, 1900, 1.05), (tsd, 1050, 1800, 1.5), (tf, 1080, 1800, 1.7), (BOUNDS[20], 1080, 1800, 1.75)])
    return cam(w, *c), {}


def S21(t):
    tr, td, tt, th = wt(21, 'ran'), wt(21, 'dark'), wt(21, 'took'), wt(21, 'him')
    w = bg_dark(0.75, True).copy()
    q = ease_in(p_(t, tr - 0.1, 2.0)) if 'ease_in' in globals() else p_(t, tr - 0.1, 2.0) ** 2
    sx = lerp(1150, 2300, q)
    draw_snuff(w, t, sx, 2800, 0.8, 'smug', (14, 14), hat=True, hop=40 * abs(math.sin(t * 8)) if t > tr else 0)
    draw_wick(w, t, sx + 200 * 0.8, 2800 - 1060 * 0.8, 0.42, 'sad', lit=False, gray=True, shadow=False)
    draw_leo(w, t, 450, 2780, 0.95, 'shock' if t < tt else 'sad', (8, 120) if t > tr else (8, 8))
    w = darken(w, 0.3 * p_(t, tt, 1.0))
    c = camlerp(t, [(BOUNDS[20], 810, 1950, 1.0), (tt, 700, 1950, 1.1), (th, 520, 1850, 1.45), (BOUNDS[21], 520, 1850, 1.5)])
    fx = {'black': 1.0} if t >= BOUNDS[21] - 0.1 else {}
    return vig(cam(w, *c), 0.5), fx


def CARD(t): return gcard(t, 'night')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'embarrassed'), 'tickle', 0.3); a(wt(1, 'glow'), 'sparkle', 0.5); a(wt(1, 'light'), 'pop', 0.6); a(wt(1, 'bulb'), 'flash', 0.4)
    a(wt(2, 'Leo'), 'pop', 0.35); a(wt(2, 'Wick'), 'pop', 0.55, -0.15); a(wt(2, 'Wick'), 'sparkle', 0.35); a(wt(2, 'pocket'), 'tickle', 0.25)
    for i in (3, 15, 18):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'whoosh', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'mom'), 'stinger', 0.3); a(wt(4, 'glowed'), 'flash', 0.45); a(wt(4, 'glowed'), 'sparkle', 0.4)
    for k in range(4):
        a(wt(4, 'sunglasses'), 'pop', 0.35, -0.15 + k * 0.07)
    a(wt(5, 'danced'), 'tickle', 0.3); a(wt(5, 'walked'), 'stinger', 0.3, 0.2); a(wt(5, 'now'), 'flash', 0.3); a(wt(5, 'light'), 'sparkle', 0.4)
    a(wt(6, 'forgot'), 'trombone', 0.3); a(wt(6, 'forgot'), 'flash', 0.3, 0.2); a(wt(6, 'moth'), 'whoosh', 0.45, -0.3); a(wt(6, 'watch'), 'pop', 0.4, -0.2)
    a(wt(7, 'dark'), 'boom', 0.45, -0.05); a(ls(7), 'wind', 0.35)
    a(wt(8, 'walked'), 'stinger', 0.4); a(wt(8, 'walked'), 'boom', 0.25, 0.3); a(wt(8, 'walked'), 'boom', 0.25, 0.7); a(wt(8, 'snuffer'), 'sparkle', 0.4)
    a(wt(9, 'snuffed'), 'whoosh', 0.45); a(wt(9, 'ding'), 'tick', 0.5); a(wt(9, 'ding'), 'pop', 0.45); a(wt(9, 'ding'), 'poof', 0.4, 0.1)
    a(wt(10, 'snuffed'), 'whoosh', 0.4); a(wt(10, 'ding'), 'tick', 0.5); a(wt(10, 'ding'), 'pop', 0.45); a(wt(10, 'ding'), 'poof', 0.4, 0.1)
    a(wt(10, 'moths'), 'boom', 0.5, 0.12); a(wt(10, 'moths'), 'poof', 0.45, 0.15)
    a(wt(11, 'dark'), 'wind', 0.4); a(wt(11, 'boring'), 'trombone', 0.3)
    a(ls(12), 'trombone', 0.18, 0.3)
    a(wt(13, 'climbed'), 'whoosh', 0.3); a(wt(13, 'sang'), 'trombone', 0.35); a(wt(13, 'worst'), 'trombone', 0.3, 0.2)
    a(wt(14, 'cracked'), 'tickle', 0.5); a(wt(14, 'ripped'), 'pop', 0.6); a(wt(14, 'glowed'), 'flash', 0.6); a(wt(14, 'glowed'), 'boom', 0.4); a(wt(14, 'sun'), 'sparkle', 0.5)
    a(wt(16, 'swung'), 'whoosh', 0.5); a(wt(16, 'bright'), 'pop', 0.6); a(wt(16, 'bright'), 'boom', 0.35); a(wt(16, 'inside'), 'trombone', 0.3)
    a(wt(17, 'danced'), 'tickle', 0.3); a(wt(17, 'snorted'), 'pop', 0.4); a(wt(17, 'lit'), 'flash', 0.5); a(wt(17, 'lit'), 'cheer', 0.6)
    a(wt(19, 'glowed'), 'sparkle', 0.5); a(wt(19, 'cake'), 'cheer', 0.4)
    a(wt(20, 'grabbed'), 'whoosh', 0.45); a(wt(20, 'grabbed'), 'stinger', 0.35); a(wt(20, 'snuffed'), 'tick', 0.4); a(wt(20, 'flame'), 'poof', 0.4)
    a(wt(21, 'ran'), 'whoosh', 0.35); a(wt(21, 'took'), 'stinger', 0.35); a(wt(21, 'him'), 'boom', 0.4)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
