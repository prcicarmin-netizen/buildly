"""Compliment-flower cast: Hazel (hero), Dot (the bee), Lady Prickle with a cactus on her head and a cow-sized megaphone, flowers, monkey, props."""
from fl_cast import *
from fl_cast import nico_face
from ys_cast import soup_pot
from lh_cast import cow
from toy import flat

H_SKIN = (196, 134, 98)
H_HAIR = (84, 46, 44)
H_HAIR_L = (112, 62, 54)
DUNG = (255, 196, 50)
DUNG_D = (226, 156, 22)
TEE = (250, 250, 250)
TEE_S = (70, 186, 150)
WELLY = (236, 72, 92)
GREEN = (86, 176, 76)
GREEN_D = (56, 138, 62)
P_DRESS = (112, 62, 146)
P_DRESS_D = (82, 42, 112)
P_SKIN = (238, 206, 196)
P_HAIR = (64, 52, 88)
P_GLOVE = (54, 160, 148)
CACT = (92, 178, 110)
CACT_D = (60, 140, 84)


# ------------------------------------------------------------------ Hazel
@lru_cache(maxsize=32)
def hazel_head(face='happy', bucket=False):
    W, H = 820, 860
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 520
    for sd in (-1, 1):  # side puffs
        for k in range(7):
            a = k / 7 * 6.283
            paste(c, ellipse(104, 104, H_HAIR, bevel=26, spec=0.35), cx + sd * 262 + math.cos(a) * 52, cy - 70 + math.sin(a) * 52)
        paste(c, ellipse(150, 150, H_HAIR_L, bevel=44, spec=0.35), cx + sd * 262, cy - 74)
        paste(c, rrect(40, 74, 18, WELLY, angle=sd * 14, bevel=12, spec=0.7), cx + sd * 196, cy - 84)
    paste(c, ellipse(470, 400, H_HAIR, bevel=80, spec=0.35), cx, cy - 66)
    for sd in (-1, 1):
        paste(c, ellipse(70, 86, H_SKIN), cx + sd * 196, cy + 22)
    paste(c, rrect(390, 350, 120, H_SKIN, bevel=60), cx, cy)
    for dx, dy, r in ((-168, -104, 96), (168, -104, 96), (-112, -150, 120), (-38, -172, 126), (40, -172, 126), (114, -150, 120), (0, -206, 150), (-90, -200, 120), (92, -200, 120)):
        paste(c, ellipse(r, int(r * 0.92), H_HAIR_L if (dx + 400) % 3 else H_HAIR, bevel=28, spec=0.4), cx + dx, cy + dy)
    nico_face(c, cx, cy, face)
    paste(c, ellipse(46, 36, (178, 112, 80), bevel=12, spec=0.5), cx, cy + 44)
    for sd in (-1, 1):
        paste(c, custom(80, 44, lambda d, s: d.ellipse([0, 0, 80 * s, 44 * s], fill=90), (255, 100, 100), flat_=True), cx + sd * 138, cy + 56)
    if bucket:
        b, off = poly([(40, 0), (440, 0), (500, 330), (-20, 330)], (96, 170, 236), bevel=50, spec=0.9)
        paste(c, b, cx, cy - 236)
        paste(c, rrect(560, 46, 22, (70, 136, 206), bevel=16, spec=0.9), cx, cy - 78)
        h = custom(560, 300, lambda d, s: d.arc([10 * s, -280 * s, 550 * s, 280 * s], 0, 180, fill=255, width=int(16 * s)), (200, 206, 220), bevel=5, spec=0.9)
        paste(c, h, cx, cy + 92)
        paste(c, ellipse(54, 54, (200, 206, 220), bevel=12, spec=1.0), cx - 254, cy - 70)
        paste(c, ellipse(54, 54, (200, 206, 220), bevel=12, spec=1.0), cx + 254, cy - 70)
    return c


@lru_cache(maxsize=48)
def hazel_body(arms=(8, 8)):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for sd in (-1, 1):
        paste(c, rrect(100, 190, 36, DUNG_D, bevel=22), cx + sd * 62, 600)
        paste(c, rrect(116, 130, 36, WELLY, bevel=24, spec=0.8), cx + sd * 64, 690)
        paste(c, rrect(128, 30, 14, (250, 130, 140), bevel=8, spec=0.6), cx + sd * 64, 632)
        paste(c, rrect(150, 66, 32, WELLY, bevel=20, spec=0.9), cx + sd * 72, 730)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, (hx, hy) = arm_sprite(200, 88, TEE, sd * a, H_SKIN, 46)
        paste(c, spr, cx + sd * 150, 336)
        r = math.radians(sd * a)
        for q in (45, 95, 145):
            paste(c, rrect(88, 22, 8, TEE_S, angle=sd * a, bevel=6, spec=0.2), cx + sd * 150 + math.sin(r) * q, 336 + math.cos(r) * q)
    paste(c, rrect(320, 310, 90, TEE, bevel=56, spec=0.4), cx, 420)
    for k in range(3):
        paste(c, rrect(312 - (k == 0) * 40, 24, 10, TEE_S, bevel=6, spec=0.2), cx, 320 + k * 52)
    paste(c, rrect(330, 220, 60, DUNG, bevel=44, spec=0.45), cx, 530)
    paste(c, rrect(226, 190, 34, DUNG, bevel=30, spec=0.4), cx, 420)
    for sd in (-1, 1):
        paste(c, rrect(40, 130, 16, DUNG_D, angle=-sd * 10, bevel=10), cx + sd * 92, 316)
        paste(c, ellipse(40, 40, (250, 250, 250), bevel=10, spec=0.9), cx + sd * 84, 366)
    paste(c, rrect(120, 84, 22, DUNG_D, bevel=12, spec=0.3), cx, 440)
    return c


