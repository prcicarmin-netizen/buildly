"""Potato story cast: Finn (green dino hat, yellow hoodie), Twirl the spinning top, Madame Beige with her
carpet book, potato townsfolk, french-fries Grandpa, popcorn sister, snowman, props."""
from scast import *
from fl_cast import eyes, mouth, nico_face

F_SKIN = (250, 208, 170)
F_HAIR = (226, 116, 44)
DINO = (84, 196, 96)
DINO_D = (56, 156, 76)
SPIKE = (255, 160, 50)
HOOD = (255, 206, 50)
HOOD_D = (236, 172, 28)
JEANS = (70, 100, 180)
BOOT = (226, 70, 80)
POT = (206, 152, 92)
POT_D = (166, 114, 62)
BEI = (222, 202, 170)
BEI_D = (190, 166, 130)
BEI_L = (240, 226, 200)
B_SKIN = (240, 206, 178)
B_HAIR = (176, 150, 118)


def mixc(a, b, q):
    return tuple(int(lerp(u, v, q)) for u, v in zip(a, b))


def dino_hat(c, cx, cy, s=1.0):
    """Knitted dino hat; cy = brim centre."""
    for k, a in enumerate((-62, -31, 0, 31, 62)):
        r = math.radians(a)
        m = mask(110 * s, 120 * s, lambda d, ss: d.polygon([(55 * s * ss, 0), (110 * s * ss, 120 * s * ss), (0, 120 * s * ss)], fill=255)).rotate(-a, resample=Image.BICUBIC, expand=True)
        paste(c, shade(m, SPIKE, bevel=14 * s, spec=0.6), cx + math.sin(r) * 250 * s, cy - 10 * s - math.cos(r) * 236 * s)
    paste(c, custom(470 * s, 250 * s, lambda d, ss: d.pieslice([0, 0, 470 * s * ss, 500 * s * ss], 180, 360, fill=255), DINO, bevel=56 * s, spec=0.45), cx, cy - 105 * s)
    for sd in (-1, 1):   # dino eyes on top
        paste(c, ellipse(86 * s, 86 * s, DINO, bevel=20 * s), cx + sd * 100 * s, cy - 196 * s)
        paste(c, ellipse(60 * s, 60 * s, (255, 255, 255), bevel=10 * s), cx + sd * 100 * s, cy - 196 * s)
        paste(c, ellipse(28 * s, 34 * s, INK, bevel=5 * s, spec=1.0), cx + sd * 94 * s, cy - 190 * s)
    paste(c, rrect(480 * s, 66 * s, 32 * s, DINO_D, bevel=20 * s, spec=0.4), cx, cy)
    for k in range(6):   # little felt teeth
        paste(c, poly([(0, 0), (40 * s, 0), (20 * s, 34 * s)], (255, 255, 250), bevel=5)[0], cx - 150 * s + k * 60 * s, cy + 44 * s)


@lru_cache(maxsize=64)
def finn_head(face='happy', q=0.0, hat=True):
    W, H = 900, 800
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 470
    skin = mixc(F_SKIN, POT, q)
    for sd in (-1, 1):
        paste(c, ellipse(110, 190, F_HAIR, bevel=34, spec=0.4), cx + sd * 170, cy - 20)
        paste(c, ellipse(76, 92, skin), cx + sd * 200, cy + 24)
    paste(c, rrect(396, 356, 140, skin, bevel=60), cx, cy)
    if q > 0.4:
        for (x, y, r) in ((-190, 70, 70), (180, -20, 80), (150, 140, 64), (-140, 150, 56)):
            paste(c, ellipse(r, r * 0.9, skin, bevel=22), cx + x, cy + y)
        for (x, y) in ((-120, 130), (130, 20), (100, 150), (-30, 160), (-165, 40)):
            paste(c, ellipse(24, 16, POT_D, bevel=4, spec=0.1), cx + x, cy + y)
    if not hat:
        paste(c, custom(420, 190, lambda d, s: d.pieslice([0, 0, 420 * s, 380 * s], 180, 360, fill=255), F_HAIR, bevel=50, spec=0.4), cx, cy - 130)
        for k in range(5):
            paste(c, ellipse(110, 80, F_HAIR, angle=20, bevel=24, spec=0.5), cx - 150 + k * 75, cy - 130 - (k % 2) * 60)
    nico_face(c, cx, cy + 10, face)
    nose = mixc(mixc(F_SKIN, (240, 140, 120), 0.5), (130, 80, 40), min(1, q * 1.6))
    k = 1 + 1.0 * q
    paste(c, ellipse(50 * k, 38 * k, nose, bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=int(120 * (1 - q))), (255, 110, 120), flat_=True), cx + sd * 140, cy + 74)
    if hat:
        dino_hat(c, cx, cy - 140)
    return c


