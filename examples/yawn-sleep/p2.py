"""Part two: Fluff fell asleep, and Mister Clang needed a lullaby."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from lib import *


def float_y(t, t0, base=2800, top=1900):
    return lerp(base, top, ease_io(p_(t, t0, 2.5))) - 30 * math.sin(t * 2)


def lying_clang(w, t, x, yb, s, face='sleep'):
    spr = clang(face, 'down', False)
    put(w, spr, x, yb, s=s, ang=88, shadow=False, sx=1 + 0.02 * math.sin(t * 2.2))


def S1(t):
    w = bg_night().copy()
    tc, ty, tf = wt(1, 'Clang'), wt(1, 'yawned'), wt(1, 'asleep')
    yawning = ty <= t < ty + 1.4
    draw_clang(w, t, 1150, 2880, 0.85, 'yawn' if yawning else 'grin', 'up' if yawning else 'down', stuffed=True)
    draw_fluff(w, t, 520, 2820, 0.75, 'sleep' if t >= tf else 'shock', breathe=t >= tf)
    if t >= tf:
        zzz(w, 650, 2200, t, tf + 0.1, 0.9, seed=1)
    c = camlerp(t, [(0, 1100, 1300, 1.4), (ty + 0.6, 1100, 1300, 1.4), (tf - 0.2, 600, 2150, 1.6), (BOUNDS[1], 600, 2150, 1.7)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    ty, ts, tf, te = wt(2, 'yawn'), wt(2, 'sleep'), wt(2, 'Fluff'), wt(2, 'Ever')
    if t < tf - 0.2:
        folk(w, t, 280, 2650, 0.6, 'mayor', ts, seed=1)
        folk(w, t, 1350, 2650, 0.6, 'baker', ts + 0.15, seed=2, lean=-1)
        yawn_wave(w, 810, 2000, t, ty + 0.1)
        draw_mia(w, t, 810, 2650, 0.95, 'yawn' if ty <= t < ty + 1.3 else 'happy', (150, 150) if ty <= t < ty + 1.3 else (8, 8))
        c = (810, 2000, 1.15)
    else:
        draw_fluff(w, t, 810, 2800, 1.0, 'shock' if t < te else 'happy', hop=60 * abs(math.sin(t * 6)) if t >= te else 0)
        sparkles(w, 810, 2300, p_(t, te, 1.0), spread=260, seed=5)
        c = (810, 2250, 1.6 + 0.2 * p_(t, tf, 2.0))
    return cam(w, *c), {}


def S3(t): return side_closeup(t, ls(3), 'sleep', 'night', confetti=False, sleep=True)


def S4(t):
    w = bg_night().copy()
    tsh, ttk, ttr = wt(4, 'shook'), wt(4, 'tickled'), wt(4, 'trumpet')
    shake = 30 * math.sin(t * 40) if tsh <= t < tsh + 0.8 else 0
    draw_fluff(w, t, 1000 + shake, 2800, 0.9, 'sleep', breathe=True)
    zzz(w, 1150, 2150, t, BOUNDS[3] - 2, 0.9, seed=2)
    if t < ttr - 0.1:
        face, arms = ('determined', (150, 150)) if t < ttk else ('happy', (150, 150 + 20 * math.sin(t * 20)))
        draw_mia(w, t, 560, 2780, 0.9, face, arms)
        if t >= ttk:
            sparkles(w, 950, 2400, p_(t, ttk, 0.9), spread=200, seed=3, size=0.6)
    else:
        draw_mia(w, t, 520, 2780, 0.9, 'determined', (8, 120))
        put(w, trumpet(), 790, 2200, s=0.8, shadow=False, anchor='c')
        notes(w, 950, 2100, t, ttr + 0.2, seed=4, size=0.9)
        shockwave(w, 1000, 2200, p_(t, ttr + 0.2, 0.7), maxr=600)
    c = camlerp(t, [(BOUNDS[3], 800, 2100, 1.35), (ttr, 800, 2100, 1.35), (BOUNDS[4], 850, 2050, 1.5)])
    return cam(w, *c, shake=0.1 if t >= ttr + 0.2 else 0, t=t), {}


def S5(t):
    w = bg_night().copy()
    tf = wt(5, 'floated')
    draw_mia(w, t, 450, 2700, 0.85, 'shock' if t >= tf + 0.3 else 'sad', (8, 8))
    y = float_y(t, tf, 2800, 1700)
    draw_fluff(w, t, 1000, y, 0.8, 'sleep', shadow=t < tf, breathe=True)
    zzz(w, 1150, y - 500, t, BOUNDS[4] - 1, 0.9, seed=3)
    c = camlerp(t, [(BOUNDS[4], 800, 2100, 1.3), (tf, 800, 2100, 1.3), (BOUNDS[5], 850, 1800, 1.2)])
    return cam(w, *c), {}


def S6(t):
    w = bg_night().copy()
    tl, tsft = wt(6, 'looked'), wt(6, 'soft')
    draw_clang(w, t, 900, 2880, 0.95, 'soft' if t >= tsft else 'grump', 'down', stuffed=True)
    draw_fluff(w, t, 330, 1400 - 30 * math.sin(t * 2), 0.5, 'sleep', shadow=False, breathe=True)
    zzz(w, 420, 1150, t, BOUNDS[5] - 1, 0.6, seed=4)
    hearts(w, 900, 900, p_(t, tsft, 1.6), seed=2)
    c = camlerp(t, [(BOUNDS[5], 750, 1400, 1.2), (tsft - 0.3, 800, 1150, 1.4), (BOUNDS[6], 880, 1000, 1.8)])
    return cam(w, *c), {}


def S7(t):
    w = bg_night().copy()
    th = wt(7, 'hundred')
    draw_clang(w, t, 810, 2880 + 900, 1.25, 'soft', 'down', stuffed=True)
    img = cam(w, 810, 1050, 1.6 + 0.2 * p_(t, BOUNDS[6], 4))
    return vig(desat(img, 0.25), 0.6), {}


def flashback(img):
    img = desat(img, 0.6)
    img = tint(img, (120, 90, 60), 0.18)
    return vig(img, 0.7)


def S8(t):
    w = bg_bedroom().copy()
    tn, ts = wt(8, 'nobody'), wt(8, 'song')
    put(w, bed(False), 810, 2350, s=1.0, shadow=False)
    put(w, skid(2, False, True), 560, 2290, s=0.7, shadow=False)
    put(w, bed(True), 810, 2350, s=1.0, shadow=False)
    # an empty doorway on the right: nobody comes
    paste(w, rrect(300, 760, 20, (40, 30, 60), bevel=10), 1420, 1580)
    c = camlerp(t, [(BOUNDS[7], 760, 1950, 1.45), (BOUNDS[8], 680, 1900, 1.65)])
    return flashback(cam(w, *c, lift=0.05)), {}


def S9(t):
    w = bg_bedroom().copy()
    tb, td = wt(9, 'built'), wt(9, 'dark')
    put(w, bed(False), 810, 2350, s=1.0, shadow=False)
    put(w, skid(2, False, True), 560, 2290, s=0.7, shadow=False)
    put(w, bed(True), 810, 2350, s=1.0, shadow=False)
    q = p_(t, tb, 0.5)
    if q > 0:
        put(w, alarm_clock(1.0), 1300, 2400, s=0.6 * ease_out_back(q))
        sparkles(w, 1300, 1950, p_(t, tb, 1.0), spread=250, seed=6)
    img = cam(w, 900, 1900, 1.35, lift=0.05)
    img = flashback(img)
    return vig(img, 0.5 * p_(t, td, 1.0)), {}


def S10(t):
    w = bg_night().copy()
    tl = wt(10, 'lullaby')
    draw_clang(w, t, 1150, 2880, 0.85, 'soft' if t < tl + 0.3 else 'smile', 'down', stuffed=True)
    draw_mia(w, t, 450, 2620, 0.9, 'happy', (8, 120))
    draw_fluff(w, t, 680, 1700 - 30 * math.sin(t * 2), 0.45, 'sleep', shadow=False, breathe=True)
    hearts(w, 800, 1700, p_(t, tl, 1.6), seed=3, size=1.2)
    notes(w, 450, 1700, t, tl, seed=5)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.1), (tl, 810, 1900, 1.1), (BOUNDS[10], 820, 1700, 1.25)])
    return cam(w, *c, lift=0.1), {}


def S11(t):
    w = bg_night().copy()
    ts, tb, tm, td, to = wt(11, 'sang'), wt(11, 'baker'), wt(11, 'mayor'), wt(11, 'dog'), wt(11, 'howled')
    people = [(250, 'baker', tb), (640, 'mayor', tm)]
    for i, (x, kind, t0) in enumerate(people):
        q = p_(t, t0 - 0.15, 0.35)
        if q > 0:
            put(w, adult(kind, False, 'sing'), x, 2650, s=0.7 * ease_out_back(q))
            notes(w, x + 50, 1700, t, t0, seed=i, size=0.8, n=3)
    q = p_(t, td - 0.15, 0.35)
    if q > 0:
        put(w, dog(False, t >= to), 1050, 2700, s=0.9 * ease_out_back(q))
        notes(w, 1150, 2100, t, to, seed=7, size=0.9, n=3)
    draw_mia(w, t, 1400, 2500, 0.75, 'calm', (8, 8))
    c = camlerp(t, [(BOUNDS[10], 810, 2050, 1.1), (td, 810, 2050, 1.1), (to, 1050, 2200, 1.5), (BOUNDS[11], 1050, 2200, 1.55)])
    return cam(w, *c, shake=0.08 if t > to + 0.5 else 0, t=t), {}


def S12(t):
    w = bg_night().copy()
    th = wt(12, 'heavy')
    ticks = [wt(12, 'tick', 0), wt(12, 'tock'), wt(12, 'tick', 1)]
    draw_clang(w, t, 810, 2880 + 900, 1.25, 'sleep' if t >= th else 'soft', 'down', stuffed=True)
    notes(w, 300, 1200, t, BOUNDS[11], seed=2, size=0.9)
    for k, tk in enumerate(ticks):
        big_word(w, ['tick', 'tock', 'tick'][k], 300 if k % 2 == 0 else 1320, 700, p_(t, tk, 0.9), 150, (255, 240, 200), rot=-6 if k % 2 == 0 else 6)
    img = cam(w, 810, 1050, 1.55 + 0.25 * p_(t, th, 3))
    return vig(img, 0.3 + 0.3 * p_(t, th, 2)), {}


def S13(t):
    w = bg_night().copy()
    tf = wt(13, 'asleep')
    if t < tf:
        draw_clang(w, t, 810, 2880, 0.8, 'sleep', 'down', stuffed=True, ang=-30 * ease_io(p_(t, BOUNDS[12], max(0.3, tf - BOUNDS[12]))))
    else:
        lying_clang(w, t, 850, 2520, 0.38)
        put(w, alarm_clock(1.0, False, True), 1480, 2560, s=0.35)
        zzz(w, 450, 2000, t, tf, 1.1, seed=4)
    draw_mia(w, t, 1250, 2880, 0.6, 'shock' if t >= tf else 'happy', (8, 8))
    c = camlerp(t, [(BOUNDS[12], 810, 1900, 1.1), (tf, 810, 1900, 1.1), (tf + 0.6, 850, 2300, 1.25), (BOUNDS[13], 850, 2300, 1.25)])
    return cam(w, *c, shake=0.3 * (1 - p_(t, tf, 0.6)) if t >= tf else 0, t=t), {}


def S14(t):
    w = bg_night().copy()
    tsn, tw = wt(14, 'snoring'), wt(14, 'woke')
    lying_clang(w, t, 850, 2520, 0.38)
    zzz(w, 450, 2000, t, BOUNDS[13] - 2, 1.1, seed=4)
    awake = t >= tw
    y = lerp(1400, 2100, ease_io(p_(t, tsn, max(0.4, tw - tsn)))) - (180 * abs(math.sin((t - tw) * 6)) if awake else 0)
    draw_fluff(w, t, 1150, y, 0.65, 'cheer' if awake else 'sleep', shadow=False, breathe=not awake)
    sparkles(w, 1150, y - 250, p_(t, tw, 1.0), spread=260, seed=9)
    c = camlerp(t, [(BOUNDS[13], 850, 2000, 1.2), (tw, 850, 2150, 1.3), (BOUNDS[14], 850, 2150, 1.35)])
    return cam(w, *c), {'confetti': tw} if awake else {}


def S15(t): return side_closeup(t, ls(15), 'cheer', 'night')


def S16(t):
    w = bg_night().copy()
    tg, tb = wt(16, 'gave'), wt(16, 'blanket')
    lying_clang(w, t, 850, 2520, 0.38, 'smile' if t >= tb else 'sleep')
    zzz(w, 450, 2000, t, BOUNDS[15] - 3, 1.1, seed=4)
    draw_fluff(w, t, 1350, 2560, 0.55, 'happy')
    q = p_(t, tg, max(0.5, tb - tg))
    if q > 0:
        x = lerp(1350, 950, ease_io(q))
        y = lerp(1950, 2240, ease_out(q)) - 200 * math.sin(q * math.pi)
        put(w, cloud(640, 240, 7, WOOL), x, y, s=0.4 + 0.6 * q, shadow=False, anchor='c')
    hearts(w, 900, 1950, p_(t, tb, 1.4), seed=4)
    c = camlerp(t, [(BOUNDS[15], 850, 2150, 1.25), (BOUNDS[16], 850, 2250, 1.3)])
    return cam(w, *c), {}


def S17(t):
    w = bg_town('day').copy()
    tw, ts = wt(17, 'woke'), wt(17, 'smiling')
    if t < tw:
        lying_clang(w, t, 850, 2050, 0.38, 'sleep')
    else:
        q = ease_out_back(p_(t, tw, 0.5))
        draw_clang(w, t, 810, 2880, 0.85 * max(0.2, q) if q < 1 else 0.85, 'smile' if t >= ts else 'shock', 'down', stuffed=False)
    sparkles(w, 810, 1300, p_(t, ts, 1.2), spread=350, seed=10)
    c = camlerp(t, [(BOUNDS[16], 810, 2200, 1.25), (tw, 810, 2200, 1.25), (ts, 810, 1350, 1.3), (BOUNDS[17], 810, 1300, 1.35)])
    return cam(w, *c, lift=0.0), {}


def S18(t):
    tmb, tn = wt(18, 'music'), wt(18, 'night')
    w = (bg_night() if t >= tn else bg_town('day')).copy()
    music = t >= tmb
    draw_clang(w, t, 1050, 2880, 0.8, 'smile', 'down', music=music)
    if music:
        sparkles(w, 1080, 900, p_(t, tmb, 1.0), spread=350, seed=11)
        notes(w, 1080, 700, t, tmb, seed=12, size=1.0, n=5)
    if t >= tn:
        for i, (x, kind) in enumerate([(250, 'mom'), (520, 1)]):
            folk(w, t, x, 2700 if i == 0 else 2850, 0.6 if i == 0 else 0.75, kind, tn + 0.1 * i, seed=i)
    c = camlerp(t, [(BOUNDS[17], 950, 1200, 1.3), (tmb + 0.5, 950, 1200, 1.3), (tn, 810, 1900, 1.1), (BOUNDS[18], 810, 1900, 1.1)])
    return cam(w, *c), {}


def S19(t): return side_closeup(t, ls(19), 'cheer', 'night')


def S20(t):
    w = bg_bedroom(True).copy()
    ty, tb = wt(20, 'yawn'), wt(20, 'big')
    shake = 12 * math.sin(t * 35) if t >= tb else 0
    put(w, bed(False), 810 + shake, 2700, s=1.0, shadow=False)
    draw_mia(w, t, 600 + shake, 2450, 0.75, 'shock' if t >= ty else 'calm', (8, 8), shadow=False)
    draw_fluff(w, t, 1000 + shake, 2380, 0.4, 'shock' if t >= ty else 'sleep', shadow=False)
    put(w, bed(True), 810 + shake, 2700, s=1.0, shadow=False)
    c = camlerp(t, [(BOUNDS[19], 810, 2000, 1.2), (tb, 780, 2050, 1.4), (BOUNDS[20], 780, 2100, 1.5)])
    return vig(cam(w, *c, shake=0.12 if t >= tb else 0, t=t), 0.5), {}


def S21(t):
    w = bg_bedroom(True).copy()
    tu, tm = wt(21, 'under'), wt(21, 'mine')
    put(w, bed(False), 810, 2700, s=1.0, shadow=False)
    draw_mia(w, t, 600, 2450, 0.75, 'shock', (8, 8), shadow=False)
    draw_fluff(w, t, 1000, 2380, 0.4, 'scared', shadow=False)
    put(w, bed(True), 810, 2700, s=1.0, shadow=False)
    # darkness under the bed
    paste(w, rrect(1100, 150, 40, (10, 8, 20), bevel=20, spec=0.0, amb=1.0), 810, 2790)
    if t >= tu:
        blink = 0.15 if (t - tu) % 2.0 < 0.12 else 1.0
        for dx in (-70, 70):
            paste(w, ellipse(80, max(6, int(60 * blink)), (255, 230, 80), bevel=14, spec=0.9, amb=1.0), 900 + dx, 2790)
    c = camlerp(t, [(BOUNDS[20], 780, 2100, 1.4), (tu, 800, 2500, 1.6), (BOUNDS[21], 860, 2650, 2.3)])
    fx = {}
    if t >= le(21) + 0.6:
        fx['black'] = 1.0
    return vig(cam(w, *c), 0.4 + 0.4 * p_(t, tu, 1.0)), fx


def CARD(t): return card_scene(t, 'night')


def events():
    E_ = []
    a = E_.append
    a((wt(1, 'yawned'), 'wind', 0.45)); a((wt(1, 'asleep'), 'tickle', 0.3))
    a((wt(2, 'yawn'), 'wind', 0.35)); a((wt(2, 'Fluff'), 'whoosh', 0.35)); a((wt(2, 'Ever'), 'pop', 0.45))
    a((ls(3), 'tickle', 0.3))
    a((wt(4, 'shook'), 'rolling', 0.4)); a((wt(4, 'tickled'), 'tickle', 0.45)); a((wt(4, 'trumpet') + 0.2, 'trombone', 0.55))
    a((wt(5, 'floated'), 'sparkle', 0.45))
    a((wt(6, 'soft'), 'sparkle', 0.4))
    a((wt(8, 'song'), 'tick', 0.2))
    a((wt(9, 'built'), 'pop', 0.45)); a((wt(9, 'built') + 0.1, 'sparkle', 0.35))
    a((wt(10, 'lullaby'), 'sparkle', 0.55))
    a((wt(11, 'baker'), 'pop', 0.4)); a((wt(11, 'mayor'), 'pop', 0.4)); a((wt(11, 'dog'), 'pop', 0.4)); a((wt(11, 'howled') + 0.4, 'trombone', 0.45))
    a((wt(12, 'tick', 0), 'tick', 0.5)); a((wt(12, 'tock'), 'tick', 0.45)); a((wt(12, 'tick', 1), 'tick', 0.5))
    a((wt(13, 'asleep'), 'boom', 0.4)); a((wt(13, 'asleep') + 0.2, 'poof', 0.4))
    a((wt(14, 'woke'), 'pop', 0.55)); a((wt(14, 'woke'), 'cheer', 0.4))
    for i in (15, 19):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(16, 'gave'), 'whoosh', 0.35)); a((wt(16, 'blanket'), 'poof', 0.35))
    a((wt(17, 'woke'), 'pop', 0.4)); a((wt(17, 'smiling'), 'sparkle', 0.5))
    a((wt(18, 'music'), 'sparkle', 0.5)); a((wt(18, 'night'), 'tickle', 0.3))
    a((wt(20, 'yawn'), 'stinger', 0.45)); a((wt(20, 'big'), 'rumble', 0.5))
    a((wt(21, 'under'), 'stinger', 0.55)); a((wt(21, 'mine'), 'boom', 0.45))
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
