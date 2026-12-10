"""Float story cast: Theo (hero), Bounce (round bird who floats when he laughs), Sir Gravel (villain), props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw
from toy import *
from chars import arm_sprite, milo_face, SKIN

T_HAIR = (225, 105, 40)
SWEATER = (70, 175, 120)
STRIPE = (250, 240, 215)
SHORTS = (60, 80, 170)
SHOES = (250, 200, 50)
B_BODY = (255, 130, 120)
B_BELLY = (255, 225, 200)
BEAK = (255, 175, 40)
ROCK = (128, 126, 135)
ROCK_D = (88, 86, 96)
IRON = (70, 74, 86)


def laugh_eyes(c, cx, cy, ex, w=70, col=(30, 20, 25), thick=11):
    for side in (-1, 1):
        e = custom(w, int(w * 0.55), lambda d, s: d.arc([4 * s, 8 * s, (w - 4) * s, (w * 1.1) * s], 200, 340, fill=255, width=int(thick * s)), col, flat_=True)
        paste(c, e, cx + side * ex, cy)


def theo_face(c, cx, cy, face):
    if face == 'laugh':
        laugh_eyes(c, cx, cy - 20, 82)
        for side in (-1, 1):
            paste(c, rrect(70, 20, 10, T_HAIR, angle=side * 8, bevel=4), cx + side * 82, cy - 100)
            paste(c, custom(70, 40, lambda dd, s: dd.ellipse([0, 0, 70 * s - 1, 40 * s - 1], fill=140), (255, 110, 120), flat_=True), cx + side * 135, cy + 55)
        paste(c, ellipse(150, 110, (90, 30, 40), bevel=16, spec=0.2), cx, cy + 120)
        paste(c, custom(80, 34, lambda dd, s: dd.ellipse([0, 0, 80 * s, 34 * s], fill=255), (240, 110, 120), flat_=True), cx, cy + 150)
        paste(c, rrect(110, 24, 10, (255, 255, 255), bevel=6), cx, cy + 78)
    else:
        milo_face(c, cx, cy, face)


@lru_cache(maxsize=32)
def theo_head(face='happy'):
    W, H = 560, 600
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 330
    for side in (-1, 1):
        paste(c, ellipse(70, 90, SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, SKIN, bevel=60), cx, cy)
    # ginger curly hair: puffy balls + cowlick
    for (dx, dy, r) in [(-150, -150, 120), (-60, -190, 130), (40, -195, 130), (135, -160, 120), (-185, -80, 80), (185, -80, 80)]:
        paste(c, ellipse(r, r, T_HAIR, bevel=30, spec=0.45), cx + dx, cy + dy)
    cow = custom(80, 120, lambda d, s: d.arc([0, 20 * s, 80 * s, 140 * s], 180, 300, fill=255, width=int(22 * s)), T_HAIR, bevel=8)
    paste(c, cow, cx + 10, cy - 265)
    theo_face(c, cx, cy, face)
    # freckles
    for side in (-1, 1):
        for k, (fx, fy) in enumerate([(100, 30), (125, 45), (110, 60)]):
            paste(c, ellipse(12, 12, (210, 120, 70), bevel=2, spec=0.1), cx + side * fx, cy + fy)
    paste(c, ellipse(46, 36, (235, 160, 120), bevel=12, spec=0.5), cx, cy + 45)
    return c


@lru_cache(maxsize=32)
def theo_body(arms=(8, 8), boots=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(80, 150, 34, SKIN, bevel=22), cx + side * 58, 620)
        if boots:
            paste(c, rrect(150, 150, 30, IRON, bevel=26, spec=0.9, shin=50), cx + side * 66, 715)
            paste(c, rrect(160, 30, 10, (40, 42, 50), bevel=8), cx + side * 66, 780)
        else:
            paste(c, rrect(130, 72, 34, SHOES, bevel=20), cx + side * 66, 720)
            paste(c, rrect(120, 18, 9, (250, 250, 250), bevel=4), cx + side * 66, 750)
    la, ra = arms
    ls, _ = arm_sprite(200, 88, SWEATER, -la, SKIN, 50)
    rs, _ = arm_sprite(200, 88, SWEATER, ra, SKIN, 50)
    paste(c, ls, cx - 160, 330)
    paste(c, rs, cx + 160, 330)
    paste(c, rrect(300, 120, 40, SHORTS, bevel=30), cx, 540)
    paste(c, rrect(330, 300, 80, SWEATER, bevel=55), cx, 410)
    for y in (360, 450):
        paste(c, rrect(320, 36, 16, STRIPE, bevel=10), cx, y)
    paste(c, rrect(200, 50, 25, (50, 150, 100), bevel=14), cx, 268)
    return c


def theo(face='happy', arms=(8, 8), tilt=0.0, boots=False):
    body = theo_body(tuple(int(a) for a in arms), boots)
    head = theo_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 900, 1340
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 + 10)
    return c  # feet at bottom; head center ~ H-790


@lru_cache(maxsize=32)
def bounce(mood='happy', boots=False):
    """Round coral bird with tiny wings and one curly head feather."""
    W, H = 460, 480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 270
    feather = custom(90, 130, lambda d, s: d.arc([10 * s, 10 * s, 90 * s, 110 * s], 120, 330, fill=255, width=int(20 * s)), B_BODY, bevel=8)
    paste(c, feather, cx + 10, cy - 200)
    up = mood in ('laugh', 'cheer')
    for side in (-1, 1):
        paste(c, ellipse(110, 70, (240, 100, 95), angle=side * (40 if up else -20), bevel=20), cx + side * 165, cy - (40 if up else -10))
    paste(c, ellipse(320, 300, B_BODY, bevel=70, spec=0.55), cx, cy)
    paste(c, ellipse(200, 150, B_BELLY, bevel=40, spec=0.3), cx, cy + 70)
    if boots:
        for side in (-1, 1):
            paste(c, rrect(80, 80, 20, IRON, bevel=16, spec=0.9), cx + side * 55, cy + 160)
    else:
        for side in (-1, 1):
            paste(c, ellipse(70, 30, BEAK, bevel=8), cx + side * 50, cy + 150)
    ey = cy - 40
    if mood in ('laugh', 'cheer'):
        laugh_eyes(c, cx, ey, 60, w=56, thick=10)
    else:
        big = 1.3 if mood in ('scared', 'sad') else 1.0
        for side in (-1, 1):
            ew, eh = int(42 * big), int(54 * big)
            paste(c, ellipse(ew, eh, (25, 20, 30), bevel=8, spec=1.0, shin=60), cx + side * 60, ey)
            glint(c, cx + side * 60 - ew * 0.2, ey - eh * 0.22, int(9 * big))
            glint(c, cx + side * 60 + ew * 0.18, ey + eh * 0.2, int(4 * big))
        if mood == 'sad':
            for side in (-1, 1):
                paste(c, ellipse(20, 30, (120, 180, 255), spec=1.0), cx + side * 64, ey + 50)
    for side in (-1, 1):
        paste(c, custom(46, 26, lambda d, s: d.ellipse([0, 0, 46 * s, 26 * s], fill=140), (255, 80, 110), flat_=True), cx + side * 100, ey + 40)
    # beak: open when laughing
    if mood in ('laugh', 'cheer'):
        paste(c, poly([(0, 0), (90, 0), (45, 40)], BEAK, bevel=10)[0], cx, ey + 30)
        paste(c, poly([(10, 0), (80, 0), (45, 30)], (230, 120, 30), bevel=8)[0], cx, ey + 70)
    elif mood == 'scared':
        paste(c, poly([(0, 0), (70, 0), (35, 34)], BEAK, bevel=10)[0], cx, ey + 34)
        paste(c, ellipse(26, 26, (110, 30, 50), bevel=6), cx, ey + 72)
    else:
        paste(c, poly([(0, 0), (80, 0), (40, 44)], BEAK, bevel=10)[0], cx, ey + 38)
    return c


@lru_cache(maxsize=16)
def gravel(face='grump', arm_up=False, float_pose=False):
    """Sir Gravel: boulder-shaped gentleman, giant gray mustache, iron bowler, iron boots."""
    W, H = 900, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(100, 200, 36, (60, 60, 70), bevel=24), cx + side * 90, 1300)
        paste(c, rrect(200, 150, 36, IRON, bevel=30, spec=0.9, shin=50), cx + side * 100, 1410)
    ra = 150 if arm_up else (160 if float_pose else 25)
    la = 160 if float_pose else 25
    ls, _ = arm_sprite(330, 100, ROCK_D, -la, ROCK, 62)
    rs, _ = arm_sprite(330, 100, ROCK_D, ra, ROCK, 62)
    paste(c, ls, cx - 250, 700)
    paste(c, rs, cx + 250, 700)
    # boulder body in a waistcoat
    body = custom(620, 700, lambda d, s: d.polygon([(90 * s, 40 * s), (520 * s, 0), (620 * s, 330 * s), (560 * s, 690 * s), (60 * s, 700 * s), (0, 320 * s)], fill=255), ROCK_D, bevel=90, spec=0.3)
    paste(c, body, cx, 920)
    paste(c, rrect(280, 520, 60, (130, 40, 50), bevel=40, spec=0.4), cx, 960)
    for k in range(4):
        paste(c, ellipse(34, 34, (230, 200, 120), spec=0.9), cx, 760 + k * 110)
    # head
    hy = 400
    head = custom(460, 400, lambda d, s: d.polygon([(60 * s, 30 * s), (400 * s, 0), (460 * s, 200 * s), (420 * s, 400 * s), (40 * s, 390 * s), (0, 180 * s)], fill=255), ROCK, bevel=70, spec=0.3)
    paste(c, head, cx, hy)
    for (dx, dy, r) in [(-140, -40, 40), (150, 60, 34), (90, -120, 26)]:
        paste(c, ellipse(r, r * 0.8, (110, 108, 118), bevel=8, spec=0.1), cx + dx, hy + dy)
    # iron bowler
    paste(c, ellipse(420, 80, IRON, bevel=24, spec=0.8), cx, hy - 175)
    paste(c, ellipse(280, 220, IRON, bevel=50, spec=0.8, shin=40), cx, hy - 240)
    paste(c, rrect(284, 30, 10, (180, 60, 60), bevel=8), cx, hy - 190)
    ey = hy - 30
    if face == 'laugh':
        laugh_eyes(c, cx, ey, 80, w=80, col=(25, 22, 28), thick=12)
    else:
        big = 1.3 if face == 'shock' else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(56 * big), int(60 * big), (25, 22, 28), bevel=10, spec=0.9, shin=60), cx + side * 80, ey)
            glint(c, cx + side * 80 - 10, ey - 12, 8)
            if face == 'sad':
                paste(c, ellipse(26, 44, (120, 180, 255), spec=1.0), cx + side * 84, ey + 60)
        if face == 'grump':
            for side in (-1, 1):
                paste(c, rrect(110, 34, 14, (60, 60, 66), angle=side * 18, bevel=8), cx + side * 80, ey - 60)
        else:
            for side in (-1, 1):
                paste(c, rrect(110, 34, 14, (60, 60, 66), angle=side * 14, bevel=8), cx + side * 80, ey - 70)
    paste(c, ellipse(90, 80, (150, 140, 150), bevel=24, spec=0.5), cx, hy + 40)
    # giant mustache
    for side in (-1, 1):
        m = ellipse(230, 110, (225, 225, 232), angle=side * (10 if face in ('laugh', 'smile') else -12), bevel=36, spec=0.4)
        paste(c, m, cx + side * 110, hy + 100)
    if face == 'laugh':
        paste(c, ellipse(150, 100, (90, 30, 40), bevel=16), cx, hy + 175)
    elif face == 'shock':
        paste(c, ellipse(70, 70, (90, 30, 40), bevel=12), cx, hy + 170)
    elif face in ('sad',):
        paste(c, custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (90, 30, 40), flat_=True), cx, hy + 168)
    return c


@lru_cache(maxsize=4)
def iron_boot():
    c = Image.new('RGBA', (220, 220), (0, 0, 0, 0))
    paste(c, rrect(120, 150, 30, IRON, bevel=26, spec=0.9, shin=50), 90, 90)
    paste(c, rrect(200, 80, 36, IRON, bevel=26, spec=0.9, shin=50), 110, 165)
    paste(c, rrect(206, 24, 10, (40, 42, 50), bevel=6), 110, 205)
    return c


@lru_cache(maxsize=4)
def anchor(col=IRON):
    W, H = 600, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ring = custom(160, 160, lambda d, s: d.ellipse([10 * s, 10 * s, 150 * s, 150 * s], outline=255, width=int(34 * s)), col, bevel=12, spec=0.9)
    paste(c, ring, W // 2, 90)
    paste(c, rrect(70, 560, 30, col, bevel=24, spec=0.8, shin=40), W // 2, 420)
    paste(c, rrect(300, 60, 30, col, bevel=20, spec=0.8), W // 2, 250)
    arc = custom(560, 300, lambda d, s: d.arc([20 * s, -260 * s, 540 * s, 280 * s], 20, 160, fill=255, width=int(64 * s)), col, bevel=22, spec=0.8, shin=40)
    paste(c, arc, W // 2, 590)
    for side in (-1, 1):
        tip = poly([(0, 60), (70, 0), (90, 90)] if side < 0 else [(90, 60), (20, 0), (0, 90)], col, bevel=14, spec=0.8)[0]
        paste(c, tip, W // 2 + side * 255, 600)
    return c


@lru_cache(maxsize=8)
def balloon(col):
    c = Image.new('RGBA', (200, 520), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.line([(100, 230), (110, 330), (95, 420), (100, 520)], fill=(255, 255, 255, 230), width=5)
    paste(c, ellipse(170, 210, col, bevel=50, spec=0.9, shin=40), 100, 115)
    paste(c, poly([(0, 20), (36, 20), (18, 0)], col, bevel=6)[0], 100, 230)
    return c


@lru_cache(maxsize=4)
def moon(face='calm'):
    W, H = 600, 600
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(560, 560, (255, 240, 180), bevel=120, spec=0.4, amb=0.85), W // 2, H // 2)
    for (x, y, r) in [(190, 170, 70), (420, 380, 90), (360, 140, 40)]:
        paste(c, ellipse(r, r, (235, 215, 150), bevel=14, spec=0.1), x, y)
    if face == 'laugh':
        laugh_eyes(c, W // 2, 250, 90, w=90, col=(120, 90, 40), thick=14)
        paste(c, ellipse(180, 130, (120, 50, 50), bevel=20), W // 2, 380)
    else:
        for side in (-1, 1):
            paste(c, ellipse(40, 50, (120, 90, 40), bevel=8), W // 2 + side * 90, 250)
        paste(c, custom(120, 40, lambda d, s: d.arc([0, -40 * s, 120 * s, 40 * s], 20, 160, fill=255, width=int(10 * s)), (120, 90, 40), flat_=True), W // 2, 370)
    return c


@lru_cache(maxsize=2)
def speech_paper():
    c = Image.new('RGBA', (220, 280), (0, 0, 0, 0))
    paste(c, rrect(200, 260, 14, (252, 250, 240), bevel=10, spec=0.3), 110, 140)
    d = ImageDraw.Draw(c)
    for y in range(50, 240, 32):
        d.line([(35, y), (185, y)], fill=(120, 130, 160, 255), width=6)
    return c


@lru_cache(maxsize=2)
def pickle_spr():
    c = ellipse(280, 120, (120, 180, 60), bevel=40, spec=0.6)
    for (x, y) in [(70, 40), (140, 70), (200, 45), (110, 85)]:
        paste(c, ellipse(18, 18, (90, 150, 40), bevel=4), x, y)
    return c


@lru_cache(maxsize=2)
def helmet():
    c = Image.new('RGBA', (300, 200), (0, 0, 0, 0))
    paste(c, custom(280, 160, lambda d, s: d.chord([0, 0, 280 * s, 300 * s], 180, 360, fill=255), (240, 70, 70), bevel=40, spec=0.9), 150, 90)
    paste(c, rrect(300, 30, 14, (200, 50, 50), bevel=8), 150, 170)
    return c