@lru_cache(maxsize=64)
def finn_body(arms=(8, 8), q=0.0, pants=True):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    skin = mixc(F_SKIN, POT, q)
    for sd in (-1, 1):
        if pants:
            paste(c, rrect(120, 220, 44, JEANS, bevel=30), cx + sd * 66, 610)
        else:
            paste(c, rrect(80, 220, 34, skin, bevel=22), cx + sd * 66, 640)
            paste(c, rrect(140, 110, 34, (120, 200, 255), bevel=22), cx + sd * 62, 575)
            paste(c, ellipse(30, 30, (255, 90, 110), bevel=6), cx + sd * 62, 585)
        paste(c, rrect(160, 96, 36, BOOT, bevel=24, spec=0.8), cx + sd * 74, 724)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 92, HOOD_D, sd * a, skin, 50 + int(16 * q))
        paste(c, spr, cx + sd * 146, 336)
        if q > 0.2:   # lumps
            for f in (0.35, 0.75):
                r = math.radians(sd * a)
                paste(c, ellipse(96, 86, mixc(HOOD_D, POT, 0.8), bevel=24), cx + sd * 146 + math.sin(r) * 200 * f + sd * 14, 336 + math.cos(r) * 200 * f)
    paste(c, rrect(330, 330, 110, mixc(HOOD, POT, 0.0), bevel=60, spec=0.45), cx, 410)
    paste(c, rrect(210, 100, 40, HOOD_D, bevel=16), cx, 490)
    paste(c, rrect(250, 70, 34, HOOD_D, bevel=20), cx, 268)
    for sd in (-1, 1):
        paste(c, rrect(10, 96, 5, (255, 255, 255), bevel=3), cx + sd * 40, 340)
    return c


@lru_cache(maxsize=96)
def finn(face='happy', arms=(8, 8), tilt=0.0, q=0.0, hat=True, pants=True):
    body = finn_body(tuple(int(a) for a in arms), q, pants)
    head = finn_head(face, q, hat)
    if not pants:   # jeans on the head!
        head = head.copy()
        for sd in (-1, 1):
            paste(head, rrect(120, 330, 46, JEANS, angle=sd * 28, bevel=30), 450 + sd * 200, 330)
        paste(head, rrect(430, 170, 60, JEANS, bevel=40), 450, 255)
        paste(head, rrect(440, 44, 20, (50, 74, 140), bevel=10), 450, 340)
        paste(head, ellipse(40, 40, (250, 210, 90), bevel=8, spec=1.0), 450, 340)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 790)
    return c


FINN_FACE = 790


# ------------------------------------------------------------------ Twirl
T1, T2, T3 = (236, 66, 130), (60, 200, 230), (255, 220, 70)


@lru_cache(maxsize=96)
def twirl(mood='happy', phase=0, carrot=False, gray=False):
    """Wooden spinning top. Bottom centre = tip. phase 0..7 slides the painted dots around."""
    W, H = 700, 860
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, rrect(56, 170, 26, (232, 180, 110), bevel=16, spec=0.7), cx, 130)
    paste(c, ellipse(110, 90, T3, bevel=26, spec=1.0), cx, 70)
    paste(c, ellipse(60, 120, (190, 196, 210), bevel=16, spec=1.0), cx, H - 70)
    paste(c, poly([(0, 0), (420, 0), (240, 260), (180, 260)], T2, bevel=50, spec=0.8)[0], cx, 650)
    paste(c, ellipse(560, 420, T1, bevel=90, spec=0.9, shin=40), cx, 420)
    paste(c, custom(400, 110, lambda d, s: d.ellipse([0, 0, 400 * s, 220 * s], fill=255), T3, bevel=26, spec=0.8), cx, 262)
    for k in range(4):   # dots travelling round the belly
        u = ((k + phase / 8) / 4) * 2 - 1
        x = math.sin(u * math.pi / 2) * 256
        ww = 50 * math.cos(u * math.pi / 2) + 6
        if ww > 12:
            paste(c, ellipse(ww, 46, (255, 255, 255), bevel=9, spec=0.6), cx + x, 578 - abs(u) * 26)
    ey = 400
    if mood == 'dizzy':
        for sd in (-1, 1):
            paste(c, ellipse(120, 126, (255, 255, 255), bevel=14), cx + sd * 100, ey)
            for r in (46, 28, 12):
                paste(c, custom(2 * r + 8, 2 * r + 8, lambda d, s, r=r: d.ellipse([4 * s, 4 * s, (2 * r + 4) * s, (2 * r + 4) * s], outline=255, width=int(7 * s)), INK, flat_=True), cx + sd * 100, ey)
    elif mood == 'bored':
        bored_eyes(c, cx, ey, 100, 112, mixc(T1, (0, 0, 0), 0.12))
    else:
        eyes(c, cx, ey, 100, 112, mood)
    mouth(c, cx, ey + 116, 130, {'dizzy': 'laugh', 'bored': 'sad', 'worried': 'sad'}.get(mood, mood))
    if carrot:
        paste(c, carrot_spr(), cx + 60, ey + 50)
    return c


@lru_cache(maxsize=2)
def carrot_spr():
    m = mask(260, 90, lambda d, s: d.polygon([(0, 8 * s), (0, 82 * s), (256 * s, 50 * s)], fill=255))
    c = Image.new('RGBA', (270, 100), (0, 0, 0, 0))
    paste(c, shade(m, (255, 140, 40), bevel=22, spec=0.6), 135, 50)
    paste(c, ellipse(70, 86, (255, 140, 40), bevel=20, spec=0.6), 36, 50)
    for x in (70, 120, 170):
        paste(c, rrect(6, 30, 3, (220, 104, 20), bevel=2), x, 40)
    return c


