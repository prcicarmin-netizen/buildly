"""Surprise-fireworks story cast: Ella (long chestnut hair, pink earmuffs, mint coat, yellow scarf, purple boots),
Ribbon the tiniest red present with a gold bow and a face, Mister Peek (very tall, plum long coat, tall gray quiff,
bushy gray mustache, giant brass binoculars), props and the hair-fireworks effect."""
from klib import *

E_SKIN = (240, 196, 160)
E_HAIR = (120, 62, 36)
E_HAIR_D = (92, 46, 28)
MUFF = (255, 130, 180)
COAT = (90, 210, 180)
COAT_D = (60, 170, 145)
SCARF = (255, 205, 60)
BOOT = (150, 90, 220)
BOX = (230, 60, 70)
BOX_D = (190, 40, 55)
GOLD = (255, 205, 60)
GRAY = (130, 136, 150)
GRAY_D = (100, 106, 120)
PK_SKIN = (238, 206, 180)
PK_COAT = (120, 60, 120)
PK_COAT_D = (90, 42, 92)
PK_HAIR = (200, 200, 210)
BRASS = (214, 170, 70)
FW_COLS = ((255, 80, 110), (255, 210, 60), (90, 200, 255), (140, 240, 120), (200, 130, 255), (255, 150, 60))


# ------------------------------------------------------------------ Ella
@lru_cache(maxsize=48)
def ella_head(face='happy'):
    W_, H_ = 900, 940
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    # long hair behind
    paste(c, rrect(500, 300, 140, E_HAIR_D, bevel=70, spec=0.4), cx, cy - 60)
    for sd in (-1, 1):
        paste(c, rrect(150, 470, 70, E_HAIR_D, bevel=50, spec=0.4), cx + sd * 205, cy + 100)
    paste(c, rrect(396, 356, 140, E_SKIN, bevel=60), cx, cy)
    # bangs
    paste(c, custom(460, 240, lambda d, s: d.chord([0, 0, 460 * s, 420 * s], 180, 360, fill=255), E_HAIR, bevel=60, spec=0.7, shin=50), cx, cy - 150)
    for dx in (-110, 0, 110):
        paste(c, ellipse(150, 110, E_HAIR, bevel=40, spec=0.5), cx + dx, cy - 150)
    # earmuffs with band
    paste(c, custom(520, 300, lambda d, s: d.arc([0, 0, 520 * s, 560 * s], 185, 355, fill=255, width=int(34 * s)), (240, 240, 250), bevel=12, spec=0.6), cx, cy - 150)
    for sd in (-1, 1):
        paste(c, ellipse(150, 170, MUFF, bevel=60, spec=0.6), cx + sd * 220, cy + 10)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(50, 38, mixc(E_SKIN, (170, 90, 70), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=120), (255, 110, 130), flat_=True), cx + sd * 135, cy + 74)
    return c


@lru_cache(maxsize=48)
def ella_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(110, 200, 44, (70, 80, 130), bevel=30), cx + sd * 66, 620)
        paste(c, rrect(150, 150, 50, BOOT, bevel=30, spec=0.7), cx + sd * 74, 720)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, COAT_D, sd * a, E_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    m = mask(380, 420, lambda d, s: d.polygon([(70 * s, 0), (310 * s, 0), (380 * s, 420 * s), (0, 420 * s)], fill=255))
    paste(c, shade(m, COAT, bevel=70, spec=0.55), cx, 440)
    for y in (360, 450, 540):
        paste(c, ellipse(36, 36, (255, 255, 255), bevel=10, spec=0.8), cx, y)
    paste(c, rrect(280, 80, 40, SCARF, bevel=30, spec=0.5), cx, 255)
    paste(c, rrect(70, 200, 30, SCARF, angle=-8, bevel=20, spec=0.5), cx + 80, 360)
    return c


