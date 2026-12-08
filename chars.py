"""Original cast: Milo (hero), Pip (mouse sidekick), Count Crackerton (villain), plus props."""
import math
import random
from functools import lru_cache
from PIL import Image, ImageDraw
from toy import *

SKIN = (243, 190, 140)
HAIR = (112, 66, 38)
TEAL = (24, 176, 178)
BLUE = (52, 98, 214)
ORANGE = (255, 140, 40)
NOSE = (235, 45, 50)
CHEESE = (255, 204, 58)
CHEESE_D = (232, 160, 30)
CHEDDAR = (255, 150, 30)
WHITE = (250, 248, 245)
PINK = (255, 150, 185)
PURPLE = (118, 46, 160)
CRACKER = (226, 172, 82)


def arm_sprite(length, thick, color, angle, hand_color, hand_r, sleeve=None):
    S = int(length * 2 + hand_r * 2 + 20)
    c = S // 2
    m = mask(S, S, lambda d, s: d.rounded_rectangle([(c - thick / 2) * s, (c - thick / 2) * s, (c + thick / 2) * s, (c + length) * s], thick / 2 * s, fill=255))
    m = m.rotate(angle, resample=Image.BICUBIC)
    spr = shade(m, color, bevel=thick * 0.32)
    a = math.radians(angle)
    hx, hy = c + math.sin(a) * (length + hand_r * 0.3), c + math.cos(a) * (length + hand_r * 0.3)
    paste(spr, ellipse(hand_r * 2, hand_r * 2, hand_color, bevel=hand_r * 0.5), hx, hy)
    return spr, (hx - c, hy - c)


