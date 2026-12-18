"""Glow story cast: Leo (hero with round glasses, striped sweater with a pocket), Wick (tiny candle), Mister Snuff (tall man with a candle-snuffer hat)."""
from cast import *
from fl_cast import nico_face, eyes, mouth
from tr_cast import cake
from fl_cast import teddy
from lh_cast import storybook, flashlight

L_SKIN = (238, 186, 146)
L_HAIR = (70, 44, 34)
L_HAIR_L = (96, 62, 46)
SWT = (52, 92, 178)
SWT_S = (255, 204, 60)
SHORTS = (232, 88, 70)
SNEAK = (90, 210, 160)
GLOW = (255, 236, 140)
BRASS = (222, 170, 64)
BRASS_D = (176, 124, 40)
COAT = (58, 56, 74)
COAT_D = (40, 38, 54)
S_SKIN = (236, 214, 200)


# ------------------------------------------------------------------ Leo
@lru_cache(maxsize=48)
def leo_head(face='happy', blush=0):
    W, H = 760, 800
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 470
    paste(c, ellipse(440, 330, L_HAIR, bevel=70, spec=0.35), cx, cy - 120)
    for sd in (-1, 1):
        paste(c, ellipse(72, 90, L_SKIN), cx + sd * 196, cy + 20)
    paste(c, rrect(392, 360, 130, L_SKIN, bevel=60), cx, cy)
    for k, (dx, dy, a) in enumerate(((-150, -170, 30), (-80, -205, 14), (0, -220, 0), (80, -205, -14), (150, -170, -30), (40, -240, -8))):
        paste(c, poly([(0, 150), (55, 0), (110, 150)], L_HAIR_L if k % 2 else L_HAIR, bevel=24, spec=0.4)[0].rotate(a, expand=True, resample=Image.BICUBIC), cx + dx, cy + dy)
    paste(c, ellipse(380, 130, L_HAIR, bevel=40, spec=0.4), cx, cy - 150)
    nico_face(c, cx, cy, face)
    paste(c, ellipse(44, 34, (206, 140, 104), bevel=12, spec=0.5), cx, cy + 42)
    for sd in (-1, 1):   # round glasses
        paste(c, custom(150, 150, lambda d, s: d.ellipse([6 * s, 6 * s, 144 * s, 144 * s], outline=255, width=int(13 * s)), (240, 110, 50), bevel=6, spec=0.8), cx + sd * 84, cy - 18)
    paste(c, rrect(40, 14, 6, (240, 110, 50), bevel=4), cx, cy - 26)
    b = (90, 140, 210)[blush]
    for sd in (-1, 1):
        paste(c, custom(96, 50, lambda d, s: d.ellipse([0, 0, 96 * s, 50 * s], fill=255), (255, 96, 110), flat_=True, ) if blush else
              custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=110), (255, 110, 110), flat_=True), cx + sd * 136, cy + 62)
    return c