def hazel(face='happy', arms=(8, 8), tilt=0.0, bucket=False):
    body = hazel_body(tuple(int(a) for a in arms))
    head = hazel_head(face, bucket)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 782)
    return c


HZF = 672     # face centre above feet
HZT = 936     # top of hair above feet (flower roots here)
HZB = 1062    # top of bucket


# ------------------------------------------------------------------ flowers (stem bottom = sprite bottom centre)
def petals(c, cx, cy, n, r, pw, pl, col, rot=0.0, **kw):
    for k in range(n):
        a = k / n * 2 * math.pi + rot
        paste(c, ellipse(int(pl), int(pw), col, angle=-math.degrees(a), bevel=pw * 0.2, spec=0.35, amb=kw.get('amb', 0.6)), cx + math.cos(a) * r, cy + math.sin(a) * r)


def gray_spr(c, q=1.0, dark=0.8, warm=(1.08, 0.98, 0.8)):
    a = np.array(c); g = a[..., :3].astype(np.float32).mean(2, keepdims=True) * np.array(warm, np.float32) * dark
    a[..., :3] = np.clip(a[..., :3] * (1 - q) + g * q, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


@lru_cache(maxsize=40)
def flower(kind='daisy', wilt=False):
    """420x560, root at bottom centre, blossom centre ~ (210, 190)."""
    W, H = 420, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = 210, 190
    if kind == 'susan':
        W2 = 30
    paste(c, rrect(26, 330, 12, GREEN_D, bevel=8, spec=0.4), cx, 395)
    if kind != 'plastic':
        for sd in (-1, 1):
            paste(c, ellipse(120, 52, GREEN, angle=sd * 30, bevel=14, spec=0.5), cx + sd * 60, 440 + (sd > 0) * 24)
    if kind in ('daisy', 'plastic'):
        col = (252, 252, 255) if kind == 'daisy' else (255, 70, 200)
        petals(c, cx, cy, 12, 100, 62, 130, col)
        paste(c, ellipse(128, 122, (255, 200, 40) if kind == 'daisy' else (60, 240, 250), bevel=34, spec=0.5), cx, cy)
        if kind == 'plastic':
            paste(c, rrect(250, 92, 14, (255, 255, 240), angle=-10, bevel=8, spec=0.2), cx + 60, 380)
            tx = Image.new('RGBA', (240, 90), (0, 0, 0, 0))
            ImageDraw.Draw(tx).text((10, 18), 'PLASTIC', font=ImageFont.truetype(FONT, 46), fill=(220, 40, 60, 255))
            paste(c, tx.rotate(-10, expand=True, resample=Image.BICUBIC), cx + 60, 380)
    elif kind in ('rose', 'susan'):
        col = (236, 44, 78)
        for k, (dx, dy, r) in enumerate(((-62, 20, 130), (62, 20, 130), (0, 56, 150), (-34, -44, 130), (36, -44, 130))):
            paste(c, ellipse(r, int(r * 0.94), tuple(int(v * (0.84 + 0.04 * k)) for v in col), bevel=26, spec=0.4), cx + dx, cy + dy)
        paste(c, ellipse(120, 112, (250, 84, 112), bevel=30, spec=0.6), cx, cy)
        paste(c, custom(90, 80, lambda d, s: (d.arc([4 * s, 4 * s, 86 * s, 76 * s], 200, 520, fill=255, width=int(9 * s)), d.arc([24 * s, 20 * s, 66 * s, 58 * s], 20, 300, fill=255, width=int(9 * s))), (176, 20, 56), flat_=True), cx, cy)
    elif kind == 'tulip':
        for dx, a, col in ((-56, 12, (255, 120, 60)), (56, -12, (255, 120, 60)), (0, 0, (255, 154, 80))):
            paste(c, ellipse(130, 230, col, angle=a, bevel=36, spec=0.6), cx + dx, cy + 10)
    elif kind == 'sun':
        petals(c, cx, cy, 16, 128, 58, 130, (255, 190, 20))
        petals(c, cx, cy, 16, 112, 54, 120, (255, 214, 50), rot=0.2)
        paste(c, ellipse(190, 186, (122, 74, 40), bevel=44, spec=0.3), cx, cy)
        for k in range(26):
            a = k * 2.4; r = 9 * math.sqrt(k) * 1.7
            paste(c, ellipse(15, 15, (84, 46, 26), bevel=4), cx + math.cos(a) * r, cy + math.sin(a) * r)
    elif kind in ('pink', 'blue', 'violet', 'coral'):
        col = {'pink': (255, 130, 190), 'blue': (96, 160, 255), 'violet': (178, 120, 250), 'coral': (255, 130, 100)}[kind]
        petals(c, cx, cy, 6, 86, 124, 150, col)
        paste(c, ellipse(104, 100, (255, 226, 90), bevel=28, spec=0.6), cx, cy)
    elif kind == 'cact':  # cactus blossom: big glowing pink, many pointed petals
        petals(c, cx, cy, 14, 120, 60, 150, (255, 90, 170))
        petals(c, cx, cy, 12, 84, 54, 120, (255, 140, 200), rot=0.2)
        petals(c, cx, cy, 8, 46, 44, 80, (255, 196, 224), rot=0.1)
        paste(c, ellipse(76, 74, (255, 232, 110), bevel=20, spec=0.8), cx, cy)
    if wilt:
        c = gray_spr(c, 0.75, 0.8)
    return c


@lru_cache(maxsize=2)
def petal_spr(k=0):
    return ellipse(70, 38, [(252, 252, 255), (255, 206, 50)][k], bevel=9, spec=0.4, amb=0.6)


@lru_cache(maxsize=4)
def jungle(wilt=False):
    """Tangle of palm leaves, ferns and flowers; bottom centre on a head. 1000x760"""
    W, H = 1000, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    rnd = random.Random(12)
    for k, (a, ln) in enumerate(((-78, 400), (78, 400), (-58, 470), (58, 470), (-38, 520), (38, 520), (-18, 560), (18, 560), (0, 590))):
        r = math.radians(a); col = [(62, 150, 70), (84, 180, 80), (46, 126, 66)][k % 3]
        bx, by = 500, 730
        paste(c, rrect(20, ln, 9, GREEN_D, angle=-a, bevel=6), bx + math.sin(r) * ln / 2, by - math.cos(r) * ln / 2)
        for j in range(7):
            q = 0.35 + 0.65 * j / 6; L = 170 * (1.15 - 0.6 * q)
            px, py = bx + math.sin(r) * ln * q, by - math.cos(r) * ln * q
            for sd in (-1, 1):
                aa = a + sd * 52; rr = math.radians(aa)
                paste(c, ellipse(44, int(L), col, angle=-aa, bevel=12, spec=0.4), px + math.sin(rr) * L * 0.45, py - math.cos(rr) * L * 0.45)
    for k, (x, y, kd) in enumerate(((190, 520, 'pink'), (820, 540, 'blue'), (340, 310, 'coral'), (690, 300, 'violet'), (330, 620, 'sun'), (640, 600, 'daisy'), (500, 700, 'pink'))):
        f = flower(kd).crop((0, 0, 420, 390)).resize((190, 176), Image.LANCZOS)
        paste(c, f, x, y)
    if wilt:
        c = gray_spr(c, 0.8, 0.7)
    return c


# ------------------------------------------------------------------ Dot the bee
@lru_cache(maxsize=48)
def dot(mood='happy', flap=0):
    """Round fuzzy bee facing us, 620x560, centre of body (310, 320). flap 0..2"""
    W, H = 620, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = 310, 320
    for sd in (-1, 1):
        an = (18, 42, 66)[flap]
        r = math.radians(an)
        wg = np.array(ellipse(250, 150, (214, 240, 255), angle=sd * an, bevel=24, spec=0.9, amb=0.75)); wg[..., 3] = (wg[..., 3] * 0.82).astype(np.uint8)
        paste(c, Image.fromarray(wg), cx + sd * (110 + math.cos(r) * 90), cy - 90 - math.sin(r) * 90)
    for sd in (-1, 1):
        paste(c, rrect(16, 74, 8, (40, 30, 36), bevel=5), cx + sd * 54, cy + 168)
        paste(c, ellipse(46, 30, (40, 30, 36), bevel=8, spec=0.8), cx + sd * 58, cy + 204)
    Y, B = (255, 202, 44), (52, 38, 44)
    rnd = random.Random(2)
    for k in range(26):
        a = k / 26 * 6.283
        paste(c, ellipse(58, 58, Y if math.sin(a) < 0.35 else B if math.sin(a) < 0.72 else Y, bevel=14, spec=0.15, amb=0.6), cx + math.cos(a) * 158, cy + math.sin(a) * 146)
    body = ellipse(350, 326, Y, bevel=84, spec=0.45)
    a = np.array(body); st = np.array(ellipse(350, 326, B, bevel=84, spec=0.45))
    yy, xx = np.mgrid[0:326, 0:350]
    band = (np.abs(yy - 226 - 26 * np.sqrt(np.clip(1 - ((xx - 175) / 175) ** 2, 0, 1)) + 14) < 25)
    a[band] = st[band]
    paste(c, Image.fromarray(a), cx, cy)
    for sd in (-1, 1):  # antennae
        paste(c, rrect(13, 100, 6, B, angle=-sd * 22, bevel=4), cx + sd * 62, cy - 186)
        paste(c, ellipse(44, 44, B, bevel=12, spec=0.9), cx + sd * 84, cy - 236)
    eyes(c, cx, cy - 40, 72, 104, mood if mood != 'strain' else 'cheer')
    mouth(c, cx, cy + 52, 80, {'strain': 'sad', 'worried': 'sad'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(60, 34, lambda d, s: d.ellipse([0, 0, 60 * s, 34 * s], fill=190), (255, 130, 130), flat_=True), cx + sd * 128, cy + 22)
    return c


# ------------------------------------------------------------------ Lady Prickle
def prickle_face(c, cx, cy, face):
    ey = cy - 20
    if face in ('laugh', 'happy'):
        closed_eyes(c, cx, ey, 66, w=70, thick=11, col=(50, 36, 60))
    elif face == 'shut':
        sleepy_eyes(c, cx, ey, 66, w=70, thick=11, col=(50, 36, 60))
    else:
        big = 1.25 if face == 'shock' else 1.0
        dy = 10 if face in ('sad',) else 0
        for sd in (-1, 1):
            paste(c, ellipse(int(76 * big), int(72 * big), (255, 255, 255), bevel=12, spec=0.4), cx + sd * 66, ey)
            paste(c, ellipse(38, 44, (70, 40, 90), bevel=7, spec=1.0), cx + sd * 66, ey + dy)
            glint(c, cx + sd * 66 - 8, ey - 10 + dy, 8)
            if face in ('smug', 'yell', 'grump', 'talk'):
                paste(c, custom(96, 44, lambda d, s: d.chord([0, 0, 96 * s, 88 * s], 180, 360, fill=255), (168, 110, 190), flat_=True), cx + sd * 66, ey - 28)
            if face in ('sad', 'soft'):
                paste(c, ellipse(24, 38, (120, 190, 255), bevel=6, spec=1.0), cx + sd * 84, ey + 58)
    an = {'smug': 14, 'yell': 26, 'grump': 22, 'talk': 8, 'shock': -10, 'sad': -20, 'soft': -14, 'shut': -8}.get(face, -6)
    for sd in (-1, 1):
        paste(c, rrect(92, 20, 9, P_HAIR, angle=sd * an, bevel=5), cx + sd * 68, ey - 72 - (12 if face == 'shock' else 0))
    paste(c, poly([(26, 0), (52, 74), (0, 74)], (226, 184, 176), bevel=14, spec=0.4)[0], cx, cy + 34)
    my = cy + 112
    LIP = (190, 40, 90)
    if face == 'yell':
        paste(c, ellipse(140, 116, LIP, bevel=16, spec=0.5), cx, my + 8)
        paste(c, ellipse(112, 88, MOUTH, bevel=10, spec=0.1), cx, my + 8)
        paste(c, ellipse(66, 34, (240, 110, 120), bevel=8), cx, my + 34)
    elif face in ('laugh', 'happy'):
        paste(c, custom(146, 78, lambda d, s: d.chord([0, -78 * s, 146 * s, 78 * s], 0, 180, fill=255), LIP, flat_=True), cx, my)
        paste(c, custom(120, 58, lambda d, s: d.chord([0, -58 * s, 120 * s, 58 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my - 4)
    elif face == 'shock':
        paste(c, ellipse(72, 84, LIP, bevel=10), cx, my); paste(c, ellipse(50, 60, MOUTH, bevel=8), cx, my)
    elif face == 'talk':
        paste(c, ellipse(78, 54, LIP, bevel=10), cx, my); paste(c, ellipse(54, 30, MOUTH, bevel=6), cx, my)
    elif face == 'smug':
        paste(c, custom(130, 50, lambda d, s: d.arc([0, -50 * s, 130 * s, 42 * s], 10, 150, fill=255, width=int(14 * s)), LIP, flat_=True), cx + 8, my)
    elif face in ('soft', 'shut'):
        paste(c, custom(96, 40, lambda d, s: d.arc([0, -38 * s, 96 * s, 34 * s], 20, 160, fill=255, width=int(12 * s)), LIP, flat_=True), cx, my)
    else:
        paste(c, custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 68 * s], 200, 340, fill=255, width=int(13 * s)), LIP, flat_=True), cx, my + 4)
    for sd in (-1, 1):
        paste(c, custom(70, 40, lambda d, s: d.ellipse([0, 0, 70 * s, 40 * s], fill=100 if face not in ('laugh', 'happy', 'soft') else 190), (255, 110, 150), flat_=True), cx + sd * 122, cy + 46)


PH_, PW_ = 1800, 1300
P_SH = (170, 790)   # shoulder
P_ARM = 330
PRF = 1800 - 490    # face above feet
PRT = 1800 - 205    # top of bun above feet (cactus pot sits here)


@lru_cache(maxsize=48)
def prickle(face='smug', arms=(14, 14)):
    c = Image.new('RGBA', (PW_, PH_), (0, 0, 0, 0))
    cx = PW_ // 2
    for sd in (-1, 1):
        paste(c, poly([(0, 60), (110, 0), (130, 60)] if sd > 0 else [(130, 60), (20, 0), (0, 60)], (40, 30, 52), bevel=12, spec=0.9)[0], cx + sd * 70, 1764)
    # dress: slim top, wide thorny hem
    m = mask(760, 1060, lambda d, s: d.polygon([(250 * s, 0), (510 * s, 0), (500 * s, 260 * s), (560 * s, 620 * s), (690 * s, 960 * s)] + [((690 - k * 62 - 31) * s, (1050 if k % 2 == 0 else 960) * s) for k in range(10)] + [(70 * s, 960 * s), (200 * s, 620 * s), (260 * s, 260 * s)], fill=255))
    paste(c, shade(m, P_DRESS, bevel=56, spec=0.5), cx, 720 + 530)
    for k in range(4):  # spiky trim down the front
        paste(c, poly([(0, 0), (36, 22), (0, 44)], (255, 200, 80), bevel=8, spec=0.9)[0], cx - 10, 930 + k * 90)
    paste(c, rrect(286, 46, 18, (255, 200, 80), bevel=12, spec=0.8), cx, 1010)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, (hx, hy) = arm_sprite(P_ARM, 84, P_DRESS_D, sd * a, P_GLOVE, 52)
        paste(c, sp, cx + sd * P_SH[0], P_SH[1])
        r = math.radians(sd * a)
        paste(c, rrect(92, 140, 34, P_GLOVE, angle=sd * a, bevel=20, spec=0.6), cx + sd * P_SH[0] + math.sin(r) * 265, P_SH[1] + math.cos(r) * 265)
        paste(c, ellipse(150, 120, P_DRESS, bevel=34, spec=0.5), cx + sd * 150, 780)
    for k in range(-3, 4):  # spiky collar
        paste(c, poly([(0, 150), (34, 0), (68, 150)], P_DRESS_D, bevel=14, spec=0.5)[0].rotate(-k * 16, expand=True, resample=Image.BICUBIC), cx + k * 58, 690 + abs(k) * 14)
    paste(c, rrect(90, 110, 36, P_SKIN, bevel=20), cx, 694)
    cy = 490
    paste(c, ellipse(440, 430, P_HAIR, bevel=70, spec=0.5), cx, cy - 30)
    for sd in (-1, 1):
        paste(c, ellipse(54, 74, P_SKIN), cx + sd * 176, cy + 10)
        paste(c, ellipse(38, 60, (255, 200, 80), bevel=10, spec=1.0), cx + sd * 184, cy + 78)
    paste(c, rrect(342, 380, 150, P_SKIN, bevel=64, spec=0.45), cx, cy)
    for sd in (-1, 1):
        paste(c, ellipse(240, 120, P_HAIR, angle=sd * 24, bevel=28, spec=0.6), cx + sd * 92, cy - 168)
    paste(c, ellipse(230, 150, P_HAIR, bevel=44, spec=0.6), cx, cy - 222)
    prickle_face(c, cx, cy, face)
    return c


@lru_cache(maxsize=48)
def cactus(mood='grump', spike=0, sweater=False, flop=False):
    """Small round cactus in a terracotta pot with a face. 480x620, pot bottom = sprite bottom. spike = extra big spikes."""
    W, H = 480, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = 240
    body = (cx, 320)
    for sd, y in ((-1, 330), (1, 290)):
        paste(c, rrect(120, 62, 30, CACT_D, bevel=18, spec=0.4), cx + sd * 130, y + 30)
        paste(c, rrect(66, 130, 32, CACT, bevel=20, spec=0.45), cx + sd * 178, y - 16)
    rnd = random.Random(1)
    for k in range(13):
        a = math.radians(-200 + k * 18.5)
        paste(c, rrect(9, 46, 4, (250, 246, 220), angle=-math.degrees(a) - 90, bevel=3, spec=0.4), cx + math.cos(a) * 126, 250 + math.sin(a) * 136)
    for k in range(spike):
        a = math.radians((-125, -55, -90)[k % 3]); 
        sp = poly([(0, 150), (28, 0), (56, 150)], (255, 250, 226), bevel=12, spec=0.7)[0].rotate(-math.degrees(a) - 90, expand=True, resample=Image.BICUBIC)
        paste(c, sp, cx + math.cos(a) * 176, 250 + math.sin(a) * 180)
    paste(c, rrect(250, 360, 124, CACT, bevel=62, spec=0.45), cx, 320)
    for k in (-1, 0, 1):
        paste(c, rrect(8, 240, 4, CACT_D, bevel=3, spec=0.1), cx + k * 68, 330)
    if sweater:
        paste(c, rrect(262, 170, 50, (240, 96, 110), bevel=34, spec=0.3), cx, 440)
        for k in range(8):
            paste(c, poly([(0, 24), (14, 0), (28, 24)], (255, 246, 230), bevel=4)[0], cx - 108 + k * 31, 430)
        paste(c, rrect(250, 34, 16, (200, 64, 82), bevel=10, spec=0.2), cx, 368)
    eyes(c, cx, 246, 50, 66, {'grump': 'stern', 'angry': 'angry'}.get(mood, mood))
    mouth(c, cx, 318, 56, {'grump': 'sad', 'angry': 'sad'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(44, 24, lambda d, s: d.ellipse([0, 0, 44 * s, 24 * s], fill=150), (255, 140, 130), flat_=True), cx + sd * 88, 290)
    paste(c, poly([(0, 0), (250, 0), (214, 130), (36, 130)], (214, 112, 66), bevel=30, spec=0.4)[0], cx, 550)
    paste(c, rrect(280, 52, 18, (232, 132, 80), bevel=16, spec=0.4), cx, 492)
    return c


CTOP = 620 - 140   # top of the cactus above its pot bottom


@lru_cache(maxsize=2)
def megaphone():
    """Cow-sized megaphone on wheels, bell facing left. 1300x900; bell centre (190, 380)."""
    W, H = 1300, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(700, 44, 18, (90, 80, 110), bevel=12, spec=0.6), 700, 700)
    for x in (520, 900):
        paste(c, rrect(40, 250, 16, (90, 80, 110), bevel=12, spec=0.6), x, 600)
        paste(c, ellipse(190, 190, (54, 48, 66), bevel=34, spec=0.5), x, 790)
        paste(c, ellipse(84, 84, (255, 200, 80), bevel=20, spec=0.9), x, 790)
    m = mask(960, 760, lambda d, s: d.polygon([(0, 0), (700 * s, 270 * s), (960 * s, 280 * s), (960 * s, 480 * s), (700 * s, 490 * s), (0, 760 * s)], fill=255))
    paste(c, shade(m, (240, 84, 70), bevel=90, spec=0.6), 190 + 480, 380)
    paste(c, rrect(70, 260, 30, (250, 250, 250), bevel=20, spec=0.6), 900, 380)
    paste(c, rrect(170, 240, 60, (74, 62, 96), bevel=40, spec=0.6), 1150, 380)
    paste(c, ellipse(250, 780, (250, 246, 240), bevel=40, spec=0.7), 190, 380)
    paste(c, ellipse(190, 680, (110, 30, 44), bevel=60, spec=0.15), 180, 380)
    paste(c, ellipse(90, 330, (60, 14, 26), bevel=30, spec=0.1), 210, 380)
    return c


# ------------------------------------------------------------------ monkey
@lru_cache(maxsize=16)
def monkey(mood='happy', case=False, banana=True, arms='out'):
    """520x640"""
    W, H = 560, 640
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    br, tan = (146, 92, 58), (244, 204, 160)
    cx = 270
    paste(c, custom(200, 300, lambda d, s: d.arc([-120 * s, 20 * s, 170 * s, 280 * s], -90, 110, fill=255, width=int(30 * s)), br, bevel=10), 440, 420)
    for sd in (-1, 1):
        paste(c, rrect(62, 130, 28, br, bevel=18), cx + sd * 54, 560)
        paste(c, ellipse(100, 48, tan, bevel=14), cx + sd * 62, 616)
        a = {'out': 60, 'down': 16, 'up': 150}[arms]
        paste(c, arm_sprite(140, 50, br, sd * a, tan, 34)[0], cx + sd * 90, 400)
    paste(c, ellipse(230, 250, br, bevel=56, spec=0.3), cx, 450)
    paste(c, ellipse(150, 170, tan, bevel=36, spec=0.2), cx, 466)
    for sd in (-1, 1):
        paste(c, ellipse(110, 110, br, bevel=26), cx + sd * 150, 220)
        paste(c, ellipse(66, 66, tan, bevel=16), cx + sd * 150, 222)
    paste(c, ellipse(290, 270, br, bevel=64, spec=0.35), cx, 210)
    for sd in (-1, 1):
        paste(c, ellipse(130, 140, tan, bevel=30, spec=0.25), cx + sd * 52, 190)
    paste(c, ellipse(220, 130, tan, bevel=36, spec=0.3), cx, 266)
    for k in (-1, 0, 1):
        paste(c, ellipse(34, 70, br, angle=-k * 24, bevel=10), cx + k * 26, 74)
    eyes(c, cx, 186, 50, 56, mood)
    paste(c, ellipse(40, 24, (110, 66, 44), bevel=6), cx, 234)
    mouth(c, cx, 280, 76, mood)
    if banana and not case:
        b = custom(150, 120, lambda d, s: (d.ellipse([0, -70 * s, 150 * s, 110 * s], fill=255), d.ellipse([10 * s, -100 * s, 140 * s, 66 * s], fill=0)), (255, 222, 60), bevel=14, spec=0.6)
        hx = {'out': 240, 'down': 130, 'up': 170}[arms]; hy = {'out': 470, 'down': 560, 'up': 270}[arms]
        paste(c, b, min(480, cx + hx - 20), hy)
    if case:
        paste(c, custom(90, 60, lambda d, s: d.arc([6 * s, 6 * s, 84 * s, 110 * s], 180, 360, fill=255, width=int(14 * s)), (90, 60, 40), bevel=4), 96, 520)
        paste(c, rrect(180, 120, 18, (196, 130, 70), bevel=18, spec=0.5), 96, 576)
        for x in (50, 142):
            paste(c, rrect(16, 120, 5, (120, 76, 44), bevel=5), x, 576)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def wheel():
    c = Image.new('RGBA', (700, 420), (0, 0, 0, 0))
    paste(c, custom(620, 300, lambda d, s: d.ellipse([16 * s, 16 * s, 604 * s, 284 * s], outline=255, width=int(46 * s)), (58, 54, 70), bevel=16, spec=0.8), 350, 210)
    paste(c, rrect(560, 40, 18, (78, 74, 92), bevel=12, spec=0.6), 350, 214)
    paste(c, ellipse(150, 96, (90, 86, 106), bevel=24, spec=0.8), 350, 214)
    return c


@lru_cache(maxsize=2)
def notebook():
    c = Image.new('RGBA', (560, 420), (0, 0, 0, 0))
    paste(c, rrect(540, 400, 20, (90, 150, 230), bevel=16, spec=0.5), 280, 210)
    paste(c, rrect(500, 366, 12, (255, 254, 246), bevel=10, spec=0.1, amb=0.7), 280, 208)
    d = ImageDraw.Draw(c)
    for y in (110, 180, 250, 320):
        d.line([(50, y), (510, y)], fill=(170, 205, 245, 255), width=4)
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf' if __import__('os').path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSerif-BoldItalic.ttf') else FONT, 62)
    for k, tx in enumerate(('My name is', 'Hazel and I', 'like bees.')):
        d.text((64, 46 + k * 70), tx, font=f, fill=(60, 60, 150, 255))
    return c


