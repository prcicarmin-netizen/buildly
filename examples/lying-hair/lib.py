"""Shared helpers for the lying-hair story."""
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



# ------------------------------------------------------------------ lying-hair story
def put(*a, **k):
    return put_safe(*a, **k)


_bg_town0 = bg_town


@lru_cache(maxsize=4)
def bg_town(mood='day'):
    """Engine town, with the road running cleanly off the bottom edge (no shaded end)."""
    a = np.array(_bg_town0(mood))
    y0 = H - 110
    row = a[y0].astype(np.float32)
    j = np.arange(H - y0, dtype=np.float32)[:, None]
    ix = np.clip(810 + (np.arange(W, dtype=np.float32)[None] - 810) / (1 + j * 0.444 / 541), 0, W - 1).astype(np.int32)
    a[y0:] = row[ix].astype(np.uint8)
    return Image.fromarray(a)


import engine as _E
_E.bg_town = bg_town
bg_gray = lambda: bg_town('gray')


def rise(w, x, base, W_, H_, col, q, seed=0, shake=0.0, t=0.0):
    """A heap of hair pushing up out of the ground: q 0..1 visible fraction."""
    if q <= 0.01:
        return
    spr = hair_pile(W_, H_, col, seed)
    sx = 0.75 + 0.25 * min(1, q)
    put_safe(w, spr, x + shake * 12 * math.sin(t * 40 + seed), base + (1 - q) * H_, sx=sx, shadow=False)


def shoot(w, x, y, t, t0, n=9, reach=1500, col=GOLD, seed=3, width=120, d=0.9, a0=-200, a1=20):
    """Locks shooting out of a point in all directions."""
    if t < t0:
        return
    rnd = random.Random(seed)
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + 0.5) / n + rnd.uniform(-8, 8))
        r = reach * rnd.uniform(0.75, 1.1)
        bend = rnd.choice((-1, 1)) * 0.5
        pts = [(x, y)] + [(x + math.cos(a + bend * u * u) * r * u, y + math.sin(a + bend * u * u) * r * u + 260 * u * u) for u in (0.3, 0.6, 1.0)]
        c = tuple(int(min(255, v * rnd.uniform(0.85, 1.08))) for v in col)
        hair_flow(w, pts, width, c, L=r * 1.2 * ease_out(p_(t, t0 + k * 0.02, d)), t=t * 2, seed=k, root=1)


def draw_pinch(w, t, x, yb, s, mood='happy', snip=None, up=False, hop=0.0, ang=0.0, shadow=True, flip=False):
    if snip is None:
        snip = int(1.5 + 1.5 * math.sin(t * 5)) if mood in ('happy', 'cheer') else 1
    spr = pinch(mood, int(snip), up)
    b = bob(t, 2.4, 0.03)
    put_safe(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow)


def put_safe(w, spr, x, yb, s=1.0, sx=1.0, sy=1.0, ang=0.0, shadow=True, alpha=1.0, anchor='b'):
    nw, nh = max(1, int(spr.size[0] * s * sx)), max(1, int(spr.size[1] * s * sy))
    img = spr.resize((nw, nh), Image.BILINEAR)
    if ang:
        img = img.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        img = with_alpha(img, max(0, alpha))
    if shadow:
        safe_paste(w, soft_shadow_c(int(nw * 0.62), int(max(20, 70 * s))), x, yb)
    safe_paste(w, img, x, yb - img.size[1] / 2 if anchor == 'b' else yb)


def zoe_hair_paths(x, yb, s, spread=1.0, floor=0, curl=True):
    """Two long locks: from the head down to the floor, then out along it."""
    hy = yb - 830 * s
    out = []
    for side in (-1, 1):
        out.append([(x + side * 120 * s, hy - 60 * s), (x + side * 215 * s, hy + 60 * s), (x + side * 265 * s, hy + 380 * s),
                    (x + side * 330 * s, yb - 130 * s + floor), (x + side * 620 * s * spread, yb - 30 * s + floor), (x + side * 1000 * s * spread, yb - 90 * s + floor),
                    (x + side * 1500 * s * spread, yb - 20 * s + floor), (x + side * 2200 * s * spread, yb - 80 * s + floor)])
    return out