@lru_cache(maxsize=96)
def ella(face='happy', arms=(8, 8), tilt=0.0):
    body = ella_body(tuple(int(a) for a in arms))
    head = ella_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1700
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 900)
    return c


ELLA_TOP = 1060   # bottom -> hair top (s=1)
ELLA_FACE = 650


# ------------------------------------------------------------------ Ribbon the present
@lru_cache(maxsize=48)
def ribbon(mood='happy', lid=0, arms=0, col=BOX):
    """Bottom centre = box bottom. lid = how far the lid is popped up (px)."""
    W_, H_ = 600, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_
    dk = mixc(col, (0, 0, 0), 0.2)
    for sd in (-1, 1):
        paste(c, ellipse(60, 130, dk, angle=sd * (40 + arms), bevel=20, spec=0.6), cx + sd * 230, by - 200 - arms)
    paste(c, rrect(420, 380, 60, col, bevel=60, spec=0.8), cx, by - 190)
    paste(c, rrect(70, 380, 20, GOLD, bevel=18, spec=0.9), cx + 120, by - 190)
    ly = by - 400 - lid
    paste(c, rrect(460, 110, 40, dk, bevel=40, spec=0.8), cx, ly)
    paste(c, rrect(70, 110, 20, GOLD, bevel=18, spec=0.9), cx + 120, ly)
    for sd in (-1, 1):
        paste(c, ellipse(150, 100, GOLD, angle=sd * 25, bevel=40, spec=1.0), cx + 120 + sd * 70, ly - 90)
    paste(c, ellipse(60, 60, mixc(GOLD, (200, 120, 0), 0.3), bevel=20, spec=1.0), cx + 120, ly - 80)
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx - 30, by - 230, 76, 84, e)
    mouth(c, cx - 30, by - 130, 100, {'flat': 'sad', 'talk': 'shock'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(64, 32, lambda d, s: d.ellipse([0, 0, 64 * s, 32 * s], fill=150), (255, 170, 190), flat_=True), cx - 30 + sd * 120, by - 160)
    return c


# ------------------------------------------------------------------ Mister Peek
PW_, PH_ = 1000, 2150


@lru_cache(maxsize=64)
def peek(face='frown', arms=(12, 12), bino='chest', point=False):
    """bino: 'chest' (hanging), 'eyes' (held up to his eyes), None."""
    c = Image.new('RGBA', (PW_, PH_), (0, 0, 0, 0))
    cx, by = PW_ // 2, PH_
    for sd in (-1, 1):
        paste(c, rrect(120, 520, 50, (60, 50, 70), bevel=30), cx + sd * 90, by - 300)
        paste(c, rrect(210, 90, 40, (40, 30, 40), bevel=24, spec=0.9), cx + sd * 110, by - 45)
    up = bino == 'eyes'
    for sd, a in ((-1, 150 if up else arms[0]), (1, 150 if up else (120 if point else arms[1]))):
        sp, _ = arm_sprite(330, 100, PK_COAT_D, sd * a, PK_SKIN, 52)
        paste(c, sp, cx + sd * 190, by - 1120)
    m = mask(560, 880, lambda d, s: d.polygon([(90 * s, 0), (470 * s, 0), (560 * s, 880 * s), (0, 880 * s)], fill=255))
    paste(c, shade(m, PK_COAT, bevel=80, spec=0.6, shin=40), cx, by - 760)
    for y in (-1050, -900, -750, -600):
        paste(c, ellipse(44, 44, BRASS, bevel=12, spec=1.0), cx, by + y)
    hy = by - 1440
    paste(c, rrect(380, 430, 150, PK_SKIN, bevel=64, spec=0.4), cx, hy)
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, PK_SKIN), cx + sd * 196, hy + 20)
        paste(c, ellipse(110, 120, PK_HAIR, bevel=36, spec=0.6), cx + sd * 170, hy - 110)
    # tall gray quiff
    paste(c, ellipse(260, 300, PK_HAIR, angle=-15, bevel=70, spec=0.8, shin=50), cx + 30, hy - 260)
    paste(c, ellipse(200, 180, PK_HAIR, bevel=50, spec=0.6), cx - 60, hy - 190)
    ey = hy - 20
    e = {'frown': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock', 'yawn': 'sad'}.get(face, face)
    if not up:
        eyes(c, cx, ey, 82, 80, e)
        if face in ('frown', 'talk'):
            for sd in (-1, 1):
                paste(c, rrect(130, 34, 16, PK_HAIR, angle=sd * 18, bevel=10), cx + sd * 84, ey - 74)
    paste(c, ellipse(64, 84, mixc(PK_SKIN, (210, 140, 120), 0.5), bevel=16, spec=0.5), cx, hy + 54)
    my = hy + 160
    if face in ('talk', 'shock', 'yawn'):
        paste(c, ellipse(70 if face != 'yawn' else 100, 70 if face != 'yawn' else 110, MOUTH, bevel=8), cx, my + 14)
    elif face == 'laugh':
        mouth(c, cx, my, 120, 'cheer')
    elif face in ('cry',):
        mouth(c, cx, my, 110, 'sad')
    elif face in ('smile', 'soft'):
        mouth(c, cx, my, 110, 'soft' if face == 'soft' else 'happy')
    else:
        paste(c, rrect(110, 18, 9, (110, 70, 80), bevel=4), cx, my + 14)
    # bushy mustache
    for sd in (-1, 1):
        paste(c, ellipse(150, 70, PK_HAIR, angle=-sd * 12, bevel=24, spec=0.6), cx + sd * 64, hy + 106)
    if face in ('cry', 'soft'):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 100, ey + 70)
    if bino == 'chest':
        paste(c, custom(300, 260, lambda d, s: d.arc([0, -260 * s, 300 * s, 260 * s], 0, 180, fill=255, width=int(14 * s)), (60, 40, 40), flat_=True), cx, by - 1150)
        paste(c, binoculars(360), cx, by - 980)
    elif up:
        paste(c, binoculars(520, front=True), cx, ey + 10)
    return c


