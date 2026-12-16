"""Shared helpers for the forgotten-things story."""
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
        row = np.asarray(world.crop((0, H - 3, W, H - 2)).convert('RGB')).reshape(W, 3).astype(np.float32)
        k_ = np.ones(25) / 25
        row = np.stack([np.convolve(np.pad(row[:, c], 12, 'edge'), k_, 'valid') for c in range(3)], 1)
        j = np.arange(pad, dtype=np.float32)[:, None]
        sc = 1 + j * 0.444 / 590  # keep the road widening towards the viewer
        ix = np.clip(810 + (np.arange(W, dtype=np.float32)[None] - 810) / sc, 0, W - 1).astype(np.int32)
        fl = row[ix] * np.linspace(1.0, 0.9, pad, dtype=np.float32)[:, None, None]
        if world.info.get('mirror'):  # inside the hair: more hair floor
            strip = floor_strip().crop((0, 0, W, pad)) if pad <= 1000 else floor_strip().resize((W, pad))
            big.paste(strip, (0, H))
        else:
            big.paste(Image.fromarray(fl.astype(np.uint8)), (0, H))
        world = big
    return world.resize((OW, OH), Image.BILINEAR, box=box)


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


@lru_cache(maxsize=2)
def bg_home(window=True):
    img = sky_grad((255, 225, 235), (250, 210, 225))
    for k in range(0, W, 140):
        paste(img, rrect(40, 1900, 10, (255, 235, 242), bevel=6), k + 70, 1000)
    # bunting
    for k in range(10):
        col = [(255, 110, 130), (255, 210, 70), (110, 200, 255), (140, 220, 130)][k % 4]
        paste(img, poly([(0, 0), (120, 0), (60, 140)], col, bevel=12)[0], 120 + k * 150, 420 + 40 * math.sin(k / 9 * math.pi))
    if window:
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



# ------------------------------------------------------------------ forgotten-things story
import engine as _E
_bg_town0 = bg_town


@lru_cache(maxsize=6)
def bg_town(mood='day', houses=True):
    """Engine town, with the road running cleanly off the bottom edge (no shaded end)."""
    if houses:
        src = _bg_town0(mood)
    else:
        h0 = _E.house
        _E.house = lambda *a, **k: Image.new('RGBA', (40, 40), (0, 0, 0, 0))
        src = _bg_town0.__wrapped__(mood)
        _E.house = h0
    a = np.array(src)
    y0 = H - 110
    row = a[y0].astype(np.float32)
    j = np.arange(H - y0, dtype=np.float32)[:, None]
    ix = np.clip(810 + (np.arange(W, dtype=np.float32)[None] - 810) / (1 + j * 0.444 / 541), 0, W - 1).astype(np.int32)
    a[y0:] = row[ix].astype(np.uint8)
    return Image.fromarray(a)


_E.bg_town = bg_town


def put(w, spr, x, yb, s=1.0, sx=1.0, sy=1.0, ang=0.0, shadow=True, alpha=1.0, anchor='b'):
    nw, nh = max(1, int(spr.size[0] * s * sx)), max(1, int(spr.size[1] * s * sy))
    img = spr.resize((nw, nh), Image.BILINEAR)
    if ang:
        img = img.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        img = with_alpha(img, max(0, alpha))
    if shadow:
        safe_paste(w, soft_shadow_c(int(nw * 0.62), int(max(20, 70 * s))), x, yb)
    safe_paste(w, img, x, yb - img.size[1] / 2 if anchor == 'b' else yb)


put_safe = put


def ground_shadow(w, x, yb, wd, h=40):
    safe_paste(w, soft_shadow_c(int(wd), int(max(14, h))), x, yb)


