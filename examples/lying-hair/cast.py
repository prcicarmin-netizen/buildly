"""Lying-hair cast: Zoe (hero, violet hair, red coat), Pinch (hairdresser crab), Duke Fib (tower of golden hair), hair tools and props."""
import math, random
from functools import lru_cache
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from toy import *
from chars import arm_sprite, milo_face, house, bus, car
from ys_cast import FONT, MOUTH, closed_eyes, sleepy_eyes, adult, skid, dog, moon_spr, soup_pot
from base_cast import bakery

Z_SKIN = (236, 178, 138)
Z_HAIR = (140, 84, 214)
Z_HAIR_D = (106, 60, 172)
COAT = (228, 62, 78)
COAT_D = (188, 44, 62)
BTN = (255, 214, 70)
LEGS = (70, 80, 150)
BOOTS = (60, 180, 190)
CRAB = (255, 112, 62)
CRAB_D = (222, 80, 42)
GOLD = (246, 178, 52)
GOLD_D = (206, 132, 28)
D_COAT = (38, 100, 178)
D_COAT_D = (26, 74, 140)
D_SKIN = (250, 212, 184)
ADULT_HAIR = {'teacher': (110, 72, 58), 'mayor': (176, 176, 190), 'baker': (84, 54, 40), 'mom': (232, 184, 66), 'dad': (214, 156, 74),
              'grandma': (222, 222, 236), 'librarian': (74, 52, 46), 'cook': (60, 45, 45)}


