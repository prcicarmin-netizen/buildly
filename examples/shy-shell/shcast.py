"""Shy-shell story cast: Jade (dark hair with two round buns, lavender hoodie with a yellow star, teal pants, yellow
sneakers), Bean the tiniest acorn, Madame Glare (very tall, ruby gown, tall silver beehive, holds a spotlight as big as
a car), turtle shells and props."""
from tcast import *

J_SKIN = (232, 180, 140)
J_HAIR = (50, 34, 30)
J_HAIR_L = (100, 74, 64)
HOOD = (176, 150, 236)
HOOD_D = (140, 114, 206)
PANTS = (40, 170, 170)
J_SHOE = (255, 206, 50)
STAR_Y = (255, 220, 60)
ACORN = (186, 120, 60)
ACORN_L = (220, 160, 90)
CAP = (120, 80, 44)
CAP_D = (90, 60, 32)
G_SKIN = (244, 212, 188)
GOWN = (196, 30, 70)
GOWN_D = (150, 20, 50)
SILVER = (214, 216, 228)
GOLD = (250, 200, 60)
LAMP = (70, 74, 90)
LAMP_D = (44, 46, 60)
SHELL = (70, 170, 110)
SHELL_D = (40, 120, 80)
SHELL_L = (150, 220, 150)


# ------------------------------------------------------------------ Jade
@lru_cache(maxsize=48)
def jade_head(face='happy'):
    W_, H_ = 900, 1100
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, cy = W_ // 2, 600
    for sd in (-1, 1):
        paste(c, ellipse(70, 92, J_SKIN, bevel=20), cx + sd * 200, cy + 10)
        # round buns
        paste(c, ellipse(190, 190, J_HAIR, bevel=50, spec=0.7), cx + sd * 175, cy - 290)
        paste(c, ellipse(60, 30, J_HAIR_L, angle=-20, bevel=10, spec=0.9), cx + sd * 175 - 30, cy - 330)
    paste(c, ellipse(450, 320, J_HAIR, bevel=60, spec=0.6), cx, cy - 130)
    paste(c, rrect(396, 356, 140, J_SKIN, bevel=60), cx, cy)
    # side-swept fringe
    paste(c, ellipse(300, 120, J_HAIR, angle=12, bevel=40, spec=0.7), cx - 60, cy - 170)
    paste(c, ellipse(200, 100, J_HAIR, angle=-18, bevel=30, spec=0.7), cx + 120, cy - 165)
    paste(c, ellipse(120, 34, J_HAIR_L, angle=10, bevel=12, spec=0.9), cx - 80, cy - 200)
    nico_face(c, cx, cy + 10, face)
    paste(c, ellipse(40, 30, mixc(J_SKIN, (190, 110, 80), 0.35), bevel=10, spec=0.6), cx, cy + 50)
    return c


@lru_cache(maxsize=48)
def jade_body(arms=(8, 8)):
    W_, H_ = 760, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    for sd in (-1, 1):
        paste(c, rrect(112, 200, 44, PANTS, bevel=30), cx + sd * 66, 620)
        paste(c, rrect(160, 100, 44, J_SHOE, bevel=26, spec=0.9), cx + sd * 82, 740)
        paste(c, rrect(150, 22, 10, (250, 250, 250), bevel=6), cx + sd * 82, 778)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        spr, _ = arm_sprite(200, 100, HOOD_D, sd * a, J_SKIN, 54)
        paste(c, spr, cx + sd * 150, 336)
    paste(c, rrect(340, 400, 100, HOOD, bevel=60, spec=0.5), cx, 460)
    paste(c, rrect(220, 70, 30, HOOD_D, bevel=20), cx, 610)
    for sd in (-1, 1):
        paste(c, rrect(14, 90, 7, (250, 250, 250), bevel=4), cx + sd * 40, 330)
    star = custom(130, 130, lambda d, s: d.polygon([(65 * s + 62 * s * math.cos(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else 0.45),
                                                     65 * s + 62 * s * math.sin(math.radians(-90 + k * 36)) * (1 if k % 2 == 0 else 0.45)) for k in range(10)], fill=255), STAR_Y)
    paste(c, star, cx, 450)
    return c


