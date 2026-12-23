"""Grumpy-freeze story cast: Max (big round curly hair, sunny yellow coat, purple scarf), Cocoa the tiny mug of hot cocoa
with marshmallows, Madame Shiver (tall, icy-blue gown, white fur collar, giant snowflake hat, icicle cane), props."""
from jcast import *

M_SKIN = (150, 98, 66)
M_HAIR = (36, 26, 24)
COAT = (255, 196, 40)
COAT_D = (226, 150, 20)
SCARF_P = (150, 80, 210)
SCARF_PD = (116, 56, 176)
M_PANTS = (50, 80, 150)
M_BOOT = (230, 70, 60)
MUG = (230, 70, 80)
MUG_D = (190, 44, 60)
CHOC = (120, 66, 40)
ICE = (190, 232, 255)
ICE_D = (120, 190, 240)
SH_SKIN = (238, 228, 246)
SH_GOWN = (120, 180, 240)
SH_GOWN_D = (80, 140, 210)
SH_FUR = (250, 252, 255)
SH_HAIR = (200, 210, 236)

_IC = {}


def icify(spr, g):
    """Turn a sprite icy blue (g 0..1), keeping its shading."""
    g = round(clamp01(g) * 8) / 8
    if g <= 0:
        return spr
    key = (id(spr), g)
    if key in _IC:
        return _IC[key][1]
    a = np.asarray(spr).astype(np.float32).copy()
    lum = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11) / 255.0
    tgt = np.stack([lum * 120 + 110, lum * 80 + 170, lum * 30 + 225], -1)
    a[..., :3] = a[..., :3] * (1 - g * 0.85) + np.clip(tgt, 0, 255) * g * 0.85
    out = Image.fromarray(a.astype(np.uint8), 'RGBA')
    if len(_IC) > 400:
        _IC.clear()
    _IC[key] = (spr, out)
    return out


