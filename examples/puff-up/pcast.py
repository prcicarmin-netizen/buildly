"""Puff story cast: June (hero, bob haircut + red headband), Hop (tiny brave frog with a red bandana),
Mister Gotcha (tall jack-in-the-box man on a spring), his big box, the spider puppet, props."""
from glow_cast import *
from fl_cast import eyes, mouth
from ys_cast import dog

J_SKIN = (176, 116, 82)
J_HAIR = (36, 26, 30)
J_HAIR_L = (62, 46, 52)
BAND = (236, 60, 70)
TEE = (130, 90, 220)
TEE_D = (100, 66, 186)
JSHORT = (255, 196, 60)
JSHOE = (240, 80, 90)
FROG = (110, 206, 90)
FROG_D = (70, 160, 66)
FROG_B = (214, 240, 150)
G_COAT = (250, 196, 40)
G_COAT2 = (150, 70, 200)
G_SKIN = (246, 214, 196)
G_HAIR = (232, 90, 60)
BOX = (226, 64, 70)
BOX_D = (180, 40, 56)


# ------------------------------------------------------------------ June
@lru_cache(maxsize=48)
def june_head(face='happy'):
    W, H = 760, 800
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 470
    paste(c, rrect(500, 470, 200, J_HAIR, bevel=80, spec=0.35), cx, cy - 10)       # bob, behind
    for sd in (-1, 1):
        paste(c, ellipse(72, 90, J_SKIN), cx + sd * 196, cy + 20)
    paste(c, rrect(392, 360, 130, J_SKIN, bevel=60), cx, cy)
    for sd in (-1, 1):   # side bob curtains
        paste(c, rrect(120, 330, 56, J_HAIR_L, bevel=40, spec=0.35), cx + sd * 214, cy + 30)
    paste(c, rrect(420, 150, 70, J_HAIR, bevel=50, spec=0.4), cx, cy - 170)          # bangs
    for k in range(5):
        paste(c, ellipse(110, 90, J_HAIR_L if k % 2 else J_HAIR, bevel=30, spec=0.4), cx - 170 + k * 85, cy - 110)
    paste(c, custom(460, 140, lambda d, s: d.arc([0, 0, 460 * s, 240 * s], 190, 350, fill=255, width=int(34 * s)), BAND, bevel=12, spec=0.8), cx, cy - 214)
    paste(c, ellipse(110, 80, BAND, bevel=24, spec=0.8), cx + 150, cy - 236)   # bow
    paste(c, ellipse(110, 80, BAND, bevel=24, spec=0.8), cx + 240, cy - 250)
    paste(c, ellipse(46, 46, (200, 40, 56), bevel=12, spec=0.8), cx + 195, cy - 240)
    nico_face(c, cx, cy, face)
    paste(c, ellipse(44, 34, (150, 92, 64), bevel=12, spec=0.5), cx, cy + 42)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=120), (255, 110, 120), flat_=True), cx + sd * 136, cy + 62)
    return c


@lru_cache(maxsize=48)
def june_body(arms=(8, 8), shoes=True):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for sd in (-1, 1):
        paste(c, rrect(96, 190, 36, J_SKIN, bevel=22), cx + sd * 62, 620)
        paste(c, rrect(118, 40, 16, (250, 250, 250), bevel=10), cx + sd * 64, 700)
        if shoes:
            paste(c, rrect(150, 70, 32, JSHOE, bevel=20, spec=0.9), cx + sd * 72, 738)
            paste(c, rrect(150, 18, 8, (250, 250, 250), bevel=6), cx + sd * 72, 764)
        else:
            paste(c, rrect(120, 60, 28, (250, 250, 250), bevel=20, spec=0.5), cx + sd * 66, 736)
    paste(c, rrect(300, 150, 50, JSHORT, bevel=40, spec=0.45), cx, 540)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, (hx, hy) = arm_sprite(200, 92, TEE, sd * a, J_SKIN, 46)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(330, 300, 90, TEE, bevel=56, spec=0.4), cx, 410)
    paste(c, custom(120, 110, lambda d, s: d.polygon([(60 * s, 0), (74 * s, 40 * s), (118 * s, 42 * s), (82 * s, 68 * s), (96 * s, 110 * s), (60 * s, 84 * s), (24 * s, 110 * s), (38 * s, 68 * s), (2 * s, 42 * s), (46 * s, 40 * s)], fill=255), (255, 220, 80), bevel=14, spec=0.8), cx, 420)
    paste(c, rrect(120, 30, 14, TEE_D, bevel=8), cx, 280)
    return c