def bored_eyes(c, cx, cy, gap, size, lid):
    for sd in (-1, 1):
        x = cx + sd * gap
        paste(c, ellipse(size, size, (255, 255, 255), bevel=size * 0.12, spec=0.3), x, cy)
        paste(c, ellipse(size * 0.44, size * 0.48, INK, bevel=6, spec=0.9), x, cy + size * 0.16)
        paste(c, custom(size * 1.12, size * 0.62, lambda d, s: d.pieslice([0, 0, size * 1.12 * s, size * 1.2 * s], 180, 360, fill=255), lid, bevel=size * 0.12, spec=0.3), x, cy - size * 0.26)


# ------------------------------------------------------------------ potatoes
PW, PH = 800, 900


@lru_cache(maxsize=160)
def potato(kind='plain', mood='bored'):
    """Bottom centre = base. Body about 520 x 430, face centre 230 above base."""
    c = Image.new('RGBA', (PW, PH), (0, 0, 0, 0))
    cx, by = PW // 2, PH - 10
    seed = sum(map(ord, str(kind)))
    rnd = random.Random(seed)
    col = mixc(POT, (226, 172, 104), rnd.random())
    fat = 1.35 if kind == 'house' else 1.0
    w_, h_ = 520, int(430 * (1.12 if kind == 'house' else 1))
    hy = by - h_      # top of body
    if kind == 'dog':
        for sd in (-1, 1):
            paste(c, ellipse(110, 220, (130, 85, 55), angle=sd * 22, bevel=26), cx + sd * 235, hy + 150)

    def body(d, s):
        d.ellipse([10 * s, 40 * s, 400 * s, (h_ - 4) * s], fill=255)
        d.ellipse([110 * s, 4 * s, 514 * s, (h_ - 30) * s], fill=255)
        d.ellipse([60 * s, 120 * s, 480 * s, (h_ - 1) * s], fill=255)
    paste(c, custom(w_, h_, body, col, bevel=84, spec=0.35), cx, by - h_ / 2)
    for _ in range(9):
        a = rnd.uniform(0, 6.28)
        x, y = math.cos(a) * w_ * 0.38, math.sin(a) * h_ * 0.36
        paste(c, ellipse(rnd.uniform(20, 38), rnd.uniform(12, 20), POT_D, angle=rnd.uniform(-30, 30), bevel=4, spec=0.1), cx + x, by - h_ / 2 + y)
    fy = by - h_ * 0.56
    if mood == 'bored':
        bored_eyes(c, cx, fy, 84, 96, mixc(col, (90, 50, 20), 0.25))
        paste(c, rrect(86, 16, 8, MOUTH, angle=4, bevel=4, spec=0.1), cx, fy + 100)
    elif mood == 'wobble':
        eyes(c, cx, fy, 84, 92, 'worried'); mouth(c, cx, fy + 96, 90, 'sad')
    else:
        eyes(c, cx, fy, 84, 96, mood)
        mouth(c, cx, fy + 100, 130, mood)
    if mood in ('laugh', 'cheer', 'happy'):
        for sd in (-1, 1):
            paste(c, custom(70, 38, lambda d, s: d.ellipse([0, 0, 70 * s, 38 * s], fill=150), (255, 120, 110), flat_=True), cx + sd * 150, fy + 70)
    if kind == 'dog':
        paste(c, ellipse(76, 56, (40, 30, 30), bevel=14, spec=0.9), cx, fy + 48)
        paste(c, rrect(300, 40, 18, (230, 60, 70), bevel=12), cx, by - 40)
        paste(c, ellipse(56, 56, (250, 210, 80), bevel=12, spec=1.0), cx, by - 22)
    elif kind == 'baker':
        paste(c, rrect(280, 84, 30, (250, 250, 250), bevel=20), cx, hy + 20)
        for dx in (-90, 0, 90):
            paste(c, ellipse(170, 170, (252, 252, 252), bevel=40, spec=0.3, amb=0.8), cx + dx, hy - 70)
    elif kind == 'mayor':
        paste(c, rrect(230, 230, 26, (40, 35, 50), bevel=30, spec=0.6), cx, hy - 90)
        paste(c, rrect(230, 40, 10, (230, 60, 60), bevel=8), cx, hy - 10)
        paste(c, rrect(350, 46, 22, (40, 35, 50), bevel=18, spec=0.6), cx, hy + 26)
        for sd in (-1, 1):
            paste(c, ellipse(130, 50, (190, 190, 200), angle=sd * 12, bevel=16), cx + sd * 56, fy + 66)
    elif kind in ('teacher', 'grandma', 'mom', 'dad') or isinstance(kind, int):
        hc = {'teacher': (90, 60, 50), 'grandma': (225, 225, 235), 'mom': (230, 180, 60), 'dad': (214, 156, 74)}.get(kind) if not isinstance(kind, int) else \
            [(230, 180, 60), (30, 25, 25), (180, 80, 40), (60, 40, 30)][kind % 4]
        for k in range(4):
            paste(c, ellipse(130, 90, hc, angle=-10 + k * 8, bevel=26, spec=0.5), cx - 110 + k * 74, hy + 34 - (18 if k in (1, 2) else 0))
        if kind == 'grandma':
            paste(c, ellipse(150, 130, hc, bevel=40, spec=0.4), cx, hy - 40)
        if kind in ('teacher', 'grandma'):
            for sd in (-1, 1):
                paste(c, custom(126, 116, lambda d, s: d.ellipse([5 * s, 5 * s, 121 * s, 111 * s], outline=255, width=int(10 * s)), (60, 50, 60), flat_=True), cx + sd * 84, fy)
        if kind == 1 or kind == 3:
            for sd in (-1, 1):
                paste(c, ellipse(80, 80, hc, bevel=22), cx + sd * 150, hy + 10)
    elif kind == 'finn':
        dino_hat(c, cx, hy + 50, 0.86)
    elif kind == 'twirl':
        paste(c, rrect(50, 110, 24, (232, 180, 110), bevel=14, spec=0.7), cx, hy - 10)
        paste(c, ellipse(100, 84, T3, bevel=24, spec=1.0), cx, hy - 74)
        paste(c, custom(300, 90, lambda d, s: d.ellipse([0, 0, 300 * s, 180 * s], fill=255), T1, bevel=22, spec=0.8), cx, hy + 46)
    elif kind == 'girl':
        for sd in (-1, 1):
            paste(c, ellipse(110, 160, B_HAIR, angle=sd * 20, bevel=34, spec=0.5), cx + sd * 230, hy + 110)
            paste(c, ellipse(56, 56, (255, 120, 150), bevel=14, spec=0.9), cx + sd * 190, hy + 60)
        paste(c, ellipse(330, 110, B_HAIR, bevel=34, spec=0.5), cx, hy + 40)
    elif kind == 'house' or str(kind).startswith('house'):
        k = int(str(kind)[5:] or 0)
        rc = [(226, 80, 80), (90, 140, 230), (240, 160, 60), (120, 190, 110), (170, 110, 220)][k % 5]
        paste(c, rrect(66, 170, 14, (180, 90, 80), bevel=14), cx + 130, hy - 60)
        paste(c, ellipse(100, 40, (250, 252, 255), bevel=12), cx + 130, hy - 140)
        paste(c, poly([(260, 0), (520, 200), (0, 200)], rc, bevel=34, spec=0.5)[0], cx, hy - 20)
        paste(c, poly([(130, 0), (240, 90), (180, 74), (130, 104), (76, 74), (20, 90)], (250, 252, 255), bevel=16, spec=0.2)[0], cx, hy - 74)
        for sd in (-1, 1):
            paste(c, rrect(74, 74, 10, (255, 240, 170), bevel=12, spec=0.8), cx + sd * 200, by - 110)
    return c


