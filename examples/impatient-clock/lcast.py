"""Impatient-clock story cast: Lily (copper hair with two pigtails and bangs, coral sweater with a white heart, navy
pants, white-red sneakers), Sandy the tiniest hourglass, Mister Rush (very tall, red racing jacket with a yellow
lightning bolt, slick silver swoop, thin mustache, a stopwatch as big as a wheel), alarm clocks and props."""
from gcast import *

L_SKIN = (255, 214, 182)
L_SKIN_D = (236, 180, 150)
L_HAIR = (196, 92, 44)
L_HAIR_L = (236, 150, 96)
SWEAT = (255, 120, 110)
SWEAT_D = (226, 86, 86)
L_PANTS = (60, 70, 130)
L_SHOE = (250, 250, 250)
CLK = (240, 60, 60)
CLK_D = (190, 40, 46)
GOLD = (250, 200, 60)
GLASS = (200, 235, 255)
SAND = (250, 210, 110)
WOOD = (170, 110, 60)
WOOD_D = (130, 80, 44)
R_SKIN = (246, 206, 176)
JACKET = (226, 40, 50)
JACKET_D = (170, 26, 36)
SILVER = (214, 220, 230)
R_HAIR = (150, 156, 172)
R_HAIR_L = (200, 206, 220)


# ------------------------------------------------------------------ Lily
@lru_cache(maxsize=48)
def lily_head(face='happy'):
    W_, H_ = 1000, 1000
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 560
    # pigtails behind the head
    for sd in (-1, 1):
        paste(c, ellipse(150, 230, L_HAIR, angle=sd * 20, bevel=40, spec=0.7), cx + sd * 290, cy + 40)
        paste(c, ellipse(70, 60, (90, 200, 230), bevel=16, spec=0.9), cx + sd * 238, cy - 60)
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, L_SKIN, bevel=20), cx + sd * 200, cy + 10)
    paste(c, rrect(396, 356, 140, L_SKIN, bevel=60), cx, cy)
    # hair cap and bangs
    paste(c, ellipse(440, 260, L_HAIR, bevel=60, spec=0.7), cx, cy - 150)
    for k in range(5):
        paste(c, ellipse(110, 120, L_HAIR, bevel=30, spec=0.6), cx - 150 + k * 75, cy - 110 + (k % 2) * 10)
    for k in range(3):
        paste(c, ellipse(60, 24, L_HAIR_L, angle=-20, bevel=8, spec=0.9), cx - 90 + k * 90, cy - 230 + (k % 2) * 12)
    nico_face(c, cx, cy + 20, face)
    paste(c, ellipse(40, 30, L_SKIN_D, bevel=10, spec=0.6), cx, cy + 60)
    return c


@lru_cache(maxsize=48)
def lily_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(112, 200, 44, L_PANTS, bevel=30), cx + sd * 66, 620)
        paste(c, rrect(160, 100, 44, L_SHOE, bevel=26, spec=0.9), cx + sd * 82, 740)
        paste(c, rrect(150, 26, 10, (230, 60, 70), bevel=6), cx + sd * 82, 776)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, SWEAT_D, sd * a, L_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(340, 400, 100, SWEAT, bevel=60, spec=0.5), cx, 460)
    paste(c, rrect(240, 60, 30, SWEAT_D, bevel=20), cx, 620)
    # white heart
    for sd in (-1, 1):
        paste(c, ellipse(84, 84, (255, 255, 255), bevel=16, spec=0.5), cx + sd * 34, 440)
    paste(c, poly([(0, 0), (150, 0), (75, 100)], (255, 255, 255), bevel=14, spec=0.5)[0], cx, 500)
    return c


@lru_cache(maxsize=96)
def lily(face='happy', arms=(8, 8), tilt=0.0):
    body = lily_body(tuple(int(a) for a in arms))
    head = lily_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1800
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 820)
    return c


LILY_FACE = 640
LILY_TOP = 1010      # height of the top of her head above her feet (sprite units)


