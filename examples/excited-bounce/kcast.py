"""Excited-bounce story cast: Kai (green knit hat with red stripe and white pompom, red sweater with a white zigzag,
orange sneakers), Gumdrop the tiny glossy pink-red bouncy ball with a yellow star, Mister Stickler (very tall, gray suit
covered in tape strips, hair taped flat, thin mustache, tape bow tie, tape roll as big as a tractor tire), props."""
from icelib import *
from tr_cast import cupcake
from ys_cast import FONT
from fl_cast import eyes, mouth, nico_face

K_SKIN = (238, 190, 150)
K_HAIR = (80, 50, 34)
HAT = (60, 170, 90)
HAT_D = (40, 130, 70)
SWEAT = (225, 60, 64)
SWEAT_D = (180, 40, 50)
K_PANTS = (60, 90, 160)
SHOE = (255, 140, 40)
SOCK = (255, 220, 70)
BALL = (255, 72, 112)
BALL_D = (210, 40, 80)
TAPE = (236, 222, 170)
TAPE_D = (200, 182, 120)
ST_SKIN = (240, 214, 190)
ST_SUIT = (128, 134, 152)
ST_SUIT_D = (96, 100, 118)
ST_HAIR = (40, 36, 40)


def redden(img, q):
    if q <= 0:
        return img
    a = np.asarray(img).astype(np.float32).copy()
    a[..., 0] = a[..., 0] * (1 - 0.5 * q) + 255 * 0.5 * q
    a[..., 1] *= (1 - 0.35 * q)
    a[..., 2] *= (1 - 0.35 * q)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


@lru_cache(maxsize=8)
def tape_strip(ln=300, wd=70, ang=0):
    return rrect(ln, wd, 10, TAPE, angle=ang, bevel=10, spec=0.6)


@lru_cache(maxsize=4)
def tape_x(sz=300):
    c = Image.new('RGBA', (sz + 80, sz + 80), (0, 0, 0, 0))
    for a in (35, -35):
        paste(c, tape_strip(sz, int(sz * 0.24), a), (sz + 80) // 2, (sz + 80) // 2)
    return c


@lru_cache(maxsize=4)
def tape_roll(r=600):
    """Giant roll of tape, seen from the side (a donut), centre = middle."""
    c = Image.new('RGBA', (r + 20, r + 20), (0, 0, 0, 0))
    cc = (r + 20) // 2
    paste(c, ellipse(r, r, TAPE, bevel=r * 0.12, spec=0.9, shin=40), cc, cc)
    for k in range(3):
        rr = r * (0.86 - k * 0.1)
        paste(c, custom(rr, rr, lambda d, s, rr=rr: d.ellipse([0, 0, rr * s, rr * s], outline=255, width=int(6 * s)), TAPE_D, flat_=True), cc, cc)
    paste(c, ellipse(r * 0.42, r * 0.42, (190, 150, 100), bevel=r * 0.05, spec=0.4), cc, cc)
    paste(c, ellipse(r * 0.3, r * 0.3, (60, 50, 50), bevel=r * 0.03), cc, cc)
    return c


@lru_cache(maxsize=4)
def shoes_spr(taped=False):
    c = Image.new('RGBA', (420, 160), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(170, 100, 44, SHOE, bevel=26, spec=0.8), 210 + sd * 100, 90)
        paste(c, rrect(176, 26, 12, (255, 255, 255), bevel=8), 210 + sd * 100, 136)
    if taped:
        paste(c, tape_strip(420, 60), 210, 110)
    return c


# ------------------------------------------------------------------ Kai
@lru_cache(maxsize=48)
def kai_head(face='happy'):
    W_, H_ = 900, 940
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    for sd in (-1, 1):
        paste(c, ellipse(76, 92, K_SKIN), cx + sd * 200, cy + 24)
    paste(c, rrect(396, 356, 140, K_SKIN, bevel=60), cx, cy)
    for dx, dy, r in ((-170, -120, 110), (170, -120, 110), (-90, -150, 100), (90, -150, 100)):
        paste(c, ellipse(r, r * 0.9, K_HAIR, bevel=28, spec=0.5), cx + dx, cy + dy)
    # knit hat
    dome = custom(460, 300, lambda d, s: d.chord([0, 0, 460 * s, 560 * s], 180, 360, fill=255), HAT, bevel=70, spec=0.4)
    paste(c, dome, cx, cy - 250)
    paste(c, rrect(470, 70, 34, SWEAT, bevel=22, spec=0.5), cx, cy - 175)
    paste(c, rrect(490, 90, 44, HAT_D, bevel=30, spec=0.3), cx, cy - 115)
    for k in range(7):
        paste(c, rrect(18, 70, 9, mixc(HAT_D, (0, 0, 0), 0.15), bevel=5), cx - 210 + k * 70, cy - 115)
    paste(c, ellipse(150, 150, (255, 255, 255), bevel=50, spec=0.3), cx, cy - 410)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(54, 40, mixc(K_SKIN, (160, 80, 60), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=110), (240, 100, 110), flat_=True), cx + sd * 140, cy + 74)
    return c


