"""Helpers for the compliment-flower story."""
from base_lib import *
import base_lib as _B

TOPS = {'mom': 1272, 'dad': 1272, 'teacher': 1272, 'mayorb': 1272, 'grandma': 1392, 'baker': 1432, 'driver': 1236}
ALLK = ('daisy', 'rose', 'tulip', 'pink', 'blue', 'violet', 'coral', 'sun')


def plant(w, t, kind, x, y, s, p, ang=0.0, wilt=False, sway=1.0):
    """Flower rooted at (x, y), growing with p, swaying around the root."""
    if p <= 0.01:
        return
    q = ease_out_back(p) if p < 1 else 1.0
    f = flower(kind, wilt)
    fw, fh = max(1, int(f.size[0] * s * (0.35 + 0.65 * q))), max(1, int(f.size[1] * s * q))
    im = f.resize((fw, fh), Image.BILINEAR)
    a = ang + sway * 4 * math.sin(t * 2.4 + x * 0.013)
    big = Image.new('RGBA', (2 * fh + fw, 2 * fh + fw), (0, 0, 0, 0))
    big.paste(im, (fh, fh + fw // 2 - fh))
    if abs(a) > 0.3:
        big = big.rotate(a, resample=Image.BICUBIC)
    safe_paste(w, big, x, y)


def blossom_at(x, y, s, t, ang=0.0, sway=1.0):
    """Centre of the blossom of a fully grown plant()."""
    a = math.radians(ang + sway * 4 * math.sin(t * 2.4 + x * 0.013))
    return x - math.sin(a) * 370 * s, y - math.cos(a) * 370 * s


@lru_cache(maxsize=12)
def blossom(kind='sun', wilt=False):
    return flower(kind, wilt).crop((0, 0, 420, 380))


def stalk(w, t, x, y, length, bend=0.0, s=1.0, wilt=False, head='sun', side=-1, headrot=True, width=34):
    """Long sunflower stalk growing from (x, y); bend 0..1 = flops over to one side."""
    pts = [(x, y)]; n = 16; px, py = x, y
    for i in range(n):
        q = (i + 1) / n
        th = bend * 2.75 * q ** 1.4 + 0.07 * math.sin(t * 2.2 + q * 4) * (1 - bend)
        px += side * math.sin(th) * length / n; py -= math.cos(th) * length / n
        pts.append((px, py))
    vine(w, pts, width * s, GREEN_D if not wilt else (112, 108, 70))
    for k, q in enumerate((0.3, 0.5, 0.7)):
        if length * q < 90:
            continue
        a, b = pts[int(q * n)], pts[int(q * n) + 1]
        sd = 1 if k % 2 else -1
        lf = leaf_spr(wilt).rotate(sd * 28 + (90 if bend > 0.5 else 0) * 0, expand=True, resample=Image.BICUBIC)
        if sd < 0:
            lf = flipx(leaf_spr(wilt).rotate(28, expand=True, resample=Image.BICUBIC))
        put(w, lf, a[0] + sd * 70 * s, a[1], s=s, shadow=False, anchor='c')
    th = bend * 2.75
    put(w, blossom(head, wilt), px, py, s=s, ang=side * -math.degrees(th) if headrot else 0, shadow=False, anchor='c')
    return px, py


@lru_cache(maxsize=2)
def leaf_spr(wilt=False):
    return ellipse(170, 74, GREEN if not wilt else (124, 118, 80), bevel=20, spec=0.5)


def vine(w, pts, width, col):
    """Glossy tube through pts."""
    p = np.array(smooth(pts, 8), np.float32)
    x0, y0 = int(max(0, p[:, 0].min() - width)), int(max(0, p[:, 1].min() - width))
    x1, y1 = int(min(w.size[0], p[:, 0].max() + width)), int(min(w.size[1], p[:, 1].max() + width))
    if x1 - x0 < 4 or y1 - y0 < 4:
        return
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); hi = m.copy()
    q = (p - [x0, y0])
    cv2.polylines(m, [np.round(q * 8).astype(np.int32)], False, 255, max(2, int(width)), cv2.LINE_AA, 3)
    cv2.polylines(hi, [np.round((q - [width * 0.2, 0]) * 8).astype(np.int32)], False, 255, max(1, int(width * 0.2)), cv2.LINE_AA, 3)
    hi = cv2.GaussianBlur(hi, (0, 0), max(1, width * 0.07)).astype(np.float32)[..., None] / 255 * 0.55
    edge = cv2.GaussianBlur(m, (0, 0), max(1, width * 0.25)).astype(np.float32)[..., None] / 255
    c = np.array(col, np.float32) * (0.62 + 0.5 * edge)
    rgb = np.clip(c * (1 - hi) + 255 * hi, 0, 255)
    w.alpha_composite(Image.fromarray(np.dstack([rgb, m]).astype(np.uint8)), (x0, y0))


def draw_flowers(w, t, x, top, s, fl, fs=0.8):
    """fl: list of (kind, p, dx, ang[, wilt])"""
    for f in fl:
        k, p, dx, ang = f[:4]
        plant(w, t, k, x + dx * s, top + abs(dx) * 0.35 * s, fs * s, p, ang, f[4] if len(f) > 4 else False)


DAISY = ('daisy', 1, 0, 0)


def draw_hazel(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, fl=(DAISY,), bucket=False, dy=0, shadow=True, run=0.0, fs=0.8, dots=None, flip=False):
    """dots = mood of Dot sitting on the daisy."""
    if run:
        dy += run * 50 * s * abs(math.sin(t * 13))
    if shadow:
        ground_shadow(w, x, yb, 420 * s, 70 * s)
    top = yb - dy - ((HZB if bucket else HZT) - 46) * s
    draw_flowers(w, t, x, top, s, fl, fs)
    spr = hazel(face, tuple(int(a) for a in arms), tilt, bucket)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.6, 0.012)
    put(w, spr, x, yb - dy + 20 * s, s=s, sx=b[0], sy=b[1], shadow=False)
    if dots:
        bx, by = blossom_at(x, top, fs * s, t)
        draw_dot(w, t, bx, by - 150 * s, 0.42 * s, dots, sit=True)
        return bx, by
    return x, top