@lru_cache(maxsize=2)
def chalkboard():
    c = Image.new('RGBA', (1180, 640), (0, 0, 0, 0))
    paste(c, rrect(1180, 640, 40, (150, 95, 55), bevel=26), 590, 320)
    paste(c, rrect(1100, 560, 26, (40, 95, 70), bevel=20, spec=0.15, amb=0.7), 590, 320)
    d = ImageDraw.Draw(c); ch = (236, 240, 236, 255)
    d.text((90, 90), 'A B C', font=ImageFont.truetype(FONT, 130), fill=ch)
    for k in range(3):
        x = 800 + k * 110; y = 380 - (k % 2) * 40
        d.line([(x, y), (x, 540)], fill=(150, 220, 150, 255), width=8)
        for j in range(6):
            a = j / 6 * 6.283
            d.ellipse([x + math.cos(a) * 28 - 17, y + math.sin(a) * 28 - 17, x + math.cos(a) * 28 + 17, y + math.sin(a) * 28 + 17], outline=ch, width=5)
    return c


@lru_cache(maxsize=4)
def mirror(inner=True):
    """Tall oval mirror 700x1300."""
    c = Image.new('RGBA', (700, 1400), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(50, 260, 20, (206, 150, 50), angle=sd * 24, bevel=14, spec=0.7), 350 + sd * 160, 1260)
    paste(c, ellipse(660, 1180, (245, 190, 70), bevel=40, spec=0.9), 350, 610)
    paste(c, ellipse(560, 1080, (196, 226, 246), bevel=20, spec=0.5, amb=0.7), 350, 610)
    return c


