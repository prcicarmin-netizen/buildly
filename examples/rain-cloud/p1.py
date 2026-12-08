"""Part one: the rain cloud."""
import sys, os
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('NEXT_EP', 'Part 2')
import engine as E
from rainlib import *


def S1(t):
    w = bg_town('day').copy()
    tc, th = wt(1, 'cloud'), wt(1, 'head')
    pc = p_(t, tc - 0.1, 0.4)
    face = 'happy' if t < th else 'sad'
    draw_noa(w, t, 810, 2700, 1.15, face, (8, 8), cloud=None)
    if pc > 0:
        draw_cloud_over(w, t, 810, 2700, 1.15, 'sad', 0.2, 0.7 * ease_out_back(pc), rain=1.0 if t >= th - 0.1 else 0)
    poof(w, 810, 2700 - CLOUD_UP * 1.15, p_(t, tc - 0.15, 0.5), size=0.5, seed=1)
    c = camlerp(t, [(0, 810, 1800, 2.2), (tc - 0.2, 810, 1780, 2.1), (th + 0.3, 810, 1700, 1.6), (BOUNDS[1], 810, 1700, 1.55)])
    return cam(w, *c), {}


def S2(t):
    w = bg_town('day').copy()
    tsad, tj = wt(2, 'sad'), wt(2, 'Just')
    ppl = [(kid(0), 330, 2450, 0.78), (mayor(False), 810, 2500, 1.0), (teacher(False), 1290, 2450, 0.8)]
    for k, (spr, x, yb, s) in enumerate(ppl):
        put(w, spr, x, yb, s=s, sx=bob(t + k)[0], sy=bob(t + k)[1])
    sp = ppl[1]
    q = p_(t, tsad - 0.1, 0.4)
    if q > 0:
        personal_cloud(w, t, 810, head_top(sp[0], 1.0, 2500), s=1.0 * ease_out_back(q), rain=1.0 if t > tsad + 0.2 else 0)
    c = camlerp(t, [(BOUNDS[1], 810, 1950, 1.15), (tj - 0.1, 810, 1950, 1.2), (tj + 0.3, 810, 1950, 1.9), (BOUNDS[2], 810, 1930, 2.0)])
    return cam(w, *c), {}


def S3(t):
    w = bg_town('day').copy()
    td = wt(3, 'Drizzle')
    wave = 140 + 25 * math.sin(t * 9) if t < wt(3, 'And') else 8
    draw_noa(w, t, 810, 2700, 1.15, 'happy', (8, wave), cloud='happy', ctint=0.0, cscale=0.8)
    sparkles(w, 810, 2700 - CLOUD_UP * 1.15, p_(t, td, 1.0), spread=260, seed=3)
    c = camlerp(t, [(BOUNDS[2], 810, 1950, 1.3), (td - 0.3, 810, 1850, 1.35), (td + 0.2, 810, 1350, 2.0), (BOUNDS[3], 810, 1350, 2.05)])
    return cam(w, *c), {}


def S4(t): return side_closeup(t, ls(4), 'cheer', rain=0.6)


def S5(t):
    w = bg_town('day').copy()
    tpond = wt(5, 'pond')
    draw_noa(w, t, 810, 2700, 1.15, 'nervous', (8, 8), cloud=None)
    hs = hat_pond(t >= tpond)
    q = transform_scale(t, tpond)
    put(w, hs, 810, 2700 - (HEAD + 150) * 1.15, s=1.05 * q, shadow=False)
    poof(w, 810, 2700 - (HEAD + 260) * 1.15, p_(t, tpond - 0.05, 0.6), size=0.6, col=(200, 230, 255), seed=5)
    sparkles(w, 810, 2700 - (HEAD + 300) * 1.15, p_(t, tpond + 0.15, 1.0), spread=200, seed=5)
    c = camlerp(t, [(BOUNDS[4], 810, 1950, 1.35), (tpond - 0.1, 810, 1800, 1.5), (tpond + 0.2, 810, 1500, 2.2), (BOUNDS[5], 810, 1480, 2.25)])
    return cam(w, *c), {}


