"""Rain story cast: Noa (hero), Drizzle (her rain cloud), Madame Mildew (villain) and props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from toy import *
from chars import arm_sprite, milo_face, teacher, mayor, house, cheese_block, CRACKER

N_SKIN = (176, 118, 82)
N_HAIR = (58, 38, 70)
COAT = (255, 206, 40)
BOOTS = (220, 60, 70)
CLOUD = (236, 244, 255)
SAGE = (96, 128, 110)
SAGE_D = (60, 84, 72)


@lru_cache(maxsize=64)
def noa_head(face='happy'):
    W, H = 560, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 300
    # hair puffs
    for side in (-1, 1):
        paste(c, ellipse(170, 170, N_HAIR, bevel=40), cx + side * 200, cy - 150)
    for side in (-1, 1):
        paste(c, ellipse(70, 90, N_SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, N_SKIN, bevel=60), cx, cy)
    paste(c, rrect(420, 150, 70, N_HAIR, bevel=30), cx, cy - 145)
    for (dx, dy, w, h, a) in [(-120, -110, 150, 90, 20), (110, -105, 150, 90, -18)]:
        paste(c, rrect(w, h, 40, N_HAIR, angle=a, bevel=22), cx + dx, cy + dy)
    milo_face(c, cx, cy, face)
    if face == 'sad':
        m = custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (90, 30, 40), flat_=True)
        paste(c, m, cx, cy + 120)
        for side in (-1, 1):
            paste(c, ellipse(24, 40, (120, 185, 255), spec=1.0), cx + side * 82, cy + 40)
    paste(c, ellipse(44, 34, (150, 95, 65), bevel=12, spec=0.5), cx, cy + 50)
    return c


@lru_cache(maxsize=64)
def noa_body(arms=(8, 8), hug=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(84, 170, 34, (70, 80, 140), bevel=22), cx + side * 58, 610)
        paste(c, rrect(120, 120, 40, BOOTS, bevel=26, spec=0.7), cx + side * 62, 700)
    la, ra = arms
    ls, _ = arm_sprite(200, 88, COAT, -la, N_SKIN, 50)
    rs, _ = arm_sprite(200, 88, COAT, ra, N_SKIN, 50)
    if not hug:
        paste(c, ls, cx - 160, 330)
        paste(c, rs, cx + 160, 330)
    # raincoat: flared
    coat, off = poly([(cx - 150, 260), (cx + 150, 260), (cx + 200, 640), (cx - 200, 640)], COAT, bevel=50, spec=0.75, shin=40)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    for k in range(3):
        paste(c, ellipse(30, 30, (60, 90, 200), spec=0.9), cx, 330 + k * 90)
    paste(c, rrect(260, 60, 30, (240, 185, 20), bevel=16), cx, 262)
    if hug:
        for side in (-1, 1):
            hs, _ = arm_sprite(170, 88, COAT, -side * 62, N_SKIN, 50)
            paste(c, hs, cx + side * 150, 360)
    return c


def noa(face='happy', arms=(8, 8), tilt=0.0, hug=False):
    body = noa_body(tuple(int(a) for a in arms), hug)
    head = noa_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 900, 1300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 + 20)
    return c  # feet at bottom; head center ~ H-800


@lru_cache(maxsize=32)
def drizzle(mood='happy', tint=0.0):
    """Puffy rain cloud with a face. tint 0..1 = white -> stormy gray."""
    W, H = 480, 340
    col = tuple(int(a + (b - a) * tint) for a, b in zip(CLOUD, (120, 128, 150)))
    blobs = [(130, 200, 105), (230, 150, 125), (340, 190, 105), (190, 230, 90), (300, 240, 90)]

    def fn(d, s):
        for (x, y, r) in blobs:
            d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255)
        d.rounded_rectangle([60 * s, 200 * s, 420 * s, 320 * s], 60 * s, fill=255)
    c = custom(W, H, fn, col, bevel=46, spec=0.45, amb=0.72)
    cx, fy = 240, 215
    big = 1.25 if mood in ('scared', 'sad') else 1.0
    for side in (-1, 1):
        ew, eh = int(38 * big), int(48 * big)
        if mood == 'sleepy':
            e = custom(50, 24, lambda d, s: d.arc([2 * s, -20 * s, 48 * s, 22 * s], 20, 160, fill=255, width=int(7 * s)), (40, 40, 60), flat_=True)
            paste(c, e, cx + side * 52, fy)
        else:
            paste(c, ellipse(ew, eh, (30, 30, 45), bevel=8, spec=1.0, shin=60), cx + side * 52, fy)
            glint(c, cx + side * 52 - ew * 0.2, fy - eh * 0.22, int(8 * big))
            glint(c, cx + side * 52 + ew * 0.18, fy + eh * 0.2, int(4 * big))
        paste(c, custom(44, 22, lambda d, s: d.ellipse([0, 0, 44 * s, 22 * s], fill=120), (140, 170, 255), flat_=True), cx + side * 92, fy + 30)
    if mood in ('happy', 'cheer'):
        m = custom(64, 44, lambda d, s: d.chord([0, -44 * s, 64 * s, 44 * s], 0, 180, fill=255), (60, 50, 90), flat_=True)
        paste(c, m, cx, fy + 48)
    elif mood in ('sad',):
        m = custom(60, 30, lambda d, s: d.arc([0, 0, 60 * s, 50 * s], 200, 340, fill=255, width=int(7 * s)), (60, 50, 90), flat_=True)
        paste(c, m, cx, fy + 50)
        for side in (-1, 1):
            paste(c, ellipse(18, 28, (120, 180, 255), spec=1.0), cx + side * 52, fy + 40)
    elif mood == 'scared':
        paste(c, ellipse(26, 32, (60, 50, 90), bevel=6), cx, fy + 52)
    else:
        m = custom(40, 20, lambda d, s: d.arc([0, -20 * s, 40 * s, 20 * s], 20, 160, fill=255, width=int(6 * s)), (60, 50, 90), flat_=True)
        paste(c, m, cx, fy + 44)
    return c


@lru_cache(maxsize=8)
def mildew(face='cold', arm_up=False, vacuum=True):
    W, H = 760, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    SK = (200, 210, 196)
    if vacuum:
        paste(c, rrect(260, 340, 70, (120, 120, 135), bevel=50, spec=0.8), cx + 120, 760)
        paste(c, rrect(200, 60, 26, (200, 60, 80), bevel=16), cx + 120, 620)
        paste(c, ellipse(120, 120, (90, 90, 100), spec=0.9), cx + 120, 900)
    # long coat (dress-like)
    coat, off = poly([(cx - 130, 560), (cx + 130, 560), (cx + 230, 1400), (cx - 230, 1400)], SAGE, bevel=60, spec=0.4)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    for k in range(4):
        paste(c, ellipse(30, 30, (210, 200, 160), spec=0.9), cx, 640 + k * 150)
    ra = 120 if arm_up else 20
    ls, _ = arm_sprite(320, 66, SAGE_D, -20, SK, 42)
    rs, _ = arm_sprite(320, 66, SAGE_D, ra, SK, 42)
    paste(c, ls, cx - 130, 610)
    paste(c, rs, cx + 130, 610)
    # long neck + head
    paste(c, rrect(70, 120, 30, SK, bevel=16), cx, 520)
    hy = 380
    paste(c, rrect(250, 300, 110, SK, bevel=50), cx, hy)
    # hair bun swept, steel gray
    paste(c, rrect(280, 120, 60, (150, 155, 165), bevel=30), cx, hy - 130)
    paste(c, ellipse(150, 140, (150, 155, 165), bevel=36), cx, hy - 200)
    # wide-brim hat with veil
    paste(c, ellipse(520, 90, (70, 70, 85), bevel=26, spec=0.5), cx, hy - 160)
    paste(c, rrect(220, 160, 40, (70, 70, 85), bevel=34), cx, hy - 230)
    paste(c, rrect(224, 30, 10, (150, 60, 110), bevel=8, spec=0.8), cx, hy - 170)
    # face
    for side in (-1, 1):
        if face == 'cry':
            e = custom(60, 34, lambda dd, s: dd.arc([4 * s, -26 * s, 56 * s, 30 * s], 20, 160, fill=255, width=int(8 * s)), (40, 35, 45), flat_=True)
            paste(c, e, cx + side * 55, hy - 10)
            paste(c, ellipse(26, 46, (120, 180, 255), spec=1.0), cx + side * 58, hy + 40)
        else:
            paste(c, ellipse(46, 46, (40, 35, 45), bevel=8, spec=0.9, shin=60), cx + side * 55, hy - 10)
            glint(c, cx + side * 55 - 8, hy - 18, 6)
            if face in ('cold',):
                lid = custom(56, 26, lambda dd, s: dd.rectangle([0, 0, 999, 999], fill=255), SK, flat_=True)
                paste(c, lid, cx + side * 55, hy - 24)
        paste(c, rrect(70, 14, 7, (90, 95, 100), angle=-side * 10 if face == 'cold' else side * 12, bevel=4), cx + side * 58, hy - 58)
    paste(c, poly([(cx, hy - 10), (cx + 46, hy + 60), (cx, hy + 66)], (185, 195, 182), bevel=10)[0], cx + 18, hy + 30)
    if face == 'smile':
        m = custom(100, 50, lambda dd, s: dd.chord([0, -50 * s, 100 * s, 50 * s], 0, 180, fill=255), (120, 40, 70), flat_=True)
        paste(c, m, cx, hy + 100)
    elif face == 'cry':
        m = custom(90, 40, lambda dd, s: dd.arc([0, 0, 90 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (120, 40, 70), flat_=True)
        paste(c, m, cx, hy + 105)
    else:
        paste(c, rrect(90, 14, 7, (120, 40, 70), bevel=4), cx, hy + 100)
    return c


@lru_cache(maxsize=4)
def gray_cloud_platform():
    W, H = 640, 220
    blobs = [(140, 120, 100), (280, 90, 120), (420, 110, 110), (520, 130, 80)]

    def fn(d, s):
        for (x, y, r) in blobs:
            d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255)
        d.rounded_rectangle([40 * s, 110 * s, 600 * s, 210 * s], 50 * s, fill=255)
    return custom(W, H, fn, (110, 115, 130), bevel=40, spec=0.25, amb=0.7)


@lru_cache(maxsize=8)
def jar(content='cloud', cracked=False, label=None, shake=0):
    W, H = 260, 340
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # inside first
    if content == 'cloud':
        paste(c, transform(drizzle('sad', 0.3), 0.36), W // 2, 200)
    elif content == 'thunder':
        paste(c, transform(drizzle('scared', 0.9), 0.36), W // 2, 190)
        bolt, off = poly([(120, 220), (150, 220), (130, 260), (160, 260), (110, 320), (125, 272), (100, 272)], (255, 225, 60), bevel=6, spec=0.9)
        c.alpha_composite(bolt, (int(off[0]), int(off[1])))
    glass = custom(W, H, lambda d, s: d.rounded_rectangle([20 * s, 60 * s, 240 * s, 330 * s], 50 * s, fill=255), (200, 230, 255), bevel=26, spec=1.0, shin=50, amb=0.9)
    c.alpha_composite(with_alpha_(glass, 0.55))
    paste(c, rrect(200, 56, 16, (90, 95, 110), bevel=14, spec=0.8), W // 2, 48)
    if cracked:
        d = ImageDraw.Draw(c)
        d.line([(70, 110), (95, 150), (80, 185), (110, 230)], fill=(255, 255, 255, 230), width=6)
    if label:
        paste(c, rrect(150, 70, 10, (250, 240, 215), bevel=8, spec=0.2), W // 2, 290)
        f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf', 40)
        d = ImageDraw.Draw(c)
        tw = d.textlength(label, font=f)
        d.text((W / 2 - tw / 2, 266), label, font=f, fill=(150, 60, 110, 255))
    return c


def with_alpha_(spr, a):
    import numpy as np
    arr = np.asarray(spr).copy()
    arr[..., 3] = (arr[..., 3] * a).astype('uint8')
    return Image.fromarray(arr, 'RGBA')


@lru_cache(maxsize=4)
def hat_pond(pond=True):
    W, H = 420, 300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(400, 90, (60, 60, 110), bevel=24), W // 2, 230)
    paste(c, rrect(260, 170, 50, (60, 60, 110), bevel=36), W // 2, 160)
    if pond:
        paste(c, ellipse(250, 60, (90, 170, 230), bevel=18, spec=1.0, shin=40, amb=0.8), W // 2, 82)
        paste(c, ellipse(60, 26, (110, 200, 90), bevel=8), W // 2 + 50, 80)  # lily pad
    return c


@lru_cache(maxsize=4)
def desk_mushroom():
    W, H = 620, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for x in (110, 510):
        paste(c, rrect(40, 300, 18, (150, 110, 70), bevel=12), x, 400)
    paste(c, rrect(560, 70, 20, (200, 150, 95), bevel=20), W // 2, 260)
    paste(c, rrect(50, 130, 22, (250, 240, 220), bevel=14), 360, 170)
    paste(c, ellipse(220, 140, (235, 70, 70), bevel=40, spec=0.6), 360, 110)
    for (x, y) in [(310, 90), (380, 70), (420, 120), (340, 130)]:
        paste(c, ellipse(30, 26, (255, 250, 240), spec=0.4), x, y)
    return c


@lru_cache(maxsize=4)
def cake(soup=False):
    W, H = 520, 420
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(500, 120, (230, 232, 240), bevel=30, spec=0.9), W // 2, 360)
    if not soup:
        paste(c, rrect(380, 220, 40, (255, 190, 210), bevel=40), W // 2, 250)
        paste(c, ellipse(380, 90, (255, 245, 250), bevel=26, spec=0.5), W // 2, 150)
        for k in range(5):
            x = W // 2 - 120 + k * 60
            paste(c, rrect(16, 70, 8, (120, 190, 255), bevel=6), x, 110)
            paste(c, ellipse(16, 26, (255, 190, 60), spec=0.9), x, 66)
    else:
        paste(c, ellipse(440, 200, (250, 250, 255), bevel=40, spec=0.8), W // 2, 300)
        paste(c, ellipse(380, 110, (255, 175, 200), bevel=26, spec=0.9, shin=40), W // 2, 260)
        for k in range(5):
            x = W // 2 - 120 + k * 60
            paste(c, rrect(16, 50, 8, (120, 190, 255), angle=30 * (k - 2), bevel=6), x, 250)
    return c


@lru_cache(maxsize=4)
def umbrella(color):
    W, H = 420, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(16, 300, 8, (60, 60, 70), bevel=6), W // 2, 300)
    can = custom(400, 200, lambda d, s: d.chord([0, 0, 400 * s, 360 * s], 180, 360, fill=255), color, bevel=36, spec=0.7)
    paste(c, can, W // 2, 120)
    return c


@lru_cache(maxsize=2)
def rainbow(w=900):
    def fn(d, s):
        pass
    c = Image.new('RGBA', (w, w // 2 + 40), (0, 0, 0, 0))
    cols = [(255, 90, 90), (255, 165, 70), (255, 225, 80), (110, 210, 110), (90, 170, 255), (160, 110, 230)]
    band = w * 0.045
    for k, col in enumerate(cols):
        r = w / 2 - k * band
        m = mask(w, w // 2 + 40, lambda d, s, r=r: d.arc([(w / 2 - r) * s, (w / 2 + 20 - r) * s, (w / 2 + r) * s, (w / 2 + 20 + r) * s], 180, 360, fill=255, width=int(band * s)))
        c.alpha_composite(shade(m, col, bevel=band * 0.25, spec=0.4, amb=0.75))
    return c


@lru_cache(maxsize=2)
def tower():
    W, H = 700, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(380, 1100, 60, (130, 135, 150), bevel=60, spec=0.3), W // 2, 920)
    for y in range(500, 1450, 120):
        for x in (220, 330, 440):
            paste(c, rrect(60, 30, 8, (110, 115, 128), bevel=6, spec=0.1), x + (40 if (y // 120) % 2 else 0), y)
    roof, off = poly([(120, 400), (350, 40), (580, 400)], (90, 70, 120), bevel=40, spec=0.5)
    c.alpha_composite(roof, (int(off[0]), int(off[1])))
    paste(c, rrect(140, 180, 60, (255, 220, 120), bevel=26, spec=0.6, amb=0.95), W // 2, 600)
    paste(c, rrect(150, 240, 70, (80, 60, 50), bevel=30), W // 2, 1360)
    return c


def rain_streaks(img, t, density=1.0, seed=3, wind=0.15):
    """Output-space rain overlay."""
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    n = int(140 * density)
    for k in range(n):
        x0 = rnd.uniform(-200, 1280); sp = rnd.uniform(1800, 2600); ln = rnd.uniform(40, 90)
        y = (rnd.uniform(0, 1920) + t * sp) % 2100 - 100
        x = x0 + y * wind
        d.line([(x, y), (x + ln * wind, y + ln)], fill=(220, 235, 255, 150), width=3)


def snow(img, t, density=1.0, seed=8):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for k in range(int(110 * density)):
        x0 = rnd.uniform(0, 1080); sp = rnd.uniform(120, 260); r = rnd.uniform(5, 13)
        y = (rnd.uniform(0, 1920) + t * sp) % 2000 - 40
        x = x0 + 40 * math.sin(t * 1.5 + k)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 235))


@lru_cache(maxsize=2)
def magnifier():
    W, H = 260, 360
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(36, 170, 18, (120, 70, 40), angle=-20, bevel=12), 170, 270)
    ring = custom(200, 200, lambda d, s: d.ellipse([8 * s, 8 * s, 192 * s, 192 * s], outline=255, width=int(22 * s)), (200, 170, 60), bevel=10, spec=0.9)
    paste(c, ring, 110, 110)
    glass = custom(160, 160, lambda d, s: d.ellipse([0, 0, 160 * s, 160 * s], fill=255), (200, 235, 255), bevel=30, spec=1.0, amb=0.95)
    c.alpha_composite(with_alpha_(glass, 0.45), (30, 30))
    return c


@lru_cache(maxsize=2)
def puddle():
    return ellipse(220, 70, (110, 175, 235), bevel=18, spec=1.0, shin=40, amb=0.85)


@lru_cache(maxsize=2)
def rock():
    return rrect(620, 260, 110, (150, 140, 130), bevel=60, spec=0.2)