def draw_dot(w, t, x, y, s, mood='happy', ang=0.0, sit=False, hover=1.0):
    k = (0, 1, 2, 1)[int(t * 22) % 4] if not sit else (0, 1)[int(t * 5) % 2]
    if not sit:
        y += hover * 26 * s * math.sin(t * 5.2); ang += hover * 4 * math.sin(t * 3.1)
    put(w, dot(mood, k), x, y - 40 * s, s=s, ang=ang, shadow=False, anchor='c')


def top_of(kind):
    return 786 if isinstance(kind, int) else TOPS[kind]


def ff(w, t, x, yb, s, kind='mom', face='happy', fl=(), hop=0.0, ang=0.0, fs=0.85, shadow=True):
    """Townsfolk with flowers on the head."""
    draw_flowers(w, t, x, yb - hop - (top_of(kind) - 30) * s, s, fl, fs)
    folk(w, t, x, yb, s, kind, face, hop=hop, ang=ang, shadow=shadow)


def cact_top(x, yb, s):
    """Where a blossom sits on Lady Prickle's cactus."""
    return x, yb - (PRT - 34 + 0.78 * (CTOP + 30)) * s


@lru_cache(maxsize=48)
def prickle_full(face, arms, mood, spike, sweater, bloom):
    c = Image.new('RGBA', (1300, 2700), (0, 0, 0, 0))
    cb = 2700 - PRT + 34
    cs = 0.78
    if bloom > 0:
        f = flower('cact'); z = cs * 1.15 * (bloom / 10)
        f = f.crop((0, 0, 420, 400)).resize((max(1, int(420 * z)), max(1, int(400 * z))), Image.LANCZOS)
        ca = cactus(mood, spike, sweater)
        ca = ca.resize((int(480 * cs), int(620 * cs)), Image.LANCZOS)
        safe_paste(c, ca, 650, cb - 310 * cs)
        safe_paste(c, f, 650, cb - (CTOP + 40) * cs - 90 * z)
    else:
        ca = cactus(mood, spike, sweater).resize((int(480 * cs), int(620 * cs)), Image.LANCZOS)
        safe_paste(c, ca, 650, cb - 310 * cs)
    c.alpha_composite(prickle(face, arms), (0, 900))
    return c