@lru_cache(maxsize=16)
def ice_cube(wd, ht):
    """A see-through ice block, bottom centre = floor."""
    wd, ht = int(wd), int(ht)
    c = Image.new('RGBA', (wd + 40, ht + 40), (0, 0, 0, 0))
    blk = rrect(wd, ht, min(wd, ht) * 0.14, ICE, bevel=min(wd, ht) * 0.18, spec=1.0, shin=60)
    a = np.asarray(blk).astype(np.float32).copy()
    a[..., 3] *= 0.50
    blk = Image.fromarray(a.astype(np.uint8), 'RGBA')
    paste(c, blk, (wd + 40) // 2, (ht + 40) // 2)
    # glints and cracks
    paste(c, rrect(wd * 0.09, ht * 0.5, wd * 0.04, (255, 255, 255), angle=-8, bevel=6), wd * 0.2 + 20, ht * 0.38 + 20)
    paste(c, rrect(wd * 0.05, ht * 0.22, wd * 0.025, (255, 255, 255), angle=-8, bevel=4), wd * 0.32 + 20, ht * 0.25 + 20)
    paste(c, rrect(wd * 0.7, ht * 0.05, wd * 0.025, (240, 250, 255), bevel=4), (wd + 40) // 2, ht * 0.06 + 20)
    return c


@lru_cache(maxsize=4)
def icicle_spr(ln=200, wd=60):
    return poly([(0, 0), (wd, 0), (wd * 0.5, ln)], (215, 240, 255), bevel=wd * 0.3, spec=1.0)[0]


@lru_cache(maxsize=2)
def icicle_mustache():
    c = Image.new('RGBA', (360, 220), (0, 0, 0, 0))
    for k, (dx, ln) in enumerate(((-130, 150), (-80, 200), (-30, 170), (30, 170), (80, 200), (130, 150))):
        paste(c, icicle_spr(ln, 56), 180 + dx, ln / 2 + 10)
    paste(c, rrect(330, 46, 22, (215, 240, 255), bevel=16, spec=1.0), 180, 26)
    return c


def puddle_spr(wd=500):
    return ellipse(int(wd), int(wd * 0.22), (150, 205, 250), bevel=wd * 0.06, spec=1.0, shin=60)


# ------------------------------------------------------------------ Max
@lru_cache(maxsize=64)
def max_head(face='happy', nose=False):
    W_, H_ = 940, 900
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 560
    # big round curly hair behind
    for dx, dy, r in ((-230, -40, 200), (230, -40, 200), (-170, -200, 230), (0, -260, 250), (170, -200, 230), (-260, 100, 150), (260, 100, 150)):
        paste(c, ellipse(r, r, M_HAIR, bevel=50, spec=0.4), cx + dx, cy + dy)
    for sd in (-1, 1):
        paste(c, ellipse(76, 92, M_SKIN), cx + sd * 200, cy + 24)
    paste(c, rrect(396, 356, 140, M_SKIN, bevel=60), cx, cy)
    for dx, dy in ((-150, -150), (-60, -175), (40, -178), (135, -155)):
        paste(c, ellipse(110, 100, M_HAIR, bevel=28, spec=0.5), cx + dx, cy + dy)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(54, 40, mixc(M_SKIN, (90, 50, 40), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    for sd in (-1, 1):
        paste(c, custom(80, 42, lambda d, s: d.ellipse([0, 0, 80 * s, 42 * s], fill=110), (240, 100, 110), flat_=True), cx + sd * 140, cy + 74)
    if nose:
        paste(c, poly([(0, 0), (70, 0), (35, 210)], (215, 240, 255), bevel=20, spec=1.0)[0], cx, cy + 160)
    return c


@lru_cache(maxsize=64)
def max_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(120, 220, 44, M_PANTS, bevel=30), cx + sd * 66, 610)
        paste(c, rrect(160, 100, 40, M_BOOT, bevel=24, spec=0.8), cx + sd * 74, 724)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, COAT_D, sd * a, (90, 200, 120), 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(350, 360, 120, COAT, bevel=70, spec=0.55), cx, 420)
    for y in (360, 450, 540):
        paste(c, ellipse(44, 44, (240, 110, 40), bevel=12, spec=1.0), cx, y)
    paste(c, rrect(300, 76, 36, SCARF_P, bevel=22, spec=0.5), cx, 266)
    paste(c, rrect(70, 190, 30, SCARF_P, angle=8, bevel=20, spec=0.5), cx - 90, 360)
    for y in (330, 390):
        paste(c, rrect(70, 14, 6, SCARF_PD, angle=8, bevel=4), cx - 92, y)
    return c


@lru_cache(maxsize=96)
def maxk(face='happy', arms=(8, 8), tilt=0.0, nose=False):
    body = max_body(tuple(int(a) for a in arms))
    head = max_head(face, nose)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1620
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 860)
    return c


MAX_FACE = 850


# ------------------------------------------------------------------ Cocoa the mug
@lru_cache(maxsize=48)
def cocoa(mood='happy', steam=True, flap=0):
    """Bottom centre = mug bottom."""
    W_, H_ = 640, 760
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2 - 30, H_ - 10
    # little feet
    for sd in (-1, 1):
        paste(c, ellipse(110, 56, MUG_D, bevel=16, spec=0.7), cx + sd * 90, by - 26)
    # handle
    paste(c, custom(200, 240, lambda d, s: d.ellipse([0, 0, 200 * s, 240 * s], outline=255, width=int(46 * s)), MUG_D, bevel=16, spec=0.8), cx + 200, by - 250)
    # tiny arm on the other side
    paste(c, ellipse(70, 150, MUG_D, angle=-(30 + flap), bevel=20, spec=0.6), cx - 205, by - 230 - flap)
    paste(c, rrect(380, 400, 70, MUG, bevel=80, spec=0.9, shin=50), cx, by - 240)
    paste(c, ellipse(370, 90, mixc(MUG, (255, 255, 255), 0.25), bevel=20, spec=0.6), cx, by - 440)
    paste(c, ellipse(330, 70, CHOC, bevel=20, spec=1.0), cx, by - 444)
    for dx, dy, r in ((-80, -470, 90), (40, -490, 100), (110, -460, 80), (-10, -455, 70)):
        paste(c, rrect(r, r * 0.9, r * 0.3, (255, 250, 246), bevel=r * 0.25, spec=0.4), cx + dx, by + dy)
    paste(c, ellipse(46, 46, (255, 120, 170), bevel=10, spec=1.0), cx + 40, by - 545)
    e = {'cheer': 'cheer', 'laugh': 'cheer', 'grumpy': 'stern', 'cold': 'sad'}.get(mood, mood)
    ey = by - 290
    eyes(c, cx, ey, 80, 92, e)
    m = {'cheer': 'cheer', 'laugh': 'cheer', 'grumpy': 'sad', 'cold': 'sad', 'talk': 'shock'}.get(mood, mood)
    mouth(c, cx, ey + 110, 100, m)
    for sd in (-1, 1):
        paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=150), (255, 150, 160), flat_=True), cx + sd * 120, ey + 70)
    return c