@lru_cache(maxsize=8)
def fries(mood='bored'):
    """Grandpa, after the meeting."""
    c = Image.new('RGBA', (700, 1000), (0, 0, 0, 0))
    cx = 350
    rnd = random.Random(4)
    for k in range(13):
        x = cx - 190 + k * 32
        L = rnd.uniform(330, 520) if k % 2 else rnd.uniform(420, 600)
        paste(c, rrect(50, L, 12, (255, 214, 90) if k % 3 else (244, 192, 66), angle=(6 - k) * 2.2, bevel=12, spec=0.5), x, 560 - L / 2 + 60)
    m = mask(500, 520, lambda d, s: d.polygon([(0, 40 * s), (120 * s, 90 * s), (250 * s, 104 * s), (380 * s, 90 * s), (500 * s, 40 * s), (430 * s, 520 * s), (70 * s, 520 * s)], fill=255))
    paste(c, shade(m, (90, 130, 200), bevel=50, spec=0.6), cx, 720)
    fy = 700
    if mood == 'bored':
        bored_eyes(c, cx, fy, 84, 96, (70, 104, 168))
    else:
        eyes(c, cx, fy, 84, 96, mood)
    for sd in (-1, 1):
        paste(c, custom(126, 116, lambda d, s: d.ellipse([5 * s, 5 * s, 121 * s, 111 * s], outline=255, width=int(10 * s)), (50, 40, 50), flat_=True), cx + sd * 84, fy)
        paste(c, ellipse(150, 64, (236, 236, 244), angle=sd * 14, bevel=20, spec=0.5), cx + sd * 64, fy + 92)
        paste(c, rrect(90, 24, 12, (236, 236, 244), angle=-sd * 8, bevel=8), cx + sd * 84, fy - 76)
    if mood != 'bored':
        mouth(c, cx, fy + 146, 90, mood)
    paste(c, poly([(0, 0), (60, 0), (46, 110), (30, 130), (14, 110)], (220, 60, 70), bevel=10)[0], cx, 900)   # office tie
    return c


