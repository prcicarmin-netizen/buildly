"""Shared helpers for the yawn-sleep story."""
import math, random
from engine import *
from cast import *


def desat(img, q):
    arr = np.asarray(img.convert('RGB')).astype(np.float32)
    g = arr.mean(2, keepdims=True)
    return Image.fromarray((arr * (1 - q) + g * q).astype(np.uint8)).convert('RGBA')


def vig(img, amt):
    return vignette(img, amt) if amt > 0.01 else img


def tint(img, col, q):
    return Image.blend(img, Image.new('RGBA', img.size, col + (255,)), q) if q > 0 else img


def draw_mia(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, flip=False, shadow=True, dy=0):
    spr = mia(face, tuple(int(a) for a in arms), tilt)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put(w, spr, x, yb - dy, s=s, sx=b[0], sy=b[1], shadow=shadow)


def draw_fluff(w, t, x, yb, s, mood='happy', hop=0.0, ang=0.0, shadow=True, flip=False, breathe=False):
    spr = fluff(mood)
    if flip:
        spr = flipx(spr)
    b = bob(t, 2.4, 0.03) if not breathe else (1 + 0.04 * math.sin(t * 2.5), 1 - 0.04 * math.sin(t * 2.5))
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow)


def draw_clang(w, t, x, yb, s, face='grin', arms='down', stuffed=False, hammer=0, music=False, clock=True, ang=0.0, shadow=True):
    spr = clang(face, arms, clock, stuffed, hammer, music)
    put(w, spr, x, yb, s=s, ang=ang, shadow=shadow)


def ring_hammer(t, times, d=0.5):
    """hammer position -1/0/1 rattling just after each ring time."""
    for th in times:
        if 0 <= t - th < d:
            return 1 if int((t - th) * 24) % 2 else -1
    return 0


def zzz(w, x, y, t, t0, size=1.0, seed=0, n=3, col=(170, 200, 255)):
    """Stream of rising z letters from t0 on."""
    if t < t0:
        return
    for k in range(n):
        q = ((t - t0) * 0.45 + k / n) % 1.0
        if (t - t0) * 0.45 < k / n:
            continue
        a = math.sin(q * math.pi)
        put(w, zzz_spr(), x + 140 * q * size + 30 * math.sin(q * 8 + seed), y - 420 * q * size,
            s=size * (0.6 + 0.9 * q), alpha=a, shadow=False, anchor='c')


def yawn_wave(w, x, y, t, t0, maxr=1400):
    for k in range(3):
        shockwave(w, x, y, p_(t, t0 + k * 0.18, 1.1), maxr=maxr)


@lru_cache(maxsize=1)
def heart_spr():
    m = mask(120, 110, lambda d, s: (d.ellipse([0, 0, 64 * s, 64 * s], fill=255), d.ellipse([56 * s, 0, 120 * s, 64 * s], fill=255), d.polygon([(6 * s, 46 * s), (114 * s, 46 * s), (60 * s, 110 * s)], fill=255)))
    return shade(m, (255, 90, 130), bevel=20, spec=0.8)


def hearts(w, x, y, p, n=4, seed=0, size=1.0):
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        q = clamp01(p * 1.3 - k * 0.12)
        if 0 < q < 1:
            a = math.sin(q * math.pi)
            put(w, heart_spr(), x + rnd.uniform(-150, 150) * size, y - q * 400 * size, s=size * (0.6 + 0.4 * a), alpha=a, shadow=False, anchor='c')


@lru_cache(maxsize=1)
def note_spr():
    c = Image.new('RGBA', (160, 240), (0, 0, 0, 0))
    paste(c, ellipse(90, 70, (140, 90, 240), angle=-20, bevel=20, spec=0.8), 55, 195)
    paste(c, rrect(22, 180, 10, (140, 90, 240), bevel=6), 92, 105)
    paste(c, rrect(70, 26, 10, (140, 90, 240), angle=-20, bevel=6), 120, 30)
    return c


def notes(w, x, y, t, t0, seed=0, size=1.0, n=4):
    if t < t0:
        return
    rnd = random.Random(seed)
    for k in range(n):
        q = ((t - t0) * 0.5 + k / n) % 1.0
        put(w, note_spr(), x + rnd.uniform(-200, 200) * size + 50 * math.sin(q * 6), y - q * 450 * size, s=size * 0.8, alpha=math.sin(q * math.pi), shadow=False, anchor='c')