def transform_scale(t, tt):
    return 1 if t < tt else 0.85 + 0.15 * ease_out_back(p_(t, tt, 0.35))


def S6(t):
    w = bg_class().copy()
    tm = wt(6, 'mushroom')
    dm = desk_mushroom()
    if t < tm:
        # desk without mushroom: cover by drawing desk only
        put(w, dm.crop((0, 230, dm.size[0], dm.size[1])), 1050, 2650, s=1.4)
    else:
        put(w, dm, 1050, 2650, s=1.4 * transform_scale(t, tm))
    draw_noa(w, t, 430, 2750, 1.0, 'nervous' if t > tm else 'happy', (8, 8), cloud='happy', cscale=0.8, rain=0.0)
    draw_cloud_over(w, t, 1050, 2650 - 380, 1.0, 'happy', 0.0, 0.7, rain=1.0)
    sparkles(w, 1110, 2300, p_(t, tm + 0.1, 1.0), spread=220, seed=6)
    poof(w, 1110, 2350, p_(t, tm - 0.05, 0.5), size=0.6, seed=6)
    c = camlerp(t, [(BOUNDS[5], 760, 2050, 1.25), (BOUNDS[6], 880, 2050, 1.35)])
    return cam(w, *c), {}


def S7(t):
    def extra(w):
        put(w, desk_mushroom(), 810, 2900, s=2.0, shadow=False)
    return side_closeup(t, ls(7), 'cheer', bg='day', rain=0.5, extra=extra)


def S8(t):
    w = bg_class().copy()
    ts = wt(8, 'soup')
    paste(w, rrect(1000, 70, 20, (200, 150, 95), bevel=20), 1000, 2420)
    for x in (600, 1400):
        paste(w, rrect(40, 400, 18, (150, 110, 70), bevel=12), x, 2650)
    put(w, cake(t >= ts), 1000, 2400, s=1.2 * transform_scale(t, ts), shadow=False)
    draw_cloud_over(w, t, 1000, 2400 + 950, 1.0, 'nervous' if t < ts else 'sad', 0.1, 0.8, rain=1.3)
    draw_noa(w, t, 330, 2850, 0.95, 'happy' if t < ts else 'nervous', (8, 8), cloud=None)
    poof(w, 1000, 2250, p_(t, ts - 0.05, 0.6), size=0.9, col=(200, 230, 255), seed=8)
    c = camlerp(t, [(BOUNDS[7], 900, 2100, 1.3), (ts, 960, 2150, 1.45), (BOUNDS[8], 980, 2200, 1.6)])
    return cam(w, *c), {}


def S9(t):
    w = bg_town('day').copy()
    tl, tb = wt(9, 'laughed'), wt(9, 'bigger')
    for k, (x, i) in enumerate([(260, 0), (520, 2), (1100, 3), (1360, 1)]):
        hop = abs(math.sin((t - tl) * 7 + k)) * 40 if t > tl else 0
        put(w, kid(i), x, 2500 - hop, s=0.75, ang=5 * math.sin(t * 8 + k) if t > tl else 0)
    g = ease_io(p_(t, tb - 0.2, 0.8))
    face = 'happy' if t < tb else 'sad'
    draw_noa(w, t, 810, 2700, 1.0, face, (8, 8), cloud='happy' if t < tb else 'sad', ctint=0.6 * g, cscale=0.8 + 0.9 * g, rain=0.6 + 1.6 * g)
    c = camlerp(t, [(BOUNDS[8], 810, 2000, 1.2), (tb, 810, 1850, 1.3), (BOUNDS[9], 810, 1750, 1.55)])
    return cam(w, *c), {}


