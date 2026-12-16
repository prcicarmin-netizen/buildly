"""Forgotten-things cast: Nico (hero, orange beanie, blue puffer), Mitt (red mitten with legs), Mister Blank (man in white with a giant eraser), things with legs."""
import math, random
from functools import lru_cache
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from toy import *
from chars import arm_sprite, milo_face, house, bus, car
from ys_cast import FONT, MOUTH, closed_eyes, sleepy_eyes, adult, skid, dog, moon_spr
from base_cast import bakery, pigeon
from tr_cast import bread_loaf, cake, desk, shelf, book_spr, candy, cupcake
from lh_cast import safe_paste, hair_flow, bow, bubble, smooth, cut, sock

N_SKIN = (206, 148, 108)
N_HAIR = (62, 40, 36)
PUFF = (64, 136, 226)
PUFF_D = (44, 104, 190)
BEAN = (255, 146, 44)
BEAN_D = (226, 112, 24)
LEGS = (74, 78, 110)
BOOTS = (112, 72, 50)
RED = (228, 48, 62)
RED_D = (186, 30, 48)
CUFF = (252, 246, 238)
W_SUIT = (244, 246, 252)
W_SUIT_D = (216, 221, 234)
B_SKIN = (246, 226, 214)
PINKE = (255, 128, 150)
INK = (28, 22, 30)


# ------------------------------------------------------------------ small face helpers
def eyes(c, cx, cy, gap, size, mood='happy'):
    """Cartoon eyes for things."""
    big = 1.25 if mood in ('shock', 'scared') else 1.0
    for sd in (-1, 1):
        x = cx + sd * gap
        if mood in ('cheer', 'laugh'):
            th = max(5, size * 0.16)
            e = custom(size * 1.1, size * 0.62, lambda d, s: d.arc([th * s / 2, th * s / 2, (size * 1.1 - th / 2) * s, size * 1.1 * s], 195, 345, fill=255, width=int(th * s)), INK, flat_=True)
            paste(c, e, x, cy)
            continue
        paste(c, ellipse(int(size * big), int(size * 1.08 * big), (255, 255, 255), bevel=size * 0.15, spec=0.4), x, cy)
        p = size * (0.40 if mood in ('shock', 'scared') else 0.58)
        paste(c, ellipse(int(p), int(p * 1.15), INK, bevel=p * 0.15, spec=1.0), x - sd * size * 0.05, cy + size * (0.12 if mood == 'sad' else 0.03))
        glint(c, x - sd * size * 0.05 - p * 0.2, cy - p * 0.2, max(3, int(p * 0.17)))
        if mood in ('angry', 'stern'):
            paste(c, rrect(size * 1.15, size * 0.26, size * 0.12, INK, angle=sd * 24 if mood == 'angry' else sd * 5, bevel=3, spec=0.2), x, cy - size * (0.52 if mood == 'angry' else 0.36))
        if mood in ('sad', 'worried', 'scared'):
            paste(c, rrect(size * 0.9, size * 0.18, size * 0.09, INK, angle=sd * -20, bevel=3, spec=0.2), x, cy - size * 0.82)
        if mood == 'sad':
            paste(c, ellipse(int(size * 0.28), int(size * 0.44), (120, 180, 255), spec=1.0), x + sd * size * 0.3, cy + size * 0.75)


def mouth(c, cx, cy, w, mood='happy'):
    if mood in ('happy', 'cheer', 'laugh'):
        h = w * (0.62 if mood != 'happy' else 0.5)
        paste(c, custom(w, h, lambda d, s: d.chord([0, -h * s, w * s, h * s], 0, 180, fill=255), MOUTH, flat_=True), cx, cy)
        if mood != 'happy':
            paste(c, ellipse(int(w * 0.5), int(h * 0.36), (240, 110, 120), bevel=3), cx, cy + h * 0.24)
    elif mood in ('shock', 'scared'):
        paste(c, ellipse(int(w * 0.6), int(w * 0.7), MOUTH, bevel=6), cx, cy)
    elif mood == 'pant':
        paste(c, ellipse(int(w * 0.8), int(w * 0.5), MOUTH, bevel=5), cx, cy)
        paste(c, rrect(w * 0.36, w * 0.62, w * 0.17, (245, 120, 135), bevel=6), cx + w * 0.05, cy + w * 0.34)
    elif mood == 'soft':
        paste(c, custom(w, w * 0.4, lambda d, s: d.arc([0, -w * 0.38 * s, w * s, w * 0.34 * s], 20, 160, fill=255, width=int(w * 0.11 * s)), MOUTH, flat_=True), cx, cy)
    else:
        paste(c, custom(w, w * 0.4, lambda d, s: d.arc([0, 0, w * s, w * 0.7 * s], 200, 340, fill=255, width=int(w * 0.12 * s)), MOUTH, flat_=True), cx, cy)


@lru_cache(maxsize=8)
def leg(col=INK, shoe=(250, 250, 250), ln=130, th=26, sh=70):
    """One cartoon leg + shoe pointing right; hip at the top centre."""
    W, H = 220, ln + 70
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(th, ln + 14, th / 2, col, bevel=th * 0.3), 110, ln / 2 + 8)
    paste(c, rrect(sh * 1.35, sh * 0.62, sh * 0.3, shoe, bevel=sh * 0.16, spec=0.8), 110 + sh * 0.26, ln + 22)
    return c


