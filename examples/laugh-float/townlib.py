"""Shared helpers for the 'laugh and you float' story."""
import math, random
from engine import *
from chars3 import cake, rain_streaks
from cast import *

T_HEAD = 790   # Theo head center above feet (s=1)


def wob(t, seed=0, a=18):
    return a * math.sin(t * 2.1 + seed * 1.7)


def float_put(w, spr, x, yb, s, lift, t, seed=0, ang=None, sx=1.0, sy=1.0, alpha=1.0):
    """Ground shadow that shrinks as the sprite floats, then the sprite lifted with a gentle sway."""
    if lift > 5:
        k = max(0.25, 1 - lift / 1400)
        sh = soft_shadow_c(int(spr.size[0] * s * 0.6 * k), int(max(20, 70 * s * k)))
        w.alpha_composite(sh, (int(x - sh.size[0] / 2), int(yb - sh.size[1] / 2)))
        a = (4 * math.sin(t * 2.3 + seed) if ang is None else ang)
        put(w, spr, x, yb - lift + wob(t, seed) * min(1, lift / 150), s=s, sx=sx, sy=sy, ang=a, shadow=False, alpha=alpha)
    else:
        put(w, spr, x, yb, s=s, sx=sx, sy=sy, ang=ang or 0, alpha=alpha)


def draw_theo(w, t, x, yb, s, face='happy', arms=(8, 8), lift=0, boots=False, tilt=0, flip=False, seed=0):
    spr = theo(face, arms, tilt, boots)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3)
    float_put(w, spr, x, yb, s, lift, t, seed, sx=b[0], sy=b[1])


def draw_bounce(w, t, x, yb, s, mood='happy', lift=0, boots=False, flip=False, seed=1, ang=None):
    spr = bounce(mood, boots)
    if flip:
        spr = flipx(spr)
    b = bob(t, 2.4, 0.04)
    float_put(w, spr, x, yb, s, lift, t, seed, ang=ang, sx=b[0], sy=b[1])


def draw_gravel(w, t, x, yb, s, face='grump', arm_up=False, lift=0, float_pose=False, flip=False, sq=(1, 1)):
    spr = gravel(face, arm_up, float_pose)
    if flip:
        spr = flipx(spr)
    float_put(w, spr, x, yb, s, lift, t, 5, ang=0 if lift < 5 else None, sx=sq[0], sy=sq[1])


def boots_on(w, x, yb, s, p=1.0, shake=0.0):
    """Two iron boots at a character's feet (s = boot scale). p = pop-in progress."""
    if p <= 0:
        return
    q = ease_out_back(min(1, p))
    for side in (-1, 1):
        put(w, iron_boot() if side > 0 else flipx(iron_boot()), x + side * 60 * s + shake, yb + 8, s=s * q, shadow=False)


def lift_of(t, t0, h, d=0.8):
    return h * ease_out(p_(t, t0, d))


TOWN = [('kid', 0, 260, 0.72), ('teacher', None, 520, 0.68), ('mayor', None, 1110, 0.95), ('kid', 3, 1370, 0.72)]


def folk(kind, i):
    if kind == 'kid':
        return kid(i)
    if kind == 'teacher':
        return teacher(False)
    return mayor(False)


def draw_town_folk(w, t, yb=2560, lifts=(0, 0, 0, 0), boots=False, boot_p=(1, 1, 1, 1), shake=0.0, xs=None):
    out = []
    for k, (kind, i, x, s) in enumerate(TOWN):
        if xs:
            x = xs[k]
        spr = folk(kind, i)
        lf = lifts[k]
        sh = shake * math.sin(t * 47 + k * 2)
        float_put(w, spr, x + sh, yb, s, lf, t, seed=k + 2, ang=0 if lf < 5 else None)
        if boots and lf < 5:
            boots_on(w, x + sh, yb, s * 0.75, boot_p[k], 0)
        out.append((x, yb - lf, s, spr))
    return out


def side_closeup(t, t0, mood='laugh', bg='day', boots=False, extra=None, confetti=True, gray=0.0):
    w = blurred(bg).copy()
    if extra:
        extra(w)
    q = p_(t, t0 - 0.1, 0.3)
    hop = math.sin(clamp01((t - t0) / 0.7) * math.pi) * (260 if confetti else 30)
    s = 2.4 * (0.8 + 0.2 * ease_out_back(q))
    b = bob(t, 2.4, 0.04)
    put(w, bounce(mood, boots), 810, 1900 - hop, s=s, sx=b[0], sy=b[1], ang=6 * math.sin(t * 6) if confetti else 0, shadow=False, anchor='c')
    z = 1.3 + 0.2 * ease_out(p_(t, t0, 0.25))
    img = cam(w, 810, 1750, z)
    if gray:
        img = desat(img, gray)
    fx = {'confetti': t0} if confetti else {}
    return img, fx