def steam_curls(w, t, x, y, s, n=3, amt=1.0):
    for k in range(n):
        p = (t * 0.7 + k / n) % 1
        put(w, ellipse(60, 60, (255, 255, 255), bevel=18), x + (k - 1) * 70 * s + 30 * s * math.sin(p * 6 + k), y - p * 260 * s, s=s * (0.6 + 0.6 * p), alpha=amt * 0.7 * (1 - p), shadow=False, anchor='c')


# ------------------------------------------------------------------ Madame Shiver
SW_, SH_ = 1000, 2100


@lru_cache(maxsize=4)
def flake_hat(drip=False):
    c = Image.new('RGBA', (760, 760), (0, 0, 0, 0))
    cx, cy = 380, 380
    for k in range(6):
        a = k * 60
        arm = Image.new('RGBA', (760, 760), (0, 0, 0, 0))
        paste(arm, rrect(64, 330, 30, (236, 248, 255), bevel=20, spec=1.0), cx, cy - 165)
        for yy, ln in ((cy - 230, 130), (cy - 140, 100)):
            paste(arm, rrect(34, ln, 16, (236, 248, 255), angle=40, bevel=10, spec=1.0), cx - 40, yy)
            paste(arm, rrect(34, ln, 16, (236, 248, 255), angle=-40, bevel=10, spec=1.0), cx + 40, yy)
        arm = arm.rotate(a, resample=Image.BICUBIC, center=(cx, cy))
        c.alpha_composite(arm)
    paste(c, ellipse(200, 200, (180, 220, 255), bevel=50, spec=1.0), cx, cy)
    if drip:
        for k, dx in enumerate((-200, 20, 180)):
            paste(c, ellipse(36, 52, (140, 200, 255), bevel=10, spec=1.0), cx + dx, cy + 330 - k * 40)
    return c


@lru_cache(maxsize=2)
def ice_cane():
    c = Image.new('RGBA', (140, 1300), (0, 0, 0, 0))
    paste(c, rrect(44, 1150, 22, (200, 236, 255), bevel=14, spec=1.0), 70, 640)
    paste(c, poly([(0, 0), (100, 0), (50, 160)], (200, 236, 255), bevel=20, spec=1.0)[0], 70, 1210)
    paste(c, ellipse(130, 130, (150, 210, 255), bevel=36, spec=1.0, shin=60), 70, 70)
    return c


