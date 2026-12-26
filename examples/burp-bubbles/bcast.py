"""Burp-bubble story cast: Ben (messy brown hair, teal sweater with a yellow star, red sneakers), Fizz the tiniest green
glass soda bottle with a red cap and a face, Madame Needle (very tall, long violet dress, giant red pincushion hat full
of pins, pointy umbrella), the bubble effect and props."""
from elib import *

B_SKIN = (236, 186, 146)
B_HAIR = (110, 66, 40)
B_HAIR_D = (86, 50, 30)
SWT = (40, 180, 190)
SWT_D = (28, 140, 150)
STAR = (255, 210, 60)
B_PANTS = (70, 80, 150)
B_SHOE = (235, 70, 70)
GLASS = (110, 210, 140)
GLASS_D = (70, 170, 105)
CAP = (230, 60, 60)
N_SKIN = (240, 212, 192)
DRESS = (130, 90, 190)
DRESS_D = (100, 66, 150)
CUSH = (225, 60, 75)
N_HAIR = (60, 40, 60)


# ------------------------------------------------------------------ Ben
@lru_cache(maxsize=48)
def ben_head(face='happy', cheeks=0):
    W_, H_ = 900, 940
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, B_SKIN), cx + sd * 200, cy + 10)
    hw = 396 + (60 if cheeks else 0)
    skin = mixc(B_SKIN, (150, 70, 170), 0.45) if cheeks == 2 else B_SKIN
    paste(c, rrect(hw, 356 + (20 if cheeks else 0), 140, skin, bevel=60), cx, cy)
    # messy short hair: a cap of tufts
    paste(c, custom(440, 220, lambda d, s: d.chord([0, 0, 440 * s, 400 * s], 180, 360, fill=255), B_HAIR, bevel=60, spec=0.7, shin=50), cx, cy - 150)
    for dx, dy, a in ((-150, -190, 30), (-60, -230, 10), (40, -235, -10), (130, -205, -30), (190, -150, -50)):
        paste(c, ellipse(150, 120, B_HAIR, angle=a, bevel=40, spec=0.6), cx + dx, cy + dy)
    paste(c, ellipse(120, 90, B_HAIR_D, angle=-20, bevel=30, spec=0.5), cx - 120, cy - 140)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(50, 38, mixc(B_SKIN, (170, 90, 70), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=120), (255, 110, 110), flat_=True), cx + sd * 135, cy + 74)
    return c


@lru_cache(maxsize=48)
def ben_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(110, 220, 44, B_PANTS, bevel=30), cx + sd * 66, 610)
        paste(c, rrect(160, 90, 40, B_SHOE, bevel=26, spec=0.8), cx + sd * 80, 750)
        paste(c, rrect(160, 22, 10, (250, 250, 250), bevel=8), cx + sd * 80, 785)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, SWT_D, sd * a, B_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(330, 380, 90, SWT, bevel=70, spec=0.55), cx, 440)
    paste(c, rrect(330, 50, 24, SWT_D, bevel=20), cx, 620)
    star = [(math.cos(math.radians(-90 + k * 36)) * (70 if k % 2 == 0 else 30), math.sin(math.radians(-90 + k * 36)) * (70 if k % 2 == 0 else 30)) for k in range(10)]
    sp, _ = poly([(x + 80, y + 80) for x, y in star], STAR, bevel=12, spec=0.9)
    paste(c, sp, cx, 440)
    return c


@lru_cache(maxsize=96)
def ben(face='happy', arms=(8, 8), tilt=0.0, cheeks=0):
    body = ben_body(tuple(int(a) for a in arms))
    head = ben_head(face, cheeks)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1700
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 900)
    return c


BEN_TOP = 1060
BEN_FACE = 650