def desat(img, q):
    arr = np.asarray(img.convert('RGB')).astype(np.float32)
    g = arr.mean(2, keepdims=True)
    return Image.fromarray((arr * (1 - q) + g * q).astype(np.uint8)).convert('RGBA')


def vig(img, amt):
    return vignette(img, amt) if amt > 0.01 else img


def blend_bg(a, b, q):
    if q <= 0:
        return bg_town(a).copy()
    if q >= 1:
        return bg_town(b).copy()
    return Image.blend(bg_town(a), bg_town(b), q)


@lru_cache(maxsize=2)
def bg_night():
    img = Image.blend(bg_town('dusk'), Image.new('RGBA', (W, H), (20, 25, 70, 255)), 0.55)
    d = ImageDraw.Draw(img)
    rnd = random.Random(4)
    for k in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 1500)
        r = rnd.uniform(3, 8)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 230))
    return img


@lru_cache(maxsize=2)
def bg_sea():
    img = sky_grad((95, 180, 255), (210, 240, 255))
    for (x, y, w_, h_, sd) in [(300, 500, 520, 250, 1), (1200, 800, 440, 210, 2)]:
        paste(img, cloud(w_, h_, sd), x, y)
    sea = sky_grad((60, 150, 220), (25, 90, 170), h=H - 1700)
    img.alpha_composite(sea, (0, 1700))
    d = ImageDraw.Draw(img)
    for y in range(1760, H, 110):
        for x in range(-40, W, 220):
            d.arc([x, y, x + 160, y + 50], 200, 340, fill=(200, 235, 255, 200), width=8)
    return img


@lru_cache(maxsize=2)
def bg_hill():
    img = bg_town('dusk').copy()
    paste(img, ellipse(2200, 1300, (120, 150, 110), bevel=160, spec=0.1), 810, 2900)
    return img


@lru_cache(maxsize=2)
def ceiling_class():
    img = bg_class().copy()
    paste(img, rrect(W + 60, 300, 20, (225, 200, 165), bevel=30, spec=0.2), W // 2, 120)
    for x in (300, 810, 1320):
        paste(img, rrect(160, 40, 18, (255, 250, 220), bevel=12, spec=0.8, amb=1.0), x, 285)
    return img


def chalk_math(w):
    f = ImageFont.truetype(FONT, 110)
    d = ImageDraw.Draw(w)
    d.text((780, 840), "1 + 1 = 2", font=f, fill=(235, 240, 235, 255))


def podium(w, x, yb):
    paste(w, rrect(380, 420, 40, (150, 90, 55), bevel=40, spec=0.4), x, yb - 210)
    paste(w, rrect(420, 50, 20, (190, 120, 70), bevel=16), x, yb - 420)
    paste(w, rrect(120, 80, 20, (220, 190, 60), bevel=14, spec=0.8), x, yb - 260)


def table_party(w, x, yb):
    paste(w, rrect(900, 60, 20, (255, 160, 190), bevel=20), x, yb)
    for dx in (-380, 380):
        paste(w, rrect(40, 380, 18, (200, 120, 150), bevel=12), x + dx, yb + 210)


def ha(w, x, y, p, size=1.0, seed=0, n=3):
    """Little floating 'ha' bubbles drifting up from a laugher."""
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(n):
        ph = clamp01(p * 1.4 - k * 0.18)
        if 0 < ph < 1:
            a = math.sin(ph * math.pi)
            spr = ha_img()
            put(w, spr, x + rnd.uniform(-120, 120) * size + 40 * math.sin(ph * 6 + k), y - ph * 380 * size, s=0.8 * size * (0.6 + 0.4 * a), alpha=a, shadow=False, anchor='c', ang=rnd.uniform(-15, 15))


@lru_cache(maxsize=1)
def ha_img():
    f = ImageFont.truetype(FONT, 120)
    m = Image.new('L', (260, 180), 0)
    ImageDraw.Draw(m).text((20, -10), 'ha', font=f, fill=255)
    return shade(m, (255, 230, 90), bevel=12, spec=0.8)


@lru_cache(maxsize=1)
def qmark_cached():
    f = ImageFont.truetype(FONT, 420)
    m = Image.new('L', (360, 520), 0)
    ImageDraw.Draw(m).text((30, -40), '?', font=f, fill=255)
    return shade(m, (255, 214, 0), bevel=24, spec=0.8)


def card_scene(t, bg='day'):
    w = blurred(bg).copy()
    t0 = BOUNDS[N]
    put(w, bounce('laugh'), 560, 2350 - 120 * math.sin(t * 2.5), s=1.6, shadow=False, anchor='c', ang=8 * math.sin(t * 3))
    put(w, theo('laugh', (150, 150)), 1150, 2900 - 90 * math.sin(t * 2.2 + 1), s=1.0, shadow=False)
    img = cam(w, 810, 1900, 1.12)
    img = Image.blend(img, Image.new('RGBA', img.size, (20, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 600, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 780, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 700, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