@lru_cache(maxsize=48)
def shiver(face='frown', arms=(12, 12), cane=True, drip=False, point=False):
    c = Image.new('RGBA', (SW_, SH_), (0, 0, 0, 0))
    cx, by = SW_ // 2, SH_
    if cane and not point:
        paste(c, ice_cane(), cx + 300, by - 640)
    for sd, a in ((-1, arms[0]), (1, 120 if point else arms[1])):
        sp, _ = arm_sprite(330, 100, SH_GOWN_D, sd * a, SH_SKIN, 52)
        paste(c, sp, cx + sd * 190, by - 1120)
    if point and cane:
        cn = ice_cane().rotate(-60, resample=Image.BICUBIC, expand=True)
        paste(c, cn, cx + 590, by - 1420)
    m = mask(720, 1000, lambda d, s: d.polygon([(220 * s, 0), (500 * s, 0), (720 * s, 1000 * s), (0, 1000 * s)], fill=255))
    paste(c, shade(m, SH_GOWN, bevel=90, spec=0.8, shin=40), cx, by - 500)
    for k in range(5):   # little snowflake dots on the gown
        paste(c, ellipse(40, 40, (240, 250, 255), bevel=10, spec=1.0), cx - 200 + k * 100, by - 160 - (k % 2) * 60)
    paste(c, ellipse(420, 170, SH_FUR, bevel=60, spec=0.3), cx, by - 1150)
    for k in range(7):
        paste(c, ellipse(100, 90, SH_FUR, bevel=30, spec=0.3), cx - 180 + k * 60, by - 1110 + (k % 2) * 20)
    hy = by - 1440
    paste(c, ellipse(500, 200, SH_HAIR, bevel=50, spec=0.6), cx, hy - 120)
    for sd in (-1, 1):
        paste(c, ellipse(150, 360, SH_HAIR, bevel=50, spec=0.6), cx + sd * 210, hy + 60)
        paste(c, ellipse(60, 80, SH_SKIN), cx + sd * 196, hy + 20)
    paste(c, rrect(380, 430, 150, SH_SKIN, bevel=64, spec=0.4), cx, hy)
    ey = hy - 20
    e = {'frown': 'stern', 'talk': 'stern', 'smile': 'happy', 'giggle': 'cheer', 'cry': 'sad', 'soft': 'happy', 'blink': 'shock'}.get(face, face)
    eyes(c, cx, ey, 82, 80, e)
    if face in ('frown', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(110, 22, 11, (130, 140, 180), angle=sd * 16, bevel=6), cx + sd * 84, ey - 70)
    paste(c, ellipse(46, 66, mixc(SH_SKIN, (200, 160, 200), 0.5), bevel=14, spec=0.5), cx, hy + 54)
    for sd in (-1, 1):
        paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=120), (170, 190, 255) if face in ('frown', 'talk') else (255, 140, 170), flat_=True), cx + sd * 120, hy + 90)
    my = hy + 140
    if face == 'frown':
        paste(c, custom(120, 50, lambda d, s: d.arc([0, 0, 120 * s, 90 * s], 200, 340, fill=255, width=int(12 * s)), (110, 90, 150), flat_=True), cx, my + 12)
    elif face in ('talk', 'blink'):
        paste(c, ellipse(60, 60, MOUTH, bevel=8), cx, my + 6)
    elif face == 'giggle':
        mouth(c, cx, my, 110, 'cheer')
    elif face == 'cry':
        mouth(c, cx, my, 110, 'sad')
    else:
        mouth(c, cx, my, 110, 'soft')
    if face in ('cry', 'soft'):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 100, ey + 70)
    paste(c, flake_hat(drip), cx, hy - 500)
    return c


SHIVER_HEAD = 1440


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def car_spr(col=(90, 150, 220)):
    c = Image.new('RGBA', (900, 520), (0, 0, 0, 0))
    paste(c, rrect(860, 260, 90, col, bevel=60, spec=0.9), 450, 330)
    paste(c, rrect(520, 220, 90, col, bevel=60, spec=0.9), 430, 180)
    paste(c, rrect(200, 140, 40, (200, 230, 255), bevel=20, spec=1.0), 320, 180)
    paste(c, rrect(200, 140, 40, (200, 230, 255), bevel=20, spec=1.0), 550, 180)
    for x in (210, 690):
        paste(c, ellipse(170, 170, (40, 40, 50), bevel=40, spec=0.6), x, 450)
        paste(c, ellipse(70, 70, (200, 200, 210), bevel=16, spec=1.0), x, 450)
    paste(c, ellipse(60, 46, (255, 240, 150), bevel=10, spec=1.0), 860, 300)
    return c


@lru_cache(maxsize=1)
def checkers():
    c = Image.new('RGBA', (520, 300), (0, 0, 0, 0))
    paste(c, rrect(520, 120, 20, (140, 90, 50), bevel=20, spec=0.5), 260, 230)
    paste(c, rrect(500, 60, 10, (240, 230, 210), bevel=8), 260, 150)
    for k in range(8):
        paste(c, rrect(60, 60, 4, (40, 40, 40) if k % 2 else (230, 60, 60), bevel=4), 50 + k * 60, 150)
    for k, col in enumerate(((230, 50, 60), (40, 40, 50), (230, 50, 60))):
        paste(c, ellipse(70, 40, col, bevel=12, spec=0.8), 140 + k * 120, 110)
    return c