PK_HEAD = 1440


@lru_cache(maxsize=6)
def binoculars(wd=600, front=True):
    """Centre anchored. Two big brass barrels with glass lenses."""
    h = int(wd * 0.62)
    c = Image.new('RGBA', (wd + 20, h + 20), (0, 0, 0, 0))
    cx, cy = (wd + 20) // 2, (h + 20) // 2
    r = int(wd * 0.46)
    paste(c, rrect(int(wd * 0.3), int(h * 0.35), 20, (70, 50, 40), bevel=16), cx, cy)
    for sd in (-1, 1):
        paste(c, ellipse(r, h, BRASS, bevel=r * 0.18, spec=1.0, shin=60), cx + sd * wd * 0.26, cy)
        paste(c, ellipse(r * 0.72, h * 0.72, (60, 110, 160), bevel=r * 0.1, spec=1.0, shin=80), cx + sd * wd * 0.26, cy)
        paste(c, ellipse(r * 0.22, h * 0.16, (255, 255, 255), angle=-30, bevel=6), cx + sd * wd * 0.26 - r * 0.15, cy - h * 0.18)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def fridge(open_=False):
    c = Image.new('RGBA', (700, 1300), (0, 0, 0, 0))
    paste(c, rrect(600, 1260, 60, (235, 240, 248), bevel=40, spec=0.6), 350, 650)
    if open_:
        paste(c, rrect(540, 1180, 40, (180, 220, 240), bevel=20), 350, 650)
        for y in (350, 650, 950):
            paste(c, rrect(540, 20, 8, (250, 250, 255), bevel=6), 350, y)
        paste(c, ellipse(110, 110, (255, 220, 80), bevel=30, spec=0.8), 220, 880)
        paste(c, rrect(90, 180, 30, (120, 200, 120), bevel=20, spec=0.8), 480, 560)
    else:
        paste(c, rrect(560, 20, 8, (200, 206, 220), bevel=6), 350, 470)
        for y in (300, 700):
            paste(c, rrect(30, 160, 14, (170, 176, 190), bevel=10, spec=0.8), 600, y)
    return c