@lru_cache(maxsize=48)
def kai_body(arms=(8, 8), shoes=True):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(120, 220, 44, K_PANTS, bevel=30), cx + sd * 66, 610)
        if shoes:
            paste(c, rrect(170, 100, 44, SHOE, bevel=26, spec=0.8), cx + sd * 78, 724)
            paste(c, rrect(176, 26, 12, (255, 255, 255), bevel=8), cx + sd * 78, 770)
        else:
            paste(c, rrect(140, 110, 50, SOCK, bevel=30, spec=0.4), cx + sd * 70, 724)
            for y in (700, 740):
                paste(c, rrect(140, 16, 8, (255, 120, 60), bevel=4), cx + sd * 70, y)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, SWEAT_D, sd * a, K_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(350, 360, 120, SWEAT, bevel=70, spec=0.55), cx, 420)
    zz = [(cx - 160 + k * 40, 420 + (30 if k % 2 else -30)) for k in range(9)]
    paste(c, custom(340, 90, lambda d, s: d.line([((x - cx + 170) * s, (y - 375) * s) for x, y in zz], fill=255, width=int(22 * s), joint='curve'), (255, 255, 255), bevel=6), cx, 420)
    paste(c, rrect(220, 60, 30, SWEAT_D, bevel=20, spec=0.4), cx, 252)
    return c


@lru_cache(maxsize=96)
def kai(face='happy', arms=(8, 8), tilt=0.0, shoes=True):
    body = kai_body(tuple(int(a) for a in arms), shoes)
    head = kai_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1700
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 900)
    return c


KAI_FACE = 900


# ------------------------------------------------------------------ Gumdrop the ball
@lru_cache(maxsize=48)
def gumdrop(mood='happy', flap=0):
    """Bottom centre = ball bottom."""
    W_, H_ = 560, 560
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, H_ - 250
    for sd in (-1, 1):   # tiny arms
        paste(c, ellipse(64, 130, BALL_D, angle=sd * (40 + flap), bevel=20, spec=0.6), cx + sd * 235, cy + 60 - flap)
    paste(c, ellipse(470, 470, BALL, bevel=120, spec=1.0, shin=60), cx, cy)
    paste(c, ellipse(150, 40, BALL_D, bevel=12, spec=0.4), cx, cy + 228)
    star = star_spr((255, 230, 80))
    paste(c, star.resize((110, 110), Image.LANCZOS), cx + 150, cy - 130)
    paste(c, ellipse(120, 70, (255, 255, 255), angle=-30, bevel=20, spec=0.2), cx - 120, cy - 150)
    e = {'cheer': 'cheer', 'laugh': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx, cy - 30, 80, 92, e)
    m = {'cheer': 'cheer', 'laugh': 'cheer', 'flat': 'sad', 'talk': 'shock'}.get(mood, mood)
    mouth(c, cx, cy + 80, 100, m)
    for sd in (-1, 1):
        paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=150), (255, 170, 190), flat_=True), cx + sd * 125, cy + 40)
    return c


# ------------------------------------------------------------------ Mister Stickler
SW_, SH_ = 1000, 2100