def draw_legs(w, x, hip, s, t, run=1.0, gap=50, col=INK, shoe=(250, 250, 250), ln=130, th=26, sh=70, face=1, freq=2.6, seed=0):
    """Two running legs below hip. run 0 = stand."""
    L = leg(col, shoe, ln, th, sh)
    if face < 0:
        L = L.transpose(Image.FLIP_LEFT_RIGHT)
    L = L.resize((max(1, int(L.size[0] * s)), max(1, int(L.size[1] * s))), Image.BILINEAR)
    for k in (0, 1):
        a = run * 42 * math.sin(t * freq * 2 * math.pi + k * math.pi + seed) * face
        lift = run * max(0, math.cos(t * freq * 2 * math.pi + k * math.pi + seed)) * 22 * s
        img = L.rotate(a, resample=Image.BICUBIC, center=(L.size[0] / 2, 0), expand=False, translate=None) if abs(a) > 0.5 else L
        if abs(a) > 0.5:   # give the rotation room
            big = Image.new('RGBA', (L.size[0] * 3, int(L.size[1] * 1.25)), (0, 0, 0, 0))
            big.paste(L, (L.size[0], 0))
            img = big.rotate(a, resample=Image.BICUBIC, center=(big.size[0] / 2, 0))
        xx = x + (k * 2 - 1) * gap * s
        safe_paste(w, img, xx, hip - lift + img.size[1] / 2)


