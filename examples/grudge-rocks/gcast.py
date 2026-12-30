"""Grudge-rocks story cast: Eli (brown skin, short black curls, orange hoodie with a white cloud, gray pants, blue
sneakers, green backpack), Wisp the tiniest feather, Mister Grudgeworth (very tall, long stone-gray coat, gray bowler,
bushy unibrow and mustache, a boulder as big as a house strapped to his back), grudge rocks and props."""
from shcast import *

E_SKIN = (150, 98, 66)
E_SKIN_D = (120, 76, 50)
E_HAIR = (28, 22, 22)
E_HAIR_L = (80, 66, 62)
HOODIE = (250, 140, 50)
HOODIE_D = (220, 110, 30)
E_PANTS = (120, 126, 140)
E_SHOE = (60, 120, 230)
PACK = (70, 170, 90)
PACK_D = (40, 130, 60)
ROCK = (150, 146, 140)
ROCK_D = (110, 106, 100)
ROCK_L = (196, 192, 186)
F_WHITE = (252, 250, 255)
F_PINK = (255, 170, 200)
F_QUILL = (230, 210, 190)
GR_SKIN = (232, 196, 170)
COAT = (104, 110, 124)
COAT_D = (74, 78, 92)
GR_GRAY = (176, 176, 184)


# ------------------------------------------------------------------ Eli
@lru_cache(maxsize=48)
def eli_head(face='happy'):
    W_, H_ = 900, 1000
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 560
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, E_SKIN, bevel=20), cx + sd * 200, cy + 10)
    paste(c, rrect(396, 356, 140, E_SKIN, bevel=60), cx, cy)
    # short black curls on top
    rnd = random.Random(7)
    for k in range(13):
        a = math.radians(200 + k * 11.5)
        x = cx + 205 * math.cos(a)
        y = cy - 90 + 150 * math.sin(a)
        paste(c, ellipse(120, 110, E_HAIR, bevel=34, spec=0.7), x, y)
    for k in range(6):
        paste(c, ellipse(110, 100, E_HAIR, bevel=30, spec=0.7), cx - 140 + k * 56, cy - 150 + (k % 2) * 16)
    for k in range(4):
        paste(c, ellipse(40, 22, E_HAIR_L, angle=-20, bevel=8, spec=0.9), cx - 120 + k * 80, cy - 230 + (k % 2) * 14)
    nico_face(c, cx, cy + 20, face)
    paste(c, ellipse(40, 30, E_SKIN_D, bevel=10, spec=0.6), cx, cy + 60)
    return c


@lru_cache(maxsize=48)
def eli_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(112, 200, 44, E_PANTS, bevel=30), cx + sd * 66, 620)
        paste(c, rrect(160, 100, 44, E_SHOE, bevel=26, spec=0.9), cx + sd * 82, 740)
        paste(c, rrect(150, 22, 10, (250, 250, 250), bevel=6), cx + sd * 82, 778)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, HOODIE_D, sd * a, E_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(340, 400, 100, HOODIE, bevel=60, spec=0.5), cx, 460)
    paste(c, rrect(220, 70, 30, HOODIE_D, bevel=20), cx, 610)
    # backpack straps
    for sd in (-1, 1):
        paste(c, rrect(44, 250, 20, PACK_D, bevel=14, spec=0.6), cx + sd * 120, 400)
    # little white cloud on the hoodie
    for dx, dy, r in ((-40, 10, 70), (20, -10, 84), (70, 14, 60)):
        paste(c, ellipse(r, r * 0.86, (255, 255, 255), bevel=14, spec=0.5), cx + dx, 470 + dy)
    return c


@lru_cache(maxsize=96)
def eli(face='happy', arms=(8, 8), tilt=0.0):
    body = eli_body(tuple(int(a) for a in arms))
    head = eli_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1800
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 820)
    return c


ELI_FACE = 640


