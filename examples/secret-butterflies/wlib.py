"""Helpers for the secret-butterfly story."""
from blib import *
from wcast import *
from base_cast import baby


def draw_ava(w, t, x, yb, s, face='happy', arms=(8, 8), hop=0.0, flip=False, tilt=0, shadow=True, ang=0.0, red=0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = ava(face, qa(arms), int(tilt), red)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)
    FACES.append((x, yb - hop - AVA_FACE * s))
    return x, yb - hop - AVA_FACE * s


def draw_nib(w, t, x, yb, s, mood='happy', flap=0, arms=0, hop=0.0, ang=0.0, shadow=True, flip=False, sx=1.0, sy=1.0):
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 380 * s, 40 * s)
    if mood == 'cheer' and arms == 0:
        arms = int(30 + 20 * math.sin(t * 14)) // 10 * 10
    spr = nib(mood, flap, arms)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, sx=sx, sy=sy, ang=ang, shadow=False)
    FACES.append((x, yb - hop - 160 * s))
    return x, yb - hop - 300 * s


def net_at(w, hx, hy, s, ang=0.0, grip=500):
    """Net with its grip at (hx, hy), rotated by ang (degrees, counter-clockwise)."""
    a = math.radians(ang)
    cx, cy = hx - grip * s * math.sin(a), hy - grip * s * math.cos(a)
    put(w, big_net(), cx, cy, s=s, ang=ang, shadow=False, anchor='c')
    # hoop centre (for catching)
    r = (500 + 500) * s
    return hx - r * math.sin(a), hy - r * math.cos(a)


def draw_netty(w, t, x, yb, s, face='frown', arms=(12, 12), net='hold', net_ang=None, point=False, hat=True, red=0.0, shadow=True, flip=False, hop=0.0):
    """net: 'hold' upright, 'swing' raised forward (net_ang overrides the angle), None."""
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 600 * s, 70 * s)
    swing = net == 'swing'
    spr = netty(face, qa(arms), 'swing' if swing else 'hold', point, hat)
    if red > 0:
        spr = redden(spr, round(red * 4) / 4)
    if flip:
        spr = flipx(spr)
    sd = -1 if flip else 1
    b = bob(t + 0.3, 1.2, 0.008)
    hoop = None
    if net == 'hold':
        hoop = net_at(w, x + sd * 215 * s, yb - hop - 1000 * s, s * 0.95, ang=-4 * sd)
    elif net == 'down':
        hoop = net_at(w, x + sd * 215 * s, yb - hop - 1000 * s, s * 0.95, ang=(150 if net_ang is None else net_ang) * sd)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], shadow=False)
    if swing:
        a = (-75 if net_ang is None else net_ang) * sd
        hoop = net_at(w, x + sd * 490 * s, yb - hop - 1170 * s, s * 0.95, ang=a)
    FACES.append((x, yb - hop - NETTY_HEAD * s))
    return x, yb - hop - NETTY_HEAD * s, hoop


def fly_path(t, t0, x0, y0, x1, y1, dur=1.4, arc=200, seed=0):
    u = ease_io(p_(t, t0, dur))
    x = lerp(x0, x1, u) + 60 * math.sin(t * 3 + seed) * (1 - abs(2 * u - 1))
    y = lerp(y0, y1, u) - arc * math.sin(math.pi * u) + 25 * math.sin(t * 5 + seed)
    return x, y


def whisper_lines(w, x, y, p, sd=1):
    if p <= 0 or p >= 1:
        return
    d = ImageDraw.Draw(w)
    al = int(230 * math.sin(math.pi * p))
    for k in range(3):
        r = 40 + k * 35 + 30 * p
        d.arc([x - r, y - r, x + r, y + r], 150 if sd < 0 else -30, 210 if sd < 0 else 30, fill=(255, 255, 255, al), width=8)


def nside(t, t0, mood='cheer', bg='home', pop=True, dark=0.0, netted=False):
    """Nib fills the frame on the catchphrase; butterflies flutter out of his flap."""
    w = blur_of(bg).copy()
    qq = ease_out_back(p_(t, t0 - 0.14, 0.3))
    s = 1.7 * (0.72 + 0.28 * qq)
    if pop:
        draw_nib(w, t, 810, 2380, s, mood, flap=1 if t > t0 + 0.1 else 0, hop=60 * boing(t, t0), shadow=False)
        for k in range(5):
            if t > t0 + 0.1 + k * 0.1:
                x, y = fly_path(t, t0 + 0.1 + k * 0.1, 810, 1900, 810 + (k - 2) * 300, 1200 - 120 * (k % 2), dur=1.0, arc=150, seed=k)
                bfly(w, t, x, y, 0.9, ci=k, seed=k)
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    else:
        draw_nib(w, t, 810, 2380, s, mood, hop=20 * abs(math.sin(t * 3)), shadow=False, ang=3 * math.sin(t * 2.5), sy=0.94)
        if netted:
            net_over(w, 810, 2000, 1.3)
    img = cam(w, 810, 1900, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not pop:
        img = desat(img, 0.35)
    if dark:
        img = night(img, dark)
    return img, ({'confetti': t0} if pop else {})


def net_over(w, x, y, s):
    """Mesh drawn over something caught in the net."""
    d = ImageDraw.Draw(w)
    R = 460 * s
    for k in range(-6, 7):
        d.line([(x + k * 70 * s, y - R), (x + k * 50 * s, y + R)], fill=(235, 245, 255, 190), width=int(8 * s))
    for k in range(-6, 7):
        d.line([(x - R, y + k * 70 * s), (x + R, y + k * 70 * s)], fill=(235, 245, 255, 190), width=int(8 * s))


def wcard(t, bg='home'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_ava(w, t, 1020, 2760, 0.95, 'happy', (150, 12), shadow=False)
    draw_nib(w, t, 470, 2700, 0.75, 'cheer', flap=1, shadow=False)
    for k in range(6):
        if t > t0 + 0.1 + k * 0.2:
            x, y = fly_path(t, t0 + 0.1 + k * 0.2, 470, 2300, 250 + k * 230, 1500 - 150 * (k % 2), dur=1.2, seed=k)
            bfly(w, t, x, y, 0.8, ci=k, seed=k)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 40, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}