def in_mirror(spr, s, x, y):
    """Mirror with a sprite's reflection inside."""
    c = mirror().copy()
    lay = Image.new('RGBA', c.size, (0, 0, 0, 0))
    im = spr.resize((int(spr.size[0] * s), int(spr.size[1] * s)), Image.BILINEAR).transpose(Image.FLIP_LEFT_RIGHT)
    safe_paste(lay, im, x, y)
    m = mask(700, 1400, lambda d, sc: d.ellipse([75 * sc, 75 * sc, 625 * sc, 1145 * sc], fill=255))
    a = np.array(lay); a[..., 3] = np.minimum(a[..., 3], np.asarray(m)); a[..., :3] = (a[..., :3] * 0.88 + np.array([200, 225, 245]) * 0.12).astype(np.uint8)
    c.alpha_composite(Image.fromarray(a))
    d = Image.new('RGBA', c.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(d)
    dd.polygon([(180, 300), (300, 190), (330, 190), (180, 340)], fill=(255, 255, 255, 120))
    dd.polygon([(170, 390), (390, 180), (410, 180), (170, 420)], fill=(255, 255, 255, 80))
    c.alpha_composite(d)
    return c


@lru_cache(maxsize=2)
def doormat():
    c = Image.new('RGBA', (760, 300), (0, 0, 0, 0))
    paste(c, poly([(90, 0), (670, 0), (760, 280), (0, 280)], (166, 118, 70), bevel=16, spec=0.1)[0], 380, 150)
    d = ImageDraw.Draw(c)
    for k in range(38):
        d.line([(6 + k * 20, 282), (2 + k * 20, 299)], fill=(140, 96, 56, 255), width=7)
    f = ImageFont.truetype(FONT, 110); bb = d.textbbox((0, 0), 'GO AWAY', font=f)
    d.text((380 - (bb[0] + bb[2]) / 2, 150 - (bb[1] + bb[3]) / 2), 'GO AWAY', font=f, fill=(66, 40, 30, 255))
    return c


@lru_cache(maxsize=12)
def tiny_sweater(i=0):
    cols = [(240, 96, 110), (90, 170, 240), (255, 196, 60), (130, 204, 120), (190, 130, 240), (255, 150, 90), (90, 200, 200), (250, 140, 190)]
    col = cols[i % 8]; dk = tuple(int(v * 0.78) for v in col)
    c = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, rrect(64, 150, 28, dk, angle=sd * 36, bevel=16, spec=0.2), 150 + sd * 94, 116)
        paste(c, rrect(64, 26, 10, (255, 248, 236), angle=sd * 36, bevel=8, spec=0.2), 150 + sd * 134, 170)
    paste(c, rrect(170, 190, 36, col, bevel=28, spec=0.25), 150, 140)
    paste(c, rrect(160, 28, 12, (255, 248, 236), bevel=8, spec=0.2), 150, 222)
    paste(c, rrect(92, 34, 14, dk, bevel=10, spec=0.2), 150, 48)
    if i % 2 == 0:
        for k in range(5):
            paste(c, poly([(0, 22), (13, 0), (26, 22)], (255, 248, 236), bevel=4)[0], 98 + k * 26, 140)
    else:
        paste(c, heart_small(), 150, 136)
    return c