@lru_cache(maxsize=1)
def ice_pop_grandpa():
    """Grandpa frozen into an ice pop wearing slippers."""
    g = icify(grandpa(), 1.0) if 'grandpa' in globals() else None
    c = Image.new('RGBA', (560, 1300), (0, 0, 0, 0))
    paste(c, rrect(60, 300, 26, (220, 180, 120), bevel=16), 280, 1080)        # stick
    paste(c, rrect(470, 880, 200, (130, 200, 255), bevel=80, spec=1.0, shin=60), 280, 520)
    if g is not None:
        gg = g.resize((int(g.size[0] * 640 / g.size[1]), 640), Image.LANCZOS)
        a = np.asarray(gg).astype(np.float32).copy(); a[..., 3] *= 0.75
        paste(c, Image.fromarray(a.astype(np.uint8), 'RGBA'), 280, 560)
    paste(c, rrect(90, 400, 40, (255, 255, 255), angle=-6, bevel=20), 150, 420)
    for sd in (-1, 1):   # slippers
        paste(c, ellipse(190, 90, (200, 60, 90), bevel=26, spec=0.6), 280 + sd * 110, 1250)
        paste(c, ellipse(80, 50, (255, 230, 240), bevel=14), 280 + sd * 110 + sd * 40, 1232)
    return c


@lru_cache(maxsize=2)
def sled_spr(col=(230, 60, 60)):
    c = Image.new('RGBA', (620, 260), (0, 0, 0, 0))
    paste(c, rrect(540, 90, 30, col, bevel=26, spec=0.8), 300, 90)
    for x in (160, 440):
        paste(c, rrect(24, 90, 10, (120, 120, 130), bevel=6), x, 170)
    paste(c, rrect(580, 26, 13, (150, 150, 160), bevel=8, spec=1.0), 300, 222)
    paste(c, custom(90, 110, lambda d, s: d.arc([0, 0, 90 * s, 110 * s], 270, 90, fill=255, width=int(24 * s)), (150, 150, 160), bevel=8), 590, 170)
    return c


@lru_cache(maxsize=1)
def calendar_spr():
    c = Image.new('RGBA', (460, 520), (0, 0, 0, 0))
    paste(c, rrect(440, 500, 30, (255, 255, 255), bevel=20, spec=0.3), 230, 260)
    paste(c, rrect(440, 150, 30, (230, 60, 70), bevel=20, spec=0.6), 230, 85)
    f = ImageFont.truetype(FONT, 66)
    d = ImageDraw.Draw(c)
    d.text((62, 48), 'SNOW DAY', font=f, fill=(255, 255, 255))
    paste(c, ellipse(220, 200, (220, 240, 255), bevel=40, spec=0.6), 230, 330)
    paste(c, ellipse(140, 120, (220, 240, 255), bevel=30, spec=0.6), 230, 210 + 60)
    return c


@lru_cache(maxsize=1)
def no_x():
    c = Image.new('RGBA', (500, 500), (0, 0, 0, 0))
    for a in (45, -45):
        paste(c, rrect(560, 80, 40, (240, 50, 60), angle=a, bevel=30, spec=0.8), 250, 250)
    return c


@lru_cache(maxsize=1)
def palace_bg():
    img = sky_grad((150, 170, 220), (220, 232, 250))
    # ice palace with towers
    for x, wd, ht in ((300, 260, 1500), (810, 520, 1900), (1320, 260, 1500)):
        paste(img, rrect(wd, ht, 40, (200, 230, 255), bevel=60, spec=1.0, shin=60), x, 2800 - ht / 2)
        paste(img, poly([(0, 300), (wd / 2 + 40, 0), (wd + 80, 300)], (170, 210, 250), bevel=40, spec=1.0)[0], x, 2800 - ht - 140)
    paste(img, custom(300, 460, lambda d, s: d.rounded_rectangle([0, 0, 300 * s, 600 * s], 150 * s, fill=255), (90, 130, 190), bevel=30), 810, 2570)
    for k in range(9):
        paste(img, icicle_spr(120 + (k % 3) * 40, 50), 600 + k * 50, 900 + 20)
    snowfloor = rrect(W + 200, 600, 0, (240, 246, 255), bevel=40, spec=0.2)
    paste(img, snowfloor, W / 2, 3000)
    return img