def draw_prickle(w, t, x, yb, s, face='smug', arms=(14, 14), mood='grump', spike=0, sweater=False, bloom=0.0, hop=0.0, ang=0.0, shadow=True, sx=1.0, sy=1.0):
    """ang > 0 leans to the left (around her feet)."""
    if shadow:
        ground_shadow(w, x, yb, 480 * s, 70 * s)
    spr = prickle_full(face, tuple(int(round(a / 2) * 2) for a in arms), mood, spike, sweater, int(round(bloom * 10)))
    b = bob(t + 0.8, 1.2, 0.006)
    nw, nh = int(1300 * s * sx * b[0]), int(2700 * s * sy * b[1])
    im = spr.resize((nw, nh), Image.BILINEAR)
    if abs(ang) > 0.2:
        big = Image.new('RGBA', (nw + 2 * nh, 2 * nh), (0, 0, 0, 0))
        big.paste(im, (nh, 0))
        im = big.rotate(ang, resample=Image.BICUBIC)
        safe_paste(w, im, x, yb - hop)
    else:
        safe_paste(w, im, x, yb - hop - nh / 2)


def prk_face(x, yb, s, ang=0.0):
    r = math.radians(ang)
    return x - math.sin(r) * PRF * s, yb - math.cos(r) * PRF * s


def draw_mega(w, t, x, yb, s, shake=0.0, flip=False, sq=0.0):
    """Wheels at yb; returns bell centre."""
    spr = megaphone()
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, 900 * s, 60 * s)
    ox = shake * 14 * s * math.sin(t * 80)
    put(w, spr, x + ox, yb + 14 * s, s=s, sx=1 + sq, sy=1 - sq, shadow=False, ang=shake * 1.5 * math.sin(t * 66))
    return x + (-460 if not flip else 460) * s + ox, yb - (900 - 380 - 14) * s


def waves(w, x, y, t, t0, t1, dirx=-1, size=1.0, reach=900, col=(255, 70, 60)):
    """Angry sound waves rolling out of the bell between t0 and t1."""
    d = ImageDraw.Draw(w)
    for k in range(int((t1 - t0) / 0.16) + 1):
        ts = t0 + k * 0.16
        q = (t - ts) / 0.75
        if not 0 < q < 1:
            continue
        r = (230 + reach * q) * size
        al = int(235 * (1 - q) ** 0.7)
        a0, a1 = (150, 210) if dirx < 0 else (-30, 30)
        pts = []
        nz = 8 + 2 * int(r / 130)
        for j in range(nz + 1):   # zig-zag arc
            a = math.radians(a0 + (a1 - a0) * j / nz); rr = r + (26 * size if j % 2 else -26 * size)
            pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
        d.line(pts, fill=col + (al,), width=int(20 * size * (1 - 0.3 * q)), joint='curve')


@lru_cache(maxsize=2)
def speech_spr(tail=1):
    c = Image.new('RGBA', (420, 380), (0, 0, 0, 0))
    m = mask(420, 380, lambda d, s: (d.rounded_rectangle([10 * s, 10 * s, 410 * s, 290 * s], 110 * s, fill=255), d.polygon([(90 * s, 260 * s), (200 * s, 270 * s), (70 * s, 372 * s)], fill=255)))
    paste(c, shade(m, (254, 254, 255), bevel=22, spec=0.1, amb=0.72), 210, 190)
    return c if tail > 0 else flipx(c)


