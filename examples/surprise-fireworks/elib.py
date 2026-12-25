"""Helpers for the surprise-fireworks story."""
from ecast import *

GY = 2790
FACES = []
_cam0 = cam


def cam(world, cx, cy, z, shake=0.0, t=0.0, lift=0.0):
    """Camera that keeps every visible face above the caption line (caption at y=1240..1290 of 1920)."""
    ch = H / z
    k = OH / H * z
    need = cy
    for (fx, fy) in FACES:
        if abs(fx - cx) > W / z / 2:
            continue
        cyc = min(max(cy, ch / 2), H - ch / 2 + 0.32 * ch)
        sy = OH / 2 + (fy - cyc) * k
        if 1080 < sy < 1450:
            push = (sy - 1080) * clamp01((sy - 1080) / 80)
        elif 1450 <= sy < 1600:
            push = 370 * (1 - (sy - 1450) / 150)
        else:
            push = 0
        need = max(need, cyc + push / k)
    FACES.clear()
    return _cam0(world, cx, need, z, shake=shake, t=t, lift=lift)



def top_of(spr):
    return spr.size[1] - spr.getbbox()[1]


def fw_at(w, t, x, y, t0, size=1.0, per=1.1, cycles=1, n=3, spread=260, seed=0):
    """Fireworks from (x, y) starting at t0, repeating `cycles` times."""
    if t < t0:
        return
    k = int((t - t0) / per)
    if k >= cycles:
        if k == cycles and (t - t0) - k * per < 0.3 * per:
            pass
        else:
            return
    p = ((t - t0) - min(k, cycles - 1) * per) / per if k < cycles else ((t - t0) - (cycles - 1) * per) / per
    fireworks(w, x, y, p, seed=seed + 7 * min(k, cycles - 1), size=size, n=n, spread=spread)


def draw_ella(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0):
    if shadow:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = ella(face, qa(arms), int(tilt))
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    FACES.append((x, yb - hop - ELLA_FACE * s))
    return x, yb - hop - ELLA_TOP * s


def ella_face_xy(x, yb, s):
    return x, yb - ELLA_FACE * s


def draw_rib(w, t, x, yb, s, mood='happy', lid=0, arms=0, hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 600:
        ground_shadow(w, x, yb, 360 * s, 44 * s)
    if mood == 'cheer' and arms == 0:
        arms = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = ribbon(mood, int(lid) // 10 * 10, arms)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    FACES.append((x, yb - hop - 230 * s))


def draw_peek(w, t, x, yb, s, face='frown', arms=(12, 12), bino='chest', point=False, red=0.0, shadow=True, flip=False, hop=0.0):
    if shadow:
        ground_shadow(w, x, yb, 620 * s, 70 * s)
    spr = peek(face, qa(arms), bino, point)
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    FACES.append((x, yb - hop - (PK_HEAD - 20) * s))
    return x, yb - hop - top_of(spr) * s


def peek_head(x, yb, s):
    return x, yb - PK_HEAD * s


@lru_cache(maxsize=4)
def grandpa_bare(face='happy'):
    c = adult('mayorb', False, face).copy()
    cx = 350
    paste(c, rrect(384, 530, 110, (90, 130, 200), bevel=60, spec=0.4), cx, 900)
    paste(c, poly([(0, 0), (74, 0), (54, 170), (37, 200), (20, 170)], (220, 60, 70), bevel=12)[0], cx, 800)
    return c


def folk_spr(kind, face='happy'):
    if kind == 'dog':
        return dog()
    if isinstance(kind, int):
        return skid(kind, sad=(face == 'sad'))
    if kind == 'grandpa':
        return grandpa_bare(face if face in ('happy', 'sad', 'shock') else 'happy')
    if kind == 'baby':
        return baby('happy')
    return adult(kind, False, face)


def folk_f(w, t, x, yb, s, kind, face='happy', fw=None, seed=0, fsize=None, flip=False, hop=0.0, cycles=1):
    spr = folk_spr(kind, face)
    if flip:
        spr = flipx(spr)
    ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    hy = yb - hop - top_of(spr) * s
    FACES.append((x, hy + 0.2 * top_of(spr) * s))
    if fw is not None:
        fw_at(w, t, x, hy + 20 * s, fw, size=fsize or s * 1.3, cycles=cycles, seed=seed)
    return x, hy


def mirror_spr():
    c = Image.new('RGBA', (560, 1000), (0, 0, 0, 0))
    paste(c, rrect(540, 980, 260, (200, 150, 80), bevel=40, spec=0.8), 280, 500)
    paste(c, rrect(460, 900, 220, (190, 225, 245), bevel=20, spec=0.9), 280, 500)
    return c


def rside(t, t0, mood='cheer', bg='snow', pop=True, gray=False, dark=0.0):
    """Ribbon fills the frame on the catchphrase; the lid pops up with fireworks."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.9 * (0.72 + 0.28 * qq)
    if gray:
        put(w, gray_box(True, 560), 810, 2550, s=2.0 + 0.04 * math.sin(t * 30) * p_(t, t0, 0.2), ang=2 * math.sin(t * 25), shadow=False)
    elif pop:
        lid = 160 * math.sin(min(1, p_(t, t0, 0.25)) * math.pi / 2) * (1 - 0.6 * p_(t, t0 + 0.6, 0.4))
        draw_rib(w, t, 810, 2550, s, mood, lid=lid, hop=60 * boing(t, t0), shadow=False)
        fw_at(w, t, 810 + 60 * s, 2550 - 540 * s - lid * s, t0 + 0.05, size=1.4, cycles=1, n=4, seed=int(t0 * 10))
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_rib(w, t, 810, 2550, s, mood, hop=30 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.94)
    img = cam(w, 810, 1800, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop or gray:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop and not gray else {})


def ecard(t, bg='snow'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    hx, hy = draw_ella(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_rib(w, t, 470, 2700, 0.85, 'cheer', lid=80 * abs(math.sin((t - t0) * 4)), shadow=False)
    fw_at(w, t, hx, hy + 30, t0 + 0.1, size=1.0, cycles=3, per=0.9, seed=5)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