def qmark(w, x, y, s, p):
    if p <= 0:
        return
    f = ImageFont.truetype(FONT, 300)
    m = Image.new('L', (260, 380), 0)
    ImageDraw.Draw(m).text((20, -30), '?', font=f, fill=255)
    put(w, shade(m, (255, 214, 0), bevel=20, spec=0.8), x, y, s=s * ease_out_back(min(1, p)), shadow=False, anchor='c')


def big_word(w, text, x, y, p, size=200, col=(255, 230, 90), rot=0):
    if p <= 0 or p >= 1:
        return
    f = ImageFont.truetype(FONT, size)
    bb = f.getbbox(text)
    m = Image.new('L', (bb[2] + 40, bb[3] + 40), 0)
    ImageDraw.Draw(m).text((20, 10), text, font=f, fill=255)
    spr = shade(m, col, bevel=size // 10, spec=0.8)
    if rot:
        spr = spr.rotate(rot, resample=Image.BICUBIC, expand=True)
    a = 1 - clamp01((p - 0.7) / 0.3)
    put(w, spr, x, y, s=0.6 + 0.4 * ease_out_back(min(1, p * 4)), alpha=a, shadow=False, anchor='c')


@lru_cache(maxsize=2)
def stars_layer():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    rnd = random.Random(5)
    for _ in range(70):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 1500), rnd.uniform(4, 10)
        paste(img, ellipse(int(r * 2), int(r * 2), (255, 250, 210), spec=0.9, amb=0.9), x, y)
    return img


@lru_cache(maxsize=4)
def bg_night(moon=True):
    img = bg_town('dusk').copy()
    img = Image.blend(img, Image.new('RGBA', img.size, (25, 30, 80, 255)), 0.55)
    img.alpha_composite(stars_layer())
    # lit windows glow
    return img


@lru_cache(maxsize=2)
def bg_gray():
    return bg_town('gray')