def S10(t):
    q = ease_io(p_(t, wt(10, 'whole'), 1.2))
    w = (Image.blend(bg_town('day'), bg_town('gray'), q) if q < 1 else bg_town('gray')).copy()
    draw_noa(w, t, 810, 2560, 0.6, 'shock' if q > 0.4 else 'sad', (8, 8), cloud='scared', ctint=0.5, cscale=1.2)
    c = camlerp(t, [(BOUNDS[9], 810, 1900, 1.15), (BOUNDS[10], 810, 1300, 1.25)])
    return vignette_wrap(cam(w, *c), q * 0.8), {}


def vignette_wrap(img, amt):
    return vignette(img, amt) if amt > 0.01 else img


def draw_mildew(w, t, x, yb, s, face='cold', arm_up=False, float_=True, alpha=1.0):
    fy = 30 * math.sin(t * 1.8) if float_ else 0
    if float_:
        put(w, gray_cloud_platform(), x, yb + fy + 60 * s, s=1.0 * s, shadow=False)
    put(w, mildew(face, arm_up), x, yb + fy, s=s, shadow=not float_, alpha=alpha)


def S11(t):
    w = bg_town('gray').copy()
    t0, tv = BOUNDS[10], wt(11, 'vacuum')
    q = ease_out(p_(t, t0, max(0.8, tv - t0)))
    x = lerp(2300, 950, q)
    draw_mildew(w, t, x, 2850, 1.35, 'cold', t > tv)
    sparkles(w, x + 160 * 1.35, 2850 - 760 * 1.35, p_(t, tv, 1.0), spread=160, seed=11)
    c = camlerp(t, [(t0, 810, 2100, 1.1), (BOUNDS[11], 860, 2000, 1.2)])
    return vignette_wrap(cam(w, *c), 0.9), {}


PPL = [(kid(0), 250, 2600, 0.7), (teacher(False), 520, 2560, 0.75), (mayor(False), 1120, 2600, 0.9), (kid(3), 1390, 2620, 0.7)]


def S12(t):
    w = bg_town('gray').copy()
    tsu, tj = wt(12, 'sucked'), wt(12, 'jars')
    mx, my = 810, 2400
    draw_mildew(w, t, mx, my, 0.75, 'cold', True)
    nozzle = (mx + 160 * 0.75, my - 1100 * 0.75)
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s)
        top = head_top(spr, s, yb)
        q = ease_io(p_(t, tsu + k * 0.15, 0.7))
        if q < 1:
            cx, cyy = lerp(x, nozzle[0], q), lerp(top - 90, nozzle[1], q)
            put(w, drizzle('scared', 0.3), cx, cyy, s=0.3 * (1 - 0.7 * q), shadow=False, anchor='c', ang=360 * q)
            if q == 0:
                rain_from(w, x, top - 60, top, 120, t, 1.0, k)
    if t >= tsu:
        d = ImageDraw.Draw(w)
        for k in range(8):
            ph = (t * 2 + k / 8) % 1
            r = 300 * (1 - ph)
            d.ellipse([nozzle[0] - r, nozzle[1] - r * 0.6, nozzle[0] + r, nozzle[1] + r * 0.6], outline=(230, 240, 255, int(160 * ph)), width=6)
    for k in range(5):
        q = p_(t, tj - 0.05 + k * 0.08, 0.3)
        if q > 0:
            put(w, jar('cloud'), 560 + k * 125, 2750, s=0.55 * ease_out_back(q))
    c = camlerp(t, [(BOUNDS[11], 810, 2000, 1.12), (BOUNDS[12], 810, 2100, 1.2)])
    return vignette_wrap(cam(w, *c), 0.7), {}


def S13(t):
    w = bg_town('gray').copy()
    draw_mildew(w, t, 810, 3150, 1.6, 'cold', False)
    c = camlerp(t, [(BOUNDS[12], 810, 1500, 1.5), (BOUNDS[13], 810, 1450, 1.7)])
    return vignette_wrap(cam(w, *c), 1.0), {}


