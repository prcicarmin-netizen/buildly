"""Part two: Mister Hush's giant note, and why he never sings."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 3')
import engine as E
from slib import *

GY = 2760
HC = [(255, 205, 220), (190, 225, 255), (255, 235, 170), (200, 240, 200), (230, 210, 255)]


def S1(t):
    w = square(bg_town('day').copy())
    tl, tm, ts, tn, tg, tsh = wt(1, 'Last'), wt(1, 'Mister'), wt(1, 'sang'), wt(1, 'note'), wt(1, 'ground'), wt(1, 'shake')
    sing = t > ts - 0.05
    draw_hush(w, t, 1050, 2800, 0.72, 'sing' if sing else 'red', (150, 150) if sing else (10, 10), red=0.5)
    if sing:
        note_stream(w, t, 1050, 1300, 1.5, 7, 4, big=t > tn)
    if t > tn:
        shockwave(w, 1050, 1400, p_(t, tn, 0.9))
    draw_rosa(w, t, 380, 2830, 0.62, 'shock')
    draw_wobble(w, t, 640, 2840, 0.45, 'shock', jig=2.0 if t > tg else 0.4)
    c = camlerp(t, [(0, 1000, 1700, 1.25), (ts, 950, 1800, 1.1), (tg, 810, 2000, 1.0), (BOUNDS[1], 810, 2000, 1.0)])
    img = cam(w, *c, shake=0.5 * p_(t, tg - 0.2, 0.4), t=t)
    return sepia(img) if t < ts else img, {}


def S2(t):
    w = bg_town('day').copy()
    ts, td, tn, te, tdn, th = wt(2, 'singing'), wt(2, 'dance'), wt(2, 'note'), wt(2, 'everything'), wt(2, 'dance', 1), wt(2, 'hard')
    amt = 0.5 * ease_out(p_(t, td, 0.4)) + 1.6 * ease_out(p_(t, tdn, 0.5))
    for k, x in enumerate((300, 810, 1320)):
        dx, dh, da = dance(t, amt, f=2.6, seed=k * 1.7)
        put(w, tree(k), x + dx, 2300 - dh * 0.6, s=0.55, ang=da * 2, shadow=False)
    for k, (x, kind) in enumerate(((330, 'mom'), (1280, 'dad'))):
        sfolk(w, t, x, 2810, 0.62, kind, 'shock' if t > tdn else 'laugh', dance_=amt, seed=k)
    draw_rosa(w, t, 810, 2830, 0.66, 'shock' if t > tdn else 'giggle', (60, 60) if t > tdn else (8, 150), hop=dance(t, amt * 0.6, seed=2)[1])
    if t > tn:
        note_stream(w, t, 1500, 1300, 1.3, 2, 4, big=True)
    c = camlerp(t, [(BOUNDS[1], 810, 2000, 1.15), (tdn, 810, 1950, 1.0), (BOUNDS[2], 810, 1950, 1.0)])
    return cam(w, *c, shake=0.35 * p_(t, th, 0.3), t=t), {}


def S3(t): return wside(t, ls(3), 'shock', 'day', confetti=False)


def S4(t):
    w = bg_town('day', houses=False).copy()
    th, ts, te = wt(4, 'houses'), wt(4, 'stomped'), wt(4, 'elephants')
    lg = ease_out_back(p_(t, th - 0.1, 0.5))
    for k, x in enumerate((300, 810, 1320)):
        st = abs(math.sin(t * 5 + k * 2.1)) if t > ts else 0
        draw_house(w, t, x, 2560 + (k % 2) * 220, 1.2, HC[k], seed=k, legs=lg, mood='cheer', hop=260 * st)
        if t > ts and st < 0.12:
            poof(w, x, 2560 + (k % 2) * 220, (t * 2.5) % 1, size=0.5, col=(220, 200, 170), seed=k)
    c = camlerp(t, [(BOUNDS[3], 810, 2100, 1.1), (ts, 810, 2050, 1.0), (BOUNDS[4], 810, 2050, 1.0)])
    sh = 0.35 * abs(math.sin(t * 10)) if t > ts else 0
    return cam(w, *c, shake=sh, t=t), {}


def S5(t):
    w = bg_town('day').copy()
    tl, ts, tt = wt(5, 'lamp'), wt(5, 'spun'), wt(5, 'tops')
    for k, x in enumerate((260, 810, 1360)):
        sp = max(0, t - ts) * 900 * (1 if k % 2 else -1)
        put(w, lamp_post(True), x + 40 * math.sin(t * 3 + k) * (t > ts), 2780, s=0.95, ang=8 * math.sin(math.radians(sp)) if t > ts else 0,
            sx=max(0.18, abs(math.cos(math.radians(sp)))) if t > ts else 1.0, shadow=True)
        if t > ts:
            sparkles(w, x, 1700, p_(t, ts + k * 0.15, 0.9), spread=200, seed=k, n=4)
    draw_wobble(w, t, 1080, 2840, 0.45, 'shock', jig=1.0)
    c = camlerp(t, [(BOUNDS[4], 810, 1900, 1.0), (ts, 810, 1950, 1.05), (BOUNDS[5], 810, 1950, 1.05)])
    return cam(w, *c), {}


def S6(t):
    w = bg_town('day').copy()
    tb, th, ts, tf = wt(6, 'benches'), wt(6, 'hopped'), wt(6, 'street'), wt(6, 'frogs')
    for k in range(3):
        q = max(0, t - th - k * 0.2)
        x = lerp(1450 - k * 420, -300 - k * 420, min(1, q / 3.2)) if t > th else 1300 - k * 420
        hp = 380 * abs(math.sin(q * 4.2)) if t > th else 0
        y = 2700 - k * 90
        put(w, bench(True), x, y - hp, s=0.75 - k * 0.08, ang=-12 * math.sin(q * 4.2) if t > th else 0)
    draw_rosa(w, t, 1250, 2840, 0.6, 'shock')
    c = camlerp(t, [(BOUNDS[5], 810, 2200, 1.1), (th, 810, 2100, 1.0), (BOUNDS[6], 700, 2100, 1.0)])
    return cam(w, *c), {}


def S7(t):
    w = square(bg_town('day').copy())
    tc, th, tm, tt, tf = wt(7, 'clapped'), wt(7, 'hands'), wt(7, 'mouth'), wt(7, 'town'), wt(7, 'froze')
    cl = t > tc
    draw_hush(w, t, 810, 2800, 0.72, 'shock' if cl else 'sing', (150, 150) if not cl else (10, 10), shush=cl, red=0.3)
    if not cl:
        note_stream(w, t, 810, 1300, 1.4, 3, 4, big=True)
    else:
        poof(w, 860, 2800 - 1880 * 0.72 + 200, p_(t, tc, 0.5), size=0.4)
    for k, x in enumerate((250, 1380)):
        sfolk(w, t, x, 2830, 0.55, ('baker', 'mayorb')[k], 'shock', dance_=0 if t > tf else 0.8, seed=k)
    hx, hy = hush_head(810, 2800, 0.72)
    c = camlerp(t, [(BOUNDS[6], 810, 2000, 1.0), (tc, hx, hy + 300, 1.5), (tf, 810, 2000, 1.0), (BOUNDS[7], 810, 2000, 1.0)])
    img = cam(w, *c)
    return (desat(img, 0.3 * p_(t, tf, 0.4))), {}


def S8(t):
    w = square(bg_town('day').copy())
    tw, tn, ts = wt(8, 'whispered'), wt(8, 'never'), wt(8, 'sing')
    draw_hush(w, t, 1000, 2800, 0.72, 'sad', (10, 10), red=0.0)
    draw_rosa(w, t, 420, 2830, 0.65, 'soft')
    draw_wobble(w, t, 660, 2840, 0.45, 'sad', jig=0.2)
    hx, hy = hush_head(1000, 2800, 0.72)
    c = camlerp(t, [(BOUNDS[7], 800, 2000, 1.0), (tw, hx - 50, hy + 300, 1.5), (BOUNDS[8], hx - 50, hy + 300, 1.6)])
    return vig(cam(w, *c), 0.3), {}


def S9(t):
    w = bg_class().copy()
    tsc, tsh, tn, tk, tst, to = wt(9, 'school'), wt(9, 'show'), wt(9, 'note'), wt(9, 'knocked'), wt(9, 'stage'), wt(9, 'over')
    q = ease_in(p_(t, tk - 0.1, to - tk + 0.4))
    put(w, stage(), 810, 2850, s=1.05, ang=-25 * q, shadow=False)
    put(w, kid_hush('sing' if t > tn - 0.2 else 'happy'), 810 - 200 * q, 2700 + 60 * q, s=1.5, ang=-35 * q, shadow=False)
    if t > tn - 0.2:
        note_stream(w, t, 860, 1500, 1.1, 4, 4, big=True)
        if t > tk:
            shockwave(w, 810, 1700, p_(t, tk, 0.8))
    c = camlerp(t, [(BOUNDS[8], 810, 2100, 1.1), (tk, 810, 2050, 1.0), (BOUNDS[9], 810, 2050, 1.0)])
    return sepia(cam(w, *c, shake=0.3 * p_(t, tk, 0.2) * (1 - p_(t, to + 0.3, 0.3)), t=t)), {}


def ease_in(x):
    x = clamp01(x)
    return x * x


def S10(t):
    tl, ts, tq, tnb, ta = wt(10, 'laughed'), wt(10, 'So'), wt(10, 'quiet'), wt(10, 'nobody'), wt(10, 'again')
    if t < ts - 0.1:
        w = bg_class().copy()
        put(w, stage(), 810, 2850, s=1.05, ang=-25, shadow=False)
        put(w, kid_hush('sad'), 610, 2760, s=1.5, ang=-35, shadow=False)
        for k, x in enumerate((250, 600, 1000, 1380)):
            sfolk(w, t, x, 2840, 0.75, k, 'laugh', hop=30 * abs(math.sin(t * 8 + k)))
        img = cam(w, 810, 2150, 1.0)
        return sepia(img), {}
    w = square(bg_town('day').copy())
    draw_hush(w, t, 1000, 2800, 0.72, 'sad', (10, 10), shush=t < tnb)
    draw_rosa(w, t, 420, 2830, 0.65, 'sad')
    hx, hy = hush_head(1000, 2800, 0.72)
    c = camlerp(t, [(ts, 810, 2000, 1.0), (tq, hx - 100, hy + 400, 1.35), (BOUNDS[10], hx - 80, hy + 350, 1.5)])
    return vig(cam(w, *c), 0.35), {}


def S11(t):
    w = square(bg_town('day').copy())
    tw, to, tg, tb, ts, th = wt(11, 'Wobble'), wt(11, 'over'), wt(11, 'gave'), wt(11, 'boot'), wt(11, 'squishy'), wt(11, 'hug')
    q = ease_io(p_(t, tw, to - tw + 0.6))
    wx = lerp(500, 920, q)
    hop = 80 * abs(math.sin(t * 8)) if 0 < q < 1 else 0
    hug = t > tg
    draw_hush(w, t, 1050, 2800, 0.72, 'shock' if not hug else 'happy', (10, 10))
    draw_wobble(w, t, wx, 2810, 0.55, 'calm' if hug else 'happy', jig=1.2, hop=hop)
    draw_rosa(w, t, 300, 2830, 0.62, 'happy')
    if hug:
        hug_fx(w, t, th - 0.2, 960, 2300, 1.0)
    c = camlerp(t, [(BOUNDS[10], 810, 2200, 1.1), (tb, 950, 2500, 1.6), (BOUNDS[11], 950, 2450, 1.6)])
    return cam(w, *c), {}


def S12(t): return wside(t, ls(12), 'cheer', 'day')


def S13(t):
    w = square(bg_town('day').copy())
    tn, tw, tb, tf = wt(13, 'note'), wt(13, 'wrong'), wt(13, 'big'), wt(13, 'friends')
    draw_rosa(w, t, 560, 2830, 0.8, 'determined' if t < tb else 'happy', (8, 8) if t < tf else (150, 150))
    draw_hush(w, t, 1200, 2800, 0.72, 'worried' if t < tf else 'happy', (10, 10))
    if t > tf:
        hearts(w, 900, 1700, p_(t, tf, 1.0), n=4, seed=2)
    c = camlerp(t, [(BOUNDS[12], 700, 2000, 1.2), (tb, 850, 2000, 1.05), (BOUNDS[13], 850, 2000, 1.05)])
    return cam(w, *c), {}


def S14(t):
    w = square(bg_town('day').copy())
    ts, tl, tb, tj, tm = wt(14, 'sang'), wt(14, 'low'), wt(14, 'baker'), wt(14, 'joined'), wt(14, 'mayor')
    draw_rosa(w, t, 810, 2830, 0.66, 'calm' if t > ts else 'happy', (8, 150) if t > ts else (8, 8), sing=t > ts)
    for x, kind, tt in ((330, 'baker', tb), (1290, 'mayorb', tm)):
        on = t > tt
        sfolk(w, t, x, 2810, 0.62, kind, 'laugh' if on else 'happy', dance_=0.3 * p_(t, tt, 0.4))
        if on:
            note_stream(w, t, x, 1700, 0.7, int(x) % 5, 3)
    c = camlerp(t, [(BOUNDS[13], 810, 2200, 1.35), (tb, 600, 2150, 1.1), (tm, 900, 2050, 1.0), (BOUNDS[14], 900, 2050, 1.0)])
    return cam(w, *c), {}


def S15(t):
    w = square(bg_town('day').copy())
    tt, tb, ts, tu = wt(15, 'tiny'), wt(15, 'breath'), wt(15, 'sang'), wt(15, 'us')
    sing = t > ts - 0.05
    draw_hush(w, t, 1000, 2800, 0.72, 'sing' if sing else 'worried', (10, 10) if not sing else (60, 60), sx=1 + 0.05 * p_(t, tb, 0.5) * (not sing))
    draw_rosa(w, t, 420, 2830, 0.62, 'calm', (8, 150), sing=True)
    if sing:
        note_stream(w, t, 1000, 1350, 1.1, 6, 4)
        sparkles(w, 1000, 1600, p_(t, ts, 1.0), spread=300, seed=7)
    hx, hy = hush_head(1000, 2800, 0.72)
    c = camlerp(t, [(BOUNDS[14], hx - 50, hy + 250, 1.6), (ts, hx - 100, hy + 400, 1.35), (BOUNDS[15], 810, 2000, 1.0)])
    return cam(w, *c), {}


def S16(t):
    w = bg_town('day', houses=False).copy()
    tt, td, ts, tw = wt(16, 'time'), wt(16, "didn't"), wt(16, 'stomp'), wt(16, 'waltzed')
    for k, x in enumerate((300, 810, 1320)):
        if t < tw - 0.1:
            draw_house(w, t, x, 2560 + (k % 2) * 220, 1.2, HC[k], seed=k, legs=1.0, mood='worried')
        else:
            ph = (t - tw) * 2.2 + k * 2.1
            draw_house(w, t, x + 90 * math.sin(ph), 2560 + (k % 2) * 220, 1.2, HC[k], seed=k, legs=1.0, mood='cheer', ang=10 * math.sin(ph), hop=70 * abs(math.sin(ph)))
    if t > tw:
        note_stream(w, t, 810, 1500, 1.2, 4, 5)
        hearts(w, 810, 1500, p_(t, tw, 1.2), n=5, seed=4)
    c = camlerp(t, [(BOUNDS[15], 810, 2100, 1.1), (tw, 810, 2050, 1.0), (BOUNDS[16], 810, 2050, 1.0)])
    return cam(w, *c), {}


def S17(t):
    w = bg_town('day').copy()
    tb, ts, tl, th = wt(17, 'benches'), wt(17, 'swayed'), wt(17, 'lamp'), wt(17, 'held')
    for k, x in enumerate((420, 1200)):
        a = 10 * math.sin(t * 3 + k) if t > ts else 0
        put(w, bench(True), x, 2750, s=0.7, ang=a)
    hold = ease_out(p_(t, th - 0.1, 0.5))
    for k, x in enumerate((180, 810, 1440)):
        lean = (-16 if k == 0 else 16 if k == 2 else 0) * hold
        put(w, lamp_post(True), x, 2550, s=0.85, ang=lean + 4 * math.sin(t * 3 + k) * hold, shadow=False)
    if hold > 0.3:
        hearts(w, 810, 1700, p_(t, th, 1.2), n=4, seed=6)
    c = camlerp(t, [(BOUNDS[16], 800, 2400, 1.25), (tl, 810, 2100, 1.0), (BOUNDS[17], 810, 2100, 1.0)])
    return cam(w, *c), {}


def S18(t):
    w = square(bg_town('day').copy())
    tl, te, td, ta = wt(18, 'laughed'), wt(18, 'earmuffs'), wt(18, 'danced'), wt(18, 'away')
    off = t > td - 0.05
    draw_hush(w, t, 810, 2800, 0.72, 'laugh' if t > tl else 'happy', (150, 150) if t > tl else (10, 10), muff=not off, hop=dance(t, 0.4 * p_(t, tl, 0.4))[1])
    hx, hy = hush_head(810, 2800, 0.72)
    if off:
        muff_fly(w, t, td - 0.05, hx, hy, 1.0 / 0.7 * 0.72, tx=1500, ty=300, d=1.8, seed=1)
    c = camlerp(t, [(BOUNDS[17], 810, hy + 400, 1.3), (td, 900, 1600, 1.0), (BOUNDS[18], 900, 1700, 1.0)])
    return cam(w, *c), {}


def S19(t):
    w = square(bg_town('day').copy())
    tl, tc, tb, tv = wt(19, 'leads'), wt(19, 'choir'), wt(19, 'biggest'), wt(19, 'voice')
    draw_hush(w, t, 810, 2650, 0.6, 'sing' if t > tc else 'happy', (150, 40) if t > tc else (40, 40), muff=False)
    for k, (x, kind) in enumerate(((200, 'baker'), (470, 'mom'), (1150, 'dad'), (1420, 'mayorb'))):
        sfolk(w, t, x, 2830, 0.5, kind, 'laugh', dance_=0.3, seed=k)
    draw_rosa(w, t, 640, 2850, 0.5, 'giggle', (8, 150))
    draw_wobble(w, t, 980, 2850, 0.38, 'cheer', jig=1.5)
    note_stream(w, t, 810, 1500, 1.3, 9, 6, big=t > tb)
    c = camlerp(t, [(BOUNDS[18], 810, 2000, 1.0), (tb, 810, 1700, 1.2), (BOUNDS[19], 810, 1750, 1.2)])
    return cam(w, *c), {'confetti': tv} if t > tv else {}


def S20(t): return wside(t, ls(20), 'cheer', 'day')


def S21(t):
    w = bg_home().copy()
    tm, tb, ts, tf, tso = wt(21, 'morning'), wt(21, 'baby'), wt(21, 'sang'), wt(21, 'first'), wt(21, 'song')
    put(w, rrect(520, 260, 60, (250, 200, 220), bevel=40, spec=0.5), 810, 2780, s=1.0)   # play mat
    sing = t > ts - 0.05
    put(w, baby('happy'), 810, 2600 - (20 * abs(math.sin(t * 6)) if sing else 0), s=1.6)
    if sing:
        note_stream(w, t, 860, 1900, 0.8, 2, 4)
    draw_rosa(w, t, 340, 2850, 0.7, 'shock' if t > tso else 'happy')
    draw_wobble(w, t, 1280, 2850, 0.5, 'shock' if t > tso else 'happy', jig=1.2 if sing else 0.4)
    sh = 0.25 * p_(t, tso, 0.3)
    c = camlerp(t, [(BOUNDS[20], 810, 2150, 1.1), (tb, 810, 2250, 1.45), (tso, 810, 2150, 1.05), (BOUNDS[21], 810, 2150, 1.0)])
    return cam(w, *c, shake=sh, t=t), {}


def S22(t):
    w = bg_town('day', houses=False).copy()
    to, th, tw, ta = wt(22, 'our'), wt(22, 'house'), wt(22, 'walked'), wt(22, 'away')
    lg = ease_out_back(p_(t, tw - 0.15, 0.4))
    q = p_(t, tw + 0.2, 3.0)
    hx = lerp(810, 1500, ease_in(q))
    draw_house(w, t, hx, 2500, 1.25, HC[4], seed=3, legs=lg, run=0.6 if q > 0 else 0, mood='cheer', hop=0)
    if lg > 0.5:
        note_stream(w, t, hx, 1500, 0.9, 1, 4)
    draw_rosa(w, t, 360, 2850, 0.62, 'shock', (60, 60))
    draw_wobble(w, t, 620, 2860, 0.42, 'shock', jig=1.5)
    c = camlerp(t, [(BOUNDS[21], 810, 2050, 1.15), (tw, 810, 2000, 1.0), (BOUNDS[22], 900, 2000, 1.0)])
    fx = {'black': 1.0} if t >= BOUNDS[22] - 0.1 else {}
    return vig(cam(w, *c), 0.25), fx


def CARD(t): return scard(t, 'day')


def events():
    E_ = []
    def a(w_, n, g, dt=0.0): E_.append((w_ + dt, n, g))
    a(wt(1, 'sang'), 'boom', 0.4); a(wt(1, 'note'), 'whoosh', 0.35); a(wt(1, 'ground'), 'rumble', 0.5)
    a(wt(2, 'dance'), 'tickle', 0.3); a(wt(2, 'dance', 1), 'boom', 0.35); a(wt(2, 'hard'), 'rumble', 0.45)
    a(ls(3), 'trombone', 0.3, 0.2)
    for i in (12, 20):
        a(ls(i), 'pop', 0.5, -0.05); a(ls(i), 'tickle', 0.4, 0.1); a(ls(i), 'sparkle', 0.4)
    a(wt(4, 'houses'), 'pop', 0.4)
    for k in range(5):
        a(wt(4, 'stomped') + k * 0.4, 'boom', 0.35)
    a(wt(5, 'spun'), 'whoosh', 0.45); a(wt(5, 'tops'), 'whoosh', 0.35)
    for k in range(5):
        a(wt(6, 'hopped') + k * 0.55, 'pop', 0.35)
    a(wt(7, 'clapped'), 'pop', 0.55); a(wt(7, 'froze'), 'stinger', 0.4)
    a(wt(9, 'note'), 'boom', 0.35); a(wt(9, 'knocked'), 'rumble', 0.4); a(wt(9, 'over'), 'boom', 0.5)
    a(wt(10, 'laughed'), 'tickle', 0.3)
    a(wt(11, 'hug'), 'sparkle', 0.45)
    a(wt(13, 'friends'), 'sparkle', 0.4)
    a(wt(14, 'sang'), 'sparkle', 0.3); a(wt(14, 'baker'), 'sparkle', 0.3); a(wt(14, 'mayor'), 'sparkle', 0.3)
    a(wt(15, 'sang'), 'sparkle', 0.45)
    a(wt(16, 'waltzed'), 'cheer', 0.4)
    a(wt(17, 'held'), 'sparkle', 0.35)
    a(wt(18, 'laughed'), 'tickle', 0.35); a(wt(18, 'danced'), 'whoosh', 0.4); a(wt(18, 'away'), 'pop', 0.3)
    a(wt(19, 'voice'), 'cheer', 0.55)
    a(wt(21, 'sang'), 'sparkle', 0.35); a(wt(21, 'song'), 'rumble', 0.35)
    a(wt(22, 'walked'), 'pop', 0.45)
    for k in range(5):
        a(wt(22, 'walked') + 0.3 + k * 0.4, 'boom', 0.3)
    b = BOUNDS[N]
    a(b, 'pop', 0.5, 0.15); a(b, 'pop', 0.5, 0.4); a(b, 'sparkle', 0.5, 0.4)
    return E_, []


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
