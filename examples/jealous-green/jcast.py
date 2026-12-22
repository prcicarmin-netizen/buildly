"""Jealous-green story cast: Sam (red bobble beanie, teal puffer jacket), Pebble the tiny penguin with a red scarf,
Mister Gloat (tall, golden coat covered in medals, slick black hair, curly mustache), props."""
from ptlib import *
from fl_cast import eyes, mouth, nico_face

S_SKIN = (232, 180, 140)
S_HAIR = (70, 44, 34)
BEANIE = (226, 52, 62)
BEANIE_D = (186, 34, 48)
PUFF_C = (40, 186, 176)
PUFF_CD = (26, 146, 140)
S_PANTS = (60, 70, 120)
S_BOOT = (120, 70, 40)
GREENC = (90, 210, 80)
GOLD = (255, 196, 40)
GOLD_D = (214, 150, 20)
GOLD_L = (255, 230, 120)
G_SKIN = (240, 196, 160)
G_HAIRC = (30, 28, 40)
PEN_B = (40, 46, 70)
PEN_W = (250, 250, 252)
BEAK = (255, 170, 40)
SCARF = (230, 50, 60)

_TC = {}


def greenify(spr, g):
    """Turn a sprite green (g 0..1), keeping its shading."""
    g = round(clamp01(g) * 8) / 8
    if g <= 0:
        return spr
    key = (id(spr), g)
    if key in _TC:
        return _TC[key][1]
    a = np.asarray(spr).astype(np.float32).copy()
    lum = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11) / 255.0
    tgt = np.stack([lum * 120 + 20, lum * 130 + 115, lum * 90 + 20], -1)
    tgt = np.clip(tgt, 0, 255)
    a[..., :3] = a[..., :3] * (1 - g) + tgt * g
    out = Image.fromarray(a.astype(np.uint8), 'RGBA')
    if len(_TC) > 400:
        _TC.clear()
    _TC[key] = (spr, out)
    return out


@lru_cache(maxsize=64)
def sam_head(face='happy'):
    W_, H_ = 900, 860
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 520
    for sd in (-1, 1):
        paste(c, ellipse(76, 92, S_SKIN), cx + sd * 200, cy + 24)
    paste(c, rrect(396, 356, 140, S_SKIN, bevel=60), cx, cy)
    # curly fringe peeking out
    for k in range(6):
        paste(c, ellipse(96, 84, S_HAIR, bevel=26, spec=0.5), cx - 180 + k * 72, cy - 150 + (k % 2) * 18)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(50, 38, mixc(S_SKIN, (230, 120, 100), 0.5), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=120), (255, 110, 120), flat_=True), cx + sd * 140, cy + 74)
    # bobble beanie
    paste(c, custom(440, 230, lambda d, s: d.pieslice([0, 0, 440 * s, 460 * s], 180, 360, fill=255), BEANIE, bevel=60, spec=0.4), cx, cy - 250)
    paste(c, rrect(470, 96, 44, BEANIE_D, bevel=30, spec=0.4), cx, cy - 160)
    for k in range(7):
        paste(c, rrect(16, 80, 8, mixc(BEANIE_D, (0, 0, 0), 0.15), bevel=5), cx - 192 + k * 64, cy - 160)
    paste(c, ellipse(150, 150, (255, 255, 255), bevel=50, spec=0.3), cx, cy - 390)
    return c


@lru_cache(maxsize=64)
def sam_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(120, 220, 44, S_PANTS, bevel=30), cx + sd * 66, 610)
        paste(c, rrect(160, 100, 40, S_BOOT, bevel=24, spec=0.8), cx + sd * 74, 724)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, PUFF_CD, sd * a, (250, 220, 60), 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(350, 340, 120, PUFF_C, bevel=70, spec=0.55), cx, 410)
    for y in (330, 430, 520):
        paste(c, rrect(330, 14, 7, PUFF_CD, bevel=4), cx, y)
    paste(c, rrect(14, 300, 7, (230, 230, 240), bevel=4, spec=0.9), cx, 420)
    paste(c, rrect(280, 70, 34, BEANIE, bevel=20), cx, 266)   # scarf
    return c