def S14(t):
    w = bg_town('gray').copy()
    te = wt(14, 'empty')
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s * 1.1)
    draw_noa(w, t, 810, 2700, 0.85, 'sad', (8, 8), cloud='sad', ctint=0.3, cscale=0.8)
    img = cam(w, *camlerp(t, [(BOUNDS[13], 600, 2100, 1.4), (BOUNDS[14], 1000, 2100, 1.4)]))
    if t > te:
        arr = np.asarray(img.convert('RGB')).astype(np.float32)
        g = arr.mean(2, keepdims=True)
        q = p_(t, te, 0.6) * 0.75
        img = Image.fromarray((arr * (1 - q) + g * q).astype(np.uint8)).convert('RGBA')
    return vignette_wrap(img, 0.9), {}


def S15(t): return side_closeup(t, ls(15), 'sad', bg='gray', rain=0.4, confetti=False, tint=0.3)


def S16(t):
    w = bg_town('gray').copy()
    tp, td = wt(16, 'pointed'), wt(16, 'Drizzle')
    draw_mildew(w, t, 1250, 2500, 0.8, 'cold', t >= tp)
    pull = ease_io(p_(t, td, 0.6)) * 0.25
    draw_noa(w, t, 480, 2750, 1.0, 'shock' if t > td else 'sad', (8, 8 + 90 * pull), cloud=None)
    cx, cy = lerp(480, 1250, pull), 2750 - CLOUD_UP + 120 * pull
    put(w, drizzle('scared', 0.2), cx, cy, s=0.62, sx=1 + pull, sy=1 - pull * 0.5, shadow=False, anchor='c')
    if t >= tp:
        d = ImageDraw.Draw(w)
        for k in range(6):
            ph = (t * 1.6 + k / 6) % 1
            x = lerp(cx, 1250 + 160 * 0.8, ph)
            d.line([(x, cy - 60), (x + 80, cy - 60)], fill=(230, 240, 255, 200), width=8)
            d.line([(x, cy + 60), (x + 80, cy + 60)], fill=(230, 240, 255, 200), width=8)
    c = camlerp(t, [(BOUNDS[15], 860, 2000, 1.2), (BOUNDS[16], 800, 1900, 1.35)])
    return vignette_wrap(cam(w, *c, shake=0.15 if t > td else 0, t=t), 0.8), {'wind': 0.6 if t > tp else 0}


def S17(t):
    w = bg_town('gray').copy()
    th = wt(17, 'hide')
    draw_noa(w, t, 810, 2750, 1.2, 'determined' if t > wt(17, 'first') else 'sad', (8, 8), hug=True, cloud=None)
    put(w, drizzle('sad' if t < th else 'happy', 0.1), 810, 2750 - 540 * 1.2, s=0.62, shadow=False, anchor='c')
    c = camlerp(t, [(BOUNDS[16], 810, 1950, 1.4), (BOUNDS[17], 810, 1850, 2.0)])
    return vignette_wrap(cam(w, *c), 0.8 - 0.5 * p_(t, th, 0.8)), {'warm': p_(t, th, 0.8)}


def S18(t):
    w = bg_town('gray').copy()
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s)
    draw_noa(w, t, 810, 2750, 1.0, 'proud' if t > wt(18, 'okay') else 'happy', (8, 30), cloud='happy', cscale=0.7, rain=0.5)
    sparkles(w, 810, 1600, p_(t, wt(18, 'okay'), 1.6), spread=500, seed=18, n=8)
    c = camlerp(t, [(BOUNDS[17], 810, 2000, 1.15), (BOUNDS[18], 810, 1950, 1.3)])
    return cam(w, *c), {'warm': 0.8}


