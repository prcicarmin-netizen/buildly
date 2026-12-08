"""Episode 2 additions: cheese-wedge Pip, cat, pizza guy, pizza, giant cracker, pepper shaker, cheesy Crackerton."""
import math, random
from functools import lru_cache
from PIL import Image, ImageDraw
from toy import *
from chars import *


def holes(c, region, n, seed, col=(200, 140, 25), rmin=10, rmax=22):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = region
    for _ in range(n):
        r = rnd.uniform(rmin, rmax)
        x, y = rnd.uniform(x0 + r, x1 - r), rnd.uniform(y0 + r, y1 - r)
        if c.getpixel((int(x), int(y)))[3] > 200:
            paste(c, ellipse(int(r * 2), int(r * 1.7), col, spec=0.0, amb=0.88, curve=-2), x, y)


@lru_cache(maxsize=32)
def pip_cheese(pose='cheer', melt=0.0):
    """Pip as a cheese wedge with ears. melt 0..1 squashes and adds drips."""
    W, H = 460, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, by = W // 2, 400
    hgt = int(230 * (1 - 0.45 * melt)); wid = int(280 * (1 + 0.35 * melt))
    # ears
    ey = by - hgt - 10
    for side in (-1, 1):
        paste(c, ellipse(120, 120, PINK, bevel=24), cx + side * 80, ey + 20)
        paste(c, ellipse(72, 72, (255, 195, 215), bevel=16, spec=0.3), cx + side * 80, ey + 24)
    wedge, off = poly([(cx - wid / 2, by), (cx + wid / 2, by), (cx + wid / 2 - 20, by - hgt), (cx - wid / 2 + 50, by - hgt + 30)], CHEESE, bevel=26, spec=0.5)
    c.alpha_composite(wedge, (int(off[0]), int(off[1])))
    holes(c, (cx - wid / 2 + 20, by - hgt + 40, cx + wid / 2 - 20, by - 20), 6, 7)
    if melt > 0:
        rnd = random.Random(3)
        for k in range(5):
            x = cx - wid / 2 + 30 + k * (wid - 60) / 4
            ln = (30 + rnd.uniform(0, 50)) * melt
            paste(c, rrect(26, int(26 + ln), 13, CHEESE, bevel=8), x, by + ln / 2 - 4)
        paste(c, ellipse(int(wid * 1.15), 50, CHEESE_D, bevel=14, spec=0.4), cx, by + 8)
    fy = by - hgt * 0.5
    big = 1.35 if pose == 'scared' else 1.0
    for side in (-1, 1):
        ew, eh = int(40 * big), int(52 * big)
        paste(c, ellipse(ew, eh, (25, 20, 30), bevel=8, spec=1.0, shin=60), cx + side * 46, fy - 10)
        glint(c, cx + side * 46 - ew * 0.2, fy - 10 - eh * 0.22, int(9 * big))
        paste(c, custom(44, 24, lambda d, s: d.ellipse([0, 0, 44 * s, 24 * s], fill=130), (255, 120, 120), flat_=True), cx + side * 80, fy + 30)
    paste(c, ellipse(30, 24, (255, 110, 150), bevel=8, spec=0.9), cx, fy + 16)
    if pose in ('cheer', 'eat'):
        m = custom(60, 42, lambda d, s: d.chord([0, -42 * s, 60 * s, 42 * s], 0, 180, fill=255), (110, 30, 50), flat_=True)
        paste(c, m, cx, fy + 52)
    elif pose == 'scared':
        paste(c, ellipse(26, 32, (110, 30, 50), bevel=6), cx, fy + 56)
    else:
        m = custom(70, 34, lambda d, s: d.line([(4 * s, 20 * s), (20 * s, 8 * s), (36 * s, 22 * s), (52 * s, 8 * s), (66 * s, 20 * s)], fill=255, width=int(7 * s), joint='curve'), (110, 30, 50), flat_=True)
        paste(c, m, cx, fy + 50)
    if pose == 'cheer':
        for side in (-1, 1):
            paste(c, ellipse(40, 74, CHEESE, angle=side * 35, bevel=12), cx + side * (wid / 2 + 6), by - hgt * 0.75)
    return c


@lru_cache(maxsize=8)
def cat(pose='chase'):
    W, H = 760, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    O = (255, 150, 60); OD = (225, 115, 40)
    tail = custom(300, 300, lambda d, s: d.arc([20 * s, 20 * s, 280 * s, 280 * s], 180, 300, fill=255, width=int(40 * s)), O, bevel=12)
    paste(c, tail, 230, 300)
    for x in (230, 340, 470, 560):
        paste(c, rrect(64, 150, 30, OD, bevel=18), x, 470)
    paste(c, rrect(440, 230, 110, O, bevel=60), 400, 360)
    for x in (320, 400, 480):
        paste(c, rrect(30, 120, 15, OD, angle=10, bevel=8, spec=0.1), x, 290)
    hx, hy = 600, 230
    for side in (-1, 1):
        ear, off = poly([(hx + side * 40, hy - 70), (hx + side * 130, hy - 190), (hx + side * 140, hy - 50)], O, bevel=14)
        c.alpha_composite(ear, (int(off[0]), int(off[1])))
    paste(c, ellipse(290, 250, O, bevel=60), hx, hy)
    paste(c, ellipse(150, 100, (255, 235, 210), bevel=30), hx, hy + 55)
    for side in (-1, 1):
        paste(c, ellipse(60, 70, (40, 170, 90), bevel=12, spec=0.9, shin=50), hx + side * 62, hy - 20)
        paste(c, ellipse(18, 52, (20, 20, 25)), hx + side * 62, hy - 20)
        glint(c, hx + side * 62 - 10, hy - 34, 8)
    paste(c, ellipse(36, 26, (255, 110, 140), spec=0.9), hx, hy + 28)
    if pose == 'chase':
        paste(c, ellipse(80, 70, (120, 30, 50)), hx, hy + 80)
        paste(c, ellipse(40, 24, (255, 120, 140), spec=0.2), hx, hy + 100)
    d = ImageDraw.Draw(c)
    for side in (-1, 1):
        for k in (-1, 0, 1):
            d.line([(hx + side * 60, hy + 50 + k * 14), (hx + side * 170, hy + 40 + k * 26)], fill=(60, 40, 30, 255), width=5)
    return c