def draw_zoe(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, hair=0.0, shadow=True, dy=0, buttons=3, paths=None, flip=False):
    """hair = extra length in world px at this scale (0 = normal bob)."""
    yy = yb - dy
    if hair > 5:
        for i, p in enumerate(paths or zoe_hair_paths(x, yy, s)):
            hair_flow(w, p, 190 * s, Z_HAIR if i else (126, 74, 198), L=hair, t=t, seed=i + 1, taper=0.3)
    spr = zoe(face, tuple(int(a) for a in arms), tilt, buttons)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put_safe(w, spr, x, yy, s=s, sx=b[0], sy=b[1], shadow=shadow)


def draw_duke(w, t, x, yb, s, face='grin', arms=(20, 20), tiers=7, bald=False, hop=0, button=False, sway=1.0, ang=0.0, shadow=True, grow=1.0):
    yy = yb - hop
    if not bald and tiers:
        tw = tower(tiers)
        a = sway * 2.0 * math.sin(t * 1.7)
        sc = 0.72 * s
        img = tw.resize((int(tw.size[0] * sc), int(tw.size[1] * sc * grow)), Image.BILINEAR)
        hh = img.size[1]
        if abs(a) > 0.05:
            img = img.rotate(a, resample=Image.BICUBIC, center=(img.size[0] / 2, hh), expand=False)
        safe_paste(w, img, x, yy - 985 * s - hh / 2)
    b = bob(t + 0.8, 1.4, 0.014)
    put_safe(w, duke(face, tuple(int(a) for a in arms), not bald, button), x, yy + 12 * s, s=s, sx=b[0], sy=b[1], ang=ang, shadow=shadow)


def folk(w, t, x, yb, s, kind='mom', face='happy', hair=0.0, hop=0.0, spread=1.0):
    """Townsperson with extra hair (0 = none)."""
    yy = yb - hop
    if isinstance(kind, int):
        cols = [(230, 180, 60), (48, 42, 46), (180, 80, 40), (84, 56, 40)]
        col, hy, ww, spr = cols[kind], yy - 700 * s, 110, skid(kind)
        hx = 150
    else:
        col, hy, ww, spr = ADULT_HAIR[kind], yy - 1150 * s, 130, adult(kind, False, face)
        hx = 165
    if hair > 5:
        for side in (-1, 1):
            p = [(x + side * 60 * s, hy), (x + side * (hx + 30) * s, hy + 60 * s), (x + side * (hx + 70) * s, hy + (yy - hy) * 0.5),
                 (x + side * (hx + 130) * s, yy - 70 * s), (x + side * (hx + 520 * spread) * s, yy - 20 * s), (x + side * (hx + 1200 * spread) * s, yy - 50 * s)]
            hair_flow(w, p, ww * 1.5 * s, col, L=hair, t=t, seed=side + 3)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put_safe(w, spr, x, yy, s=s, sx=b[0], sy=b[1])


def grow(t, t0, d, L, L0=0.0):
    """Hair length easing from L0 to L, with a springy overshoot."""
    return L0 + (L - L0) * ease_out(p_(t, t0, d))


def think(w, x, y, s, p, spr, ss=0.5, tail=1):
    """Thought bubble popping in, with a picture inside."""
    if p <= 0:
        return
    q = ease_out_back(min(1, p)) * s
    b = bubble()
    put_safe(w, b, x, y, s=q, shadow=False, anchor='c')
    put_safe(w, spr, x, y - 95 * q, s=q * ss, shadow=False, anchor='c')
    for k, (dx, dy, r) in enumerate(((150, 300, 74), (215, 385, 46))):
        put_safe(w, ellipse(r, r, (252, 252, 255), bevel=10, spec=0.1, amb=0.75), x + tail * dx * q, y + dy * q, s=q, shadow=False, anchor='c')