def S19(t):
    w = bg_town('gray').copy()
    ones = [wt(19, 'One'), wt(19, 'one'), wt(19, 'shake')]
    draw_mildew(w, t, 1300, 2350, 0.6, 'cold', False)
    for k in range(5):
        start = ones[min(k, 2)] + (k - 2) * 0.12 if k >= 2 else ones[k]
        sh = 14 * math.sin(t * 50 + k) if t >= start else 0
        put(w, jar('cloud'), 380 + k * 200 + sh, 2700, s=0.75, ang=sh * 0.5)
    c = camlerp(t, [(BOUNDS[18], 780, 2300, 1.6), (BOUNDS[19], 780, 2300, 1.75)])
    return vignette_wrap(cam(w, *c), 0.6), {}


def S20(t):
    w = bg_town('gray').copy()
    tf, tc = wt(20, 'flew'), wt(20, 'cried')
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s)
        top = head_top(spr, s, yb)
        q = ease_io(p_(t, tf + k * 0.12, 0.7))
        if q > 0:
            sx, sy = 810, 2750
            cx, cyy = lerp(sx, x, q), lerp(sy, top - 90, q) - math.sin(q * math.pi) * 400
            if q < 1:
                put(w, drizzle('happy', 0.2), cx, cyy, s=0.3, shadow=False, anchor='c')
            else:
                personal_cloud(w, t, x, top, s=0.55, mood='sad', tint=0.2, rain=1.0 if t > tc else 0.3, seed=k)
    draw_noa(w, t, 810, 2850, 0.85, 'sad' if t > tc else 'happy', (8, 8), cloud='sad' if t > tc else 'happy', cscale=0.7, rain=1.0)
    for k in range(5):
        if t < tf:
            put(w, jar('cloud'), 560 + k * 125, 2900, s=0.45)
    poof(w, 810, 2850, p_(t, tf - 0.1, 0.6), size=1.2, seed=20)
    c = camlerp(t, [(BOUNDS[19], 810, 2150, 1.2), (BOUNDS[20], 810, 2100, 1.25)])
    return vignette_wrap(cam(w, *c), 0.4), {'rain': 0.5 if t > tc else 0}


def S21(t):
    ts, tr = wt(21, 'sun'), wt(21, 'rainbow')
    q = ease_io(p_(t, ts - 0.2, 0.8))
    w = (Image.blend(bg_town('gray'), bg_town('day'), q) if q < 1 else bg_town('day')).copy()
    for k, (spr, x, yb, s) in enumerate(PPL):
        put(w, spr, x, yb, s=s)
        mini_rainbow(w, x, head_top(spr, s, yb) - 70, 0.32, p_(t, tr + k * 0.1, 0.5))
    draw_noa(w, t, 810, 2850, 0.85, 'happy', (8, 8), cloud=None)
    mini_rainbow(w, 810, 2850 - 1160 * 0.85, 0.4, p_(t, tr - 0.1, 0.5))
    sparkles(w, 810, 1700, p_(t, tr, 1.4), spread=600, seed=21, n=10, size=1.2)
    c = camlerp(t, [(BOUNDS[20], 810, 2150, 1.2), (BOUNDS[21], 810, 2050, 1.28)])
    return cam(w, *c), {'warm': q}


def S22(t):
    def extra(w):
        put(w, rainbow(900), 810, 1150, s=1.4, shadow=False, anchor='c')
    return side_closeup(t, ls(22), 'cheer', bg='day', extra=extra)


