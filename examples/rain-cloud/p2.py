"""Part two: the last jar."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
from rainlib import *
from p1 import draw_mildew, vignette_wrap, transform_scale, qmark_cached, PPL, CARD, S2 as P1_S2


def S1(t):
    w = bg_town('day').copy()
    te = wt(1, 'Except')
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s, sx=bob(t + k)[0], sy=bob(t + k)[1])
        mini_rainbow(w, x, head_top(spr, s, yb) - 70, 0.3, 1.0)
    draw_noa(w, t, 810, 2750, 0.85, 'happy' if t < te else 'nervous', (8, 8), cloud='happy', cscale=0.7)
    # far hill tower with a dark little cloud
    put(w, tower(), 1350, 1700, s=0.25, shadow=False)
    personal_cloud(w, t, 1350, 1700 - 1500 * 0.25, s=0.5, mood='sad', tint=0.9, rain=1.0, seed=3)
    c = camlerp(t, [(0, 810, 2100, 1.2), (te - 0.1, 810, 2100, 1.25), (te + 0.4, 1330, 1550, 2.6), (BOUNDS[1], 1330, 1550, 2.7)])
    return cam(w, *c), {}


def S2(t):
    return P1_S2(t)


def S3(t):
    w = bg_town('day').copy()
    tc = wt(3, 'case')
    draw_noa(w, t, 810, 2700, 1.15, 'determined' if t > tc else 'happy', (8, 150), cloud='happy', cscale=0.8)
    hx, hy = 810 + 160 * 1.15 + 120, 2700 - 490 * 1.15 - 230
    put(w, magnifier(), hx, hy, s=1.0 * ease_out_back(p_(t, wt(3, 'And'), 0.4)), shadow=False, anchor='c', ang=10 * math.sin(t * 3))
    sparkles(w, hx, hy, p_(t, tc, 1.0), spread=180, seed=4)
    c = camlerp(t, [(BOUNDS[2], 810, 1950, 1.3), (BOUNDS[3], 860, 1850, 1.5)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'cheer', rain=0.6)


def S5(t):
    w = bg_town('day').copy()
    tp = wt(5, 'puddles')
    pts = [(810, 2800), (880, 2560), (860, 2350), (800, 2170), (820, 2020), (860, 1900)]
    for k, (x, y) in enumerate(pts):
        q = p_(t, tp - 0.3 + k * 0.12, 0.3)
        if q > 0:
            put(w, puddle(), x, y, s=(1.4 - k * 0.18) * ease_out_back(q), shadow=False, anchor='c')
    put(w, tower(), 1350, 1700, s=0.25, shadow=False)
    c = camlerp(t, [(BOUNDS[4], 820, 2450, 1.6), (wt(5, 'hill') - 0.2, 860, 1950, 1.6), (BOUNDS[5], 1200, 1550, 2.0)])
    return cam(w, *c), {}


def jar_closeup(t, t0, t1, content, cracked, label, tlabel=None, mood='dusk', flash_t=None):
    w = blurred(mood).copy()
    lab = label if (tlabel is None or t >= tlabel) else None
    sh = 8 * math.sin(t * 40) if content == 'thunder' else 0
    q = p_(t, t0, 0.35)
    put(w, jar(content, cracked, lab), 810 + sh, 2350, s=3.2 * (0.85 + 0.15 * ease_out_back(q)), shadow=False)
    if tlabel and t >= tlabel:
        sparkles(w, 810, 2000, p_(t, tlabel, 1.0), spread=260, seed=7)
    fx = {}
    if flash_t and t >= flash_t:
        fx['flash'] = max(0, 1 - p_(t, flash_t, 0.25)) * 0.7
    return vignette_wrap(cam(w, 810, 1800, 1.4 + 0.15 * p_(t, t0, t1 - t0), shake=0.2 if sh else 0, t=t), 0.6), fx


def S6(t): return jar_closeup(t, BOUNDS[5], BOUNDS[6], 'thunder', True, None, flash_t=wt(6, 'thunder'), mood='day')
def S7(t): return jar_closeup(t, BOUNDS[6], BOUNDS[7], None, True, 'mine', tlabel=wt(7, 'mine'), mood='day')
def S8(t): return side_closeup(t, ls(8), 'scared', bg='day', confetti=False)


def S9(t):
    w = bg_town('dusk').copy()
    put(w, tower(), 1100, 2500, s=1.35, shadow=False)
    q = p_(t, BOUNDS[8], BOUNDS[9] - BOUNDS[8])
    draw_noa(w, t, lerp(300, 520, q), 2800, 0.6, 'nervous', (8, 8), cloud='scared', cscale=0.8, hop=abs(math.sin(t * 7)) * 12)
    c = camlerp(t, [(BOUNDS[8], 810, 2200, 1.2), (BOUNDS[9], 900, 1500, 1.25)])
    return vignette_wrap(cam(w, *c), 0.8), {}


def sitting_mildew(w, t, x, yb, s, face='cold', jar_=True, jshake=0):
    # standing sprite tucked behind a rock reads as sitting
    put(w, mildew(face, False, vacuum=False), x, yb + 520 * s, s=s, shadow=False)
    put(w, rock(), x, yb + 520 * s + 30, s=s * 1.0)
    if jar_:
        put(w, jar('thunder', True, 'mine'), x + 10 + jshake, yb - 520 * s, s=0.6 * s, shadow=False, anchor='c')


def S10(t):
    w = bg_town('dusk').copy()
    put(w, tower(), 1400, 2350, s=1.0, shadow=False)
    sitting_mildew(w, t, 810, 2500, 1.0, 'cold')
    c = camlerp(t, [(BOUNDS[9], 810, 2100, 1.3), (BOUNDS[10], 810, 2000, 1.55)])
    return vignette_wrap(cam(w, *c), 0.9), {}


def S11(t):
    w = bg_town('dusk').copy()
    put(w, tower(), 1400, 2350, s=1.0, shadow=False)
    sitting_mildew(w, t, 1050, 2500, 0.9, 'cold')
    draw_noa(w, t, 420, 2800, 0.9, 'nervous', (8, 40), cloud='happy', cscale=0.7)
    tw = wt(11, 'whose')
    put(w, qmark_cached(), 740, 1700, s=0.5 * ease_out_back(p_(t, tw, 0.4)), shadow=False, anchor='c', ang=8 * math.sin(t * 4))
    c = camlerp(t, [(BOUNDS[10], 760, 2100, 1.3), (BOUNDS[11], 760, 2050, 1.4)])
    return vignette_wrap(cam(w, *c), 0.8), {}


def S12(t):
    w = bg_town('dusk').copy()
    tm = wt(12, 'mine')
    sitting_mildew(w, t, 810, 2600, 1.5, 'cry' if t >= tm else 'cold', jshake=6 * math.sin(t * 30))
    c = camlerp(t, [(BOUNDS[11], 810, 1700, 1.6), (BOUNDS[12], 810, 1650, 1.9)])
    return vignette_wrap(cam(w, *c), 1.0), {}


def S13(t):
    w = bg_town('dusk').copy()
    sitting_mildew(w, t, 810, 2600, 1.5, 'cry', jshake=4 * math.sin(t * 30))
    c = camlerp(t, [(BOUNDS[12], 810, 1600, 2.0), (BOUNDS[13], 810, 1550, 2.4)])
    return vignette_wrap(cam(w, *c), 1.0), {}


def stars(w, p, seed=9):
    if p <= 0:
        return
    rnd = random.Random(seed)
    for k in range(18):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(150, 1300)
        put(w, star_spr((255, 250, 210)), x, y, s=0.25 * clamp01(p * 2 - k / 18) * rnd.uniform(0.6, 1.1), shadow=False, anchor='c')


def S14(t):
    w = bg_town('dusk').copy()
    ts = wt(14, 'stayed')
    stars(w, p_(t, BOUNDS[13], BOUNDS[14] - BOUNDS[13]))
    put(w, tower(), 1450, 2300, s=0.9, shadow=False)
    sitting_mildew(w, t, 980, 2550, 0.85, 'cry')
    draw_noa(w, t, 560, 2550 + 300, 0.8, 'sad' if t < ts else 'happy', (8, 8), cloud='sad', cscale=0.6, rain=0.4)
    put(w, rock(), 560, 2550 + 320, s=0.6)
    c = camlerp(t, [(BOUNDS[13], 780, 2150, 1.35), (BOUNDS[14], 780, 2150, 1.2)])
    return vignette_wrap(cam(w, *c), 0.7), {'warm': p_(t, ts, 0.8)}


def big_storm(w, t, x, y, g, rain=1.0):
    if g <= 0:
        return
    if rain:
        rain_from(w, x, y + 300 * g, 2880, 1200 * g, t, rain * 4, seed=7)
    put(w, drizzle('sad', 0.95), x, y, s=3.2 * g, shadow=False, anchor='c', ang=3 * math.sin(t * 3))


def S15(t):
    w = bg_town('gray').copy()
    to, tb = wt(15, 'opened'), wt(15, 'biggest')
    sitting_mildew(w, t, 810, 2650, 1.0, 'cry', jar_=t < to)
    if t >= to:
        put(w, jar('thunder', True, 'mine'), 810, 2650 - 420, s=0.6, shadow=False, anchor='c', ang=20)
    g = ease_out(p_(t, to + 0.1, max(0.4, tb - to + 0.6)))
    big_storm(w, t, 810, lerp(2200, 900, g), g, rain=0.8 if t > tb else 0)
    c = camlerp(t, [(BOUNDS[14], 810, 2200, 1.4), (tb, 810, 1600, 1.15), (BOUNDS[15], 810, 1500, 1.1)])
    return vignette_wrap(cam(w, *c, shake=0.5 * p_(t, tb, 0.3) * (1 - p_(t, tb + 0.5, 0.5)), t=t), 0.9), {}


def S16(t):
    w = bg_town('gray').copy()
    tt, tl, tr = wt(16, 'Thunder'), wt(16, 'Lightning'), wt(16, 'Rain')
    big_storm(w, t, 810, 900, 1.0, rain=1.0 if t > tr else 0.3)
    sitting_mildew(w, t, 810, 2650, 1.0, 'cry', jar_=False)
    fx = {'rain': 1.6 if t > tr else 0}
    if t >= tl:
        bolt, off = poly([(780, 1200), (900, 1200), (820, 1600), (960, 1600), (700, 2300), (780, 1720), (640, 1720)], (255, 235, 90), bevel=14, spec=0.9)
        if t < tl + 0.35:
            w.alpha_composite(bolt, (int(off[0]), int(off[1])))
        fx['flash'] = max(0, 1 - p_(t, tl, 0.3)) * 0.8
    shake = 1.2 * (1 - p_(t, tt, 0.7)) if t >= tt else 0
    return vignette_wrap(cam(w, 810, 1800, 1.15, shake=shake, t=t), 0.9), fx


UMB = [(255, 100, 140), (90, 170, 255), (255, 200, 60), (120, 210, 120), (190, 120, 255)]


def S17(t):
    w = bg_town('gray').copy()
    tu, th = wt(17, 'umbrellas'), wt(17, 'her')
    big_storm(w, t, 810, 800, 0.9, rain=1.0)
    sitting_mildew(w, t, 810, 2550, 0.85, 'cry', jar_=False)
    ppl = [(kid(0), 250, 2800, 0.7), (teacher(False), 480, 2780, 0.75), (mayor(False), 1150, 2800, 0.85), (kid(3), 1390, 2820, 0.7)]
    q = ease_out(p_(t, BOUNDS[16], 0.9))
    for k, (spr, x, yb, s) in enumerate(ppl):
        xx = lerp(-300 if x < 810 else 1920, x, q)
        put(w, spr, xx, yb, s=s)
        top = head_top(spr, s, yb)
        uq = p_(t, tu + k * 0.08, 0.3)
        if uq > 0:
            put(w, umbrella(UMB[k]), xx, top + 160, s=0.75 * ease_out_back(uq), shadow=False)
    hq = p_(t, th, 0.35)
    if hq > 0:
        put(w, umbrella(UMB[4]), 810, 2550 - 1300 * 0.85 + 250, s=1.1 * ease_out_back(hq), shadow=False)
    draw_noa(w, t, 810, 2950, 0.7, 'happy', (8, 150), cloud=None)
    c = camlerp(t, [(BOUNDS[16], 810, 2200, 1.15), (BOUNDS[17], 810, 2150, 1.2)])
    return vignette_wrap(cam(w, *c), 0.6), {'rain': 1.2, 'warm': p_(t, th, 0.6)}


def S18(t): return side_closeup(t, ls(18), 'cheer', bg='gray', rain=1.0)


def S19(t):
    w = bg_town('gray').copy()
    td = wt(19, 'drizzle')
    g = 1 - 0.75 * ease_io(p_(t, BOUNDS[18], td - BOUNDS[18] + 0.3))
    big_storm(w, t, 810, lerp(800, 1100, 1 - g), g, rain=g)
    for k, (spr, x, yb, s) in enumerate(PPL):
        hop = abs(math.sin(t * 6 + k)) * 70
        put(w, spr, x, yb - hop, s=s, ang=6 * math.sin(t * 6 + k))
    put(w, mildew('smile' if t > td else 'cry', True, vacuum=False), 810, 2650 - abs(math.sin(t * 6)) * 50, s=0.65)
    draw_noa(w, t, 1050, 2800, 0.7, 'happy', (150, 150), cloud=None, hop=abs(math.sin(t * 6 + 2)) * 70)
    return vignette_wrap(cam(w, 810, 2150, 1.15), 0.4 * g), {'rain': 1.2 * g, 'warm': 1 - g}


def S20(t):
    w = bg_town('dusk').copy()
    put(w, mildew('smile', False, vacuum=False), 810, 3200, s=1.6, sx=bob(t)[0], sy=bob(t)[1])
    sparkles(w, 810, 1500, p_(t, wt(20, 'smiled'), 1.6), spread=420, seed=20, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[19], 810, 1550, 1.7), (BOUNDS[20], 810, 1500, 1.9)])
    return cam(w, *c), {'warm': 1.0}


def S21(t):
    w = bg_town('dusk').copy()
    ppl = [(kid(0), 200, 2650, 0.65), (teacher(False), 420, 2620, 0.7), (kid(2), 1210, 2650, 0.65), (mayor(False), 1420, 2650, 0.8)]
    for k, (spr, x, yb, s) in enumerate(ppl):
        put(w, spr, x, yb, s=s)
        personal_cloud(w, t, x, head_top(spr, s, yb), s=0.45, mood='happy', tint=0.2, rain=0.6, seed=k)
        put(w, umbrella(UMB[k]), x + (60 if k % 2 else -60), head_top(spr, s, yb) + 140, s=0.6, shadow=False)
    put(w, mildew('smile', False, vacuum=False), 980, 2700, s=0.6)
    personal_cloud(w, t, 980, 2700 - 1500 * 0.6 + 200, s=0.5, mood='happy', tint=0.4, rain=0.6, seed=9)
    draw_noa(w, t, 680, 2780, 0.65, 'happy', (8, 8), cloud='happy', cscale=0.7, rain=0.5)
    put(w, umbrella(UMB[4]), 830, 2780 - 1300 * 0.65 + 330, s=0.9, shadow=False)
    c = camlerp(t, [(BOUNDS[20], 820, 2100, 1.5), (BOUNDS[21], 810, 2000, 1.1)])
    return cam(w, *c), {'warm': 0.8}


def S22(t):
    w = bg_town('dusk').copy()
    ts, tsn = wt(22, 'sneezed'), wt(22, 'snow')
    face, tilt, glow, sq = sneeze_state(t, ts)
    sneezing = face in ('sneeze_build', 'sneeze')
    draw_noa(w, t, 810, 2750, 1.1, 'shock' if t > tsn else 'happy', (8, 8), cloud=None)
    cy = 2750 - CLOUD_UP * 1.1
    mood = 'sleepy' if sneezing else ('scared' if t > tsn else 'happy')
    put(w, drizzle(mood, 0.0), 810, cy, s=0.75 * sq[0], sx=sq[0], sy=sq[1], ang=tilt, shadow=False, anchor='c')
    spray(w, 810, cy + 80, 1, p_(t, ts, 0.6), size=0.8, dist=500, seed=22)
    spray(w, 810, cy + 80, -1, p_(t, ts, 0.6), size=0.8, dist=500, seed=23)
    c = camlerp(t, [(BOUNDS[21], 810, 1750, 1.6), (tsn, 810, 1700, 1.5), (BOUNDS[22], 810, 1900, 1.25)])
    fx = {'snow': p_(t, tsn, 0.8) * 1.2}
    if t >= le(22) + 0.9:
        fx['black'] = 1.0
    return vignette_wrap(cam(w, *c), 0.5), fx


def events():
    """Sound-effect cues: list of (time, sfx_name, gain) and music mute ranges."""
    E_ = []
    a = E_.append
    a((wt(1, 'Except'), 'stinger', 0.45))
    a((wt(2, 'sad'), 'pop', 0.45))
    a((wt(3, 'case'), 'sparkle', 0.5))
    for i in (4, 8, 18):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.4))
    for k in range(6):
        a((wt(5, 'puddles') - 0.3 + k * 0.12, 'pop', 0.35))
    a((wt(6, 'thunder'), 'boom', 0.45))
    a((wt(7, 'mine'), 'sparkle', 0.45))
    a((wt(11, 'whose'), 'pop', 0.4))
    a((wt(12, 'mine'), 'stinger', 0.3))
    a((wt(15, 'opened'), 'pop', 0.6)); a((wt(15, 'biggest'), 'rumble', 0.9))
    a((wt(16, 'Thunder'), 'boom', 0.9)); a((wt(16, 'Lightning'), 'flash', 0.7)); a((wt(16, 'Rain'), 'wind', 0.6))
    for k in range(5):
        a((wt(17, 'umbrellas') + k * 0.08, 'whoosh', 0.3))
    a((wt(17, 'her'), 'pop', 0.6))
    a((wt(19, 'danced'), 'cheer', 0.45)); a((wt(19, 'drizzle'), 'sparkle', 0.5))
    a((wt(20, 'smiled'), 'sparkle', 0.6))
    a((wt(22, 'sneezed') - 0.35, 'sneeze', 0.6)); a((wt(22, 'snow'), 'sparkle', 0.6)); a((wt(22, 'snow') + 0.1, 'stinger', 0.5))
    mutes = [(ls(13) - 0.2, le(14) + 0.3), (wt(16, 'Thunder') - 0.1, wt(16, 'Rain')), (le(22) + 0.2, BOUNDS[N])]
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, mutes


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