def speech(w, x, y, s, p, spr=None, tail=1, ss=1.5):
    if p <= 0:
        return
    q = ease_out_back(min(1, p)) * s
    put(w, speech_spr(tail), x, y, s=q, shadow=False, anchor='c')
    put(w, spr if spr is not None else heart_spr(), x, y - 38 * q, s=q * ss, shadow=False, anchor='c')


def pollen(w, x, y, p, seed=0, size=1.0):
    """Petals bursting around a new flower."""
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(12):
        a = rnd.uniform(0, 6.283); r = (60 + 320 * ease_out(p)) * size * rnd.uniform(0.6, 1.1)
        put(w, petal_spr(k % 2), x + math.cos(a) * r, y + math.sin(a) * r + 260 * p * p * size, s=size * (1 - 0.5 * p), ang=a * 60 + p * 300, alpha=1 - p ** 2, shadow=False, anchor='c')
    sparkles(w, x, y, p, spread=220 * size, seed=seed, n=5, size=size)


def falling(w, t, t0, x, y, n=8, seed=0, col=0, s=0.9, spread=200, floor=2740):
    if t < t0:
        return
    rnd = random.Random(seed)
    for k in range(n):
        tt = t - t0 - rnd.uniform(0, 0.5)
        if tt <= 0:
            continue
        yy = min(y + 330 * tt + 60 * tt * tt, floor + rnd.uniform(-60, 40))
        xx = x + rnd.uniform(-spread, spread) + 60 * math.sin(tt * 3 + k) * (yy < floor - 70)
        put(w, petal_spr(col), xx, yy, s=s, ang=k * 50 + (90 * tt if yy < floor - 70 else 0), shadow=False, anchor='c')


def meadow(w, t, t0, d=0.8, seed=3, n=26, y0=1960, y1=2780, road=True, x0=40, x1=1580, s=0.42):
    """Flowers popping out of the grass from front to back."""
    rnd = random.Random(seed)
    it = []
    for k in range(n):
        y = y0 + (y1 - y0) * (k + rnd.uniform(0, 0.8)) / n
        half = 110 + (y - 1800) / 1080 * 480
        for _ in range(12):
            x = rnd.uniform(x0, x1)
            if not road or abs(x - 810) > half * 0.8 + 60:
                break
        it.append((x, y, ALLK[rnd.randrange(8)], t0 + d * k / n + rnd.uniform(0, 0.1)))
    for x, y, k, tt in it:
        plant(w, t, k, x, y, s * (0.7 + 0.7 * (y - 1800) / 1000), p_(t, tt, 0.35))


@lru_cache(maxsize=2)
def bg_bus():
    """Inside the bus, looking at the driver."""
    img = sky_grad((255, 214, 96), (244, 184, 60))
    paste(img, rrect(1500, 1060, 80, (90, 80, 100), bevel=30), 810, 1330)
    town = bg_town('day').resize((1420, int(2880 * 1420 / 1620))).crop((0, 560, 1420, 1540))
    m = mask(1420, 980, lambda d, s: d.rounded_rectangle([0, 0, 1420 * s, 980 * s], 50 * s, fill=255))
    town.putalpha(m); img.alpha_composite(town, (100, 840))
    paste(img, rrect(30, 1000, 12, (90, 80, 100), bevel=10), 810, 1330)
    paste(img, rrect(1560, 44, 20, (200, 204, 216), bevel=14, spec=0.9), 810, 560)
    for x in (150, 1470):
        paste(img, rrect(46, 2300, 22, (200, 204, 216), bevel=16, spec=0.9), x, 1200)
    img.alpha_composite(sky_grad((226, 150, 44), (190, 118, 40), h=H - 1990), (0, 1990))
    paste(img, rrect(W + 40, 60, 20, (255, 226, 130), bevel=14), 810, 1990)
    return img


