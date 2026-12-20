"""Sing story cast: Rosa (hero, two puffy pigtails, yellow star dress), Wobble (raspberry jelly cube with a cherry),
Mister Hush (very tall, long slate coat, giant fluffy lavender earmuffs), props."""
from pcast import *
from fl_cast import eyes, mouth, nico_face

R_SKIN = (238, 186, 150)
R_HAIR = (150, 64, 40)
R_HAIR_L = (182, 90, 58)
R_TIE = (70, 200, 220)
DRESS = (255, 200, 50)
DRESS_D = (236, 160, 30)
TIGHTS = (90, 120, 230)
RSHOE = (236, 70, 110)
JELLY = (240, 66, 120)
JELLY_L = (255, 140, 180)
JELLY_D = (200, 40, 96)
H_COAT = (70, 86, 120)
H_COAT_D = (52, 64, 96)
H_SKIN = (240, 214, 190)
H_HAIR = (210, 210, 222)
MUFF = (196, 150, 255)
MUFF_D = (150, 110, 220)


def lerp(a, b, x):
    return a + (b - a) * x


# ------------------------------------------------------------------ Rosa
@lru_cache(maxsize=48)
def rosa_head(face='happy'):
    W, H = 900, 800
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 470
    for sd in (-1, 1):   # puffy pigtails, behind
        paste(c, ellipse(230, 250, R_HAIR, bevel=70, spec=0.45), cx + sd * 300, cy - 60)
        paste(c, ellipse(90, 70, R_HAIR_L, bevel=24, spec=0.6), cx + sd * 290, cy - 110)
        paste(c, ellipse(80, 80, R_TIE, bevel=22, spec=0.9), cx + sd * 210, cy - 90)
    paste(c, ellipse(480, 360, R_HAIR, bevel=90, spec=0.35), cx, cy - 80)
    for sd in (-1, 1):
        paste(c, ellipse(72, 90, R_SKIN), cx + sd * 196, cy + 20)
    paste(c, rrect(392, 360, 140, R_SKIN, bevel=60), cx, cy)
    # side-swept fringe
    paste(c, custom(420, 170, lambda d, s: d.pieslice([-60 * s, -150 * s, 470 * s, 170 * s], 0, 180, fill=255), R_HAIR, bevel=40, spec=0.4), cx + 10, cy - 200)
    paste(c, ellipse(120, 60, R_HAIR_L, angle=-20, bevel=20, spec=0.6), cx - 80, cy - 205)
    nico_face(c, cx, cy, face)
    paste(c, ellipse(40, 30, (206, 140, 110), bevel=12, spec=0.5), cx, cy + 42)
    for k in range(3):   # freckles
        for sd in (-1, 1):
            paste(c, ellipse(14, 14, (196, 120, 90), bevel=4), cx + sd * (110 + k * 22), cy + 40 + (k % 2) * 14)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=110), (255, 110, 120), flat_=True), cx + sd * 136, cy + 66)
    return c


@lru_cache(maxsize=48)
def rosa_body(arms=(8, 8)):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for sd in (-1, 1):
        paste(c, rrect(90, 200, 36, TIGHTS, bevel=22), cx + sd * 60, 620)
        paste(c, rrect(150, 72, 32, RSHOE, bevel=20, spec=0.9), cx + sd * 72, 738)
        paste(c, ellipse(36, 36, (255, 255, 255), bevel=8, spec=1.0), cx + sd * 72, 724)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 86, DRESS_D, sd * a, R_SKIN, 46)
        paste(c, spr, cx + sd * 140, 336)
    m = mask(400, 360, lambda d, s: d.polygon([(110 * s, 0), (290 * s, 0), (400 * s, 360 * s), (0, 360 * s)], fill=255))
    paste(c, shade(m, DRESS, bevel=50, spec=0.45), cx, 450)
    paste(c, rrect(400, 40, 20, DRESS_D, bevel=12), cx, 616)
    for (x, y) in ((-80, 400), (70, 470), (-20, 560), (110, 380)):   # music-note print
        paste(c, ellipse(34, 28, (236, 70, 110), angle=-20, bevel=8), cx + x, y)
        paste(c, rrect(9, 50, 4, (236, 70, 110), bevel=3), cx + x + 14, y - 22)
    paste(c, rrect(150, 30, 14, DRESS_D, bevel=8), cx, 280)
    return c


def rosa(face='happy', arms=(8, 8), tilt=0.0):
    body = rosa_body(tuple(int(a) for a in arms))
    head = rosa_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 790)
    return c


ROSA_FACE = 720   # face centre above feet (at s=1)