@lru_cache(maxsize=4)
def backpack():
    c = Image.new('RGBA', (460, 460), (0, 0, 0, 0))
    paste(c, rrect(420, 420, 110, PACK, bevel=60, spec=0.6), 230, 230)
    paste(c, rrect(300, 140, 50, PACK_D, bevel=30, spec=0.5), 230, 320)
    return c


# ------------------------------------------------------------------ rocks
@lru_cache(maxsize=64)
def rock(w=400, seed=0, col=ROCK, label=None, face=None):
    """Lumpy glossy rock. Bottom centre = ground."""
    rnd = random.Random(seed * 31 + 5)
    h = int(w * 0.78)
    c = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0))
    cx, cy = (w + 60) / 2, (h + 60) / 2
    pts = []
    n = 11
    for k in range(n):
        a = math.radians(-90 + k * 360 / n + rnd.uniform(-8, 8))
        rr = rnd.uniform(0.86, 1.0)
        y = math.sin(a) * h / 2 * rr
        if y > h * 0.36:
            y = h * 0.4
        pts.append((cx + math.cos(a) * w / 2 * rr, cy + y))
    m = mask(w + 60, h + 60, lambda d, s: d.polygon([(x * s, y * s) for x, y in pts], fill=255))
    m = m.filter(ImageFilter.GaussianBlur(w * 0.04)).point(lambda v: 255 if v > 128 else 0)
    paste(c, shade(m, col, bevel=w * 0.16, spec=0.7, shin=30), cx, cy)
    dark = mixc(col, (0, 0, 0), 0.3)
    for k in range(4):
        paste(c, ellipse(int(w * rnd.uniform(0.08, 0.14)), int(w * 0.06), dark, bevel=6, spec=0.3), cx + rnd.uniform(-0.3, 0.3) * w, cy + rnd.uniform(-0.15, 0.25) * h)
    paste(c, with_alpha(ellipse(int(w * 0.25), int(w * 0.1), (255, 255, 255), angle=-20, bevel=8, spec=0.0), 0.35), cx - w * 0.18, cy - h * 0.26)
    d = ImageDraw.Draw(c)
    x0, y0 = cx + w * 0.12, cy - h * 0.3
    d.line([(x0, y0), (x0 - w * 0.05, y0 + h * 0.15), (x0 + w * 0.03, y0 + h * 0.26)], fill=dark + (255,), width=max(3, int(w * 0.015)))
    if label:
        f = ImageFont.truetype(FONT, int(w * 0.17))
        tw = d.textlength(label, font=f)
        d.text((cx - tw / 2, cy - w * 0.05), label, font=f, fill=(255, 255, 255, 255), stroke_width=max(2, int(w * 0.012)), stroke_fill=dark + (255,))
    if face:
        eyes(c, cx, cy - h * 0.02, w * 0.16, w * 0.12, face)
        mouth(c, cx, cy + h * 0.16, w * 0.14, 'sad' if face in ('sad', 'stern') else face)
    return c


def rock_h(w):
    return w * 0.78


