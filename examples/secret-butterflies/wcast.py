"""Secret-butterfly story cast: Ava (long black hair, yellow headband, orange coat with big buttons, blue jeans, yellow
boots), Nib the tiniest envelope with a red heart seal, Madame Netty (very tall, long teal dress, wide plum hat with a
short net veil, giant butterfly net), butterflies, jars and props."""
from bcast import *
from fl_cast import teddy

A_SKIN = (232, 180, 140)
A_HAIR = (46, 34, 40)
A_HAIR_L = (80, 62, 72)
BAND = (255, 206, 40)
COAT = (255, 128, 50)
COAT_D = (215, 96, 36)
BTN = (255, 236, 170)
A_PANTS = (60, 110, 200)
A_BOOT = (255, 200, 40)
PAPER = (252, 246, 232)
PAPER_D = (226, 214, 190)
HEART = (230, 50, 70)
T_SKIN = (238, 206, 186)
T_DRESS = (30, 140, 140)
T_DRESS_D = (20, 106, 108)
T_HAT = (110, 50, 110)
T_HAIR = (200, 200, 215)
BF_COLS = [(255, 120, 170), (90, 190, 255), (255, 200, 50), (150, 110, 240), (110, 220, 140), (255, 150, 60)]


# ------------------------------------------------------------------ Ava
@lru_cache(maxsize=48)
def ava_head(face='happy', red=0):
    W_, H_ = 900, 1100
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, A_SKIN, bevel=20), cx + sd * 200, cy + 10)
    skin = mixc(A_SKIN, (240, 80, 80), 0.35) if red else A_SKIN
    paste(c, rrect(396, 356, 140, skin, bevel=60), cx, cy)
    # bangs
    paste(c, custom(450, 230, lambda d, s: d.chord([0, 0, 450 * s, 420 * s], 180, 360, fill=255), A_HAIR, bevel=60, spec=0.7, shin=50), cx, cy - 150)
    paste(c, ellipse(150, 50, A_HAIR_L, angle=-12, bevel=20, spec=0.8), cx - 90, cy - 220)
    # headband
    paste(c, custom(470, 120, lambda d, s: d.arc([0, 0, 470 * s, 300 * s], 195, 345, fill=255, width=int(40 * s)), BAND, bevel=14, spec=0.9), cx, cy - 230)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(46, 36, mixc(A_SKIN, (170, 90, 70), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=150 if red else 120), (255, 100, 110), flat_=True), cx + sd * 135, cy + 74)
    return c


@lru_cache(maxsize=48)
def ava_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(110, 220, 44, A_PANTS, bevel=30), cx + sd * 66, 610)
        paste(c, rrect(150, 130, 40, A_BOOT, bevel=26, spec=0.9), cx + sd * 78, 735)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, COAT_D, sd * a, A_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(340, 420, 90, COAT, bevel=70, spec=0.55), cx, 460)
    paste(c, rrect(14, 380, 7, COAT_D, bevel=6), cx, 470)
    for y in (360, 470, 580):
        paste(c, ellipse(50, 50, BTN, bevel=14, spec=1.0), cx + 50, y)
    paste(c, rrect(120, 80, 30, COAT_D, bevel=20), cx - 90, 560)
    return c


@lru_cache(maxsize=96)
def ava(face='happy', arms=(8, 8), tilt=0.0, red=0):
    body = ava_body(tuple(int(a) for a in arms))
    head = ava_head(face, red)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1800
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    # long hair hangs behind the head and shoulders
    paste(c, rrect(500, 560, 190, A_HAIR, bevel=60, spec=0.5, shin=40), W_ // 2, H_ - 820 + 150)
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 820)
    return c


AVA_FACE = 640


# ------------------------------------------------------------------ Nib the envelope
@lru_cache(maxsize=48)
def nib(mood='happy', flap=0, arms=0):
    """flap: 0 closed, 1 open. Bottom centre = envelope bottom."""
    W_, H_ = 640, 760
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 20
    for sd in (-1, 1):
        paste(c, ellipse(50, 120, PAPER_D, angle=sd * (40 + arms), bevel=18, spec=0.5), cx + sd * 240, by - 170 - arms)
        paste(c, rrect(36, 70, 16, PAPER_D, bevel=10), cx + sd * 70, by + 5)
    if flap:
        sp, _ = poly([(0, 200), (210, 0), (420, 200)], PAPER_D, bevel=20, spec=0.4)
        paste(c, sp, cx, by - 400)
    paste(c, rrect(440, 300, 40, PAPER, bevel=40, spec=0.5), cx, by - 160)
    d = ImageDraw.Draw(c)
    x0, x1, yt = cx - 210, cx + 210, by - 300
    d.line([(x0, by - 20), (cx, by - 160), (x1, by - 20)], fill=(210, 196, 170, 255), width=8)
    if not flap:
        sp, _ = poly([(0, 0), (220, 170), (440, 0)], mixc(PAPER, PAPER_D, 0.3), bevel=20, spec=0.5)
        paste(c, sp, cx, yt + 85)
        # heart seal
        paste(c, ellipse(56, 56, HEART, bevel=14, spec=0.9), cx - 20, yt + 150)
        paste(c, ellipse(56, 56, HEART, bevel=14, spec=0.9), cx + 20, yt + 150)
        sp, _ = poly([(0, 0), (48, 50), (96, 0)], HEART, bevel=10, spec=0.8)
        paste(c, sp, cx, yt + 182)
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx, by - 140, 70, 60, e)
    mouth(c, cx, by - 70, 70, {'flat': 'sad', 'talk': 'shock'}.get(mood, mood))
    return c