@lru_cache(maxsize=4)
def grandpa(face='happy'):
    c = adult('mayorb', False, face).copy()
    cx = 350
    paste(c, rrect(384, 530, 110, (90, 130, 200), bevel=60, spec=0.4), cx, 900)
    paste(c, poly([(0, 0), (74, 0), (54, 170), (37, 200), (20, 170)], (220, 60, 70), bevel=12)[0], cx, 800)
    for sd in (-1, 1):
        paste(c, custom(110, 90, lambda d, s: d.ellipse([4 * s, 4 * s, 106 * s, 86 * s], outline=255, width=int(9 * s)), (50, 40, 50), flat_=True), cx + sd * 70, 410)
    return c


# ------------------------------------------------------------------ Madame Beige
BW, BH = 1200, 1960
BEIGE_HEAD = 1900 - 520   # head centre above feet


def beige_face(c, cx, cy, face):
    ey = cy - 20
    if face in ('laugh', 'goose'):
        for sd in (-1, 1):
            paste(c, custom(100, 50, lambda d, s: d.arc([7 * s, 7 * s, 93 * s, 90 * s], 195, 345, fill=255, width=int(14 * s)), INK, flat_=True), cx + sd * 82, ey)
    elif face == 'dull':
        bored_eyes(c, cx, ey, 82, 92, (206, 176, 160))
    else:
        eyes(c, cx, ey, 82, 86, {'smug': 'stern', 'soft': 'happy', 'cry': 'sad', 'talk': 'worried'}.get(face, face))
    for sd in (-1, 1):   # square glasses
        paste(c, custom(134, 116, lambda d, s: d.rounded_rectangle([5 * s, 5 * s, 129 * s, 111 * s], 26 * s, outline=255, width=int(10 * s)), (120, 92, 64), flat_=True), cx + sd * 82, ey)
    paste(c, rrect(40, 10, 5, (120, 92, 64), bevel=3), cx, ey - 6)
    paste(c, ellipse(46, 66, mixc(B_SKIN, (220, 140, 120), 0.4), bevel=16, spec=0.5), cx, cy + 52)
    if face == 'smug':
        paste(c, custom(130, 56, lambda d, s: d.arc([0, -50 * s, 130 * s, 48 * s], 20, 160, fill=255, width=int(12 * s)), (170, 70, 70), flat_=True), cx, cy + 122)
    elif face == 'dull':
        paste(c, ellipse(56, 34, MOUTH, bevel=6), cx, cy + 122)
    elif face == 'goose':
        paste(c, ellipse(170, 150, MOUTH, bevel=16, spec=0.2), cx, cy + 140)
        paste(c, ellipse(100, 54, (240, 110, 120), bevel=8), cx, cy + 184)
    elif face in ('talk', 'shock'):
        paste(c, ellipse(66, 66, MOUTH, bevel=8), cx, cy + 124)
    else:
        mouth(c, cx, cy + 122, 120, {'cry': 'sad', 'sad': 'sad', 'soft': 'soft', 'worried': 'sad'}.get(face, face))
    q = 170 if face in ('laugh', 'goose', 'soft', 'happy') else 80
    for sd in (-1, 1):
        paste(c, custom(84, 46, lambda d, s: d.ellipse([0, 0, 84 * s, 46 * s], fill=q), (255, 130, 130), flat_=True), cx + sd * 140, cy + 72)


@lru_cache(maxsize=48)
def beige(face='smug', arms=(12, 12), hold=False, color=0):
    """Madame Beige; hold = both arms bent forward to a book (drawn separately). color 1 = after: bright scarf."""
    c = Image.new('RGBA', (BW, BH), (0, 0, 0, 0))
    cx, by = BW // 2, BH
    for sd in (-1, 1):
        paste(c, rrect(70, 300, 30, (206, 182, 150), bevel=18), cx + sd * 74, by - 180)
        paste(c, rrect(180, 70, 32, (150, 122, 90), bevel=20, spec=0.8), cx + sd * 92, by - 36)
    if not hold:
        for sd, a in ((-1, arms[0]), (1, arms[1])):
            sp, _ = arm_sprite(330, 100, BEI_D, sd * a, B_SKIN, 54)
            paste(c, sp, cx + sd * 190, by - 1060)
    m = mask(640, 860, lambda d, s: d.polygon([(170 * s, 0), (470 * s, 0), (640 * s, 860 * s), (0, 860 * s)], fill=255))
    paste(c, shade(m, BEI, bevel=70, spec=0.35), cx, by - 700)
    paste(c, rrect(14, 780, 7, BEI_D, bevel=5), cx, by - 690)
    for k in range(4):
        paste(c, ellipse(46, 46, BEI_L, bevel=12, spec=0.9), cx + 36, by - 1000 + k * 170)
    paste(c, rrect(600, 44, 20, BEI_D, bevel=12), cx, by - 300)
    if hold:
        for sd in (-1, 1):
            sp, _ = arm_sprite(200, 100, BEI_D, -sd * 48, B_SKIN, 54)
            paste(c, sp, cx + sd * 210, by - 1000)
    if color:
        for k, sc in enumerate(((236, 66, 130), (255, 206, 60), (60, 190, 220))):
            paste(c, rrect(340 - k * 14, 44, 20, sc, bevel=14), cx, by - 1140 + k * 38)
    else:
        paste(c, rrect(300, 110, 50, BEI_L, bevel=30), cx, by - 1120)
    hy = by - 1380
    paste(c, ellipse(290, 250, B_HAIR, bevel=70, spec=0.45), cx, hy - 330)     # towering bun
    paste(c, ellipse(210, 170, B_HAIR, bevel=50, spec=0.45), cx, hy - 460) 
    paste(c, rrect(16, 330, 8, (236, 190, 90) if not color else (255, 90, 130), angle=62, bevel=5, spec=0.9), cx, hy - 340)   # knitting-needle hairpin
    paste(c, ellipse(500, 420, B_HAIR, bevel=90, spec=0.4), cx, hy - 60)
    for sd in (-1, 1):
        paste(c, ellipse(64, 86, B_SKIN), cx + sd * 206, hy + 20)
        paste(c, ellipse(36, 36, BEI_L, bevel=9, spec=1.0), cx + sd * 210, hy + 80)
    paste(c, rrect(400, 390, 150, B_SKIN, bevel=64, spec=0.4), cx, hy + 10)
    paste(c, custom(410, 120, lambda d, s: (d.pieslice([-10 * s, -120 * s, 215 * s, 120 * s], 0, 180, fill=255), d.pieslice([195 * s, -120 * s, 420 * s, 120 * s], 0, 180, fill=255)), B_HAIR, bevel=30, spec=0.4), cx, hy - 130)
    beige_face(c, cx, hy + 10, face)
    return c