# ------------------------------------------------------------------ Wisp the feather
def leaf(w, h, col):
    """Pointed feather vane with soft diagonal barb lines."""
    def fn(d, s):
        pts = []
        mx = max((u ** 0.55) * (1 - u) ** 0.8 for u in [i / 200 for i in range(201)])
        for k in range(61):
            u = k / 60                      # 0 = bottom, 1 = top tip
            y = h * (1 - u)
            wid = (u ** 0.55) * (1 - u) ** 0.8 / mx
            bend = w * 0.12 * u * u
            pts.append((w / 2 + w / 2 * 0.86 * wid + bend, y))
        left = []
        for k in range(61):
            u = k / 60
            wid = (u ** 0.55) * (1 - u) ** 0.8 / mx
            left.append((w / 2 - w / 2 * 0.86 * wid + w * 0.12 * u * u, h * (1 - u)))
        pts = pts + list(reversed(left))
        d.polygon([(x * s, y * s) for x, y in pts], fill=255)
        return
        pts += [(w - x, y) for x, y in reversed(pts)]
        d.polygon([(x * s, y * s) for x, y in pts], fill=255)
    spr = shade(mask(w, h, fn), col, bevel=w * 0.14, spec=0.6, shin=30)
    d = ImageDraw.Draw(spr)
    line = mixc(col, (150, 140, 170), 0.35) + (150,)
    mx = max((u ** 0.55) * (1 - u) ** 0.8 for u in [i / 200 for i in range(201)])
    for k in range(2, 10):
        u = k / 11
        wid = (u ** 0.55) * (1 - u) ** 0.8 / mx
        y = h * (1 - u)
        x0 = w / 2 + w * 0.12 * u * u
        for sd in (-1, 1):
            d.line([(x0, y), (x0 + sd * w * 0.34 * wid, y - h * 0.06)], fill=line, width=max(2, int(w * 0.012)))
    d.line([(w / 2 + w * 0.12 * (i / 20) ** 2, h * (1 - i / 20)) for i in range(0, 19)], fill=mixc(col, (150, 140, 170), 0.25) + (200,), width=max(3, int(w * 0.02)))
    return spr


