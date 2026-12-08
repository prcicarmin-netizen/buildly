"""Shared helpers for the rain-cloud story scenes."""
import math, random
from engine import *
from chars3 import *

HEAD = 790     # head center above feet (s=1)
CLOUD_UP = 1270  # Drizzle above feet (s=1)


def rain_from(w, x, y_top, y_bot, width, t, amt=1.0, seed=0):
    if amt <= 0:
        return
    d = ImageDraw.Draw(w)
    rnd = random.Random(seed)
    n = int(14 * amt * width / 200)
    for k in range(n):
        xx = x + rnd.uniform(-width / 2, width / 2)
        sp = rnd.uniform(900, 1400)
        L = y_bot - y_top
        if L <= 0:
            return
        yy = y_top + ((t * sp + rnd.uniform(0, L)) % L)
        d.line([(xx, yy), (xx, yy + 34)], fill=(140, 190, 255, 230), width=7)


def draw_noa(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, hug=False, flip=False,
             cloud='happy', ctint=0.0, cscale=1.0, rain=0.0, cy_off=0, hop=0, alpha=1.0):
    spr = noa(face, arms, tilt, hug)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], alpha=alpha)
    if cloud:
        draw_cloud_over(w, t, x, yb - hop, s, cloud, ctint, cscale, rain, cy_off)


def draw_cloud_over(w, t, x, yb, s, mood='happy', tint=0.0, cscale=1.0, rain=0.0, cy_off=0, seed=0):
    cy = yb - CLOUD_UP * s - 80 * s * (cscale - 1) + cy_off + 18 * s * math.sin(t * 2.2)
    if rain > 0:
        rain_from(w, x, cy + 70 * s * cscale, yb - (HEAD + 230) * s, 300 * s * cscale, t, rain, seed)
    put(w, drizzle(mood, round(tint, 1)), x, cy, s=0.62 * s * cscale, shadow=False, anchor='c')


def personal_cloud(w, t, x, yb_head_top, s=0.5, mood='sad', tint=0.3, rain=1.0, seed=0):
    cy = yb_head_top - 170 * s + 10 * math.sin(t * 2 + seed)
    if rain > 0:
        rain_from(w, x, cy + 50 * s, yb_head_top, 260 * s, t, rain, seed)
    put(w, drizzle(mood, round(tint, 1)), x, cy, s=0.55 * s, shadow=False, anchor='c')


def mini_rainbow(w, x, y, s, p):
    if p <= 0:
        return
    put(w, rainbow(600), x, y, s=s * ease_out_back(min(1, p)), shadow=False, anchor='c', alpha=min(1, p * 2))


def side_closeup(t, t0, mood='cheer', bg='day', rain=0.0, extra=None, confetti=True, tint=0.0):
    w = blurred(bg).copy()
    if extra:
        extra(w)
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.6) * math.pi) * (200 if confetti else 40)
    s = 2.6 * (0.8 + 0.2 * ease_out_back(q))
    b = bob(t, 2.4, 0.04)
    cy = 1500 - hop
    if rain:
        rain_from(w, 810, cy + 200, 2880, 700, t, rain * 3)
    put(w, drizzle(mood, tint), 810, cy, s=s, sx=b[0], sy=b[1], ang=6 * math.sin(t * 6) if confetti else 0, shadow=False, anchor='c')
    z = 1.3 + 0.25 * ease_out(p_(t, t0, 0.25))
    fx = {'confetti': t0} if confetti else {}
    return cam(w, 810, 1550, z), fx


FOLK = None


def folks():
    return [(teacher(False), 0.8), (mayor(False), 1.0), (kid(0), 0.78), (kid(2), 0.78), (kid(3), 0.78), (kid(1), 0.78)]


def head_top(spr, s, yb):
    return yb - spr.size[1] * s