def draw_nico(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, dy=0, notes=False, worn=False, shadow=True, flip=False, run=0.0, ang=0.0):
    """feet at yb. run 0..1 = bouncing run."""
    if run:
        dy += run * 60 * s * abs(math.sin(t * 13)); ang += run * 4 * math.sin(t * 13)
    spr = nico(face, tuple(int(a) for a in arms), tilt, notes, worn)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    if shadow:
        ground_shadow(w, x, yb, 420 * s, 70 * s)
    put(w, spr, x, yb - dy + 20 * s, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def draw_mitt(w, t, x, yb, s, mood='happy', run=0.0, hop=0.0, ang=0.0, face=1, sit=False, shadow=True, other=False, legs=1.0, wave=0):
    """Mitt standing with shoes at yb; about 690*s tall."""
    if shadow:
        ground_shadow(w, x, yb, 360 * s, 60 * s)
    y = yb - hop - (run * 24 * s * abs(math.sin(t * 2.6 * 2 * math.pi)))
    if sit:
        hip = y - 34 * s
        for sd in (-1, 1):
            L = leg(RED_D, (255, 200, 60), 130, 30, 84).rotate(sd * 78, expand=True, resample=Image.BICUBIC)
            L = L.resize((max(1, int(L.size[0] * s)), max(1, int(L.size[1] * s))), Image.BILINEAR)
            safe_paste(w, L, x + sd * 130 * s, hip - 6 * s)
    else:
        hip = y - 176 * s * legs
        draw_legs(w, x, hip, s, t, run, gap=58, col=RED_D, shoe=(255, 200, 60), ln=max(10, int(130 * legs)), th=30, sh=84, face=face)
    spr = mitt_body(mood, other=other, wave=wave)
    b = bob(t, 2.2, 0.025)
    a = ang + run * 5 * math.sin(t * 2.6 * 2 * math.pi)
    nw, nh = max(1, int(500 * s * b[0])), max(1, int(600 * s * b[1]))
    img = spr.resize((nw, nh), Image.BILINEAR)
    if a:
        img = img.rotate(a, resample=Image.BICUBIC, expand=True)
    safe_paste(w, img, x + (10 if not other else -10) * s, hip + 62 * s * b[1] - nh / 2)


def thing(w, t, spr, x, yb, s, run=1.0, ln=110, th=24, sh=66, gap=60, shoe=(255, 90, 90), col=INK, sink=14, face=1, hop=0.0, ang=0.0, legs=1.0, shadow=True, seed=0):
    """Any sprite on two legs; legs 0..1 grows them."""
    if shadow:
        ground_shadow(w, x, yb, spr.size[0] * 0.7 * s, 46 * s)
    lh = (ln + 22 + sh * 0.31) * s * legs
    y = yb - hop - run * 26 * s * abs(math.sin(t * 2.6 * 2 * math.pi + seed))
    if legs > 0.05:
        draw_legs(w, x, y - lh, s, t, run, gap=gap, col=col, shoe=shoe, ln=max(8, int(ln * legs)), th=th, sh=sh, face=face, seed=seed)
    put(w, spr, x, y - lh + sink * s, s=s, ang=ang + run * 5 * math.sin(t * 2.6 * 2 * math.pi + seed), shadow=False)


def draw_pants(w, t, x, yb, s, run=1.0, hop=0.0, face=1):
    ground_shadow(w, x, yb, 300 * s, 46 * s)
    y = yb - hop - run * 30 * s * abs(math.sin(t * 16.3))
    hip = y - 300 * s
    draw_legs(w, x, hip, s, t, run, gap=92, col=(66, 92, 160), shoe=(250, 250, 252), ln=250, th=150, sh=90, face=face)
    put(w, pants(), x, hip + 60 * s, s=s, shadow=False, ang=run * 4 * math.sin(t * 16.3))


def draw_house(w, t, x, yb, s, col=(255, 205, 220), seed=0, legs=0.0, run=0.0, mood='worried', plain=False, ang=0.0, hop=0.0):
    spr = house(col, False, seed) if plain else face_house(col, mood, seed)
    ground_shadow(w, x, yb, 400 * s, 60 * s)
    lh = 190 * s * legs
    y = yb - hop - run * 26 * s * abs(math.sin(t * 9 + seed))
    if legs > 0.04:
        draw_legs(w, x, y - lh, s, t, run, gap=96, col=(150, 96, 60), shoe=(240, 70, 80), ln=max(8, int(146 * legs)), th=46, sh=92, freq=1.45, seed=seed)
    put(w, spr, x, y - lh + 12 * s, s=s, ang=ang + run * 5 * math.sin(t * 9 + seed), shadow=False)


def blank_hand(x, yb, s, side, a):
    r = math.radians(a)
    return x + side * (B_SH[0] + math.sin(r) * (B_ARM + 15)) * s, yb - (B_H - B_SH[1]) * s + math.cos(r) * (B_ARM + 15) * s


def draw_blank(w, t, x, yb, s, face='smug', arms=(12, 12), pen=None, side=1, party=False, hop=0.0, shadow=True, ang=0.0):
    """pen = (pencil angle CCW, reach) -> returns the eraser centre."""
    if shadow:
        ground_shadow(w, x, yb, 420 * s, 70 * s)
    b = bob(t + 0.8, 1.2, 0.008)
    put(w, blank(face, tuple(int(a) for a in arms), party), x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False, ang=ang)
    if pen is not None:
        return draw_pencil(w, x, yb - hop, s, side, arms[0] if side < 0 else arms[1], *pen)


def draw_pencil(w, x, yb, s, side, a, pa, reach):
    hx, hy = blank_hand(x, yb, s, side, a)
    r = math.radians(pa)
    ux, uy = -math.sin(r), -math.cos(r)
    put(w, pencil(), hx + ux * (reach - PEN_C) * s, hy + uy * (reach - PEN_C) * s, s=s, ang=pa, shadow=False, anchor='c')
    put(w, ellipse(112, 112, B_SKIN, bevel=26, spec=0.5), hx, hy, s=s, shadow=False, anchor='c')
    return hx + ux * reach * s, hy + uy * reach * s


REST = (32, 0, 600)


def boop(t, t0, x, yb, s, side, target, pre=0.5, hold=0.28, back=0.45, rest=REST):
    """(arm angle, pencil angle, reach) so the eraser lands on target exactly at t0."""
    ah = 108
    hx, hy = blank_hand(x, yb, s, side, ah)
    dx, dy = target[0] - hx, target[1] - hy
    hit = (ah, math.degrees(math.atan2(-dx, -dy)), math.hypot(dx, dy) / s)
    wind = (150, -side * -24 if False else side * 22, 620)
    if t < t0 - pre:
        return rest
    def mix(a, b, q):
        return tuple(lerp(u, v, q) for u, v in zip(a, b))
    if t < t0 - 0.14:
        return mix(rest, wind, ease_io(p_(t, t0 - pre, pre - 0.14)))
    if t < t0:
        q = p_(t, t0 - 0.14, 0.14)
        return mix(wind, hit, q * q)
    if t < t0 + hold:
        return hit
    return mix(hit, rest, ease_io(p_(t, t0 + hold, back)))


def blank_boop(w, t, t0, x, yb, s, side, target, face='smug', other=12, **k):
    a, pa, rc = boop(t, t0, x, yb, s, side, target)
    arms = (a, other) if side < 0 else (other, a)
    return draw_blank(w, t, x, yb, s, face, arms, pen=(pa, rc), side=side, **k)


def boop_fx(w, t, t0, x, y, size=1.0, word=True):
    q = p_(t, t0, 0.9)
    if q <= 0 or q >= 1:
        return
    rnd = random.Random(int(t0 * 10))
    for k in range(18):  # eraser crumbs
        a = rnd.uniform(0, 6.28); v = rnd.uniform(250, 620) * size
        tt = t - t0
        px, py = x + math.cos(a) * v * tt * 1.3, y + math.sin(a) * v * tt - 200 * tt * size + 900 * tt * tt * size
        put(w, crumb_spr(k % 3), px, py, s=size * rnd.uniform(0.6, 1.2) * (1 - q * 0.4), ang=a * 60 + tt * 300, alpha=1 - q ** 3, shadow=False, anchor='c')
    if word:
        big_word(w, 'boop!', x, y - 330 * size, q, int(190 * size), (255, 150, 180), rot=7)


@lru_cache(maxsize=4)
def crumb_spr(k=0):
    return rrect((50, 36, 60)[k], 20, 9, (255, 140, 165), bevel=6, spec=0.3)


@lru_cache(maxsize=1)
def q_spr():
    f = ImageFont.truetype(FONT, 180)
    m = Image.new('L', (160, 230), 0)
    ImageDraw.Draw(m).text((14, -18), '?', font=f, fill=255)
    return shade(m, (255, 214, 0), bevel=13, spec=0.8)


def dizzy(w, t, t0, x, y, s=1.0, n=3):
    """Question marks circling over a head."""
    q = p_(t, t0, 0.3)
    if q <= 0:
        return
    for k in range(n):
        a = t * 3 + k / n * 6.283
        put(w, q_spr(), x + math.cos(a) * 190 * s, y + math.sin(a) * 46 * s, s=s * (0.62 + 0.16 * math.sin(a)) * ease_out_back(q), shadow=False, anchor='c')


def folk(w, t, x, yb, s, kind='mom', face='happy', hop=0.0, ang=0.0, boxers=False, shadow=True):
    spr = skid(kind, sad=(face == 'sad')) if isinstance(kind, int) else adult(kind, False, face, boxers)
    if shadow:
        ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def think(w, x, y, s, p, spr, ss=0.5, tail=1):
    """Thought bubble popping in, with a picture inside."""
    if p <= 0:
        return
    q = ease_out_back(min(1, p)) * s
    put(w, bubble(), x, y, s=q, shadow=False, anchor='c')
    put(w, spr, x, y - 95 * q, s=q * ss, shadow=False, anchor='c')
    for k, (dx, dy, r) in enumerate(((150, 300, 74), (215, 385, 46))):
        put(w, ellipse(r, r, (252, 252, 255), bevel=10, spec=0.1, amb=0.75), x + tail * dx * q, y + dy * q, s=q, shadow=False, anchor='c')


@lru_cache(maxsize=8)
def snow_house(i):
    c = house(HOUSE_COLS[i], False, i).copy()
    a = np.array(c); al = a[..., 3].copy()
    ys = np.where(al.max(1) > 60)[0][0]
    m = mask(420, 480, lambda d, s: (d.polygon([(210 * s, (ys - 6) * s), (60 * s, (ys + 108) * s), (360 * s, (ys + 108) * s)], fill=255), [d.ellipse([(x - r) * s, (ys + 96 - r) * s, (x + r) * s, (ys + 96 + r) * s], fill=255) for x, r in ((90, 26), (140, 34), (195, 26), (245, 36), (300, 28), (338, 22))]))
    sn = np.array(shade(m, (250, 252, 255), bevel=14, spec=0.2, amb=0.66)); sn[..., 3] = np.minimum(sn[..., 3], al)
    c.alpha_composite(Image.fromarray(sn))
    return c


@lru_cache(maxsize=4)
def snow_tree(i=0):
    c = tree(i).copy()
    m = mask(300, 460, lambda d, s: (d.ellipse([46 * s, 62 * s, 254 * s, 190 * s], fill=255), d.ellipse([30 * s, 130 * s, 130 * s, 190 * s], fill=255), d.ellipse([160 * s, 136 * s, 270 * s, 200 * s], fill=255), d.ellipse([90 * s, 140 * s, 200 * s, 214 * s], fill=255)))
    al = np.array(c)[..., 3]
    sn = np.array(shade(m, (250, 252, 255), bevel=18, spec=0.2, amb=0.66)); sn[..., 3] = np.minimum(sn[..., 3], al)
    c.alpha_composite(Image.fromarray(sn))
    return c


@lru_cache(maxsize=2)
def bg_snow(houses=True, mood='day'):
    """The town under fresh snow."""
    t0 = _E.tree
    _E.tree = lambda *a, **k: Image.new('RGBA', (40, 40), (0, 0, 0, 0))
    h0 = _E.house
    _E.house = _E.tree
    src = _bg_town0.__wrapped__(mood)
    _E.tree, _E.house = t0, h0
    a = np.asarray(src.convert('RGB')).astype(np.float32).copy()
    y0 = H - 110
    row = a[y0].copy(); j = np.arange(H - y0, dtype=np.float32)[:, None]
    ix = np.clip(810 + (np.arange(W, dtype=np.float32)[None] - 810) / (1 + j * 0.444 / 541), 0, W - 1).astype(np.int32)
    a[y0:] = row[ix]
    g = a.mean(2, keepdims=True)
    y = np.arange(H, dtype=np.float32)[:, None, None]
    green = (a[..., 1:2] > a[..., 0:1] * 1.12) & (a[..., 1:2] > a[..., 2:3] * 1.12) & (y > 1400)
    sn = np.clip(0.34 * g + 178, 0, 250) * np.array([0.965, 0.985, 1.02], np.float32)
    out = np.where(green, sn, a)
    out = np.where((y >= 1800) & ~green, np.array([206, 216, 236], np.float32) * (0.9 + 0.1 * g / 225), out)
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA')
    if houses:
        for i, x in enumerate([100, 420, 760, 1100, 1450]):
            put(img, snow_house(i), x, 1830, s=0.72)
    for i, x in enumerate([270, 600, 940, 1290]):
        put(img, snow_tree(i), x, 1860, s=0.8)
    rnd = random.Random(3)
    for k in range(9):  # drifts at the roadside
        x = (k + 0.5) / 9 * W + rnd.uniform(-50, 50)
        if 560 < x < 1060:
            continue
        paste(img, ellipse(int(rnd.uniform(260, 420)), int(rnd.uniform(70, 120)), (246, 249, 255), bevel=26, spec=0.1, amb=0.7), x, 1868 + rnd.uniform(0, 40))
    return img


@lru_cache(maxsize=1)
def bg_whitetown():
    """Edge of town where everything is white."""
    img = sky_grad((226, 232, 244), (246, 248, 253))
    for (x, y, w_, h_, sd) in [(300, 420, 520, 250, 1), (1250, 640, 440, 210, 2)]:
        paste(img, cloud(w_, h_, sd, (250, 251, 255)), x, y)
    paste(img, ellipse(1500, 700, (232, 236, 246), bevel=120, spec=0.1, amb=0.66), 300, 1820)
    paste(img, ellipse(1600, 760, (238, 241, 249), bevel=120, spec=0.1, amb=0.66), 1350, 1840)
    img.alpha_composite(sky_grad((240, 243, 250), (222, 227, 240), h=H - 1800), (0, 1800))
    path, off = poly([(730, 1800), (890, 1800), (1640, H + 500), (-20, H + 500)], (250, 251, 255), bevel=20, spec=0.05, amb=0.6)
    img.alpha_composite(path.crop((0, 0, path.size[0], H - 1800)), (int(off[0]), 1800))
    for x, s_ in ((170, 1.0), (1440, 1.1)):  # white trees
        tr_ = np.array(tree(1)); g = tr_[..., :3].astype(np.float32).mean(2, keepdims=True)
        tr_[..., :3] = np.clip(150 + g * 0.6, 0, 250).astype(np.uint8)
        put(img, Image.fromarray(tr_), x, 1900, s=s_)
    return img


@lru_cache(maxsize=1)
def bg_whiteroom():
    img = sky_grad((250, 251, 255), (232, 236, 246))
    for k in range(0, W, 180):
        paste(img, rrect(8, 1960, 4, (222, 227, 240), bevel=3, spec=0.0), k + 90, 1000)
    img.alpha_composite(sky_grad((226, 231, 243), (206, 212, 228), h=H - 2050), (0, 2050))
    paste(img, rrect(W + 40, 46, 10, (252, 253, 255), bevel=12), W // 2, 2050)
    return img


@lru_cache(maxsize=1)
def bg_hall():
    """Nico's room at night with the door."""
    return bg_bedroom(True)


_old_blur_of = blur_of


@lru_cache(maxsize=8)
def blur_of(key):
    m = {'home': bg_home, 'snow': bg_snow, 'white': bg_whitetown, 'room': bg_whiteroom}
    if key in m:
        return m[key]().filter(ImageFilter.GaussianBlur(14))
    return _old_blur_of(key)


def side_closeup(t, t0, mood='cheer', bg='day', confetti=True, gray=0.0, run=True):
    """Mitt fills the frame; on the cheer he sprints on the spot and waves."""
    w = blur_of(bg).copy()
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.6) * math.pi) * (190 if confetti else 16)
    s = 1.75 * (0.8 + 0.2 * ease_out_back(q))
    wv = 16 * math.sin(t * 16) if confetti else 0
    draw_mitt(w, t, 780, 2560, s, mood, run=1.0 if confetti and run else 0, hop=hop, ang=5 * math.sin(t * 7) if confetti else 0, shadow=False, wave=int(wv / 4) * 4)
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    z = 1.12 + 0.12 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1830, z, lift=0.0)
    if gray:
        img = desat(img, gray)
    return img, ({'confetti': t0} if confetti else {})