@lru_cache(maxsize=1)
def palace_room():
    img = sky_grad((170, 200, 240), (210, 228, 250))
    for x in range(0, W + 200, 240):
        paste(img, rrect(220, 2600, 30, (190, 220, 250), bevel=40, spec=0.6), x, 1500)
    paste(img, rrect(W + 200, 500, 0, (225, 238, 255), bevel=30, spec=0.4), W / 2, 3000)
    for k in range(14):
        paste(img, icicle_spr(100 + (k % 3) * 60, 50), 60 + k * 115, 60)
    return img


@lru_cache(maxsize=1)
def ice_chair():
    c = Image.new('RGBA', (560, 900), (0, 0, 0, 0))
    paste(c, rrect(420, 560, 60, (190, 228, 255), bevel=60, spec=1.0), 280, 300)
    paste(c, rrect(520, 140, 40, (170, 214, 250), bevel=40, spec=1.0), 280, 620)
    for x in (80, 480):
        paste(c, rrect(60, 240, 24, (170, 214, 250), bevel=20), x, 780)
    return c


@lru_cache(maxsize=1)
def shelf_mug():
    c = Image.new('RGBA', (520, 330), (0, 0, 0, 0))
    paste(c, rrect(500, 50, 16, (160, 200, 240), bevel=14, spec=0.9), 260, 300)
    m = icify(plain_mug(), 0.6)
    m = m.resize((200, 200), Image.LANCZOS)
    paste(c, m, 250, 175)
    paste(c, ice_cube(220, 230), 245, 160)
    return c


@lru_cache(maxsize=1)
def plain_mug():
    c = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
    paste(c, custom(120, 150, lambda d, s: d.ellipse([0, 0, 120 * s, 150 * s], outline=255, width=int(28 * s)), (120, 170, 230), bevel=10, spec=0.8), 225, 150)
    paste(c, rrect(200, 220, 40, (150, 200, 250), bevel=40, spec=0.9), 140, 170)
    paste(c, ellipse(190, 50, (110, 60, 40), bevel=10, spec=1.0), 140, 66)
    return c


@lru_cache(maxsize=1)
def igloo():
    c = Image.new('RGBA', (1100, 720), (0, 0, 0, 0))
    paste(c, custom(1000, 600, lambda d, s: d.pieslice([0, 0, 1000 * s, 1200 * s], 180, 360, fill=255), (235, 246, 255), bevel=90, spec=0.6), 550, 400)
    for y in (230, 360, 490):
        paste(c, rrect(940 - (490 - y) * 0.9, 12, 6, (190, 215, 240), bevel=4), 550, y)
    paste(c, custom(260, 260, lambda d, s: d.pieslice([0, 0, 260 * s, 520 * s], 180, 360, fill=255), (90, 130, 190), bevel=30), 550, 570)
    eyes(c, 550, 300, 110, 90, 'angry')
    return c


@lru_cache(maxsize=1)
def peas_plate():
    c = Image.new('RGBA', (440, 160), (0, 0, 0, 0))
    paste(c, ellipse(420, 120, (250, 250, 252), bevel=20, spec=0.6), 220, 80)
    rnd = random.Random(5)
    for _ in range(16):
        paste(c, ellipse(34, 34, (100, 200, 70), bevel=8, spec=1.0), 220 + rnd.uniform(-120, 120), 70 + rnd.uniform(-22, 22))
    return c


@lru_cache(maxsize=1)
def stall_spr():
    """Winter-fair hot cocoa stall."""
    c = Image.new('RGBA', (900, 1000), (0, 0, 0, 0))
    paste(c, rrect(820, 460, 30, (200, 120, 70), bevel=40, spec=0.5), 450, 760)
    for k in range(6):
        paste(c, rrect(150, 160, 20, (230, 60, 70) if k % 2 else (255, 255, 255), bevel=20, spec=0.5), 75 + k * 150, 300)
    for x in (60, 840):
        paste(c, rrect(40, 420, 14, (150, 90, 50), bevel=10), x, 520)
    f = ImageFont.truetype(FONT, 86)
    m = Image.new('RGBA', (820, 160), (0, 0, 0, 0))
    ImageDraw.Draw(m).text((60, 10), 'FREE COCOA', font=f, fill=(255, 250, 230))
    paste(c, m, 450, 680)
    return c
