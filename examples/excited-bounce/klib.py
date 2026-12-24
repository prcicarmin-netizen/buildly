"""Helpers for the excited-bounce story."""
from kcast import *

GY = 2790


def bnc(t, t0, h=420, per=0.55, n=99, decay=0.0):
    """Bounce height after t0: hops of height h, period per, optionally decaying."""
    if t < t0:
        return 0.0
    u = (t - t0) / per
    if u >= n:
        return 0.0
    k = int(u)
    return h * (math.exp(-decay * k)) * math.sin((u - k) * math.pi)


def sq_of(t, t0, per=0.55, n=99):
    """squash factor near each landing (1 = none)"""
    if t < t0:
        return 1.0
    u = (t - t0) / per
    if u >= n + 0.3:
        return 1.0
    f = u - int(u)
    d = min(f, 1 - f)
    return 1 - 0.18 * max(0, 1 - d * 8)


def draw_kai(w, t, x, yb, s, face='happy', arms=(8, 8), tilt=0, hop=0.0, ang=0.0, shadow=True, flip=False, shoes=True, sq=1.0):
    if shadow:
        ground_shadow(w, x, yb, 440 * s * (1 - min(0.5, hop / 2000)), 60 * s)
    spr = kai(face, qa(arms), int(tilt), shoes)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * (2 - sq), sy=b[1] * sq, ang=ang, shadow=False)


def kai_head_xy(x, yb, s):
    return x, yb - KAI_FACE * s


def draw_gum(w, t, x, yb, s, mood='happy', hop=0.0, ang=0.0, flap=0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 600:
        ground_shadow(w, x, yb, 330 * s, 44 * s)
    if mood in ('cheer', 'laugh') and flap == 0:
        flap = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = gumdrop(mood, flap)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)


def draw_stick(w, t, x, yb, s, face='frown', arms=(12, 12), roll=False, point=False, shoes=True, hop=0.0, ang=0.0, shadow=True, flip=False, red=0.0, sq=1.0, notape=False):
    if shadow:
        ground_shadow(w, x, yb, 620 * s, 70 * s)
    spr = stickler(face, qa(arms), roll, point, shoes, notape)
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * (2 - sq), sy=b[1] * sq, ang=ang, shadow=False)


def stick_head(x, yb, s):
    return x, yb - ST_HEAD * s


def folk_b(w, t, x, yb, s, kind, face='happy', hop=0.0, flip=False, taped=False, sq=1.0):
    spr = dog() if kind == 'dog' else skid(kind, sad=(face == 'sad')) if isinstance(kind, int) else (grandpa(face if face in ('happy', 'sad') else 'happy') if kind == 'grandpa' else adult(kind, False, face))
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, spr.size[0] * 0.6 * s * (1 - min(0.5, hop / 2000)), 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * (2 - sq), sy=b[1] * sq, shadow=False)
    if taped:
        put(w, tape_strip(int(spr.size[0] * 0.9), 70), x, yb + 10 * s, s=s, shadow=False)
    return spr.size


def night(img, q=1.0):
    if q <= 0:
        return img
    a = np.asarray(img).astype(np.float32).copy()
    a[..., 0] *= 1 - 0.55 * q
    a[..., 1] *= 1 - 0.45 * q
    a[..., 2] = a[..., 2] * (1 - 0.2 * q) + 30 * q
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


def town_tree(w, x=810, yb=GY - 40, s=1.25):
    put(w, xmas_tree(), x, yb, s=s)
    return x, yb - TREE_TOP * s


def taped_gum(w, t, x, y, s, mood='flat'):
    """Gumdrop squashed flat with an X of tape, centre at y."""
    put(w, gumdrop(mood), x, y + 250 * s, s=s, sy=0.8, shadow=False)
    put(w, tape_x(300), x, y + 190 * s, s=s * 1.1, shadow=False)


def gside(t, t0, mood='cheer', bg='snow', confetti=True, dark=0.0):
    """Gumdrop fills the frame on the catchphrase and bounces."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 2.0 * (0.72 + 0.28 * qq)
    if confetti:
        hp = bnc(t, t0, 260, 0.32, 3)
        sq = sq_of(t, t0, 0.32, 3)
        draw_gum(w, t, 810, 2500, s, mood, hop=hp, shadow=False, sx=2 - sq, sy=sq)
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_gum(w, t, 810, 2500, s, mood, hop=40 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.92)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not confetti:
        img = desat(img, 0.3)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if confetti else {})


def kcard(t, bg='snow'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_kai(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False, hop=bnc(t, t0, 120, 0.5))
    draw_gum(w, t, 470, 2700, 0.95, 'cheer', hop=bnc(t, t0 - 0.2, 200, 0.4), shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 50, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