@lru_cache(maxsize=1)
def heart_small():
    m = mask(70, 64, lambda d, s: (d.ellipse([0, 0, 37 * s, 37 * s], fill=255), d.ellipse([33 * s, 0, 70 * s, 37 * s], fill=255), d.polygon([(4 * s, 27 * s), (66 * s, 27 * s), (35 * s, 64 * s)], fill=255)))
    return shade(m, (255, 250, 240), bevel=8, spec=0.3)


@lru_cache(maxsize=4)
def little_prickle(mood='sad', hug=False):
    """Lady Prickle as a small girl, sitting height. 600x1120"""
    c = Image.new('RGBA', (640, 1120), (0, 0, 0, 0))
    cx = 320
    for sd in (-1, 1):
        paste(c, rrect(64, 200, 28, (250, 246, 240), bevel=16), cx + sd * 48, 970)
        paste(c, rrect(106, 52, 24, (70, 50, 80), bevel=14, spec=0.7), cx + sd * 54, 1084)
    paste(c, poly([(150, 0), (330, 0), (450, 300), (30, 300)], (170, 120, 210), bevel=40, spec=0.4)[0], cx, 790)
    for sd in (-1, 1):
        paste(c, arm_sprite(150, 62, (150, 100, 190), sd * (14 if not hug else -38), P_SKIN, 36)[0], cx + sd * 104, 690)
    cy = 460
    for sd in (-1, 1):
        paste(c, ellipse(120, 230, P_HAIR, angle=sd * 18, bevel=34, spec=0.5), cx + sd * 216, cy + 70)
        paste(c, ellipse(54, 54, (255, 200, 80), bevel=14, spec=0.8), cx + sd * 190, cy - 30)
    paste(c, ellipse(420, 380, P_HAIR, bevel=70, spec=0.45), cx, cy - 46)
    paste(c, rrect(336, 316, 120, P_SKIN, bevel=54), cx, cy)
    paste(c, rrect(350, 104, 50, P_HAIR, bevel=28, spec=0.5), cx, cy - 140)
    for sd in (-1, 1):
        paste(c, ellipse(52, 66, (70, 40, 90), bevel=8, spec=1.0), cx + sd * 68, cy - 6)
        glint(c, cx + sd * 68 - 9, cy - 20, 9)
        paste(c, rrect(62, 14, 7, P_HAIR, angle=-sd * (18 if mood == 'sad' else 6), bevel=4), cx + sd * 68, cy - 64)
        if mood == 'sad':
            paste(c, ellipse(22, 34, (120, 180, 255), spec=1.0), cx + sd * 78, cy + 54)
    mouth(c, cx, cy + 92, 76, 'sad' if mood == 'sad' else 'soft')
    return c


