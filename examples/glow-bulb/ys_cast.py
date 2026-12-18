"""Yawn-sleep cast: Mia (hero), Fluff (sheep who never sleeps), Mister Clang (alarm-clock man), townsfolk and props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from toy import *
from chars import arm_sprite, milo_face, house

FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
M_SKIN = (250, 205, 170)
M_HAIR = (225, 110, 50)
M_HAIR_D = (190, 85, 40)
SWEAT = (120, 110, 230)
SWEAT_D = (95, 85, 200)
MOONY = (255, 220, 90)
PANTS = (70, 170, 220)
SHOES = (255, 120, 150)
WOOL = (250, 250, 252)
WOOL_D = (225, 228, 240)
SHEEP_F = (95, 90, 110)
C_COAT = (60, 150, 110)
C_COAT_D = (40, 115, 85)
C_SKIN = (235, 190, 160)
BRASS = (245, 190, 60)
BRASS_D = (205, 150, 40)
MOUTH = (90, 30, 40)


def closed_eyes(c, cx, cy, ex, w=66, col=(30, 20, 25), thick=10):
    for side in (-1, 1):
        e = custom(w, int(w * 0.55), lambda d, s: d.arc([4 * s, -int(w * 0.5) * s, (w - 4) * s, (w * 0.45) * s], 20, 160, fill=255, width=int(thick * s)), col, flat_=True)
        paste(c, e, cx + side * ex, cy)


def sleepy_eyes(c, cx, cy, ex, w=66, col=(30, 20, 25), thick=10):
    """Downward arcs = eyes shut in sleep."""
    for side in (-1, 1):
        e = custom(w, int(w * 0.5), lambda d, s: d.arc([4 * s, 4 * s, (w - 4) * s, w * 0.9 * s], 200, 340, fill=255, width=int(thick * s)), col, flat_=True)
        paste(c, e, cx + side * ex, cy)


def yawn_mouth(c, cx, my, w=120, h=150):
    paste(c, ellipse(w, h, MOUTH, bevel=16, spec=0.2), cx, my)
    paste(c, custom(int(w * 0.55), int(h * 0.25), lambda d, s: d.ellipse([0, 0, int(w * 0.55) * s, int(h * 0.25) * s], fill=255), (240, 110, 120), flat_=True), cx, my + h * 0.28)


def mia_face(c, cx, cy, face):
    if face == 'yawn':
        closed_eyes(c, cx, cy - 20, 82)
        yawn_mouth(c, cx, cy + 115)
        for side in (-1, 1):
            paste(c, ellipse(26, 38, (130, 200, 255), spec=1.0), cx + side * 128, cy + 10)
    elif face == 'sleep':
        sleepy_eyes(c, cx, cy - 15, 82)
        paste(c, ellipse(50, 40, MOUTH, bevel=10), cx, cy + 115)
    elif face == 'calm':
        closed_eyes(c, cx, cy - 20, 82)
        paste(c, custom(110, 54, lambda d, s: d.chord([0, -54 * s, 110 * s, 54 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, cy + 110)
    elif face == 'sad':
        milo_face(c, cx, cy, 'sad')
        m = custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True)
        paste(c, m, cx, cy + 120)
        for side in (-1, 1):
            paste(c, ellipse(24, 40, (120, 180, 255), spec=1.0), cx + side * 82, cy + 50)
    else:
        milo_face(c, cx, cy, face)
    if face not in ('happy', 'proud', 'shock', 'nervous', 'determined', 'annoyed', 'sad'):
        for side in (-1, 1):
            paste(c, custom(70, 40, lambda dd, s: dd.ellipse([0, 0, 70 * s - 1, 40 * s - 1], fill=110), (255, 120, 130), flat_=True), cx + side * 135, cy + 55)


@lru_cache(maxsize=32)
def mia_head(face='happy'):
    W, H = 720, 720
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 430
    # two pigtails with yellow bobbles
    for side in (-1, 1):
        paste(c, ellipse(170, 240, M_HAIR_D, angle=side * 25, bevel=50, spec=0.35), cx + side * 270, cy + 40)
        paste(c, ellipse(60, 60, MOONY, bevel=16, spec=0.9), cx + side * 225, cy - 60)
    paste(c, ellipse(470, 420, M_HAIR, bevel=90, spec=0.35), cx, cy - 60)
    for side in (-1, 1):
        paste(c, ellipse(70, 90, M_SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, M_SKIN, bevel=60), cx, cy)
    # straight fringe
    paste(c, rrect(400, 120, 50, M_HAIR, bevel=30, spec=0.4), cx, cy - 150)
    for k in range(-2, 3):
        paste(c, ellipse(80, 30, M_HAIR_D, bevel=8, spec=0.3), cx + k * 75, cy - 100)
    mia_face(c, cx, cy, face)
    paste(c, ellipse(40, 30, (220, 150, 120), bevel=12, spec=0.5), cx, cy + 50)
    # freckles
    for side in (-1, 1):
        for dx, dy in ((0, 0), (22, 14), (-18, 16)):
            paste(c, ellipse(10, 10, (200, 120, 80)), cx + side * (125 + dx), cy + 20 + dy)
    return c


@lru_cache(maxsize=32)
def mia_body(arms=(8, 8)):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(90, 190, 36, PANTS, bevel=22), cx + side * 60, 610)
        paste(c, rrect(140, 72, 34, SHOES, bevel=20, spec=0.8), cx + side * 68, 720)
    la, ra = arms
    ls_, _ = arm_sprite(200, 88, SWEAT_D, -la, M_SKIN, 48)
    rs_, _ = arm_sprite(200, 88, SWEAT_D, ra, M_SKIN, 48)
    paste(c, ls_, cx - 155, 330)
    paste(c, rs_, cx + 155, 330)
    paste(c, rrect(330, 330, 90, SWEAT, bevel=60, spec=0.5), cx, 430)
    paste(c, rrect(330, 40, 20, SWEAT_D, bevel=12), cx, 580)
    # moon patch
    m = custom(110, 110, lambda d, s: (d.ellipse([0, 0, 110 * s, 110 * s], fill=255), d.ellipse([35 * s, -10 * s, 140 * s, 95 * s], fill=0)), MOONY, bevel=18, spec=0.8)
    paste(c, m, cx - 10, 420)
    return c


def mia(face='happy', arms=(8, 8), tilt=0.0):
    body = mia_body(tuple(int(a) for a in arms))
    head = mia_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1440
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 - 20)
    return c  # head centre ~860 above feet


M_HEAD = 860


@lru_cache(maxsize=32)
def fluff(mood='happy'):
    """Fluff: round cloud of white wool, dark little face, tiny hooves, pink bow."""
    W, H = 640, 600
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 300
    for dx in (-120, -45, 45, 120):
        paste(c, rrect(46, 120, 20, SHEEP_F, bevel=14), cx + dx, 530)
        paste(c, rrect(54, 34, 14, (50, 45, 60), bevel=10, spec=0.7), cx + dx, 585)
    rnd = random.Random(4)
    for k in range(11):
        a = k / 11 * 2 * math.pi
        paste(c, ellipse(190, 170, WOOL_D, bevel=50, spec=0.3), cx + 190 * math.cos(a), cy + 20 + 150 * math.sin(a))
    paste(c, ellipse(480, 420, WOOL, bevel=90, spec=0.35, amb=0.7), cx, cy + 20)
    for k in range(7):
        a = k / 7 * 2 * math.pi + 0.3
        paste(c, ellipse(150, 130, WOOL, bevel=40, spec=0.35, amb=0.7), cx + 170 * math.cos(a), cy + 20 + 130 * math.sin(a))
    # face
    fy = cy + 40
    for side in (-1, 1):
        paste(c, ellipse(110, 60, SHEEP_F, angle=side * -25, bevel=18), cx + side * 140, fy - 60)
    paste(c, ellipse(240, 270, SHEEP_F, bevel=50, spec=0.45), cx, fy)
    for k in (-60, 0, 60):
        paste(c, ellipse(90, 80, WOOL, bevel=24, spec=0.3, amb=0.7), cx + k, fy - 140)
    ey = fy - 20
    if mood in ('sleep', 'cheer'):
        (sleepy_eyes if mood == 'sleep' else closed_eyes)(c, cx, ey, 48, w=56, col=(255, 255, 255), thick=9)
    else:
        big = 1.3 if mood in ('scared', 'shock') else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(70 * big), int(76 * big), (255, 255, 255), bevel=14, spec=0.6), cx + side * 50, ey)
            paste(c, ellipse(int(40 * big), int(46 * big), (25, 20, 30), bevel=8, spec=1.0, shin=60), cx + side * 50 + 3, ey + 6)
            glint(c, cx + side * 50 - 5, ey - 5, 7)
    for side in (-1, 1):
        paste(c, custom(40, 22, lambda d, s: d.ellipse([0, 0, 40 * s, 22 * s], fill=150), (255, 130, 150), flat_=True), cx + side * 75, fy + 45)
    my = fy + 80
    if mood in ('happy', 'cheer'):
        paste(c, custom(80, 40, lambda d, s: d.chord([0, -40 * s, 80 * s, 40 * s], 0, 180, fill=255), (40, 20, 30), flat_=True), cx, my)
    elif mood == 'sleep':
        paste(c, ellipse(30, 26, (40, 20, 30), bevel=6), cx, my)
    elif mood in ('scared', 'shock'):
        paste(c, ellipse(46, 54, (40, 20, 30), bevel=10), cx, my + 6)
    else:
        paste(c, custom(60, 26, lambda d, s: d.arc([0, 0, 60 * s, 44 * s], 200, 340, fill=255, width=int(8 * s)), (40, 20, 30), flat_=True), cx, my)
    # pink bow on top
    for side in (-1, 1):
        paste(c, poly([(0, 0), (90, 40), (0, 80)], (255, 110, 160), bevel=14, spec=0.6)[0] if side > 0 else
              poly([(90, 0), (0, 40), (90, 80)], (255, 110, 160), bevel=14, spec=0.6)[0], cx + side * 55, cy - 170)
    paste(c, ellipse(44, 44, (255, 80, 140), bevel=12, spec=0.8), cx, cy - 170)
    return c


@lru_cache(maxsize=8)
def alarm_clock(size=1.0, music=False, stuffed=False, hammer=0):
    """Big brass twin-bell alarm clock. hammer -1/0/1 tilts the striker."""
    W, H = 900, 1000
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 560
    for side in (-1, 1):
        paste(c, rrect(50, 160, 20, BRASS_D, angle=side * 30, bevel=12), cx + side * 230, cy + 360)
    for side in (-1, 1):
        paste(c, rrect(40, 120, 16, BRASS_D, angle=side * 30, bevel=10), cx + side * 180, cy - 330)
        paste(c, ellipse(220, 180, BRASS, angle=side * -20, bevel=50, spec=0.8), cx + side * 210, cy - 400)
        if stuffed:
            paste(c, ellipse(170, 130, WOOL, bevel=40, spec=0.3, amb=0.75), cx + side * 210, cy - 380)
    paste(c, rrect(30, 120, 14, (120, 120, 130), angle=hammer * 25, bevel=8), cx, cy - 400)
    paste(c, ellipse(70, 50, (90, 90, 100), bevel=14, spec=0.8), cx + hammer * 30, cy - 455)
    paste(c, ellipse(720, 720, BRASS_D, bevel=110, spec=0.7), cx, cy)
    face_col = (255, 245, 220) if not music else (255, 225, 240)
    paste(c, ellipse(600, 600, face_col, bevel=40, spec=0.3, amb=0.8), cx, cy)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        paste(c, ellipse(34, 34, (60, 50, 60), bevel=8, spec=0.6), cx + 245 * math.sin(a), cy - 245 * math.cos(a))
    paste(c, rrect(28, 200, 14, (50, 40, 50), angle=0, bevel=8), cx, cy - 90)
    paste(c, rrect(28, 150, 14, (50, 40, 50), angle=-60, bevel=8), cx + 60, cy + 30)
    paste(c, ellipse(50, 50, (230, 70, 70), bevel=12, spec=0.9), cx, cy)
    if music:
        f = ImageFont.truetype(FONT, 150)
        m = Image.new('L', (200, 200), 0)
        ImageDraw.Draw(m).text((40, 0), '♪', font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 170), fill=255)
        paste(c, shade(m, (140, 90, 230), bevel=12, spec=0.8), cx - 120, cy + 120)
    if size != 1.0:
        c = c.resize((int(W * size), int(H * size)), Image.LANCZOS)
    return c


@lru_cache(maxsize=32)
def clang(face='grin', arms='down', clock=True, stuffed=False, hammer=0, music=False):
    """Mister Clang: tall, thin, green tailcoat, pointy grey hair, a giant alarm clock strapped to his back."""
    W, H = 1600, 2600
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    top = 300
    if clock:
        put_clock = alarm_clock(1.25, music, stuffed, hammer)
        paste(c, put_clock, cx + 40, top + 650)
    for side in (-1, 1):
        paste(c, rrect(90, 700, 40, (50, 45, 70), bevel=26), cx + side * 70, top + 1860)
        paste(c, rrect(220, 90, 40, (40, 30, 35), bevel=24, spec=0.7), cx + side * 100, top + 2230)
    if arms == 'up':
        for side in (-1, 1):
            a_, _ = arm_sprite(480, 100, C_COAT_D, side * 155, C_SKIN, 75)
            paste(c, a_, cx + side * 220, top + 700)
    coat, off = poly([(cx - 200, top + 560), (cx + 200, top + 560), (cx + 270, top + 1620), (cx - 270, top + 1620)], C_COAT, bevel=60, spec=0.5)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    for side in (-1, 1):
        paste(c, rrect(36, 700, 16, BRASS_D, angle=side * -6, bevel=10, spec=0.6), cx + side * 150, top + 900)  # straps
    paste(c, ellipse(110, 110, (230, 70, 70), bevel=24, spec=0.8), cx, top + 640)  # bow tie knot
    for side in (-1, 1):
        paste(c, poly([(0, 0), (120, 50), (0, 100)], (230, 70, 70), bevel=16, spec=0.7)[0] if side > 0 else poly([(120, 0), (0, 50), (120, 100)], (230, 70, 70), bevel=16, spec=0.7)[0], cx + side * 95, top + 640)
    if arms in ('down', 'hug'):
        for side in (-1, 1):
            a_, _ = arm_sprite(600, 100, C_COAT_D, side * (18 if arms == 'down' else 60), C_SKIN, 72)
            paste(c, a_, cx + side * 230, top + 620)
    hy = top + 320
    paste(c, rrect(120, 160, 40, C_SKIN, bevel=30), cx, top + 500)
    # spiky grey hair
    for k in range(-3, 4):
        paste(c, poly([(0, 220), (60, 0), (120, 220)], (200, 200, 215), bevel=20, spec=0.4)[0], cx + k * 70, hy - 210 - 20 * (3 - abs(k)))
    paste(c, rrect(360, 430, 150, C_SKIN, bevel=80), cx, hy)
    for side in (-1, 1):
        paste(c, ellipse(70, 100, C_SKIN), cx + side * 180, hy + 10)
    ey = hy - 50
    if face in ('sleep',):
        sleepy_eyes(c, cx, ey, 75, w=66, thick=11)
    elif face in ('yawn', 'smile', 'laugh'):
        closed_eyes(c, cx, ey, 75, w=64, thick=11)
    else:
        big = 1.35 if face == 'shock' else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(54 * big), int(60 * big), (25, 22, 28), bevel=10, spec=0.9, shin=60), cx + side * 75, ey)
            glint(c, cx + side * 75 - 9, ey - 12, 8)
        # dark rings: he never sleeps
        for side in (-1, 1):
            paste(c, custom(90, 30, lambda d, s: d.arc([0, -20 * s, 90 * s, 30 * s], 20, 160, fill=255, width=int(8 * s)), (170, 120, 160), flat_=True), cx + side * 75, ey + 48)
    if face in ('sad', 'soft'):
        for side in (-1, 1):
            paste(c, ellipse(26, 44, (120, 180, 255), spec=1.0), cx + side * 80, ey + 70)
    bang = {'grin': 24, 'grump': 26, 'sad': -20, 'soft': -18, 'shock': -14, 'yawn': -6, 'sleep': -4, 'smile': -10, 'laugh': -10}.get(face, 0)
    for side in (-1, 1):
        paste(c, rrect(130, 36, 16, (200, 200, 215), angle=side * bang, bevel=10), cx + side * 78, ey - 75)
    paste(c, ellipse(70, 120, (225, 160, 135), bevel=24, spec=0.6), cx, hy + 40)
    my = hy + 150
    if face == 'yawn':
        yawn_mouth(c, cx, my + 10, 160, 200)
    elif face in ('grin',):
        paste(c, custom(200, 90, lambda d, s: d.chord([0, -90 * s, 200 * s, 90 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 10)
        paste(c, rrect(170, 24, 8, (255, 255, 255), bevel=4), cx, my - 18)
    elif face in ('smile', 'laugh'):
        paste(c, custom(150, 70, lambda d, s: d.chord([0, -70 * s, 150 * s, 70 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 10)
    elif face == 'shock':
        paste(c, ellipse(80, 90, MOUTH, bevel=12), cx, my + 10)
    elif face == 'sleep':
        paste(c, ellipse(50, 40, MOUTH, bevel=10), cx, my + 10)
    elif face in ('sad', 'soft'):
        paste(c, custom(110, 40, lambda d, s: d.arc([0, 0, 110 * s, 70 * s], 200, 340, fill=255, width=int(11 * s)), MOUTH, flat_=True), cx, my + 20)
    else:
        paste(c, custom(120, 40, lambda d, s: d.arc([0, 0, 120 * s, 70 * s], 200, 340, fill=255, width=int(11 * s)), MOUTH, flat_=True), cx, my + 20)
    return c  # feet at bottom; head centre ~ 2280 above feet


C_HEAD = 2280


@lru_cache(maxsize=32)
def adult(kind='teacher', asleep=False, face='happy', boxers=False):
    """Generic townsfolk: teacher, cook, mayor, baker, mom."""
    cfg = {
        'teacher': ((240, 200, 170), (90, 60, 50), (200, 90, 120), None),
        'cook': ((210, 150, 110), (40, 30, 30), (250, 250, 250), 'chef'),
        'mayor': ((245, 205, 175), (170, 170, 180), (60, 70, 150), 'top'),
        'baker': ((190, 130, 95), (60, 40, 30), (255, 200, 120), 'chef'),
        'mom': ((255, 214, 170), (230, 180, 60), (120, 200, 160), None),
        'dad': ((236, 178, 138), (214, 156, 74), (90, 150, 220), None),
        'grandma': ((245, 205, 180), (225, 225, 235), (190, 120, 200), 'bun'),
        'driver': ((226, 168, 132), (92, 72, 64), (52, 76, 132), 'bald'),
        'mayorb': ((245, 205, 175), (170, 170, 180), (60, 70, 150), None),
        'librarian': ((200, 140, 100), (50, 35, 30), (90, 160, 200), 'bun'),
    }[kind]
    skin, hair, shirt, hat = cfg
    W, H = 700, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(90, 380, 36, (60, 60, 90), bevel=22), cx + side * 65, 1290)
        paste(c, rrect(150, 60, 26, (40, 30, 35), bevel=16, spec=0.7), cx + side * 75, 1470)
    if boxers:
        for side in (-1, 1):
            paste(c, rrect(96, 300, 40, skin, bevel=24), cx + side * 65, 1310)
            paste(c, rrect(104, 110, 26, (250, 250, 250), bevel=14), cx + side * 65, 1405)
            paste(c, rrect(106, 18, 8, (235, 70, 80), bevel=5), cx + side * 65, 1372)
            paste(c, rrect(150, 60, 26, (40, 30, 35), bevel=16, spec=0.7), cx + side * 75, 1470)
            paste(c, rrect(190, 210, 40, (250, 250, 255), angle=-side * 4, bevel=26, spec=0.4), cx + side * 88, 1190)
        for (hx_, hy_) in ((-120, 1180), (-50, 1240), (50, 1180), (125, 1240), (0, 1130)):
            for q_ in (-1, 1):
                paste(c, ellipse(30, 30, (235, 60, 90), bevel=6), cx + hx_ + q_ * 11, hy_)
            paste(c, poly([(0, 0), (46, 0), (23, 32)], (235, 60, 90), bevel=5)[0], cx + hx_, hy_ + 17)
    for side in (-1, 1):
        a_, _ = arm_sprite(360, 90, tuple(int(v * 0.85) for v in shirt), side * 15, skin, 55)
        paste(c, a_, cx + side * 190, 720)
    paste(c, rrect(380, 520, 110, shirt, bevel=60, spec=0.4), cx, 900)
    if kind in ('mayor', 'mayorb'):
        paste(c, rrect(60, 560, 20, (230, 60, 60), angle=-30, bevel=14), cx, 880)
    if kind in ('cook', 'baker'):
        paste(c, rrect(280, 380, 40, (255, 255, 255) if kind == 'baker' else (230, 230, 240), bevel=30), cx, 970)
    paste(c, rrect(110, 120, 40, skin, bevel=24), cx, 640)
    hy = 430
    if hat != 'bald':
        paste(c, rrect(380, 260, 50, hair, bevel=30), cx, hy - 90)
    else:
        for side in (-1, 1):
            paste(c, ellipse(70, 150, hair, bevel=20, spec=0.3), cx + side * 168, hy + 10)
    paste(c, rrect(340, 360, 130, skin, bevel=70), cx, hy)
    if hat != 'bald':
        paste(c, rrect(360, 110, 50, hair, bevel=30, spec=0.4), cx, hy - 160)
    else:
        paste(c, poly([(0, 0), (74, 0), (54, 170), (37, 200), (20, 170)], (230, 70, 70), bevel=12)[0], cx, 790)
        paste(c, ellipse(60, 60, (250, 210, 80), bevel=12, spec=1.0), cx + 110, 800)
    ey = hy - 20
    if asleep:
        sleepy_eyes(c, cx, ey, 70, w=60, thick=10)
        paste(c, ellipse(46, 40, MOUTH, bevel=10), cx, hy + 100)
    elif face == 'blank':
        for side in (-1, 1):
            paste(c, ellipse(86, 92, (255, 255, 255), bevel=12, spec=0.3), cx + side * 70, ey)
            paste(c, ellipse(26, 30, (28, 22, 30), bevel=5, spec=0.9), cx + side * 70 + side * 16, ey - 10 + side * 8)
        paste(c, rrect(56, 14, 7, MOUTH, angle=8, bevel=3, spec=0.1), cx, hy + 100)
    elif face in ('laugh', 'gum'):
        closed_eyes(c, cx, ey, 70, w=62, thick=10)
        if face == 'laugh':
            paste(c, custom(130, 76, lambda d, s: d.chord([0, -76 * s, 130 * s, 76 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, hy + 98)
        else:
            paste(c, custom(110, 55, lambda d, s: d.chord([0, -55 * s, 110 * s, 55 * s], 0, 180, fill=255), (235, 130, 145), flat_=True), cx, hy + 95)
    else:
        big = 1.3 if face == 'shock' else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(46 * big), int(56 * big), (28, 22, 30), bevel=8, spec=0.9, shin=60), cx + side * 70, ey)
            glint(c, cx + side * 70 - 8, ey - 12, 8)
        if face == 'shock':
            paste(c, ellipse(60, 70, MOUTH, bevel=10), cx, hy + 100)
        elif face == 'grump':
            paste(c, custom(100, 36, lambda d, s: d.arc([0, 0, 100 * s, 64 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, hy + 105)
            for side in (-1, 1):
                paste(c, custom(70, 26, lambda d, s: d.arc([0, -18 * s, 70 * s, 26 * s], 20, 160, fill=255, width=int(7 * s)), (160, 110, 150), flat_=True), cx + side * 70, ey + 45)
                paste(c, rrect(64, 16, 8, hair, angle=side * 18, bevel=4), cx + side * 70, ey - 55)
        elif face in ('cry', 'sad'):
            for side in (-1, 1):
                paste(c, rrect(64, 15, 7, hair, angle=-side * 20, bevel=4), cx + side * 70, ey - 56)
                for q_, yy in ((34, 58), (26, 104)) if face == 'cry' else ((22, 54),):
                    paste(c, ellipse(q_, int(q_ * 1.5), (120, 190, 255), bevel=6, spec=1.0), cx + side * 84, ey + yy)
            if face == 'cry':
                paste(c, custom(96, 50, lambda d, s: d.chord([0, -50 * s, 96 * s, 50 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, hy + 100)
            else:
                paste(c, custom(90, 34, lambda d, s: d.arc([0, 0, 90 * s, 60 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, hy + 108)
        elif face == 'sing':
            paste(c, ellipse(60, 50, MOUTH, bevel=10), cx, hy + 100)
        else:
            paste(c, custom(110, 55, lambda d, s: d.chord([0, -55 * s, 110 * s, 55 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, hy + 95)
    for side in (-1, 1):
        paste(c, custom(60, 34, lambda dd, s: dd.ellipse([0, 0, 60 * s - 1, 34 * s - 1], fill=110), (255, 120, 130), flat_=True), cx + side * 115, hy + 50)
    if kind in ('mayor', 'mayorb', 'driver'):
        for side in (-1, 1):
            paste(c, ellipse(130, 50, hair, angle=side * 12, bevel=16), cx + side * 60, hy + 65)
    if hat == 'chef':
        paste(c, rrect(300, 90, 30, (250, 250, 250), bevel=20), cx, hy - 200)
        for dx in (-90, 0, 90):
            paste(c, ellipse(170, 170, (252, 252, 252), bevel=40, spec=0.3, amb=0.8), cx + dx, hy - 290)
    elif hat == 'bun':
        paste(c, ellipse(200, 170, hair, bevel=50, spec=0.4), cx, hy - 250)
        for side in (-1, 1):
            d_ = custom(90, 70, lambda d, s: d.ellipse([4 * s, 4 * s, 86 * s, 66 * s], outline=255, width=int(8 * s)), (60, 50, 60), flat_=True)
            paste(c, d_, cx + side * 70, hy - 20)
    elif hat == 'top':
        paste(c, rrect(260, 260, 30, (40, 35, 50), bevel=30, spec=0.6), cx, hy - 320)
        paste(c, rrect(380, 50, 25, (40, 35, 50), bevel=20, spec=0.6), cx, hy - 190)
        paste(c, rrect(260, 40, 10, (230, 60, 60), bevel=8), cx, hy - 230)
    return c  # head centre ~1070 above feet


A_HEAD = 1070


@lru_cache(maxsize=16)
def skid(i, asleep=False, sad=False):
    skins = [(243, 190, 140), (190, 130, 90), (255, 214, 170), (140, 95, 60)]
    hairs = [(230, 180, 60), (30, 25, 25), (180, 80, 40), (60, 40, 30)]
    shirts = [(255, 110, 120), (255, 190, 60), (150, 110, 255), (90, 200, 120)]
    c = Image.new('RGBA', (500, 900), (0, 0, 0, 0))
    cx = 250
    for side in (-1, 1):
        paste(c, rrect(70, 160, 30, (60, 70, 120), bevel=18), cx + side * 50, 780)
    paste(c, rrect(280, 300, 70, shirts[i], bevel=50), cx, 580)
    paste(c, rrect(320, 290, 100, skins[i], bevel=50), cx, 280)
    paste(c, rrect(340, 110, 50, hairs[i], bevel=24), cx, 150)
    if asleep:
        sleepy_eyes(c, cx, 280, 70, w=56, thick=9)
        paste(c, ellipse(40, 34, MOUTH, bevel=8), cx, 370)
    else:
        for side in (-1, 1):
            paste(c, ellipse(50, 64, (28, 22, 30), bevel=8, spec=0.9, shin=60), cx + side * 70, 280)
            glint(c, cx + side * 70 - 9, 266, 9)
        if sad:
            paste(c, custom(90, 34, lambda d, s: d.arc([0, 0, 90 * s, 60 * s], 200, 340, fill=255, width=int(9 * s)), MOUTH, flat_=True), cx, 375)
            for side in (-1, 1):
                paste(c, ellipse(22, 34, (120, 180, 255), spec=1.0), cx + side * 70, 340)
        else:
            paste(c, custom(110, 60, lambda d, s: d.chord([0, -60 * s, 110 * s, 60 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, 370)
    return c


@lru_cache(maxsize=8)
def dog(asleep=False, howl=False):
    W, H = 700, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    col, col_d = (215, 160, 100), (180, 125, 75)
    for dx in (-170, -90, 110, 190):
        paste(c, rrect(56, 150, 24, col_d, bevel=14), 330 + dx, 430)
    paste(c, rrect(130, 40, 20, col_d, angle=-40 if not asleep else 10, bevel=12), 110, 250)
    paste(c, rrect(440, 230, 110, col, bevel=60, spec=0.4), 330, 320)
    hx, hy = 530, 200 if not howl else 170
    paste(c, ellipse(260, 230, col, bevel=60, spec=0.4), hx, hy)
    paste(c, ellipse(150, 110, (240, 210, 170), bevel=30), hx + 70, hy + 50)
    paste(c, ellipse(60, 46, (40, 30, 30), bevel=12, spec=0.9), hx + 130, hy + 20)
    for side in (-1, 1):
        paste(c, ellipse(80, 150, (130, 85, 55), angle=side * 15, bevel=20), hx + side * 100, hy + 10)
    if asleep:
        sleepy_eyes(c, hx + 20, hy - 20, 40, w=46, thick=8)
    else:
        for side in (-1, 1):
            paste(c, ellipse(36, 42, (25, 20, 30), bevel=8, spec=1.0), hx + 20 + side * 40, hy - 25)
            glint(c, hx + 14 + side * 40, hy - 33, 6)
    if howl:
        paste(c, ellipse(60, 60, MOUTH, bevel=10), hx + 90, hy + 85)
    else:
        paste(c, ellipse(50, 30, (255, 120, 140), bevel=10), hx + 80, hy + 105)
    return c


@lru_cache(maxsize=4)
def zzz_spr(size=110, col=(170, 200, 255)):
    f = ImageFont.truetype(FONT, size)
    m = Image.new('L', (int(size * 1.0), int(size * 1.3)), 0)
    ImageDraw.Draw(m).text((int(size * 0.1), 0), 'z', font=f, fill=255)
    return shade(m, col, bevel=max(6, size // 10), spec=0.8)


@lru_cache(maxsize=2)
def moon_spr(wink=False):
    W, H = 520, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(460, 460, (255, 240, 170), bevel=80, spec=0.4, amb=0.85), W // 2, H // 2)
    for (x, y, r) in ((180, 180, 60), (330, 320, 40), (200, 360, 30)):
        paste(c, ellipse(r, r, (240, 220, 140), bevel=10), x, y)
    ey = 230
    paste(c, ellipse(36, 44, (90, 80, 60), bevel=8), 330, ey)
    if wink:
        e = custom(60, 30, lambda d, s: d.arc([4 * s, -26 * s, 56 * s, 26 * s], 20, 160, fill=255, width=int(8 * s)), (90, 80, 60), flat_=True)
        paste(c, e, 190, ey)
    else:
        paste(c, ellipse(36, 44, (90, 80, 60), bevel=8), 190, ey)
    paste(c, custom(90, 40, lambda d, s: d.chord([0, -40 * s, 90 * s, 40 * s], 0, 180, fill=255), (140, 100, 70), flat_=True), 260, 320)
    return c


@lru_cache(maxsize=2)
def soup_pot(front=False):
    W, H = 600, 420
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not front:
        paste(c, ellipse(480, 110, (240, 170, 70), bevel=20, spec=0.5), W // 2, 110)
        for x in (220, 320, 380):
            paste(c, ellipse(50, 30, (120, 200, 90), bevel=8, spec=0.5), x, 105)
        return c
    paste(c, rrect(520, 300, 60, (190, 195, 210), bevel=40, spec=0.9), W // 2, 260)
    for side in (-1, 1):
        paste(c, rrect(70, 40, 18, (120, 120, 140), bevel=10, spec=0.8), W // 2 + side * 290, 180)
    return c


@lru_cache(maxsize=2)
def board():
    W, H = 900, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(900, 620, 30, (150, 100, 60), bevel=20), W // 2, H // 2)
    paste(c, rrect(830, 550, 20, (50, 95, 75), bevel=14, spec=0.1, amb=0.7), W // 2, H // 2)
    f = ImageFont.truetype(FONT, 120)
    m = Image.new('L', (700, 200), 0)
    ImageDraw.Draw(m).text((20, 20), '2 + 2 =', font=f, fill=255)
    paste(c, flat(m, (240, 240, 230)), W // 2, 230)
    return c


@lru_cache(maxsize=2)
def bed(front=False):
    W, H = 1300, 700
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not front:
        paste(c, rrect(160, 600, 40, (150, 100, 70), bevel=30), 100, 360)
        paste(c, rrect(160, 420, 40, (150, 100, 70), bevel=30), 1200, 450)
        paste(c, rrect(1150, 120, 40, (250, 250, 255), bevel=30), 650, 470)
        paste(c, rrect(300, 160, 70, (255, 255, 255), bevel=40, spec=0.3), 300, 380)
        return c
    paste(c, rrect(980, 200, 70, (120, 150, 230), bevel=40, spec=0.3), 700, 520)
    for k in range(4):
        paste(c, rrect(120, 200, 20, (255, 200, 90), bevel=10), 380 + k * 220, 520)
    paste(c, rrect(1150, 90, 30, (150, 100, 70), bevel=20), 650, 650)
    return c


@lru_cache(maxsize=2)
def trumpet():
    W, H = 520, 260
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(330, 46, 22, BRASS, bevel=14, spec=0.9), 230, 130)
    paste(c, poly([(0, 60), (140, 0), (140, 260), (0, 200)], BRASS, bevel=30, spec=0.9)[0], 450, 130)
    for k in range(3):
        paste(c, rrect(26, 70, 12, BRASS_D, bevel=8), 170 + k * 50, 90)
    return c


@lru_cache(maxsize=2)
def pillow(col=(255, 230, 240)):
    return rrect(360, 200, 90, col, bevel=50, spec=0.3, amb=0.7)
