"""Joke-candy story cast: Toby (ginger hair with a cowlick, freckles, blue overalls over a red-white striped shirt, green
sneakers), Swirl the tiniest lollipop, Mister Sour (very tall, lemon-yellow long coat, green top hat with a lemon slice,
puckered mouth) and his giant vacuum, candy, broccoli and props."""
from wcast import *

T_SKIN = (240, 196, 160)
T_HAIR = (226, 110, 40)
T_HAIR_L = (250, 150, 70)
FRECK = (200, 120, 80)
OVER = (60, 120, 220)
OVER_D = (40, 90, 180)
STRIPE_R = (230, 60, 60)
SHOE = (60, 190, 90)
LOLLY = (255, 90, 160)
LOLLY_L = (255, 245, 250)
STICK = (250, 248, 240)
S_SKIN = (236, 214, 170)
S_COAT = (250, 214, 40)
S_COAT_D = (214, 176, 20)
S_GREEN = (70, 150, 60)
S_GREEN_D = (46, 110, 40)
VAC = (200, 60, 70)
VAC_D = (150, 40, 50)
METAL = (190, 196, 210)
CANDY_COLS = [(255, 90, 150), (90, 190, 255), (255, 200, 40), (140, 110, 240), (90, 210, 120), (255, 140, 50)]


# ------------------------------------------------------------------ Toby
@lru_cache(maxsize=48)
def toby_head(face='happy'):
    W_, H_ = 900, 1100
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, T_SKIN, bevel=20), cx + sd * 200, cy + 10)
    # hair cap behind the face
    paste(c, ellipse(440, 300, T_HAIR, bevel=60, spec=0.6), cx, cy - 140)
    paste(c, rrect(396, 356, 140, T_SKIN, bevel=60), cx, cy)
    # messy fringe: three rounded tufts
    for dx, a in ((-120, 20), (0, 0), (120, -20)):
        paste(c, ellipse(190, 130, T_HAIR, angle=a, bevel=40, spec=0.7), cx + dx, cy - 175)
    paste(c, ellipse(110, 40, T_HAIR_L, angle=-10, bevel=14, spec=0.9), cx - 70, cy - 205)
    # cowlick sticking up
    for dx, a in ((-40, 25), (30, -20)):
        paste(c, ellipse(70, 150, T_HAIR, angle=a, bevel=20, spec=0.8), cx + dx, cy - 290)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(46, 36, mixc(T_SKIN, (190, 110, 80), 0.35), bevel=12, spec=0.6), cx, cy + 50)
    # freckles
    for sd in (-1, 1):
        for k, (fx, fy) in enumerate(((95, 55), (125, 80), (150, 52))):
            paste(c, ellipse(16, 16, FRECK, bevel=4, spec=0.2), cx + sd * fx, cy + fy)
    return c


@lru_cache(maxsize=48)
def toby_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(112, 200, 44, OVER_D, bevel=30), cx + sd * 66, 620)
        paste(c, rrect(160, 100, 44, SHOE, bevel=26, spec=0.9), cx + sd * 82, 740)
        paste(c, rrect(150, 22, 10, (250, 250, 250), bevel=6), cx + sd * 82, 778)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, STRIPE_R, sd * a, T_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    # striped shirt
    shirt = rrect(330, 380, 90, (250, 250, 250), bevel=60, spec=0.5)
    d = ImageDraw.Draw(shirt)
    for y in range(40, 380, 80):
        d.rectangle([0, y, 330, y + 38], fill=STRIPE_R + (255,))
    shirt.putalpha(rrect(330, 380, 90, (0, 0, 0)).split()[3])
    paste(c, shirt, cx, 450)
    # overalls bib and straps
    paste(c, rrect(250, 300, 50, OVER, bevel=40, spec=0.5), cx, 540)
    for sd in (-1, 1):
        paste(c, rrect(44, 200, 20, OVER, angle=sd * 8, bevel=14), cx + sd * 100, 380)
        paste(c, ellipse(44, 44, (255, 220, 80), bevel=10, spec=1.0), cx + sd * 92, 470)
    paste(c, rrect(110, 80, 20, OVER_D, bevel=14), cx, 560)
    return c


@lru_cache(maxsize=96)
def toby(face='happy', arms=(8, 8), tilt=0.0):
    body = toby_body(tuple(int(a) for a in arms))
    head = toby_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1800
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 820)
    return c


TOBY_FACE = 640