@lru_cache(maxsize=4)
def book_closed(title=True):
    c = Image.new('RGBA', (760, 940), (0, 0, 0, 0))
    paste(c, rrect(640, 840, 24, (240, 232, 214), bevel=18), 400, 480)
    for k in range(6):
        paste(c, rrect(10, 800, 4, (214, 200, 176), bevel=2), 700 + k * 3 - 6, 480)
    paste(c, rrect(660, 880, 34, (176, 146, 106), bevel=30, spec=0.4), 370, 470)
    paste(c, rrect(560, 780, 24, (196, 168, 126), bevel=16, spec=0.3), 380, 470)
    d = ImageDraw.Draw(c)
    if title:
        for txt, y, sz in (('THE', 130, 50), ('COMPLETE', 200, 84), ('HISTORY', 300, 96), ('OF', 410, 50), ('CARPET', 470, 112)):
            f = ImageFont.truetype(FONT, sz)
            wd = f.getlength(txt)
            d.text((380 - wd / 2, y), txt, font=f, fill=(96, 70, 40, 255))
    # a rolled carpet emblem
    paste(c, rrect(300, 90, 40, (186, 110, 90), bevel=26), 370, 700)
    paste(c, ellipse(90, 90, (214, 150, 120), bevel=16), 510, 700)
    paste(c, ellipse(44, 44, (150, 84, 70), bevel=10), 510, 700)
    return c


@lru_cache(maxsize=4)
def book_open():
    """Open book seen from the front (cover towards us) for reading."""
    c = Image.new('RGBA', (900, 560), (0, 0, 0, 0))
    paste(c, rrect(860, 470, 20, (240, 232, 214), bevel=14), 450, 260)
    for sd in (-1, 1):
        paste(c, rrect(424, 500, 24, (176, 146, 106), angle=sd * 2, bevel=28, spec=0.4), 450 + sd * 216, 290)
        paste(c, rrect(340, 410, 18, (196, 168, 126), angle=sd * 2, bevel=14, spec=0.3), 450 + sd * 216, 290)
    paste(c, rrect(40, 500, 16, (150, 120, 84), bevel=14), 450, 290)
    d = ImageDraw.Draw(c)
    f = ImageFont.truetype(FONT, 74)
    d.text((666 - f.getlength('CARPET') / 2, 250), 'CARPET', font=f, fill=(96, 70, 40, 255))
    paste(c, rrect(180, 60, 26, (186, 110, 90), bevel=18), 234, 290)
    paste(c, ellipse(60, 60, (214, 150, 120), bevel=12), 320, 290)
    return c