# ------------------------------------------------------------------ Wobble the jelly
@lru_cache(maxsize=48)
def wobble(mood='happy', blink=False):
    """Raspberry jelly cube with a cherry. Bottom centre = base."""
    W, H = 700, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, ellipse(540, 90, (250, 250, 250), bevel=20, spec=0.6), cx, H - 50)     # little plate
    bw, bh = 440, 400
    by = H - 80 - bh // 2
    m = mask(bw, bh, lambda d, s: d.rounded_rectangle([0, 0, bw * s, bh * s], 90 * s, fill=255))
    paste(c, shade(m, JELLY, bevel=90, spec=1.0, shin=40), cx, by)
    paste(c, rrect(bw - 70, 70, 34, JELLY_L, bevel=24, spec=1.0), cx, by - bh // 2 + 46)   # top face
    for k in range(4):   # ridges
        paste(c, rrect(16, bh - 120, 8, JELLY_D, bevel=6), cx - 150 + k * 100, by + 30)
    paste(c, ellipse(70, 120, (255, 220, 235), angle=-14, bevel=20, spec=1.0), cx - 150, by - 40)   # big gloss
    # cherry
    paste(c, custom(70, 110, lambda d, s: d.arc([0, 0, 140 * s, 200 * s], 180, 260, fill=255, width=int(14 * s)), (90, 160, 70), bevel=6), cx + 40, by - bh // 2 - 90)
    paste(c, ellipse(110, 104, (220, 30, 50), bevel=30, spec=1.0), cx + 10, by - bh // 2 - 20)
    ey = by - 10
    if blink or mood in ('laugh', 'calm', 'giggle'):
        for sd in (-1, 1):
            paste(c, custom(90, 40, lambda d, s: d.arc([0, -30 * s, 90 * s, 40 * s], 20, 160, fill=255, width=int(14 * s)), INK, flat_=True), cx + sd * 90, ey)
    else:
        big = 1.22 if mood in ('shock', 'scared') else 1.0
        for sd in (-1, 1):
            paste(c, ellipse(int(104 * big), int(116 * big), (255, 255, 255), bevel=14, spec=0.5), cx + sd * 90, ey)
            paste(c, ellipse(int(52 * big), int(62 * big), INK, bevel=8, spec=1.0), cx + sd * 90 + sd * 4, ey + 8)
            glint(c, cx + sd * 90 - 8, ey - 8, 10)
            if mood in ('sad', 'worried'):
                paste(c, rrect(80, 18, 8, JELLY_D, angle=-sd * 20, bevel=5), cx + sd * 90, ey - 76)
    mouth(c, cx, ey + 110, 110, {'calm': 'happy', 'giggle': 'laugh', 'worried': 'sad'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(60, 30, lambda d, s: d.ellipse([0, 0, 60 * s, 30 * s], fill=170), (255, 200, 220), flat_=True), cx + sd * 150, ey + 80)
    return c


# ------------------------------------------------------------------ Mister Hush
@lru_cache(maxsize=8)
def muffs(col=MUFF, w=520):
    """Giant fluffy earmuffs, centred on the head centre."""
    c = Image.new('RGBA', (w + 200, 520), (0, 0, 0, 0))
    cx = c.size[0] // 2
    paste(c, custom(w, 260, lambda d, s: d.arc([0, 0, w * s, 500 * s], 180, 360, fill=255, width=int(40 * s)), (120, 120, 140), bevel=12, spec=0.8), cx, 140)
    for sd in (-1, 1):
        for k in range(6):
            a = k / 6 * 2 * math.pi
            paste(c, ellipse(110, 110, col, bevel=34, spec=0.5), cx + sd * w / 2 + 60 * math.cos(a), 330 + 60 * math.sin(a))
        paste(c, ellipse(170, 170, col, bevel=50, spec=0.6), cx + sd * w / 2, 330)
        paste(c, ellipse(50, 40, (240, 225, 255), bevel=12, spec=1.0), cx + sd * w / 2 - 30, 290)
    return c


def hush_face(c, cx, cy, face, kid=False):
    ey = cy - 30
    em = {'stern': 'angry', 'shush': 'angry', 'red': 'angry', 'sad': 'sad', 'shock': 'shock', 'worried': 'worried', 'happy': 'happy',
          'sing': 'happy', 'laugh': 'happy', 'blow': 'angry'}.get(face, 'happy')
    if face in ('laugh', 'sing', 'happy'):
        for sd in (-1, 1):
            paste(c, custom(90, 40, lambda d, s: d.arc([0, -30 * s, 90 * s, 40 * s], 20, 160, fill=255, width=int(14 * s)), INK, flat_=True), cx + sd * 70, ey)
    else:
        eyes(c, cx, ey, 70, 80, em)
    an = {'stern': 24, 'shush': 28, 'red': 30, 'blow': 30, 'sad': -24, 'worried': -20, 'shock': -8}.get(face, -6)
    for sd in (-1, 1):
        paste(c, rrect(110, 30, 14, H_HAIR, angle=sd * an, bevel=8, spec=0.5), cx + sd * 72, ey - 76)
    paste(c, ellipse(56, 90, (226, 180, 160), bevel=20, spec=0.6), cx, cy + 40)   # long nose
    if not kid:
        paste(c, custom(220, 60, lambda d, s: d.chord([0, 0, 220 * s, 120 * s], 180, 360, fill=255), H_HAIR, bevel=14, spec=0.6), cx, cy + 100)   # moustache
    if face == 'sing':
        paste(c, ellipse(110, 120, MOUTH, bevel=14, spec=0.2), cx, cy + 170)
        paste(c, ellipse(60, 40, (240, 110, 120), bevel=6), cx, cy + 200)
    elif face == 'blow':
        paste(c, ellipse(150, 170, MOUTH, bevel=14, spec=0.2), cx, cy + 180)
    elif face in ('shush', 'stern'):
        paste(c, ellipse(46, 40, MOUTH, bevel=8, spec=0.2), cx, cy + 160)
    else:
        mouth(c, cx, cy + 158, 130, {'laugh': 'laugh', 'happy': 'cheer', 'red': 'sad', 'sad': 'sad', 'worried': 'sad', 'shock': 'shock'}.get(face, 'happy'))
    if face == 'red':
        for sd in (-1, 1):
            paste(c, custom(90, 50, lambda d, s: d.ellipse([0, 0, 90 * s, 50 * s], fill=200), (240, 60, 60), flat_=True), cx + sd * 120, cy + 70)
    else:
        for sd in (-1, 1):
            paste(c, custom(70, 40, lambda d, s: d.ellipse([0, 0, 70 * s, 40 * s], fill=90), (255, 120, 140), flat_=True), cx + sd * 125, cy + 70)


HW, HH = 1300, 2300
HUSH_HEAD = 2300 - 1880   # head centre y in sprite


@lru_cache(maxsize=64)
def hush(face='stern', arms=(10, 10), muff=True, shush=False, red=0, kid=False):
    """Very tall Mister Hush. Bottom centre = feet. shush: finger on lips."""
    c = Image.new('RGBA', (HW, HH), (0, 0, 0, 0))
    cx = HW // 2
    for sd in (-1, 1):
        paste(c, rrect(84, 560, 36, (44, 44, 60), bevel=22), cx + sd * 70, HH - 330)
        paste(c, rrect(200, 72, 32, (30, 26, 34), bevel=18, spec=0.9), cx + sd * 96, HH - 40)
    m = mask(560, 1160, lambda d, s: d.polygon([(160 * s, 0), (400 * s, 0), (560 * s, 1160 * s), (0, 1160 * s)], fill=255))
    coat_col = tuple(int(lerp(a, b, red)) for a, b in zip(H_COAT, (200, 60, 70)))
    paste(c, shade(m, coat_col, bevel=70, spec=0.45), cx, HH - 560 - 580)
    paste(c, rrect(16, 1100, 8, H_COAT_D, bevel=6), cx, HH - 1150)
    for k in range(4):
        paste(c, ellipse(44, 44, (230, 210, 120), bevel=12, spec=1.0), cx + 30, HH - 1560 + k * 210)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        if shush and sd == 1:
            continue
        sp, _ = arm_sprite(470, 92, H_COAT_D, sd * a, (250, 250, 250), 58)
        paste(c, sp, cx + sd * 200, HH - 1600)
    paste(c, rrect(300, 120, 50, (250, 250, 250), bevel=30), cx, HH - 1690)     # collar
    paste(c, poly([(0, 0), (70, 0), (35, 120)], (220, 60, 80), bevel=12)[0], cx, HH - 1630)   # tie
    hy = HH - 1880
    for sd in (-1, 1):
        paste(c, ellipse(70, 96, H_SKIN), cx + sd * 165, hy + 10)
    paste(c, rrect(320, 420, 140, tuple(int(lerp(a, b, red)) for a, b in zip(H_SKIN, (250, 120, 110))), bevel=60, spec=0.45), cx, hy)
    paste(c, rrect(330, 110, 50, H_HAIR, bevel=36, spec=0.7), cx, hy - 200)      # slick silver hair
    paste(c, ellipse(120, 70, H_HAIR, angle=-14, bevel=20, spec=0.8), cx + 110, hy - 236)
    hush_face(c, cx, hy, face, kid)
    if kid:
        paste(c, rrect(330, 110, 50, (120, 80, 50), bevel=36, spec=0.7), cx, hy - 200)
    if muff:
        mm = muffs()
        paste(c, mm, cx, hy - 60)
    if shush:
        sp, _ = arm_sprite(300, 92, H_COAT_D, 160, (250, 250, 250), 1)
        paste(c, sp, cx + 170, HH - 1600 + 20)
        paste(c, ellipse(110, 100, (250, 250, 250), bevel=30, spec=0.6), cx + 40, hy + 210)
        paste(c, rrect(36, 150, 18, (250, 250, 250), bevel=12, spec=0.6), cx, hy + 150)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=4)
def pancake(k=0):
    c = Image.new('RGBA', (300, 120), (0, 0, 0, 0))
    paste(c, ellipse(280, 90, (230, 160, 80), bevel=26, spec=0.6), 150, 60)
    paste(c, ellipse(220, 60, (250, 200, 120), bevel=18, spec=0.6), 150, 50)
    if k == 0:
        paste(c, rrect(70, 40, 10, (255, 236, 140), bevel=10, spec=1.0), 150, 36)
    return c


@lru_cache(maxsize=2)
def plate():
    c = Image.new('RGBA', (460, 100), (0, 0, 0, 0))
    paste(c, ellipse(440, 80, (250, 250, 255), bevel=20, spec=0.8), 230, 50)
    return c


@lru_cache(maxsize=6)
def bread(k=0):
    cols = [(220, 150, 70), (240, 190, 110), (250, 170, 180)]
    c = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    if k == 2:   # cupcake
        paste(c, poly([(0, 0), (180, 0), (150, 130), (30, 130)], (120, 190, 240), bevel=16)[0], 150, 190)
        paste(c, ellipse(220, 150, (255, 190, 210), bevel=40, spec=0.8), 150, 110)
        paste(c, ellipse(50, 50, (220, 30, 50), bevel=14, spec=1.0), 150, 40)
    else:
        paste(c, rrect(260, 160, 80, cols[k], bevel=40, spec=0.6), 150, 170)
        for j in range(3):
            paste(c, rrect(20, 80, 10, (255, 230, 180), angle=20, bevel=6), 90 + j * 60, 160)
    # tiny face
    for sd in (-1, 1):
        paste(c, ellipse(22, 26, INK, bevel=5, spec=1.0), 150 + sd * 34, 180 if k != 2 else 110)
    paste(c, custom(50, 24, lambda d, s: d.chord([0, -24 * s, 50 * s, 24 * s], 0, 180, fill=255), MOUTH, flat_=True), 150, 212 if k != 2 else 140)
    return c


@lru_cache(maxsize=4)
def bench(face=False):
    c = Image.new('RGBA', (640, 420), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(40, 180, 14, (70, 70, 80), bevel=10), 320 + sd * 230, 330)
    paste(c, rrect(600, 60, 20, (180, 110, 60), bevel=16, spec=0.6), 320, 240)
    for k in range(2):
        paste(c, rrect(600, 50, 20, (200, 130, 70), bevel=16, spec=0.6), 320, 80 + k * 70)
    if face:
        for sd in (-1, 1):
            paste(c, ellipse(40, 46, (255, 255, 255), bevel=8), 320 + sd * 50, 115)
            paste(c, ellipse(20, 24, INK, bevel=4, spec=1.0), 320 + sd * 50, 118)
        paste(c, custom(60, 30, lambda d, s: d.chord([0, -30 * s, 60 * s, 30 * s], 0, 180, fill=255), MOUTH, flat_=True), 320, 170)
    return c


@lru_cache(maxsize=2)
def kid_hush(face='sing'):
    """Little Mister Hush at the school show (no earmuffs)."""
    c = hush(face, (150, 150), muff=False, kid=True)
    return c.resize((int(c.size[0] * 0.6), int(c.size[1] * 0.45)), Image.LANCZOS)


@lru_cache(maxsize=2)
def stage(fallen=False):
    c = Image.new('RGBA', (1500, 1500), (0, 0, 0, 0))
    paste(c, rrect(1400, 220, 30, (170, 100, 60), bevel=30, spec=0.5), 750, 1380)
    for sd in (-1, 1):
        paste(c, rrect(260, 1200, 40, (200, 40, 60), bevel=60, spec=0.4), 750 + sd * 600, 680)
    paste(c, rrect(1500, 160, 40, (220, 50, 70), bevel=40, spec=0.5), 750, 90)
    return c