# ------------------------------------------------------------------ Nico
def nico_face(c, cx, cy, face):
    if face in ('calm', 'giggle'):
        closed_eyes(c, cx, cy - 20, 82)
        for side in (-1, 1):
            paste(c, custom(80, 46, lambda d, s: d.ellipse([0, 0, 80 * s, 46 * s], fill=140), (255, 110, 110), flat_=True), cx + side * 135, cy + 55)
        paste(c, custom(120, 62, lambda d, s: d.chord([0, -62 * s, 120 * s, 62 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, cy + 112)
    elif face == 'blank':
        for side in (-1, 1):
            paste(c, ellipse(98, 108, (255, 255, 255), bevel=12, spec=0.4), cx + side * 82, cy - 20)
            paste(c, ellipse(34, 40, INK, bevel=6, spec=1.0), cx + side * 82 + side * 14, cy - 24 + side * 8)
            paste(c, rrect(70, 18, 9, N_HAIR, angle=-side * 14, bevel=4), cx + side * 82, cy - 104)
        paste(c, rrect(66, 18, 9, MOUTH, angle=8, bevel=3, spec=0.1), cx, cy + 112)
    elif face in ('sad', 'soft'):
        milo_face(c, cx, cy, 'sad')
        if face == 'sad':
            paste(c, custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, cy + 120)
        else:
            paste(c, custom(90, 36, lambda d, s: d.arc([0, -34 * s, 90 * s, 32 * s], 20, 160, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, cy + 112)
    elif face == 'talk':
        milo_face(c, cx, cy, 'sad')
        paste(c, ellipse(84, 64, MOUTH, bevel=10, spec=0.2), cx, cy + 116)
    elif face == 'polite':   # friendly, no recognition
        for side in (-1, 1):
            paste(c, ellipse(62, 78, INK, bevel=10, spec=0.9), cx + side * 82, cy - 20)
            glint(c, cx + side * 82 - 11, cy - 36, 10)
        paste(c, rrect(70, 20, 10, N_HAIR, angle=10, bevel=4), cx - 82, cy - 104)
        paste(c, rrect(70, 20, 10, N_HAIR, angle=-4, bevel=4), cx + 82, cy - 84)
        paste(c, rrect(70, 18, 9, MOUTH, angle=6, bevel=4, spec=0.1), cx, cy + 112)
    elif face == 'determined':
        for side in (-1, 1):
            paste(c, ellipse(60, 70, INK, bevel=10, spec=0.9, shin=60), cx + side * 82, cy - 14)
            glint(c, cx + side * 82 - 10, cy - 28, 10)
            paste(c, rrect(84, 24, 11, N_HAIR, angle=side * 20, bevel=4), cx + side * 82, cy - 70)
        paste(c, rrect(100, 20, 10, MOUTH, bevel=4, spec=0.1), cx, cy + 115)
    else:
        milo_face(c, cx, cy, face)


@lru_cache(maxsize=32)
def nico_head(face='happy'):
    W, H = 720, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 470
    for side in (-1, 1):
        paste(c, ellipse(74, 92, N_SKIN), cx + side * 198, cy + 14)
    paste(c, rrect(390, 350, 120, N_SKIN, bevel=60), cx, cy)
    for dx, dy, r in ((-192, -92, 92), (192, -92, 92), (-120, -128, 96), (-40, -140, 96), (45, -138, 98), (125, -126, 94)):
        paste(c, ellipse(r, r, N_HAIR, bevel=24, spec=0.45), cx + dx, cy + dy)
    # beanie
    dome = custom(440, 260, lambda d, s: d.chord([0, 0, 440 * s, 500 * s], 180, 360, fill=255), BEAN, bevel=64, spec=0.35)
    paste(c, dome, cx, cy - 258)
    for k in range(-3, 4):
        paste(c, rrect(12, 170 - abs(k) * 16, 6, BEAN_D, angle=-k * 5, bevel=4, spec=0.1), cx + k * 54, cy - 258 + abs(k) * 12)
    paste(c, rrect(460, 92, 42, BEAN_D, bevel=26, spec=0.35), cx, cy - 168)
    for k in range(-5, 6):
        paste(c, rrect(10, 70, 5, (200, 92, 14), bevel=3, spec=0.05), cx + k * 39, cy - 168)
    rnd = random.Random(4)
    for k in range(12):
        a = k / 12 * 6.283
        paste(c, ellipse(62, 62, CUFF, bevel=16, spec=0.15, amb=0.66), cx + math.cos(a) * 44, cy - 398 + math.sin(a) * 40)
    paste(c, ellipse(96, 92, CUFF, bevel=26, spec=0.2, amb=0.66), cx, cy - 400)
    if face == 'back':
        paste(c, rrect(384, 250, 100, N_HAIR, bevel=50, spec=0.35), cx, cy - 20)
        return c
    nico_face(c, cx, cy, face)
    for side in (-1, 1):  # freckles
        for dx, dy in ((-24, 0), (0, 12), (22, -2)):
            paste(c, custom(11, 11, lambda d, s: d.ellipse([0, 0, 11 * s, 11 * s], fill=170), (140, 82, 52), flat_=True), cx + side * 112 + dx, cy + 44 + dy)
    paste(c, ellipse(46, 36, (188, 122, 86), bevel=12, spec=0.5), cx, cy + 44)
    return c


@lru_cache(maxsize=48)
def nico_body(arms=(8, 8), notes=False, worn=False):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(88, 190, 36, LEGS, bevel=22), cx + side * 60, 610)
        paste(c, rrect(116, 120, 34, BOOTS, bevel=22, spec=0.5), cx + side * 62, 690)
        paste(c, rrect(124, 34, 16, CUFF, bevel=10, spec=0.2), cx + side * 62, 640)
        paste(c, rrect(148, 66, 32, (88, 54, 36), bevel=18, spec=0.6), cx + side * 70, 726)
    la, ra = arms
    for side, a in ((-1, la), (1, ra)):
        spr, (hx, hy) = arm_sprite(200, 104, PUFF_D, side * a, N_SKIN, 46)
        paste(c, spr, cx + side * 158, 330)
        r = math.radians(side * a)
        for q in (70, 140):  # puffer seams
            paste(c, rrect(100, 10, 5, (34, 82, 156), angle=side * a, bevel=3, spec=0.1), cx + side * 158 + math.sin(r) * q, 330 + math.cos(r) * q)
        if notes:
            for q, col in ((40, (255, 236, 110)), (105, (170, 240, 170)), (170, (255, 190, 215))):
                n = note_paper(col).rotate(side * a + (q % 3) * 6 - 6, expand=True, resample=Image.BICUBIC)
                paste(c, n, cx + side * 158 + math.sin(r) * q, 330 + math.cos(r) * q)
        if worn and side > 0:
            m = mitt_body('happy', False).resize((150, 180), Image.LANCZOS).rotate(180 + a, expand=True, resample=Image.BICUBIC)
            paste(c, m, cx + side * 158 + hx * 1.12, 330 + hy * 1.12)
    for k, (w_, y) in enumerate(((330, 330), (356, 420), (366, 510))):
        paste(c, rrect(w_, 126, 56, PUFF, bevel=36, spec=0.55), cx, y)
    paste(c, rrect(14, 290, 7, (235, 240, 250), bevel=4, spec=0.8), cx, 430)
    paste(c, rrect(250, 76, 38, RED_D if False else (92, 196, 150), bevel=24, spec=0.35), cx, 268)  # scarf
    paste(c, rrect(74, 190, 30, (92, 196, 150), angle=6, bevel=20, spec=0.35), cx - 78, 370)
    for k in range(2):
        paste(c, rrect(76, 18, 8, (250, 250, 240), angle=6, bevel=4), cx - 78 + k * 4, 400 + k * 34)
    if notes:
        paste(c, note_paper((255, 236, 110)).resize((90, 90)).rotate(-8, expand=True), cx + 90, 400)
        paste(c, note_paper((170, 225, 255)).resize((90, 90)).rotate(10, expand=True), cx + 30, 510)
    return c


def nico(face='happy', arms=(8, 8), tilt=0.0, notes=False, worn=False):
    body = nico_body(tuple(int(a) for a in arms), notes, worn)
    head = nico_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 + 40)
    paste(c, head, W // 2, H - 820 - 10)
    return c


NH = 740   # Nico's face centre above feet


@lru_cache(maxsize=8)
def note_paper(col=(255, 236, 110)):
    c = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    paste(c, rrect(78, 78, 6, col, bevel=5, spec=0.1, amb=0.7), 40, 40)
    d = ImageDraw.Draw(c)
    for k in range(3):
        d.line([(16, 22 + k * 17), (62 - (k % 2) * 16, 22 + k * 17)], fill=(80, 80, 120, 255), width=5)
    return c


# ------------------------------------------------------------------ Mitt
@lru_cache(maxsize=32)
def mitt_body(mood='happy', cuff_legs=True, other=False, wave=0):
    """Red knitted mitten, fingers up, cuff down. 500x600. other = the (angry) twin, mirrored thumb."""
    W, H = 500, 600
    col, cd = (RED, RED_D)
    def fn(d, s):
        d.rounded_rectangle([110 * s, 30 * s, 370 * s, 480 * s], 125 * s, fill=255)
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    th = rrect(120, 240, 58, col, angle=-38 - wave, bevel=34, spec=0.35)
    paste(c, th, 400 + wave * 0.5, 285 - wave * 1.2)
    body = custom(W, H, fn, col, bevel=64, spec=0.4)
    # knit texture
    a = np.array(body); m = a[..., 3].copy()
    for row in range(16):
        for k in range(9):
            x, y = 128 + k * 28, 50 + row * 28
            for sd in (-1, 1):
                cv2.line(a, (x + sd * 11, y), (x, y + 13), (cd[0], cd[1], cd[2], 255), 3, cv2.LINE_AA)
    a[..., 3] = m
    b2 = Image.fromarray(a)
    body = Image.blend(body, b2, 0.45)
    c.alpha_composite(body)
    paste(c, rrect(300, 110, 46, CUFF, bevel=30, spec=0.2, amb=0.6), 240, 480)
    for k in range(-4, 5):
        paste(c, rrect(9, 88, 4, (214, 206, 200), bevel=3, spec=0.05), 240 + k * 31, 480)
    if other:
        c = c.transpose(Image.FLIP_LEFT_RIGHT)
    fx = 240 if not other else 260
    for dx, dy, r in ((0, 0, 0),):
        pass
    # white heart on the chest
    for q in (-1, 1):
        paste(c, ellipse(46, 46, CUFF, bevel=8, spec=0.2), fx + q * 17, 366)
    paste(c, poly([(0, 0), (74, 0), (37, 48)], CUFF, bevel=6, spec=0.1)[0], fx, 394)
    eyes(c, fx, 190, 58, 84, mood)
    mouth(c, fx, 282, 84, mood if mood not in ('worried',) else 'sad')
    for sd in (-1, 1):
        paste(c, custom(50, 28, lambda d, s: d.ellipse([0, 0, 50 * s, 28 * s], fill=170), (255, 140, 150), flat_=True), fx + sd * 104, 258)
    return c


def mitt_sprite(mood='happy'):
    c = Image.new('RGBA', (500, 800), (0, 0, 0, 0))
    draw_legs(c, 240, 520, 1.0, 0, 0, gap=58, col=RED_D, shoe=(255, 200, 60), ln=130, th=30, sh=84)
    c.alpha_composite(mitt_body(mood))
    return c


# ------------------------------------------------------------------ Mister Blank
def blank_face(c, cx, cy, face):
    ey = cy - 16
    if face in ('happy', 'laugh'):
        closed_eyes(c, cx, ey, 66, w=66, thick=10, col=(70, 74, 92))
    else:
        big = 1.25 if face == 'shock' else 1.0
        dy = 14 if face in ('down', 'sad') else 0
        for sd in (-1, 1):
            paste(c, ellipse(int(40 * big), int(50 * big), (66, 92, 132), bevel=8, spec=1.0), cx + sd * 64, ey + dy)
            glint(c, cx + sd * 64 - 8, ey - 10 + dy, 7)
            if face == 'smug':
                paste(c, custom(54, 30, lambda d, s: d.rectangle([0, 0, 999, 999], fill=255), (232, 208, 196), flat_=True), cx + sd * 64, ey - 22)
            if face == 'down':
                paste(c, custom(60, 34, lambda d, s: d.chord([0, 0, 60 * s, 68 * s], 180, 360, fill=255), (232, 208, 196), flat_=True), cx + sd * 64, ey - 4)
            if face == 'sad':
                paste(c, ellipse(22, 36, (120, 180, 255), spec=1.0), cx + sd * 74, ey + 64)
    for sd in (-1, 1):  # round glasses
        g = custom(112, 112, lambda d, s: d.ellipse([5 * s, 5 * s, 107 * s, 107 * s], outline=255, width=int(9 * s)), (150, 158, 178), bevel=4, spec=0.9)
        paste(c, g, cx + sd * 64, ey)
        an = {'smug': sd * 10, 'shock': -sd * 8, 'sad': -sd * 18, 'down': -sd * 16, 'soft': -sd * 10}.get(face, 0)
        paste(c, rrect(74, 15, 7, (186, 190, 204), angle=an, bevel=4), cx + sd * 64, ey - 78 - (10 if face == 'shock' else 0))
    paste(c, rrect(24, 9, 4, (150, 158, 178), bevel=3), cx, ey)
    paste(c, ellipse(40, 54, (238, 206, 194), bevel=12, spec=0.5), cx, cy + 46)
    my = cy + 106
    if face == 'smug':
        paste(c, custom(120, 44, lambda d, s: d.arc([0, -44 * s, 120 * s, 38 * s], 15, 165, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, my)
    elif face in ('happy', 'laugh'):
        paste(c, custom(130, 70, lambda d, s: d.chord([0, -70 * s, 130 * s, 70 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my)
        paste(c, ellipse(64, 26, (240, 110, 120), bevel=6), cx, my + 18)
    elif face == 'shock':
        paste(c, ellipse(60, 70, MOUTH, bevel=10), cx, my)
    elif face == 'soft':
        paste(c, custom(84, 34, lambda d, s: d.arc([0, -32 * s, 84 * s, 30 * s], 20, 160, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, my)
    elif face == 'talk':
        paste(c, ellipse(54, 40, MOUTH, bevel=8, spec=0.1), cx, my)
    else:
        paste(c, custom(90, 36, lambda d, s: d.arc([0, 0, 90 * s, 62 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, my + 4)
    for sd in (-1, 1):
        paste(c, custom(60, 34, lambda d, s: d.ellipse([0, 0, 60 * s, 34 * s], fill=90 if face not in ('happy', 'laugh', 'soft') else 170), (255, 140, 150), flat_=True), cx + sd * 118, cy + 56)


B_SH = (180, 770)   # shoulder offset from centre, y in sprite
B_H = 1760
B_ARM = 320
BH = 1285  # face centre above feet


@lru_cache(maxsize=48)
def blank(face='smug', arms=(12, 12), party=False):
    W, H = 1100, B_H
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for sd in (-1, 1):
        paste(c, rrect(96, 560, 36, W_SUIT_D, bevel=24, spec=0.3), cx + sd * 62, 1440)
        paste(c, rrect(160, 64, 30, (232, 235, 244), bevel=18, spec=0.9), cx + sd * 74, 1725)
    for sd, a in ((-1, arms[0]), (1, arms[1])):
        paste(c, arm_sprite(B_ARM, 88, W_SUIT_D, sd * a, B_SKIN, 50)[0], cx + sd * B_SH[0], B_SH[1])
    coat, off = poly([(cx - 165, 690), (cx + 165, 690), (cx + 190, 1290), (cx - 190, 1290)], W_SUIT, bevel=60, spec=0.4, amb=0.56)
    c.alpha_composite(coat, (int(off[0]), int(off[1])))
    paste(c, rrect(390, 120, 58, W_SUIT, bevel=40, spec=0.4, amb=0.56), cx, 728)
    paste(c, rrect(10, 420, 5, (188, 194, 212), bevel=3, spec=0.1), cx, 1060)
    for k in range(3):
        paste(c, ellipse(30, 30, (196, 204, 222), spec=0.9, bevel=7), cx + 30, 920 + k * 110)
    for sd in (-1, 1):
        paste(c, poly([(0, 0), (84, 0), (84, 180)] if sd < 0 else [(0, 0), (84, 0), (0, 180)], (226, 230, 242), bevel=14)[0], cx + sd * 52, 780)
    paste(c, rrect(100, 110, 40, B_SKIN, bevel=22), cx, 660)
    paste(c, bow((206, 214, 232) if not party else (255, 120, 150)).resize((190, 126), Image.LANCZOS), cx, 712)
    cy = B_H - BH
    for sd in (-1, 1):
        paste(c, ellipse(60, 84, B_SKIN), cx + sd * 172, cy + 16)
    paste(c, rrect(336, 400, 140, B_SKIN, bevel=70, spec=0.45), cx, cy)
    # white swoosh hair
    for dx, dy, w_, h_, a in ((-150, -80, 74, 170, 6), (150, -80, 74, 170, -6), (-70, -186, 230, 104, 16), (70, -196, 240, 110, -10), (20, -236, 200, 90, -18)):
        paste(c, rrect(w_, h_, min(w_, h_) / 2 - 1, (250, 251, 255), angle=a, bevel=24, spec=0.4, amb=0.6), cx + dx, cy + dy)
    blank_face(c, cx, cy, face)
    if party:
        hat, off = poly([(0, 260), (110, 0), (220, 260)], (90, 190, 255), bevel=30, spec=0.6)
        hat = hat.copy(); d = ImageDraw.Draw(hat)
        for (x, y) in ((110, 90), (80, 170), (140, 180), (60, 235), (112, 240), (165, 235)):
            d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(255, 225, 80, 255))
        paste(c, hat, cx + 10, cy - 330)
        paste(c, ellipse(70, 70, (255, 110, 140), bevel=18, spec=0.5), cx + 10, cy - 455)
    return c


@lru_cache(maxsize=2)
def pencil():
    """Giant pencil with the biggest eraser in the world on top. Eraser centre 560 px above sprite centre."""
    W, H = 420, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    tip = custom(200, 200, lambda d, s: d.polygon([(0, 0), (200 * s, 0), (100 * s, 200 * s)], fill=255), (246, 214, 166), bevel=26, spec=0.3)
    paste(c, tip, cx, 1390)
    paste(c, poly([(0, 0), (64, 0), (32, 64)], (60, 60, 74), bevel=10, spec=0.6)[0], cx, 1458)
    for dx, col in ((-66, (255, 190, 40)), (0, (255, 214, 70)), (66, (240, 168, 24))):
        paste(c, rrect(72, 880, 10, col, bevel=14, spec=0.5), cx + dx, 860)
    paste(c, rrect(250, 150, 22, (196, 204, 220), bevel=30, spec=0.95), cx, 400)
    for dy in (-40, 0, 40):
        paste(c, rrect(256, 14, 7, (150, 160, 182), bevel=4, spec=0.5), cx, 400 + dy)
    paste(c, rrect(380, 350, 90, PINKE, bevel=70, spec=0.6), cx, 190)
    return c


PEN_C = 560


# ------------------------------------------------------------------ things with legs
@lru_cache(maxsize=16)
def homework(mood='pant'):
    c = Image.new('RGBA', (440, 540), (0, 0, 0, 0))
    paste(c, rrect(400, 500, 22, (255, 254, 246), bevel=16, spec=0.15, amb=0.68), 220, 270)
    d = ImageDraw.Draw(c)
    for k in range(9):
        if k in (3, 4, 5, 6):
            continue
        d.line([(60, 60 + k * 50), (380 - (k % 3) * 50, 60 + k * 50)], fill=(120, 170, 235, 255), width=8)
    f = ImageFont.truetype(FONT, 78)
    d.text((286, 24), 'C+', font=f, fill=(235, 60, 70, 255))
    eyes(c, 210, 250, 66, 92, 'happy' if mood == 'pant' else 'stern')
    mouth(c, 210, 350, 92, mood)
    return c


@lru_cache(maxsize=4)
def pants(mood='determined'):
    """Dad's trousers: eyes on the belt line, run on their own two legs (legs drawn by draw_pants)."""
    c = Image.new('RGBA', (460, 260), (0, 0, 0, 0))
    paste(c, rrect(400, 230, 60, (70, 98, 170), bevel=44, spec=0.35), 230, 140)
    paste(c, rrect(410, 56, 20, (120, 74, 46), bevel=14, spec=0.5), 230, 44)
    paste(c, rrect(70, 60, 12, (250, 210, 80), bevel=10, spec=0.9), 230, 44)
    eyes(c, 230, 130, 70, 92, 'happy')
    mouth(c, 230, 212, 84, 'happy')
    return c


@lru_cache(maxsize=8)
def teeth(open_=0.0, mood='happy'):
    """Grandma's chattering dentures."""
    W, H = 460, 480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = int(open_ * 70)
    paste(c, rrect(300, 120 + g, 40, (110, 34, 50), bevel=10, spec=0.1), 230, 290)
    for yy, sg in ((226 - g, -1), (350 + g, 1)):
        paste(c, rrect(390, 110, 54, (244, 128, 146), bevel=34, spec=0.7), 230, yy)
        for k in range(6):
            paste(c, rrect(54, 70, 18, (255, 255, 250), bevel=12, spec=0.8, amb=0.64), 230 + (k - 2.5) * 56, yy - sg * 42)
    eyes(c, 230, 130 - g, 62, 96, mood)
    return c


@lru_cache(maxsize=4)
def donut(col=(255, 130, 175), bite=False):
    c = Image.new('RGBA', (260, 260), (0, 0, 0, 0))
    def ring(r0, r1):
        return lambda d, s: (d.ellipse([(130 - r1) * s, (130 - r1) * s, (130 + r1) * s, (130 + r1) * s], fill=255), d.ellipse([(130 - r0) * s, (130 - r0) * s, (130 + r0) * s, (130 + r0) * s], fill=0))
    c.alpha_composite(custom(260, 260, ring(36, 124), (224, 160, 90), bevel=26, spec=0.4))
    c.alpha_composite(custom(260, 260, ring(44, 108), col, bevel=20, spec=0.8))
    rnd = random.Random(3)
    for k in range(16):
        a = k / 16 * 6.28; r = rnd.uniform(60, 94)
        paste(c, rrect(24, 9, 4, rnd.choice([(255, 240, 120), (130, 220, 255), (255, 255, 255), (150, 230, 140)]), angle=rnd.uniform(0, 180), bevel=3), 130 + math.cos(a) * r, 130 + math.sin(a) * r)
    if bite:
        a = np.array(c)
        yy, xx = np.mgrid[0:260, 0:260]
        for bx, by in ((250, 60), (225, 20), (262, 110)):
            a[(xx - bx) ** 2 + (yy - by) ** 2 < 46 ** 2] = 0
        c = Image.fromarray(a)
    return c


@lru_cache(maxsize=8)
def face_house(col=(255, 205, 220), mood='worried', seed=0):
    """House whose windows are eyes."""
    c = house(col, False, seed).copy()
    for sd in (-1, 1):
        x = 210 + sd * 103
        paste(c, ellipse(86, 92, (255, 255, 255), bevel=12, spec=0.5), x, 284)
        if mood == 'cheer':
            pass
        paste(c, ellipse(46, 54, INK, bevel=8, spec=1.0), x - sd * 6, 288)
        glint(c, x - sd * 6 - 9, 276, 8)
        if mood == 'worried':
            paste(c, rrect(84, 16, 8, (150, 60, 60), angle=-sd * 18, bevel=4), x, 224)
    return c


@lru_cache(maxsize=4)
def pancakes():
    W, H = 620, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(600, 120, (240, 242, 250), bevel=24, spec=0.7), 310, 440)
    for k in range(6):
        paste(c, ellipse(430 - (k % 2) * 16, 120, (196, 118, 48), bevel=26, spec=0.4), 310 + (k % 3 - 1) * 8, 400 - k * 42)
        paste(c, ellipse(410 - (k % 2) * 16, 92, (246, 190, 104), bevel=26, spec=0.4), 310 + (k % 3 - 1) * 8, 388 - k * 42)
    paste(c, ellipse(320, 70, (206, 112, 24), bevel=18, spec=1.0, shin=40), 316, 172)
    for x, h in ((200, 130), (270, 70), (410, 150)):
        paste(c, rrect(40, h, 20, (206, 112, 24), bevel=12, spec=1.0), x, 180 + h / 2)
    paste(c, rrect(100, 60, 14, (255, 238, 130), angle=10, bevel=14, spec=0.8), 316, 140)
    return c


@lru_cache(maxsize=2)
def sandwich():
    W, H = 500, 500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    def slice_(col, b):
        m = mask(400, 400, lambda d, s: (d.rounded_rectangle([20 * s, 90 * s, 380 * s, 390 * s], 46 * s, fill=255), d.ellipse([6 * s, 10 * s, 220 * s, 200 * s], fill=255), d.ellipse([180 * s, 10 * s, 394 * s, 200 * s], fill=255), d.rectangle([120 * s, 14 * s, 280 * s, 150 * s], fill=255)))
        return shade(m, col, bevel=b, spec=0.3)
    paste(c, slice_((190, 120, 60), 24), 290, 218)
    for k in range(7):
        paste(c, ellipse(70, 96, (120, 204, 90), angle=20, bevel=14, spec=0.5), 448, 120 + k * 50)
    paste(c, rrect(60, 330, 20, (255, 206, 70), bevel=12), 430, 260)
    paste(c, rrect(50, 310, 20, (236, 110, 110), bevel=12), 408, 262)
    paste(c, slice_((196, 126, 64), 20), 214, 240)
    paste(c, slice_((252, 222, 166), 20).resize((350, 350), Image.LANCZOS), 214, 242)
    eyes(c, 214, 210, 72, 92, 'angry')
    mouth(c, 214, 320, 100, 'sad')
    return c


@lru_cache(maxsize=4)
def teddy(mood='happy'):
    W, H = 460, 600
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    br, lt = (186, 124, 70), (232, 186, 130)
    for sd in (-1, 1):
        paste(c, ellipse(130, 130, br, bevel=30), 230 + sd * 120, 90)
        paste(c, ellipse(76, 76, lt, bevel=16), 230 + sd * 120, 94)
        paste(c, ellipse(110, 170, br, angle=sd * 30, bevel=30), 230 + sd * 140, 390)
        paste(c, ellipse(130, 130, br, bevel=34), 230 + sd * 90, 530)
    paste(c, ellipse(290, 300, br, bevel=70, spec=0.3), 230, 420)
    paste(c, ellipse(180, 190, lt, bevel=40, spec=0.2), 230, 430)
    paste(c, ellipse(330, 290, br, bevel=70, spec=0.35), 230, 180)
    paste(c, ellipse(150, 110, lt, bevel=30, spec=0.3), 230, 232)
    eyes(c, 230, 150, 66, 62, mood)
    paste(c, ellipse(48, 34, INK, bevel=8, spec=0.9), 230, 206)
    mouth(c, 230, 250, 50, 'soft' if mood != 'sad' else 'sad')
    return c


@lru_cache(maxsize=4)
def umbrella(col=(120, 90, 220), mood='happy'):
    """Standing closed-top umbrella thing with eyes."""
    W, H = 520, 720
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(22, 400, 11, (90, 90, 110), bevel=7, spec=0.8), 260, 380)
    m = mask(500, 270, lambda d, s: (d.chord([0, 0, 500 * s, 500 * s], 180, 360, fill=255), [d.ellipse([(k * 125 + 4) * s, 222 * s, (k * 125 + 121) * s, 290 * s], fill=0) for k in range(4)]))
    paste(c, shade(m, col, bevel=48, spec=0.7), 260, 165)
    eyes(c, 260, 160, 66, 84, mood)
    hk = custom(120, 110, lambda d, s: d.arc([10 * s, -60 * s, 110 * s, 80 * s], 0, 180, fill=255, width=int(24 * s)), (150, 96, 56), bevel=9, spec=0.6)
    paste(c, hk, 222, 612)
    return c


@lru_cache(maxsize=2)
def white_cat():
    W, H = 560, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wh = (250, 251, 255)
    paste(c, custom(220, 300, lambda d, s: d.arc([-120 * s, 20 * s, 190 * s, 290 * s], -80, 100, fill=255, width=int(54 * s)), wh, bevel=18, amb=0.6), 450, 440)
    paste(c, ellipse(330, 370, wh, bevel=80, spec=0.3, amb=0.6), 270, 430)
    for sd in (-1, 1):
        paste(c, ellipse(110, 80, wh, bevel=24, amb=0.6), 270 + sd * 76, 580)
        ear = poly([(0, 120), (55, 0), (120, 110)], wh, bevel=20, amb=0.6)[0]
        paste(c, ear if sd < 0 else ear.transpose(Image.FLIP_LEFT_RIGHT), 270 + sd * 108, 80)
    paste(c, ellipse(340, 280, wh, bevel=70, spec=0.35, amb=0.6), 270, 190)
    eyes(c, 270, 178, 72, 76, 'happy')
    paste(c, poly([(0, 0), (40, 0), (20, 24)], (255, 170, 185), bevel=6)[0], 270, 226)
    paste(c, custom(70, 24, lambda d, s: (d.arc([0, -22 * s, 36 * s, 22 * s], 10, 170, fill=255, width=int(6 * s)), d.arc([34 * s, -22 * s, 70 * s, 22 * s], 10, 170, fill=255, width=int(6 * s))), (120, 110, 130), flat_=True), 270, 254)
    return c


@lru_cache(maxsize=4)
def sign(text='LOST & FOUND', w=900, col=(255, 206, 70), tc=(90, 50, 40), size=100):
    c = Image.new('RGBA', (w, 220), (0, 0, 0, 0))
    paste(c, rrect(w - 10, 200, 40, (150, 96, 56), bevel=26, spec=0.4), w // 2, 110)
    paste(c, rrect(w - 50, 160, 28, col, bevel=18, spec=0.3), w // 2, 110)
    f = ImageFont.truetype(FONT, size)
    d = ImageDraw.Draw(c); bb = d.textbbox((0, 0), text, font=f)
    d.text((w / 2 - (bb[0] + bb[2]) / 2, 110 - (bb[1] + bb[3]) / 2), text, font=f, fill=tc + (255,))
    return c


@lru_cache(maxsize=2)
def door(col=(150, 96, 60)):
    c = Image.new('RGBA', (620, 1300), (0, 0, 0, 0))
    paste(c, rrect(620, 1300, 30, tuple(int(v * 0.7) for v in col), bevel=26, spec=0.2), 310, 650)
    paste(c, rrect(540, 1250, 20, col, bevel=26, spec=0.3), 310, 675)
    for y, h in ((360, 460), (930, 520)):
        paste(c, rrect(400, h, 30, tuple(int(v * 1.1) for v in col), bevel=24, spec=0.3), 310, y)
    paste(c, ellipse(70, 70, (250, 205, 80), bevel=18, spec=1.0), 510, 700)
    return c


@lru_cache(maxsize=2)
def tooth_sign():
    c = Image.new('RGBA', (420, 460), (0, 0, 0, 0))
    m = mask(400, 440, lambda d, s: (d.rounded_rectangle([20 * s, 20 * s, 380 * s, 270 * s], 110 * s, fill=255), d.rounded_rectangle([40 * s, 150 * s, 170 * s, 430 * s], 62 * s, fill=255), d.rounded_rectangle([230 * s, 150 * s, 360 * s, 430 * s], 62 * s, fill=255)))
    paste(c, shade(m, (255, 255, 252), bevel=50, spec=0.8, amb=0.62), 210, 230)
    eyes(c, 210, 150, 64, 70, 'cheer')
    mouth(c, 210, 220, 80, 'happy')
    return c


@lru_cache(maxsize=2)
def dentist_chair():
    c = Image.new('RGBA', (1100, 800), (0, 0, 0, 0))
    cc = (90, 200, 200)
    paste(c, ellipse(460, 90, (190, 196, 212), bevel=22, spec=0.8), 560, 740)
    paste(c, rrect(90, 260, 30, (190, 196, 212), bevel=22, spec=0.8), 560, 620)
    paste(c, rrect(640, 130, 60, cc, bevel=36, spec=0.6), 640, 480)
    paste(c, rrect(150, 480, 66, cc, angle=24, bevel=40, spec=0.6), 290, 290)
    paste(c, rrect(150, 100, 46, cc, angle=24, bevel=26, spec=0.6), 190, 80)
    paste(c, rrect(120, 260, 50, cc, angle=20, bevel=34, spec=0.6), 960, 590)
    return c


if __name__ == '__main__':
    it = [('nico_' + f, nico(f)) for f in ('happy', 'blank', 'polite', 'soft', 'shock', 'determined')] + [('notes', nico('determined', (30, 30), notes=True)), ('worn', nico('happy', (8, 150), worn=True))]
    it += [('mitt_' + m, mitt_sprite(m)) for m in ('happy', 'cheer', 'sad', 'shock', 'worried')] + [('other', mitt_body('angry', other=True))]
    it += [('bl_' + f, blank(f)) for f in ('smug', 'shock', 'down', 'sad', 'soft', 'talk')] + [('party', blank('laugh', (140, 140), True)), ('pencil', pencil())]
    it += [('hw', homework()), ('pants', pants()), ('teeth', teeth()), ('teeth1', teeth(1.0)), ('donut', donut()), ('bite', donut(bite=True)), ('fh', face_house()), ('pan', pancakes()), ('sand', sandwich()), ('ted', teddy()), ('umb', umbrella()), ('cat', white_cat()), ('sign', sign()), ('door', door()), ('tooth', tooth_sign()), ('chair', dentist_chair()), ('dadb', adult('dad', boxers=True)), ('bakerb', adult('baker', face='blank')), ('gum', adult('grandma', face='gum')), ('laugh', adult('mayor', face='laugh'))]
    c = Image.new('RGBA', (11 * 180, 4 * 320), (150, 190, 220, 255)); d = ImageDraw.Draw(c)
    for i, (n, s) in enumerate(it):
        x, yy = i % 11 * 180, i // 11 * 320
        d.text((x + 4, yy + 2), n, fill=(0, 0, 0)); s = s.copy(); s.thumbnail((174, 300)); c.alpha_composite(s, (x + 3, yy + 16))
    c.convert('RGB').save('/tmp/cast.jpg')