@lru_cache(maxsize=2)
def bg_lair():
    """Lady Prickle's living room."""
    img = sky_grad((150, 126, 176), (122, 98, 152))
    for k in range(0, W, 180):
        paste(img, rrect(50, 1960, 10, (140, 114, 168), bevel=6, spec=0.1), k + 90, 1000)
    paste(img, rrect(620, 760, 30, (84, 64, 108), bevel=18), 420, 1130)
    img.alpha_composite(sky_grad((170, 190, 230), (214, 220, 240), h=680, w=540), (150, 790))
    paste(img, rrect(22, 680, 8, (84, 64, 108), bevel=6), 420, 1130)
    paste(img, rrect(900, 40, 18, (255, 200, 80), bevel=12, spec=0.9), 420, 700)
    for sd in (-1, 1):   # very ugly curtains
        cu = curtain()
        paste(img, cu if sd < 0 else flipx(cu), 420 + sd * 310, 1150)
    img.alpha_composite(sky_grad((104, 70, 92), (84, 54, 78), h=H - 2050), (0, 2050))
    paste(img, rrect(W + 40, 46, 10, (86, 66, 112), bevel=12), 810, 2050)
    return img


@lru_cache(maxsize=1)
def curtain():
    c = Image.new('RGBA', (300, 940), (0, 0, 0, 0))
    paste(c, poly([(0, 0), (290, 0), (190, 920), (0, 920)], (196, 178, 60), bevel=26, spec=0.2)[0], 148, 470)
    a = np.array(c); al = a[..., 3].copy(); c2 = Image.fromarray(a)
    rnd = random.Random(4)
    for r in range(9):
        for k in range(3):
            paste(c2, ellipse(58, 58, [(214, 80, 60), (70, 130, 90), (110, 70, 130)][(r + k) % 3], bevel=8, spec=0.1), 44 + k * 96 + (r % 2) * 40 - 10, 60 + r * 100)
    a = np.array(c2); a[..., 3] = al
    return Image.fromarray(a)


@lru_cache(maxsize=2)
def sweater_shelf():
    """Shelf of tiny sweaters on hangers, 900x900."""
    c = Image.new('RGBA', (900, 900), (0, 0, 0, 0))
    paste(c, rrect(890, 890, 34, (120, 82, 60), bevel=28, spec=0.3), 450, 450)
    paste(c, rrect(800, 800, 20, (84, 56, 44), bevel=10, spec=0.1), 450, 450)
    for r in range(3):
        paste(c, rrect(800, 24, 10, (150, 104, 72), bevel=8, spec=0.3), 450, 318 + r * 266)
        for k in range(3):
            paste(c, tiny_sweater(r * 3 + k).resize((236, 204), Image.LANCZOS), 190 + k * 260, 206 + r * 266)
    return c


@lru_cache(maxsize=2)
def snail():
    c = Image.new('RGBA', (360, 240), (0, 0, 0, 0))
    paste(c, rrect(300, 60, 30, (240, 206, 130), bevel=20, spec=0.6), 170, 205)
    paste(c, rrect(60, 130, 30, (240, 206, 130), bevel=20, spec=0.6), 296, 160)
    for dx in (-14, 18):
        paste(c, rrect(10, 60, 5, (226, 186, 110), angle=-dx, bevel=3), 296 + dx, 82)
    paste(c, ellipse(190, 180, (236, 130, 100), bevel=44, spec=0.6), 140, 112)
    paste(c, custom(120, 110, lambda d, s: (d.arc([4 * s, 4 * s, 116 * s, 106 * s], 0, 300, fill=255, width=int(12 * s)), d.arc([34 * s, 30 * s, 86 * s, 80 * s], 120, 420, fill=255, width=int(12 * s))), (190, 86, 70), flat_=True), 140, 112)
    sleepy_eyes(c, 300, 132, 14, w=24, thick=5)
    return c


@lru_cache(maxsize=2)
def zz():
    f = ImageFont.truetype(FONT, 130)
    m = Image.new('L', (130, 170), 0); ImageDraw.Draw(m).text((12, 0), 'z', font=f, fill=255)
    return shade(m, (170, 200, 255), bevel=12, spec=0.8)