# ------------------------------------------------------------------ Swirl the lollipop
@lru_cache(maxsize=48)
def swirl(mood='happy', arms=0, dusty=False):
    """Bottom centre = feet. Round candy head with a pink spiral on a white stick body."""
    W_, H_ = 600, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    # stick body and feet
    paste(c, rrect(54, 330, 26, STICK, bevel=16, spec=0.6), cx, by - 190)
    for sd in (-1, 1):
        paste(c, ellipse(90, 50, (255, 120, 170), bevel=14, spec=0.8), cx + sd * 50, by - 20)
        paste(c, ellipse(36, 140, STICK, angle=sd * (50 + arms), bevel=12, spec=0.5), cx + sd * 90, by - 270 - arms)
    # candy disc with spiral
    R = 250
    disc = ellipse(2 * R, 2 * R, LOLLY_L, bevel=40, spec=0.9, shin=40)
    dd = ImageDraw.Draw(disc)
    pts = []
    for k in range(400):
        a = k * 0.085
        r = 10 + a * 12
        if r > R - 18:
            break
        pts.append((R + r * math.cos(a), R + r * math.sin(a)))
    dd.line(pts, fill=LOLLY + (255,), width=30, joint='curve')
    disc.putalpha(ellipse(2 * R, 2 * R, (0, 0, 0)).split()[3])
    hl = ellipse(140, 70, (255, 255, 255), angle=-30, bevel=10, spec=0.0)
    paste(disc, with_alpha(hl, 0.6), R - 90, R - 140)
    paste(c, disc, cx, by - 320 - R + 40)
    hy = by - 320 - R + 60
    paste(c, ellipse(230, 160, (255, 250, 252), bevel=30, spec=0.2), cx, hy + 20)
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx, hy, 58, 56, e)
    mouth(c, cx, hy + 70, 66, {'flat': 'sad', 'talk': 'shock'}.get(mood, mood))
    if dusty:
        c = Image.blend(c, Image.new('RGBA', c.size, (150, 140, 130, 0)), 0.0)
        g = c.convert('LA').convert('RGBA')
        g.putalpha(c.split()[3])
        c = Image.blend(c, g, 0.5)
    return c


SWIRL_FACE = 520


# ------------------------------------------------------------------ Mister Sour
SW_, SH_ = 1000, 2500


@lru_cache(maxsize=64)
def sour(face='sour', arms=(12, 12), hat=True):
    c = Image.new('RGBA', (SW_, SH_), (0, 0, 0, 0))
    cx, by = SW_ // 2, SH_
    for sd in (-1, 1):
        paste(c, rrect(110, 520, 40, S_GREEN_D, bevel=30), cx + sd * 90, by - 300)
        paste(c, rrect(210, 80, 36, (50, 40, 30), bevel=22, spec=0.9), cx + sd * 110, by - 40)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, _ = arm_sprite(340, 92, S_COAT_D, sd * a, S_SKIN, 50)
        paste(c, sp, cx + sd * 175, by - 1250)
    # long lemon coat
    m = mask(560, 1050, lambda d, s: d.polygon([(150 * s, 0), (410 * s, 0), (560 * s, 1050 * s), (0, 1050 * s)], fill=255))
    paste(c, shade(m, S_COAT, bevel=80, spec=0.6, shin=40), cx, by - 760)
    paste(c, rrect(16, 980, 8, S_COAT_D, bevel=6), cx, by - 760)
    for y in (by - 1150, by - 980, by - 810):
        paste(c, ellipse(56, 56, S_GREEN, bevel=14, spec=1.0), cx + 50, y)
    # green bow tie
    for sd in (-1, 1):
        paste(c, poly([(0, 0), (110, 45), (0, 90)] if sd > 0 else [(110, 0), (0, 45), (110, 90)], S_GREEN, bevel=14, spec=0.8)[0], cx + sd * 60, by - 1290)
    paste(c, ellipse(50, 50, S_GREEN_D, bevel=12), cx, by - 1290)
    hy = by - 1560
    paste(c, rrect(150, 120, 50, S_SKIN, bevel=30), cx, hy + 200)
    # long narrow face
    paste(c, rrect(330, 440, 150, S_SKIN, bevel=64, spec=0.4), cx, hy)
    ey = hy - 40
    e = {'sour': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock', 'sigh': 'sad'}.get(face, face)
    eyes(c, cx, ey, 74, 72, e)
    if face in ('sour', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(130, 30, 14, S_GREEN_D, angle=sd * 20, bevel=8), cx + sd * 76, ey - 72)
    else:
        for sd in (-1, 1):
            paste(c, rrect(120, 26, 12, S_GREEN_D, angle=-sd * 6, bevel=8), cx + sd * 76, ey - 82)
    # long pointy nose
    paste(c, ellipse(60, 120, mixc(S_SKIN, (210, 150, 110), 0.5), bevel=14, spec=0.5), cx, hy + 40)
    my = hy + 150
    if face == 'sour':
        # puckered mouth: small tight circle with wrinkles
        paste(c, ellipse(54, 46, (170, 70, 80), bevel=10, spec=0.6), cx, my)
        d = ImageDraw.Draw(c)
        for k in range(-2, 3):
            a = math.radians(90 + k * 30)
            d.line([(cx + 34 * math.cos(a), my - 30 * math.sin(a)), (cx + 50 * math.cos(a), my - 44 * math.sin(a))], fill=(170, 120, 90, 220), width=6)
    elif face in ('talk', 'shock'):
        paste(c, ellipse(70, 74, MOUTH, bevel=8), cx, my)
    elif face == 'laugh':
        mouth(c, cx, my - 10, 130, 'cheer')
    elif face in ('cry', 'sigh'):
        mouth(c, cx, my, 100, 'sad')
    else:
        mouth(c, cx, my - 10, 100, 'soft' if face == 'soft' else 'happy')
    if face in ('cry',):
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 96, ey + 70)
    if face in ('laugh', 'smile'):
        for sd in (-1, 1):
            paste(c, custom(70, 36, lambda d, s: d.ellipse([0, 0, 70 * s, 36 * s], fill=120), (255, 110, 130), flat_=True), cx + sd * 112, hy + 80)
    if hat:
        paste(c, sour_hat(), cx, hy - 370)
    return c