# ------------------------------------------------------------------ alarm clock
@lru_cache(maxsize=64)
def alarm(ring=0, col=CLK, face=None):
    """Bottom centre = feet. ring: 0 quiet, 1/2 = bell hammer left/right (shaking)."""
    W_, H_ = 520, 560
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 300
    for sd in (-1, 1):
        paste(c, rrect(30, 90, 14, (60, 60, 70), angle=sd * 25, bevel=8), cx + sd * 120, cy + 210)
        paste(c, ellipse(150, 110, GOLD, angle=sd * 30, bevel=30, spec=1.0), cx + sd * 130, cy - 190)
    paste(c, rrect(24, 70, 10, (80, 80, 90), bevel=6), cx, cy - 230)
    hx = cx + (0 if ring == 0 else (-70 if ring == 1 else 70))
    paste(c, ellipse(50, 50, GOLD, bevel=12, spec=1.0), hx, cy - 250)
    paste(c, ellipse(400, 400, col, bevel=60, spec=0.8, shin=40), cx, cy)
    paste(c, ellipse(320, 320, (255, 252, 240), bevel=30, spec=0.5), cx, cy)
    d = ImageDraw.Draw(c)
    for k in range(12):
        a = math.radians(k * 30)
        r0, r1 = 130, 150
        d.line([(cx + r0 * math.sin(a), cy - r0 * math.cos(a)), (cx + r1 * math.sin(a), cy - r1 * math.cos(a))], fill=(60, 60, 70, 255), width=10)
    if face:
        eyes(c, cx, cy - 30, 54, 48, face)
        mouth(c, cx, cy + 60, 70, face)
    else:
        d.line([(cx, cy), (cx, cy - 110)], fill=(40, 40, 50, 255), width=16)
        d.line([(cx, cy), (cx + 70, cy + 30)], fill=(40, 40, 50, 255), width=18)
        paste(c, ellipse(36, 36, CLK_D, bevel=8, spec=1.0), cx, cy)
    return c


def ring_lines(w, x, y, p, s=1.0, n=6):
    """Little shake marks around a ringing clock."""
    d = ImageDraw.Draw(w)
    for k in range(n):
        a = math.radians(-160 + k * (140 / max(1, n - 1)))
        r0 = (230 + 40 * p) * s
        r1 = r0 + 90 * s
        for sd in (-1, 1):
            aa = a if sd > 0 else math.pi - a
            d.line([(x + r0 * math.cos(aa) * sd * sd, y + r0 * math.sin(aa)), (x + r1 * math.cos(aa), y + r1 * math.sin(aa))],
                   fill=(255, 240, 120, int(255 * (1 - p * 0.5))), width=max(4, int(16 * s)))