@lru_cache(maxsize=48)
def june_puffed(face='shock', lvl=4, shoes=True):
    """Round balloon June. lvl 1..4."""
    q = lvl / 4
    W, H = 1300, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    R = int(420 + 520 * q)
    by = H - 90 - R // 2
    for sd in (-1, 1):   # stubby legs
        paste(c, rrect(90, 120, 36, J_SKIN, bevel=22), cx + sd * 90, H - 110)
        paste(c, rrect(150, 64, 30, JSHOE if shoes else (250, 250, 250), bevel=20, spec=0.9), cx + sd * 100, H - 40)
    for sd in (-1, 1):   # stubby arms sticking out
        paste(c, rrect(150, 64, 30, TEE_D, angle=sd * -20, bevel=20), cx + sd * (R // 2 + 20), by - R * 0.05)
        paste(c, ellipse(70, 70, J_SKIN, bevel=20), cx + sd * (R // 2 + 90), by - R * 0.1)
    paste(c, ellipse(R, int(R * 0.95), TEE, bevel=int(R * 0.18), spec=0.9), cx, by)
    paste(c, ellipse(int(R * 0.22), int(R * 0.14), (255, 255, 255), bevel=20, spec=1.0), cx - R * 0.24, by - R * 0.3)
    paste(c, rrect(int(R * 0.7), int(R * 0.18), 40, JSHORT, bevel=30, spec=0.5), cx, by + R * 0.36)
    h = june_head(face)
    hs = 0.95
    h = h.resize((int(h.size[0] * hs), int(h.size[1] * hs)), Image.LANCZOS)
    paste(c, h, cx, by - R * 0.42 - 170)
    return c


def june(face='happy', arms=(8, 8), tilt=0.0, shoes=True):
    body = june_body(tuple(int(a) for a in arms), shoes)
    head = june_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 790)
    return c


JUNE_FACE = 720
JUNE_TOP = 1105


# ------------------------------------------------------------------ Hop the frog
@lru_cache(maxsize=48)
def hop(mood='happy', lvl=0, blink=False):
    """Little green frog with a red bandana. lvl 0 = normal, 1..4 puffed balloon. Bottom centre = feet."""
    q = lvl / 4
    W, H = 900, 1000
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    bw, bh = int(300 + 520 * q), int(230 + 560 * q)
    by = H - 40 - bh // 2
    # little red hero cape behind the body
    paste(c, poly([(bw * 0.25, 0), (bw * 0.75, 0), (bw * 0.95, bh * 0.9), (bw * 0.05, bh * 0.9)], BAND, bevel=30, spec=0.6)[0], cx + bw * 0.12, by + bh * 0.05)
    for sd in (-1, 1):   # feet
        paste(c, ellipse(150, 60, FROG_D, angle=sd * 10, bevel=18, spec=0.6), cx + sd * (bw * 0.32), H - 40)
    for sd in (-1, 1):   # arms
        paste(c, rrect(44, 120, 20, FROG_D, angle=sd * 30, bevel=12), cx + sd * bw * 0.42, by + bh * 0.12)
    paste(c, ellipse(bw, bh, FROG, bevel=int(40 + 50 * q), spec=0.8), cx, by)
    paste(c, ellipse(int(bw * 0.62), int(bh * 0.55), FROG_B, bevel=30, spec=0.5), cx, by + bh * 0.16)
    ey = by - bh * 0.44
    for sd in (-1, 1):   # eye bumps on top
        paste(c, ellipse(150, 140, FROG, bevel=34, spec=0.8), cx + sd * 92, ey)
        if blink or mood in ('laugh', 'calm'):
            paste(c, custom(90, 40, lambda d, s: d.arc([0, -30 * s, 90 * s, 40 * s], 20, 160, fill=255, width=int(14 * s)), INK, flat_=True), cx + sd * 92, ey + 6)
        else:
            big = 1.2 if mood in ('shock', 'scared') else 1.0
            paste(c, ellipse(int(108 * big), int(108 * big), (255, 255, 255), bevel=14, spec=0.5), cx + sd * 92, ey)
            paste(c, ellipse(int(50 * big), int(58 * big), INK, bevel=8, spec=1.0), cx + sd * 92 + sd * 6, ey + 6)
            glint(c, cx + sd * 92 - 6, ey - 8, 9)
            if mood in ('determined', 'angry', 'stern'):
                paste(c, rrect(90, 20, 9, FROG_D, angle=sd * 22, bevel=5), cx + sd * 92, ey - 58)
    mouth(c, cx, ey + 110, 120, {'calm': 'happy', 'determined': 'happy'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(56, 30, lambda d, s: d.ellipse([0, 0, 56 * s, 30 * s], fill=160), (255, 120, 140), flat_=True), cx + sd * 120, ey + 90)
    return c


# ------------------------------------------------------------------ Mister Gotcha
def gotcha_face(c, cx, cy, face):
    ey = cy - 30
    em = {'grin': 'happy', 'smug': 'happy', 'yell': 'angry', 'frown': 'angry', 'scared': 'scared', 'sad': 'sad', 'shock': 'shock',
          'laugh': 'laugh', 'happy': 'happy', 'worried': 'worried'}.get(face, 'happy')
    if face in ('laugh', 'happy'):
        for sd in (-1, 1):
            paste(c, custom(90, 40, lambda d, s: d.arc([0, -30 * s, 90 * s, 40 * s], 20, 160, fill=255, width=int(14 * s)), INK, flat_=True), cx + sd * 70, ey)
    else:
        eyes(c, cx, ey, 70, 84, em)
    an = {'grin': 18, 'smug': 22, 'yell': 30, 'frown': 30, 'scared': -18, 'sad': -22, 'shock': -10, 'worried': -20}.get(face, 0)
    for sd in (-1, 1):   # bushy orange eyebrows
        paste(c, rrect(110, 34, 16, G_HAIR, angle=sd * an, bevel=10, spec=0.4), cx + sd * 72, ey - 78)
    paste(c, ellipse(80, 70, (240, 90, 90), bevel=24, spec=0.9), cx, cy + 50)   # round red nose
    mm = {'grin': 'cheer', 'smug': 'happy', 'yell': 'shock', 'frown': 'sad', 'scared': 'scared', 'sad': 'sad', 'shock': 'shock', 'laugh': 'laugh',
          'happy': 'cheer', 'worried': 'sad'}.get(face, 'happy')
    mouth(c, cx, cy + 140, 170 if mm in ('cheer', 'laugh') else 120, mm)
    for sd in (-1, 1):
        paste(c, custom(70, 40, lambda d, s: d.ellipse([0, 0, 70 * s, 40 * s], fill=120), (255, 110, 140), flat_=True), cx + sd * 130, cy + 70)


GW, GH = 1100, 1500


@lru_cache(maxsize=48)
def gotcha(face='grin', arms=(30, 30), puffed=False):
    """Upper half of Mister Gotcha (he lives on a spring). Bottom centre = coat hem (spring top)."""
    c = Image.new('RGBA', (GW, GH), (0, 0, 0, 0))
    cx = GW // 2
    bw = 760 if puffed else 520
    m = mask(bw, 760, lambda d, s: d.polygon([(bw * 0.3 * s, 0), (bw * 0.7 * s, 0), (bw * s, 760 * s), (0, 760 * s)], fill=255))
    if puffed:
        m = mask(bw, 760, lambda d, s: d.ellipse([0, 0, bw * s, 760 * s], fill=255))
    paste(c, shade(m, G_COAT, bevel=60, spec=0.5), cx, GH - 380)
    for k in range(5):   # zigzag purple trim
        y = GH - 640 + k * 130
        paste(c, custom(bw * 0.8 if not puffed else bw * 0.86, 60, lambda d, s, ww=(bw * 0.8): d.line([(x * s, (0 if (i % 2) else 50) * s) for i, x in enumerate(range(0, int(ww) + 1, int(ww // 8)))], fill=255, width=int(22 * s)), G_COAT2, bevel=8, spec=0.6), cx, y)
    for k in range(3):
        paste(c, ellipse(56, 56, (255, 255, 255), bevel=14, spec=1.0), cx, GH - 600 + k * 170)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, (hx, hy) = arm_sprite(360, 84, G_COAT2, sd * a, (250, 250, 250), 56)
        paste(c, sp, cx + sd * (150 if not puffed else 280), GH - 700)
    # ruffled collar
    for k in range(7):
        paste(c, ellipse(130, 90, (255, 255, 255), bevel=24, spec=0.6), cx - 270 + k * 90, GH - 770)
    cy = GH - 1060
    for sd in (-1, 1):
        paste(c, ellipse(70, 96, G_SKIN), cx + sd * 175, cy + 10)
    paste(c, rrect(340, 420, 150, G_SKIN, bevel=60, spec=0.45), cx, cy)
    for sd in (-1, 1):   # wild orange hair tufts
        for k in range(3):
            paste(c, ellipse(130, 110, G_HAIR, bevel=34, spec=0.4), cx + sd * (190 + k * 30), cy - 120 + k * 80)
    gotcha_face(c, cx, cy, face)
    # floppy two-point hat with bells
    paste(c, poly([(0, 220), (120, 0), (220, 160), (330, 0), (440, 220)], G_COAT2, bevel=40, spec=0.6)[0], cx, cy - 290)
    for dx in (-220, 210):
        paste(c, ellipse(70, 70, G_COAT, bevel=20, spec=1.0), cx + dx, cy - 400)
    paste(c, rrect(440, 60, 28, G_COAT, bevel=20, spec=0.6), cx, cy - 190)
    return c


GOT_HEAD = GH - 1060   # head centre above hem
GOT_FACE_Y = 1060


@lru_cache(maxsize=8)
def spring_spr(n=8, length=600):
    c = Image.new('RGBA', (260, max(40, int(length)) + 40), (0, 0, 0, 0))
    seg = max(1, length / n)
    for k in range(n):
        paste(c, ellipse(240, 70, (190, 194, 210), bevel=20, spec=1.0), 130, 20 + k * seg + seg / 2)
        paste(c, ellipse(180, 30, (120, 124, 140), bevel=6), 130, 14 + k * seg + seg / 2)
    return c


@lru_cache(maxsize=8)
def box_spr(open_=True):
    """The giant red jack-in-the-box. 1000x1000, bottom centre. open_ -> lid flipped up."""
    W, Hh = 1200, 1200
    c = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    cx = 500
    paste(c, rrect(760, 760, 60, BOX, bevel=70, spec=0.6), cx, Hh - 380)
    for k, (dx, dy) in enumerate(((-180, -180), (180, -180), (0, 0), (-180, 180), (180, 180))):
        paste(c, custom(160, 160, lambda d, s: d.polygon([(80 * s, 0), (100 * s, 58 * s), (160 * s, 60 * s), (112 * s, 96 * s), (130 * s, 160 * s), (80 * s, 122 * s), (30 * s, 160 * s), (48 * s, 96 * s), (0, 60 * s), (60 * s, 58 * s)], fill=255), (255, 214, 60), bevel=16, spec=0.8), cx + dx, Hh - 380 + dy)
    paste(c, rrect(800, 70, 30, (255, 214, 60), bevel=20, spec=0.8), cx, Hh - 760)
    # crank on the side
    paste(c, rrect(160, 40, 18, (160, 160, 176), bevel=10, spec=1.0), cx + 450, Hh - 400)
    paste(c, rrect(40, 180, 18, (160, 160, 176), bevel=10, spec=1.0), cx + 520, Hh - 470)
    paste(c, ellipse(80, 80, (60, 160, 220), bevel=20, spec=1.0), cx + 520, Hh - 560)
    if open_:
        paste(c, rrect(780, 60, 26, BOX_D, angle=-70, bevel=20, spec=0.6), cx - 400, Hh - 1000)
    else:
        paste(c, rrect(800, 80, 30, BOX_D, bevel=20, spec=0.6), cx, Hh - 790)
    return c


@lru_cache(maxsize=8)
def spider(mood='grin', blink=False):
    """Giant fuzzy puppet spider (a puppet: googly eyes, stitched smile). 1200x900 centre."""
    W, Hh = 1300, 1000
    c = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    cx, cy = W // 2, 460
    for sd in (-1, 1):
        for k in range(4):
            a = -40 + k * 26
            paste(c, rrect(440, 56, 28, (60, 50, 70), angle=sd * a, bevel=18, spec=0.5), cx + sd * 330, cy + 40 + k * 70)
            paste(c, ellipse(70, 70, (180, 90, 220), bevel=18, spec=0.8), cx + sd * 540, cy + 40 + k * 70 + sd * math.sin(math.radians(-sd * a)) * 0 - (math.tan(math.radians(a)) * 0))
    rnd = random.Random(3)
    for k in range(40):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(0, 260)
        paste(c, ellipse(130, 130, (46 + rnd.randint(0, 20), 40, 56), bevel=30, spec=0.3), cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8)
    paste(c, ellipse(600, 520, (70, 60, 84), bevel=90, spec=0.4), cx, cy)
    for sd in (-1, 1):
        paste(c, ellipse(170, 170, (255, 255, 255), bevel=20, spec=0.6), cx + sd * 110, cy - 60)
        if blink:
            paste(c, rrect(120, 20, 10, INK), cx + sd * 110, cy - 60)
        else:
            paste(c, ellipse(70, 70, INK, bevel=8, spec=1.0), cx + sd * 110 + sd * 20, cy - 40)
    if mood == 'hug':
        mouth(c, cx, cy + 110, 160, 'cheer')
    else:
        mouth(c, cx, cy + 110, 180, 'cheer')
        for sd in (-1, 1):
            paste(c, poly([(0, 0), (40, 0), (20, 60)], (255, 255, 255), bevel=8)[0], cx + sd * 40, cy + 120)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=4)
def mouse_spr():
    c = Image.new('RGBA', (360, 240), (0, 0, 0, 0))
    paste(c, custom(160, 80, lambda d, s: d.arc([0, 0, 160 * s, 120 * s], 180, 300, fill=255, width=int(12 * s)), (230, 150, 170), flat_=True), 70, 170)
    paste(c, ellipse(220, 150, (190, 190, 205), bevel=36, spec=0.6), 190, 160)
    paste(c, ellipse(90, 90, (210, 210, 222), bevel=20, spec=0.6), 230, 70)
    paste(c, ellipse(60, 60, (255, 180, 200), bevel=14), 230, 70)
    paste(c, ellipse(30, 30, INK, bevel=4, spec=1.0), 290, 140)
    paste(c, ellipse(30, 26, (255, 120, 150), bevel=6), 320, 170)
    return c


@lru_cache(maxsize=4)
def tv_spr(scary=True):
    c = Image.new('RGBA', (700, 620), (0, 0, 0, 0))
    paste(c, rrect(700, 500, 50, (70, 66, 86), bevel=40, spec=0.6), 350, 290)
    paste(c, rrect(580, 380, 30, (30, 30, 50) if scary else (120, 180, 255)), 350, 290)
    if scary:   # a cartoon ghost on the screen
        paste(c, custom(220, 260, lambda d, s: d.pieslice([0, 0, 220 * s, 300 * s], 180, 360, fill=255) or d.rectangle([0, 150 * s, 220 * s, 260 * s], fill=255), (240, 240, 255), bevel=30, spec=0.4), 350, 300)
        for sd in (-1, 1):
            paste(c, ellipse(40, 56, INK), 350 + sd * 46, 260)
        paste(c, ellipse(56, 70, INK), 350, 340)
    for sd in (-1, 1):
        paste(c, rrect(30, 90, 12, (70, 66, 86), angle=sd * 20, bevel=8), 350 + sd * 240, 580)
    return c


@lru_cache(maxsize=4)
def button_s():
    c = Image.new('RGBA', (90, 90), (0, 0, 0, 0))
    paste(c, ellipse(80, 80, (255, 220, 90), bevel=20, spec=1.0), 45, 45)
    for dx, dy in ((-12, -12), (12, -12), (-12, 12), (12, 12)):
        paste(c, ellipse(14, 14, (160, 110, 40)), 45 + dx, 45 + dy)
    return c


@lru_cache(maxsize=4)
def sausages(n=7):
    c = Image.new('RGBA', (160 * n, 200), (0, 0, 0, 0))
    for k in range(n):
        paste(c, rrect(150, 80, 40, (200, 100, 80), angle=8 * (-1) ** k, bevel=26, spec=0.8), 80 + k * 150, 100 + 20 * (-1) ** k)
    return c


@lru_cache(maxsize=2)
def clock_tower():
    c = Image.new('RGBA', (700, 2400), (0, 0, 0, 0))
    paste(c, rrect(560, 2000, 30, (220, 200, 180), bevel=40, spec=0.4), 350, 1400)
    for k in range(8):
        paste(c, rrect(560, 20, 6, (190, 170, 150)), 350, 500 + k * 240)
    paste(c, poly([(0, 300), (300, 0), (600, 300)], (190, 80, 80), bevel=40, spec=0.6)[0], 350, 300)
    paste(c, ellipse(400, 400, (255, 250, 236), bevel=30, spec=0.6), 350, 700)
    paste(c, rrect(20, 150, 10, INK), 350, 640)
    paste(c, rrect(110, 20, 10, INK, angle=30), 390, 730)
    paste(c, rrect(220, 300, 100, (110, 70, 50), bevel=30), 350, 2250)
    return c


@lru_cache(maxsize=2)
def window_spr():
    c = Image.new('RGBA', (700, 800), (0, 0, 0, 0))
    paste(c, rrect(700, 800, 40, (160, 110, 70), bevel=30, spec=0.6), 350, 400)
    paste(c, rrect(600, 700, 20, (170, 210, 255)), 350, 400)
    paste(c, rrect(600, 24, 8, (160, 110, 70)), 350, 400)
    paste(c, rrect(24, 700, 8, (160, 110, 70)), 350, 400)
    return c


@lru_cache(maxsize=2)
def lamp_spr(broken=False):
    c = Image.new('RGBA', (400, 900), (0, 0, 0, 0))
    paste(c, rrect(30, 600, 14, (90, 80, 70), bevel=10, spec=0.8), 200, 560)
    paste(c, ellipse(240, 60, (90, 80, 70), bevel=16), 200, 870)
    shade_ = poly([(80, 0), (240, 0), (320, 260), (0, 260)], (255, 200, 120), bevel=40, spec=0.6)[0]
    if broken:
        shade_ = shade_.rotate(40, expand=True, resample=Image.BICUBIC)
    paste(c, shade_, 200 + (60 if broken else 0), 160)
    return c


@lru_cache(maxsize=4)
def puffy_house(lvl=0, col=(190, 225, 255)):
    """A house; lvl 0..4 puffs it into a round balloon house."""
    q = lvl / 4
    W, Hh = 1500, 1500
    c = Image.new('RGBA', (W, Hh), (0, 0, 0, 0))
    cx = W // 2
    bw, bh = int(800 + 500 * q), int(700 + 400 * q)
    by = Hh - bh // 2
    if q > 0:
        paste(c, ellipse(bw, bh, col, bevel=120, spec=0.8), cx, by)
    else:
        paste(c, rrect(bw, bh, 40, col, bevel=40, spec=0.5), cx, by)
    paste(c, poly([(0, 320), (bw * 0.5, 0), (bw, 320)], (220, 90, 90), bevel=50, spec=0.6)[0], cx, by - bh * 0.5 - 120 + 80 * q)
    for sd in (-1, 1):
        paste(c, rrect(200, 200, 30, (255, 240, 160), bevel=20, spec=0.8), cx + sd * bw * 0.24, by - bh * 0.1)
        paste(c, rrect(200, 16, 6, (150, 110, 80)), cx + sd * bw * 0.24, by - bh * 0.1)
    paste(c, rrect(180, 300, 60, (150, 96, 60), bevel=30), cx, Hh - 150)
    return c


@lru_cache(maxsize=4)
def party_banner():
    c = Image.new('RGBA', (1400, 300), (0, 0, 0, 0))
    cols = [(255, 90, 110), (255, 200, 60), (90, 200, 140), (110, 150, 255), (200, 110, 255)]
    paste(c, custom(1400, 100, lambda d, s: d.arc([0, -100 * s, 1400 * s, 100 * s], 0, 180, fill=255, width=int(10 * s)), (120, 100, 90), flat_=True), 700, 60)
    for k in range(11):
        x = 70 + k * 126
        y = 40 + 50 * math.sin(k / 10 * math.pi)
        paste(c, poly([(0, 0), (90, 0), (45, 130)], cols[k % 5], bevel=14, spec=0.6)[0], x, y + 70)
    return c