# ------------------------------------------------------------------ Madame Netty
TW_, TH_ = 1000, 2400


@lru_cache(maxsize=64)
def netty(face='frown', arms=(12, 12), net='hold', point=False, hat=True):
    """net: 'hold' (upright in right hand), 'swing' (forward, hoop out), None."""
    c = Image.new('RGBA', (TW_, TH_), (0, 0, 0, 0))
    cx, by = TW_ // 2, TH_
    for sd in (-1, 1):
        paste(c, rrect(200, 80, 36, (40, 40, 60), bevel=22, spec=0.9), cx + sd * 100, by - 40)
    ar = (arms[0], 110 if point or net == 'swing' else arms[1])
    for sd, a in ((-1, ar[0]), (1, ar[1])):
        sp, _ = arm_sprite(330, 90, T_DRESS_D, sd * a, T_SKIN, 50)
        paste(c, sp, cx + sd * 170, by - 1150)
    m = mask(600, 1100, lambda d, s: d.polygon([(200 * s, 0), (400 * s, 0), (600 * s, 1100 * s), (0, 1100 * s)], fill=255))
    paste(c, shade(m, T_DRESS, bevel=80, spec=0.6, shin=40), cx, by - 620)
    paste(c, rrect(600, 70, 30, T_DRESS_D, bevel=20), cx, by - 100)
    # little butterfly brooch
    for sd in (-1, 1):
        paste(c, ellipse(60, 46, (255, 200, 60), angle=sd * 25, bevel=12, spec=1.0), cx + sd * 30, by - 1060)
    hy = by - 1430
    paste(c, rrect(150, 120, 50, T_SKIN, bevel=30), cx, hy + 190)
    # silver hair puffs on the sides
    for sd in (-1, 1):
        paste(c, ellipse(150, 200, T_HAIR, bevel=50, spec=0.6), cx + sd * 190, hy - 20)
    paste(c, rrect(360, 410, 150, T_SKIN, bevel=64, spec=0.4), cx, hy)
    ey = hy - 10
    e = {'frown': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock', 'pale': 'shock'}.get(face, face)
    eyes(c, cx, ey, 78, 76, e)
    if face in ('frown', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(120, 28, 14, (120, 120, 140), angle=sd * 18, bevel=8), cx + sd * 80, ey - 70)
    paste(c, ellipse(56, 74, mixc(T_SKIN, (210, 140, 120), 0.5), bevel=14, spec=0.5), cx, hy + 54)
    my = hy + 140
    if face in ('talk', 'shock', 'pale'):
        paste(c, ellipse(70, 70, MOUTH, bevel=8), cx, my + 10)
    elif face == 'laugh':
        mouth(c, cx, my, 120, 'cheer')
    elif face == 'cry':
        mouth(c, cx, my, 100, 'sad')
    elif face in ('smile', 'soft'):
        mouth(c, cx, my, 100, 'soft' if face == 'soft' else 'happy')
    else:
        paste(c, rrect(100, 18, 9, (150, 60, 90), bevel=4), cx, my + 10)
    for sd in (-1, 1):
        paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=110), (255, 110, 130), flat_=True), cx + sd * 120, hy + 80)
    if face in ('cry', 'soft'):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 100, ey + 70)
    if hat:
        paste(c, veil_hat(), cx, hy - 300)
    return c


NETTY_HEAD = 1430


@lru_cache(maxsize=1)
def veil_hat():
    c = Image.new('RGBA', (700, 420), (0, 0, 0, 0))
    cx = 350
    paste(c, ellipse(680, 120, T_HAT, bevel=40, spec=0.6), cx, 240)
    paste(c, rrect(360, 220, 80, T_HAT, bevel=60, spec=0.7), cx, 150)
    paste(c, rrect(370, 46, 20, (255, 200, 60), bevel=14, spec=0.9), cx, 220)
    # short net veil hanging from the brim to the eyebrows (keeps the eyes visible)
    d = ImageDraw.Draw(c)
    for k in range(-6, 7):
        d.line([(cx + k * 40, 290), (cx + k * 40, 380)], fill=(60, 30, 60, 150), width=4)
    for y in (310, 345, 380):
        d.line([(cx - 240, y), (cx + 240, y)], fill=(60, 30, 60, 150), width=4)
    return c