@lru_cache(maxsize=64)
def stickler(face='frown', arms=(12, 12), roll=False, point=False, shoes=True, notape=False):
    c = Image.new('RGBA', (SW_, SH_), (0, 0, 0, 0))
    cx, by = SW_ // 2, SH_
    for sd in (-1, 1):   # long legs
        paste(c, rrect(120, 560, 50, ST_SUIT_D, bevel=30), cx + sd * 90, by - 330)
        if shoes:
            paste(c, rrect(200, 90, 40, (40, 36, 40), bevel=24, spec=0.9), cx + sd * 110, by - 45)
            if not notape:
                paste(c, tape_strip(220, 50), cx + sd * 110, by - 40)
        else:
            paste(c, rrect(160, 100, 46, (230, 80, 80), bevel=26, spec=0.4), cx + sd * 100, by - 50)
    for sd, a in ((-1, arms[0]), (1, 120 if point else arms[1])):
        sp, _ = arm_sprite(330, 100, ST_SUIT_D, sd * a, ST_SKIN, 52)
        paste(c, sp, cx + sd * 190, by - 1120)
    m = mask(520, 640, lambda d, s: d.polygon([(40 * s, 0), (480 * s, 0), (440 * s, 640 * s), (80 * s, 640 * s)], fill=255))
    paste(c, shade(m, ST_SUIT, bevel=80, spec=0.6, shin=40), cx, by - 880)
    paste(c, poly([(0, 0), (120, 0), (60, 300)], (250, 250, 250), bevel=10)[0], cx, by - 1050)
    for sd in (-1, 1):
        paste(c, poly([(0, 0), (90, 0), (90 * (sd < 0), 300)], ST_SUIT_D, bevel=20, spec=0.5)[0], cx + sd * 90, by - 1040)
    for (dx, dy, a) in ((-150, -800, 30), (140, -700, -25), (-100, -640, -15), (160, -900, 40)):
        if not notape:
            paste(c, tape_strip(200, 56, a), cx + dx, by + dy)
    # tape bow tie
    paste(c, tape_strip(200, 70, 20), cx - 50, by - 1180)
    paste(c, tape_strip(200, 70, -20), cx + 50, by - 1180)
    paste(c, ellipse(70, 70, TAPE_D, bevel=20, spec=0.6), cx, by - 1180)
    hy = by - 1440
    paste(c, rrect(380, 430, 150, ST_SKIN, bevel=64, spec=0.4), cx, hy)
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, ST_SKIN), cx + sd * 196, hy + 20)
    paste(c, custom(400, 200, lambda d, s: d.chord([0, 0, 400 * s, 400 * s], 180, 360, fill=255), ST_HAIR, bevel=40, spec=1.0, shin=80), cx, hy - 140)
    if not notape:
        paste(c, tape_strip(320, 70, -8), cx, hy - 175)
    ey = hy - 20
    e = {'frown': 'stern', 'talk': 'stern', 'smile': 'happy', 'giggle': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock'}.get(face, face)
    eyes(c, cx, ey, 82, 80, e)
    if face in ('frown', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(110, 22, 11, ST_HAIR, angle=sd * 16, bevel=6), cx + sd * 84, ey - 70)
    paste(c, ellipse(52, 70, mixc(ST_SKIN, (200, 140, 120), 0.5), bevel=14, spec=0.5), cx, hy + 54)
    my = hy + 150
    if face == 'frown':
        paste(c, rrect(120, 18, 9, (110, 70, 80), bevel=4), cx, my + 10)
    elif face in ('talk', 'shock'):
        paste(c, ellipse(66, 66, MOUTH, bevel=8), cx, my + 10)
    elif face == 'giggle':
        mouth(c, cx, my, 110, 'cheer')
    elif face == 'cry':
        mouth(c, cx, my, 110, 'sad')
    else:
        mouth(c, cx, my, 110, 'soft')
    # thin mustache
    for sd in (-1, 1):
        paste(c, rrect(100, 24, 12, ST_HAIR, angle=-sd * 10, bevel=8, spec=0.8), cx + sd * 50, hy + 102)
    if face in ('cry', 'soft'):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 100, ey + 70)
    if roll:
        paste(c, tape_roll(560), cx + 330, by - 860)
    return c


ST_HEAD = 1440


# ------------------------------------------------------------------ props
@lru_cache(maxsize=4)
def xmas_tree(lit=True):
    """Big town Christmas tree, bottom centre = trunk bottom."""
    c = Image.new('RGBA', (1200, 1900), (0, 0, 0, 0))
    paste(c, rrect(160, 260, 30, (130, 80, 50), bevel=30), 600, 1760)
    for k, (wd, y) in enumerate(((1100, 1640), (900, 1260), (680, 880), (460, 520))):
        tri, _ = poly([(0, 520), (wd / 2, 0), (wd, 520)], (40, 150, 80) if k % 2 == 0 else (50, 165, 90), bevel=80, spec=0.4)
        paste(c, tri, 600, y - 180)
    rnd = random.Random(7)
    cols = ((255, 70, 80), (255, 210, 60), (80, 170, 255), (255, 140, 220))
    for k in range(26):
        lev = rnd.random()
        y = 400 + lev * 1250
        half = 120 + lev * 420
        x = 600 + rnd.uniform(-half * 0.8, half * 0.8)
        paste(c, ellipse(60, 60, cols[k % 4], bevel=16, spec=1.0, shin=60), x, y)
    return c


TREE_TOP = 1830   # from trunk bottom to top tip (at s=1)