def zzz(w, t, x, y, s=1.0):
    for k in range(3):
        q = (t * 0.6 + k / 3) % 1
        put(w, zz(), x + 90 * q * s + 20 * math.sin(q * 8), y - 260 * q * s, s=s * (0.4 + 0.6 * q), alpha=math.sin(q * math.pi), shadow=False, anchor='c')


@lru_cache(maxsize=8)
def blur_of(key):
    m = {'bus': bg_bus, 'lair': bg_lair}
    if key in m:
        return m[key]().filter(ImageFilter.GaussianBlur(14))
    return _B.blur_of(key)


def side_closeup(t, t0, mood='cheer', bg='day', confetti=True, gray=0.0):
    """Dot fills the frame and does a loop on the cheer."""
    w = blur_of(bg).copy()
    if confetti:
        for k, (x, y, kd, s) in enumerate(((170, 2700, 'pink', 1.5), (1450, 2720, 'blue', 1.6), (420, 2820, 'coral', 1.2), (1200, 2840, 'violet', 1.2))):
            plant(w, t, kd, x, y, s, p_(t, t0 - 0.1 + k * 0.05, 0.3))
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    ang = -360 * ease_io(lp) if confetti and 0 < lp < 1 else 0
    y = 1640 - (110 * math.sin(lp * math.pi) if confetti else 0)
    s = 1.75 * (0.72 + 0.28 * q)
    k = (0, 1, 2, 1)[int(t * 22) % 4] if confetti else (0, 0, 1, 1)[int(t * 8) % 4]
    put(w, dot(mood, k), 810, y + 20 * math.sin(t * 5), s=s, ang=ang + 4 * math.sin(t * 4), shadow=False, anchor='c')
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if gray:
        img = desat(img, gray)
    return img, ({'confetti': t0} if confetti else {})


def card_scene(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    for k, (x, y, kd, s) in enumerate(((150, 2700, 'pink', 1.1), (1480, 2700, 'blue', 1.2), (560, 2800, 'tulip', 0.9), (1300, 2820, 'coral', 0.8))):
        plant(w, t, kd, x, y, s, p_(t, t0 + k * 0.08, 0.35))
    draw_hazel(w, t, 1010, 2760, 0.98, 'happy', (150, 12), shadow=False)
    draw_dot(w, t, 430, 2060, 0.95, 'cheer')
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 70, 60, 255)), 0.22)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def cam(world, cx, cy, z, shake=0.0, t=0.0, lift=0.0):
    """Exact camera: world (cx, cy) lands in the middle of the frame. May look below the world (floor is extended)."""
    cw, ch = W / z, H / z
    if shake:
        cx += math.sin(t * 91) * shake * 40 + math.sin(t * 57) * shake * 25
        cy += math.cos(t * 73) * shake * 40
    cx = min(max(cx, cw / 2), W - cw / 2) if cw <= W else W / 2
    cy = max(cy, ch / 2); cy = min(cy, H - ch / 2 + 0.32 * ch)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    if box[3] > H:
        pad = int(box[3] - H) + 2
        big = Image.new('RGBA', (W, H + pad)); big.paste(world, (0, 0))
        row = np.asarray(world.crop((0, H - 3, W, H - 2)).convert('RGB')).reshape(W, 3).astype(np.float32)
        k_ = np.ones(25) / 25
        row = np.stack([np.convolve(np.pad(row[:, c], 12, 'edge'), k_, 'valid') for c in range(3)], 1)
        j = np.arange(pad, dtype=np.float32)[:, None]
        ix = np.clip(810 + (np.arange(W, dtype=np.float32)[None] - 810) / (1 + j * 0.444 / 590), 0, W - 1).astype(np.int32)
        big.paste(Image.fromarray((row[ix] * np.linspace(1.0, 0.9, pad, dtype=np.float32)[:, None, None]).astype(np.uint8)), (0, H))
        world = big
    return world.resize((OW, OH), Image.BILINEAR, box=box)