# ------------------------------------------------------------------ Fizz the soda bottle
@lru_cache(maxsize=48)
def fizz(mood='happy', cap=True, cork=False, arms=0):
    """Bottom centre = bottle bottom."""
    W_, H_ = 520, 900
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_
    for sd in (-1, 1):
        paste(c, ellipse(56, 130, GLASS_D, angle=sd * (40 + arms), bevel=20, spec=0.6), cx + sd * 175, by - 260 - arms)
    m = mask(320, 640, lambda d, s: (d.rounded_rectangle([0, 260 * s, 320 * s, 640 * s], radius=int(90 * s), fill=255),
                                     d.polygon([(30 * s, 300 * s), (110 * s, 80 * s), (210 * s, 80 * s), (290 * s, 300 * s)], fill=255),
                                     d.rectangle([110 * s, 0, 210 * s, 120 * s], fill=255)))
    paste(c, shade(m, GLASS, bevel=60, spec=1.0, shin=60), cx, by - 320)
    # bubbles inside
    if mood != 'flat':
        for (dx, dy, r) in ((-80, -120, 26), (60, -170, 20), (-30, -230, 16), (90, -90, 14), (20, -300, 12)):
            paste(c, ellipse(r * 2, r * 2, (220, 255, 230), bevel=6, spec=1.0), cx + dx, by + dy)
    # label
    paste(c, rrect(300, 190, 40, (255, 250, 235), bevel=24, spec=0.4), cx, by - 330)
    sp, _ = poly([(math.cos(math.radians(-90 + k * 36)) * (34 if k % 2 == 0 else 14) + 40, math.sin(math.radians(-90 + k * 36)) * (34 if k % 2 == 0 else 14) + 40) for k in range(10)], STAR, bevel=6, spec=0.9)
    paste(c, sp, cx + 110, by - 400)
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx, by - 360, 60, 62, e)
    mouth(c, cx, by - 280, 76, {'flat': 'sad', 'talk': 'shock'}.get(mood, mood))
    if cork:
        paste(c, rrect(130, 120, 30, (196, 150, 100), bevel=30, spec=0.4), cx, by - 650)
        for k in range(6):
            paste(c, ellipse(14, 14, (160, 115, 70), bevel=3), cx - 40 + (k * 37) % 90, by - 690 + (k * 23) % 80)
    elif cap:
        paste(c, rrect(140, 60, 20, CAP, bevel=20, spec=0.9), cx, by - 640)
        for k in range(6):
            paste(c, rrect(16, 60, 6, mixc(CAP, (0, 0, 0), 0.2), bevel=4), cx - 55 + k * 22, by - 640)
    return c


def bottle_cap():
    c = Image.new('RGBA', (160, 80), (0, 0, 0, 0))
    paste(c, rrect(140, 60, 20, CAP, bevel=20, spec=0.9), 80, 40)
    return c


# ------------------------------------------------------------------ Madame Needle
NW_, NH_ = 1000, 2400