@lru_cache(maxsize=2)
def prickle_house():
    """Crooked purple house covered in thorns. 1100x1400"""
    W, H = 1100, 1400
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wall = (138, 120, 168)
    for sd in (-1, 1):
        for k in range(6):
            sp = poly([(0, 80), (30, 0), (60, 80)], (90, 74, 120), bevel=12)[0].rotate(-sd * 90, expand=True, resample=Image.BICUBIC)
            paste(c, sp, 550 + sd * 425, 640 + k * 120)
    paste(c, rrect(800, 820, 40, wall, bevel=60, spec=0.3), 550, 960)
    paste(c, poly([(0, 480), (440, 0), (620, 120), (1060, 480)], (74, 56, 104), bevel=40, spec=0.4)[0], 550, 340)
    paste(c, rrect(110, 260, 16, (110, 92, 140), bevel=20), 830, 180)
    for k in range(7):
        paste(c, poly([(0, 90), (26, 0), (52, 90)], (60, 44, 86), bevel=10, spec=0.5)[0], 130 + k * 140, 590)
    for sd in (-1, 1):
        paste(c, rrect(200, 230, 24, (64, 50, 90), bevel=14), 550 + sd * 255, 830)
        paste(c, rrect(160, 190, 14, (255, 220, 130), bevel=12, spec=0.5, amb=0.8), 550 + sd * 255, 830)
        paste(c, rrect(160, 14, 4, (64, 50, 90), bevel=4), 550 + sd * 255, 830)
        paste(c, rrect(14, 190, 4, (64, 50, 90), bevel=4), 550 + sd * 255, 830)
    paste(c, rrect(250, 470, 40, (64, 50, 90), bevel=20), 550, 1140)
    paste(c, rrect(206, 440, 30, (176, 72, 96), bevel=24, spec=0.4), 550, 1156)
    paste(c, ellipse(38, 38, (255, 200, 80), bevel=10, spec=1.0), 620, 1170)
    return c