@lru_cache(maxsize=1)
def big_net():
    """Giant butterfly net, hoop up, centre anchored: about 1500 tall."""
    c = Image.new('RGBA', (900, 1600), (0, 0, 0, 0))
    paste(c, rrect(34, 1000, 16, (150, 100, 60), bevel=12, spec=0.6), 450, 1080)
    d = ImageDraw.Draw(c)
    # mesh bag
    bag = [(170, 300), (730, 300), (620, 620), (450, 720), (280, 620)]
    d.polygon(bag, fill=(240, 250, 255, 70))
    for k in range(9):
        x = 170 + k * 70
        d.line([(x, 300), (450 + (x - 450) * 0.3, 700)], fill=(230, 240, 250, 170), width=5)
    for y in (380, 470, 560, 650):
        f = (y - 300) / 420
        d.line([(170 + 120 * f, y), (730 - 120 * f, y)], fill=(230, 240, 250, 170), width=5)
    paste(c, custom(600, 170, lambda dd, s: dd.ellipse([0, 0, 600 * s, 170 * s], outline=255, width=int(30 * s)), (190, 190, 205), bevel=10, spec=1.0), 450, 300)
    return c


# ------------------------------------------------------------------ butterflies
@lru_cache(maxsize=256)
def bfly_spr(ci, f, glasses=False):
    """f: wing opening 0..4 (quantised flap)."""
    col = BF_COLS[ci % len(BF_COLS)]
    c = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    cx, cy = 150, 130
    q = 0.3 + 0.7 * f / 4
    for sd in (-1, 1):
        up = ellipse(int(120 * q) + 10, 130, col, angle=sd * -25, bevel=24, spec=0.8)
        paste(c, up, cx + sd * (20 + 50 * q), cy - 40)
        lo = ellipse(int(90 * q) + 8, 90, mixc(col, (255, 255, 255), 0.35), angle=sd * 25, bevel=20, spec=0.8)
        paste(c, lo, cx + sd * (16 + 36 * q), cy + 40)
        paste(c, ellipse(max(8, int(34 * q)), 34, (255, 255, 255), bevel=8, spec=1.0), cx + sd * (20 + 50 * q), cy - 50)
    paste(c, rrect(34, 150, 17, (60, 40, 60), bevel=12, spec=0.8), cx, cy)
    paste(c, ellipse(50, 50, (60, 40, 60), bevel=12, spec=0.8), cx, cy - 80)
    d = ImageDraw.Draw(c)
    for sd in (-1, 1):
        d.line([(cx + sd * 8, cy - 100), (cx + sd * 34, cy - 128)], fill=(60, 40, 60, 255), width=5)
        d.ellipse([cx + sd * 34 - 7, cy - 135, cx + sd * 34 + 7, cy - 121], fill=(60, 40, 60, 255))
    for sd in (-1, 1):
        d.ellipse([cx + sd * 11 - 6, cy - 88, cx + sd * 11 + 6, cy - 76], fill=(255, 255, 255, 255))
    if glasses:
        for sd in (-1, 1):
            d.ellipse([cx + sd * 13 - 13, cy - 95, cx + sd * 13 + 13, cy - 69], outline=(255, 230, 120, 255), width=4)
    return c


def bfly(w, t, x, y, s=1.0, ci=0, seed=0, glasses=False, speed=9.0, ang=0.0):
    f = int(round(2 + 2 * math.sin(t * speed + seed * 1.7)))
    put(w, bfly_spr(ci, max(0, min(4, f)), glasses), x, y, s=s, ang=ang, shadow=False, anchor='c')


def swarm(w, t, n=12, seed=0, x0=80, x1=1540, ylo=500, yhi=2300, s=0.6, drift=60):
    rnd = random.Random(seed)
    for k in range(n):
        bx, by = rnd.uniform(x0, x1), rnd.uniform(ylo, yhi)
        ph = rnd.uniform(0, 6.3)
        x = bx + drift * 2 * math.sin(t * 0.9 + ph)
        y = by + drift * math.sin(t * 1.4 + ph * 2)
        bfly(w, t, x, y, s * rnd.uniform(0.8, 1.2), ci=k, seed=k + seed)


# ------------------------------------------------------------------ props
@lru_cache(maxsize=16)
def jar_spr(full=True, ci=0, lid=True):
    c = Image.new('RGBA', (260, 340), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 60, 240, 330], radius=50, fill=(200, 235, 255, 90), outline=(220, 245, 255, 230), width=7)
    d.rounded_rectangle([50, 90, 80, 290], radius=14, fill=(255, 255, 255, 120))
    if full:
        paste(c, bfly_spr(ci, 1).resize((150, 130)), 140, 210)
    if lid:
        paste(c, rrect(230, 60, 20, (210, 160, 60), bevel=16, spec=0.8), 130, 45)
    return c