# ------------------------------------------------------------------ MILO
def milo_face(canvas, cx, cy, face):
    d = ImageDraw.Draw(canvas)
    ex = 82
    ey = cy - 20
    # brows
    brow = {'sad': (16, -16), 'happy': (8, -8), 'determined': (-22, 22), 'nervous': (18, -18), 'annoyed': (-6, 14),
            'sneeze_build': (14, -14), 'sneeze': (-10, 10), 'proud': (10, -10), 'shock': (20, -20)}.get(face, (0, 0))
    for side, ang in ((-1, brow[0]), (1, brow[1])):
        b = rrect(70, 20, 10, HAIR, angle=ang, bevel=4)
        paste(canvas, b, cx + side * ex, ey - 72 - (8 if face in ('nervous', 'shock', 'sneeze_build') else 0))
    # eyes
    if face in ('sneeze',):
        for side in (-1, 1):
            e = custom(76, 50, lambda dd, s, side=side: dd.line([(6 * s, 8 * s), (70 * s, 25 * s), (6 * s, 42 * s)] if side < 0 else [(70 * s, 8 * s), (6 * s, 25 * s), (70 * s, 42 * s)], fill=255, width=int(11 * s), joint='curve'), (30, 20, 25), flat_=True)
            paste(canvas, e, cx + side * ex, ey)
    elif face == 'sneeze_build':
        for side in (-1, 1):
            e = custom(70, 40, lambda dd, s: dd.arc([4 * s, 4 * s, 66 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), (30, 20, 25), flat_=True)
            paste(canvas, e, cx + side * ex, ey + 6)
    else:
        big = 1.25 if face in ('nervous', 'shock') else 1.0
        ew, eh = int(62 * big), int(78 * big)
        for side in (-1, 1):
            paste(canvas, ellipse(ew, eh, (28, 22, 30), bevel=10, spec=0.9, shin=60), cx + side * ex, ey)
            glint(canvas, cx + side * ex - ew * 0.18, ey - eh * 0.2, int(11 * big))
            glint(canvas, cx + side * ex + ew * 0.15, ey + eh * 0.18, int(5 * big))
            if face == 'determined':
                lid = custom(ew + 6, eh // 2, lambda dd, s: dd.rectangle([0, 0, 999, 999], fill=255), SKIN, flat_=True)
                paste(canvas, lid, cx + side * ex, ey - eh * 0.36)
    # cheeks
    for side in (-1, 1):
        paste(canvas, custom(70, 40, lambda dd, s: dd.ellipse([0, 0, 70 * s - 1, 40 * s - 1], fill=110), (255, 120, 130), flat_=True), cx + side * 135, cy + 55)
    # mouth
    my = cy + 115
    if face in ('happy', 'proud'):
        m = custom(130, 70, lambda dd, s: dd.chord([0, -70 * s, 130 * s, 70 * s], 0, 180, fill=255), (90, 30, 40), flat_=True)
        paste(canvas, m, cx, my)
        paste(canvas, custom(70, 26, lambda dd, s: dd.ellipse([0, 0, 70 * s, 26 * s], fill=255), (240, 110, 120), flat_=True), cx, my + 20)
    elif face in ('sneeze', 'shock'):
        paste(canvas, ellipse(110, 120 if face == 'sneeze' else 90, (90, 30, 40), bevel=14, spec=0.2), cx, my + 10)
        paste(canvas, custom(60, 30, lambda dd, s: dd.ellipse([0, 0, 60 * s, 30 * s], fill=255), (240, 110, 120), flat_=True), cx, my + 40)
    elif face == 'sneeze_build':
        paste(canvas, ellipse(60, 70, (90, 30, 40), bevel=10, spec=0.2), cx, my)
    elif face == 'determined':
        paste(canvas, rrect(110, 24, 12, (90, 30, 40), bevel=4, spec=0.1), cx, my)
    elif face == 'nervous':
        m = custom(130, 40, lambda dd, s: dd.line([(5 * s, 25 * s), (30 * s, 10 * s), (55 * s, 28 * s), (80 * s, 10 * s), (105 * s, 28 * s), (125 * s, 12 * s)], fill=255, width=int(10 * s), joint='curve'), (90, 30, 40), flat_=True)
        paste(canvas, m, cx, my)
        paste(canvas, ellipse(36, 54, (130, 200, 255), spec=0.9, shin=50), cx + 190, cy - 110)  # sweat
    elif face == 'annoyed':
        m = custom(100, 30, lambda dd, s: dd.arc([0, 0, 100 * s, 60 * s], 200, 340, fill=255, width=int(10 * s)), (90, 30, 40), flat_=True)
        paste(canvas, m, cx, my + 6)


@lru_cache(maxsize=64)
def milo_head(face='happy', glow=0.0):
    W, H = 520, 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 290
    # ears
    for side in (-1, 1):
        paste(c, ellipse(70, 90, SKIN), cx + side * 195, cy + 10)
    paste(c, rrect(390, 350, 120, SKIN, bevel=60), cx, cy)
    # hair: base + chunky blocks
    paste(c, rrect(410, 130, 60, HAIR, bevel=26), cx, cy - 150)
    for (dx, dy, w, h, a) in [(-150, -175, 110, 100, 18), (-50, -205, 120, 110, -8), (60, -200, 120, 105, 10), (155, -168, 100, 95, -20), (-185, -110, 60, 110, 8), (185, -110, 60, 110, -8)]:
        paste(c, rrect(w, h, 30, HAIR, angle=a, bevel=18), cx + dx, cy + dy)
    milo_face(c, cx, cy, face)
    # big shiny nose (drawn last), glow ring when tickly
    if glow > 0:
        g = soft_shadow(200, 170, alpha=min(1, glow) * 0.9, blur=40)
        g = flat(g.split()[3], (255, 60, 60))
        paste(c, g, cx, cy + 45)
    paste(c, ellipse(118, 100, NOSE, bevel=30, spec=0.95, shin=40, curve=3.2), cx, cy + 45)
    return c


@lru_cache(maxsize=64)
def milo_body(arms=(8, 8)):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    # legs + shoes
    for side in (-1, 1):
        paste(c, rrect(84, 190, 34, BLUE, bevel=22), cx + side * 58, 600)
        paste(c, rrect(130, 72, 34, ORANGE, bevel=20), cx + side * 66, 712)
        paste(c, rrect(120, 18, 9, (250, 250, 250), bevel=4), cx + side * 66, 742)
    la, ra = arms
    # back arm (left) behind body when raised forward
    ls, lo = arm_sprite(200, 88, TEAL, -la, SKIN, 50)
    rs, ro = arm_sprite(200, 88, TEAL, ra, SKIN, 50)
    paste(c, ls, cx - 160, 330)
    paste(c, rs, cx + 160, 330)
    # torso hoodie
    paste(c, rrect(330, 330, 80, TEAL, bevel=55), cx, 420)
    paste(c, rrect(190, 90, 36, (16, 150, 152), bevel=16, spec=0.2), cx, 520)  # pocket
    for side in (-1, 1):
        paste(c, rrect(16, 90, 8, (250, 250, 250), bevel=4), cx + side * 38, 330)
    paste(c, rrect(220, 60, 30, (16, 150, 152), bevel=16), cx, 262)  # hood collar
    return c


def milo(face='happy', arms=(8, 8), tilt=0.0, glow=0.0, head_dy=0):
    body = milo_body(tuple(int(a) for a in arms))
    head = milo_head(face, round(glow, 1))
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 900, 1260
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 + 30 + head_dy)
    return c  # feet at bottom (~H-20)


def milo_facepalm():
    c = milo('annoyed', arms=(8, 160))
    # hand over eye
    W, H = c.size
    paste(c, ellipse(110, 110, SKIN, bevel=28), W // 2 + 70, H - 820 + 30 - 10)
    return c


# ------------------------------------------------------------------ PIP
@lru_cache(maxsize=32)
def pip(pose='cheer', fat=1.0):
    W, H = 420, 440
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 270
    bw, bh = int(230 * fat), int(210 * fat)
    # tail
    tail = custom(160, 160, lambda d, s: d.arc([10 * s, 10 * s, 150 * s, 150 * s], 300, 80, fill=255, width=int(12 * s)), PINK)
    paste(c, tail, cx + bw * 0.5, cy + 40)
    # ears
    for side in (-1, 1):
        paste(c, ellipse(130, 130, PINK, bevel=26), cx + side * 92, cy - 100)
        paste(c, ellipse(80, 80, (255, 195, 215), bevel=18, spec=0.3), cx + side * 92, cy - 96)
    # arms
    if pose == 'cheer':
        for side in (-1, 1):
            paste(c, ellipse(44, 80, WHITE, angle=side * 35, bevel=14), cx + side * (bw * 0.48), cy - 60)
    paste(c, ellipse(bw, bh, WHITE, bevel=bw * 0.2, spec=0.5), cx, cy)
    # feet
    for side in (-1, 1):
        paste(c, ellipse(60, 34, PINK, bevel=10), cx + side * 50, cy + bh * 0.47)
    # face
    big = 1.35 if pose == 'scared' else 1.0
    for side in (-1, 1):
        ew, eh = int(42 * big), int(54 * big)
        paste(c, ellipse(ew, eh, (25, 20, 30), bevel=8, spec=1.0, shin=60), cx + side * 46, cy - 22)
        glint(c, cx + side * 46 - ew * 0.2, cy - 22 - eh * 0.22, int(9 * big))
        glint(c, cx + side * 46 + ew * 0.18, cy - 22 + eh * 0.2, int(4 * big))
        paste(c, custom(46, 26, lambda d, s: d.ellipse([0, 0, 46 * s, 26 * s], fill=130), (255, 110, 140), flat_=True), cx + side * 78, cy + 22)
    paste(c, ellipse(34, 26, (255, 110, 150), bevel=8, spec=0.9), cx, cy + 8)
    if pose in ('cheer', 'eat'):
        m = custom(64, 46, lambda d, s: d.chord([0, -46 * s, 64 * s, 46 * s], 0, 180, fill=255), (110, 30, 50), flat_=True)
        paste(c, m, cx, cy + 46)
    elif pose == 'scared':
        paste(c, ellipse(26, 32, (110, 30, 50), bevel=6), cx, cy + 48)
    else:
        m = custom(50, 20, lambda d, s: d.arc([0, -20 * s, 50 * s, 20 * s], 20, 160, fill=255, width=int(6 * s)), (110, 30, 50), flat_=True)
        paste(c, m, cx, cy + 40)
    # cheese charm
    paste(c, custom(30, 20, lambda d, s: d.line([(0, 0), (15 * s, 18 * s), (30 * s, 0)], fill=255, width=int(3 * s)), (120, 90, 60), flat_=True), cx, cy + 80)
    ch, off = poly([(0, 0), (40, 12), (0, 30)], CHEESE, bevel=5)
    paste(c, ch, cx + 4, cy + 104)
    return c


# ------------------------------------------------------------------ COUNT CRACKERTON
@lru_cache(maxsize=16)
def crackerton(face='grin', arm_up=False):
    W, H = 700, 1400
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    DP = (70, 26, 100)
    for side in (-1, 1):
        paste(c, rrect(60, 330, 26, DP, bevel=16), cx + side * 50, 1150)
        paste(c, rrect(120, 54, 26, (30, 25, 35), bevel=14), cx + side * 64, 1320)
    # coat tails
    tail, off = poly([(cx - 150, 700), (cx + 150, 700), (cx + 190, 1130), (cx + 40, 1080), (cx, 1000), (cx - 40, 1080), (cx - 190, 1130)], PURPLE, bevel=26)
    c.alpha_composite(tail, (int(off[0]), int(off[1])))
    # arms
    ra = 150 if arm_up else 22
    ls, _ = arm_sprite(300, 70, PURPLE, -18, WHITE, 46)
    rs, _ = arm_sprite(300, 70, PURPLE, ra, WHITE, 46)
    paste(c, ls, cx - 150, 640)
    # torso
    paste(c, rrect(300, 420, 70, PURPLE, bevel=50), cx, 800)
    paste(c, poly([(cx - 60, 600), (cx + 60, 600), (cx, 760)], (250, 250, 250), bevel=8)[0], cx, 660)
    paste(c, poly([(cx - 30, 640), (cx + 30, 640), (cx, 700)], (200, 30, 50), bevel=6)[0], cx, 668)
    for i in range(3):
        paste(c, ellipse(30, 30, (255, 200, 60), spec=1.0, shin=50), cx, 790 + i * 70)
    paste(c, rs, cx + 150, 640)
    # cane with pepper grinder top in left hand
    paste(c, rrect(18, 520, 9, (40, 30, 30), bevel=6), cx - 230, 1050)
    paste(c, rrect(70, 120, 30, (60, 40, 30), bevel=18, spec=0.6), cx - 230, 780)
    paste(c, ellipse(40, 40, (200, 200, 205), spec=1.0), cx - 230, 715)
    # head: square cracker
    hy = 400
    paste(c, rrect(330, 310, 36, CRACKER, bevel=30, spec=0.35, shin=16), cx, hy)
    d = ImageDraw.Draw(c)
    for gx in range(-2, 3):
        for gy in (-2, 2):
            if abs(gx) == 2 or True:
                pass
    for (gx, gy) in [(-120, -115), (-40, -125), (40, -125), (120, -115), (-130, 110), (130, 110), (-135, 0), (135, 0)]:
        paste(c, ellipse(16, 16, (170, 115, 40), spec=0.0, amb=0.9), cx + gx, hy + gy)
    # eyes narrow + brows
    for side in (-1, 1):
        if face == 'cry':
            e = custom(70, 40, lambda dd, s: dd.arc([4 * s, -30 * s, 66 * s, 36 * s], 20, 160, fill=255, width=int(9 * s)), (25, 20, 25), flat_=True)
            paste(c, e, cx + side * 70, hy - 30)
        else:
            e, _ = poly([(0, 14), (70, 0), (70, 26), (10, 30)] if side < 0 else [(0, 0), (70, 14), (60, 30), (0, 26)], (25, 20, 30), bevel=6, spec=0.8)
            paste(c, e, cx + side * 70, hy - 30)
            glint(c, cx + side * 70 - 8, hy - 36, 6)
        paste(c, rrect(90, 22, 10, (30, 20, 20), angle=-side * 20 if face != 'cry' else side * 15, bevel=5), cx + side * 72, hy - 82)
    # neck
    paste(c, rrect(90, 80, 20, (200, 150, 70), bevel=14), cx, hy + 175)
    # mustache: two curled handlebar lobes under the eyes
    for side in (-1, 1):
        lobe = ellipse(120, 46, (30, 22, 22), angle=side * 12, bevel=12, spec=0.6)
        paste(c, lobe, cx + side * 58, hy + 52)
        curl = custom(60, 60, lambda dd, s: dd.arc([6 * s, 6 * s, 54 * s, 54 * s], 90, 330, fill=255, width=int(14 * s)), (30, 22, 22))
        paste(c, curl if side > 0 else curl.transpose(Image.FLIP_LEFT_RIGHT), cx + side * 128, hy + 30)
    # mouth
    if face == 'grin':
        m = custom(150, 70, lambda dd, s: dd.chord([0, -70 * s, 150 * s, 70 * s], 0, 180, fill=255), (90, 20, 30), flat_=True)
        paste(c, m, cx, hy + 100)
        paste(c, custom(130, 22, lambda dd, s: dd.rectangle([0, 0, 130 * s, 22 * s], fill=255), (255, 255, 250), flat_=True), cx, hy + 78)
    else:
        m = custom(110, 50, lambda dd, s: dd.arc([0, 0, 110 * s, 80 * s], 200, 340, fill=255, width=int(12 * s)), (90, 20, 30), flat_=True)
        paste(c, m, cx, hy + 115)
        for side in (-1, 1):
            paste(c, ellipse(34, 60, (110, 190, 255), spec=1.0, shin=40), cx + side * 75, hy + 10)
    # top hat
    paste(c, rrect(400, 50, 25, (50, 20, 70), bevel=16), cx, hy - 165)
    paste(c, rrect(250, 260, 30, PURPLE, bevel=40), cx, hy - 300)
    paste(c, rrect(254, 46, 10, (255, 200, 60), bevel=10, spec=0.9), cx, hy - 205)
    return c


# ------------------------------------------------------------------ PROPS
def cheese_block(w, h, color=CHEESE, holes=6, seed=1, r=None):
    c = rrect(w, h, r if r is not None else min(w, h) * 0.12, color, bevel=min(w, h) * 0.12, spec=0.45)
    rnd = random.Random(seed)
    for _ in range(holes):
        hr = rnd.uniform(0.08, 0.16) * min(w, h)
        x = rnd.uniform(hr + 10, w - hr - 10); y = rnd.uniform(hr + 10, h - hr - 10)
        hole = ellipse(int(hr * 2), int(hr * 1.7), tuple(int(v * 0.78) for v in color), spec=0.0, amb=0.85, curve=-2.0)
        paste(c, hole, x, y)
    return c


@lru_cache(maxsize=8)
def teacher(cheese=False):
    W, H = 600, 1200
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    if not cheese:
        paste(c, rrect(70, 200, 30, (60, 60, 80), bevel=20), cx - 50, 1080)
        paste(c, rrect(70, 200, 30, (60, 60, 80), bevel=20), cx + 50, 1080)
        paste(c, rrect(320, 520, 80, (90, 170, 90), bevel=60), cx, 760)
        paste(c, rrect(300, 280, 90, (225, 170, 120), bevel=50), cx, 360)
        paste(c, ellipse(170, 150, (160, 160, 170), bevel=30), cx, 170)
        paste(c, rrect(320, 90, 40, (160, 160, 170), bevel=20), cx, 250)
        for side in (-1, 1):
            paste(c, ellipse(46, 56, (30, 25, 30), spec=0.9, shin=60), cx + side * 62, 360)
            glint(c, cx + side * 62 - 8, 350, 8)
            paste(c, custom(90, 90, lambda d, s: d.ellipse([4 * s, 4 * s, 86 * s, 86 * s], outline=255, width=int(8 * s)), (120, 60, 160), flat_=True), cx + side * 62, 360)
        m = custom(80, 40, lambda d, s: d.chord([0, -40 * s, 80 * s, 40 * s], 0, 180, fill=255), (90, 30, 40), flat_=True)
        paste(c, m, cx, 440)
    else:
        blk = cheese_block(340, 640, CHEESE, holes=9, seed=4)
        paste(c, blk, cx, 860)
        paste(c, ellipse(170, 150, (160, 160, 170), bevel=30), cx, 470)
        for side in (-1, 1):
            paste(c, custom(90, 90, lambda d, s: d.ellipse([4 * s, 4 * s, 86 * s, 86 * s], outline=255, width=int(8 * s)), (120, 60, 160), flat_=True), cx + side * 62, 640)
            paste(c, ellipse(30, 38, (30, 25, 30), spec=0.9), cx + side * 62, 640)
    return c


@lru_cache(maxsize=8)
def bike(swiss=False):
    W, H = 700, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    col = CHEESE if swiss else (230, 60, 70)
    tire = CHEESE_D if swiss else (40, 40, 50)
    for x in (170, 530):
        ring = custom(260, 260, lambda d, s: d.ellipse([10 * s, 10 * s, 250 * s, 250 * s], outline=255, width=int(34 * s)), tire, bevel=10)
        paste(c, ring, x, 320)
        paste(c, ellipse(40, 40, (200, 200, 210) if not swiss else CHEESE, spec=0.9), x, 320)
    frame = custom(W, H, lambda d, s: d.line([(170 * s, 320 * s), (310 * s, 160 * s), (500 * s, 160 * s), (530 * s, 320 * s), (350 * s, 320 * s), (310 * s, 160 * s)], fill=255, width=int(34 * s), joint='curve'), col, bevel=10)
    c.alpha_composite(frame)
    paste(c, rrect(120, 36, 18, (40, 40, 50) if not swiss else CHEESE_D, bevel=10), 300, 130)
    paste(c, rrect(30, 110, 14, col, bevel=8), 500, 110)
    paste(c, rrect(110, 30, 15, (40, 40, 50) if not swiss else CHEESE_D, bevel=8), 515, 60)
    if swiss:
        rnd = random.Random(3)
        for _ in range(14):
            x, y = rnd.choice([(170, 320), (530, 320), (400, 170), (420, 300), (300, 220)])
            x += rnd.uniform(-90, 90); y += rnd.uniform(-90, 90)
            a = c.getpixel((int(min(max(x, 0), W - 1)), int(min(max(y, 0), H - 1))))[3]
            if a > 200:
                paste(c, ellipse(24, 20, (190, 130, 20), spec=0.0, amb=0.9, curve=-2), x, y)
    return c


@lru_cache(maxsize=8)
def bus(cheddar=False):
    W, H = 1100, 620
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not cheddar:
        paste(c, rrect(1020, 440, 70, (255, 196, 30), bevel=60), W // 2, 290)
        for i in range(5):
            paste(c, rrect(150, 130, 26, (150, 210, 255), bevel=20, spec=0.9), 150 + i * 190, 200)
        paste(c, rrect(1000, 30, 12, (40, 40, 50), bevel=8), W // 2, 330)
    else:
        blk = cheese_block(1020, 440, CHEDDAR, holes=0, seed=2, r=40)
        paste(c, blk, W // 2, 290)
        # kids' heads poking out the top
        cols = [(243, 190, 140), (190, 130, 90), (255, 214, 170), (140, 95, 60), (230, 170, 120)]
        hair = [(60, 40, 30), (230, 180, 60), (30, 25, 25), (180, 80, 40), (90, 50, 30)]
        for i in range(5):
            x = 170 + i * 190
            paste(c, rrect(120, 110, 40, cols[i], bevel=26), x, 80)
            paste(c, rrect(124, 40, 20, hair[i], bevel=12), x, 36)
            for side in (-1, 1):
                paste(c, ellipse(18, 26, (25, 20, 30), spec=0.9), x + side * 24, 78)
            paste(c, ellipse(26, 26, (90, 30, 40)), x, 112)
    for x in (230, 870):
        paste(c, ellipse(170, 170, (40, 40, 50), bevel=30), x, 520)
        paste(c, ellipse(70, 70, (200, 200, 210), spec=0.9), x, 520)
    return c


@lru_cache(maxsize=4)
def cannon(cheese=False):
    W, H = 1000, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if not cheese:
        barrel = rrect(760, 300, 150, (70, 70, 85), angle=18, bevel=60, spec=0.7)
        paste(c, barrel, 480, 300)
        paste(c, ellipse(150, 270, (40, 40, 50), angle=18, bevel=30), 840, 190)
        paste(c, rrect(260, 70, 30, (255, 60, 60), angle=18, bevel=16), 470, 300)
        for x in (300, 640):
            paste(c, ellipse(260, 260, (120, 70, 40), bevel=50), x, 560)
            paste(c, ellipse(80, 80, (230, 190, 60), spec=0.9), x, 560)
    else:
        # giant cheese wheel: top ellipse + body
        paste(c, rrect(900, 420, 60, CHEESE_D, bevel=60), W // 2, 470)
        paste(c, ellipse(900, 300, CHEESE, bevel=70, spec=0.6), W // 2, 270)
        paste(c, poly([(500, 270), (900, 210), (900, 330)], (255, 225, 120), bevel=10)[0], 700, 270)
    return c


@lru_cache(maxsize=16)
def house(color, cheese=False, seed=0):
    W, H = 420, 480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if cheese:
        paste(c, cheese_block(360, 300, CHEESE, holes=5, seed=seed + 10), W // 2, 320)
        rf, off = poly([(20, 190), (210, 30), (400, 190)], CHEESE_D, bevel=20)
        c.alpha_composite(rf, (int(off[0]), int(off[1])))
    else:
        paste(c, rrect(360, 300, 40, color, bevel=40), W // 2, 320)
        rf, off = poly([(20, 190), (210, 30), (400, 190)], (220, 90, 90), bevel=20)
        c.alpha_composite(rf, (int(off[0]), int(off[1])))
        paste(c, rrect(90, 130, 30, (140, 90, 60), bevel=16), W // 2, 400)
        for x in (100, 320):
            paste(c, rrect(80, 80, 18, (160, 215, 255), bevel=14, spec=0.9), x, 300)
    return c


@lru_cache(maxsize=4)
def car(cheese=False):
    W, H = 520, 300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if cheese:
        paste(c, cheese_block(460, 170, CHEESE, holes=4, seed=7, r=50), W // 2, 160)
        paste(c, cheese_block(260, 120, CHEESE, holes=2, seed=8, r=40), W // 2 - 20, 80)
    else:
        paste(c, rrect(460, 170, 60, (90, 150, 255), bevel=40), W // 2, 160)
        paste(c, rrect(260, 120, 50, (90, 150, 255), bevel=30), W // 2 - 20, 80)
        paste(c, rrect(200, 70, 24, (190, 230, 255), bevel=14, spec=0.9), W // 2 - 20, 80)
    for x in (130, 390):
        paste(c, ellipse(110, 110, (40, 40, 50) if not cheese else CHEESE_D, bevel=20), x, 240)
    return c


@lru_cache(maxsize=4)
def mayor(cheese=False):
    W, H = 360, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    if cheese:
        paste(c, cheese_block(260, 520, CHEESE, holes=6, seed=12), cx, 480)
        paste(c, rrect(200, 34, 16, (30, 30, 35), bevel=10), cx, 210)
        paste(c, rrect(130, 120, 20, (30, 30, 35), bevel=20), cx, 140)
        paste(c, rrect(160, 30, 10, (230, 50, 50), bevel=8), cx, 520)
    else:
        paste(c, rrect(240, 360, 60, (40, 40, 60), bevel=40), cx, 520)
        paste(c, rrect(220, 200, 70, (240, 200, 160), bevel=40), cx, 300)
        paste(c, rrect(200, 34, 16, (30, 30, 35), bevel=10), cx, 200)
        paste(c, rrect(130, 120, 20, (30, 30, 35), bevel=20), cx, 130)
        for side in (-1, 1):
            paste(c, ellipse(30, 38, (30, 25, 30), spec=0.9), cx + side * 40, 300)
        paste(c, rrect(70, 20, 10, (90, 30, 40), bevel=4), cx, 350)
        paste(c, rrect(50, 200, 20, (230, 50, 50), bevel=10), cx, 470)
    return c


@lru_cache(maxsize=4)
def cracker_box():
    c = rrect(220, 300, 24, (230, 60, 50), bevel=30)
    paste(c, rrect(170, 170, 16, CRACKER, bevel=16), 110, 140)
    return c