@lru_cache(maxsize=64)
def needle(face='frown', arms=(12, 12), umb='hold', point=False, hat=True):
    """umb: 'hold' (umbrella in right hand, tip up), 'jab' (pointing forward), None."""
    c = Image.new('RGBA', (NW_, NH_), (0, 0, 0, 0))
    cx, by = NW_ // 2, NH_
    for sd in (-1, 1):
        paste(c, rrect(200, 80, 36, (60, 40, 70), bevel=22, spec=0.9), cx + sd * 100, by - 40)
    ar = (arms[0], 120 if point or umb == 'jab' else arms[1])
    for sd, a in ((-1, ar[0]), (1, ar[1])):
        sp, _ = arm_sprite(330, 90, DRESS_D, sd * a, N_SKIN, 50)
        paste(c, sp, cx + sd * 170, by - 1150)
    m = mask(600, 1100, lambda d, s: d.polygon([(200 * s, 0), (400 * s, 0), (600 * s, 1100 * s), (0, 1100 * s)], fill=255))
    paste(c, shade(m, DRESS, bevel=80, spec=0.6, shin=40), cx, by - 620)
    paste(c, rrect(600, 70, 30, DRESS_D, bevel=20), cx, by - 100)
    for y in (-1060, -930, -800):
        paste(c, ellipse(40, 40, (250, 230, 120), bevel=12, spec=1.0), cx, by + y)
    hy = by - 1430
    paste(c, rrect(150, 120, 50, N_SKIN, bevel=30), cx, hy + 190)
    paste(c, rrect(360, 410, 150, N_SKIN, bevel=64, spec=0.4), cx, hy)
    # dark hair tight to the head
    paste(c, custom(400, 200, lambda d, s: d.chord([0, 0, 400 * s, 380 * s], 180, 360, fill=255), N_HAIR, bevel=50, spec=0.6), cx, hy - 150)
    ey = hy - 10
    e = {'frown': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock', 'puff': 'shock'}.get(face, face)
    eyes(c, cx, ey, 78, 76, e)
    if face in ('frown', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(120, 28, 14, N_HAIR, angle=sd * 18, bevel=8), cx + sd * 80, ey - 70)
    paste(c, ellipse(56, 74, mixc(N_SKIN, (210, 140, 120), 0.5), bevel=14, spec=0.5), cx, hy + 54)
    my = hy + 140
    if face in ('talk', 'shock'):
        paste(c, ellipse(70, 70, MOUTH, bevel=8), cx, my + 10)
    elif face == 'puff':
        for sd in (-1, 1):
            paste(c, ellipse(120, 110, mixc(N_SKIN, (240, 120, 140), 0.4), bevel=30, spec=0.6), cx + sd * 120, hy + 90)
        paste(c, ellipse(40, 30, MOUTH, bevel=6), cx, my + 10)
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
        paste(c, pin_hat(), cx, hy - 330)
    # umbrella: long and very pointy
    if umb == 'hold':
        paste(c, pointy_umbrella(), cx + 215, by - 1260)
    elif umb == 'jab':
        u = pointy_umbrella().rotate(-90, expand=True, resample=Image.BICUBIC)
        paste(c, u, cx + 560, by - 1290)
    return c


NEEDLE_HEAD = 1430
NEEDLE_TOP = 1430 + 560


@lru_cache(maxsize=1)
def pin_hat():
    c = Image.new('RGBA', (560, 520), (0, 0, 0, 0))
    cx = 280
    # pins first (behind the cushion top)
    rnd = random.Random(4)
    cols = [(255, 214, 60), (90, 200, 255), (140, 230, 120), (255, 150, 200), (255, 255, 255)]
    for k in range(11):
        a = math.radians(-160 + k * 14 + rnd.uniform(-4, 4))
        x0, y0 = cx + math.cos(a) * 150, 330 + math.sin(a) * 150
        x1, y1 = cx + math.cos(a) * 250, 330 + math.sin(a) * 270
        d = ImageDraw.Draw(c)
        d.line([(x0, y0), (x1, y1)], fill=(200, 205, 215, 255), width=8)
        paste(c, ellipse(36, 36, cols[k % 5], bevel=10, spec=1.0), x1, y1)
    paste(c, ellipse(400, 300, CUSH, bevel=90, spec=0.7, shin=40), cx, 340)
    for dx in (-100, 0, 100):
        paste(c, rrect(10, 260, 5, mixc(CUSH, (0, 0, 0), 0.25), bevel=3), cx + dx, 340)
    paste(c, rrect(440, 60, 30, (90, 160, 80), bevel=24, spec=0.6), cx, 470)
    return c


@lru_cache(maxsize=1)
def pointy_umbrella():
    """Closed umbrella, tip up, centre anchored; about 900 tall."""
    c = Image.new('RGBA', (200, 980), (0, 0, 0, 0))
    paste(c, custom(150, 140, lambda d, s: d.arc([0, 0, 150 * s, 220 * s], 0, 180, fill=255, width=int(26 * s)), (60, 40, 50), flat_=True), 120, 900)
    paste(c, rrect(22, 820, 10, (90, 70, 60), bevel=8), 100, 520)
    sp, _ = poly([(100, 100), (150, 640), (100, 700), (50, 640)], (60, 50, 100), bevel=20, spec=0.7)
    paste(c, sp, 100, 400)
    sp, _ = poly([(100, 0), (110, 140), (90, 140)], (220, 225, 235), bevel=4, spec=1.0)
    paste(c, sp, 100, 70)
    return c


# ------------------------------------------------------------------ bubbles
@lru_cache(maxsize=64)
def bubble_spr(r, square=False):
    r = max(8, int(r))
    S_ = 2 * r + 20
    c = Image.new('RGBA', (S_, S_), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    o = 10
    if square:
        d.rounded_rectangle([o, o, o + 2 * r, o + 2 * r], radius=int(r * 0.25), fill=(190, 230, 255, 60), outline=(200, 235, 255, 210), width=max(3, r // 18))
    else:
        d.ellipse([o, o, o + 2 * r, o + 2 * r], fill=(190, 230, 255, 55), outline=(210, 240, 255, 215), width=max(3, r // 18))
        d.arc([o + r * 0.2, o + r * 0.2, o + 2 * r - r * 0.2, o + 2 * r - r * 0.2], 100, 160, fill=(255, 180, 230, 150), width=max(3, r // 14))
        d.arc([o + r * 0.15, o + r * 0.15, o + 2 * r - r * 0.15, o + 2 * r - r * 0.15], 300, 350, fill=(160, 255, 220, 150), width=max(3, r // 16))
    d.ellipse([o + r * 0.45, o + r * 0.35, o + r * 0.8, o + r * 0.62], fill=(255, 255, 255, 230))
    d.ellipse([o + r * 0.9, o + r * 0.3, o + r * 1.0, o + r * 0.4], fill=(255, 255, 255, 200))
    return c


def bub(w, x, y, r, wob=0.0, t=0.0, square=False):
    """Bubble centred at (x, y)."""
    spr = bubble_spr(int(r // 6) * 6 + 6, square)
    sx = 1 + 0.04 * math.sin(t * 7 + wob)
    put(w, spr, x, y, sx=sx, sy=2 - sx, shadow=False, anchor='c')


def popburst(w, x, y, p, size=1.0, seed=0):
    """A bubble popping: droplets ring outward."""
    if p <= 0 or p >= 1:
        return
    d = ImageDraw.Draw(w)
    rnd = random.Random(seed)
    R = 60 + 160 * ease_out(p) * size
    al = int(230 * (1 - p))
    for k in range(10):
        a = k * math.pi / 5 + rnd.uniform(-0.2, 0.2)
        x1, y1 = x + math.cos(a) * R, y + math.sin(a) * R
        rr = 14 * size * (1 - p * 0.5)
        d.ellipse([x1 - rr, y1 - rr, x1 + rr, y1 + rr], fill=(200, 240, 255, al))
        d.line([(x + math.cos(a) * R * 0.6, y + math.sin(a) * R * 0.6), (x1, y1)], fill=(230, 250, 255, al), width=max(3, int(8 * size)))


def bubble_cloud(w, t, n=14, seed=0, x0=0, x1=1620, ylo=600, yhi=2400, rmin=60, rmax=200, rise=120):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1) + 40 * math.sin(t * 1.1 + k)
        y = rnd.uniform(ylo, yhi) - (t * rise + rnd.uniform(0, 300)) % (yhi - ylo + 400) + 200
        bub(w, x, y, rnd.uniform(rmin, rmax), wob=k, t=t)


# ------------------------------------------------------------------ props
@lru_cache(maxsize=1)
def table_feast():
    c = table_spr(1500).copy() if callable(table_spr) else Image.new('RGBA', (1500, 600), (0, 0, 0, 0))
    return c


@lru_cache(maxsize=1)
def juice_glass():
    c = Image.new('RGBA', (160, 230), (0, 0, 0, 0))
    paste(c, rrect(130, 200, 30, (255, 170, 40), bevel=24, spec=1.0), 80, 120)
    paste(c, rrect(140, 24, 12, (255, 255, 255), bevel=8, spec=0.9), 80, 25)
    return c


@lru_cache(maxsize=1)
def lemonade():
    c = Image.new('RGBA', (180, 300), (0, 0, 0, 0))
    paste(c, rrect(140, 230, 30, (250, 240, 120), bevel=24, spec=1.0), 90, 175)
    paste(c, rrect(12, 160, 6, (255, 100, 140), angle=12, bevel=4), 120, 70)
    paste(c, ellipse(70, 70, (255, 230, 60), bevel=16, spec=0.8), 50, 70)
    return c


@lru_cache(maxsize=1)
def stairs_spr():
    c = Image.new('RGBA', (900, 900), (0, 0, 0, 0))
    for k in range(6):
        paste(c, rrect(900 - k * 150, 150, 20, (190, 140, 100), bevel=20, spec=0.4), 450 + k * 75, 900 - 75 - k * 150)
    return c


@lru_cache(maxsize=1)
def pin_house():
    c = Image.new('RGBA', (1300, 1500), (0, 0, 0, 0))
    cx = 650
    paste(c, rrect(900, 800, 40, (150, 150, 165), bevel=40, spec=0.3), cx, 1100)
    sp, _ = poly([(0, 450), (450, 0), (900, 450)], (110, 110, 125), bevel=40, spec=0.4)
    paste(c, sp, cx, 500)
    paste(c, rrect(220, 360, 30, (80, 60, 70), bevel=20), cx, 1320)
    d = ImageDraw.Draw(c)
    rnd = random.Random(8)
    for k in range(60):
        x, y = rnd.uniform(220, 1080), rnd.uniform(300, 1450)
        if abs(x - cx) < 120 and y > 1130:
            continue
        a = rnd.uniform(0, 2 * math.pi)
        x1, y1 = x + math.cos(a) * 70, y + math.sin(a) * 70
        d.line([(x, y), (x1, y1)], fill=(215, 220, 230, 255), width=8)
        d.ellipse([x1 - 16, y1 - 16, x1 + 16, y1 + 16], fill=((255, 214, 60), (90, 200, 255), (255, 120, 150))[k % 3] + (255,))
    return c


@lru_cache(maxsize=1)
def girl_photo():
    c = Image.new('RGBA', (620, 720), (0, 0, 0, 0))
    paste(c, rrect(620, 720, 30, (170, 120, 70), bevel=30, spec=0.6), 310, 360)
    paste(c, rrect(520, 620, 16, (235, 220, 190), bevel=10, spec=0.2), 310, 360)
    g = skid(1).copy()
    g = g.resize((g.size[0] * 330 // g.size[1], 330))
    paste(c, g, 310, 380)
    paste(c, bubble_spr(186), 310, 380)
    return c


@lru_cache(maxsize=1)
def piano():
    c = Image.new('RGBA', (900, 700), (0, 0, 0, 0))
    paste(c, rrect(860, 420, 40, (40, 36, 50), bevel=40, spec=0.8), 450, 260)
    paste(c, rrect(800, 90, 14, (250, 250, 250), bevel=10, spec=0.5), 450, 500)
    for k in range(12):
        paste(c, rrect(30, 54, 6, (30, 30, 36), bevel=4), 100 + k * 64, 480)
    for x in (80, 820):
        paste(c, rrect(50, 200, 16, (40, 36, 50), bevel=14), x, 600)
    return c


@lru_cache(maxsize=1)
def tophat_spr():
    return hat() if callable(hat) else Image.new('RGBA', (10, 10))