@lru_cache(maxsize=1)
def fridge_door():
    return rrect(140, 1260, 40, (225, 230, 240), bevel=30, spec=0.6)


@lru_cache(maxsize=1)
def frog():
    c = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    paste(c, ellipse(260, 170, (100, 200, 90), bevel=60, spec=0.8), 150, 170)
    for sd in (-1, 1):
        paste(c, ellipse(100, 100, (100, 200, 90), bevel=30, spec=0.6), 150 + sd * 70, 80)
        paste(c, ellipse(60, 60, (255, 255, 255), bevel=10), 150 + sd * 70, 75)
        paste(c, ellipse(28, 32, INK, bevel=6, spec=1.0), 150 + sd * 70, 78)
    paste(c, custom(120, 40, lambda d, s: d.arc([0, -40 * s, 120 * s, 40 * s], 20, 160, fill=255, width=int(10 * s)), (40, 90, 40), flat_=True), 150, 190)
    return c


@lru_cache(maxsize=1)
def mug():
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    paste(c, custom(110, 140, lambda d, s: d.ellipse([0, 0, 110 * s, 140 * s], outline=255, width=int(26 * s)), (255, 255, 255), bevel=10), 230, 160)
    paste(c, rrect(190, 220, 40, (255, 255, 255), bevel=30, spec=0.8), 120, 180)
    paste(c, ellipse(170, 40, (120, 70, 40), bevel=8), 120, 80)
    return c


@lru_cache(maxsize=3)
def gray_box(locked=True, sz=520):
    c = Image.new('RGBA', (sz + 40, sz + 200), (0, 0, 0, 0))
    cx, by = (sz + 40) // 2, sz + 200
    paste(c, rrect(sz, sz * 0.8, 40, GRAY, bevel=50, spec=0.5), cx, by - sz * 0.4)
    paste(c, rrect(sz + 30, sz * 0.2, 30, GRAY_D, bevel=30, spec=0.6), cx, by - sz * 0.8)
    if locked:
        paste(c, custom(150, 140, lambda d, s: d.arc([0, 0, 150 * s, 260 * s], 180, 360, fill=255, width=int(28 * s)), (170, 176, 190), bevel=10, spec=0.9), cx, by - sz * 0.62)
        paste(c, rrect(200, 170, 30, (90, 96, 110), bevel=30, spec=0.9), cx, by - sz * 0.38)
        paste(c, ellipse(40, 40, (30, 30, 40), bevel=6), cx, by - sz * 0.4)
        paste(c, rrect(16, 50, 6, (30, 30, 40), bevel=4), cx, by - sz * 0.34)
    return c


@lru_cache(maxsize=8)
def plain_box(col=(80, 160, 240), sz=400, open_=False):
    c = Image.new('RGBA', (sz + 40, sz + 40), (0, 0, 0, 0))
    cx, by = (sz + 40) // 2, sz + 40
    paste(c, rrect(sz, sz * 0.8, 30, col, bevel=40, spec=0.7), cx, by - sz * 0.4)
    paste(c, rrect(sz * 0.18, sz * 0.8, 10, GOLD, bevel=14, spec=0.9), cx, by - sz * 0.4)
    if not open_:
        paste(c, rrect(sz + 30, sz * 0.2, 24, mixc(col, (0, 0, 0), 0.2), bevel=24, spec=0.7), cx, by - sz * 0.8)
    else:
        paste(c, ellipse(sz * 0.9, sz * 0.2, mixc(col, (0, 0, 0), 0.5), bevel=10), cx, by - sz * 0.8)
    return c