@lru_cache(maxsize=48)
def wisp(mood='happy', flat_=False):
    """Bottom centre = quill tip. A soft white feather with a pink tip and a face."""
    W_, H_ = 560, 900
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    # quill
    paste(c, rrect(30, 260, 15, F_QUILL, bevel=10, spec=0.8), cx, by - 120)
    # vane: a soft leaf shape with diagonal barbs
    paste(c, leaf(400, 700, F_WHITE), cx, by - 520)
    # pink tip
    paste(c, with_alpha(leaf(150, 190, F_PINK), 0.95), cx + 44, by - 780)
    hy = by - 500
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy'}.get(mood, mood)
    eyes(c, cx, hy - 20, 64, 60, e)
    mouth(c, cx, hy + 70, 70, {'flat': 'sad', 'talk': 'shock'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(60, 32, lambda d, s: d.ellipse([0, 0, 60 * s, 32 * s], fill=120), (255, 120, 150), flat_=True), cx + sd * 115, hy + 40)
    return c


WISP_FACE = 500


@lru_cache(maxsize=4)
def big_feather(col=F_WHITE):
    W_, H_ = 900, 1500
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    paste(c, rrect(50, 400, 24, F_QUILL, bevel=14, spec=0.8), cx, by - 190)
    paste(c, leaf(680, 1160, col), cx, by - 840)
    paste(c, with_alpha(leaf(250, 320, F_PINK), 0.95), cx + 76, by - 1270)
    return c


# ------------------------------------------------------------------ Mister Grudgeworth
GW2, GH2 = 1000, 2500


@lru_cache(maxsize=64)
def grudge(face='frown', arms=(12, 12)):
    c = Image.new('RGBA', (GW2, GH2), (0, 0, 0, 0))
    cx, by = GW2 // 2, GH2
    for sd in (-1, 1):
        paste(c, rrect(110, 420, 40, (60, 62, 72), bevel=26), cx + sd * 90, by - 230)
        paste(c, rrect(210, 90, 40, (40, 36, 40), bevel=24, spec=0.8), cx + sd * 110, by - 40)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, _ = arm_sprite(360, 100, COAT_D, sd * a, GR_SKIN, 52)
        paste(c, sp, cx + sd * 180, by - 1320)
    m = mask(560, 1250, lambda d, s: d.polygon([(110 * s, 0), (450 * s, 0), (560 * s, 1250 * s), (0, 1250 * s)], fill=255))
    paste(c, shade(m, COAT, bevel=80, spec=0.6, shin=30), cx, by - 1010)
    # big straps of the boulder
    for sd in (-1, 1):
        paste(c, rrect(60, 700, 26, (120, 80, 50), angle=sd * 4, bevel=16, spec=0.6), cx + sd * 150, by - 1250)
        paste(c, ellipse(60, 60, (230, 190, 80), bevel=14, spec=1.0), cx + sd * 150, by - 1000)
    for k in range(5):
        paste(c, ellipse(40, 40, (60, 62, 72), bevel=10, spec=0.9), cx, by - 1500 + k * 170)
    hy = by - 1800
    paste(c, rrect(150, 140, 50, GR_SKIN, bevel=30), cx, hy + 200)
    paste(c, rrect(340, 420, 150, GR_SKIN, bevel=64, spec=0.4), cx, hy)
    for sd in (-1, 1):
        paste(c, ellipse(60, 90, GR_SKIN, bevel=16), cx + sd * 175, hy + 10)
        paste(c, ellipse(70, 140, GR_GRAY, bevel=20, spec=0.6), cx + sd * 160, hy - 90)
    # bowler hat
    paste(c, ellipse(470, 90, (70, 72, 82), bevel=24, spec=0.8), cx, hy - 175)
    paste(c, ellipse(330, 260, (84, 86, 98), bevel=50, spec=0.8), cx, hy - 270)
    paste(c, rrect(336, 40, 16, (150, 60, 60), bevel=10, spec=0.6), cx, hy - 200)
    ey = hy - 20
    e = {'frown': 'stern', 'talk': 'stern', 'whisper': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock'}.get(face, face)
    eyes(c, cx, ey, 76, 70, e)
    # bushy unibrow
    if face in ('frown', 'talk', 'whisper'):
        for sd in (-1, 1):
            paste(c, rrect(150, 46, 22, GR_GRAY, angle=sd * 16, bevel=14, spec=0.5), cx + sd * 70, ey - 74)
    else:
        for sd in (-1, 1):
            paste(c, rrect(140, 42, 20, GR_GRAY, angle=-sd * 8, bevel=14, spec=0.5), cx + sd * 72, ey - 88)
    paste(c, ellipse(70, 96, mixc(GR_SKIN, (210, 140, 110), 0.45), bevel=16, spec=0.5), cx, hy + 50)
    my = hy + 150
    if face == 'frown':
        mouth(c, cx, my + 20, 90, 'sad')
    elif face in ('talk', 'shock', 'whisper'):
        paste(c, ellipse(70, 70 if face != 'whisper' else 40, MOUTH, bevel=8), cx, my + 20)
    elif face == 'laugh':
        mouth(c, cx, my + 10, 130, 'cheer')
    elif face in ('cry', 'soft'):
        mouth(c, cx, my + 20, 90, 'sad')
    else:
        mouth(c, cx, my + 10, 100, 'happy')
    # big gray mustache
    for sd in (-1, 1):
        paste(c, ellipse(150, 60, GR_GRAY, angle=sd * 14, bevel=20, spec=0.6), cx + sd * 64, hy + 110)
    if face == 'cry':
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 96, ey + 70)
    if face in ('laugh', 'smile', 'soft'):
        for sd in (-1, 1):
            paste(c, custom(80, 40, lambda d, s: d.ellipse([0, 0, 80 * s, 40 * s], fill=150), (255, 120, 130), flat_=True), cx + sd * 120, hy + 70)
    return c


GRUDGE_HEAD = 1800


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def gnome():
    c = Image.new('RGBA', (300, 520), (0, 0, 0, 0))
    paste(c, rrect(200, 220, 70, (70, 120, 220), bevel=30, spec=0.6), 150, 390)
    paste(c, ellipse(150, 140, (245, 205, 180), bevel=30), 150, 250)
    paste(c, poly([(0, 150), (80, 0), (160, 150)], (230, 60, 60), bevel=20, spec=0.7)[0], 150, 130)
    paste(c, ellipse(170, 130, (250, 250, 250), bevel=30, spec=0.5), 150, 320)
    for sd in (-1, 1):
        paste(c, ellipse(22, 22, INK, bevel=4, spec=1.0), 150 + sd * 30, 235)
        paste(c, rrect(34, 10, 5, INK, angle=sd * 20, bevel=3), 150 + sd * 32, 205)
    return c


@lru_cache(maxsize=2)
def envelope(open_=False):
    c = Image.new('RGBA', (620, 440), (0, 0, 0, 0))
    paste(c, rrect(600, 400, 30, (236, 222, 190), bevel=30, spec=0.4), 310, 220)
    if not open_:
        paste(c, poly([(0, 0), (300, 220), (600, 0)], (220, 204, 168), bevel=20, spec=0.3)[0], 310, 130)
    else:
        paste(c, rrect(520, 330, 20, (255, 252, 240), bevel=10), 310, 200)
        d = ImageDraw.Draw(c)
        for k in range(5):
            d.line([(90, 80 + k * 55), (530 - (k == 4) * 200, 80 + k * 55)], fill=(80, 90, 160, 255), width=10)
    for k in range(3):
        paste(c, with_alpha(ellipse(90, 50, (170, 150, 120), bevel=8), 0.4), 120 + k * 190, 360 - (k % 2) * 200)
    return c


@lru_cache(maxsize=2)
def tree_house_photo():
    c = Image.new('RGBA', (560, 640), (0, 0, 0, 0))
    paste(c, rrect(560, 640, 30, (150, 150, 160), bevel=30, spec=0.8), 280, 320)
    paste(c, rrect(470, 550, 16, (210, 230, 250), bevel=10), 280, 320)
    paste(c, rrect(50, 300, 20, (130, 90, 60), bevel=14), 280, 450)
    paste(c, ellipse(380, 220, (90, 180, 90), bevel=40, spec=0.5), 280, 230)
    paste(c, rrect(200, 130, 16, (190, 130, 80), bevel=16, spec=0.5), 280, 300)
    paste(c, poly([(0, 70), (110, 0), (220, 70)], (200, 70, 70), bevel=10)[0], 280, 225)
    for sd, col in ((-1, (230, 120, 60)), (1, (70, 140, 230))):
        paste(c, ellipse(60, 60, (240, 200, 170), bevel=12), 280 + sd * 50, 290)
        paste(c, rrect(60, 40, 14, col, bevel=8), 280 + sd * 50, 340)
    return c


@lru_cache(maxsize=2)
def kite(col=(240, 80, 110)):
    c = Image.new('RGBA', (400, 700), (0, 0, 0, 0))
    paste(c, poly([(150, 0), (300, 180), (150, 420), (0, 180)], col, bevel=30, spec=0.8)[0], 200, 210)
    paste(c, rrect(10, 400, 5, (250, 250, 250), bevel=3), 200, 210)
    d = ImageDraw.Draw(c)
    d.line([(200, 420), (180, 520), (220, 600), (200, 690)], fill=(90, 90, 110, 255), width=6)
    for k, y in enumerate((500, 580, 660)):
        paste(c, rrect(60, 30, 12, ((255, 210, 60), (90, 200, 230), (150, 220, 90))[k], bevel=6), 200 + (-20 if k % 2 else 20), y)
    return c


@lru_cache(maxsize=1)
def rock_house():
    c = Image.new('RGBA', (1100, 1300), (0, 0, 0, 0))
    for r in range(5):
        for k in range(4 - (r > 3)):
            paste(c, rock(300, r * 7 + k, ROCK if (r + k) % 2 else ROCK_D), 200 + k * 240 + (r % 2) * 110, 1250 - r * 210 - 120)
    paste(c, poly([(0, 330), (550, 0), (1100, 330)], (96, 92, 98), bevel=40, spec=0.6)[0], 550, 260)
    paste(c, rrect(220, 330, 100, (70, 50, 40), bevel=30), 550, 1130)
    return c
