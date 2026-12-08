"""Glossy toy-plastic sprite toolkit: draw a 2D mask, inflate it into a soft-lit 3D-looking part."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

SS = 3  # supersampling for mask edges
LIGHT = np.array([-0.45, -0.75, 0.75])
LIGHT = LIGHT / np.linalg.norm(LIGHT)
HALF = LIGHT + np.array([0, 0, 1.0])
HALF = HALF / np.linalg.norm(HALF)


def mask(w, h, fn):
    im = Image.new('L', (int(w * SS), int(h * SS)), 0)
    fn(ImageDraw.Draw(im), SS)
    return im.resize((int(w), int(h)), Image.LANCZOS)


def shade(m, color, bevel=None, spec=0.55, shin=28, curve=2.6, amb=0.48, fres=0.35, ao=0.16):
    """m: L mask image. Returns RGBA with soft 3D shading."""
    a = np.asarray(m, np.float32) / 255.0
    h, w = a.shape
    if bevel is None:
        bevel = max(2.0, min(h, w) * 0.16)
    pad = int(bevel * 3) + 2
    big = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
    big[pad:pad + h, pad:pad + w] = a
    hb = gaussian_filter(big, bevel, mode='constant')[pad:pad + h, pad:pad + w]
    hgt = np.sqrt(np.clip(hb, 0, 1))
    gy, gx = np.gradient(hgt * bevel * curve)
    nx, ny, nz = -gx, -gy, np.ones_like(gx)
    n = np.sqrt(nx * nx + ny * ny + 1)
    nx, ny, nz = nx / n, ny / n, nz / n
    diff = np.clip(nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2], 0, 1)
    sp = np.clip(nx * HALF[0] + ny * HALF[1] + nz * HALF[2], 0, 1) ** shin
    c = np.array(color[:3], np.float32) / 255.0
    rgb = c[None, None, :] * (amb + 0.62 * diff[..., None])
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    rgb = rgb * (1.04 - ao * yy)
    fr = (1 - nz) ** 2
    rgb = rgb + fr[..., None] * np.array([0.55, 0.68, 0.9], np.float32) * fres
    rgb = rgb + sp[..., None] * spec
    rgb = np.clip(rgb, 0, 1)
    out = np.dstack([rgb * 255, a * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def flat(m, color, alpha=1.0):
    a = np.asarray(m, np.float32) * alpha
    h, w = a.shape
    rgb = np.empty((h, w, 3), np.uint8)
    rgb[:] = color[:3]
    return Image.fromarray(np.dstack([rgb, a.astype(np.uint8)]), 'RGBA')


# ---------- shape helpers (return sprite, anchor = center) ----------
def rrect(w, h, r, color, angle=0, **kw):
    m = mask(w, h, lambda d, s: d.rounded_rectangle([0, 0, w * s - 1, h * s - 1], r * s, fill=255))
    if angle:
        m = m.rotate(angle, resample=Image.BICUBIC, expand=True)
    return shade(m, color, **kw)


def ellipse(w, h, color, angle=0, **kw):
    m = mask(w, h, lambda d, s: d.ellipse([0, 0, w * s - 1, h * s - 1], fill=255))
    if angle:
        m = m.rotate(angle, resample=Image.BICUBIC, expand=True)
    return shade(m, color, **kw)


def poly(points, color, **kw):
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    x0, y0 = min(xs), min(ys)
    w, h = max(xs) - x0 + 2, max(ys) - y0 + 2
    pts = [(p[0] - x0 + 1, p[1] - y0 + 1) for p in points]
    m = mask(w, h, lambda d, s: d.polygon([(x * s, y * s) for x, y in pts], fill=255))
    return shade(m, color, **kw), (x0 - 1, y0 - 1)


def custom(w, h, fn, color, flat_=False, **kw):
    m = mask(w, h, fn)
    return flat(m, color) if flat_ else shade(m, color, **kw)


def paste(canvas, spr, cx, cy, anchor='c'):
    w, h = spr.size
    if anchor == 'c':
        x, y = cx - w / 2, cy - h / 2
    elif anchor == 'tl':
        x, y = cx, cy
    elif anchor == 'b':
        x, y = cx - w / 2, cy - h
    canvas.alpha_composite(spr, (int(round(x)), int(round(y))))


def soft_shadow(w, h, alpha=0.32, blur=None):
    blur = blur or h * 0.35
    pad = int(blur * 3)
    im = Image.new('L', (int(w + 2 * pad), int(h + 2 * pad)), 0)
    ImageDraw.Draw(im).ellipse([pad, pad, pad + w, pad + h], fill=int(255 * alpha))
    im = im.filter(ImageFilter.GaussianBlur(blur))
    return flat(im, (20, 30, 60))


def glint(canvas, cx, cy, r):
    g = custom(r * 2, r * 2, lambda d, s: d.ellipse([0, 0, r * 2 * s - 1, r * 2 * s - 1], fill=255), (255, 255, 255), flat_=True)
    paste(canvas, g, cx, cy)


def stroke_sprite(w, h, fn, color, width=1.0):
    return custom(w, h, fn, color, flat_=True)


def transform(spr, scale=1.0, sx=1.0, sy=1.0, angle=0.0):
    w, h = spr.size
    nw, nh = max(1, int(w * scale * sx)), max(1, int(h * scale * sy))
    out = spr.resize((nw, nh), Image.BILINEAR) if (nw, nh) != (w, h) else spr
    if angle:
        out = out.rotate(angle, resample=Image.BICUBIC, expand=True)
    return out


def ease_out_back(x, s=1.70158):
    x = min(max(x, 0), 1) - 1
    return x * x * ((s + 1) * x + s) + 1


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(max(x, 0), 1)
    return 3 * x * x - 2 * x * x * x


def clamp01(x):
    return min(max(x, 0.0), 1.0)