@lru_cache(maxsize=1)
def giant_book():
    """The unabridged edition, open, pages towards us."""
    c = Image.new('RGBA', (1500, 1250), (0, 0, 0, 0))
    paste(c, rrect(1480, 1160, 40, (150, 120, 84), bevel=40), 750, 640)
    for sd in (-1, 1):
        paste(c, rrect(690, 1080, 30, (246, 238, 220), bevel=44, spec=0.2), 750 + sd * 350, 610)
        for k in range(13):
            paste(c, rrect(520 if k % 4 != 3 else 300, 20, 10, (196, 178, 148), bevel=4, spec=0.0), 750 + sd * 350 - (110 if k % 4 == 3 else 0), 200 + k * 66)
    d = ImageDraw.Draw(c)
    f = ImageFont.truetype(FONT, 60)
    for x, tx in ((400, 'BEIGE CARPET'), (1100, 'MORE CARPET')):
        d.rectangle([x - 270, 90, x + 270, 175], fill=(246, 238, 220, 255))
        d.text((x - f.getlength(tx) / 2, 96), tx, font=f, fill=(110, 84, 54, 255))
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=4)
def snowman(nose=True, broken=False):
    c = Image.new('RGBA', (600, 900), (0, 0, 0, 0))
    paste(c, ellipse(480, 420, (246, 250, 255), bevel=90, spec=0.2, amb=0.62), 300, 680)
    paste(c, ellipse(350, 320, (248, 251, 255), bevel=70, spec=0.2, amb=0.62), 300, 370)
    for y in (580, 670, 760):
        paste(c, ellipse(40, 40, (50, 46, 60), bevel=10, spec=0.8), 300, y)
    for sd in (-1, 1):
        paste(c, ellipse(44, 50, INK, bevel=10, spec=1.0), 300 + sd * 66, 330)
        paste(c, rrect(230, 22, 10, (120, 80, 50), angle=sd * 28, bevel=6), 300 + sd * 230 if sd < 0 else 530, 560)
    for k in range(5):
        a = math.radians(30 + k * 30)
        paste(c, ellipse(22, 22, INK, bevel=5), 300 + math.cos(a) * 86, 384 + math.sin(a) * 62)
    if nose:
        paste(c, carrot_spr(), 400, 376)
    paste(c, rrect(330, 60, 28, (230, 70, 90), bevel=18), 300, 516)
    paste(c, custom(250, 170, lambda d, s: d.pieslice([0, 0, 250 * s, 340 * s], 180, 360, fill=255), (90, 110, 210), bevel=34), 300, 170)
    paste(c, ellipse(80, 80, (255, 255, 255), bevel=20), 300, 80)
    return c


@lru_cache(maxsize=2)
def phone_spr():
    c = Image.new('RGBA', (460, 340), (0, 0, 0, 0))
    paste(c, rrect(380, 80, 40, (230, 60, 70), bevel=26, spec=0.9), 230, 80)
    for sd in (-1, 1):
        paste(c, rrect(110, 130, 40, (230, 60, 70), bevel=30, spec=0.9), 230 + sd * 140, 110)
    return c


BALL = ((236, 66, 130), (255, 206, 60), (60, 190, 220))