# ------------------------------------------------------------------ hair
def smooth(pts, n=14):
    """Catmull-Rom through pts."""
    P = [np.array(p, float) for p in pts]
    P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n
            out.append(0.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    out.append(P[-2])
    return np.array(out)


def cut(path, L):
    """First L px of a polyline."""
    seg = np.hypot(*np.diff(path, axis=0).T)
    cum = np.concatenate([[0], np.cumsum(seg)])
    if L >= cum[-1]:
        return path
    k = int(np.searchsorted(cum, L))
    k = max(1, k)
    f = (L - cum[k - 1]) / max(1e-6, seg[k - 1])
    return np.vstack([path[:k], path[k - 1] + (path[k] - path[k - 1]) * f])


def plen(path):
    return float(np.hypot(*np.diff(path, axis=0).T).sum())


def hair_flow(w, pts, width, col, L=None, t=0.0, seed=0, taper=0.35, wav=0.10, smoothn=14, root=0.75):
    """Glossy lock of hair along pts (drawn anti-aliased straight into the RGBA image)."""
    path = smooth(pts, smoothn) if smoothn else np.asarray(pts, float)
    if L is not None:
        if L < 6:
            return
        path = cut(path, L)
    if len(path) < 2:
        return
    # resample evenly
    seg = np.hypot(*np.diff(path, axis=0).T); cum = np.concatenate([[0], np.cumsum(seg)])
    tot = cum[-1]
    n = int(min(220, max(14, tot / 11)))
    q = np.linspace(0, tot, n)
    path = np.stack([np.interp(q, cum, path[:, 0]), np.interp(q, cum, path[:, 1])], 1)
    tan = np.gradient(path, axis=0); tan /= np.linalg.norm(tan, axis=1, keepdims=True) + 1e-6
    nor = np.stack([-tan[:, 1], tan[:, 0]], 1)
    tl = max(60.0, min(tot * taper, width * 2.2))
    prof = np.clip((tot - q) / tl, 0, 1) ** 0.6 * (root + (1 - root) * np.clip(q / (width * 1.2), 0, 1))
    hw = width / 2 * prof
    wave = np.sin(q / (width * 1.5 + 40) * 2.2 + t * 2.0 + seed) * width * wav * np.clip(q / 200, 0, 1)
    path = path + nor * wave[:, None]
    m = int(width * 0.75) + 8
    x0, y0 = np.floor(path.min(0)).astype(int) - m; x1, y1 = np.ceil(path.max(0)).astype(int) + m
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(w.size[0], x1), min(w.size[1], y1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    reg = np.array(w.crop((x0, y0, x1, y1)))
    off = np.array([x0, y0])
    SH = 4
    def line(pp, c, th):
        cv2.polylines(reg, [np.round((pp - off) * 2 ** SH).astype(np.int32).reshape(-1, 1, 2)], False, tuple(int(v) for v in c) + (255,), max(1, int(th)), cv2.LINE_AA, SH)
    edge = np.vstack([path + nor * hw[:, None], (path - nor * hw[:, None])[::-1]])
    dark = [v * 0.55 for v in col]
    poly_ = np.round((edge - off) * 2 ** SH).astype(np.int32).reshape(-1, 1, 2)
    cv2.fillPoly(reg, [poly_], tuple(int(v) for v in dark) + (255,), cv2.LINE_AA, SH)
    ns = int(min(26, max(7, width / 8)))
    rnd = random.Random(seed)
    th = width / ns * 1.5
    order = list(range(ns)); rnd.shuffle(order)
    for k in order:
        u = (k + 0.5) / ns * 2 - 1
        lit = 0.62 + 0.5 * max(0, math.cos((u + 0.3) * 1.45)) + rnd.uniform(-0.09, 0.09)
        c = [min(255, v * lit) for v in col]
        rip = np.sin(q / (70 + width * 0.5) + rnd.uniform(0, 6.28)) * width * 0.035
        end = int(n * rnd.uniform(0.86, 1.0)) + 1
        line((path + nor * ((u * 0.93) * hw + rip * prof)[:, None])[:end], c, th)
    for u, a in ((-0.38, 0.75), (-0.24, 0.45)):
        c = [v + (255 - v) * a * 0.75 for v in col]
        line((path + nor * (u * hw)[:, None])[int(n * 0.06):int(n * 0.9)], c, max(2, width * 0.035))
    w.paste(Image.fromarray(reg), (x0, y0))


def braid(w, pts, width, col, L=None, t=0.0, ribbon=True, smoothn=14):
    """Fat plaited braid with a ribbon at the end."""
    path = smooth(pts, smoothn)
    if L is not None:
        if L < 10:
            return
        path = cut(path, L)
    seg = np.hypot(*np.diff(path, axis=0).T); cum = np.concatenate([[0], np.cumsum(seg)]); tot = cum[-1]
    step = width * 0.36
    n = max(2, int(tot / step))
    for k in range(n + 1):
        q = tot * k / n
        x, y = np.interp(q, cum, path[:, 0]), np.interp(q, cum, path[:, 1])
        x2, y2 = np.interp(min(tot, q + 10), cum, path[:, 0]), np.interp(min(tot, q + 10), cum, path[:, 1])
        if x2 == x and y2 == y:
            x2, y2 = path[-1]; x, y = path[-2]
        a = -math.degrees(math.atan2(y2 - y, x2 - x))
        side = 1 if k % 2 else -1
        lobe = braid_lobe(int(width), col)
        spr = lobe if side > 0 else lobe.transpose(Image.FLIP_TOP_BOTTOM)
        spr = spr.rotate(round(a / 6) * 6, resample=Image.BICUBIC, expand=True)
        r = math.radians(a)
        ox, oy = math.sin(r) * side * width * 0.17, math.cos(r) * side * width * 0.17
        w.alpha_composite_safe(spr, x + ox, y + oy) if hasattr(w, 'alpha_composite_safe') else safe_paste(w, spr, x + ox, y + oy)
    if ribbon:
        x, y = path[-1]
        tx, ty = path[-1] - path[-2]; a = math.atan2(ty, tx)
        hair_flow(w, [(x, y), (x + math.cos(a) * width * 0.5, y + math.sin(a) * width * 0.5), (x + math.cos(a) * width * 1.1, y + math.sin(a) * width * 1.1 + 6)], width * 0.6, col, t=t, taper=0.9)
        b = bow()
        safe_paste(w, b.resize((int(width * 1.5), int(width * 1.0))).rotate(90 - math.degrees(a), expand=True, resample=Image.BICUBIC), x, y)


def safe_paste(w, spr, cx, cy):
    """Alpha-composite, clipped at the borders."""
    x, y = int(round(cx - spr.size[0] / 2)), int(round(cy - spr.size[1] / 2))
    l, tp = max(0, -x), max(0, -y)
    r, b = min(spr.size[0], w.size[0] - x), min(spr.size[1], w.size[1] - y)
    if r - l < 1 or b - tp < 1:
        return
    w.alpha_composite(spr.crop((l, tp, r, b)) if (l or tp or r < spr.size[0] or b < spr.size[1]) else spr, (x + l, y + tp))


@lru_cache(maxsize=16)
def braid_lobe(width, col):
    W_, H_ = int(width * 1.0), int(width * 0.68)
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    base = ellipse(int(W_ * 0.94), int(H_ * 0.92), col, angle=0, bevel=width * 0.14, spec=0.5)
    paste(c, base, W_ / 2, H_ / 2)
    a = np.array(c); m = a[..., 3].copy()
    for k in range(7):
        yy = H_ * (0.2 + 0.1 * k)
        pts = np.array([[W_ * u, yy + math.sin(u * 3.1) * -H_ * 0.10 + (k - 3) * -H_ * 0.06 * (2 * u - 1) ** 2] for u in np.linspace(0.06, 0.94, 14)])
        cc = [v * 0.72 for v in col] if k % 2 else [min(255, v * 1.12 + 14) for v in col]
        cv2.polylines(a, [np.round(pts * 16).astype(np.int32).reshape(-1, 1, 2)], False, tuple(int(v) for v in cc) + (255,), max(1, int(width * 0.02)), cv2.LINE_AA, 4)
    a[..., 3] = m
    return Image.fromarray(a)


@lru_cache(maxsize=2)
def bow(col=(60, 190, 200)):
    c = Image.new('RGBA', (300, 200), (0, 0, 0, 0))
    paste(c, poly([(0, 0), (130, 70), (130, 110), (0, 180)], col, bevel=26, spec=0.7)[0], 75, 100)
    paste(c, poly([(130, 0), (0, 70), (0, 110), (130, 180)], col, bevel=26, spec=0.7)[0], 225, 100)
    paste(c, ellipse(70, 80, tuple(int(v * 0.8) for v in col), bevel=18, spec=0.9), 150, 100)
    return c


@lru_cache(maxsize=16)
def hair_pile(W_, H_, col, seed=0):
    """Big heap of hair: a dome of thick glossy locks falling from the top."""
    rnd = random.Random(seed)
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    paste(c, ellipse(int(W_ * 0.80), int(H_ * 1.62), tuple(int(v * 0.6) for v in col), bevel=H_ * 0.2, spec=0.1), W_ / 2, H_ * 0.98)
    for k in range(9):  # long locks following the outline of the dome
        f = 1.0 - k * 0.085
        for side in (-1, 1):
            pts = []
            for a_ in np.linspace(4, 88, 7):
                r_ = math.radians(a_)
                pts.append((W_ / 2 + side * math.sin(r_) * W_ * 0.415 * f, H_ * 1.0 - math.cos(r_) * H_ * (0.84 - 0.02 * k)))
            g = rnd.uniform(0.78, 1.08)
            hair_flow(c, pts, max(40, min(W_, H_) * 0.15), tuple(int(min(255, v * g)) for v in col), seed=seed + k * 3 + side, wav=0.03, root=0.7, taper=0.2)
    n = max(13, int(W_ / 62))
    locks = []
    for row in range(3):
        for k in range(n):
            u = (k + 0.5 + rnd.uniform(-0.3, 0.3)) / n * 2 - 1
            locks.append((row, abs(u) * -1 + rnd.uniform(-0.2, 0.2), u))
    locks.sort()
    for row, _, u in locks:
        y0 = H_ * (0.50 - 0.17 * row) + H_ * 0.22 * u * u
        x0 = W_ / 2 + u * W_ * (0.30 - 0.11 * row)
        x3 = W_ / 2 + u * W_ * (0.455 - 0.05 * row)
        y3 = H_ * (1.02 - 0.17 * row + rnd.uniform(-0.04, 0.03))
        bulge = u * W_ * 0.05
        f = rnd.uniform(0.82, 1.1)
        cc = tuple(int(min(255, v * f)) for v in col)
        wd = W_ / n * rnd.uniform(1.7, 2.3)
        curl = (1 if u > 0 else -1) * wd * 0.7
        hair_flow(c, [(W_ / 2 + (x0 - W_ / 2) * 0.5, y0 - H_ * 0.06), (x0, y0), (x0 + (x3 - x0) * 0.55 + bulge, y0 + (y3 - y0) * 0.45), (x3, y3 - wd * 0.5), (x3 + curl * 0.6, y3 - wd * 0.15)],
                  wd, cc, taper=0.5, seed=seed * 50 + int(u * 100) + row, wav=0.04, root=0.5)
    return c


# ------------------------------------------------------------------ Zoe
def zoe_face(c, cx, cy, face):
    if face in ('calm', 'giggle'):
        closed_eyes(c, cx, cy - 20, 82)
        for side in (-1, 1):
            paste(c, custom(80, 46, lambda d, s: d.ellipse([0, 0, 80 * s, 46 * s], fill=140), (255, 110, 120), flat_=True), cx + side * 135, cy + 55)
        paste(c, custom(120, 62, lambda d, s: d.chord([0, -62 * s, 120 * s, 62 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, cy + 112)
    elif face == 'fib':  # guilty grin, eyes looking away
        for side in (-1, 1):
            paste(c, ellipse(84, 92, (255, 255, 255), bevel=12, spec=0.4), cx + side * 82, cy - 20)
            paste(c, ellipse(46, 54, (28, 22, 30), bevel=8, spec=1.0), cx + side * 82 + 17, cy - 26)
            glint(c, cx + side * 82 + 9, cy - 38, 8)
            paste(c, rrect(70, 20, 10, Z_HAIR_D, angle=-side * 14, bevel=4), cx + side * 82, cy - 98)
            paste(c, custom(80, 46, lambda d, s: d.ellipse([0, 0, 80 * s, 46 * s], fill=170), (255, 90, 110), flat_=True), cx + side * 138, cy + 55)
        paste(c, rrect(150, 46, 20, (255, 255, 255), bevel=6, spec=0.2), cx, cy + 112)
        d = ImageDraw.Draw(c)
        for k in range(-2, 3):
            d.line([(cx + k * 27, cy + 91), (cx + k * 27, cy + 134)], fill=(150, 130, 140, 255), width=4)
        d.rounded_rectangle([cx - 76, cy + 88, cx + 76, cy + 136], 20, outline=MOUTH + (255,), width=8)
        paste(c, ellipse(34, 52, (130, 200, 255), spec=0.9), cx + 188, cy - 100)
    elif face == 'sad':
        milo_face(c, cx, cy, 'sad')
        paste(c, custom(100, 40, lambda d, s: d.arc([0, 0, 100 * s, 70 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, cy + 120)
    elif face == 'soft':
        milo_face(c, cx, cy, 'sad')
        paste(c, custom(90, 36, lambda d, s: d.arc([0, -34 * s, 90 * s, 32 * s], 20, 160, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, cy + 112)
    elif face == 'determined':
        for side in (-1, 1):
            paste(c, ellipse(60, 70, (28, 22, 30), bevel=10, spec=0.9, shin=60), cx + side * 82, cy - 14)
            glint(c, cx + side * 82 - 10, cy - 28, 10)
            paste(c, rrect(84, 24, 11, Z_HAIR_D, angle=-side * 20, bevel=4), cx + side * 82, cy - 70)
        paste(c, rrect(100, 20, 10, MOUTH, bevel=4, spec=0.1), cx, cy + 115)
    else:
        milo_face(c, cx, cy, face)


@lru_cache(maxsize=4)
def star(col=BTN, sz=90):
    def fn(d, s):
        p = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; r = (sz / 2 - 2) * (1 if k % 2 == 0 else 0.48)
            p.append(((sz / 2 + math.cos(a) * r) * s, (sz / 2 + math.sin(a) * r) * s))
        d.polygon(p, fill=255)
    return custom(sz, sz, fn, col, bevel=10, spec=0.8)


@lru_cache(maxsize=32)
def zoe_head(face='happy'):
    W, H = 720, 720
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 430
    paste(c, ellipse(480, 450, Z_HAIR_D, bevel=90, spec=0.35), cx, cy - 50)  # back of the bob
    for side in (-1, 1):
        paste(c, rrect(120, 330, 58, Z_HAIR_D, angle=side * 5, bevel=36, spec=0.4), cx + side * 205, cy + 20)
    paste(c, rrect(390, 350, 120, Z_SKIN, bevel=60), cx, cy)
    for side in (-1, 1):
        paste(c, rrect(86, 270, 42, Z_HAIR, angle=side * 7, bevel=26, spec=0.5), cx + side * 203, cy - 10)
    paste(c, rrect(430, 130, 64, Z_HAIR, bevel=36, spec=0.5), cx, cy - 170)
    for dx, w_, a in ((-125, 170, 16), (-15, 180, 4), (115, 190, -14)):
        paste(c, rrect(w_, 84, 40, Z_HAIR, angle=a, bevel=22, spec=0.5), cx + dx, cy - 122)
    paste(c, star(), cx + 150, cy - 165)
    zoe_face(c, cx, cy, face)
    paste(c, ellipse(42, 32, (214, 140, 104), bevel=12, spec=0.5), cx, cy + 48)
    return c


@lru_cache(maxsize=48)
def zoe_body(arms=(8, 8), buttons=3):
    W, H = 760, 820
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(86, 190, 36, LEGS, bevel=22), cx + side * 60, 610)
        paste(c, rrect(112, 120, 34, BOOTS, bevel=22, spec=0.7), cx + side * 62, 690)
        paste(c, rrect(144, 70, 34, BOOTS, bevel=20, spec=0.8), cx + side * 70, 724)
    la, ra = arms
    paste(c, arm_sprite(200, 90, COAT_D, -la, Z_SKIN, 48)[0], cx - 155, 330)
    paste(c, arm_sprite(200, 90, COAT_D, ra, Z_SKIN, 48)[0], cx + 155, 330)
    body, off = poly([(cx - 140, 260), (cx + 140, 260), (cx + 205, 620), (cx - 205, 620)], COAT, bevel=56, spec=0.5)
    c.alpha_composite(body, (int(off[0]), int(off[1])))
    paste(c, rrect(330, 160, 70, COAT, bevel=50, spec=0.5), cx, 330)
    for side in (-1, 1):
        paste(c, rrect(150, 70, 34, COAT_D, angle=side * 16, bevel=20, spec=0.5), cx + side * 70, 285)
        paste(c, rrect(96, 26, 12, COAT_D, bevel=8), cx + side * 115, 500)
    for k in range(3):
        if k < buttons:
            paste(c, button_spr().resize((58, 58), Image.LANCZOS), cx, 370 + k * 92)
    return c


@lru_cache(maxsize=2)
def button_spr():
    c = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
    paste(c, ellipse(192, 192, BTN, bevel=26, spec=0.9), 100, 100)
    paste(c, ellipse(140, 140, (255, 226, 110), bevel=12, spec=0.4), 100, 100)
    for dx in (-24, 24):
        for dy in (-24, 24):
            paste(c, ellipse(26, 26, (170, 120, 20), bevel=4, spec=0.0), 100 + dx, 100 + dy)
    return c


def zoe(face='happy', arms=(8, 8), tilt=0.0, buttons=3):
    body = zoe_body(tuple(int(a) for a in arms), buttons)
    head = zoe_head(face)
    if tilt:
        head = head.rotate(tilt, resample=Image.BICUBIC, expand=True)
    W, H = 1000, 1440
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, body, W // 2, H - body.size[1] // 2 - 10)
    paste(c, head, W // 2, H - 820 - 20)
    return c


Z_HEAD = 770  # face centre above feet


# ------------------------------------------------------------------ Pinch
@lru_cache(maxsize=64)
def pinch(mood='happy', snip=0, up=False):
    """Pinch: round orange crab, eyes on stalks, two big scissor claws. snip 0..3 = how far open."""
    W, H = 820, 640
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 400
    for side in (-1, 1):
        for k in range(3):
            paste(c, rrect(36, 130, 18, CRAB_D, angle=side * (28 + k * 16), bevel=10), cx + side * (95 + k * 42), cy + 135 - k * 14)
            paste(c, ellipse(34, 30, (190, 60, 30), bevel=8), cx + side * (128 + k * 56), cy + 190 - k * 26)
    for side in (-1, 1):  # arms + claws
        ax, ay = cx + side * 190, cy - 10
        hx, hy = (cx + side * 285, cy - 190) if up else (cx + side * 300, cy - 70)
        ang = math.degrees(math.atan2(hx - ax, hy - ay))
        ln = math.hypot(hx - ax, hy - ay)
        paste(c, rrect(50, int(ln + 50), 25, CRAB_D, angle=ang, bevel=14), (ax + hx) / 2, (ay + hy) / 2)
        op = 10 + snip * 11
        for j in (-1, 1):
            jaw = Image.new('RGBA', (240, 400), (0, 0, 0, 0))
            pts = [(120, 205), (120 + j * 58, 150), (120 + j * 54, 70), (120 + j * 8, 10), (120 + j * 12, 90)]
            jm = mask(240, 400, lambda d, s: (d.polygon([(x * s, y * s) for x, y in pts], fill=255), d.ellipse([75 * s, 150 * s, 165 * s, 235 * s], fill=255)))
            jm = jm.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(6)).point(lambda v: min(255, max(0, (v - 90) * 5)))
            jaw = shade(jm, CRAB, bevel=20, spec=0.8)
            jaw = jaw.rotate(-j * op + (-side * 14 if up else -side * 26), center=(120, 195), resample=Image.BICUBIC)
            paste(c, jaw, hx, hy)
    paste(c, ellipse(420, 300, CRAB, bevel=80, spec=0.7), cx, cy + 20)
    paste(c, ellipse(260, 110, (255, 190, 140), bevel=36, spec=0.2), cx, cy + 112)
    for k, (dx, dy) in enumerate(((-135, -50), (140, -40), (-160, 20), (165, 30))):
        paste(c, ellipse(26, 22, CRAB_D, bevel=6), cx + dx, cy + dy)
    big = 1.2 if mood in ('shock', 'scared') else 1.0
    for side in (-1, 1):
        paste(c, rrect(28, 110, 14, CRAB_D, bevel=8), cx + side * 62, cy - 150)
        paste(c, ellipse(int(112 * big), int(118 * big), (255, 255, 255), bevel=18, spec=0.5), cx + side * 64, cy - 215)
        if mood in ('cheer', 'calm'):
            e = custom(70, 40, lambda d, s: d.arc([4 * s, -34 * s, 66 * s, 34 * s], 20, 160, fill=255, width=int(10 * s)), (30, 20, 25), flat_=True)
            e = e.transpose(Image.FLIP_TOP_BOTTOM)
            paste(c, e, cx + side * 64, cy - 216)
        else:
            paste(c, ellipse(int(56 / big), int(66 / big), (28, 22, 30), bevel=8, spec=1.0, shin=60), cx + side * 60, cy - 210)
            glint(c, cx + side * 60 - 10, cy - 224, 10)
            if mood in ('worried', 'sad', 'scared'):
                paste(c, rrect(84, 18, 9, (170, 55, 30), angle=side * -22, bevel=4), cx + side * 66, cy - 292)
        if mood == 'sad':
            paste(c, ellipse(26, 40, (120, 180, 255), spec=1.0), cx + side * 92, cy - 150)
        paste(c, custom(60, 34, lambda d, s: d.ellipse([0, 0, 60 * s, 34 * s], fill=170), (255, 70, 90), flat_=True), cx + side * 118, cy + 20)
    my = cy + 22
    if mood in ('happy', 'cheer', 'calm'):
        mw = 120 if mood == 'cheer' else 96
        paste(c, custom(mw, 60, lambda d, s: d.chord([0, -60 * s, mw * s, 60 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my)
        if mood == 'cheer':
            paste(c, custom(60, 22, lambda d, s: d.ellipse([0, 0, 60 * s, 22 * s], fill=255), (240, 110, 120), flat_=True), cx, my + 16)
    elif mood in ('shock', 'scared'):
        paste(c, ellipse(56, 64, MOUTH, bevel=10), cx, my + 4)
    else:
        paste(c, custom(80, 32, lambda d, s: d.arc([0, 0, 80 * s, 56 * s], 200, 340, fill=255, width=int(10 * s)), MOUTH, flat_=True), cx, my)
    return c


# ------------------------------------------------------------------ Duke Fib
def duke_face(c, cx, cy, face):
    ey = cy - 30
    brow_c = GOLD_D
    if face in ('laugh', 'happy'):
        closed_eyes(c, cx, ey, 82, w=74, thick=12)
    else:
        big = 1.3 if face in ('shock', 'scared') else 1.0
        for side in (-1, 1):
            paste(c, ellipse(int(58 * big), int(70 * big), (28, 24, 34), bevel=10, spec=0.9, shin=60), cx + side * 82, ey)
            glint(c, cx + side * 82 - 10, ey - 14, 10)
            if face in ('smug', 'grin'):
                lid = custom(72, 44, lambda d, s: d.chord([0, 0, 72 * s, 88 * s], 180, 360, fill=255), (232, 176, 148), bevel=8, spec=0.2)
                paste(c, lid, cx + side * 82, ey - 24)
        if face in ('sad', 'cry'):
            for side in (-1, 1):
                paste(c, ellipse(26, 44, (120, 180, 255), spec=1.0), cx + side * 92, ey + 66)
    bang = {'grin': -14, 'smug': -14, 'laugh': 8, 'happy': 8, 'shock': 16, 'scared': 20, 'sad': 20, 'cry': 22, 'soft': 14, 'fake': 12}.get(face, 0)
    for side in (-1, 1):
        paste(c, rrect(100, 24, 12, brow_c, angle=-side * -bang if False else (bang if side < 0 else -bang), bevel=6), cx + side * 84, ey - 74 - (12 if face in ('shock', 'scared', 'fake') else 0))
    for side in (-1, 1):
        paste(c, custom(80, 46, lambda d, s: d.ellipse([0, 0, 80 * s, 46 * s], fill=150), (255, 110, 120), flat_=True), cx + side * 148, cy + 50)
    paste(c, ellipse(74, 64, (244, 160, 140), bevel=18, spec=0.7), cx, cy + 34)
    my = cy + 106
    if face == 'grin':
        paste(c, custom(170, 80, lambda d, s: d.chord([0, -80 * s, 170 * s, 80 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 6)
        paste(c, rrect(144, 22, 8, (255, 255, 255), bevel=4), cx, my - 18)
    elif face == 'fake':  # too-wide smile that doesn't reach the eyes
        paste(c, rrect(190, 52, 24, (255, 255, 255), bevel=6, spec=0.2), cx, my + 4)
        d = ImageDraw.Draw(c)
        for k in range(-2, 3):
            d.line([(cx + k * 34, my - 20), (cx + k * 34, my + 28)], fill=(150, 130, 140, 255), width=4)
        d.rounded_rectangle([cx - 96, my - 23, cx + 96, my + 31], 24, outline=MOUTH + (255,), width=8)
    elif face in ('laugh', 'happy'):
        paste(c, custom(160, 90, lambda d, s: d.chord([0, -90 * s, 160 * s, 90 * s], 0, 180, fill=255), MOUTH, flat_=True), cx, my + 10)
        paste(c, ellipse(80, 36, (240, 110, 120), bevel=10), cx, my + 34)
    elif face == 'smug':
        paste(c, custom(110, 44, lambda d, s: d.arc([0, -40 * s, 110 * s, 38 * s], 10, 140, fill=255, width=int(12 * s)), MOUTH, flat_=True), cx + 10, my)
    elif face in ('shock', 'scared'):
        paste(c, ellipse(80, 88, MOUTH, bevel=12), cx, my + 12)
    elif face == 'soft':
        paste(c, custom(100, 40, lambda d, s: d.arc([0, -38 * s, 100 * s, 34 * s], 20, 160, fill=255, width=int(11 * s)), MOUTH, flat_=True), cx, my + 4)
    else:
        paste(c, custom(110, 42, lambda d, s: d.arc([0, 0, 110 * s, 70 * s], 200, 340, fill=255, width=int(12 * s)), MOUTH, flat_=True), cx, my + 14)


@lru_cache(maxsize=64)
def duke(face='grin', arms=(20, 20), hair=True, button=False):
    """Duke Fib: a small round man in a blue coat with a ruff. The hair tower is drawn separately."""
    W, H = 1000, 1300
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for side in (-1, 1):
        paste(c, rrect(96, 180, 40, (245, 245, 250), bevel=24), cx + side * 72, 1130)
        paste(c, rrect(170, 84, 40, (48, 40, 60), bevel=24, spec=0.8), cx + side * 88, 1245)
        paste(c, rrect(60, 34, 10, BTN, bevel=8, spec=0.9), cx + side * 88, 1228)
    for side, a in ((-1, arms[0]), (1, arms[1])):
        paste(c, arm_sprite(220, 104, D_COAT_D, side * a, D_SKIN, 56)[0], cx + side * 180, 760)
    paste(c, ellipse(470, 460, D_COAT, bevel=100, spec=0.5), cx, 900)
    paste(c, ellipse(230, 360, (250, 240, 220), bevel=60, spec=0.3), cx, 900)
    for k in range(3):
        paste(c, ellipse(40, 40, BTN, bevel=10, spec=0.9), cx, 830 + k * 80)
    if button:
        paste(c, button_spr().resize((110, 110), Image.LANCZOS), cx - 150, 830)
    for side in (-1, 1):
        paste(c, ellipse(130, 70, BTN, bevel=20, spec=0.8), cx + side * 190, 720)  # epaulettes
    for k in range(-4, 5):
        paste(c, ellipse(96, 84, (255, 255, 255), bevel=22, spec=0.3, amb=0.65), cx + k * 48, 668 - abs(k) * 5)
    cy = 420
    for side in (-1, 1):
        paste(c, ellipse(80, 100, D_SKIN), cx + side * 208, cy + 10)
    if hair:
        paste(c, ellipse(420, 420, D_SKIN, bevel=100, spec=0.4), cx, cy)
    else:  # bald, very shiny
        paste(c, ellipse(420, 450, D_SKIN, bevel=110, spec=0.9, shin=40), cx, cy - 14)
        paste(c, ellipse(120, 60, (255, 255, 255), angle=24, bevel=20, spec=0.3, amb=1.0), cx - 80, cy - 160)
        paste(c, ellipse(34, 24, (255, 255, 255), angle=24, bevel=8, amb=1.0), cx - 8, cy - 195)
    duke_face(c, cx, cy, face)
    if hair:
        for dx, w_, a in ((-130, 200, 22), (0, 240, 0), (130, 200, -22)):
            paste(c, rrect(w_, 120, 58, GOLD, angle=a, bevel=32, spec=0.6), cx + dx, cy - 185 + abs(dx) * 0.35)
        for side in (-1, 1):
            paste(c, rrect(70, 190, 34, GOLD, angle=side * 6, bevel=22, spec=0.5), cx + side * 205, cy - 60)
    return c


DUKE_HEAD = 880  # face centre above feet


@lru_cache(maxsize=16)
def big_lobe(W_, H_, col):
    """Fat glossy roll of hair with strand lines, tilted like soft serve."""
    c = ellipse(W_, H_, col, bevel=H_ * 0.26, spec=0.45)
    a = np.array(c); m = a[..., 3].copy(); rnd = random.Random(W_)
    for k in range(26):
        v = -0.95 + 1.9 * (k + 0.5) / 26
        pts = []
        for u in np.linspace(-1, 1, 26):
            yy = v * math.sqrt(max(0, 1 - u * u * 0.96)) + 0.16 * (1 - u * u)
            pts.append([W_ / 2 + u * W_ * 0.49, H_ / 2 + yy * H_ * 0.47])
        f = rnd.choice((0.66, 0.8, 1.1, 1.2)) * (1.1 - 0.28 * max(0, v))
        cc = tuple(int(min(255, x * f)) for x in col) + (255,)
        cv2.polylines(a, [np.round(np.array(pts) * 16).astype(np.int32).reshape(-1, 1, 2)], False, cc, max(2, int(H_ * rnd.uniform(0.012, 0.03))), cv2.LINE_AA, 4)
    hl = np.array([[W_ / 2 + u * W_ * 0.4, H_ * 0.5 - H_ * 0.3 * math.sqrt(1 - u * u * 0.9)] for u in np.linspace(-0.75, 0.25, 16)])
    cv2.polylines(a, [np.round(hl * 16).astype(np.int32).reshape(-1, 1, 2)], False, tuple(int(x + (255 - x) * 0.65) for x in col) + (255,), max(3, int(H_ * 0.045)), cv2.LINE_AA, 4)
    a[..., 3] = m
    return Image.fromarray(a)


@lru_cache(maxsize=6)
def tower(tiers=7):
    """Soft-serve tower of golden hair with a tiny crown. Bottom centre sits on the head."""
    W, H = 1000, 200 * tiers + 520
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    for k in range(tiers):
        f = 1 - k / (tiers + 0.6)
        w_, h_ = int(250 + 560 * f ** 0.85), int(190 + 150 * f)
        lob = big_lobe(w_, h_, GOLD if k % 2 else (238, 166, 44)).rotate(9, resample=Image.BICUBIC, expand=True)
        paste(c, lob, cx + (14 if k % 2 else -14), H - 190 - k * 200)
    top = H - 190 - tiers * 200
    hair_flow(c, [(cx - 70, top + 150), (cx + 10, top + 60), (cx + 70, top - 10), (cx + 30, top - 70)], 190, GOLD, taper=0.9, wav=0.0, root=1)
    cr = custom(190, 130, lambda d, s: d.polygon([(0, 130 * s), (0, 30 * s), (48 * s, 80 * s), (95 * s, 0), (142 * s, 80 * s), (190 * s, 30 * s), (190 * s, 130 * s)], fill=255), (240, 80, 110), bevel=16, spec=0.9)
    paste(c, cr.rotate(-12, expand=True, resample=Image.BICUBIC), cx + 20, top + 60)
    return c


# ------------------------------------------------------------------ props
@lru_cache(maxsize=2)
def spinach_cake(slice_=True):
    W, H = 640, 460
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    paste(c, ellipse(620, 110, (245, 245, 252), bevel=24, spec=0.6), cx, 390)
    paste(c, rrect(450, 230, 50, (98, 150, 70), bevel=50, spec=0.3), cx, 270)
    paste(c, rrect(470, 90, 44, (130, 196, 90), bevel=30, spec=0.6), cx, 170)
    rnd = random.Random(2)
    for k in range(6):
        paste(c, ellipse(80, int(rnd.uniform(70, 130)), (130, 196, 90), bevel=20, spec=0.6), cx - 190 + k * 76, 215)
    for k in range(9):
        paste(c, ellipse(64, 34, (46, 118, 54), angle=rnd.uniform(-60, 60), bevel=10, spec=0.4), cx - 180 + k * 45, 140 + rnd.uniform(-20, 20))
    for k in range(5):
        paste(c, ellipse(30, 22, (60, 96, 44), bevel=6), cx + rnd.uniform(-180, 180), 290 + rnd.uniform(-30, 60))
    return c


@lru_cache(maxsize=2)
def whale():
    W, H = 900, 560
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, poly([(0, 0), (110, 60), (220, 0), (150, 150), (70, 150)], (70, 140, 220), bevel=26, spec=0.5)[0], 790, 170)
    paste(c, rrect(260, 110, 50, (70, 140, 220), angle=28, bevel=34, spec=0.5), 690, 290)
    paste(c, ellipse(640, 400, (80, 152, 232), bevel=110, spec=0.6), 350, 330)
    paste(c, ellipse(480, 170, (215, 236, 252), bevel=50, spec=0.3), 300, 440)
    paste(c, ellipse(40, 50, (28, 24, 34), bevel=8, spec=1.0), 190, 300)
    glint(c, 182, 288, 8)
    paste(c, custom(200, 70, lambda d, s: d.chord([0, -70 * s, 200 * s, 70 * s], 0, 180, fill=255), MOUTH, flat_=True), 170, 400)
    pap = Image.new('RGBA', (170, 200), (0, 0, 0, 0))
    paste(pap, rrect(160, 190, 8, (255, 255, 250), bevel=6, spec=0.2, amb=0.7), 85, 100)
    d = ImageDraw.Draw(pap)
    for k in range(5):
        d.line([(26, 40 + k * 30), (140 - (k % 2) * 30, 40 + k * 30)], fill=(90, 120, 200, 255), width=8)
    paste(c, pap.rotate(20, expand=True, resample=Image.BICUBIC), 110, 420)
    for k in (-1, 0, 1):
        paste(c, rrect(26, 120, 13, (160, 215, 255), angle=-k * 30, bevel=8, spec=0.8), 350 + k * 44, 70 + abs(k) * 12)
    return c


@lru_cache(maxsize=2)
def fishbowl(pony=True):
    W, H = 900, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, 480
    bowl = ellipse(760, 700, (150, 215, 250), bevel=110, spec=0.9, amb=0.75)
    a = np.array(bowl); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    paste(c, Image.fromarray(a), cx, cy)
    wm = custom(700, 520, lambda d, s: d.chord([0, -250 * s, 700 * s, 520 * s], 0, 180, fill=255), (90, 180, 240), flat_=True)
    a = np.array(wm); a[..., 3] = (a[..., 3] * 0.45).astype(np.uint8)
    paste(c, Image.fromarray(a), cx, cy + 60)
    for k in range(14):
        paste(c, ellipse(60, 40, [(240, 120, 150), (255, 220, 120), (150, 220, 180)][k % 3], bevel=10, spec=0.6), cx - 230 + k * 36, cy + 285 + (k % 2) * 14 - abs(k - 6.5) * 4)
    # goldfish
    fx, fy = cx - 20, cy + 60
    paste(c, poly([(0, 0), (120, 70), (0, 140), (34, 70)], (255, 150, 50), bevel=20, spec=0.6)[0].transpose(Image.FLIP_LEFT_RIGHT), fx + 190, fy)
    paste(c, ellipse(300, 220, (255, 160, 50), bevel=60, spec=0.7), fx, fy)
    paste(c, ellipse(100, 60, (255, 190, 90), angle=20, bevel=16), fx + 40, fy + 40)
    for k, dx in enumerate((-85, -5)):
        paste(c, ellipse(60, 66, (255, 255, 255), bevel=10), fx + dx, fy - 30)
        paste(c, ellipse(34, 40, (28, 22, 30), bevel=6, spec=1.0), fx + dx - 4, fy - 28)
        glint(c, fx + dx - 10, fy - 38, 6)
    paste(c, custom(60, 34, lambda d, s: d.chord([0, -34 * s, 60 * s, 34 * s], 0, 180, fill=255), MOUTH, flat_=True), fx - 60, fy + 42)
    if pony:
        paste(c, ellipse(190, 90, (160, 84, 50), bevel=24, spec=0.5), fx - 10, fy - 100)
        hair_flow(c, [(fx + 30, fy - 110), (fx + 60, fy - 220), (fx + 190, fy - 240), (fx + 240, fy - 130), (fx + 215, fy - 20)], 96, (190, 104, 60), taper=0.6, wav=0.03)
        paste(c, bow((255, 110, 170)).resize((130, 90)), fx + 42, fy - 150)
    paste(c, rrect(560, 60, 30, (190, 230, 250), bevel=16, spec=0.9), cx, cy - 320)
    return c


@lru_cache(maxsize=2)
def fountain():
    W, H = 1300, 900
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cx = W // 2
    st, std = (214, 206, 222), (182, 172, 196)
    paste(c, rrect(1260, 230, 80, std, bevel=60, spec=0.4), cx, 770)
    paste(c, ellipse(1260, 220, st, bevel=50, spec=0.4), cx, 670)
    paste(c, ellipse(1120, 160, (110, 200, 245), bevel=40, spec=0.8), cx, 670)
    paste(c, rrect(250, 420, 60, st, bevel=50, spec=0.4), cx, 480)
    paste(c, ellipse(720, 170, std, bevel=50, spec=0.5), cx, 270)
    paste(c, ellipse(660, 110, st, bevel=34, spec=0.5), cx, 235)
    return c  # standing platform at y=235


@lru_cache(maxsize=4)
def water_jet(h=300):
    c = Image.new('RGBA', (80, h), (0, 0, 0, 0))
    a = np.array(rrect(40, h - 10, 20, (170, 225, 255), bevel=12, spec=0.9, amb=0.8))
    a[..., 3] = (a[..., 3] * 0.8).astype(np.uint8)
    paste(c, Image.fromarray(a), 40, h / 2)
    return c


@lru_cache(maxsize=2)
def cow(hairy=True):
    W, H = 900, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wh, bk = (250, 248, 245), (60, 52, 60)
    for dx in (-200, -110, 130, 220):
        paste(c, rrect(80, 240, 30, wh, bevel=22), 480 + dx, 600)
        paste(c, rrect(84, 56, 20, bk, bevel=12, spec=0.6), 480 + dx, 715)
    paste(c, rrect(620, 340, 150, wh, bevel=90, spec=0.4), 500, 400)
    paste(c, ellipse(190, 150, bk, bevel=40, spec=0.4), 560, 330)
    paste(c, ellipse(140, 120, bk, bevel=34, spec=0.4), 720, 440)
    paste(c, ellipse(150, 90, (255, 170, 180), bevel=26), 620, 560)
    hx, hy = 220, 260
    for side in (-1, 1):
        paste(c, ellipse(130, 70, bk, angle=side * 14, bevel=20), hx + side * 170, hy - 40)
        paste(c, ellipse(44, 90, (235, 220, 180), angle=side * -18, bevel=14, spec=0.6), hx + side * 90, hy - 165)
    paste(c, rrect(290, 320, 110, wh, bevel=60, spec=0.4), hx, hy)
    paste(c, ellipse(290, 160, (255, 180, 188), bevel=44, spec=0.5), hx, hy + 110)
    for side in (-1, 1):
        paste(c, ellipse(34, 28, (200, 110, 130), bevel=6), hx + side * 55, hy + 95)
        paste(c, ellipse(50, 62, (28, 22, 30), bevel=8, spec=1.0), hx + side * 72, hy - 30)
        glint(c, hx + side * 72 - 8, hy - 42, 9)
    paste(c, custom(90, 30, lambda d, s: d.arc([0, -30 * s, 90 * s, 28 * s], 20, 160, fill=255, width=int(9 * s)), MOUTH, flat_=True), hx, hy + 150)
    if hairy:
        for k in range(-2, 3):
            paste(c, ellipse(96, 90, GOLD, bevel=24, spec=0.5), hx + k * 50, hy - 160 + abs(k) * 10)
    return c


@lru_cache(maxsize=4)
def goose(honk=False):
    W, H = 640, 760
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    wh, org = (250, 250, 252), (255, 150, 50)
    for dx in (-40, 70):
        paste(c, rrect(26, 120, 12, org, bevel=8), 360 + dx, 660)
        paste(c, ellipse(110, 40, org, bevel=12, spec=0.6), 345 + dx, 722)
    paste(c, poly([(0, 0), (150, 70), (0, 150)], wh, bevel=26)[0], 560, 420)
    paste(c, ellipse(430, 300, wh, bevel=80, spec=0.4, amb=0.6), 370, 490)
    paste(c, ellipse(250, 160, (226, 230, 242), angle=-12, bevel=40, spec=0.4), 420, 480)
    paste(c, rrect(100, 380, 48, wh, angle=-8, bevel=32, spec=0.4, amb=0.6), 215, 320)
    hx, hy = 185, 150
    if honk:
        paste(c, poly([(120, 40), (0, 0), (120, 80)], org, bevel=12, spec=0.8)[0], hx - 110, hy - 24)
        paste(c, poly([(120, 0), (0, 70), (120, 50)], org, bevel=12, spec=0.8)[0], hx - 105, hy + 48)
    else:
        paste(c, ellipse(150, 60, org, bevel=16, spec=0.8), hx - 90, hy + 16)
    paste(c, ellipse(190, 170, wh, bevel=44, spec=0.5, amb=0.6), hx, hy)
    paste(c, ellipse(34, 42, (28, 22, 30), bevel=6, spec=1.0), hx - 20, hy - 20)
    glint(c, hx - 26, hy - 30, 6)
    paste(c, rrect(66, 16, 8, (120, 120, 140), angle=-24, bevel=4), hx - 18, hy - 56)
    return c


@lru_cache(maxsize=2)
def sock():
    c = Image.new('RGBA', (300, 360), (0, 0, 0, 0))
    paste(c, rrect(120, 230, 40, (250, 250, 250), bevel=20), 110, 130)
    paste(c, rrect(220, 110, 55, (250, 250, 250), bevel=26), 155, 250)
    for k in range(3):
        paste(c, rrect(122, 20, 8, (70, 150, 230), bevel=6), 110, 46 + k * 38)
    for k, (x, y) in enumerate(((70, 330), (140, 338), (215, 328))):
        paste(c, ellipse(22, 34, (120, 195, 255), bevel=6, spec=1.0), x, y)
    return c


@lru_cache(maxsize=2)
def flashlight():
    c = Image.new('RGBA', (300, 140), (0, 0, 0, 0))
    paste(c, rrect(190, 64, 22, (70, 80, 100), bevel=18, spec=0.9), 110, 70)
    paste(c, poly([(0, 30), (70, 0), (70, 110), (0, 80)], (90, 100, 125), bevel=16, spec=0.9)[0], 225, 70)
    paste(c, ellipse(34, 104, (255, 250, 200), bevel=8, amb=1.0), 262, 70)
    paste(c, rrect(36, 18, 8, (240, 80, 80), bevel=5), 120, 40)
    return c


@lru_cache(maxsize=2)
def storybook():
    W, H = 620, 420
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(600, 390, 26, (200, 60, 80), bevel=20, spec=0.5), W // 2, H // 2 + 8)
    for side in (-1, 1):
        paste(c, rrect(276, 350, 16, (255, 252, 238), bevel=22, spec=0.1, amb=0.65), W // 2 + side * 138, H // 2)
    m = moon_spr().resize((150, 150), Image.LANCZOS)
    paste(c, m, W // 2 - 138, H // 2 - 50)
    d = ImageDraw.Draw(c)
    for k in range(5):
        d.line([(W // 2 + 40, 90 + k * 50), (W // 2 + 230 - (k % 2) * 50, 90 + k * 50)], fill=(150, 140, 160, 255), width=9)
    for k in range(2):
        d.line([(60, 300 + k * 40), (250 - k * 60, 300 + k * 40)], fill=(150, 140, 160, 255), width=9)
    return c


@lru_cache(maxsize=4)
def bubble(w_=900, h_=620):
    """Thought bubble."""
    c = Image.new('RGBA', (w_, h_ + 190), (0, 0, 0, 0))
    def fn(d, s):
        n = 12
        d.ellipse([w_ * .12 * s, h_ * .14 * s, w_ * .88 * s, h_ * .86 * s], fill=255)
        for k in range(n):
            a = k / n * 2 * math.pi
            x, y, r = w_ / 2 + math.cos(a) * w_ * 0.35, h_ / 2 + math.sin(a) * h_ * 0.31, h_ * 0.175
            d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255)
    paste(c, custom(w_, h_, fn, (252, 252, 255), bevel=30, spec=0.1, amb=0.75), w_ // 2, h_ // 2)
    return c


@lru_cache(maxsize=2)
def convertible():
    """Open-top car body (drawn in front of its passengers)."""
    W, H = 1100, 480
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    paste(c, rrect(26, 200, 12, (200, 230, 250), angle=-24, bevel=8, spec=0.9), 800, 110)
    paste(c, rrect(1040, 220, 100, (70, 190, 170), bevel=60, spec=0.7), 550, 280)
    paste(c, rrect(330, 120, 60, (70, 190, 170), bevel=40, spec=0.7), 880, 220)
    paste(c, rrect(1000, 26, 12, (240, 240, 245), bevel=8, spec=0.9), 550, 320)
    paste(c, ellipse(70, 80, (255, 240, 170), bevel=16, spec=0.9, amb=0.9), 1040, 250)
    for x in (250, 850):
        paste(c, ellipse(200, 200, (44, 42, 54), bevel=36), x, 376)
        paste(c, ellipse(96, 96, (220, 222, 232), bevel=16, spec=0.9), x, 376)
    return c