@lru_cache(maxsize=1)
def bingo_card():
    c = Image.new('RGBA', (460, 560), (0, 0, 0, 0))
    paste(c, rrect(440, 540, 30, (255, 255, 255), bevel=20, spec=0.3), 230, 280)
    paste(c, rrect(440, 110, 30, (60, 140, 240), bevel=20, spec=0.6), 230, 65)
    f = ImageFont.truetype(FONT, 80)
    m = Image.new('RGBA', (440, 110), (0, 0, 0, 0))
    ImageDraw.Draw(m).text((95, 8), 'BINGO', font=f, fill=(255, 255, 255))
    paste(c, m, 230, 70)
    for i in range(4):
        for j in range(4):
            col = (255, 90, 120) if i == j else (230, 234, 245)
            paste(c, ellipse(70, 70, col, bevel=14, spec=0.5), 80 + j * 100, 190 + i * 100)
    return c


@lru_cache(maxsize=1)
def squirrel():
    c = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    paste(c, ellipse(170, 300, (190, 110, 60), angle=-20, bevel=50, spec=0.4), 250, 170)
    paste(c, ellipse(160, 190, (170, 96, 50), bevel=40, spec=0.5), 140, 250)
    paste(c, ellipse(120, 110, (170, 96, 50), bevel=30, spec=0.5), 110, 140)
    paste(c, ellipse(40, 50, (150, 80, 40), bevel=10), 90, 80)
    eyes(c, 110, 140, 40, 34, 'happy')
    return c


@lru_cache(maxsize=1)
def sale_sign():
    c = Image.new('RGBA', (520, 330), (0, 0, 0, 0))
    paste(c, rrect(500, 300, 30, (255, 230, 70), bevel=20, spec=0.5), 260, 160)
    f = ImageFont.truetype(FONT, 76)
    m = Image.new('RGBA', (500, 260), (0, 0, 0, 0))
    ImageDraw.Draw(m).text((40, 20), 'SOCK', font=f, fill=(220, 50, 60))
    ImageDraw.Draw(m).text((40, 120), 'SALE!', font=f, fill=(220, 50, 60))
    paste(c, m, 260, 160)
    return c


@lru_cache(maxsize=2)
def sock_spr(col=(255, 120, 160)):
    c = Image.new('RGBA', (180, 240), (0, 0, 0, 0))
    paste(c, rrect(80, 170, 36, col, bevel=20, spec=0.4), 70, 95)
    paste(c, rrect(150, 80, 38, col, bevel=20, spec=0.4), 100, 195)
    paste(c, rrect(86, 30, 12, (255, 255, 255), bevel=6), 70, 30)
    return c


@lru_cache(maxsize=1)
def party_hat(squashed=True):
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    pts = [(0, 200), (150, 60), (280, 220)] if squashed else [(40, 280), (150, 0), (260, 280)]
    paste(c, poly(pts, (90, 180, 255), bevel=30, spec=0.6)[0], 150, 170)
    for k in range(3):
        paste(c, ellipse(40, 40, (255, 220, 70), bevel=10, spec=0.8), 100 + k * 50, 170 + (k % 2) * 20)
    paste(c, ellipse(60, 60, (255, 90, 120), bevel=16, spec=0.8), 150, 70)
    return c


@lru_cache(maxsize=1)
def candle_cupcake():
    c = Image.new('RGBA', (260, 420), (0, 0, 0, 0))
    paste(c, cupcake(), 130, 290)
    paste(c, rrect(26, 120, 10, (255, 120, 170), bevel=8, spec=0.6), 130, 120)
    paste(c, ellipse(40, 66, (255, 200, 60), bevel=14, spec=1.0), 130, 40)
    return c


@lru_cache(maxsize=1)
def bouncy_castle():
    c = Image.new('RGBA', (1300, 1100), (0, 0, 0, 0))
    paste(c, rrect(1200, 300, 120, (255, 90, 120), bevel=90, spec=0.8), 650, 940)
    paste(c, rrect(1000, 520, 80, (255, 210, 70), bevel=80, spec=0.8), 650, 620)
    for x in (140, 650, 1160):
        paste(c, rrect(200, 700, 100, (80, 170, 255), bevel=80, spec=0.8), x, 560)
        paste(c, ellipse(240, 160, (255, 90, 120), bevel=50, spec=0.8), x, 210)
    paste(c, custom(360, 300, lambda d, s: d.chord([0, 0, 360 * s, 600 * s], 180, 360, fill=255), (40, 60, 120), bevel=30), 650, 760)
    return c