def jar(w, x, yb, s=1.0, full=True, ci=0, lid=True):
    put(w, jar_spr(full, ci, lid), x, yb, s=s, shadow=False)


@lru_cache(maxsize=1)
def cookie_jar():
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([30, 60, 270, 290], radius=60, fill=(200, 235, 255, 110), outline=(220, 245, 255, 230), width=7)
    paste(c, rrect(220, 50, 20, (230, 110, 80), bevel=16, spec=0.8), 150, 45)
    paste(c, ellipse(80, 80, (205, 150, 90), bevel=20, spec=0.5), 150, 250)
    for k in range(3):
        paste(c, ellipse(14, 14, (90, 50, 30)), 125 + k * 25, 240 + (k % 2) * 15)
    return c


@lru_cache(maxsize=1)
def crumbs():
    c = Image.new('RGBA', (120, 60), (0, 0, 0, 0))
    for k in range(5):
        paste(c, ellipse(18, 16, (205, 150, 90), bevel=5), 15 + k * 22, 30 + (k % 2) * 12)
    return c


@lru_cache(maxsize=1)
def duck_light():
    c = Image.new('RGBA', (420, 380), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    for r, a in ((190, 40), (150, 60), (110, 80)):
        d.ellipse([210 - r, 200 - r, 210 + r, 200 + r], fill=(255, 240, 150, a))
    paste(c, ellipse(220, 160, (255, 220, 60), bevel=40, spec=0.9), 200, 260)
    paste(c, ellipse(130, 120, (255, 220, 60), bevel=30, spec=0.9), 260, 160)
    sp, _ = poly([(0, 0), (70, 20), (0, 40)], (255, 140, 40), bevel=8, spec=0.8)
    paste(c, sp, 340, 170)
    paste(c, ellipse(22, 24, INK, bevel=4, spec=1.0), 280, 150)
    return c


@lru_cache(maxsize=1)
def net_house():
    c = Image.new('RGBA', (1400, 1500), (0, 0, 0, 0))
    cx = 700
    paste(c, rrect(900, 800, 40, (140, 160, 170), bevel=40, spec=0.3), cx, 1100)
    sp, _ = poly([(0, 450), (450, 0), (900, 450)], T_HAT, bevel=40, spec=0.4)
    paste(c, sp, cx, 500)
    paste(c, rrect(220, 360, 30, (70, 60, 80), bevel=20), cx, 1320)
    for x in (cx - 300, cx + 300):
        paste(c, rrect(180, 180, 20, (255, 240, 180), bevel=14, spec=0.6), x, 950)
    d = ImageDraw.Draw(c)
    for x in range(0, 1400, 70):
        d.line([(x, 1250), (x, 1500)], fill=(220, 230, 240, 210), width=6)
    for y in range(1250, 1500, 60):
        d.line([(0, y), (1400, y)], fill=(220, 230, 240, 210), width=6)
    for x in range(0, 1401, 280):
        paste(c, rrect(30, 280, 10, (150, 100, 60), bevel=8), min(1385, max(15, x)), 1360)
    return c


@lru_cache(maxsize=1)
def dragon_baby():
    """A tiny round green dragon (made of a secret)."""
    c = Image.new('RGBA', (700, 640), (0, 0, 0, 0))
    G, Gd = (90, 200, 110), (60, 160, 80)
    for sd in (-1, 1):
        sp, _ = poly([(0, 120), (120, 0), (90, 160)] if sd < 0 else [(120, 120), (0, 0), (30, 160)], (170, 120, 240), bevel=16, spec=0.8)
        paste(c, sp, 350 + sd * 230, 260)
    paste(c, ellipse(380, 360, G, bevel=80, spec=0.7), 350, 400)
    paste(c, ellipse(220, 200, (220, 240, 160), bevel=40, spec=0.5), 350, 460)
    paste(c, ellipse(300, 250, G, bevel=60, spec=0.7), 350, 200)
    for sd in (-1, 1):
        sp, _ = poly([(0, 60), (30, 0), (60, 60)], (255, 210, 80), bevel=8, spec=0.9)
        paste(c, sp, 350 + sd * 80, 70)
    eyes(c, 350, 190, 60, 64, 'happy')
    mouth(c, 350, 260, 80, 'cheer')
    for sd in (-1, 1):
        paste(c, ellipse(70, 50, Gd, bevel=16), 350 + sd * 120, 590)
    return c


@lru_cache(maxsize=1)
def tiny_jar_old():
    c = jar_spr(True, 3).copy()
    return c.resize((180, 236))
