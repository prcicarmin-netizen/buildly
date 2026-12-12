"""Shrink story cast: Lucy (hero), Puff (hedgehog), Mister Grumble (tall villain with a horn), props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw
from toy import *
from chars import arm_sprite, milo_face

L_SKIN = (250, 205, 165)
L_HAIR = (120, 60, 35)
HOODIE = (255, 196, 40)
HOODIE_D = (235, 160, 20)
PANTS = (70, 110, 200)
SHOES = (240, 80, 110)
P_SPINE = (140, 90, 60)
P_SPINE_D = (110, 70, 48)
P_FACE = (250, 220, 180)
G_COAT = (60, 110, 90)
G_COAT_D = (40, 80, 66)
G_SKIN = (235, 190, 160)
BRASS = (240, 190, 60)
ANGRY_RED = (230, 70, 60)


def closed_eyes(c, cx, cy, ex, w=66, col=(30, 20, 25), thick=10):
    for side in (-1, 1):
        e = custom(w, int(w * 0.55), lambda d, s: d.arc([4 * s, -int(w * 0.5) * s, (w - 4) * s, (w * 0.45) * s], 20, 160, fill=255, width=int(thick * s)), col, flat_=True)
        paste(c, e, cx + side * ex, cy)


def lucy_face(c, cx, cy, face):
    if face == 'angry':
        for side in (-1, 1):
            paste(c, rrect(80, 22, 10, L_HAIR, angle=-side * 24, bevel=4), cx + side * 80, cy - 85)
            paste(c, ellipse(56, 62, (28, 22, 30), bevel=10, spec=0.9, shin=60), cx + side * 82, cy - 15)
            glint(c, cx + side * 82 - 10, cy - 28, 9)
            paste(c, custom(80, 46, lambda dd, s: dd.ellipse([0, 0, 80 * s - 1, 46 * s - 1], fill=200), (255, 70, 70), flat_=True), cx + side * 135, cy + 55)
        m = custom(120, 50, lambda d, s: d.arc([0, 0, 120 * s, 90 * s], 200, 340, fill=255, width=int(12 * s)), (90, 30, 40), flat_=True)
        paste(c, m, cx, cy + 120)
    elif face == 'calm':
        for side in (-1, 1):
            paste(c, rrect(70, 20, 10, L_HAIR, angle=side * 8, bevel=4), cx + side * 82, cy - 92)
            paste(c, custom(70, 40, lambda dd, s: dd.ellipse([0, 0, 70 * s - 1, 40 * s - 1], fill=120), (255, 120, 130), flat_=True), cx + side * 135, cy + 55)
        closed_eyes(c, cx, cy - 10, 82)
        paste(c, ellipse(56, 56, (90, 30, 40), bevel=10, spec=0.2), cx, cy + 118)
    elif face == 'sad':
        milo_face(c, cx, cy, 'nervous' if False else 'sad')
        m = custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (90, 30, 40), flat_=True)
        paste(c, m, cx, cy + 120)
    else:
        milo_face(c, cx, cy, face)


@lru_cache(maxsize=32)
def lucy_head(face='happy', hood=False):
    W, H = 600, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 340
    if hood:
        paste(c, ellipse(500, 470, HOODIE_D, bevel=80, spec=0.4), cx, cy - 20)
    else:
        # two pigtails with bobbles
        for side in (-1, 1):
            paste(c, ellipse(130, 190, L_HAIR, angle=side * 30, bevel=40, spec=0.5), cx + side * 235, cy + 30)
            paste(c, ellipse(50, 50, (90, 200, 255), bevel=14, spec=0.9), cx + side * 205, cy - 50)
    for side in (-1, 1):
        paste(c, ellipse(70, 90, L_SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, L_SKIN, bevel=60), cx, cy)
    if not hood:
        paste(c, rrect(420, 140, 70, L_HAIR, bevel=34, spec=0.5), cx, cy - 150)
        for (dx, w_, a) in [(-110, 170, 18), (0, 160, 0), (110, 170, -18)]:
            paste(c, rrect(w_, 90, 40, L_HAIR, angle=a, bevel=24, spec=0.5), cx + dx, cy - 100)
    else:
        paste(c, rrect(380, 90, 40, L_HAIR, bevel=24, spec=0.5), cx, cy - 140)
    lucy_face(c, cx, cy, face)
    paste(c, ellipse(44, 34, (235, 160, 130), bevel=12, spec=0.5), cx, cy + 50)
    return c


@lru_cache(maxsize=32)
def lucy_body(arms=(8, 8), hug=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(86, 170, 34, PANTS, bevel=22), cx + side * 58, 615)
        paste(c, rrect(130, 72, 34, SHOES, bevel=20, spec=0.8), cx + side * 66, 720)
        paste(c, rrect(120, 18, 9, (250, 250, 250), bevel=4), cx + side * 66, 750)
    la, ra = arms
    if not hug:
        ls_, _ = arm_sprite(200, 88, HOODIE, -la, L_SKIN, 50)
        rs_, _ = arm_sprite(200, 88, HOODIE, ra, L_SKIN, 50)
        paste(c, ls_, cx - 160, 330)
        paste(c, rs_, cx + 160, 330)
    paste(c, rrect(330, 330, 90, HOODIE, bevel=60, spec=0.5), cx, 420)
    paste(c, rrect(200, 80, 30, HOODIE_D, bevel=20), cx, 480)  # pocket
    for side in (-1, 1):
        paste(c, rrect(14, 80, 7, (250, 250, 250), bevel=4), cx + side * 40, 320)
    if hug:
        for side in (-1, 1):
            hs, _ = arm_sprite(170, 88, HOODIE, -side * 62, L_SKIN, 50)
            paste(c, hs, cx + side * 150, 360)
    return c


def lucy(face='happy', arms=(8, 8), tilt=0.0, hug=False, hood=False):
    body = lucy_body(tuple(int(a) for a in arms), hug)
    head = lucy_head(face, hood)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 900, 1340
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 + 10)
    return c  # feet at bottom, head center ~ H-800


@lru_cache(maxsize=32)
def puff(mood='happy'):
    """Round hedgehog: spiky brown back, soft cream face, tiny feet."""
    W, H = 520, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 260
    rnd = random.Random(3)
    for k in range(15):
        a = math.radians(-180 + k * 12.8)
        x, y = cx + math.cos(a) * 165, cy + math.sin(a) * 140
        tip = poly([(0, 0), (70, 0), (35, -110)], P_SPINE_D if k % 2 else P_SPINE, bevel=12, spec=0.4)[0]
        tip = tip.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC, expand=True)
        paste(c, tip, x, y)
    for side in (-1, 1):
        paste(c, rrect(60, 40, 18, P_SPINE_D, bevel=10), cx + side * 70, cy + 160)
    paste(c, ellipse(360, 320, P_SPINE, bevel=70, spec=0.45), cx, cy)
    paste(c, ellipse(270, 230, P_FACE, bevel=50, spec=0.4), cx, cy + 35)
    for side in (-1, 1):
        paste(c, ellipse(60, 60, P_SPINE, bevel=16), cx + side * 120, cy - 120)
        paste(c, ellipse(30, 30, (250, 170, 160), bevel=8), cx + side * 120, cy - 118)
    ey = cy + 5
    if mood in ('calm', 'cheer'):
        closed_eyes(c, cx, ey, 55, w=52, thick=9)
    elif mood == 'angry':
        for side in (-1, 1):
            paste(c, ellipse(34, 40, (25, 20, 30), bevel=8, spec=1.0), cx + side * 55, ey)
            glint(c, cx + side * 55 - 7, ey - 9, 7)
            paste(c, rrect(54, 14, 7, P_SPINE_D, angle=-side * 25, bevel=4), cx + side * 55, ey - 40)
    else:
        big = 1.3 if mood in ('scared', 'sad') else 1.0
        for side in (-1, 1):
            ew, eh = int(40 * big), int(50 * big)
            paste(c, ellipse(ew, eh, (25, 20, 30), bevel=8, spec=1.0, shin=60), cx + side * 55, ey)
            glint(c, cx + side * 55 - ew * 0.2, ey - eh * 0.22, int(8 * big))
        if mood == 'sad':
            for side in (-1, 1):
                paste(c, ellipse(18, 28, (120, 180, 255), spec=1.0), cx + side * 58, ey + 45)
    for side in (-1, 1):
        paste(c, custom(44, 24, lambda d, s: d.ellipse([0, 0, 44 * s, 24 * s], fill=150), (255, 90, 110) if mood != 'angry' else (255, 40, 40), flat_=True), cx + side * 92, ey + 40)
    paste(c, ellipse(40, 30, (40, 30, 35), bevel=10, spec=0.9), cx, ey + 45)  # nose
    if mood in ('cheer', 'happy'):
        m = custom(70, 36, lambda d, s: d.chord([0, -36 * s, 70 * s, 36 * s], 0, 180, fill=255), (90, 30, 40), flat_=True)
        paste(c, m, cx, ey + 85)
    elif mood == 'calm':
        paste(c, ellipse(40, 40, (90, 30, 40), bevel=8), cx, ey + 88)  # 'ooo' breath
    elif mood in ('scared', 'angry', 'sad'):
        m = custom(60, 26, lambda d, s: d.arc([0, 0, 60 * s, 44 * s], 200, 340, fill=255, width=int(8 * s)), (90, 30, 40), flat_=True)
        paste(c, m, cx, ey + 85)
    return c


@lru_cache(maxsize=32)
def grumble(face='grump', horn=True, honk=False, red=0.0):
    """Mister Grumble: very tall, long green coat, tall striped hat, droopy eyebrows, bulb horn."""
    W, H = 1500, 2300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(90, 700, 40, (50, 45, 60), bevel=26), cx + side * 75, 1850)
        paste(c, rrect(200, 90, 40, (40, 35, 45), bevel=24, spec=0.7), cx + side * 100, 2230)
    coat, off = poly([(cx - 170, 520), (cx + 170, 520), (cx + 260, 1700), (cx - 260, 1700)], G_COAT, bevel=60, spec=0.5)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    for k in range(5):
        paste(c, ellipse(40, 40, BRASS, spec=0.9), cx, 640 + k * 200)
    la = 25
    ls_, _ = arm_sprite(600, 100, G_COAT_D, -la, G_SKIN, 70)
    paste(c, ls_, cx - 220, 560)
    if horn:
        rs_, (hx, hy) = arm_sprite(380, 100, G_COAT_D, 105, G_SKIN, 58)
        paste(c, rs_, cx + 210, 560)
        hxx, hyy = cx + 210 + hx, 560 + hy
        # bulb horn: red bulb + brass trumpet pointing outward
        paste(c, ellipse(150, 130 if not honk else 90, (230, 50, 60), bevel=40, spec=0.8), hxx + 10, hyy - 70)
        tr = custom(300, 180, lambda d, s: d.polygon([(0, 70 * s), (220 * s, 0), (300 * s, 0), (300 * s, 180 * s), (220 * s, 180 * s), (0, 110 * s)], fill=255), BRASS, bevel=30, spec=0.9)
        paste(c, tr, hxx + 160, hyy + 10)
    else:
        rs_, _ = arm_sprite(600, 100, G_COAT_D, 25, G_SKIN, 70)
        paste(c, rs_, cx + 220, 560)
    # neck + long face
    hy = 330
    paste(c, rrect(110, 140, 40, G_SKIN, bevel=30), cx, 470)
    skin = tuple(int(a * (1 - red) + b * red) for a, b in zip(G_SKIN, ANGRY_RED))
    paste(c, rrect(300, 380, 130, skin, bevel=70), cx, hy)
    for side in (-1, 1):
        paste(c, ellipse(60, 90, skin), cx + side * 155, hy + 10)
    # tall striped hat
    paste(c, ellipse(400, 70, (40, 35, 45), bevel=20, spec=0.7), cx, hy - 175)
    ey = hy - 20
    if face == 'smile':
        closed_eyes(c, cx, ey, 65, w=60, thick=10)
    else:
        big = 1.3 if face == 'shock' else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(48 * big), int(54 * big), (25, 22, 28), bevel=10, spec=0.9, shin=60), cx + side * 65, ey)
            glint(c, cx + side * 65 - 9, ey - 12, 8)
        if face == 'sad':
            paste(c, ellipse(24, 40, (120, 180, 255), spec=1.0), cx + 70, ey + 55)
    # bushy brows
    bang = {'grump': 22, 'angry': 30, 'sad': -18, 'smile': -8, 'shock': -12}.get(face, 0)
    for side in (-1, 1):
        paste(c, rrect(120, 40, 18, (70, 60, 70), angle=side * bang, bevel=12), cx + side * 68, ey - 65)
    # big round nose
    paste(c, ellipse(90, 80, (240, 150, 130), bevel=26, spec=0.6), cx, hy + 50)
    my = hy + 125
    if face in ('grump', 'angry', 'sad'):
        paste(c, custom(120, 44, lambda d, s: d.arc([0, 0, 120 * s, 80 * s], 200, 340, fill=255, width=int(12 * s)), (90, 30, 40), flat_=True), cx, my)
    elif face == 'grin':
        paste(c, custom(140, 70, lambda d, s: d.chord([0, -70 * s, 140 * s, 70 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, my)
        paste(c, rrect(110, 18, 8, (255, 255, 255), bevel=4), cx, my - 22)
    elif face == 'smile':
        paste(c, custom(120, 60, lambda d, s: d.chord([0, -60 * s, 120 * s, 60 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, my)
    elif face == 'shock':
        paste(c, ellipse(70, 80, (90, 30, 40), bevel=12), cx, my + 5)
    big = Image.new('RGBA', (W, H + 400), (0, 0, 0, 0))
    big.alpha_composite(c, (0, 400))
    paste(big, rrect(240, 360, 30, (40, 35, 45), bevel=40, spec=0.6), cx, 400 + hy - 360)
    paste(big, rrect(244, 50, 10, (200, 60, 70), bevel=10), cx, 400 + hy - 230)
    paste(big, ellipse(400, 70, (40, 35, 45), bevel=20, spec=0.7), cx, 400 + hy - 175)
    return big  # feet at bottom, head center 1970 above feet


G_HEAD = 1970   # head center above feet at s=1
G_HORN = (210 + 380 * math.sin(math.radians(125)) + 230, 1740 + 380 * math.cos(math.radians(125)) * -1)


@lru_cache(maxsize=4)
def dad(face='happy'):
    W, H = 600, 1200
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(80, 260, 30, (80, 80, 100), bevel=20), cx + side * 55, 1050)
    paste(c, rrect(340, 480, 90, (120, 170, 230), bevel=60), cx, 720)
    paste(c, rrect(310, 300, 100, (225, 175, 135), bevel=50), cx, 340)
    paste(c, rrect(320, 90, 40, (80, 50, 35), bevel=20), cx, 200)
    paste(c, rrect(200, 70, 30, (80, 50, 35), bevel=20), cx, 440)  # beard
    for side in (-1, 1):
        big = 1.3 if face == 'angry' else 1.0
        paste(c, ellipse(int(44 * big), int(54 * big), (30, 25, 30), spec=0.9, shin=60), cx + side * 66, 330)
        glint(c, cx + side * 66 - 8, 318, 8)
        if face == 'angry':
            paste(c, rrect(70, 18, 8, (80, 50, 35), angle=-side * 25, bevel=4), cx + side * 66, 280)
    if face == 'angry':
        paste(c, ellipse(70, 60, (90, 30, 40), bevel=12), cx, 420)
    else:
        paste(c, custom(90, 44, lambda d, s: d.chord([0, -44 * s, 90 * s, 44 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, 410)
    return c


@lru_cache(maxsize=2)
def couch():
    W, H = 1300, 700
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(1100, 360, 80, (200, 90, 110), bevel=60, spec=0.4), W // 2, 230)
    for x in (380, 920):
        paste(c, rrect(520, 200, 60, (225, 115, 135), bevel=50, spec=0.5), x, 470)
    for side in (-1, 1):
        paste(c, rrect(180, 440, 70, (190, 80, 100), bevel=50, spec=0.4), W // 2 + side * 560, 420)
    for side in (-1, 1):
        paste(c, rrect(50, 80, 14, (110, 70, 50), bevel=10), W // 2 + side * 520, 650)
    return c


@lru_cache(maxsize=2)
def remote():
    c = rrect(80, 200, 30, (50, 50, 60), bevel=16, spec=0.8)
    paste(c, ellipse(34, 34, (240, 60, 60), bevel=8, spec=0.9), 40, 50)
    for y in (100, 140):
        for x in (25, 55):
            paste(c, ellipse(20, 20, (200, 200, 210), bevel=5), x, y)
    return c


@lru_cache(maxsize=2)
def printer():
    W, H = 760, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(560, 120, 20, (250, 250, 250), bevel=10, spec=0.3), W // 2, 120)  # paper sticking out
    paste(c, rrect(700, 380, 60, (205, 210, 220), bevel=50, spec=0.6), W // 2, 330)
    paste(c, rrect(600, 70, 20, (90, 95, 110), bevel=14), W // 2, 230)
    paste(c, rrect(620, 110, 24, (235, 238, 245), bevel=20, spec=0.6), W // 2, 540)  # paper tray
    paste(c, ellipse(40, 40, (60, 220, 90), bevel=10, spec=1.0, amb=1.0), W // 2 + 270, 330)
    paste(c, ellipse(40, 40, (240, 70, 70), bevel=10, spec=1.0, amb=1.0), W // 2 + 210, 330)
    return c


@lru_cache(maxsize=2)
def pigeon(flap=0):
    W, H = 520, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 300
    for side in (-1, 1):
        paste(c, rrect(16, 80, 8, (240, 140, 90), bevel=4), cx + side * 40, cy + 170)
    paste(c, ellipse(150, 90, (130, 135, 160), angle=-30 + flap, bevel=24), cx - 150, cy - 10)
    paste(c, ellipse(300, 260, (160, 165, 185), bevel=60, spec=0.4), cx, cy + 20)
    paste(c, ellipse(200, 190, (120, 190, 170), bevel=40, spec=0.7), cx + 50, cy - 90)
    paste(c, ellipse(170, 170, (170, 175, 195), bevel=40, spec=0.4), cx + 80, cy - 160)
    paste(c, ellipse(40, 46, (25, 20, 30), bevel=8, spec=1.0), cx + 110, cy - 180)
    glint(c, cx + 103, cy - 190, 7)
    paste(c, poly([(0, 0), (60, 18), (0, 36)], (240, 180, 80), bevel=8)[0], cx + 185, cy - 150)
    return c


@lru_cache(maxsize=2)
def teacup():
    W, H = 500, 360
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(460, 70, (250, 250, 255), bevel=20, spec=0.6), W // 2, 320)
    cup = custom(340, 260, lambda d, s: d.chord([0, -260 * s, 340 * s, 260 * s], 0, 180, fill=255), (250, 250, 255), bevel=50, spec=0.7)
    paste(c, cup, W // 2, 175)
    paste(c, custom(120, 140, lambda d, s: d.arc([0, 0, 120 * s, 140 * s], 270, 90, fill=255, width=int(26 * s)), (250, 250, 255), bevel=10), W // 2 + 190, 140)
    paste(c, rrect(340, 26, 10, (120, 170, 255), bevel=6), W // 2, 85)
    return c


def teacup_front():
    """Only the front half of the cup, to put over a tiny person sitting inside."""
    W, H = 500, 360
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(460, 70, (250, 250, 255), bevel=20, spec=0.6), W // 2, 320)
    cup = custom(340, 200, lambda d, s: d.chord([0, -200 * s, 340 * s, 200 * s], 0, 180, fill=255), (250, 250, 255), bevel=50, spec=0.7)
    paste(c, cup, W // 2, 205)
    paste(c, rrect(340, 22, 10, (120, 170, 255), bevel=6), W // 2, 120)
    return c


@lru_cache(maxsize=2)
def speaker():
    c = Image.new('RGBA', (360, 520), (0, 0, 0, 0))
    paste(c, rrect(340, 500, 40, (60, 60, 75), bevel=30, spec=0.6), 180, 260)
    paste(c, ellipse(220, 220, (30, 30, 40), bevel=40, spec=0.7), 180, 330)
    paste(c, ellipse(90, 90, (90, 90, 110), bevel=20, spec=0.8), 180, 330)
    paste(c, ellipse(100, 100, (30, 30, 40), bevel=20, spec=0.7), 180, 120)
    return c


@lru_cache(maxsize=2)
def squashed_speaker():
    return transform(speaker(), 1.0, 1.25, 0.25)


@lru_cache(maxsize=2)
def bakery(roof=True):
    W, H = 900, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(720, 520, 40, (255, 230, 200), bevel=40, spec=0.3), W // 2, 620)
    paste(c, rrect(280, 300, 30, (150, 90, 60), bevel=24), W // 2, 720)
    for side in (-1, 1):
        paste(c, rrect(150, 150, 20, (150, 210, 255), bevel=16, spec=0.9), W // 2 + side * 230, 560)
    paste(c, rrect(600, 100, 30, (240, 120, 140), bevel=20), W // 2, 400)
    # croissant sign
    paste(c, ellipse(160, 70, (230, 160, 70), angle=-10, bevel=20, spec=0.6), W // 2, 400)
    if roof:
        r = bakery_roof()
        paste(c, r, W // 2, 250)
    return c


@lru_cache(maxsize=2)
def bakery_roof():
    r, _ = poly([(0, 260), (420, 0), (840, 260)], (200, 80, 90), bevel=40, spec=0.5)
    return r


@lru_cache(maxsize=2)
def hat():
    c = Image.new('RGBA', (420, 300), (0, 0, 0, 0))
    paste(c, ellipse(400, 80, (240, 110, 150), bevel=20, spec=0.6), 210, 250)
    paste(c, rrect(240, 220, 50, (240, 110, 150), bevel=40, spec=0.6), 210, 140)
    paste(c, rrect(244, 40, 10, (255, 230, 90), bevel=8), 210, 200)
    return c


@lru_cache(maxsize=2)
def bowl():
    W, H = 620, 360
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(560, 120, (250, 250, 240), bevel=20), W // 2, 110)
    rnd = random.Random(5)
    for k in range(26):
        paste(c, ellipse(50, 40, (240, 180, 80), bevel=12, spec=0.5), W // 2 + rnd.uniform(-230, 230), 100 + rnd.uniform(-30, 30))
    b = custom(580, 260, lambda d, s: d.chord([0, -260 * s, 580 * s, 260 * s], 0, 180, fill=255), (90, 170, 255), bevel=60, spec=0.8)
    paste(c, b, W // 2, 230)
    return c


def bowl_front():
    W, H = 620, 360
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    b = custom(580, 200, lambda d, s: d.chord([0, -200 * s, 580 * s, 200 * s], 0, 180, fill=255), (90, 170, 255), bevel=60, spec=0.8)
    paste(c, b, W // 2, 260)
    rnd = random.Random(6)
    for k in range(12):
        paste(c, ellipse(50, 40, (240, 180, 80), bevel=12, spec=0.5), W // 2 + rnd.uniform(-240, 240), 170 + rnd.uniform(-12, 12))
    return c


@lru_cache(maxsize=4)
def baby(face='angry'):
    W, H = 400, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, rrect(240, 200, 70, (170, 230, 200), bevel=40), cx, 360)
    paste(c, ellipse(300, 280, (250, 210, 175), bevel=60), cx, 170)
    paste(c, custom(60, 70, lambda d, s: d.arc([0, 0, 60 * s, 90 * s], 180, 330, fill=255, width=int(14 * s)), (150, 90, 50), bevel=6), cx + 10, 40)
    for side in (-1, 1):
        paste(c, ellipse(34, 40, (30, 25, 30), spec=0.9), cx + side * 60, 160)
        glint(c, cx + side * 60 - 6, 152, 6)
        if face == 'angry':
            paste(c, rrect(54, 14, 7, (150, 90, 50), angle=-side * 25, bevel=4), cx + side * 60, 120)
        paste(c, custom(50, 28, lambda d, s: d.ellipse([0, 0, 50 * s, 28 * s], fill=160), (255, 70, 80), flat_=True), cx + side * 100, 200)
    if face == 'angry':
        paste(c, ellipse(70, 60, (90, 30, 40), bevel=12), cx, 240)
    else:
        paste(c, custom(70, 34, lambda d, s: d.chord([0, -34 * s, 70 * s, 34 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, 230)
    return c


@lru_cache(maxsize=2)
def music_note():
    c = Image.new('RGBA', (160, 240), (0, 0, 0, 0))
    paste(c, ellipse(90, 70, (120, 80, 230), angle=-20, bevel=20, spec=0.8), 55, 195)
    paste(c, rrect(22, 180, 10, (120, 80, 230), bevel=6), 92, 105)
    paste(c, rrect(70, 26, 10, (120, 80, 230), angle=-20, bevel=6), 120, 30)
    return c