# ------------------------------------------------------------------ Sandy the hourglass
@lru_cache(maxsize=48)
def sandy(mood='happy', level=0.5, empty=False):
    """Bottom centre = base. level: 0 = all sand on top, 1 = all at the bottom."""
    W_, H_ = 520, 880
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    for sd in (-1, 1):
        paste(c, rrect(40, 700, 18, WOOD_D, bevel=12, spec=0.6), cx + sd * 200, by - 430)
    # glass bulbs
    for yy in (by - 250, by - 610):
        paste(c, with_alpha(ellipse(340, 330, GLASS, bevel=60, spec=1.0, shin=60), 0.75), cx, yy)
    paste(c, with_alpha(rrect(80, 120, 30, GLASS, bevel=20, spec=1.0), 0.8), cx, by - 430)
    if not empty:
        top = 1 - level
        if top > 0.05:
            paste(c, ellipse(int(280 * (0.5 + 0.5 * top)), int(220 * top) + 20, SAND, bevel=30, spec=0.5), cx, by - 560 + 60 * (1 - top))
        if level > 0.05:
            paste(c, ellipse(int(290 * (0.5 + 0.5 * level)), int(200 * level) + 30, SAND, bevel=30, spec=0.5), cx, by - 140 - 60 * level)
        if 0.05 < level < 0.95:
            paste(c, rrect(16, 220, 8, SAND, bevel=4), cx, by - 330)
    paste(c, rrect(470, 80, 34, WOOD, bevel=26, spec=0.7), cx, by - 40)
    paste(c, rrect(470, 80, 34, WOOD, bevel=26, spec=0.7), cx, by - 820)
    hy = by - 610
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy', 'calm': 'happy'}.get(mood, mood)
    eyes(c, cx, hy - 10, 60, 56, e)
    mouth(c, cx, hy + 80, 70, {'flat': 'sad', 'talk': 'shock', 'calm': 'happy'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(56, 30, lambda d, s: d.ellipse([0, 0, 56 * s, 30 * s], fill=120), (255, 120, 150), flat_=True), cx + sd * 105, hy + 50)
    return c


SANDY_FACE = 600


# ------------------------------------------------------------------ Mister Rush
RW2, RH2 = 1000, 2500


@lru_cache(maxsize=64)
def rush(face='frown', arms=(12, 12), watch=True):
    c = Image.new('RGBA', (RW2, RH2), (0, 0, 0, 0))
    cx, by = RW2 // 2, RH2
    for sd in (-1, 1):
        paste(c, rrect(110, 460, 40, (40, 44, 60), bevel=26), cx + sd * 90, by - 250)
        paste(c, rrect(220, 100, 44, (250, 250, 250), bevel=26, spec=0.8), cx + sd * 115, by - 46)
        paste(c, rrect(200, 26, 10, (230, 50, 60), bevel=8), cx + sd * 115, by - 30)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, _ = arm_sprite(360, 100, JACKET_D, sd * a, R_SKIN, 52)
        paste(c, sp, cx + sd * 180, by - 1320)
    m = mask(520, 1100, lambda d, s: d.polygon([(90 * s, 0), (430 * s, 0), (520 * s, 1100 * s), (0, 1100 * s)], fill=255))
    paste(c, shade(m, JACKET, bevel=80, spec=0.7, shin=30), cx, by - 950)
    # white stripes and a yellow lightning bolt
    for sd in (-1, 1):
        paste(c, rrect(30, 1080, 14, (255, 255, 255), angle=-sd * 2.5, bevel=10), cx + sd * 220, by - 950)
    paste(c, poly([(60, 0), (0, 160), (50, 160), (10, 320), (120, 120), (70, 120), (110, 0)], GOLD, bevel=18, spec=0.8)[0], cx + 110, by - 1100)
    hy = by - 1780
    paste(c, rrect(150, 140, 50, R_SKIN, bevel=30), cx, hy + 200)
    paste(c, rrect(240, 70, 30, (255, 255, 255), bevel=20), cx, hy + 280)
    paste(c, rrect(330, 430, 150, R_SKIN, bevel=64, spec=0.4), cx, hy)
    for sd in (-1, 1):
        paste(c, ellipse(60, 90, R_SKIN, bevel=16), cx + sd * 170, hy + 10)
    # slick silver swoop
    paste(c, ellipse(350, 150, R_HAIR, bevel=40, spec=0.9), cx, hy - 175)
    paste(c, ellipse(300, 110, R_HAIR, angle=-14, bevel=34, spec=0.9), cx + 90, hy - 230)
    paste(c, ellipse(150, 40, R_HAIR_L, angle=-14, bevel=12, spec=1.0), cx + 110, hy - 250)
    ey = hy - 20
    e = {'frown': 'stern', 'shout': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad',
         'shock': 'shock', 'sleepy': 'sad'}.get(face, face)
    if face == 'sleepy':
        closed_eyes(c, cx, ey, 76)
    else:
        eyes(c, cx, ey, 76, 70, e)
    if face in ('frown', 'shout', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(120, 34, 16, (150, 156, 170), angle=sd * 18, bevel=10, spec=0.5), cx + sd * 74, ey - 74)
    # pointy nose
    paste(c, poly([(0, 0), (80, 100), (0, 110)], mixc(R_SKIN, (220, 150, 120), 0.4), bevel=16, spec=0.5)[0], cx + 20, hy + 50)
    my = hy + 150
    if face == 'frown':
        mouth(c, cx, my + 20, 90, 'sad')
    elif face in ('shout', 'shock'):
        paste(c, ellipse(110, 100, MOUTH, bevel=10), cx, my + 30)
    elif face == 'talk':
        paste(c, ellipse(70, 60, MOUTH, bevel=8), cx, my + 20)
    elif face == 'laugh':
        mouth(c, cx, my + 10, 130, 'cheer')
    elif face in ('cry', 'soft', 'sleepy'):
        mouth(c, cx, my + 20, 90, 'sad' if face != 'sleepy' else 'happy')
    else:
        mouth(c, cx, my + 10, 100, 'happy')
    # thin mustache
    for sd in (-1, 1):
        paste(c, rrect(110, 22, 10, (150, 156, 170), angle=-sd * 12, bevel=8, spec=0.6), cx + sd * 60, my - 30)
    if face == 'cry':
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 96, ey + 70)
    if face in ('laugh', 'smile', 'soft'):
        for sd in (-1, 1):
            paste(c, custom(80, 40, lambda d, s: d.ellipse([0, 0, 80 * s, 40 * s], fill=150), (255, 120, 130), flat_=True), cx + sd * 120, hy + 70)
    return c