def card_scene(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_nico(w, t, 1060, 2760, 0.98, 'happy', (150, 12), shadow=False)
    draw_mitt(w, t, 440, 2720, 0.85, 'cheer', hop=110 * abs(math.sin(t * 4)), shadow=False, wave=int(3 * math.sin(t * 12)) * 5)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 430, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 610, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 560, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


@lru_cache(maxsize=1)
def smell_tex():
    return None


def smell(w, pts, t, L=None, width=120, seed=0, alpha=0.8):
    """Soft golden wisp of pancake smell."""
    path = smooth(pts, 14)
    if L is not None:
        if L < 12:
            return
        path = cut(path, L)
    seg = np.hypot(*np.diff(path, axis=0).T); cum = np.concatenate([[0], np.cumsum(seg)]); tot = cum[-1]
    n = max(10, int(tot / 14)); q = np.linspace(0, tot, n)
    path = np.stack([np.interp(q, cum, path[:, 0]), np.interp(q, cum, path[:, 1])], 1)
    tan = np.gradient(path, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True) + 1e-6
    nor = np.stack([-tan[:, 1], tan[:, 0]], 1)
    env = np.clip(np.minimum(q, tot - q) / min(360, tot / 2 + 1), 0, 1) ** 0.7
    F = 2
    m = np.zeros((H // F, W // F), np.uint8); core = np.zeros_like(m)
    for k, (amp, wd, br) in enumerate(((0.0, 0.50, 120), (0.42, 0.16, 190), (-0.42, 0.16, 190), (0.16, 0.10, 235))):
        off = (amp * width + 0.22 * width * np.sin(q / 170 - t * 3.0 + seed + k * 1.3)) * env
        pp = path + nor * off[:, None]
        lay = m if k == 0 else core
        for a in range(0, n - 2, 2):
            th = max(1, int(width * wd * (0.35 + 0.65 * env[a]) / F))
            cv2.line(lay, tuple(int(v / F) for v in pp[a]), tuple(int(v / F) for v in pp[min(n - 1, a + 3)]), int(br * env[a]), th, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), width * 0.14 / F); core = cv2.GaussianBlur(core, (0, 0), 2.2)
    al = np.maximum(m.astype(np.float32) * 0.8, core.astype(np.float32)) * alpha
    al = cv2.resize(al, (W, H))
    g = (core.astype(np.float32) / 255)
    g = cv2.resize(g, (W, H))[..., None]
    col = np.array([255, 196, 84], np.float32) * (1 - g) + np.array([255, 240, 176], np.float32) * g
    w.alpha_composite(Image.fromarray(np.dstack([col, al]).clip(0, 255).astype(np.uint8)))


@lru_cache(maxsize=4)
def spot_dog(state='spots', howl=False):
    """Town dog: 'spots', 'notes' (covered in sticky notes), 'white' (erased)."""
    c = dog(howl=howl).copy()
    a = np.array(c); al = a[..., 3].copy()
    if state == 'white':
        g = a[..., :3].astype(np.float32).mean(2, keepdims=True)
        dark = g < 62
        a[..., :3] = np.where(dark, a[..., :3], np.clip(140 + g * 0.62, 0, 252)).astype(np.uint8)
        return Image.fromarray(a)
    for (x, y, rw, rh) in ((170, 260, 90, 70), (290, 225, 70, 56), (345, 310, 100, 66), (225, 345, 60, 46), (430, 250, 64, 60)):
        paste(c, ellipse(rw, rh, (122, 74, 44), bevel=14, spec=0.3), x, y)
    a = np.array(c); a[..., 3] = al
    c = Image.fromarray(a)
    if state == 'notes':
        for k, (x, y) in enumerate(((160, 250), (240, 320), (300, 235), (370, 320), (425, 245))):
            paste(c, note_paper([(255, 236, 110), (170, 240, 170), (255, 190, 215), (170, 225, 255), (255, 236, 110)][k]).rotate((k * 37) % 30 - 15, expand=True, resample=Image.BICUBIC), x, y)
    return c


@lru_cache(maxsize=2)
def nest():
    W_, H_ = 900, 360
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    rnd = random.Random(7)
    paste(c, ellipse(840, 260, (126, 84, 50), bevel=60, spec=0.1), 450, 210)
    for k in range(60):
        a = rnd.uniform(0, 6.283)
        x, y = 450 + math.cos(a) * rnd.uniform(200, 390), 205 + math.sin(a) * rnd.uniform(30, 112)
        col = rnd.choice([(176, 124, 74), (150, 102, 60), (200, 150, 92)])
        paste(c, rrect(int(rnd.uniform(130, 230)), 20, 9, col, angle=rnd.uniform(-24, 24), bevel=6, spec=0.2), x, y)
    return c


@lru_cache(maxsize=4)
def little_blank(mood='happy', hat=True):
    """Mister Blank as a small boy."""
    W_, H_ = 560, 1120
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = 280
    for sd in (-1, 1):
        paste(c, rrect(74, 200, 30, (120, 140, 180), bevel=18), cx + sd * 52, 980)
        paste(c, rrect(110, 50, 24, (80, 70, 80), bevel=14, spec=0.6), cx + sd * 58, 1088)
        paste(c, arm_sprite(150, 70, (206, 216, 236), sd * 14, B_SKIN, 38)[0], cx + sd * 120, 700)
    paste(c, rrect(270, 300, 70, (226, 233, 246), bevel=46, spec=0.4), cx, 780)
    paste(c, bow((90, 150, 230)).resize((120, 80)), cx, 650)
    cy = 470
    paste(c, rrect(330, 310, 110, B_SKIN, bevel=54), cx, cy)
    for dx, dy, w_, a in ((-80, -140, 180, 14), (60, -146, 200, -12), (0, -166, 150, 0)):
        paste(c, rrect(w_, 84, 40, (240, 236, 220), angle=a, bevel=22, spec=0.4), cx + dx, cy + dy)
    for sd in (-1, 1):
        paste(c, ellipse(44, 56, (66, 92, 132), bevel=8, spec=1.0), cx + sd * 64, cy - 4)
        glint(c, cx + sd * 64 - 8, cy - 14, 8)
        paste(c, custom(108, 108, lambda d, s: d.ellipse([5 * s, 5 * s, 103 * s, 103 * s], outline=255, width=int(9 * s)), (130, 140, 162), bevel=4, spec=0.9), cx + sd * 64, cy - 4)
        if mood == 'sad':
            paste(c, ellipse(20, 32, (120, 180, 255), spec=1.0), cx + sd * 74, cy + 56)
            paste(c, rrect(62, 14, 7, (190, 184, 168), angle=-sd * 18, bevel=4), cx + sd * 64, cy - 72)
    mouth(c, cx, cy + 92, 80, mood)
    if hat:
        h, off = poly([(0, 220), (95, 0), (190, 220)], (255, 120, 120), bevel=26, spec=0.6)
        paste(c, h, cx, cy - 280)
        paste(c, ellipse(60, 60, (255, 225, 90), bevel=16, spec=0.6), cx, cy - 390)
    return c


@lru_cache(maxsize=2)
def gift(col=(90, 170, 250), rib=(255, 214, 70)):
    c = Image.new('RGBA', (300, 320), (0, 0, 0, 0))
    paste(c, rrect(250, 200, 20, col, bevel=30, spec=0.5), 150, 210)
    paste(c, rrect(280, 70, 18, tuple(min(255, v + 18) for v in col), bevel=18, spec=0.5), 150, 120)
    paste(c, rrect(46, 230, 8, rib, bevel=10, spec=0.6), 150, 200)
    paste(c, bow(rib).resize((190, 120)), 150, 60)
    return c


def sepia(img):
    return Image.blend(desat(img, 1.0), Image.new('RGBA', img.size, (205, 160, 105, 255)), 0.28)