@lru_cache(maxsize=1)
def cat_spr():
    c = Image.new('RGBA', (420, 360), (0, 0, 0, 0))
    paste(c, ellipse(320, 200, (255, 170, 80), bevel=50, spec=0.5), 220, 260)
    paste(c, ellipse(200, 180, (255, 170, 80), bevel=50, spec=0.5), 110, 170)
    for sd in (-1, 1):
        paste(c, poly([(0, 80), (40, 0), (80, 80)], (255, 170, 80), bevel=16)[0], 110 + sd * 60, 85)
    eyes(c, 110, 170, 50, 44, 'shock')
    paste(c, rrect(60, 140, 28, (255, 150, 60), angle=-30, bevel=20), 380, 200)
    paste(c, tape_strip(420, 60, 0), 220, 300)
    return c


@lru_cache(maxsize=1)
def taped_chair():
    c = Image.new('RGBA', (420, 620), (0, 0, 0, 0))
    paste(c, rrect(320, 300, 30, (170, 110, 70), bevel=30, spec=0.4), 210, 170)
    paste(c, rrect(380, 70, 20, (190, 130, 80), bevel=20, spec=0.5), 210, 350)
    for x in (60, 360):
        paste(c, rrect(40, 240, 16, (150, 95, 60), bevel=12), x, 490)
    paste(c, tape_x(300), 210, 170)
    for x in (60, 360):
        paste(c, tape_strip(140, 50), x, 590)
    return c


@lru_cache(maxsize=1)
def taped_cup():
    c = Image.new('RGBA', (260, 260), (0, 0, 0, 0))
    paste(c, custom(100, 130, lambda d, s: d.ellipse([0, 0, 100 * s, 130 * s], outline=255, width=int(24 * s)), (120, 180, 240), bevel=10), 190, 120)
    paste(c, rrect(160, 180, 30, (150, 200, 250), bevel=30, spec=0.9), 110, 140)
    paste(c, tape_x(170), 110, 140)
    return c


@lru_cache(maxsize=1)
def room_bg():
    img = sky_grad((150, 160, 180), (186, 192, 206))
    for x in range(0, W + 200, 260):
        paste(img, rrect(30, 2400, 10, (160, 168, 186), bevel=6), x, 1500)
    paste(img, rrect(W + 200, 520, 0, (140, 110, 90), bevel=30, spec=0.3), W / 2, 2990)
    paste(img, rrect(700, 60, 20, (150, 100, 70), bevel=20, spec=0.5), 810, 1500)   # the shelf
    # window with snowy night
    paste(img, rrect(520, 620, 40, (240, 240, 245), bevel=30), 1260, 1000)
    paste(img, rrect(440, 540, 30, (40, 60, 120), bevel=20), 1260, 1000)
    for k, (dx, dy) in enumerate(((-120, -150), (60, -60), (-40, 120), (140, 180), (100, -200))):
        paste(img, ellipse(30, 30, (255, 255, 255), bevel=8), 1260 + dx, 1000 + dy)
    for (x, y, a) in ((300, 900, 20), (500, 1300, -30), (1100, 1800, 15), (300, 2000, -10)):
        paste(img, tape_strip(260, 60, a), x, y)
    return img


@lru_cache(maxsize=1)
def sleigh_bells():
    c = Image.new('RGBA', (420, 200), (0, 0, 0, 0))
    paste(c, rrect(400, 40, 20, (200, 50, 60), bevel=14, spec=0.6), 210, 60)
    for k in range(4):
        paste(c, ellipse(80, 80, (255, 205, 60), bevel=24, spec=1.0, shin=60), 60 + k * 100, 120)
    return c


@lru_cache(maxsize=1)
def chimney_house():
    c = Image.new('RGBA', (1100, 1300), (0, 0, 0, 0))
    paste(c, rrect(200, 420, 20, (180, 70, 60), bevel=30, spec=0.4), 760, 330)
    paste(c, rrect(240, 70, 20, (250, 250, 255), bevel=20), 760, 130)
    paste(c, poly([(0, 420), (520, 0), (1040, 420)], (80, 70, 110), bevel=50, spec=0.4)[0], 550, 470)
    paste(c, rrect(940, 600, 40, (230, 200, 150), bevel=50, spec=0.3), 550, 970)
    paste(c, rrect(220, 340, 30, (130, 80, 60), bevel=24), 550, 1100)
    for sd in (-1, 1):
        paste(c, rrect(200, 180, 20, (255, 220, 120), bevel=16, spec=0.8), 550 + sd * 300, 930)
    paste(c, rrect(1000, 70, 30, (250, 250, 255), bevel=24), 550, 290 + 380)
    return c
