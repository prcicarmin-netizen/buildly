"""Hiccup-teleport cast: Ivy (hero), Zoom (snail with goggles), Captain Boo (bus driver), props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from toy import *
from chars import arm_sprite, milo_face, teacher, mayor, house
from base_cast import closed_eyes, dad, pigeon, bakery, music_note

I_SKIN = (200, 140, 100)
I_HAIR = (45, 30, 30)
DRESS = (40, 190, 170)
DRESS_D = (25, 150, 135)
STRIPE = (255, 150, 60)
TIGHTS = (150, 90, 210)
SHOES = (255, 90, 90)
Z_BODY = (180, 230, 140)
Z_BODY_D = (140, 200, 110)
SHELL = (255, 150, 90)
SHELL_D = (225, 105, 70)
B_COAT = (50, 80, 170)
B_COAT_D = (35, 60, 135)
B_SKIN = (240, 195, 165)
GOLD = (250, 200, 60)
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'


def ivy_face(c, cx, cy, face):
    if face == 'calm':
        closed_eyes(c, cx, cy - 10, 82)
        paste(c, custom(90, 44, lambda d, s: d.chord([0, -44 * s, 90 * s, 44 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, cy + 110)
    elif face == 'hic':
        closed_eyes(c, cx, cy - 10, 82)
        for side in (-1, 1):
            paste(c, custom(90, 60, lambda dd, s: dd.ellipse([0, 0, 90 * s - 1, 60 * s - 1], fill=210), (255, 110, 110), flat_=True), cx + side * 135, cy + 55)
        paste(c, ellipse(60, 70, (90, 30, 40), bevel=10, spec=0.2), cx, cy + 115)
    elif face == 'sad':
        milo_face(c, cx, cy, 'sad')
        m = custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (90, 30, 40), flat_=True)
        paste(c, m, cx, cy + 120)
    elif face == 'scared':
        milo_face(c, cx, cy, 'nervous')
    else:
        milo_face(c, cx, cy, face)


@lru_cache(maxsize=32)
def ivy_head(face='happy'):
    W, H = 640, 720
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 440
    # big curly hair puff behind + top bun
    paste(c, ellipse(500, 440, I_HAIR, bevel=90, spec=0.35), cx, cy - 70)
    for k, (dx, dy) in enumerate([(-200, -40), (200, -40), (-150, -180), (150, -180), (0, -230)]):
        paste(c, ellipse(190, 170, I_HAIR, bevel=50, spec=0.35), cx + dx, cy + dy)
    paste(c, ellipse(210, 190, I_HAIR, bevel=50, spec=0.45), cx, cy - 330)
    paste(c, rrect(200, 50, 25, (255, 200, 60), bevel=14, spec=0.8), cx, cy - 245)  # headband bow
    for side in (-1, 1):
        paste(c, ellipse(70, 90, I_SKIN), cx + side * 195, cy + 10)
        paste(c, ellipse(30, 30, (255, 200, 60), bevel=8, spec=0.9), cx + side * 198, cy + 60)  # earrings
    paste(c, rrect(390, 350, 120, I_SKIN, bevel=60), cx, cy)
    for (dx, w_, a) in [(-120, 160, 22), (0, 170, 0), (120, 160, -22)]:
        paste(c, ellipse(w_, 100, I_HAIR, angle=a, bevel=30, spec=0.4), cx + dx, cy - 150)
    ivy_face(c, cx, cy, face)
    paste(c, ellipse(44, 34, (170, 110, 80), bevel=12, spec=0.5), cx, cy + 50)
    return c


@lru_cache(maxsize=32)
def ivy_body(arms=(8, 8), hug=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(80, 170, 34, TIGHTS, bevel=22), cx + side * 58, 615)
        paste(c, rrect(130, 72, 34, SHOES, bevel=20, spec=0.8), cx + side * 66, 720)
    la, ra = arms
    if not hug:
        ls_, _ = arm_sprite(200, 84, DRESS_D, -la, I_SKIN, 48)
        rs_, _ = arm_sprite(200, 84, DRESS_D, ra, I_SKIN, 48)
        paste(c, ls_, cx - 155, 330)
        paste(c, rs_, cx + 155, 330)
    dr, off = poly([(cx - 150, 270), (cx + 150, 270), (cx + 210, 590), (cx - 210, 590)], DRESS, bevel=50, spec=0.5)
    c.alpha_composite(dr, (int(off[0]), int(off[1])))
    paste(c, rrect(400, 40, 20, STRIPE, bevel=12, spec=0.5), cx, 540)
    paste(c, ellipse(70, 70, (255, 230, 90), bevel=18, spec=0.8), cx, 380)  # star patch
    if hug:
        for side in (-1, 1):
            hs, _ = arm_sprite(170, 84, DRESS_D, -side * 62, I_SKIN, 48)
            paste(c, hs, cx + side * 150, 360)
    return c


def ivy(face='happy', arms=(8, 8), tilt=0.0, hug=False):
    body = ivy_body(tuple(int(a) for a in arms), hug)
    head = ivy_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 900, 1440
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 - 20)
    return c  # feet at bottom, head center ~ 860 above feet


I_HEAD = 860


@lru_cache(maxsize=32)
def zoom(mood='happy', goggles_on=False):
    """Zoom the snail: soft green body, big spiral shell, eye stalks, racing goggles."""
    W, H = 760, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # foot / body
    paste(c, rrect(600, 140, 70, Z_BODY_D, bevel=40, spec=0.4), 360, 540)
    # neck/head rising on the right
    paste(c, rrect(170, 300, 85, Z_BODY, bevel=50, spec=0.5), 560, 420)
    # shell
    paste(c, ellipse(400, 380, SHELL_D, bevel=80, spec=0.5), 300, 330)
    paste(c, ellipse(300, 280, SHELL, bevel=60, spec=0.6), 320, 320)
    paste(c, ellipse(200, 185, SHELL_D, bevel=40, spec=0.5), 335, 315)
    paste(c, ellipse(110, 100, SHELL, bevel=26, spec=0.7), 345, 312)
    paste(c, ellipse(40, 40, (255, 230, 180), bevel=10, spec=0.9), 350, 310)
    # eye stalks
    hx, hy = 560, 300
    for side, a in ((-1, -14), (1, 14)):
        paste(c, rrect(30, 150, 15, Z_BODY, angle=a, bevel=10), hx + side * 45, hy - 60)
    ey = hy - 135
    for side in (-1, 1):
        ex = hx + side * 62
        paste(c, ellipse(90, 90, (255, 255, 255), bevel=20, spec=0.6), ex, ey)
        if mood in ('cheer',):
            e = custom(60, 34, lambda d, s: d.arc([4 * s, -30 * s, 56 * s, 30 * s], 20, 160, fill=255, width=int(9 * s)), (30, 20, 25), flat_=True)
            paste(c, e, ex, ey)
        else:
            big = 1.25 if mood in ('scared', 'sad') else 1.0
            paste(c, ellipse(int(44 * big), int(50 * big), (25, 20, 30), bevel=8, spec=1.0, shin=60), ex + 4, ey + 4)
            glint(c, ex - 4, ey - 8, 7)
        if mood == 'sad':
            paste(c, ellipse(20, 30, (120, 180, 255), spec=1.0), ex, ey + 70)
    # goggles strap / lenses
    if goggles_on:
        for side in (-1, 1):
            paste(c, custom(110, 110, lambda d, s: d.ellipse([5 * s, 5 * s, 105 * s, 105 * s], outline=255, width=int(16 * s)), (230, 60, 60), bevel=6, spec=0.8), hx + side * 62, ey)
    else:
        paste(c, rrect(150, 34, 16, (230, 60, 60), bevel=10, spec=0.6), hx, hy + 20)
        for side in (-1, 1):
            paste(c, ellipse(54, 46, (150, 220, 255), bevel=12, spec=1.0), hx + side * 42, hy + 20)
    # cheeks + mouth
    my = hy + 110
    for side in (-1, 1):
        paste(c, custom(40, 22, lambda d, s: d.ellipse([0, 0, 40 * s, 22 * s], fill=150), (255, 110, 130), flat_=True), hx + side * 60, my - 30)
    if mood in ('happy', 'cheer'):
        paste(c, custom(80, 40, lambda d, s: d.chord([0, -40 * s, 80 * s, 40 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), hx, my)
    elif mood == 'boo':
        paste(c, ellipse(50, 56, (90, 30, 40), bevel=10), hx, my + 4)
    else:
        paste(c, custom(60, 26, lambda d, s: d.arc([0, 0, 60 * s, 44 * s], 200, 340, fill=255, width=int(8 * s)), (90, 30, 40), flat_=True), hx, my)
    return c


@lru_cache(maxsize=32)
def boo(face='grump', arms='down', red=0.0, cap=True):
    """Captain Boo: tall bus driver, navy uniform, peaked cap, giant white mustache."""
    W, H = 1500, 2300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(100, 640, 44, (40, 45, 70), bevel=26), cx + side * 80, 1880)
        paste(c, rrect(210, 90, 40, (30, 30, 35), bevel=24, spec=0.7), cx + side * 105, 2230)
    if arms == 'up':
        for side in (-1, 1):
            a_, _ = arm_sprite(480, 110, B_COAT_D, side * 155, B_SKIN, 80)
            paste(c, a_, cx + side * 230, 620)
    elif arms == 'wave':
        a_, _ = arm_sprite(520, 110, B_COAT_D, -20, B_SKIN, 75)
        paste(c, a_, cx - 230, 600)
        a_, _ = arm_sprite(480, 110, B_COAT_D, 150, B_SKIN, 80)
        paste(c, a_, cx + 230, 620)
    coat, off = poly([(cx - 220, 520), (cx + 220, 520), (cx + 280, 1640), (cx - 280, 1640)], B_COAT, bevel=60, spec=0.5)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    paste(c, rrect(560, 70, 30, (30, 30, 40), bevel=20, spec=0.6), cx, 1350)  # belt
    paste(c, rrect(110, 90, 20, GOLD, bevel=20, spec=0.9), cx, 1350)
    for k in range(4):
        paste(c, ellipse(44, 44, GOLD, spec=0.9), cx, 650 + k * 170)
    for side in (-1, 1):
        paste(c, rrect(150, 40, 16, GOLD, bevel=10, spec=0.8), cx + side * 190, 540)  # epaulettes
    if arms == 'down':
        for side in (-1, 1):
            a_, _ = arm_sprite(620, 110, B_COAT_D, side * 18, B_SKIN, 75)
            paste(c, a_, cx + side * 240, 580)
    hy = 300
    paste(c, rrect(130, 150, 40, B_SKIN, bevel=30), cx, 470)
    skin = tuple(int(a * (1 - red) + b * red) for a, b in zip(B_SKIN, (230, 80, 70)))
    paste(c, rrect(380, 400, 150, skin, bevel=80), cx, hy)
    for side in (-1, 1):
        paste(c, ellipse(70, 100, skin), cx + side * 195, hy + 10)
    ey = hy - 40
    if face in ('laugh', 'hic'):
        closed_eyes(c, cx, ey, 75, w=64, thick=11)
    else:
        big = 1.35 if face in ('shock', 'boo') else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(50 * big), int(56 * big), (25, 22, 28), bevel=10, spec=0.9, shin=60), cx + side * 75, ey)
            glint(c, cx + side * 75 - 9, ey - 12, 8)
    if face == 'sad':
        for side in (-1, 1):
            paste(c, ellipse(26, 44, (120, 180, 255), spec=1.0), cx + side * 80, ey + 60)
    bang = {'grump': 24, 'boo': 32, 'grin': 26, 'sad': -20, 'laugh': -10, 'shock': -14, 'hic': -6}.get(face, 0)
    for side in (-1, 1):
        paste(c, rrect(140, 46, 20, (245, 245, 250), angle=side * bang, bevel=14), cx + side * 78, ey - 72)
    paste(c, ellipse(100, 90, (240, 150, 130), bevel=28, spec=0.6), cx, hy + 50)
    my = hy + 150
    if face == 'boo':
        paste(c, ellipse(170, 190, (90, 30, 40), bevel=20), cx, my + 95)
        paste(c, ellipse(100, 56, (230, 100, 110), bevel=12), cx, my + 150)
    elif face in ('laugh', 'hic'):
        paste(c, custom(150, 80, lambda d, s: d.chord([0, -80 * s, 150 * s, 80 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, my + 20)
    elif face == 'grin':
        paste(c, custom(170, 80, lambda d, s: d.chord([0, -80 * s, 170 * s, 80 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), cx, my + 20)
        paste(c, rrect(140, 22, 8, (255, 255, 255), bevel=4), cx, my - 5)
    elif face == 'shock':
        paste(c, ellipse(80, 90, (90, 30, 40), bevel=12), cx, my + 20)
    # mustache (two big curls)
    for side in (-1, 1):
        paste(c, ellipse(230, 100, (250, 250, 252), angle=side * 14, bevel=30, spec=0.4), cx + side * 105, hy + 105)
        paste(c, ellipse(70, 70, (250, 250, 252), bevel=20, spec=0.4), cx + side * 215, hy + 80)
    if face == 'hic':
        for side in (-1, 1):
            paste(c, custom(90, 60, lambda dd, s: dd.ellipse([0, 0, 90 * s - 1, 60 * s - 1], fill=210), (255, 110, 110), flat_=True), cx + side * 150, hy + 30)
    big = Image.new('RGBA', (W, H + 300), (0, 0, 0, 0))
    big.alpha_composite(c, (0, 300))
    if cap:
        paste(big, rrect(420, 200, 70, B_COAT_D, bevel=40, spec=0.5), cx, 300 + hy - 220)
        paste(big, ellipse(460, 80, (25, 25, 35), bevel=20, spec=0.8), cx, 300 + hy - 120)
        paste(big, ellipse(90, 80, GOLD, bevel=20, spec=0.9), cx, 300 + hy - 220)
    return big  # feet at bottom; head center 2000 above feet


B_HEAD = 2000


@lru_cache(maxsize=8)
def citybus(full=False, driver=None, seed=0):
    """Side view city bus facing right; driver window at the right end. driver: None or face for Captain Boo."""
    W, H = 1500, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(1440, 560, 90, (235, 70, 70), bevel=60, spec=0.5), W // 2, 360)
    paste(c, rrect(1440, 120, 40, (250, 250, 250), bevel=30, spec=0.4), W // 2, 540)
    paste(c, rrect(1380, 40, 16, (255, 210, 60), bevel=10, spec=0.6), W // 2, 470)
    win = [(170 + i * 230, 260) for i in range(5)]
    rnd = random.Random(seed)
    skins = [(243, 190, 140), (190, 130, 90), (255, 214, 170), (140, 95, 60), (230, 170, 120)]
    hairs = [(60, 40, 30), (230, 180, 60), (30, 25, 25), (180, 80, 40), (90, 50, 30)]
    for i, (x, y) in enumerate(win):
        paste(c, rrect(200, 200, 30, (160, 215, 255), bevel=18, spec=0.9), x, y)
        if full is True or (full and i >= 5 - full):
            k = (i + seed) % 5
            paste(c, rrect(120, 110, 44, skins[k], bevel=26), x, y + 30)
            paste(c, rrect(126, 42, 20, hairs[k], bevel=12), x, y - 20)
            for side in (-1, 1):
                paste(c, ellipse(18, 26, (25, 20, 30), spec=0.9), x + side * 24, y + 26)
            paste(c, custom(44, 22, lambda d, s: d.chord([0, -22 * s, 44 * s, 22 * s], 0, 180, fill=255), (90, 30, 40), flat_=True), x, y + 60)
    # windshield + driver
    paste(c, rrect(230, 300, 40, (160, 215, 255), bevel=20, spec=0.9), 1330, 290)
    if driver:
        hd = boo(driver)
        hd = hd.crop((300, 300, 1200, 1100)).resize((225, 200), Image.BILINEAR)
        paste(c, hd, 1325, 300)
    paste(c, rrect(120, 40, 16, (255, 240, 150), bevel=10, spec=1.0), 1440, 520)  # headlight
    for x in (300, 1180):
        paste(c, ellipse(200, 200, (40, 40, 50), bevel=34), x, 650)
        paste(c, ellipse(80, 80, (200, 200, 210), spec=0.9), x, 650)
    return c  # bottom = ground; roof top at y ~ 80 => 680 above ground


BUS_ROOF = 690


@lru_cache(maxsize=2)
def fridge(open_=True):
    W, H = 760, 1300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(620, 1260, 60, (235, 240, 248), bevel=50, spec=0.6), 330, 650)
    paste(c, rrect(540, 1160, 30, (205, 225, 240), bevel=20, spec=0.2), 330, 650)
    for y in (330, 650, 950):
        paste(c, rrect(540, 24, 10, (250, 250, 255), bevel=8, spec=0.8), 330, y)
    paste(c, ellipse(140, 120, (255, 220, 90), bevel=30, spec=0.6), 200, 270)  # cheese wedge-ish
    paste(c, rrect(90, 220, 30, (250, 250, 250), bevel=20, spec=0.6), 470, 540)  # milk
    paste(c, ellipse(120, 120, (240, 60, 70), bevel=30, spec=0.8), 450, 880)  # apple
    paste(c, ellipse(110, 110, (120, 210, 90), bevel=30, spec=0.8), 330, 890)
    if open_:
        paste(c, rrect(150, 1260, 50, (225, 232, 242), bevel=40, spec=0.6), 690, 650)
    return c


@lru_cache(maxsize=2)
def fridge_front_shelf():
    c = Image.new('RGBA', (760, 1300), (0, 0, 0, 0))
    paste(c, rrect(560, 90, 20, (250, 250, 255), bevel=14, spec=0.8), 330, 1000)
    return c


@lru_cache(maxsize=2)
def nest():
    W, H = 600, 260
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(560, 200, (150, 100, 55), bevel=50, spec=0.3), W // 2, 150)
    rnd = random.Random(4)
    for k in range(26):
        x, y = rnd.uniform(40, 560), rnd.uniform(80, 220)
        paste(c, rrect(int(rnd.uniform(90, 160)), 16, 8, (120, 80, 45) if k % 2 else (175, 125, 70), angle=rnd.uniform(-30, 30), bevel=5), x, y)
    return c


@lru_cache(maxsize=2)
def nest_front():
    W, H = 600, 260
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(580, 130, (140, 95, 50), bevel=40, spec=0.3), W // 2, 200)
    rnd = random.Random(9)
    for k in range(18):
        x, y = rnd.uniform(40, 560), rnd.uniform(160, 240)
        paste(c, rrect(int(rnd.uniform(90, 160)), 16, 8, (120, 80, 45) if k % 2 else (175, 125, 70), angle=rnd.uniform(-30, 30), bevel=5), x, y)
    return c


@lru_cache(maxsize=4)
def bird(angry=True, flap=0):
    W, H = 520, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 300
    paste(c, ellipse(170, 90, (70, 120, 220), angle=-30 + flap, bevel=24), cx - 150, cy - 10)
    paste(c, ellipse(300, 260, (90, 150, 240), bevel=60, spec=0.4), cx, cy + 20)
    paste(c, ellipse(180, 150, (255, 240, 220), bevel=40, spec=0.3), cx + 30, cy + 60)
    paste(c, ellipse(190, 180, (100, 160, 245), bevel=40, spec=0.5), cx + 70, cy - 150)
    paste(c, ellipse(44, 50, (25, 20, 30), bevel=8, spec=1.0), cx + 105, cy - 165)
    glint(c, cx + 98, cy - 176, 7)
    if angry:
        paste(c, rrect(80, 20, 9, (30, 40, 90), angle=-28, bevel=5), cx + 100, cy - 210)
    paste(c, poly([(0, 0), (70, 20), (0, 40)], (255, 180, 60), bevel=8)[0], cx + 190, cy - 140)
    return c


@lru_cache(maxsize=2)
def baker():
    W, H = 560, 1160
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(80, 240, 30, (90, 90, 110), bevel=20), cx + side * 55, 1030)
    paste(c, rrect(360, 480, 100, (250, 250, 250), bevel=60, spec=0.4), cx, 730)
    paste(c, rrect(310, 290, 100, (235, 185, 145), bevel=50), cx, 360)
    paste(c, ellipse(300, 200, (255, 255, 255), bevel=50, spec=0.5), cx, 150)
    paste(c, rrect(300, 80, 30, (245, 245, 245), bevel=20), cx, 230)
    for side in (-1, 1):
        paste(c, ellipse(56, 66, (30, 25, 30), spec=0.9, shin=60), cx + side * 66, 350)
        glint(c, cx + side * 66 - 8, 338, 8)
    paste(c, ellipse(70, 80, (90, 30, 40), bevel=12), cx, 440)
    return c


@lru_cache(maxsize=4)
def soda(col=(120, 220, 140)):
    """Big fizzy cup with a bendy straw (no labels)."""
    W, H = 260, 480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(24, 260, 12, (255, 90, 120), angle=-12, bevel=8, spec=0.8), 150, 140)
    cup, off = poly([(30, 170), (230, 170), (205, 470), (55, 470)], (235, 245, 255), bevel=24, spec=0.9)
    c.alpha_composite(cup, (int(off[0]), int(off[1])))
    liq, off = poly([(45, 210), (215, 210), (198, 455), (62, 455)], col, bevel=20, spec=0.7)
    c.alpha_composite(liq, (int(off[0]), int(off[1])))
    for (x, y) in [(90, 260), (160, 330), (110, 400), (170, 250), (130, 300)]:
        paste(c, ellipse(22, 22, (240, 255, 245), spec=1.0), x, y)
    return c


@lru_cache(maxsize=2)
def sign_bye():
    W, H = 640, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(44, 520, 20, (140, 140, 150), bevel=12, spec=0.6), W // 2, 500)
    paste(c, rrect(600, 260, 40, (60, 170, 90), bevel=30, spec=0.5), W // 2, 160)
    m = Image.new('L', (560, 200), 0)
    ImageDraw.Draw(m).text((30, 30), 'BYE!', font=ImageFont.truetype(FONT, 140), fill=255)
    paste(c, shade(m, (255, 255, 255), bevel=6, spec=0.3), W // 2, 160)
    return c


@lru_cache(maxsize=2)
def wheel():
    return custom(360, 360, lambda d, s: (d.ellipse([10 * s, 10 * s, 350 * s, 350 * s], outline=255, width=int(40 * s)), d.rectangle([160 * s, 20 * s, 200 * s, 340 * s], fill=255), d.rectangle([20 * s, 160 * s, 340 * s, 200 * s], fill=255)), (40, 40, 50), bevel=14, spec=0.8)


@lru_cache(maxsize=2)
def cap_spr():
    c = Image.new('RGBA', (480, 260), (0, 0, 0, 0))
    paste(c, rrect(420, 200, 70, B_COAT_D, bevel=40, spec=0.5), 240, 110)
    paste(c, ellipse(460, 80, (25, 25, 35), bevel=20, spec=0.8), 240, 210)
    paste(c, ellipse(90, 80, GOLD, bevel=20, spec=0.9), 240, 110)
    return c