RUSH_HEAD = 1780


@lru_cache(maxsize=8)
def stopwatch(hand=0):
    """Giant stopwatch, centre = centre. hand in steps of 30 degrees."""
    c = Image.new('RGBA', (760, 860), (0, 0, 0, 0))
    cx, cy = 380, 480
    paste(c, rrect(110, 90, 30, SILVER, bevel=20, spec=1.0), cx, 80)
    paste(c, rrect(70, 60, 20, (230, 60, 60), bevel=16, spec=1.0), cx, 30)
    paste(c, rrect(80, 50, 20, SILVER, angle=40, bevel=16, spec=1.0), cx + 250, 190)
    paste(c, ellipse(700, 700, SILVER, bevel=80, spec=1.0, shin=50), cx, cy)
    paste(c, ellipse(580, 580, (255, 252, 244), bevel=30, spec=0.5), cx, cy)
    d = ImageDraw.Draw(c)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(cx + 230 * math.sin(a), cy - 230 * math.cos(a)), (cx + 270 * math.sin(a), cy - 270 * math.cos(a))], fill=(60, 60, 70, 255), width=14)
    a = math.radians(hand * 30)
    d.line([(cx, cy), (cx + 220 * math.sin(a), cy - 220 * math.cos(a))], fill=(230, 50, 60, 255), width=22)
    paste(c, ellipse(60, 60, (230, 50, 60), bevel=12, spec=1.0), cx, cy)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=8)
def town_clock(mins=59, lit=False):
    """Clock tower; hands show 11:<mins> (59 = one minute before midnight, 60 = midnight)."""
    c = Image.new('RGBA', (760, 2400), (0, 0, 0, 0))
    paste(c, rrect(560, 2000, 30, (220, 200, 180), bevel=40, spec=0.4), 380, 1400)
    for k in range(8):
        paste(c, rrect(560, 20, 6, (190, 170, 150)), 380, 500 + k * 240)
    paste(c, poly([(0, 300), (330, 0), (660, 300)], (70, 90, 170), bevel=40, spec=0.6)[0], 380, 300)
    paste(c, ellipse(460, 460, (255, 250, 236) if not lit else (255, 250, 190), bevel=30, spec=0.6), 380, 720)
    d = ImageDraw.Draw(c)
    cx, cy = 380, 720
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(cx + 170 * math.sin(a), cy - 170 * math.cos(a)), (cx + 205 * math.sin(a), cy - 205 * math.cos(a))], fill=(60, 60, 70, 255), width=12)
    am = math.radians(mins * 6)
    ah = math.radians(330 + mins * 0.5)
    d.line([(cx, cy), (cx + 120 * math.sin(ah), cy - 120 * math.cos(ah))], fill=(40, 40, 50, 255), width=24)
    d.line([(cx, cy), (cx + 180 * math.sin(am), cy - 180 * math.cos(am))], fill=(40, 40, 50, 255), width=14)
    paste(c, ellipse(40, 40, (40, 40, 50), bevel=8, spec=1.0), cx, cy)
    paste(c, rrect(220, 300, 100, (110, 70, 50), bevel=30), 380, 2250)
    return c


@lru_cache(maxsize=2)
def bowl():
    c = Image.new('RGBA', (460, 260), (0, 0, 0, 0))
    paste(c, custom(440, 220, lambda d, s: d.chord([0, -220 * s, 440 * s, 220 * s], 0, 180, fill=255), (80, 150, 240)), 230, 140)
    paste(c, rrect(440, 40, 20, (110, 180, 255), bevel=14, spec=0.8), 230, 30)
    return c


@lru_cache(maxsize=2)
def pizza_clock():
    return alarm(0, (250, 170, 60))