@lru_cache(maxsize=96)
def jade(face='happy', arms=(8, 8), tilt=0.0):
    body = jade_body(tuple(int(a) for a in arms))
    head = jade_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W_, H_ = 1000, 1800
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, body, W_ // 2, H_ - body.size[1] // 2 + 40)
    paste(c, head, W_ // 2, H_ - 820)
    return c


JADE_FACE = 640


# ------------------------------------------------------------------ Bean the acorn
@lru_cache(maxsize=48)
def bean(mood='happy', arms=0):
    """Bottom centre = feet. Round acorn body with a little cap and stem."""
    W_, H_ = 600, 820
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx, by = W_ // 2, H_ - 10
    for sd in (-1, 1):
        paste(c, rrect(40, 110, 18, CAP_D, bevel=12), cx + sd * 70, by - 60)
        paste(c, ellipse(100, 54, (120, 200, 90), bevel=14, spec=0.8), cx + sd * 80, by - 20)
        paste(c, ellipse(40, 150, ACORN, angle=sd * (50 + arms), bevel=12, spec=0.5), cx + sd * 210, by - 330 - arms)
    body = mask(400, 470, lambda d, s: d.ellipse([0, 0, 400 * s, 470 * s], fill=255))
    paste(c, shade(body, ACORN, bevel=70, spec=0.8, shin=40), cx, by - 330)
    paste(c, with_alpha(ellipse(120, 60, (255, 240, 220), angle=-30, bevel=10, spec=0.0), 0.5), cx - 100, by - 450)
    # bumpy cap
    paste(c, ellipse(440, 210, CAP, bevel=50, spec=0.6), cx, by - 560)
    d = ImageDraw.Draw(c)
    for k in range(-3, 4):
        for r in (0, 1):
            paste(c, ellipse(60, 40, CAP_D, bevel=10, spec=0.3), cx + k * 54 + r * 27, by - 600 + r * 44)
    paste(c, rrect(36, 110, 16, CAP_D, angle=-15, bevel=10, spec=0.6), cx + 20, by - 690)
    paste(c, ellipse(110, 54, (110, 200, 80), angle=-25, bevel=14, spec=0.8), cx + 90, by - 720)
    hy = by - 330
    e = {'cheer': 'cheer', 'flat': 'sad', 'talk': 'happy', 'whisper': 'happy'}.get(mood, mood)
    eyes(c, cx, hy - 20, 64, 60, e)
    mouth(c, cx, hy + 70, 70, {'flat': 'sad', 'talk': 'shock', 'whisper': 'shock'}.get(mood, mood))
    for sd in (-1, 1):
        paste(c, custom(60, 32, lambda d, s: d.ellipse([0, 0, 60 * s, 32 * s], fill=120), (255, 110, 110), flat_=True), cx + sd * 120, hy + 40)
    return c


BEAN_FACE = 340


# ------------------------------------------------------------------ Madame Glare
GW_, GH_ = 1000, 2500


@lru_cache(maxsize=64)
def glare(face='stern', arms=(12, 12)):
    c = Image.new('RGBA', (GW_, GH_), (0, 0, 0, 0))
    cx, by = GW_ // 2, GH_
    for sd in (-1, 1):
        paste(c, rrect(200, 80, 36, GOLD, bevel=22, spec=0.9), cx + sd * 110, by - 40)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        sp, _ = arm_sprite(340, 92, GOWN_D, sd * a, G_SKIN, 50)
        paste(c, sp, cx + sd * 175, by - 1250)
    m = mask(640, 1300, lambda d, s: d.polygon([(190 * s, 0), (450 * s, 0), (640 * s, 1300 * s), (0, 1300 * s)], fill=255))
    paste(c, shade(m, GOWN, bevel=80, spec=0.7, shin=40), cx, by - 680)
    for k in range(5):
        paste(c, ellipse(30, 30, (255, 240, 200), bevel=8, spec=1.0), cx - 200 + k * 100, by - 120 - (k % 2) * 30)
    paste(c, rrect(300, 60, 26, GOLD, bevel=16, spec=0.9), cx, by - 1000)
    for y in (by - 1200, by - 1110):
        paste(c, ellipse(46, 46, GOLD, bevel=12, spec=1.0), cx, y)
    hy = by - 1560
    paste(c, rrect(150, 140, 50, G_SKIN, bevel=30), cx, hy + 200)
    # pearl necklace
    for k in range(-3, 4):
        paste(c, ellipse(36, 36, (255, 250, 240), bevel=8, spec=1.0), cx + k * 34, hy + 290 - 20 * (1 - abs(k) / 3))
    # tall silver beehive behind the face
    paste(c, ellipse(420, 640, SILVER, bevel=80, spec=0.8), cx, hy - 330)
    paste(c, ellipse(130, 200, (240, 242, 250), angle=-15, bevel=20, spec=1.0), cx - 80, hy - 440)
    paste(c, rrect(330, 440, 150, G_SKIN, bevel=64, spec=0.4), cx, hy)
    paste(c, ellipse(360, 120, SILVER, bevel=30, spec=0.8), cx, hy - 200)
    ey = hy - 40
    e = {'stern': 'stern', 'talk': 'stern', 'smile': 'happy', 'laugh': 'cheer', 'cry': 'sad', 'soft': 'sad', 'shock': 'shock', 'shy': 'sad'}.get(face, face)
    eyes(c, cx, ey, 74, 72, e)
    for sd in (-1, 1):
        # long lashes
        paste(c, rrect(40, 12, 6, INK, angle=sd * 40, bevel=3), cx + sd * 120, ey - 40)
    if face in ('stern', 'talk'):
        for sd in (-1, 1):
            paste(c, rrect(120, 26, 12, (150, 150, 170), angle=sd * 20, bevel=8), cx + sd * 76, ey - 76)
    else:
        for sd in (-1, 1):
            paste(c, rrect(110, 22, 11, (150, 150, 170), angle=-sd * 6, bevel=8), cx + sd * 76, ey - 86)
    paste(c, ellipse(56, 90, mixc(G_SKIN, (210, 150, 110), 0.4), bevel=14, spec=0.5), cx, hy + 40)
    my = hy + 150
    lip = (220, 40, 80)
    if face == 'stern':
        paste(c, rrect(110, 26, 12, lip, bevel=8, spec=0.6), cx, my)
    elif face in ('talk', 'shock'):
        paste(c, ellipse(80, 80, MOUTH, bevel=8), cx, my)
        paste(c, ellipse(90, 24, lip, bevel=6), cx, my - 40)
    elif face == 'laugh':
        mouth(c, cx, my - 10, 130, 'cheer')
    elif face in ('cry', 'shy'):
        mouth(c, cx, my, 100, 'sad')
    else:
        mouth(c, cx, my - 10, 100, 'soft' if face == 'soft' else 'happy')
    if face == 'cry':
        for sd in (-1, 1):
            paste(c, ellipse(30, 44, (120, 200, 255), bevel=10, spec=1.0), cx + sd * 96, ey + 70)
    if face in ('laugh', 'smile', 'shy', 'soft'):
        for sd in (-1, 1):
            paste(c, custom(80, 40, lambda d, s: d.ellipse([0, 0, 80 * s, 40 * s], fill=150), (255, 110, 130), flat_=True), cx + sd * 112, hy + 80)
    return c


GLARE_HEAD = 1560


@lru_cache(maxsize=4)
def spotlight(on=True, soft=False):
    """Big stage spotlight, lens pointing right. Bottom centre = base of the stand."""
    W_, H_ = 1300, 1000
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    cx = 560
    paste(c, rrect(80, 380, 30, LAMP_D, bevel=20), cx, H_ - 200)
    paste(c, ellipse(420, 80, LAMP_D, bevel=20, spec=0.6), cx, H_ - 40)
    paste(c, rrect(880, 460, 120, LAMP, bevel=70, spec=0.7, shin=40), cx, 340)
    for k in range(4):
        paste(c, rrect(30, 380, 14, LAMP_D, bevel=8), cx - 300 + k * 70, 340)
    lens = (255, 250, 200) if on and not soft else ((255, 200, 140) if soft else (120, 124, 140))
    paste(c, ellipse(220, 480, LAMP_D, bevel=30, spec=0.8), cx + 440, 340)
    paste(c, ellipse(170, 420, lens, bevel=40 if not on else 10, spec=1.0), cx + 460, 340)
    return c


SPOT_LENS = (460 + 60 - 650, 660)   # lens centre relative to bottom centre (dx, height) at s=1


@lru_cache(maxsize=16)
def shell(col=SHELL, peek=True, w=520, thick=False):
    """Dome turtle shell. Bottom centre = ground. peek: two eyes looking out of the front slot."""
    h = int(w * 0.72)
    c = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    cx, by = (w + 40) // 2, h + 30
    dark = mixc(col, (0, 0, 0), 0.35)
    light = mixc(col, (255, 255, 255), 0.45)
    dome = mask(w, h, lambda d, s: d.pieslice([0, 0, w * s, 2 * h * s], 180, 360, fill=255))
    paste(c, shade(dome, col, bevel=w * 0.14, spec=0.8, shin=40), cx, by - h // 2)
    # hexagon plates
    for (dx, dy, r) in ((0, 0.55, 0.17), (-0.3, 0.42, 0.13), (0.3, 0.42, 0.13), (-0.16, 0.8, 0.11), (0.16, 0.8, 0.11)):
        R = w * r
        pts = lambda d, s, R=R: d.polygon([(R * s + R * s * math.cos(math.radians(30 + 60 * k)), R * s + R * s * math.sin(math.radians(30 + 60 * k))) for k in range(6)], fill=255)
        paste(c, custom(int(2 * R), int(2 * R), pts, light), cx + dx * w, by - dy * h)
    paste(c, rrect(w + 20, int(h * (0.2 if thick else 0.12)), 30, dark, bevel=16, spec=0.6), cx, by - int(h * 0.05))
    if thick:
        for k in range(-2, 3):
            paste(c, ellipse(int(w * 0.1), int(w * 0.06), (150, 150, 160), bevel=8, spec=0.9), cx + k * w * 0.18, by - int(h * 0.06))
    if peek:
        slot_w, slot_h = int(w * 0.42), int(h * 0.22)
        paste(c, rrect(slot_w, slot_h, slot_h // 2, (30, 30, 40), bevel=8), cx, by - int(h * 0.3))
        for sd in (-1, 1):
            paste(c, ellipse(int(slot_h * 0.62), int(slot_h * 0.7), (255, 255, 255), bevel=6, spec=0.4), cx + sd * slot_w * 0.2, by - int(h * 0.3))
            paste(c, ellipse(int(slot_h * 0.3), int(slot_h * 0.36), INK, bevel=4, spec=1.0), cx + sd * slot_w * 0.2 + 4, by - int(h * 0.3) + 2)
    return c


SHELL_COLS = [(70, 170, 110), (90, 150, 220), (230, 140, 60), (200, 100, 180), (220, 190, 60), (120, 200, 200)]


@lru_cache(maxsize=1)
def lamp_tower():
    c = Image.new('RGBA', (900, 1500), (0, 0, 0, 0))
    paste(c, rrect(560, 1100, 60, (120, 110, 150), bevel=60, spec=0.6), 450, 950)
    paste(c, poly([(0, 300), (450, 0), (900, 300)], (190, 50, 80), bevel=30, spec=0.6)[0], 450, 260)
    for row in range(4):
        for col in (-1, 1):
            paste(c, ellipse(130, 130, (255, 236, 140), bevel=20, spec=1.0), 450 + col * 140, 560 + row * 230)
    paste(c, rrect(180, 260, 80, (90, 60, 40), bevel=30), 450, 1370)
    return c


@lru_cache(maxsize=2)
def toaster(spot=True):
    c = Image.new('RGBA', (520, 520), (0, 0, 0, 0))
    paste(c, rrect(420, 300, 80, (220, 224, 236), bevel=50, spec=1.0), 260, 360)
    for sd in (-1, 1):
        paste(c, rrect(120, 30, 14, (60, 60, 70), bevel=6), 260 + sd * 90, 220)
    if spot:
        paste(c, rrect(160, 90, 30, LAMP, bevel=20, spec=0.7), 260, 140)
        paste(c, ellipse(60, 80, (255, 250, 200), bevel=10, spec=1.0), 340, 140)
    return c


@lru_cache(maxsize=2)
def glare_photo():
    c = Image.new('RGBA', (560, 640), (0, 0, 0, 0))
    paste(c, rrect(560, 640, 30, (200, 160, 90), bevel=30, spec=0.8), 280, 320)
    paste(c, rrect(470, 550, 16, (250, 240, 215), bevel=10), 280, 320)
    # classroom back row: desks with kids, a little shell alone at the back
    for k in range(3):
        paste(c, ellipse(70, 70, (240, 200, 170), bevel=14), 130 + k * 150, 470)
        paste(c, rrect(90, 90, 20, SHELL_COLS[k + 1], bevel=16), 130 + k * 150, 545)
    sp = shell((200, 120, 160), True, 150)
    paste(c, sp, 280, 260)
    paste(c, ellipse(90, 40, SILVER, bevel=12, spec=0.8), 280, 175)
    c = Image.blend(c, Image.new('RGBA', c.size, (210, 180, 130, 0)), 0.0)
    return c


@lru_cache(maxsize=1)
def doorbell_shell():
    c = shell((120, 190, 230), True, 520).copy()
    paste(c, ellipse(70, 70, GOLD, bevel=14, spec=1.0), c.size[0] // 2 + 170, c.size[1] - 150)
    paste(c, ellipse(30, 30, (230, 60, 60), bevel=8, spec=1.0), c.size[0] // 2 + 170, c.size[1] - 150)
    return c


@lru_cache(maxsize=1)
def puppet_stage():
    c = Image.new('RGBA', (1100, 1100), (0, 0, 0, 0))
    paste(c, rrect(1000, 700, 40, (200, 50, 80), bevel=40, spec=0.6), 550, 750)
    paste(c, rrect(640, 360, 30, (40, 30, 60), bevel=20), 550, 620)
    paste(c, rrect(1080, 140, 50, GOLD, bevel=30, spec=0.9), 550, 360)
    for sd in (-1, 1):
        paste(c, rrect(160, 420, 60, (240, 80, 120), bevel=40, spec=0.6), 550 + sd * 340, 620)
    return c