@lru_cache(maxsize=2)
def bg_tunnel():
    """Inside the hair: hanging curtains of golden locks."""
    img = sky_grad((120, 72, 20), (64, 36, 14))
    rnd = random.Random(12)
    for layer, (f, n, wd) in enumerate(((0.42, 13, 250), (0.62, 9, 230))):
        for k in range(n):
            x = (k + 0.5) / n * W + rnd.uniform(-60, 60)
            if layer == 1 and abs(x - W / 2) < 330:
                continue
            c = tuple(int(v * f * rnd.uniform(0.85, 1.12)) for v in GOLD)
            hair_flow(img, [(x, -60), (x + rnd.uniform(-90, 90), 700), (x + rnd.uniform(-140, 140), 1500), (x + rnd.uniform(-90, 90), 2200), (x + rnd.uniform(-160, 160), 2700)], wd, c, seed=k + layer * 40, root=1, taper=0.1)
    for k in range(9):  # floor of hair
        y = 2420 + k * 62
        c = tuple(int(v * (0.5 + 0.035 * k)) for v in GOLD)
        hair_flow(img, [(-80, y), (350, y - 46 + rnd.uniform(-20, 20)), (810, y + 14), (1250, y - 40), (1720, y)], 170, c, seed=90 + k, root=1, taper=0.02)
    img.info['mirror'] = 1
    return img


@lru_cache(maxsize=1)
def floor_strip():
    img = Image.new('RGBA', (W, 1000), (70, 42, 14, 255))
    rnd = random.Random(31)
    for k in range(18):
        y = -20 + k * 62
        c = tuple(int(v * max(0.42, 0.78 - 0.02 * k)) for v in GOLD)
        hair_flow(img, [(-80, y), (350, y - 46 + rnd.uniform(-20, 20)), (810, y + 14), (1250, y - 40), (1720, y)], 170, c, seed=190 + k, root=1, taper=0.02)
    return img


@lru_cache(maxsize=1)
def light_grid():
    y, x = np.mgrid[0:OH, 0:OW].astype(np.float32)
    return x, y


def flashlit(img, cx, cy, r=420, dark=0.28, warm=True):
    """Dark scene with a soft round light at output coords (cx, cy)."""
    x, y = light_grid()
    d = np.sqrt((x - cx) ** 2 + ((y - cy) * 0.9) ** 2) / r
    m = dark + (1 - dark) * np.clip(1.45 - d, 0, 1) ** 1.2
    a = np.asarray(img.convert('RGB')).astype(np.float32) * (m * 1.12)[..., None]
    if warm:
        a += np.array([26, 20, 4], np.float32) * np.clip(1.2 - d, 0, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')


@lru_cache(maxsize=1)
def bg_library():
    from tr_cast import shelf
    img = sky_grad((250, 235, 210), (240, 220, 190))
    paste(img, shelf(True), 810, 1350)
    img.alpha_composite(sky_grad((170, 110, 75), (140, 90, 60), h=H - 2050), (0, 2050))
    paste(img, rrect(W + 40, 50, 10, (120, 80, 50), bevel=12), W // 2, 2050)
    paste(img, ellipse(1500, 420, (90, 150, 200), bevel=40, spec=0.15), 810, 2560)
    return img


_old_blur_of = blur_of


@lru_cache(maxsize=8)
def blur_of(key):
    m = {'tunnel': bg_tunnel, 'home': bg_home, 'library': bg_library}
    if key in m:
        return m[key]().filter(ImageFilter.GaussianBlur(14))
    return _old_blur_of(key)


def side_closeup(t, t0, mood='cheer', bg='day', confetti=True, gray=0.0):
    w = blur_of(bg).copy()
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.6) * math.pi) * (170 if confetti else 20)
    s = 1.42 * (0.8 + 0.2 * ease_out_back(q))
    sn = None
    if confetti:  # two quick snips, on the two words
        sn = 3 if (0 <= t - t0 < 0.14 or 0.26 <= t - t0 < 0.40) else 0
    if confetti and t > t0:  # snipped hair bits
        rnd = random.Random(int(t0 * 10))
        for k in range(16):
            tt = t - t0 - 0.12 * (k % 3)
            if tt > 0:
                x = 810 + (1 if k % 2 else -1) * (330 + rnd.uniform(0, 220) + tt * rnd.uniform(60, 300)); y = 1250 - 500 * tt + 900 * tt * tt + rnd.uniform(-90, 90)
                hair_flow(w, [(x - 34, y), (x, y - 14), (x + 34, y + 10)], 18, rnd.choice((Z_HAIR, GOLD, (190, 104, 60))), seed=k)
    draw_pinch(w, t, 810, 2060 - hop, s, mood, snip=sn, up=confetti, shadow=False)
    z = 1.22 + 0.16 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1680, z)
    if gray:
        img = desat(img, gray)
    return img, ({'confetti': t0} if confetti else {})