@lru_cache(maxsize=4)
def pizza_guy():
    W, H = 520, 1000
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(74, 200, 32, (40, 40, 60), bevel=18), cx + side * 52, 880)
    paste(c, rrect(300, 360, 80, (230, 60, 50), bevel=50), cx, 610)
    paste(c, rrect(120, 40, 18, (255, 255, 255), bevel=10), cx, 520)
    paste(c, rrect(300, 270, 100, (225, 170, 120), bevel=50), cx, 290)
    paste(c, rrect(320, 90, 40, (230, 60, 50), bevel=20), cx, 150)
    paste(c, rrect(200, 30, 14, (200, 40, 40), bevel=10), cx + 110, 190)
    for side in (-1, 1):
        paste(c, ellipse(46, 58, (30, 25, 30), spec=0.9, shin=60), cx + side * 62, 290)
        glint(c, cx + side * 62 - 8, 278, 8)
    paste(c, rrect(150, 34, 16, (60, 40, 30), bevel=10), cx, 340)  # mustache
    m = custom(90, 44, lambda d, s: d.chord([0, -44 * s, 90 * s, 44 * s], 0, 180, fill=255), (90, 30, 40), flat_=True)
    paste(c, m, cx, 380)
    return c


@lru_cache(maxsize=2)
def pizza():
    W, H = 700, 330
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, ellipse(680, 300, (225, 160, 80), bevel=50, spec=0.3), W // 2, H // 2)
    paste(c, ellipse(590, 240, (220, 50, 40), bevel=30, spec=0.5), W // 2, H // 2 - 6)
    paste(c, ellipse(560, 220, (255, 220, 120), bevel=26, spec=0.4, amb=0.6), W // 2, H // 2 - 8)
    rnd = random.Random(5)
    for k in range(9):
        a = k / 9 * 6.28; r = rnd.uniform(60, 220)
        paste(c, ellipse(74, 40, (190, 40, 40), bevel=12, spec=0.6), W // 2 + math.cos(a) * r, H // 2 - 8 + math.sin(a) * r * 0.38)
    return c


@lru_cache(maxsize=2)
def giant_cracker():
    W, H = 1200, 420
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(1180, 400, 40, (205, 150, 65), bevel=40), W // 2, H // 2 + 10)
    paste(c, rrect(1150, 300, 36, CRACKER, bevel=36, spec=0.4), W // 2, H // 2 - 30)
    for gx in range(6):
        for gy in range(2):
            paste(c, ellipse(26, 18, (170, 115, 40), spec=0.0, amb=0.9), 160 + gx * 176, 130 + gy * 100)
    return c


@lru_cache(maxsize=2)
def pepper_shaker():
    W, H = 220, 380
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(180, 260, 60, (245, 245, 250), bevel=40, spec=0.8), W // 2, 250)
    paste(c, rrect(150, 110, 50, (190, 195, 210), bevel=30, spec=1.0, shin=60), W // 2, 90)
    for k in range(5):
        paste(c, ellipse(14, 14, (40, 40, 50)), 70 + k * 20, 60 + (k % 2) * 10)
    paste(c, rrect(120, 120, 20, (60, 55, 50), bevel=14, spec=0.2), W // 2, 260)
    return c


@lru_cache(maxsize=4)
def crackerton_cheesy(face='cry'):
    c = crackerton(face).copy()
    W, H = c.size
    cx = W // 2
    # cheese drape over hat and head with drips
    blob = custom(440, 260, lambda d, s: (d.ellipse([0, 0, 440 * s, 200 * s], fill=255), d.rectangle([40 * s, 90 * s, 400 * s, 170 * s], fill=255)), CHEESE, bevel=30, spec=0.6)
    paste(c, blob, cx, 270)
    rnd = random.Random(8)
    for x in (cx - 190, cx - 150, cx + 150, cx + 190, cx - 20, cx + 30):
        ln = rnd.uniform(40, 110) if abs(x - cx) > 100 else rnd.uniform(20, 40)
        paste(c, rrect(32, int(ln), 16, CHEESE, bevel=10, spec=0.5), x, 330 + ln / 2)
    paste(c, cheese_block(240, 140, CHEESE, holes=3, seed=4, r=40), cx + 10, 820)
    return c
