"""Tummy-roar cast: Ollie (hero), Crumb (toast), Baron Gobble (villain), props."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from toy import *
from chars import arm_sprite, milo_face, house
from ys_cast import (FONT, MOUTH, closed_eyes, sleepy_eyes, yawn_mouth, adult, skid, dog, moon_spr, soup_pot, board,
                     A_HEAD, zzz_spr)

O_SKIN = (196, 136, 98)
O_HAIR = (55, 35, 30)
O_HAIR_L = (80, 55, 45)
SHIRT = (90, 205, 160)
SHIRT_D = (60, 170, 130)
OVER = (255, 150, 50)
OVER_D = (225, 115, 30)
SHOES = (250, 215, 60)
CRUST = (200, 125, 55)
CRUST_D = (165, 95, 40)
BREAD = (250, 220, 150)
BUTTER = (255, 235, 110)
B_SUIT = (130, 70, 160)
B_SUIT_D = (100, 50, 130)
B_CAPE = (200, 40, 70)
B_SKIN = (245, 200, 170)
B_MUST = (70, 50, 45)
SILVER_ = (205, 210, 225)


def ollie_face(c, cx, cy, face):
    if face == 'roar':  # embarrassed squeeze while the tummy roars
        closed_eyes(c, cx, cy - 20, 82)
        paste(c, custom(120, 50, lambda d, s: d.arc([0, 0, 120 * s, 90 * s], 200, 340, fill=255, width=int(12 * s)), MOUTH, flat_=True), cx, cy + 120)
        for side in (-1, 1):
            paste(c, custom(80, 46, lambda dd, s: dd.ellipse([0, 0, 80 * s - 1, 46 * s - 1], fill=170), (255, 90, 110), flat_=True), cx + side * 135, cy + 55)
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


@lru_cache(maxsize=32)
def ollie_head(face='happy'):
    W, H = 720, 720
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 430
    rnd = random.Random(7)
    # curly hair puffs behind
    for k in range(13):
        a = math.pi + k / 12 * math.pi
        paste(c, ellipse(150, 150, O_HAIR, bevel=40, spec=0.35), cx + 215 * math.cos(a), cy - 40 + 190 * math.sin(a))
    for side in (-1, 1):
        paste(c, ellipse(70, 90, O_SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, O_SKIN, bevel=60), cx, cy)
    for k in range(-2, 3):
        paste(c, ellipse(120, 110, O_HAIR_L if k % 2 else O_HAIR, bevel=34, spec=0.4), cx + k * 82, cy - 165 + abs(k) * 12)
    ollie_face(c, cx, cy, face)
    paste(c, ellipse(44, 32, (165, 105, 75), bevel=12, spec=0.5), cx, cy + 50)
    return c


@lru_cache(maxsize=32)
def ollie_body(arms=(8, 8), belly=0):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(92, 190, 36, OVER_D, bevel=22), cx + side * 60, 610)
        paste(c, rrect(140, 72, 34, SHOES, bevel=20, spec=0.8), cx + side * 68, 720)
        paste(c, rrect(130, 16, 8, (255, 255, 255), bevel=4), cx + side * 68, 748)
    la, ra = arms
    ls_, _ = arm_sprite(200, 88, SHIRT_D, -la, O_SKIN, 48)
    rs_, _ = arm_sprite(200, 88, SHIRT_D, ra, O_SKIN, 48)
    paste(c, ls_, cx - 155, 330)
    paste(c, rs_, cx + 155, 330)
    bw = 330 + belly
    paste(c, rrect(bw, 330, 90, SHIRT, bevel=60, spec=0.5), cx, 430)
    # overalls bib + straps
    paste(c, rrect(bw - 40, 190, 50, OVER, bevel=40, spec=0.5), cx, 520)
    for side in (-1, 1):
        paste(c, rrect(40, 170, 16, OVER, bevel=10), cx + side * 100, 360)
        paste(c, ellipse(36, 36, SHOES, bevel=10, spec=0.9), cx + side * 100, 445)
    # little paw print patch on the bib
    paste(c, ellipse(60, 54, OVER_D, bevel=12), cx, 535)
    for k in (-1, 0, 1):
        paste(c, ellipse(24, 24, OVER_D, bevel=6), cx + k * 30, 495 - (6 if k == 0 else 0))
    return c


def ollie(face='happy', arms=(8, 8), tilt=0.0, belly=0):
    body = ollie_body(tuple(int(a) for a in arms), int(belly))
    head = ollie_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1440
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 - 20)
    return c


O_HEAD = 860
O_BELLY = 330   # tummy centre above feet at s=1


def toast_mask(w, h):
    def fn(d, s):
        r = w * 0.3
        d.ellipse([0, 0, r * 2 * s, r * 2 * s], fill=255)
        d.ellipse([(w - r * 2) * s, 0, w * s, r * 2 * s], fill=255)
        d.rounded_rectangle([0, r * 0.9 * s, w * s, h * s], int(w * 0.12 * s), fill=255)
        d.rectangle([r * s, r * 0.2 * s, (w - r) * s, r * 1.5 * s], fill=255)
        d.ellipse([w * 0.2 * s, -h * 0.02 * s, w * 0.8 * s, h * 0.4 * s], fill=255)
    return mask(w, h, fn)


@lru_cache(maxsize=32)
def crumb(mood='happy'):
    """Crumb: a slice of toast with a golden crust, a butter pat hat, stubby arms and legs."""
    W, H = 560, 640
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(40, 110, 18, CRUST_D, bevel=12), cx + side * 70, 570)
        paste(c, ellipse(80, 44, (200, 60, 70), bevel=14, spec=0.8), cx + side * 80, 615)
    arm_a = 140 if mood == 'cheer' else 25
    for side in (-1, 1):
        a_, _ = arm_sprite(110, 36, CRUST_D, side * arm_a, CRUST, 26)
        paste(c, a_, cx + side * 190, 330)
    paste(c, shade(toast_mask(400, 450), CRUST, bevel=60, spec=0.5), cx, 300)
    paste(c, shade(toast_mask(330, 380), BREAD, bevel=50, spec=0.35, amb=0.6), cx, 318)
    # toasted spots
    rnd = random.Random(2)
    for k in range(6):
        paste(c, ellipse(22, 16, (225, 180, 110)), cx + rnd.uniform(-120, 120), 360 + rnd.uniform(-20, 140))
    # butter pat hat
    paste(c, rrect(120, 60, 16, BUTTER, angle=-8, bevel=18, spec=0.9), cx + 20, 92)
    ey = 270
    if mood in ('cheer', 'calm'):
        closed_eyes(c, cx, ey, 60, w=54, thick=9)
    elif mood == 'sleep':
        sleepy_eyes(c, cx, ey, 60, w=54, thick=9)
    else:
        big = 1.3 if mood in ('shock', 'scared') else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(48 * big), int(58 * big), (35, 25, 30), bevel=8, spec=1.0, shin=60), cx + side * 60, ey)
            glint(c, cx + side * 60 - 8, ey - 12, 8)
        if mood in ('worried', 'sad'):
            for side in (-1, 1):
                paste(c, rrect(56, 12, 6, CRUST_D, angle=side * -20, bevel=4), cx + side * 60, ey - 50)
        if mood == 'sad':
            for side in (-1, 1):
                paste(c, ellipse(20, 32, (120, 180, 255), spec=1.0), cx + side * 64, ey + 50)
    for side in (-1, 1):
        paste(c, custom(48, 26, lambda d, s: d.ellipse([0, 0, 48 * s, 26 * s], fill=150), (255, 110, 120), flat_=True), cx + side * 105, ey + 50)
    my = ey + 85
    if mood in ('happy', 'cheer'):
        paste(c, custom(90, 46, lambda d, s: d.chord([0, -46 * s, 90 * s, 46 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my)
    elif mood in ('shock', 'scared'):
        paste(c, ellipse(46, 56, MOUTH, bevel=10), cx, my + 6)
    elif mood == 'sleep':
        paste(c, ellipse(30, 26, MOUTH, bevel=6), cx, my)
    else:
        paste(c, custom(64, 26, lambda d, s: d.arc([0, 0, 64 * s, 44 * s], 200, 340, fill=255, width=int(8 * s)), MOUTH, flat_=True), cx, my)
    return c


@lru_cache(maxsize=4)
def fork_spr(bent=False):
    W, H = 260, 1100
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, rrect(60, 600, 30, SILVER_, bevel=18, spec=1.0), cx, 780)
    paste(c, rrect(200, 120, 40, SILVER_, bevel=26, spec=1.0), cx, 430)
    for k in (-1, 0, 1):
        paste(c, rrect(40, 320, 20, SILVER_, bevel=12, spec=1.0), cx + k * 75 * (1.3 if bent else 1), 240)
    if bent:
        c = c.rotate(0)
    return c


@lru_cache(maxsize=48)
def gobble(face='grin', hat=True, cape=True, mustache='normal', fork=True, belly=1.0):
    """Baron Gobble: huge round belly in a purple suit, red cape, top hat, curly mustache, napkin, giant fork."""
    W, H = 1700, 2700
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    top = 500
    if cape:
        cp, off = poly([(cx - 260, top + 520), (cx + 260, top + 520), (cx + 560, top + 1950), (cx - 560, top + 1950)], B_CAPE, bevel=50, spec=0.4)
        c.alpha_composite(cp, (int(off[0]), int(off[1])))
    for side in (-1, 1):
        paste(c, rrect(120, 330, 50, B_SUIT_D, bevel=30), cx + side * 130, top + 1880)
        paste(c, rrect(230, 100, 46, (40, 30, 35), bevel=26, spec=0.8), cx + side * 150, top + 2060)
    bw, bh = int(1000 * belly), int(1000 * (0.5 + 0.5 * belly))
    paste(c, ellipse(bw, bh, B_SUIT, bevel=200, spec=0.55), cx, top + 1250)
    paste(c, ellipse(int(bw * 0.55), int(bh * 0.7), (180, 140, 200), bevel=110, spec=0.4), cx, top + 1300)
    for k in range(4):
        paste(c, ellipse(46, 46, (250, 200, 70), bevel=12, spec=0.9), cx, top + 1030 + k * 130)
    # arms
    la = 30
    ls_, _ = arm_sprite(520, 130, B_SUIT_D, -la, B_SKIN, 80)
    paste(c, ls_, cx - int(bw * 0.42), top + 900)
    if fork:
        rs_, (hx, hy) = arm_sprite(480, 130, B_SUIT_D, 160, B_SKIN, 80)
        paste(c, rs_, cx + int(bw * 0.42), top + 900)
        fx, fy = cx + int(bw * 0.42) + hx, top + 900 + hy
        f_ = fork_spr()
        paste(c, f_, fx, fy - 60)
        paste(c, ellipse(170, 170, B_SKIN, bevel=40), fx, fy)
    else:
        rs_, _ = arm_sprite(520, 130, B_SUIT_D, la, B_SKIN, 80)
        paste(c, rs_, cx + int(bw * 0.42), top + 900)
    # head
    hy = top + 380
    paste(c, ellipse(470, 440, B_SKIN, bevel=110, spec=0.4), cx, hy)
    for side in (-1, 1):
        paste(c, ellipse(80, 110, B_SKIN), cx + side * 230, hy + 10)
    # napkin bib
    nap, noff = poly([(cx - 170, hy + 200), (cx + 170, hy + 200), (cx, hy + 480)], (255, 255, 255), bevel=26, spec=0.3)
    c.alpha_composite(nap, (int(noff[0]), int(noff[1])))
    paste(c, ellipse(70, 50, (255, 255, 255), bevel=14), cx - 70, hy + 200)
    paste(c, ellipse(70, 50, (255, 255, 255), bevel=14), cx + 70, hy + 200)
    ey = hy - 50
    if face in ('laugh', 'happy', 'lick'):
        closed_eyes(c, cx, ey, 85, w=70, thick=12)
    else:
        big = 1.35 if face == 'shock' else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(60 * big), int(68 * big), (25, 22, 28), bevel=10, spec=0.9, shin=60), cx + side * 85, ey)
            glint(c, cx + side * 85 - 10, ey - 14, 9)
        if face in ('sad', 'cry'):
            for side in (-1, 1):
                paste(c, ellipse(34, 56, (120, 180, 255), spec=1.0), cx + side * 92, ey + 80)
            if face == 'cry':
                for side in (-1, 1):
                    paste(c, rrect(26, 200, 13, (140, 195, 255), bevel=8, spec=0.9), cx + side * 92, ey + 170)
    bang = {'grin': 24, 'grump': 28, 'sad': -20, 'cry': -22, 'shock': -14, 'laugh': -8, 'happy': -8, 'lick': 10}.get(face, 0)
    for side in (-1, 1):
        paste(c, rrect(130, 36, 16, B_MUST, angle=side * bang, bevel=10), cx + side * 88, ey - 82)
    paste(c, ellipse(110, 95, (240, 150, 140), bevel=30, spec=0.7), cx, hy + 50)  # nose
    my = hy + 150
    if face == 'grin':
        paste(c, custom(200, 90, lambda d, s: d.chord([0, -90 * s, 200 * s, 90 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 10)
        paste(c, rrect(170, 24, 8, (255, 255, 255), bevel=4), cx, my - 18)
    elif face in ('laugh', 'happy'):
        paste(c, custom(180, 100, lambda d, s: d.chord([0, -100 * s, 180 * s, 100 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 14)
        paste(c, ellipse(80, 40, (240, 110, 120), bevel=10), cx, my + 40)
    elif face == 'lick':
        paste(c, custom(160, 70, lambda d, s: d.chord([0, -70 * s, 160 * s, 70 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 10)
        paste(c, ellipse(70, 90, (240, 110, 130), bevel=20, spec=0.6), cx + 40, my + 50)
    elif face == 'shock':
        paste(c, ellipse(90, 100, MOUTH, bevel=12), cx, my + 14)
    elif face in ('sad', 'cry'):
        paste(c, custom(130, 46, lambda d, s: d.arc([0, 0, 130 * s, 80 * s], 200, 340, fill=255, width=int(12 * s)), MOUTH, flat_=True), cx, my + 24)
    else:
        paste(c, custom(130, 46, lambda d, s: d.arc([0, 0, 130 * s, 80 * s], 200, 340, fill=255, width=int(12 * s)), MOUTH, flat_=True), cx, my + 24)
    # mustache
    if mustache != 'none':
        up = {'normal': 0, 'flap': -35, 'curl': 40, 'droop': -20}[mustache]
        for side in (-1, 1):
            m_ = custom(220, 90, lambda d, s: d.ellipse([0, 0, 220 * s, 90 * s], fill=255), B_MUST, bevel=24, spec=0.5)
            m_ = m_.rotate(side * (12 + up * 0.5), resample=Image.BICUBIC, expand=True)
            paste(c, m_, cx + side * 105, my - 40)
            paste(c, ellipse(70, 70, B_MUST, bevel=16, spec=0.5), cx + side * 215, my - 70 - up)
    if hat:
        paste(c, rrect(300, 330, 34, (40, 35, 50), bevel=34, spec=0.6), cx, hy - 370)
        paste(c, rrect(270, 46, 10, (250, 200, 70), bevel=10), cx, hy - 260)
        paste(c, ellipse(460, 80, (40, 35, 50), bevel=24, spec=0.7), cx, hy - 215)
    return c  # feet bottom (~top+2110); head centre ~ 1730 above feet at s=1


GB_FEET = 500 + 2110
GB_HEAD = GB_FEET - 880   # y of head centre in sprite
GB_BELLY = GB_FEET - 1750


@lru_cache(maxsize=2)
def top_hat():
    c = Image.new('RGBA', (500, 460), (0, 0, 0, 0))
    paste(c, rrect(300, 330, 34, (40, 35, 50), bevel=34, spec=0.6), 250, 200)
    paste(c, rrect(270, 46, 10, (250, 200, 70), bevel=10), 250, 310)
    paste(c, ellipse(460, 80, (40, 35, 50), bevel=24, spec=0.7), 250, 360)
    return c


@lru_cache(maxsize=2)
def cape_spr():
    cp, off = poly([(240, 0), (500, 0), (800, 1100), (0, 1100)], B_CAPE, bevel=50, spec=0.4)
    return cp


@lru_cache(maxsize=8)
def book_spr(i=0):
    cols = [(230, 80, 90), (80, 150, 230), (90, 200, 120), (250, 190, 60), (170, 100, 220)]
    c = Image.new('RGBA', (180, 240), (0, 0, 0, 0))
    paste(c, rrect(170, 230, 16, cols[i % 5], bevel=16, spec=0.6), 90, 120)
    paste(c, rrect(24, 230, 8, tuple(int(v * 0.75) for v in cols[i % 5]), bevel=6), 18, 120)
    paste(c, rrect(100, 20, 6, (255, 255, 240), bevel=4), 100, 80)
    return c


@lru_cache(maxsize=2)
def shelf(full=True):
    W, H = 1300, 1500
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(W, H, 30, (150, 100, 65), bevel=30), W // 2, H // 2)
    paste(c, rrect(W - 80, H - 80, 20, (110, 70, 45), bevel=10, spec=0.1), W // 2, H // 2)
    for r in range(4):
        y = 340 + r * 350
        paste(c, rrect(W - 60, 40, 10, (170, 115, 75), bevel=10), W // 2, y)
        if full:
            for k in range(9):
                b = book_spr(k + r * 2).resize((110, 150 + (k * 13 % 50)))
                paste(c, b, 150 + k * 125, y - 20 - b.size[1] // 2)
    return c


@lru_cache(maxsize=2)
def desk():
    W, H = 900, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for side in (-1, 1):
        paste(c, rrect(70, 420, 20, (130, 85, 55), bevel=14), W // 2 + side * 370, 300)
    paste(c, rrect(900, 90, 30, (190, 125, 80), bevel=24, spec=0.4), W // 2, 70)
    paste(c, rrect(760, 300, 20, (170, 110, 70), bevel=18), W // 2, 260)
    return c


@lru_cache(maxsize=4)
def cake(lit=True):
    W, H = 900, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, ellipse(860, 120, (240, 240, 250), bevel=24, spec=0.6), cx, 820)
    paste(c, rrect(700, 300, 60, (255, 170, 200), bevel=50, spec=0.5), cx, 660)
    paste(c, rrect(520, 240, 50, (255, 235, 245), bevel=40, spec=0.5), cx, 440)
    for k in range(9):
        paste(c, ellipse(70, 60, (255, 255, 255), bevel=16), cx - 320 + k * 80, 520)
    rnd = random.Random(4)
    for k in range(12):
        x = cx - 230 + k * 42
        y = 300 - (k % 3) * 18
        paste(c, rrect(18, 110, 8, [(120, 190, 255), (255, 220, 90), (150, 230, 150)][k % 3], bevel=6), x, y)
        if lit:
            paste(c, ellipse(24, 40, (255, 200, 60), spec=0.8, amb=1.0), x, y - 75)
            paste(c, ellipse(12, 20, (255, 250, 200), amb=1.0), x, y - 70)
        else:
            paste(c, ellipse(14, 30, (200, 200, 210), amb=0.9), x + 6, y - 80)
    paste(c, ellipse(60, 60, (230, 50, 70), bevel=16, spec=0.9), cx, 370)
    return c


@lru_cache(maxsize=2)
def lunchbox(open_=True):
    W, H = 600, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if open_:
        paste(c, rrect(520, 260, 40, (230, 70, 90), bevel=30, spec=0.6), W // 2, 120)
    paste(c, rrect(540, 320, 46, (240, 90, 110), bevel=40, spec=0.6), W // 2, 360)
    if open_:
        paste(c, rrect(460, 60, 20, (120, 30, 50), bevel=10), W // 2, 220)
    paste(c, custom(200, 90, lambda d, s: d.arc([0, 0, 200 * s, 160 * s], 180, 360, fill=255, width=int(22 * s)), (90, 90, 100), bevel=8), W // 2, 230 if not open_ else 30)
    return c


@lru_cache(maxsize=4)
def bread_loaf():
    c = Image.new('RGBA', (360, 220), (0, 0, 0, 0))
    paste(c, ellipse(340, 200, (215, 150, 80), bevel=50, spec=0.6), 180, 110)
    for k in (-1, 0, 1):
        paste(c, rrect(30, 90, 12, (245, 210, 150), angle=30, bevel=6), 180 + k * 80, 90)
    return c


@lru_cache(maxsize=2)
def pie():
    c = Image.new('RGBA', (420, 220), (0, 0, 0, 0))
    paste(c, ellipse(400, 160, (210, 150, 80), bevel=40, spec=0.6), 210, 120)
    paste(c, ellipse(330, 110, (240, 190, 110), bevel=30, spec=0.5), 210, 100)
    for k in range(4):
        paste(c, rrect(250, 18, 8, (210, 150, 80), angle=45 if k % 2 else -45, bevel=6), 210, 100)
    return c


@lru_cache(maxsize=2)
def sock():
    c = Image.new('RGBA', (240, 300), (0, 0, 0, 0))
    paste(c, rrect(110, 220, 40, (250, 250, 250), bevel=20), 90, 120)
    paste(c, rrect(200, 100, 50, (250, 250, 250), bevel=26), 130, 230)
    for k in range(3):
        paste(c, rrect(112, 18, 8, (230, 70, 80), bevel=6), 90, 40 + k * 34)
    return c


@lru_cache(maxsize=2)
def cookie():
    c = ellipse(200, 200, (220, 160, 90), bevel=50, spec=0.5)
    rnd = random.Random(1)
    for k in range(7):
        paste(c, ellipse(30, 26, (90, 55, 35), bevel=8), 100 + rnd.uniform(-60, 60), 100 + rnd.uniform(-60, 60))
    return c


@lru_cache(maxsize=2)
def cupcake():
    c = Image.new('RGBA', (220, 260), (0, 0, 0, 0))
    paste(c, poly([(20, 0), (180, 0), (150, 120), (50, 120)], (120, 190, 255), bevel=16)[0], 110, 200)
    paste(c, ellipse(200, 140, (255, 200, 220), bevel=40, spec=0.6), 110, 110)
    paste(c, ellipse(40, 40, (230, 50, 70), bevel=10, spec=0.9), 110, 40)
    return c


@lru_cache(maxsize=2)
def candy():
    c = Image.new('RGBA', (260, 120), (0, 0, 0, 0))
    for side in (-1, 1):
        paste(c, poly([(0, 0), (60, 30), (0, 60)] if side > 0 else [(60, 0), (0, 30), (60, 60)], (255, 120, 170), bevel=10)[0], 130 + side * 85, 60)
    paste(c, ellipse(130, 100, (255, 90, 150), bevel=26, spec=0.9), 130, 60)
    return c


SNACKS = [bread_loaf, cupcake, candy, cookie, pie]


@lru_cache(maxsize=2)
def pot(i=0):
    cols = [(200, 205, 220), (230, 120, 70), (120, 170, 220)]
    c = Image.new('RGBA', (360, 300), (0, 0, 0, 0))
    paste(c, rrect(300, 220, 40, cols[i % 3], bevel=30, spec=0.9), 180, 170)
    paste(c, rrect(320, 40, 16, tuple(int(v * 0.8) for v in cols[i % 3]), bevel=10, spec=0.8), 180, 60)
    for side in (-1, 1):
        paste(c, rrect(50, 30, 12, (90, 90, 100), bevel=8), 180 + side * 170, 120)
    return c


@lru_cache(maxsize=2)
def plate():
    c = Image.new('RGBA', (600, 160), (0, 0, 0, 0))
    paste(c, ellipse(580, 130, (250, 250, 255), bevel=26, spec=0.7), 300, 80)
    paste(c, ellipse(420, 80, (235, 238, 250), bevel=14), 300, 75)
    return c


@lru_cache(maxsize=2)
def blanket():
    W, H = 1500, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    m = mask(W, H, lambda d, s: d.polygon([(150 * s, 0), (1350 * s, 0), (W * s, H * s), (0, H * s)], fill=255))
    base = shade(m, (240, 80, 90), bevel=20, spec=0.2)
    d = ImageDraw.Draw(base)
    for k in range(0, W, 120):
        d.line([(k + 60 * (1 - 0), 0), (k * 1.0, H)], fill=(255, 255, 255, 200), width=16)
    for y in range(40, H, 110):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 200), width=16)
    base.putalpha(m)
    return base


@lru_cache(maxsize=2)
def duck():
    c = Image.new('RGBA', (300, 280), (0, 0, 0, 0))
    paste(c, ellipse(240, 170, (255, 225, 70), bevel=50, spec=0.6), 140, 190)
    paste(c, ellipse(150, 140, (255, 225, 70), bevel=40, spec=0.6), 190, 90)
    paste(c, ellipse(90, 46, (255, 140, 40), bevel=14, spec=0.8), 265, 105)
    paste(c, ellipse(28, 34, (30, 25, 30), bevel=6, spec=1.0), 210, 75)
    glint(c, 205, 68, 5)
    return c