SOUR_HEAD = 1560


@lru_cache(maxsize=1)
def sour_hat():
    c = Image.new('RGBA', (560, 520), (0, 0, 0, 0))
    cx = 280
    paste(c, ellipse(540, 100, S_GREEN_D, bevel=30, spec=0.6), cx, 450)
    paste(c, rrect(330, 420, 50, S_GREEN, bevel=60, spec=0.7), cx, 240)
    paste(c, rrect(340, 50, 16, S_COAT, bevel=12, spec=0.9), cx, 380)
    paste(c, lemon_slice(150), cx + 90, 330)
    return c


@lru_cache(maxsize=8)
def lemon_slice(d=200):
    c = Image.new('RGBA', (d, d), (0, 0, 0, 0))
    paste(c, ellipse(d, d, (250, 220, 40), bevel=d * 0.12, spec=0.8), d // 2, d // 2)
    paste(c, ellipse(int(d * 0.82), int(d * 0.82), (255, 248, 200), bevel=d * 0.05, spec=0.3), d // 2, d // 2)
    dr = ImageDraw.Draw(c)
    for k in range(8):
        a = k * math.pi / 4
        r0, r1 = d * 0.06, d * 0.36
        a1, a2 = a + 0.3, a + math.pi / 4 - 0.1
        dr.polygon([(d / 2 + r0 * math.cos(a + 0.4), d / 2 + r0 * math.sin(a + 0.4)), (d / 2 + r1 * math.cos(a1), d / 2 + r1 * math.sin(a1)),
                    (d / 2 + r1 * math.cos(a2), d / 2 + r1 * math.sin(a2))], fill=(255, 226, 70, 255))
    return c


@lru_cache(maxsize=4)
def lemon(d=200):
    c = Image.new('RGBA', (int(d * 1.3), d), (0, 0, 0, 0))
    paste(c, ellipse(int(d * 1.1), d - 10, (250, 220, 40), bevel=d * 0.2, spec=0.9), c.size[0] // 2, d // 2)
    for sd in (-1, 1):
        paste(c, ellipse(int(d * 0.2), int(d * 0.2), (250, 220, 40), bevel=d * 0.05), c.size[0] // 2 + sd * int(d * 0.55), d // 2)
    return c


@lru_cache(maxsize=4)
def peel():
    return custom(160, 70, lambda d, s: d.arc([0, 0, 160 * s, 140 * s], 200, 340, fill=255, width=int(30 * s)), (250, 214, 40), bevel=8, spec=0.8)


# ------------------------------------------------------------------ the giant vacuum
@lru_cache(maxsize=8)
def vac_tank(window=False, inside=None, shake=0):
    """Big red canister on wheels. inside: None or 'swirl' (seen through the glass)."""
    W_, H_ = 1200, 1000
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    for sd in (-1, 1):
        paste(c, ellipse(240, 240, (50, 50, 60), bevel=50, spec=0.8), cx + sd * 380, by - 120)
        paste(c, ellipse(90, 90, METAL, bevel=20, spec=1.0), cx + sd * 380, by - 120)
    paste(c, rrect(1080, 620, 280, VAC, bevel=90, spec=0.7, shin=40), cx, by - 440)
    paste(c, rrect(1000, 70, 30, VAC_D, bevel=20), cx, by - 200)
    # dome lid and handle
    paste(c, custom(700, 220, lambda d, s: d.chord([0, 0, 700 * s, 440 * s], 180, 360, fill=255), VAC_D, bevel=50, spec=0.8), cx, by - 790)
    paste(c, custom(360, 140, lambda d, s: d.arc([0, 0, 360 * s, 280 * s], 180, 360, fill=255, width=int(44 * s)), METAL, bevel=14, spec=1.0), cx, by - 920)
    # glass window
    if window:
        paste(c, ellipse(380, 300, (190, 230, 255), bevel=30, spec=0.9), cx + 150, by - 470)
        if inside == 'swirl':
            paste(c, swirl('flat').resize((180, 246)), cx + 150, by - 470)
            paste(c, with_alpha(ellipse(380, 300, (200, 235, 255), bevel=30, spec=1.0), 0.35), cx + 150, by - 470)
        paste(c, custom(380, 300, lambda d, s: d.ellipse([0, 0, 380 * s - 1, 300 * s - 1], outline=255, width=int(22 * s)), METAL, bevel=8, spec=1.0), cx + 150, by - 470)
    # hose socket on the left
    paste(c, ellipse(200, 200, METAL, bevel=40, spec=1.0), cx - 470, by - 520)
    paste(c, ellipse(110, 110, (60, 60, 70), bevel=20), cx - 470, by - 520)
    # dials
    for k in range(3):
        paste(c, ellipse(70, 70, (255, 230, 90), bevel=14, spec=1.0), cx - 250 + k * 110, by - 620)
    return c


VAC_SOCKET = (-470, 520)   # from tank bottom centre, at s=1


@lru_cache(maxsize=2)
def nozzle():
    W_, H_ = 360, 260
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, rrect(330, 120, 40, (60, 60, 70), bevel=30, spec=0.8), W_ // 2, 190)
    paste(c, rrect(90, 170, 36, METAL, bevel=20, spec=1.0), W_ // 2, 90)
    return c


def hose(w, x0, y0, x1, y1, s, sag=250):
    """Thick ribbed hose from (x0,y0) to (x1,y1)."""
    d = ImageDraw.Draw(w)
    pts = []
    for k in range(41):
        u = k / 40
        pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + sag * s * math.sin(math.pi * u)))
    d.line(pts, fill=(70, 70, 80, 255), width=int(80 * s), joint='curve')
    d.line(pts, fill=(110, 110, 124, 255), width=int(56 * s), joint='curve')
    for k in range(0, 41, 2):
        x, y = pts[k]
        r = 30 * s
        d.ellipse([x - r, y - r, x + r, y + r], outline=(60, 60, 70, 255), width=max(2, int(6 * s)))


# ------------------------------------------------------------------ candy and broccoli
@lru_cache(maxsize=16)
def wrapped(ci=0):
    col = CANDY_COLS[ci % 6]
    c = Image.new('RGBA', (240, 120), (0, 0, 0, 0))
    for side in (-1, 1):
        paste(c, poly([(0, 0), (60, 30), (0, 60)] if side > 0 else [(60, 0), (0, 30), (60, 60)], mixc(col, (255, 255, 255), 0.3), bevel=10)[0], 120 + side * 80, 60)
    paste(c, ellipse(120, 96, col, bevel=26, spec=0.9), 120, 60)
    return c


@lru_cache(maxsize=16)
def bean(ci=0):
    return ellipse(90, 56, CANDY_COLS[ci % 6], angle=20, bevel=18, spec=1.0, shin=40)


@lru_cache(maxsize=16)
def mini_lolly(ci=0):
    c = Image.new('RGBA', (120, 230), (0, 0, 0, 0))
    paste(c, rrect(16, 120, 8, STICK, bevel=6), 60, 170)
    paste(c, ellipse(110, 110, CANDY_COLS[ci % 6], bevel=24, spec=0.9), 60, 60)
    paste(c, ellipse(40, 40, (255, 255, 255), bevel=8), 60, 60)
    return c


def candy_spr(k, kind='mix', old=False):
    if kind == 'bean':
        s = bean(k)
    elif kind == 'old':
        s = wrapped(k)
    else:
        s = [wrapped, bean, mini_lolly][k % 3](k)
    if old:
        g = s.convert('LA').convert('RGBA')
        g.putalpha(s.split()[3])
        s = Image.blend(s, g, 0.75)
        s = Image.blend(s, Image.new('RGBA', s.size, (170, 140, 90, 0)), 0.2)
        s.putalpha(g.split()[3])
    return s


@lru_cache(maxsize=4)
def broccoli(sz=1.0):
    c = Image.new('RGBA', (300, 340), (0, 0, 0, 0))
    paste(c, rrect(90, 170, 36, (150, 210, 110), bevel=24, spec=0.5), 150, 250)
    for (dx, dy, r) in ((-80, 120, 110), (80, 120, 110), (0, 80, 130), (-40, 150, 100), (45, 150, 100)):
        paste(c, ellipse(r, r, (50, 150, 60), bevel=r * 0.25, spec=0.6), 150 + dx, dy)
    for (dx, dy) in ((-70, 100), (10, 60), (70, 110)):
        paste(c, ellipse(40, 30, (110, 200, 100), bevel=8, spec=1.0), 150 + dx, dy)
    if sz != 1.0:
        c = c.resize((int(300 * sz), int(340 * sz)))
    return c


@lru_cache(maxsize=1)
def pancakes():
    c = Image.new('RGBA', (640, 380), (0, 0, 0, 0))
    paste(c, ellipse(620, 120, (250, 250, 255), bevel=30, spec=0.8), 320, 320)
    for k in range(4):
        paste(c, ellipse(500, 110, (230, 170, 90), bevel=30, spec=0.5), 320, 280 - k * 55)
    paste(c, rrect(120, 50, 16, (255, 240, 150), bevel=14, spec=1.0), 320, 90)
    paste(c, custom(300, 120, lambda d, s: d.chord([0, -60 * s, 300 * s, 120 * s], 0, 180, fill=255), (170, 90, 30), bevel=20, spec=1.0), 330, 130)
    return c


@lru_cache(maxsize=1)
def mustache():
    c = Image.new('RGBA', (300, 110), (0, 0, 0, 0))
    for sd in (-1, 1):
        paste(c, ellipse(150, 70, (150, 150, 165), angle=sd * 18, bevel=20, spec=0.6), 150 + sd * 66, 50)
    return c


@lru_cache(maxsize=4)
def sour_cat(face='sour'):
    W_, H_ = 520, 520
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    col, cd = (150, 150, 160), (120, 120, 130)
    paste(c, custom(300, 200, lambda d, s: d.arc([0, 0, 300 * s, 400 * s], 270, 360, fill=255, width=int(44 * s)), cd, bevel=14), cx + 150, 330)
    paste(c, ellipse(330, 260, col, bevel=60, spec=0.5), cx, 390)
    for sd in (-1, 1):
        paste(c, poly([(0, 110), (50, 0), (100, 110)], col, bevel=16)[0], cx + sd * 90, 110)
        paste(c, poly([(0, 60), (25, 0), (50, 60)], (255, 170, 180), bevel=8)[0], cx + sd * 90, 135)
    paste(c, ellipse(300, 250, col, bevel=60, spec=0.5), cx, 230)
    if face == 'sour':
        for sd in (-1, 1):
            paste(c, rrect(70, 22, 10, (40, 40, 50), angle=sd * 15, bevel=6), cx + sd * 60, 210)
        paste(c, ellipse(36, 30, (170, 70, 90), bevel=8), cx, 285)
    else:
        eyes(c, cx, 215, 60, 54, 'cheer')
        mouth(c, cx, 280, 70, 'happy')
    paste(c, ellipse(30, 22, (255, 150, 170), bevel=6), cx, 255)
    d = ImageDraw.Draw(c)
    for sd in (-1, 1):
        for k in (-1, 1):
            d.line([(cx + sd * 70, 260 + k * 8), (cx + sd * 150, 250 + k * 22)], fill=(60, 60, 70, 255), width=5)
    return c


@lru_cache(maxsize=1)
def lemon_house():
    W_, H_ = 1400, 1500
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    paste(c, ellipse(1250, 1200, (250, 220, 40), bevel=120, spec=0.8), cx, 830)
    for sd in (-1, 1):
        paste(c, ellipse(180, 200, (250, 220, 40), bevel=40), cx + sd * 640, 830)
    paste(c, ellipse(260, 160, S_GREEN, angle=-25, bevel=40, spec=0.8), cx + 160, 210)
    paste(c, rrect(50, 160, 20, (120, 80, 40), bevel=12), cx + 40, 230)
    paste(c, rrect(280, 440, 130, (120, 80, 50), bevel=40, spec=0.5), cx, 1220)
    paste(c, ellipse(40, 40, (255, 230, 90), bevel=10, spec=1.0), cx + 90, 1230)
    for sd in (-1, 1):
        paste(c, ellipse(220, 220, (190, 230, 255), bevel=30, spec=0.9), cx + sd * 330, 760)
        paste(c, custom(220, 220, lambda d, s: d.ellipse([0, 0, 220 * s - 1, 220 * s - 1], outline=255, width=int(20 * s)), S_GREEN_D, bevel=6), cx + sd * 330, 760)
    return c


@lru_cache(maxsize=1)
def photo_frame():
    c = Image.new('RGBA', (460, 560), (0, 0, 0, 0))
    paste(c, rrect(460, 560, 30, (170, 110, 60), bevel=30, spec=0.6), 230, 280)
    paste(c, rrect(370, 470, 16, (235, 225, 200), bevel=8, spec=0.1), 230, 280)
    # little boy (Sour as a kid) with a broccoli on his head, gray sepia
    paste(c, rrect(150, 170, 40, (210, 180, 60), bevel=24), 230, 430)
    paste(c, rrect(170, 170, 70, S_SKIN, bevel=30), 230, 300)
    d = ImageDraw.Draw(c)
    for sd in (-1, 1):
        d.ellipse([230 + sd * 40 - 12, 280, 230 + sd * 40 + 12, 304], fill=(40, 40, 50, 255))
    d.arc([200, 330, 260, 370], 200, 340, fill=(120, 60, 60, 255), width=6)
    paste(c, ellipse(26, 36, (120, 200, 255), bevel=6, spec=1.0), 182, 330)
    paste(c, broccoli().resize((170, 193)), 230, 170)
    sep = c.convert('LA').convert('RGBA')
    sep.putalpha(c.split()[3])
    sep = Image.blend(sep, Image.new('RGBA', c.size, (200, 160, 110, 255)), 0.2)
    sep.putalpha(c.split()[3])
    paste(sep, rrect(460, 560, 30, (170, 110, 60), bevel=30, spec=0.6).crop((0, 0, 460, 45)), 230, 22)
    return sep


@lru_cache(maxsize=1)
def milk_glass():
    c = Image.new('RGBA', (160, 260), (0, 0, 0, 0))
    paste(c, rrect(140, 240, 30, (235, 245, 200), bevel=20, spec=0.8), 80, 130)
    paste(c, rrect(110, 40, 16, (220, 230, 140), bevel=10), 80, 60)
    return c


@lru_cache(maxsize=1)
def soup_bowl():
    c = Image.new('RGBA', (360, 220), (0, 0, 0, 0))
    paste(c, custom(340, 170, lambda d, s: d.chord([0, -170 * s, 340 * s, 170 * s], 0, 180, fill=255), (240, 240, 250), bevel=30, spec=0.8), 180, 140)
    paste(c, ellipse(320, 70, (200, 210, 60), bevel=20, spec=0.6), 180, 60)
    return c


@lru_cache(maxsize=2)
def puppy(ci=0):
    s = dog()
    s = s.resize((s.size[0] // 2, s.size[1] // 2))
    if ci % 2:
        s = flipx(s)
    return s


@lru_cache(maxsize=1)
def joke_sign():
    c = Image.new('RGBA', (700, 360), (0, 0, 0, 0))
    paste(c, rrect(40, 200, 16, (130, 90, 50), bevel=10), 350, 280)
    paste(c, rrect(680, 220, 40, (255, 230, 120), bevel=30, spec=0.6), 350, 120)
    return c