def card_scene(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_zoe(w, t, 1130, 2840, 0.95, 'happy', (150, 150), shadow=False)
    draw_pinch(w, t, 500, 2560 - 100 * abs(math.sin(t * 3)), 0.95, 'cheer', up=True, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 430, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 610, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 560, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def to_out(cx, cy, z, x, y, lift=0.2):
    """World point -> output pixel, matching cam()."""
    cw, ch = W / z, H / z
    cx = min(max(cx, cw / 2), W - cw / 2) if cw <= W else W / 2
    bot = H - ch / 2
    wgt = clamp01((cy - (bot - 0.3 * ch)) / (0.3 * ch))
    cy = min(max(cy, ch / 2), bot) if ch <= H else H / 2
    cy += lift * ch * wgt
    return (x - (cx - cw / 2)) / cw * OW, (y - (cy - ch / 2)) / ch * OH


def lit_cam(w, c, x, y, r=420, dark=0.28, t=0.0, shake=0.0):
    """Camera plus a flashlight pool around world point (x, y)."""
    ox, oy = to_out(*c, x, y)
    return flashlit(cam(w, *c, shake=shake, t=t), ox + 10 * math.sin(t * 2.3), oy + 8 * math.cos(t * 1.9), r * c[2], dark)


HEAPS = [(180, 1000, 950, 11), (1440, 1050, 1000, 12), (480, 1000, 1180, 13), (1130, 1050, 1150, 14), (810, 1250, 1350, 15)]


def hair_town(w, q=1.0, t=0.0, shake=0.0):
    """Golden hair over the row of houses; q 1 = all covered, 0 = gone."""
    for i, (x, W_, H_, sd) in enumerate(HEAPS):
        qq = clamp01(q * 1.6 - 0.6 * (1 - i / 4) * 1.0) if q < 1 else 1
        qq = ease_io(qq)
        col = [(214, 148, 36), (206, 140, 34), (230, 162, 42), (224, 156, 40), GOLD][i]
        if qq > 0.02:
            spr = hair_pile(W_, H_, col, sd)
            spr = spr.crop((0, 0, W_, max(2, int(H_ * qq))))
            put_safe(w, spr, x + shake * 10 * math.sin(t * 30 + i), 1990, sx=0.8 + 0.2 * qq, shadow=False)


def zzz(w, x, y, t, t0, size=1.0, seed=0, n=3):
    from ys_cast import zzz_spr
    if t < t0:
        return
    for k in range(n):
        if (t - t0) * 0.9 < k / n:
            continue
        q = ((t - t0) * 0.9 - k / n) % 1.0
        put(w, zzz_spr(), x + 140 * q * size + 30 * math.sin(q * 8 + seed), y - 420 * q * size, s=size * (0.6 + 0.9 * q), alpha=math.sin(q * math.pi), shadow=False, anchor='c')