@lru_cache(maxsize=96)
def sam(face='happy', arms=(8, 8), tilt=0.0):
    body = sam_body(tuple(int(a) for a in arms))
    head = sam_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1560
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 830)
    return c


SAM_FACE = 830


# ------------------------------------------------------------------ penguins
@lru_cache(maxsize=96)
def penguin(mood='happy', crown=0, flap=0, scarf=True):
    """Bottom centre = feet. crown 0 none, 1 gold crown, 2 sock crown."""
    W_, H_ = 640, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, ellipse(150, 70, BEAK, bevel=20, spec=0.6), cx + sd * 80, H_ - 40)
        a = sd * (25 + flap)
        paste(c, ellipse(90, 260, PEN_B, angle=-a, bevel=30, spec=0.6), cx + sd * 215, 470)
    paste(c, ellipse(420, 560, PEN_B, bevel=110, spec=0.7, shin=40), cx, 480)
    paste(c, ellipse(300, 400, PEN_W, bevel=80, spec=0.4), cx, 540)
    paste(c, ellipse(320, 200, PEN_W, bevel=40, spec=0.3), cx, 330)
    ey = 310
    eyes(c, cx, ey, 92, 96, {'cheer': 'happy', 'jealous': 'stern', 'pout': 'sad'}.get(mood, mood))
    paste(c, poly([(0, 0), (110, 0), (55, 70)], BEAK, bevel=14, spec=0.7)[0], cx, ey + 92)
    if mood in ('cheer', 'laugh'):
        paste(c, ellipse(70, 40, MOUTH, bevel=8), cx, ey + 148)
    elif mood in ('sad', 'pout', 'jealous'):
        paste(c, custom(90, 40, lambda d, s: d.arc([0, 0, 90 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), INK, flat_=True), cx, ey + 158)
    for sd in (-1, 1):
        paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=150), (255, 120, 140), flat_=True), cx + sd * 120, ey + 80)
    if scarf:
        paste(c, rrect(360, 70, 34, SCARF, bevel=22, spec=0.5), cx, 460)
        paste(c, rrect(70, 170, 30, SCARF, angle=-10, bevel=20, spec=0.5), cx + 110, 540)
    if crown == 1:
        cr = crown_spr()
        paste(c, cr, cx, 140)
    elif crown == 2:
        paste(c, sock_crown(), cx, 200)
    return c


@lru_cache(maxsize=2)
def crown_spr():
    pts = [(0, 200), (0, 40), (70, 120), (130, 0), (190, 120), (260, 40), (260, 200)]
    c = poly(pts, GOLD, bevel=30, spec=1.0)[0]
    c = c.copy()
    for x, col in ((50, (230, 50, 80)), (130, (60, 140, 255)), (210, (230, 50, 80))):
        paste(c, ellipse(40, 40, col, bevel=10, spec=1.0), x, 160)
    return c


@lru_cache(maxsize=1)
def sock_crown():
    c = Image.new('RGBA', (420, 330), (0, 0, 0, 0))
    for k, (x, col) in enumerate(((90, (255, 120, 160)), (210, (120, 200, 255)), (330, (255, 210, 80)))):
        paste(c, rrect(100, 240, 46, col, angle=(k - 1) * 18, bevel=26, spec=0.4), x, 150)
        for y in (80, 140):
            paste(c, rrect(100, 18, 8, (255, 255, 255), angle=(k - 1) * 18, bevel=5), x + (k - 1) * 12, y + 40)
    return c


# ------------------------------------------------------------------ Mister Gloat
GW_, GH_ = 900, 2000