@lru_cache(maxsize=2)
def ball():
    m = mask(300, 300, lambda d, s: d.ellipse([0, 0, 300 * s, 300 * s], fill=255))
    base = np.zeros((300, 300, 3), np.float32)
    yy, xx = np.mgrid[0:300, 0:300]
    seg = ((np.arctan2(yy - 110, xx - 110) / (2 * np.pi) * 6) % 6).astype(int)
    pal = np.array([BALL[0], (255, 255, 255), BALL[1], (255, 255, 255), BALL[2], (255, 255, 255)], np.float32)
    base = pal[seg]
    sh = np.asarray(shade(m, (255, 255, 255), bevel=70, spec=0.3)).astype(np.float32)
    out = np.dstack([np.clip(base * sh[..., :3] / 235, 0, 255), sh[..., 3]]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


@lru_cache(maxsize=8)
def drawing(stage=0):
    """Crayon drawing. stage 0: friend has no face; 1: face; 2: face + dino hat."""
    S = 3
    im = Image.new('RGBA', (900 * S, 700 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([10 * S, 10 * S, 890 * S, 690 * S], 20 * S, fill=(255, 250, 232, 255), outline=(222, 208, 176, 255), width=6 * S)
    def ln(pts, col, w=12):
        d.line([(x * S, y * S) for x, y in pts], fill=col + (255,), width=w * S, joint='curve')
        for x, y in pts:
            d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=col + (255,))
    def circ(x, y, r, col, w=12, fill=None):
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=col + (255,), width=w * S, fill=fill)
    ln([(40, 620), (250, 608), (480, 624), (700, 610), (860, 620)], (110, 190, 90), 16)
    circ(790, 110, 46, (255, 190, 40), 14)
    for k in range(8):
        a = k * math.pi / 4
        ln([(790 + 64 * math.cos(a), 110 + 64 * math.sin(a)), (790 + 88 * math.cos(a), 110 + 88 * math.sin(a))], (255, 190, 40), 10)
    # the girl
    g = (190, 120, 60)
    circ(220, 250, 84, g)
    for sd in (-1, 1):
        circ(220 + sd * 108, 240, 34, g, 14)
        d.ellipse([(220 + sd * 32 - 9) * S, 228 * S, (220 + sd * 32 + 9) * S, 250 * S], fill=(60, 40, 40, 255))
    d.arc([180 * S, 230 * S, 260 * S, 300 * S], 20, 160, fill=(220, 60, 70, 255), width=10 * S)
    ln([(220, 336), (150, 500), (290, 500), (220, 336)], (236, 90, 140))
    ln([(190, 500), (186, 606)], g); ln([(250, 500), (254, 606)], g)
    ln([(210, 390), (120, 440)], g); ln([(232, 390), (340, 350)], g)
    # ball
    circ(450, 320, 48, (60, 150, 230), 12); ln([(406, 320), (494, 320)], (240, 80, 90), 10)
    # the friend
    b = (90, 110, 200)
    circ(660, 270, 84, b)
    ln([(660, 356), (660, 500)], b); ln([(660, 500), (610, 606)], b); ln([(660, 500), (710, 606)], b)
    ln([(660, 400), (556, 350)], b); ln([(660, 400), (760, 450)], b)
    if stage >= 1:
        for sd in (-1, 1):
            d.ellipse([(660 + sd * 32 - 11) * S, 246 * S, (660 + sd * 32 + 11) * S, 272 * S], fill=(40, 40, 50, 255))
        d.arc([612 * S, 246 * S, 708 * S, 326 * S], 15, 165, fill=(220, 60, 70, 255), width=12 * S)
    if stage >= 2:
        for k in range(4):
            x = 596 + k * 42; y = 160 - (16 if k in (1, 2) else 0)
            ln([(x - 16, y + 14), (x, y - 30), (x + 18, y + 14)], (255, 150, 40), 11)
        d.chord([566 * S, 148 * S, 754 * S, 316 * S], 188, 352, fill=(84, 196, 96, 255), outline=(50, 140, 70, 255), width=9 * S)
    return im.resize((900, 700), Image.LANCZOS)


@lru_cache(maxsize=2)
def crayon():
    c = Image.new('RGBA', (120, 460), (0, 0, 0, 0))
    paste(c, rrect(64, 330, 14, (255, 190, 50), bevel=18, spec=0.7), 60, 200)
    paste(c, rrect(66, 50, 14, (240, 120, 140), bevel=14), 60, 36)
    paste(c, poly([(0, 0), (64, 0), (32, 80)], (244, 214, 170), bevel=10)[0], 60, 402)
    paste(c, poly([(0, 0), (24, 0), (12, 30)], (50, 50, 60), bevel=4)[0], 60, 430)
    return c


@lru_cache(maxsize=8)
def girl(face='happy'):
    """Little Beige, seven years old, pigtails and a colourful dress."""
    c = Image.new('RGBA', (700, 1000), (0, 0, 0, 0))
    cx = 350
    for sd in (-1, 1):
        paste(c, rrect(70, 190, 30, B_SKIN, bevel=20), cx + sd * 56, 870)
        paste(c, rrect(120, 60, 28, (236, 80, 110), bevel=18, spec=0.8), cx + sd * 62, 960)
        sp, _ = arm_sprite(170, 74, B_SKIN, sd * 14, B_SKIN, 40)
        paste(c, sp, cx + sd * 130, 590)
        paste(c, ellipse(130, 190, B_HAIR, angle=sd * 24, bevel=40, spec=0.5), cx + sd * 240, 330)
        paste(c, ellipse(60, 60, (255, 120, 150), bevel=16, spec=0.9), cx + sd * 196, 260)
    paste(c, poly([(90, 0), (250, 0), (340, 300), (0, 300)], (255, 150, 180), bevel=40, spec=0.4)[0], cx, 680)
    for x, y in ((-60, 640), (40, 690), (-20, 780), (90, 780), (-110, 790)):
        paste(c, ellipse(34, 34, (255, 240, 120), bevel=8), cx + x, y)
    paste(c, rrect(340, 320, 130, B_SKIN, bevel=56), cx, 350)
    paste(c, custom(380, 190, lambda d, s: d.pieslice([0, 0, 380 * s, 380 * s], 180, 360, fill=255), B_HAIR, bevel=46, spec=0.45), cx, 246)
    eyes(c, cx, 370, 68, 74, face)
    mouth(c, cx, 460, 90, face)
    return c


@lru_cache(maxsize=4)
def popcorn(mood='laugh'):
    c = Image.new('RGBA', (700, 640), (0, 0, 0, 0))
    rnd = random.Random(2)
    pts = [(-170, 40, 210), (170, 30, 220), (-110, -120, 230), (100, -130, 240), (0, 90, 260), (-20, -190, 180), (-190, -60, 170), (200, -70, 170)]
    for x, y, r in pts:
        paste(c, ellipse(r, r * 0.92, (255, 246, 214), bevel=54, spec=0.3, amb=0.6), 350 + x, 330 + y)
    for x, y in ((-210, 100), (200, 110), (60, -240), (-140, -200), (0, 200)):
        paste(c, ellipse(70, 46, (250, 200, 90), angle=rnd.uniform(-40, 40), bevel=16), 350 + x, 330 + y)
    paste(c, ellipse(330, 300, (255, 250, 226), bevel=70, spec=0.3, amb=0.6), 350, 330)
    eyes(c, 350, 300, 74, 84, mood)
    mouth(c, 350, 400, 110, mood)
    for sd in (-1, 1):
        paste(c, custom(70, 38, lambda d, s: d.ellipse([0, 0, 70 * s, 38 * s], fill=170), (255, 130, 130), flat_=True), 350 + sd * 130, 370)
    paste(c, custom(80, 90, lambda d, s: d.arc([10 * s, 10 * s, 70 * s, 80 * s], 90, 320, fill=255, width=int(16 * s)), (150, 90, 50), bevel=6), 360, 70)
    return c


@lru_cache(maxsize=1)
def kernel():
    return ellipse(90, 80, (255, 246, 214), bevel=24, spec=0.3, amb=0.6)