@lru_cache(maxsize=2)
def glasses():
    c = Image.new('RGBA', (300, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    for sd in (-1, 1):
        d.ellipse([150 + sd * 75 - 55, 10, 150 + sd * 75 + 55, 110], outline=(60, 50, 60, 255), width=12)
    d.line([(130, 50), (170, 50)], fill=(60, 50, 60, 255), width=10)
    return c


@lru_cache(maxsize=2)
def cookie_tray():
    c = Image.new('RGBA', (520, 200), (0, 0, 0, 0))
    paste(c, rrect(500, 60, 20, (170, 176, 190), bevel=16, spec=1.0), 260, 160)
    for k in range(4):
        paste(c, ellipse(110, 90, (210, 150, 80), bevel=24, spec=0.5), 80 + k * 120, 110)
        for j in range(3):
            paste(c, ellipse(18, 18, (90, 50, 30), bevel=4), 60 + k * 120 + j * 20, 100 + (j % 2) * 16)
    return c


@lru_cache(maxsize=2)
def cloud_spr():
    c = Image.new('RGBA', (620, 360), (0, 0, 0, 0))
    for dx, dy, r in ((-160, 60, 220), (0, 0, 300), (170, 50, 240), (60, 90, 260)):
        paste(c, ellipse(r, int(r * 0.85), (255, 255, 255), bevel=40, spec=0.4), 310 + dx, 190 + dy)
    return c


@lru_cache(maxsize=2)
def rooster():
    c = Image.new('RGBA', (520, 620), (0, 0, 0, 0))
    paste(c, ellipse(300, 260, (250, 250, 245), bevel=50, spec=0.6), 260, 400)
    for k in range(3):
        paste(c, ellipse(90, 200, ((220, 80, 40), (40, 140, 90), (240, 180, 40))[k], angle=-30 + k * 25, bevel=24, spec=0.7), 120 + k * 30, 300)
    paste(c, ellipse(170, 170, (250, 250, 245), bevel=40, spec=0.6), 330, 220)
    for k in range(3):
        paste(c, ellipse(50, 70, (230, 40, 50), bevel=14, spec=0.8), 300 + k * 32, 130)
    paste(c, poly([(0, 0), (70, 25), (0, 50)], (250, 190, 40), bevel=10, spec=0.8)[0], 430, 230)
    paste(c, ellipse(40, 60, (230, 40, 50), bevel=10), 400, 290)
    paste(c, ellipse(32, 32, INK, bevel=6, spec=1.0), 360, 205)
    for sd in (-1, 1):
        paste(c, rrect(16, 100, 8, (250, 190, 40), bevel=6), 260 + sd * 40, 560)
    return c


@lru_cache(maxsize=2)
def blanket(col=(120, 180, 240)):
    c = Image.new('RGBA', (700, 300), (0, 0, 0, 0))
    paste(c, rrect(680, 260, 80, col, bevel=40, spec=0.4), 350, 150)
    for k in range(4):
        paste(c, rrect(30, 240, 12, mixc(col, (255, 255, 255), 0.5), bevel=8), 120 + k * 150, 150)
    return c


@lru_cache(maxsize=2)
def party_photo():
    c = Image.new('RGBA', (560, 640), (0, 0, 0, 0))
    paste(c, rrect(560, 640, 30, (150, 150, 160), bevel=30, spec=0.8), 280, 320)
    paste(c, rrect(470, 550, 16, (40, 50, 110), bevel=10), 280, 320)
    for k, col in enumerate(((255, 200, 60), (255, 110, 160), (120, 220, 255))):
        for j in range(6):
            a = math.radians(j * 60)
            paste(c, ellipse(20, 20, col, bevel=4), 150 + k * 130 + 60 * math.cos(a), 180 + 60 * math.sin(a))
    paste(c, ellipse(110, 110, (246, 206, 176), bevel=20), 280, 430)
    paste(c, ellipse(120, 60, (200, 205, 215), bevel=14), 280, 380)
    paste(c, rrect(160, 110, 30, (226, 40, 50), bevel=16), 280, 540)
    d = ImageDraw.Draw(c)
    for sd in (-1, 1):
        d.arc([280 + sd * 25 - 16, 420, 280 + sd * 25 + 16, 440], 200, 340, fill=(40, 30, 30, 255), width=6)
    return c