@lru_cache(maxsize=1)
def note_card():
    c = Image.new('RGBA', (440, 300), (0, 0, 0, 0))
    paste(c, rrect(420, 280, 24, (255, 250, 230), bevel=16, spec=0.3), 220, 150)
    f = ImageFont.truetype(FONT, 66)
    m = Image.new('RGBA', (420, 280), (0, 0, 0, 0))
    ImageDraw.Draw(m).text((40, 60), 'GOTCHA!', font=f, fill=(220, 50, 80))
    ImageDraw.Draw(m).text((120, 160), 'Grandma', font=ImageFont.truetype(FONT, 44), fill=(120, 90, 200))
    paste(c, m, 220, 150)
    return c


@lru_cache(maxsize=4)
def key_spr(col=(200, 200, 210), sz=1.0):
    c = Image.new('RGBA', (420, 200), (0, 0, 0, 0))
    paste(c, custom(150, 150, lambda d, s: d.ellipse([0, 0, 150 * s, 150 * s], outline=255, width=int(34 * s)), col, bevel=14, spec=1.0), 90, 100)
    paste(c, rrect(250, 40, 16, col, bevel=12, spec=1.0), 270, 100)
    for x in (330, 380):
        paste(c, rrect(30, 70, 8, col, bevel=8, spec=1.0), x, 130)
    return c


@lru_cache(maxsize=1)
def piggy():
    c = Image.new('RGBA', (360, 300), (0, 0, 0, 0))
    for x in (110, 250):
        paste(c, rrect(50, 80, 20, (240, 140, 170), bevel=14), x, 260)
    paste(c, ellipse(320, 230, (255, 160, 190), bevel=70, spec=0.8), 180, 160)
    paste(c, ellipse(90, 70, (240, 130, 160), bevel=20, spec=0.6), 330, 170)
    paste(c, poly([(0, 60), (30, 0), (60, 60)], (240, 140, 170), bevel=12)[0], 240, 70)
    eyes(c, 270, 130, 50, 30, 'happy')
    return c


@lru_cache(maxsize=1)
def footprints():
    c = Image.new('RGBA', (1600, 260), (0, 0, 0, 0))
    for k in range(9):
        paste(c, ellipse(110, 60, (180, 196, 220), angle=0, bevel=10), 90 + k * 175, 80 + (k % 2) * 100)
    return c


@lru_cache(maxsize=2)
def dark_house(lit=False):
    c = Image.new('RGBA', (1100, 1200), (0, 0, 0, 0))
    paste(c, poly([(0, 420), (520, 0), (1040, 420)], (70, 70, 84), bevel=50, spec=0.3)[0], 550, 380)
    paste(c, rrect(1000, 160, 60, (250, 252, 255), bevel=40), 550, 560)
    paste(c, rrect(940, 640, 40, (120, 120, 134), bevel=50, spec=0.3), 550, 880)
    paste(c, rrect(220, 360, 30, (60, 50, 60), bevel=24), 550, 1020)
    wc = (255, 220, 120) if lit else (50, 56, 70)
    for sd in (-1, 1):
        paste(c, rrect(200, 180, 20, wc, bevel=16, spec=0.8), 550 + sd * 300, 840)
    return c


@lru_cache(maxsize=1)
def gray_room():
    img = sky_grad((150, 154, 166), (176, 180, 192))
    paste(img, rrect(W + 200, 520, 0, (120, 110, 104), bevel=30, spec=0.3), W / 2, 2990)
    paste(img, rrect(520, 620, 40, (220, 222, 230), bevel=30), 1260, 1000)
    paste(img, rrect(440, 540, 30, (60, 70, 100), bevel=20), 1260, 1000)
    return img