@lru_cache(maxsize=48)
def gloat(face='smug', arms=(12, 12), sparkle=False, hold=False):
    c = Image.new('RGBA', (GW_, GH_), (0, 0, 0, 0))
    cx, by = GW_ // 2, GH_
    for sd in (-1, 1):
        paste(c, rrect(70, 300, 30, (60, 50, 70), bevel=18), cx + sd * 74, by - 180)
        paste(c, rrect(190, 76, 34, (30, 26, 34), bevel=20, spec=0.9), cx + sd * 96, by - 38)
    coat = GOLD_L if sparkle else GOLD
    if not hold:
        for sd, a in ((-1, arms[0]), (1, arms[1])):
            sp, _ = arm_sprite(340, 110, GOLD_D, sd * a, (255, 255, 255), 56)
            paste(c, sp, cx + sd * 200, by - 1080)
    m = mask(660, 880, lambda d, s: d.polygon([(180 * s, 0), (480 * s, 0), (660 * s, 880 * s), (0, 880 * s)], fill=255))
    paste(c, shade(m, coat, bevel=80, spec=0.8, shin=40), cx, by - 720)
    paste(c, rrect(14, 800, 7, GOLD_D, bevel=5), cx, by - 710)
    # medals all over the coat
    rnd = random.Random(7)
    cols = ((230, 60, 70), (60, 120, 230), (255, 255, 255), (80, 190, 110))
    for k in range(13):
        yy = by - 1080 + (k // 3) * 170 + rnd.uniform(-20, 20)
        xx = cx + ((k % 3) - 1) * (130 + (k // 3) * 40) + rnd.uniform(-20, 20)
        paste(c, rrect(44, 70, 10, cols[k % 4], bevel=8), xx, yy - 50)
        paste(c, ellipse(100, 100, (255, 214, 60) if k % 2 else (230, 234, 245), bevel=20, spec=1.0), xx, yy + 10)
    paste(c, rrect(620, 44, 20, GOLD_D, bevel=12), cx, by - 300)
    if hold:
        for sd in (-1, 1):
            sp, _ = arm_sprite(210, 110, GOLD_D, -sd * 48, (255, 255, 255), 56)
            paste(c, sp, cx + sd * 220, by - 1020)
    paste(c, rrect(320, 110, 50, GOLD_D, bevel=30, spec=0.7), cx, by - 1150)   # collar
    hy = by - 1410
    for sd in (-1, 1):
        paste(c, ellipse(64, 86, G_SKIN), cx + sd * 206, hy + 20)
    paste(c, rrect(400, 420, 150, G_SKIN, bevel=64, spec=0.4), cx, hy)
    # slick hair with a big swoop
    paste(c, custom(430, 200, lambda d, s: d.pieslice([0, 0, 430 * s, 400 * s], 180, 360, fill=255), G_HAIRC, bevel=40, spec=0.9), cx, hy - 150)
    paste(c, ellipse(300, 150, G_HAIRC, angle=-15, bevel=40, spec=1.0), cx - 50, hy - 250)
    ey = hy - 20
    e = {'smug': 'stern', 'soft': 'happy', 'cry': 'sad', 'talk': 'worried', 'frown': 'stern'}.get(face, face)
    eyes(c, cx, ey, 84, 84, e)
    if face in ('smug', 'frown'):
        for sd in (-1, 1):
            paste(c, rrect(110, 24, 12, G_HAIRC, angle=sd * (14 if face == 'frown' else -6), bevel=6), cx + sd * 84, ey - 80)
    paste(c, ellipse(56, 74, mixc(G_SKIN, (220, 140, 120), 0.4), bevel=16, spec=0.5), cx, hy + 50)
    # curly mustache
    for sd in (-1, 1):
        paste(c, custom(150, 70, lambda d, s: d.arc([0, -60 * s, 150 * s, 60 * s], 0, 180, fill=255, width=int(26 * s)), G_HAIRC, bevel=10, spec=0.7), cx + sd * 66, hy + 104)
    my = hy + 150
    if face == 'smug':
        paste(c, custom(130, 56, lambda d, s: d.arc([0, -50 * s, 130 * s, 48 * s], 20, 160, fill=255, width=int(12 * s)), (170, 70, 70), flat_=True), cx, my)
    elif face in ('talk', 'shock'):
        paste(c, ellipse(66, 66, MOUTH, bevel=8), cx, my + 6)
    elif face == 'frown':
        paste(c, custom(120, 50, lambda d, s: d.arc([0, 0, 120 * s, 90 * s], 200, 340, fill=255, width=int(12 * s)), (170, 70, 70), flat_=True), cx, my + 16)
    else:
        mouth(c, cx, my, 120, {'cry': 'sad', 'sad': 'sad', 'soft': 'soft', 'worried': 'sad'}.get(face, face))
    if face in ('cry', 'soft', 'sad'):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 100, ey + 70)
    return c


GLOAT_HEAD = 1410


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def sneakers(lit=True):
    c = Image.new('RGBA', (520, 200), (0, 0, 0, 0))
    for x in (130, 390):
        paste(c, rrect(220, 120, 50, (255, 255, 255), bevel=30, spec=0.8), x, 80)
        paste(c, rrect(240, 40, 18, (255, 80, 160) if lit else (200, 200, 200), bevel=10, spec=1.0), x, 150)
        if lit:
            for k in range(4):
                paste(c, ellipse(26, 26, ((80, 230, 255), (255, 240, 80), (120, 255, 120), (255, 120, 200))[k], bevel=6, spec=1.0), x - 75 + k * 50, 150)
    return c


@lru_cache(maxsize=2)
def top_hat2():
    c = Image.new('RGBA', (300, 260), (0, 0, 0, 0))
    paste(c, rrect(170, 170, 20, (40, 35, 50), bevel=24, spec=0.6), 150, 100)
    paste(c, rrect(170, 30, 8, (230, 60, 60), bevel=6), 150, 165)
    paste(c, rrect(280, 36, 18, (40, 35, 50), bevel=14, spec=0.6), 150, 196)
    return c


@lru_cache(maxsize=1)
def golden_sled():
    c = Image.new('RGBA', (900, 420), (0, 0, 0, 0))
    paste(c, rrect(760, 140, 60, GOLD, bevel=40, spec=1.0, shin=40), 430, 170)
    paste(c, rrect(160, 220, 60, GOLD, angle=-20, bevel=40, spec=1.0), 800, 130)
    for x in (230, 630):
        paste(c, rrect(30, 140, 12, GOLD_D, bevel=8), x, 280)
    paste(c, rrect(840, 34, 17, GOLD_D, bevel=12, spec=1.0), 440, 350)
    paste(c, custom(120, 120, lambda d, s: d.arc([0, 0, 120 * s, 120 * s], 270, 90, fill=255, width=int(30 * s)), GOLD_D, bevel=10), 850, 300)
    return c


@lru_cache(maxsize=2)
def snow_globe():
    c = Image.new('RGBA', (900, 1000), (0, 0, 0, 0))
    paste(c, rrect(620, 200, 50, GOLD, bevel=40, spec=1.0), 450, 900)
    paste(c, ellipse(820, 820, (200, 230, 255), bevel=120, spec=1.0, shin=60), 450, 440)
    g = gloat('smug').crop((GW_ // 2 - 260, GH_ - GLOAT_HEAD - 300, GW_ // 2 + 260, GH_ - GLOAT_HEAD + 300))
    g = g.resize((390, 450), Image.LANCZOS)
    paste(c, g, 450, 470)
    rnd = random.Random(3)
    for _ in range(30):
        paste(c, ellipse(18, 18, (255, 255, 255), bevel=4), rnd.uniform(160, 740), rnd.uniform(160, 760))
    paste(c, ellipse(160, 90, (255, 255, 255), angle=-30, bevel=20), 250, 220)
    return c


@lru_cache(maxsize=2)
def gold_box(open_=False):
    c = Image.new('RGBA', (700, 700), (0, 0, 0, 0))
    paste(c, rrect(560, 420, 40, GOLD, bevel=50, spec=1.0), 350, 480)
    paste(c, rrect(70, 420, 20, (230, 50, 70), bevel=14), 350, 480)
    if open_:
        paste(c, rrect(600, 90, 30, GOLD_D, angle=-35, bevel=30, spec=1.0), 140, 170)
    else:
        paste(c, rrect(600, 110, 30, GOLD_D, bevel=30, spec=1.0), 350, 260)
        paste(c, ellipse(180, 110, (230, 50, 70), bevel=24), 350, 200)
    return c


@lru_cache(maxsize=1)
def gold_piano():
    c = Image.new('RGBA', (800, 700), (0, 0, 0, 0))
    paste(c, rrect(700, 440, 50, GOLD, bevel=50, spec=1.0), 400, 300)
    paste(c, rrect(640, 80, 10, (255, 255, 255), bevel=8), 400, 470)
    for k in range(9):
        paste(c, rrect(36, 50, 6, (30, 30, 40), bevel=4), 120 + k * 70, 450)
    for x in (110, 690):
        paste(c, rrect(50, 200, 16, GOLD_D, bevel=12), x, 590)
    return c


@lru_cache(maxsize=1)
def gold_tub():
    c = Image.new('RGBA', (900, 600), (0, 0, 0, 0))
    paste(c, custom(800, 340, lambda d, s: d.rounded_rectangle([0, -200 * s, 800 * s, 340 * s], 170 * s, fill=255), GOLD, bevel=60, spec=1.0), 450, 330)
    for x in (180, 720):
        paste(c, ellipse(90, 120, GOLD_D, bevel=24, spec=1.0), x, 520)
    for k in range(7):
        paste(c, ellipse(120, 100, (255, 255, 255), bevel=30), 180 + k * 90, 170 - (k % 2) * 40)
    return c


@lru_cache(maxsize=2)
def medal_spr(dented=False):
    c = Image.new('RGBA', (240, 360), (0, 0, 0, 0))
    paste(c, poly([(0, 0), (60, 0), (110, 160), (50, 160)], (60, 120, 230), bevel=10)[0], 90, 90)
    paste(c, poly([(60, 0), (120, 0), (70, 160), (10, 160)], (230, 60, 70), bevel=10)[0], 150, 90)
    paste(c, ellipse(170, 170, (205, 150, 90) if dented else GOLD, bevel=40, spec=1.0), 120, 260)
    if dented:
        paste(c, ellipse(40, 26, (160, 110, 60), bevel=8), 150, 230)
        f = ImageFont.truetype(FONT, 34)
        m = Image.new('L', (110, 60), 0)
        ImageDraw.Draw(m).text((10, 5), '6', font=f, fill=255)
    else:
        paste(c, poly([(40, 0), (52, 30), (84, 32), (58, 50), (68, 82), (40, 62), (12, 82), (22, 50), (-4, 32), (28, 30)], GOLD_L, bevel=8)[0], 120, 262)
    return c


@lru_cache(maxsize=1)
def photo_spr():
    c = Image.new('RGBA', (560, 460), (0, 0, 0, 0))
    paste(c, rrect(560, 460, 20, (250, 246, 236), bevel=12, spec=0.2), 280, 230)
    paste(c, rrect(500, 360, 8, (180, 214, 240), bevel=6, spec=0.1), 280, 210)
    # little green boy
    b = greenify(skid(2), 1.0)
    b = b.resize((int(b.size[0] * 170 / b.size[1]), 170), Image.LANCZOS)
    paste(c, b, 190, 300)
    # big brother with a trophy
    bb = skid(3)
    bb = bb.resize((int(bb.size[0] * 290 / bb.size[1]), 290), Image.LANCZOS)
    paste(c, bb, 350, 240)
    tr = trophy()
    tr = tr.resize((90, 110), Image.LANCZOS)
    paste(c, tr, 440, 140)
    return c


@lru_cache(maxsize=1)
def trophy():
    c = Image.new('RGBA', (300, 380), (0, 0, 0, 0))
    paste(c, custom(240, 200, lambda d, s: d.chord([0, -200 * s, 240 * s, 200 * s], 0, 180, fill=255), GOLD, bevel=40, spec=1.0), 150, 120)
    paste(c, rrect(50, 110, 16, GOLD_D, bevel=10), 150, 260)
    paste(c, rrect(170, 60, 16, GOLD_D, bevel=14, spec=0.9), 150, 330)
    for sd in (-1, 1):
        paste(c, custom(90, 110, lambda d, s: d.arc([0, 0, 90 * s, 110 * s], 270 if sd > 0 else 90, 90 if sd > 0 else 270, fill=255, width=int(20 * s)), GOLD_D, bevel=6), 150 + sd * 130, 90)
    return c