@lru_cache(maxsize=1)
def bandaid():
    c = Image.new('RGBA', (240, 90), (0, 0, 0, 0))
    paste(c, rrect(230, 76, 36, (250, 206, 160), bevel=12, spec=0.3), 120, 45)
    paste(c, rrect(84, 70, 10, (255, 232, 206), bevel=8, spec=0.2), 120, 45)
    d = ImageDraw.Draw(c)
    for x in (34, 54, 186, 206):
        for y in (32, 56):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(214, 160, 116, 255))
    return c


if __name__ == '__main__':
    it = [('hz_' + f, hazel(f)) for f in ('happy', 'shock', 'sad', 'soft', 'determined', 'nervous', 'talk', 'calm')] + [('bucket', hazel('nervous', bucket=True))]
    it += [('f_' + k, flower(k)) for k in ('daisy', 'rose', 'tulip', 'sun', 'pink', 'cact', 'plastic')] + [('wilt', flower('sun', True)), ('jungle', jungle()), ('jw', jungle(True))]
    it += [('dot_' + m, dot(m, i % 3)) for i, m in enumerate(('happy', 'cheer', 'sad', 'shock', 'strain'))]
    it += [('pr_' + f, prickle(f, a)) for f, a in (('smug', (14, 14)), ('yell', (60, 14)), ('shock', (80, 80)), ('sad', (14, 14)), ('soft', (14, 30)), ('laugh', (140, 140)), ('talk', (14, 14)))]
    it += [('cac', cactus()), ('cac3', cactus('angry', 2)), ('cacs', cactus('happy', 0, True)), ('mega', megaphone()), ('cow', cow(False)), ('monk', monkey()), ('monkc', monkey('sad', True, arms='down')), ('wheel', wheel()), ('nb', notebook()), ('cb', chalkboard()), ('mir', in_mirror(adult('mayorb'), 0.75, 350, 800)), ('mat', doormat()), ('sw', tiny_sweater(0)), ('sw1', tiny_sweater(1)), ('lp', little_prickle()), ('lph', little_prickle('happy', True)), ('ph', prickle_house()), ('band', bandaid()), ('drv', adult('driver', face='grump')), ('drvc', adult('driver', face='cry')), ('mayb', adult('mayorb', face='sad'))]
    n = 11
    c = Image.new('RGBA', (n * 180, (len(it) + n - 1) // n * 320), (150, 190, 220, 255)); d = ImageDraw.Draw(c)
    for i, (nm, s) in enumerate(it):
        x, yy = i % n * 180, i // n * 320
        d.text((x + 4, yy + 2), nm, fill=(0, 0, 0)); s = s.copy(); s.thumbnail((174, 300)); c.alpha_composite(s, (x + 3, yy + 16))
    c.convert('RGB').save('/tmp/cast.jpg', quality=92)