@lru_cache(maxsize=48)
def leo_body(arms=(8, 8), ripped=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for sd in (-1, 1):
        paste(c, rrect(96, 190, 36, L_SKIN, bevel=22), cx + sd * 62, 620)
        paste(c, rrect(118, 40, 16, (250, 250, 250), bevel=10), cx + sd * 64, 700)
        paste(c, rrect(150, 70, 32, SNEAK, bevel=20, spec=0.9), cx + sd * 72, 738)
        paste(c, rrect(150, 18, 8, (250, 250, 250), bevel=6), cx + sd * 72, 764)
    paste(c, rrect(300, 160, 50, SHORTS, bevel=40, spec=0.45), cx, 540)
    if ripped:
        paste(c, custom(120, 90, lambda d, s: d.polygon([(0, 0), (120 * s, 10 * s), (90 * s, 40 * s), (110 * s, 90 * s), (30 * s, 70 * s), (10 * s, 30 * s)], fill=255), (255, 255, 255), bevel=10, spec=0.3), cx + 70, 560)
        for k in range(4):
            paste(c, ellipse(26, 26, (255, 90, 120), bevel=6), cx + 50 + (k % 2) * 40, 545 + (k // 2) * 34)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, (hx, hy) = arm_sprite(200, 92, SWT, sd * a, L_SKIN, 46)
        paste(c, spr, cx + sd * 150, 336)
        r = math.radians(sd * a)
        for q in (60, 120):
            paste(c, rrect(92, 22, 8, SWT_S, angle=sd * a, bevel=6, spec=0.2), cx + sd * 150 + math.sin(r) * q, 336 + math.cos(r) * q)
    paste(c, rrect(330, 300, 90, SWT, bevel=56, spec=0.4), cx, 410)
    for k in range(3):
        paste(c, rrect(318 - (k == 0) * 40, 26, 10, SWT_S, bevel=6, spec=0.2), cx, 330 + k * 70)
    paste(c, rrect(120, 30, 14, (40, 70, 150), bevel=8), cx, 280)
    paste(c, rrect(110, 92, 24, (40, 74, 160), bevel=16, spec=0.4), cx - 70, 470)   # pocket
    paste(c, rrect(110, 18, 8, SWT_S, bevel=5), cx - 70, 430)
    return c


def leo(face='happy', arms=(8, 8), tilt=0.0, blush=0, ripped=False):
    body = leo_body(tuple(int(a) for a in arms), ripped)
    head = leo_head(face, blush)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 790)
    return c


LEO_FACE = 680   # face centre above feet (s=1)
LEO_TOP = 1060   # top of hair
POCKET = (-70, -310)   # pocket centre relative to feet
LEO_FACE = 720
LEO_TOP = 1105


# ------------------------------------------------------------------ Wick the candle
@lru_cache(maxsize=48)
def wick(mood='happy', lit=True, flick=0, gray=False):
    """Tiny round candle with a face. 400x620, bottom centre = base. flick 0..2 flame wobble."""
    W, H = 400, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = 200
    WAX = (255, 236, 236) if not gray else (196, 196, 204)
    WAX_D = (255, 196, 206) if not gray else (170, 170, 180)
    paste(c, ellipse(300, 70, (240, 200, 120) if not gray else (160, 160, 168), bevel=20, spec=0.7), cx, 590)
    paste(c, rrect(250, 330, 90, WAX, bevel=70, spec=0.55), cx, 420)
    for dx, ln in ((-70, 90), (10, 60), (78, 110)):   # drips
        paste(c, rrect(44, ln, 22, WAX_D, bevel=14, spec=0.6), cx + dx, 275 + ln / 2)
    paste(c, ellipse(250, 70, WAX_D, bevel=20, spec=0.6), cx, 262)
    paste(c, rrect(16, 60, 7, (60, 44, 40), bevel=4), cx, 228)
    eyes(c, cx, 390, 56, 76, mood)
    mouth(c, cx, 466, 60, mood)
    for sd in (-1, 1):
        paste(c, custom(46, 26, lambda d, s: d.ellipse([0, 0, 46 * s, 26 * s], fill=200), (255, 120, 140), flat_=True), cx + sd * 92, 444)
    if lit:
        sw = (0, 10, -10)[flick]
        fl = poly([(60, 0), (120, 150), (60, 210), (0, 150)], (255, 150, 40), bevel=40, spec=0.6, amb=0.9)[0]
        fl = fl.rotate(sw, resample=Image.BICUBIC, expand=True)
        paste(c, fl, cx + sw * 0.8, 118)
        fi = poly([(32, 0), (64, 90), (32, 130), (0, 90)], (255, 240, 150), bevel=24, spec=0.9, amb=1.0)[0]
        paste(c, fi.rotate(sw, resample=Image.BICUBIC, expand=True), cx + sw * 0.8, 160)
    return c


# ------------------------------------------------------------------ Mister Snuff
def snuff_face(c, cx, cy, face):
    ey = cy - 20
    INKD = (40, 34, 50)
    if face in ('laugh', 'happy', 'giggle'):
        closed_eyes(c, cx, ey, 66, w=70, thick=11, col=INKD)
    else:
        big = 1.25 if face == 'shock' else 1.0
        for sd in (-1, 1):
            paste(c, ellipse(int(74 * big), int(70 * big), (255, 255, 255), bevel=12, spec=0.4), cx + sd * 64, ey)
            paste(c, ellipse(34, 40, INKD, bevel=7, spec=1.0), cx + sd * 64, ey + (10 if face in ('sad', 'shy') else 0))
            glint(c, cx + sd * 64 - 8, ey - 10, 7)
            if face in ('smug', 'grump', 'talk', 'yell'):
                paste(c, custom(92, 42, lambda d, s: d.chord([0, 0, 92 * s, 84 * s], 180, 360, fill=255), S_SKIN, flat_=True), cx + sd * 64, ey - 26)
            if face in ('sad',):
                paste(c, ellipse(22, 36, (120, 190, 255), bevel=6, spec=1.0), cx + sd * 82, ey + 56)
    an = {'smug': 16, 'grump': 24, 'yell': 26, 'talk': 10, 'shock': -12, 'sad': -20, 'shy': -16}.get(face, -6)
    for sd in (-1, 1):
        paste(c, rrect(88, 18, 8, (70, 66, 80), angle=sd * an, bevel=5), cx + sd * 66, ey - 70)
    paste(c, ellipse(56, 70, (226, 196, 182), bevel=16, spec=0.4), cx, cy + 46)
    my = cy + 128
    for sd in (-1, 1):   # long thin mustache with curls
        paste(c, rrect(120, 22, 10, (70, 66, 80), angle=-sd * 10, bevel=6, spec=0.5), cx + sd * 62, cy + 92)
        paste(c, ellipse(28, 28, (70, 66, 80), bevel=8), cx + sd * 120, cy + 80)
    M = (110, 40, 60)
    if face in ('yell',):
        paste(c, ellipse(110, 90, M, bevel=10), cx, my + 6)
    elif face in ('laugh', 'happy', 'giggle'):
        paste(c, custom(120, 64, lambda d, s: d.chord([0, -64 * s, 120 * s, 64 * s], 0, 180, fill=255), M, flat_=True), cx, my)
    elif face == 'shock':
        paste(c, ellipse(56, 70, M, bevel=8), cx, my)
    elif face == 'talk':
        paste(c, ellipse(70, 46, M, bevel=8), cx, my)
    elif face == 'smug':
        paste(c, custom(110, 44, lambda d, s: d.arc([0, -44 * s, 110 * s, 36 * s], 10, 150, fill=255, width=int(12 * s)), M, flat_=True), cx + 6, my)
    else:
        paste(c, custom(90, 36, lambda d, s: d.arc([0, 0, 90 * s, 60 * s], 200, 340, fill=255, width=int(12 * s)), M, flat_=True), cx, my + 4)
    blush = 220 if face in ('shy', 'giggle') else 80
    for sd in (-1, 1):
        paste(c, custom(70, 40, lambda d, s: d.ellipse([0, 0, 70 * s, 40 * s], fill=blush), (255, 110, 140), flat_=True), cx + sd * 118, cy + 50)


@lru_cache(maxsize=6)
def snuffer_spr():
    """Brass cone with a long curly handle. 700x900, bottom centre = cone rim centre."""
    W, H = 700, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = 350
    paste(c, rrect(36, 520, 18, BRASS_D, angle=-28, bevel=12, spec=0.9), cx + 150, 330)
    paste(c, custom(160, 160, lambda d, s: d.ellipse([10 * s, 10 * s, 150 * s, 150 * s], outline=255, width=int(30 * s)), BRASS, bevel=12, spec=0.9), cx + 268, 100)
    cone = poly([(160, 0), (210, 0), (370, 560), (0, 560)], BRASS, bevel=80, spec=0.9)[0]
    paste(c, cone, cx, 900 - 290)
    paste(c, rrect(400, 50, 24, BRASS_D, bevel=16, spec=0.9), cx, 880)
    paste(c, ellipse(70, 60, BRASS, bevel=20, spec=1.0), cx, 330)
    return c


SN_H, SN_W = 1900, 1100
SN_HEAD = 1900 - 1500 + 0   # head centre y in sprite


@lru_cache(maxsize=48)
def snuff(face='smug', arms=(12, 12), hat=True, glow=0):
    c = Image.new('RGBA', (SN_W, SN_H), (0, 0, 0, 0))
    cx = SN_W // 2
    for sd in (-1, 1):
        paste(c, rrect(70, 520, 30, COAT_D, bevel=20), cx + sd * 56, 1600)
        paste(c, rrect(170, 56, 26, (30, 26, 34), bevel=16, spec=0.9), cx + sd * 84, 1870)
    m = mask(520, 960, lambda d, s: d.polygon([(170 * s, 0), (350 * s, 0), (420 * s, 220 * s), (500 * s, 940 * s), (20 * s, 940 * s), (100 * s, 220 * s)], fill=255))
    paste(c, shade(m, COAT, bevel=50, spec=0.5), cx, 760 + 480)
    for k in range(4):
        paste(c, ellipse(36, 36, BRASS, bevel=10, spec=1.0), cx, 880 + k * 120)
    paste(c, poly([(0, 0), (70, 0), (35, 170)], (240, 240, 245), bevel=10)[0], cx, 830)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, (hx, hy) = arm_sprite(380, 82, COAT_D, sd * a, (250, 250, 250), 52)
        paste(c, sp, cx + sd * 150, 830)
        paste(c, ellipse(140, 110, COAT, bevel=34, spec=0.5), cx + sd * 130, 800)
    paste(c, rrect(84, 120, 34, S_SKIN, bevel=20), cx, 720)
    cy = 520
    for sd in (-1, 1):
        paste(c, ellipse(60, 84, S_SKIN if glow < 2 else (255, 150, 170)), cx + sd * 160, cy + 10)
    paste(c, rrect(310, 400, 140, S_SKIN, bevel=60, spec=0.45), cx, cy)
    if not hat:
        for k in range(5):   # thin comb-over
            paste(c, rrect(220, 18, 9, (90, 86, 100), angle=-12 + k * 4, bevel=5), cx + 10, cy - 180 + k * 12)
    snuff_face(c, cx, cy, face)
    big = Image.new('RGBA', (SN_W, SN_H + 600), (0, 0, 0, 0))
    big.paste(c, (0, 600))
    if hat:
        h = snuffer_spr()
        h = h.resize((int(h.size[0] * 0.8), int(h.size[1] * 0.8)), Image.LANCZOS)
        big.alpha_composite(h, (cx - h.size[0] // 2, 600 + cy - 150 - h.size[1]))
    return big


SNF_HEAD = SN_H - 520   # head centre above feet
SNF_TOP = SN_H - 520 + 200
SNF_HAT = SNF_TOP + 560


# ------------------------------------------------------------------ props
@lru_cache(maxsize=4)
def sunglasses():
    c = Image.new('RGBA', (300, 110), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(120, 84, 34, (30, 30, 44), bevel=16, spec=1.0), 150 + sd * 72, 56)
    paste(c, rrect(50, 16, 6, (30, 30, 44), bevel=4), 150, 40)
    return c


@lru_cache(maxsize=4)
def moth(flap=0):
    c = Image.new('RGBA', (240, 180), (0, 0, 0, 0))
    an = (10, 34)[flap]
    for sd in (-1, 1):
        paste(c, ellipse(110, 130, (236, 222, 196), angle=sd * an, bevel=24, spec=0.4), 120 + sd * 56, 80)
    paste(c, ellipse(46, 100, (190, 170, 140), bevel=14, spec=0.5), 120, 96)
    for sd in (-1, 1):
        paste(c, ellipse(22, 22, INK, bevel=4, spec=1.0), 120 + sd * 12, 70)
    return c


@lru_cache(maxsize=4)
def jar_spr(front=True):
    c = Image.new('RGBA', (420, 560), (0, 0, 0, 0))
    a = np.array(rrect(380, 470, 90, (200, 230, 255), bevel=60, spec=1.0, amb=0.8)); a[..., 3] = (a[..., 3] * (0.35 if front else 0.0)).astype(np.uint8)
    paste(c, Image.fromarray(a), 210, 320)
    paste(c, rrect(300, 70, 20, (210, 80, 80), bevel=16, spec=0.8), 210, 60)
    return c


@lru_cache(maxsize=4)
def photo_frame(glow=True):
    c = Image.new('RGBA', (560, 680), (0, 0, 0, 0))
    paste(c, rrect(560, 680, 30, (150, 100, 60), bevel=26, spec=0.7), 280, 340)
    paste(c, rrect(470, 590, 10, (60, 40, 70)), 280, 340)
    if glow:
        halo = Image.new('RGBA', (440, 440), (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse([20, 20, 420, 420], fill=(255, 230, 120, 255))
        halo = halo.filter(ImageFilter.GaussianBlur(40))
        paste(c, halo, 280, 300)
    paste(c, rrect(380, 90, 20, (150, 60, 60), bevel=10), 280, 590)   # stage
    s = snuff('laugh', (60, 60), hat=False)
    s = s.crop((0, 800, SN_W, SN_H + 600)).resize((180, 310), Image.LANCZOS)
    paste(c, s, 280, 400)
    return c


@lru_cache(maxsize=4)
def stage_spr():
    c = Image.new('RGBA', (1400, 360), (0, 0, 0, 0))
    paste(c, rrect(1400, 260, 30, (170, 70, 70), bevel=30, spec=0.5), 700, 230)
    paste(c, rrect(1400, 60, 20, (200, 150, 90), bevel=20, spec=0.6), 700, 90)
    for k in range(7):
        paste(c, ellipse(70, 70, (255, 214, 70), bevel=16, spec=0.8), 100 + k * 200, 230)
    return c


@lru_cache(maxsize=4)
def door_locks():
    c = Image.new('RGBA', (560, 1000), (0, 0, 0, 0))
    paste(c, rrect(560, 1000, 60, (70, 50, 60), bevel=40, spec=0.4), 280, 500)
    rnd = random.Random(4)
    for k in range(34):
        x, y = rnd.randint(60, 500), rnd.randint(60, 940)
        paste(c, rrect(64, 76, 14, (210, 180, 80), angle=rnd.randint(-20, 20), bevel=10, spec=1.0), x, y)
        paste(c, ellipse(16, 22, (60, 40, 30)), x, y + 6)
    return c


@lru_cache(maxsize=4)
def lamp_post(on=True):
    c = Image.new('RGBA', (300, 1300), (0, 0, 0, 0))
    paste(c, rrect(40, 1100, 18, (60, 66, 80), bevel=10, spec=0.6), 150, 740)
    paste(c, rrect(160, 50, 20, (60, 66, 80), bevel=14), 150, 1270)
    paste(c, rrect(160, 170, 40, (255, 240, 160) if on else (110, 110, 130), bevel=30, spec=0.8), 150, 170)
    paste(c, poly([(40, 0), (120, 0), (160, 50), (0, 50)], (60, 66, 80), bevel=10)[0], 150, 70)
    return c