def S23(t):
    w = bg_town('dusk').copy()
    tw, tm = wt(23, 'whispered'), wt(23, 'missing')
    q = p_(t, BOUNDS[22], BOUNDS[23] - BOUNDS[22])
    draw_mildew(w, t, lerp(1100, 1700, ease_io(q)), 2350, 0.65, 'cold', False, alpha=1 - 0.5 * q)
    for k in range(6):
        if k == 3:
            # empty slot: a dashed outline where a jar should be
            d = ImageDraw.Draw(w)
            x = 380 + k * 170
            for a in range(0, 360, 30):
                r1, r2 = math.radians(a), math.radians(a + 15)
                d.arc([x - 70, 2500, x + 70, 2760], a, a + 15, fill=(255, 255, 255, 200), width=8)
            if t > tm:
                paste(w, transform(qmark_cached(), 0.35 * ease_out_back(p_(t, tm, 0.4))), x, 2400)
        else:
            put(w, jar(None), 380 + k * 170, 2760, s=0.55)
    c = camlerp(t, [(BOUNDS[22], 900, 2100, 1.2), (tm - 0.1, 900, 2200, 1.3), (tm + 0.4, 890, 2550, 2.2), (BOUNDS[23], 890, 2550, 2.3)])
    fx = {}
    if t >= le(23) + 0.6:
        fx['black'] = 1.0
    return vignette_wrap(cam(w, *c), 0.8), fx


@lru_cache(maxsize=1)
def qmark_cached():
    f = ImageFont.truetype(FONT, 420)
    m = Image.new('L', (360, 520), 0)
    ImageDraw.Draw(m).text((30, -40), '?', font=f, fill=255)
    return shade(m, (255, 214, 0), bevel=24, spec=0.8)


def CARD(t):
    w = blurred('day').copy()
    t0 = BOUNDS[N]
    draw_noa(w, t, 600, 2700, 0.85, 'happy', (8, 140 + 25 * math.sin(t * 9)), cloud='cheer', cscale=0.8)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def events():
    """Sound-effect cues: list of (time, sfx_name, gain) and music mute ranges."""
    E_ = []
    a = E_.append
    a((wt(1, 'cloud') - 0.1, 'pop', 0.6)); a((wt(1, 'head'), 'tickle', 0.3))
    a((wt(2, 'sad'), 'pop', 0.45))
    a((wt(3, 'Drizzle'), 'sparkle', 0.5))
    for i in (4, 7, 22):
        a((ls(i) - 0.05, 'pop', 0.55)); a((ls(i), 'sparkle', 0.45))
    a((wt(5, 'pond') - 0.03, 'poof', 0.7))
    a((wt(6, 'mushroom') - 0.03, 'poof', 0.6))
    a((wt(8, 'soup') - 0.03, 'poof', 0.7))
    a((wt(9, 'laughed'), 'cheer', 0.35)); a((wt(9, 'bigger'), 'rumble', 0.5))
    a((wt(10, 'whole'), 'rumble', 0.6))
    a((BOUNDS[10], 'whoosh', 0.4)); a((wt(11, 'vacuum'), 'stinger', 0.55))
    a((wt(12, 'sucked'), 'wind', 0.6))
    for k in range(5):
        a((wt(12, 'jars') - 0.05 + k * 0.08, 'pop', 0.45))
    a((wt(16, 'pointed'), 'wind', 0.6)); a((wt(16, 'Drizzle'), 'stinger', 0.4))
    a((wt(17, 'hide'), 'sparkle', 0.5))
    a((wt(18, 'okay'), 'sparkle', 0.55))
    for wd, n in (('One', 0), ('one', 0), ('shake', 0)):
        a((wt(19, wd, n), 'tick', 0.5))
    a((wt(20, 'flew') - 0.1, 'poof', 0.7)); a((wt(20, 'flew'), 'whoosh', 0.5))
    a((wt(21, 'sun'), 'sparkle', 0.6)); a((wt(21, 'rainbow'), 'cheer', 0.4))
    a((wt(23, 'missing'), 'stinger', 0.6))
    mutes = [(ls(10) - 0.1, le(10) + 0.4), (ls(17) - 0.2, le(18) + 0.3), (wt(23, 'whispered'), BOUNDS[N])]
    a((BOUNDS[N] + 0.15, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'pop', 0.5)); a((BOUNDS[N] + 0.4, 'sparkle', 0.5))
    return E_, mutes


E.SCENES[:] = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, CARD]

if __name__ == '__main__':
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