@lru_cache(maxsize=1)
def boy_photo():
    c = Image.new('RGBA', (520, 620), (0, 0, 0, 0))
    paste(c, rrect(500, 600, 30, (190, 140, 80), bevel=30, spec=0.6), 260, 310)
    paste(c, rrect(420, 520, 20, (250, 236, 200), bevel=10), 260, 310)
    k = skid(1).copy()
    k = k.resize((int(k.size[0] * 330 / k.size[1]), 330), Image.LANCZOS)
    paste(c, k, 260, 410)
    rnd = random.Random(4)
    d = ImageDraw.Draw(c)
    for j in range(14):
        a = rnd.uniform(-2.8, -0.3); r = rnd.uniform(60, 150)
        x0, y0 = 260, 220
        col = FW_COLS[j % 6] + (255,)
        d.line([(x0 + math.cos(a) * 30, y0 + math.sin(a) * 30), (x0 + math.cos(a) * r, y0 + math.sin(a) * r)], fill=col, width=10)
    return c


@lru_cache(maxsize=1)
def fence():
    c = Image.new('RGBA', (1700, 600), (0, 0, 0, 0))
    paste(c, rrect(1700, 50, 10, (250, 250, 255), bevel=10), 850, 260)
    paste(c, rrect(1700, 50, 10, (250, 250, 255), bevel=10), 850, 450)
    for k in range(12):
        paste(c, rrect(110, 520, 20, (255, 255, 255), bevel=20, spec=0.4), 70 + k * 142, 340)
    return c


@lru_cache(maxsize=1)
def stroller():
    c = Image.new('RGBA', (520, 520), (0, 0, 0, 0))
    for x in (130, 390):
        paste(c, ellipse(110, 110, (60, 60, 70), bevel=30, spec=0.6), x, 460)
    paste(c, custom(460, 300, lambda d, s: d.chord([0, -300 * s, 460 * s, 300 * s], 0, 180, fill=255), (120, 180, 255), bevel=40, spec=0.6), 260, 300)
    paste(c, rrect(20, 220, 10, (60, 60, 70), angle=30, bevel=6), 470, 200)
    return c


def fireworks(w, x, y, p, seed=0, size=1.0, n=3, spread=260):
    """Hair fireworks: n bursts of glowing sparks from (x, y) (top of the head). p in 0..1+"""
    if p <= 0 or p >= 1.4:
        return
    rnd = random.Random(seed)
    d = ImageDraw.Draw(w)
    for b in range(n):
        delay = b * 0.18
        q = clamp01((p - delay) / 0.9)
        if q <= 0 or q >= 1:
            continue
        bx = x + rnd.uniform(-spread, spread) * size
        by = y - (220 + rnd.uniform(0, 260)) * size
        # rocket trail
        if q < 0.25:
            u = q / 0.25
            d.line([(x, y), (lerp(x, bx, u), lerp(y, by, u))], fill=(255, 240, 180, 230), width=int(16 * size))
            continue
        u = (q - 0.25) / 0.75
        col = FW_COLS[(seed + b) % 6]
        col2 = FW_COLS[(seed + b + 2) % 6]
        R = (160 + 120 * rnd.random()) * size * ease_out(u)
        al = int(255 * (1 - u) ** 0.7)
        rays = 14
        for k in range(rays):
            a = k * 2 * math.pi / rays + b
            r0 = R * 0.35
            x1, y1 = bx + math.cos(a) * r0, by + math.sin(a) * r0 + 60 * u * u * size
            x2, y2 = bx + math.cos(a) * R, by + math.sin(a) * R + 90 * u * u * size
            d.line([(x1, y1), (x2, y2)], fill=(col if k % 2 else col2) + (al,), width=max(3, int(14 * size * (1 - u * 0.5))))
            rr = 12 * size
            d.ellipse([x2 - rr, y2 - rr, x2 + rr, y2 + rr], fill=(255, 255, 230, al))
        if u < 0.3:
            rr = 70 * size * (1 - u / 0.3)
            d.ellipse([bx - rr, by - rr, bx + rr, by + rr], fill=(255, 255, 240, 220))
