"""Helpers for the puff story."""
from glib import *
from pcast import *
from engine import bg_class


def lvl_of(p):
    return 0 if p < 0.12 else max(1, min(4, int(round(p * 4))))


def draw_june(w, t, x, yb, s, face='happy', arms=(8, 8), puff=0.0, shoes=True, ang=0.0, dy=0.0, shadow=True, flip=False):
    lv = lvl_of(puff)
    if shadow:
        ground_shadow(w, x, yb, (420 + 500 * lv / 4) * s, 60 * s)
    if lv == 0:
        spr = june(face, arms, shoes=shoes)
    else:
        spr = june_puffed(face, lv, shoes)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012) if lv == 0 else (1 + 0.02 * math.sin(t * 9), 1 - 0.02 * math.sin(t * 9))
    put(w, spr, x, yb - dy, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def draw_hop(w, t, x, yb, s, mood='happy', puff=0.0, hop=0.0, ang=0.0, shadow=True, flip=False):
    lv = lvl_of(puff)
    if shadow and hop < 400:
        ground_shadow(w, x, yb, (300 + 520 * lv / 4) * s, 40 * s)
    spr = hop_spr = hop_frog(mood, lv, int(t * 0.7 + x) % 7 == 0 and (t * 10) % 7 < 0.6)
    if flip:
        spr = flipx(spr)
    put(w, spr, x, yb - hop, s=s, ang=ang, shadow=False)


hop_frog = hop


def draw_gotcha(w, t, x, yb, s, face='grin', arms=(30, 30), ext=1.0, puffed=False, open_=True, sway=True, shadow=True, box=True):
    """Box sits with bottom centre at (x, yb). ext 0..1 = spring length."""
    if shadow:
        ground_shadow(w, x, yb, 820 * s, 80 * s)
    top = yb - 790 * s
    L = 650 * s * max(0.0, ext)
    sw = (5 * math.sin(t * 3.1) if sway else 0) * min(1, ext)
    if ext > 0.02:
        sp = spring_spr(8, int(max(40, 650 * max(0.05, ext))))
        put(w, sp, x, top + 40 * s, s=s, ang=sw * 0.5, shadow=False)
        gx = x - math.sin(math.radians(sw)) * L
        put(w, gotcha(face, tuple(int(a) for a in arms), puffed), gx, top - L + 60 * s, s=s, ang=sw, shadow=False)
    if box:
        put(w, box_spr(open_), x + 100 * s, yb, s=s, shadow=False)


def got_head(x, yb, s, ext=1.0):
    """World position of Gotcha's face."""
    return x, yb - 790 * s - 650 * s * ext + 60 * s - (GH - GOT_HEAD) * s


def pfolk(w, t, x, yb, s, kind='mom', face='happy', puff=0.0, hop=0.0, ang=0.0, shadow=True):
    """Townsfolk who puff up wide like a balloon."""
    if kind == 'dog':
        spr = dog()
    elif isinstance(kind, int):
        spr = skid(kind, sad=(face == 'sad'))
    else:
        spr = adult(kind, False, face)
    pq = ease_out(min(1, puff))
    sx = 1 + 0.95 * pq + 0.03 * pq * math.sin(t * 10)
    sy = 1 - 0.12 * pq
    if shadow:
        ground_shadow(w, x, yb, spr.size[0] * 0.6 * s * sx, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * sx, sy=b[1] * sy, ang=ang, shadow=False)
    if pq > 0.05 and kind != 'dog':
        col = _shirt(kind)
        ty = ((spr.size[1] - 880) if not isinstance(kind, int) else spr.size[1] * 0.4) * s * sy
        cxo = math.sin(math.radians(ang)) * ty
        cyo = math.cos(math.radians(ang)) * ty
        put(w, belly_spr(col), x - cxo, yb - hop - cyo, s=s * (0.4 + 0.75 * pq), sx=1.15, shadow=False, anchor='c')


SHIRTS = {'teacher': (200, 90, 120), 'cook': (250, 250, 250), 'mayor': (60, 70, 150), 'mayorb': (60, 70, 150), 'baker': (255, 200, 120),
          'mom': (120, 200, 160), 'dad': (90, 150, 220), 'grandma': (190, 120, 200), 'driver': (52, 76, 132), 'librarian': (90, 160, 200)}
KSHIRTS = [(255, 110, 120), (255, 190, 60), (150, 110, 255), (90, 200, 120)]


def _shirt(kind):
    return KSHIRTS[kind % 4] if isinstance(kind, int) else SHIRTS[kind]


@lru_cache(maxsize=32)
def belly_spr(col):
    c = Image.new('RGBA', (700, 700), (0, 0, 0, 0))
    paste(c, ellipse(640, 640, col, bevel=110, spec=0.8), 350, 350)
    paste(c, ellipse(130, 80, (255, 255, 255), bevel=20, spec=1.0), 220, 190)
    return c


def zoom_path(t, t0, x0, y0, d=1.6, r=420, loops=1.5, land=None):
    """A deflating balloon zooms around in loops, then lands at `land` (x, y). Returns x, y, ang, done."""
    q = p_(t, t0, d)
    if q <= 0:
        return x0, y0, 0.0, False
    lx, ly = land if land else (x0, y0)
    a = q * loops * 2 * math.pi
    rr = r * math.sin(q * math.pi)
    cx = lerp(x0, lx, ease_io(q)); cy = lerp(y0, ly, ease_io(q)) - 500 * math.sin(q * math.pi)
    x = cx + math.sin(a) * rr
    y = cy - (1 - math.cos(a)) * rr * 0.6
    return x, y, (math.degrees(a) % 360) * (1 - ease_out(p_(q, 0.8, 0.2))), q >= 1


def air_puffs(w, t, t0, x, y, d=1.4, n=6, seed=0):
    for k in range(n):
        q = p_(t, t0 + k * d / n, 0.6)
        if 0 < q < 1:
            poof(w, x + 40 * math.sin(k * 2.3 + seed), y + 30 * math.cos(k * 1.7), q, size=0.35, seed=k + seed)


def hug_fx(w, t, t0, x, y, size=1.0):
    q = p_(t, t0, 1.0)
    if 0 < q < 1:
        hearts(w, x, y, q, n=4, seed=int(t0 * 10) % 7, size=size)


def gasp(w, t, t0, x, y, text='EEK!', size=140, col=(255, 230, 90), rot=-6):
    big_word(w, text, x, y, p_(t, t0, 0.75), size=size, col=col, rot=rot)


def hside(t, t0, mood='cheer', bg='day', confetti=True, puff=0.0):
    """Hop fills the frame and jumps on the catchphrase."""
    w = blur_of(bg).copy()
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hp = 260 * math.sin(lp * math.pi) if confetti else 0
    s = (3.0 if puff < 0.1 else 1.5) * (0.72 + 0.28 * q)
    put(w, hop_frog(mood, lvl_of(puff)), 810, 2500 - hp, s=s, ang=4 * math.sin(t * 4) + (-12 * math.sin(lp * math.pi * 2) if confetti else 0), shadow=False)
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1900, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    return img, ({'confetti': t0} if confetti else {})


def pcard(t, bg='day'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_june(w, t, 1010, 2760, 0.98, 'happy', (150, 12), shadow=False)
    draw_hop(w, t, 480, 2720, 1.3, 'cheer', hop=60 * abs(math.sin(t * 5)), shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 30, 70, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


def scare_ext(t, tt, d=0.5):
    """Spring lunges out at tt and comes back."""
    q = p_(t, tt - 0.25, d)
    return 0.55 + 0.45 * math.sin(min(1, q) * math.pi)


def run_main():
    exec(open(os.path.join(os.environ.get('ENGINE_DIR', '/home/claude/shorts-engine'), 'engine.py')).read().split("if __name__ == '__main__':")[1].replace('\n    ', '\n'), E.__dict__)