@lru_cache(maxsize=2)
def bg_kitchen():
    img = sky_grad((255, 245, 225), (250, 230, 200))
    for x in range(0, W, 180):
        for y in range(300, 1700, 180):
            paste(img, rrect(170, 170, 14, (235, 245, 250) if (x // 180 + y // 180) % 2 else (215, 235, 245), bevel=8, spec=0.1), x + 90, y + 90)
    img.alpha_composite(sky_grad((200, 150, 110), (170, 120, 85), h=H - 2050), (0, 2050))
    return img


@lru_cache(maxsize=2)
def bg_park():
    img = bg_town('day').copy()
    put(img, tree(2), 1250, 2650, s=2.4)
    return img


@lru_cache(maxsize=2)
def bg_bedroom(dark=True):
    img = sky_grad((90, 80, 150), (60, 55, 110))
    paste(img, rrect(460, 560, 30, (240, 230, 250), bevel=16), 1200, 900)
    img.alpha_composite(sky_grad((20, 25, 70), (50, 45, 110), h=480, w=380), (1010, 660))
    img.alpha_composite(stars_layer().resize((380, 480)).crop((0, 0, 380, 480)), (1010, 660))
    paste(img, ellipse(110, 110, (255, 240, 170), bevel=20, spec=0.4, amb=0.9), 1300, 760)
    fl = sky_grad((120, 90, 110), (95, 70, 90), h=H - 1950)
    img.alpha_composite(fl, (0, 1950))
    paste(img, rrect(W + 40, 50, 10, (150, 130, 170), bevel=12), W // 2, 1950)
    if dark:
        img = Image.blend(img, Image.new('RGBA', img.size, (10, 10, 40, 255)), 0.25)
    return img


@lru_cache(maxsize=8)
def blur_of(key):
    m = {'night': bg_night, 'gray': bg_gray, 'kitchen': bg_kitchen, 'park': bg_park, 'bedroom': bg_bedroom}
    if key in m:
        return m[key]().filter(ImageFilter.GaussianBlur(14))
    return blurred(key)


def side_closeup(t, t0, mood='cheer', bg='day', confetti=True, gray=0.0, sleep=False):
    w = blur_of(bg).copy()
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.7) * math.pi) * (200 if confetti else 20)
    s = 1.9 * (0.8 + 0.2 * ease_out_back(q))
    draw_fluff(w, t, 810, 2250 - hop, s, mood, shadow=False, breathe=sleep)
    if sleep:
        zzz(w, 1050, 1300, t, t0 - 0.3, 1.2, seed=2)
    z = 1.3 + 0.2 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1750, z)
    if gray:
        img = desat(img, gray)
    fx = {'confetti': t0} if confetti else {}
    return img, fx


def card_scene(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_fluff(w, t, 520, 2400 - 100 * abs(math.sin(t * 3)), 1.0, 'cheer', shadow=False)
    put(w, mia('happy', (150, 150)), 1150, 2950, s=1.0, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def folk(w, t, x, yb, s, kind, t_sleep=None, seed=0, face='happy', lean=1, zz=True):
    """Townsperson; falls asleep (eyes shut, slow lean, z's) from t_sleep on."""
    asleep = t_sleep is not None and t >= t_sleep
    q = ease_out(p_(t, t_sleep, 0.6)) if asleep else 0
    if isinstance(kind, int):
        spr = skid(kind, asleep)
        hh = 600
    else:
        spr = adult(kind, asleep, face)
        hh = 1250
    put(w, spr, x, yb, s=s, ang=lean * 10 * q, sx=1 + 0.015 * math.sin(t * 3 + seed), sy=1 - 0.015 * math.sin(t * 3 + seed))
    if asleep and zz:
        zzz(w, x + 60 * s, yb - hh * s, t, t_sleep + 0.2, 0.7 * s / 0.6 if s < 0.6 else 0.8, seed=seed)


_engine_cam = cam


def cam(world, cx, cy, z, shake=0.0, t=0.0, lift=0.2):
    """Engine camera, but near the bottom of the world it may look a little lower
    (floor extended by edge-repeat), so faces sit above the caption line."""
    cw, ch = W / z, H / z
    if shake:
        cx += math.sin(t * 91) * shake * 40 + math.sin(t * 57) * shake * 25
        cy += math.cos(t * 73) * shake * 40
    cx = min(max(cx, cw / 2), W - cw / 2) if cw <= W else W / 2
    bot = H - ch / 2
    wgt = clamp01((cy - (bot - 0.3 * ch)) / (0.3 * ch))
    cy = min(max(cy, ch / 2), bot) if ch <= H else H / 2
    cy += lift * ch * wgt
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    if box[3] > H:
        pad = int(box[3] - H) + 2
        big = Image.new('RGBA', (W, H + pad))
        big.paste(world, (0, 0))
        row = np.asarray(world.crop((0, H - 2, W, H)).convert('RGB')).reshape(-1, 3)
        colr = tuple(int(v) for v in np.median(row, axis=0))
        fill = sky_grad(colr, tuple(int(v * 0.9) for v in colr), h=pad)
        big.paste(fill, (0, H))
        world = big
    return world.resize((OW, OH), Image.BILINEAR, box=box)


# ------------------------------------------------------------------ tummy-roar story additions
def draw_ollie(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, flip=False, shadow=True, dy=0, belly=0):
    spr = ollie(face, tuple(int(a) for a in arms), tilt, int(belly))
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put(w, spr, x, yb - dy, s=s, sx=b[0], sy=b[1], shadow=shadow)


def draw_crumb(w, t, x, yb, s, mood='happy', hop=0.0, ang=0.0, shadow=True, flip=False, alpha=1.0):
    spr = crumb(mood)
    if flip:
        spr = flipx(spr)
    b = bob(t, 2.4, 0.03)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow, alpha=alpha)


def draw_gobble(w, t, x, yb, s, face='grin', hat=True, cape=True, mustache='normal', fork=True, belly=1.0, ang=0.0, shadow=True, wob=0.0):
    spr = gobble(face, hat, cape, mustache, fork, round(belly, 2))
    sx = 1 + wob * math.sin(t * 30)
    put(w, spr, x, yb + 90 * s, s=s, sx=sx, sy=2 - sx, ang=ang, shadow=shadow)


def gb_head(x, yb, s):
    return x, yb + 90 * s - 1820 * s


def gb_belly(x, yb, s):
    return x, yb + 90 * s - 950 * s


def gb_mouth(x, yb, s):
    return x, yb + 90 * s - (1820 - 300) * s


def gb_lhand(x, yb, s):
    return x - 672 * s, yb + 90 * s - 864 * s


def roar(w, x, y, t, t0, maxr=1300, word=True, wsize=1.0, n=3):
    """Lion roar from a tummy: rings + a bouncing roar word."""
    if t < t0:
        return
    for k in range(n):
        shockwave(w, x, y, p_(t, t0 + k * 0.14, 0.9), maxr=maxr)
    if word:
        big_word(w, 'roar!', x + 260 * wsize, y - 1050 * wsize, p_(t, t0, 1.3), int(210 * wsize), (255, 170, 60), rot=-6)


def belly_pump(t, t0, d=0.9, amt=60):
    """Tummy bulge while roaring."""
    q = p_(t, t0, d)
    return amt * math.sin(q * math.pi) * (0.7 + 0.3 * math.sin(t * 40)) if 0 < q < 1 else 0


def roaring(t, t0, d=1.1):
    return t0 <= t < t0 + d


def flyers(w, sprs, x0, y0, t, t0, spread=900, up=900, seed=1, s=0.8, d=1.4, grav=1600):
    """Objects blasted outward from a point and falling."""
    if t < t0:
        return
    tt = t - t0
    if tt > d * 1.6:
        return
    rnd = random.Random(seed)
    for k, spr in enumerate(sprs):
        vx = rnd.uniform(-spread, spread)
        vy = -rnd.uniform(up * 0.5, up)
        x = x0 + vx * tt
        y = y0 + vy * tt + grav * tt * tt * 0.5
        put(w, spr, x, y, s=s, ang=rnd.uniform(-1, 1) * 400 * tt, shadow=False, anchor='c')


def into_mouth(w, spr, x0, y0, mx, my, t, t0, d=0.45, s=0.8):
    q = p_(t, t0, d)
    if q <= 0 or q >= 1:
        if q <= 0:
            put(w, spr, x0, y0, s=s, shadow=False, anchor='c')
        return
    e = ease_io(q)
    put(w, spr, lerp(x0, mx, e), lerp(y0, my, e) - 200 * math.sin(q * math.pi), s=s * (1 - 0.7 * e), ang=300 * q, shadow=False, anchor='c')


@lru_cache(maxsize=2)
def bg_library():
    img = sky_grad((250, 235, 210), (240, 220, 190))
    paste(img, shelf(True), 810, 1350)
    fl = sky_grad((170, 110, 75), (140, 90, 60), h=H - 2050)
    img.alpha_composite(fl, (0, 2050))
    paste(img, rrect(W + 40, 50, 10, (120, 80, 50), bevel=12), W // 2, 2050)
    return img


@lru_cache(maxsize=2)
def bg_library_empty():
    img = sky_grad((250, 235, 210), (240, 220, 190))
    paste(img, shelf(False), 810, 1350)
    fl = sky_grad((170, 110, 75), (140, 90, 60), h=H - 2050)
    img.alpha_composite(fl, (0, 2050))
    paste(img, rrect(W + 40, 50, 10, (120, 80, 50), bevel=12), W // 2, 2050)
    return img


@lru_cache(maxsize=2)
def bg_home():
    img = sky_grad((255, 225, 235), (250, 210, 225))
    for k in range(0, W, 140):
        paste(img, rrect(40, 1900, 10, (255, 235, 242), bevel=6), k + 70, 1000)
    # bunting
    for k in range(10):
        col = [(255, 110, 130), (255, 210, 70), (110, 200, 255), (140, 220, 130)][k % 4]
        paste(img, poly([(0, 0), (120, 0), (60, 140)], col, bevel=12)[0], 120 + k * 150, 420 + 40 * math.sin(k / 9 * math.pi))
    paste(img, rrect(460, 520, 30, (250, 250, 250), bevel=14), 1250, 1000)
    img.alpha_composite(sky_grad((120, 195, 255), (200, 235, 255), h=440, w=380), (1060, 780))
    fl = sky_grad((200, 150, 120), (175, 125, 95), h=H - 2000)
    img.alpha_composite(fl, (0, 2000))
    paste(img, rrect(W + 40, 50, 10, (230, 200, 190), bevel=12), W // 2, 2000)
    return img


@lru_cache(maxsize=2)
def table_spr(w=1500):
    c = Image.new('RGBA', (w, 560), (0, 0, 0, 0))
    for side in (-1, 1):
        paste(c, rrect(70, 460, 20, (130, 85, 55), bevel=14), w // 2 + side * (w // 2 - 120), 320)
    paste(c, rrect(w, 110, 30, (250, 250, 250), bevel=24, spec=0.3), w // 2, 80)
    paste(c, rrect(w - 40, 60, 20, (235, 235, 245), bevel=10), w // 2, 150)
    return c


@lru_cache(maxsize=2)
def bg_castle():
    img = bg_town('dusk').copy()
    paste(img, ellipse(1900, 1100, (110, 120, 100), bevel=140, spec=0.1), 1100, 1750)
    cx, base = 1150, 1320
    for side in (-1, 1):
        paste(img, rrect(220, 700, 20, (150, 130, 160), bevel=30, spec=0.3), cx + side * 330, base - 250)
        paste(img, poly([(0, 260), (130, 0), (260, 260)], (130, 60, 120), bevel=26)[0], cx + side * 330, base - 700)
    paste(img, rrect(560, 560, 20, (170, 150, 180), bevel=40, spec=0.3), cx, base - 180)
    for k in range(-2, 3):
        paste(img, rrect(80, 90, 10, (170, 150, 180), bevel=14), cx + k * 115, base - 500)
    paste(img, rrect(160, 220, 70, (90, 60, 60), bevel=20), cx, base - 20)
    paste(img, ellipse(200, 140, (250, 200, 70), bevel=30, spec=0.8), cx, base - 300)  # fork-and-plate crest
    # winding path with crumbs
    rnd = random.Random(3)
    for k in range(26):
        q = k / 25
        x = lerp(300, cx, q) + 160 * math.sin(q * 7)
        y = lerp(2700, base + 90, q ** 0.8)
        paste(img, ellipse(int(60 - 30 * q), int(40 - 20 * q), (235, 190, 120), bevel=8, spec=0.5), x, y)
    return img


@lru_cache(maxsize=2)
def bg_bigkitchen():
    img = sky_grad((255, 240, 215), (245, 225, 195))
    for x in range(0, W, 180):
        for y in range(300, 1900, 180):
            paste(img, rrect(170, 170, 14, (230, 240, 250) if (x // 180 + y // 180) % 2 else (205, 225, 240), bevel=8, spec=0.1), x + 90, y + 90)
    paste(img, rrect(W, 40, 10, (150, 100, 70), bevel=10), W // 2, 640)
    for k in range(6):
        paste(img, pot(k), 170 + k * 260, 520)
    fl = sky_grad((190, 140, 100), (165, 115, 80), h=H - 2050)
    img.alpha_composite(fl, (0, 2050))
    return img


@lru_cache(maxsize=2)
def bg_bigkitchen_bare():
    img = sky_grad((255, 240, 215), (245, 225, 195))
    for x in range(0, W, 180):
        for y in range(300, 1900, 180):
            paste(img, rrect(170, 170, 14, (230, 240, 250) if (x // 180 + y // 180) % 2 else (205, 225, 240), bevel=8, spec=0.1), x + 90, y + 90)
    paste(img, rrect(W, 40, 10, (150, 100, 70), bevel=10), W // 2, 640)
    fl = sky_grad((190, 140, 100), (165, 115, 80), h=H - 2050)
    img.alpha_composite(fl, (0, 2050))
    return img


_old_blur_of = blur_of


@lru_cache(maxsize=8)
def blur_of(key):
    m = {'library': bg_library, 'home': bg_home, 'castle': bg_castle, 'bigkitchen': bg_bigkitchen}
    if key in m:
        return m[key]().filter(ImageFilter.GaussianBlur(14))
    return _old_blur_of(key)


def side_closeup(t, t0, mood='cheer', bg='day', confetti=True, gray=0.0, snack=False):
    w = blur_of(bg).copy()
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.7) * math.pi) * (200 if confetti else 20)
    s = 1.9 * (0.8 + 0.2 * ease_out_back(q))
    draw_crumb(w, t, 810, 2250 - hop, s, mood, shadow=False)
    if snack:
        put(w, cookie(), 810, 1500 - hop, s=0.8, ang=10 * math.sin(t * 4), shadow=False, anchor='c')
    z = 1.3 + 0.2 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1750, z)
    if gray:
        img = desat(img, gray)
    fx = {'confetti': t0} if confetti else {}
    return img, fx


def card_scene(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_crumb(w, t, 520, 2450 - 100 * abs(math.sin(t * 3)), 1.0, 'cheer', shadow=False)
    put(w, ollie('happy', (150, 150)), 1150, 2950, s=1.0, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def town_folk_shock(w, t, t_hit, items, jump=160):
    for i, (x, kind, s, yb) in enumerate(items):
        j = jump * math.sin(p_(t, t_hit + i * 0.05, 0.5) * math.pi)
        face = 'shock' if t >= t_hit else 'happy'
        if isinstance(kind, int):
            put(w, skid(kind), x, yb - j, s=s)
        else:
            put(w, adult(kind, False, face), x, yb - j, s=s)
