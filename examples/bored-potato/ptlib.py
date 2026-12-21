"""Helpers for the potato story."""
from slib import *
from ptcast import *
from base_cast import baby
from ys_cast import bed


GY = 2790


def qz(q):
    return round(clamp01(q) * 4) / 4


def ease_in(x):
    x = clamp01(x)
    return x * x


def draw_finn(w, t, x, yb, s, face='happy', arms=(8, 8), q=0.0, tilt=0.0, hop=0.0, ang=0.0, shadow=True, flip=False, hat=True, pants=True):
    if shadow:
        ground_shadow(w, x, yb, 440 * s, 60 * s)
    spr = finn(face, tuple(int(round(a / 2) * 2) for a in arms), int(tilt), qz(q), hat, pants)
    if flip:
        spr = flipx(spr)
    b = bob(t + x * 0.01, 1.6, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


def draw_twirl(w, t, x, yb, s, mood='happy', spin=1.0, carrot=False, hop=0.0, ang=0.0, shadow=True):
    """Tip at (x, yb). spin 0 = standing still."""
    if shadow and hop < 400:
        ground_shadow(w, x, yb, 200 * s, 34 * s)
    ph = int(t * 16) % 8 if spin > 0.05 else 0
    sw = spin * 7 * math.sin(t * 6.3)
    if spin > 0.6:   # speed swooshes
        d = ImageDraw.Draw(w)
        for k in range(3):
            r = (330 + 26 * k) * s
            a0 = (t * 900 + k * 120) % 360
            cy = yb - hop - 440 * s
            d.arc([x - r, cy - r * 0.42, x + r, cy + r * 0.42], a0, a0 + 70, fill=(255, 255, 255, 230), width=max(3, int(13 * s)))
    put(w, twirl(mood, ph, carrot), x, yb - hop, s=s, sx=1 + 0.02 * spin * math.sin(t * 20), ang=ang + sw, shadow=False)


def draw_pot(w, t, x, yb, s, kind='plain', mood='bored', hop=0.0, ang=0.0, shadow=True, sq=0.0, seed=0.0, still=False):
    if shadow and hop < 500:
        ground_shadow(w, x, yb, 480 * s, 50 * s)
    j = 0.0
    if mood in ('laugh', 'cheer') and not still:
        j = 0.05 * math.sin(t * 22 + seed); ang += 5 * math.sin(t * 15 + seed)
    put(w, potato(kind, mood), x, yb - hop, s=s, sx=1 + j + 0.3 * sq, sy=1 - j - 0.3 * sq, ang=ang, shadow=False)


def boing(t, t0):
    """Landing squash after t0."""
    u = t - t0
    return 0.9 * math.exp(-5 * u) * math.cos(u * 20) if u > 0 else 0.0


def plop(w, t, t0, x, yb, s, person, kind, ps=1.0, mood='bored', word=True, seed=0, wx=None, wsize=120):
    """person(squash) draws the human until t0, then a potato drops into place."""
    if t < t0:
        person(ease_in(p_(t, t0 - 0.16, 0.16)))
    else:
        u = t - t0
        hop = 190 * s * max(0, 1 - (u / 0.16)) if u < 0.16 else 0
        draw_pot(w, t, x, yb, s * ps, kind, mood if u > 0.35 else 'shock', hop=hop, sq=boing(t, t0 + 0.14))
        poof(w, x, yb - 260 * s, p_(t, t0, 0.55), size=0.7 * s, col=(236, 214, 178), seed=seed)
        if word:
            big_word(w, 'PLOP!', wx or x, yb - 860 * s, p_(t, t0, 0.9), size=wsize, col=(255, 214, 90), rot=-6)


def unplop(w, t, t0, x, yb, s, person, kind, ps=1.0, word=True, seed=0, laugh0=-9, wsize=140, mood='bored'):
    if t < t0:
        m = 'laugh' if t > laugh0 else mood
        q = p_(t, t0 - 0.25, 0.25)
        draw_pot(w, t, x, yb, s * ps * (1 + 0.15 * q), kind, m, seed=seed)
    else:
        u = t - t0
        person(200 * s * math.sin(clamp01(u / 0.5) * math.pi))
        poof(w, x, yb - 400 * s, p_(t, t0, 0.5), size=0.9 * s, seed=seed)
        sparkles(w, x, yb - 600 * s, p_(t, t0, 1.0), spread=360 * s, seed=seed + 3)
        if word:
            big_word(w, 'POP!', x, yb - 1640 * s, p_(t, t0, 0.8), size=wsize, col=(120, 230, 255), rot=6)


def folk_sq(w, t, x, yb, s, kind, face='happy', sq=0.0, hop=0.0):
    """Townsperson; sq squashes them just before the plop."""
    spr = dog() if kind == 'dog' else skid(kind, sad=(face == 'sad')) if isinstance(kind, int) else grandpa(face) if kind == 'grandpa' else adult(kind, False, face)
    ground_shadow(w, x, yb, spr.size[0] * 0.6 * s, 60 * s)
    b = bob(t + x * 0.01, 1.5, 0.012)
    put(w, spr, x, yb - hop, s=s, sx=b[0] * (1 + 0.5 * sq), sy=b[1] * (1 - 0.55 * sq), shadow=False)


def draw_beige(w, t, x, yb, s, face='smug', arms=(12, 12), hold=False, color=0, hop=0.0, ang=0.0, shadow=True, book=None, flip=False):
    """book: 'open' in both hands, 'closed' hugged in front."""
    if shadow:
        ground_shadow(w, x, yb, 640 * s, 70 * s)
    c = _beige_book(face, tuple(int(a) for a in arms), hold or bool(book), color, book)
    b = bob(t + 0.3, 1.2, 0.008)
    put(w, c, x, yb - hop, s=s, sx=b[0], sy=b[1], ang=ang, shadow=False)


@lru_cache(maxsize=32)
def _beige_book(face, arms, hold, color, book):
    c = beige(face, arms, hold, color)
    if book:
        c = c.copy()
        spr = book_open() if book == 'open' else book_closed()
        k = 0.8 if book == 'open' else 0.62
        spr = spr.resize((int(spr.size[0] * k), int(spr.size[1] * k)), Image.LANCZOS)
        by = c.size[1]
        cy = by - 940 if book == 'open' else by - 880
        paste(c, spr, c.size[0] // 2, cy)
        for sd in (-1, 1):
            paste(c, ellipse(96, 104, B_SKIN, bevel=26), c.size[0] // 2 + sd * (spr.size[0] / 2 - 10), cy + 40)
    return c


def beige_xy(x, yb, s):
    return x, yb - 1370 * s


@lru_cache(maxsize=16)
def word_spr(txt, size=90, col=(150, 122, 90)):
    f = ImageFont.truetype(FONT, size)
    bb = f.getbbox(txt)
    m = Image.new('L', (bb[2] + 40, bb[3] + 40), 0)
    ImageDraw.Draw(m).text((20, 10), txt, font=f, fill=255)
    return shade(m, col, bevel=size // 10, spec=0.4)


BLAH = ('blah', 'carpet', 'blah', 'beige', 'fluff', 'blah')


def blah(w, t, x, y, dirx=1, size=1.0, n=5, reach=900, words=BLAH):
    for k in range(n):
        q = (t * 0.42 + k / n) % 1
        put(w, word_spr(words[k % len(words)]), x + dirx * reach * q, y - 90 * size * math.sin(q * 5 + k) - 150 * q * size + (k % 3 - 1) * 60 * size, s=size * (0.5 + 0.6 * q),
            ang=8 * math.sin(t * 3 + k), alpha=math.sin(q * math.pi) ** 0.6, shadow=False, anchor='c')


def snowfall(w, t, n=46, seed=4):
    rnd = random.Random(seed)
    d = ImageDraw.Draw(w)
    for _ in range(n):
        x0, y0, sp, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(130, 300), rnd.uniform(6, 14)
        y = (y0 + t * sp) % (H - 60)
        x = x0 + 40 * math.sin(t * 1.3 + x0)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 235))
    return w


def snowy(t=None, houses=True, mood='day'):
    w = bg_snow(houses, mood).copy()
    if t is not None:
        snowfall(w, t)
    return w


@lru_cache(maxsize=1)
def bg_comma():
    img = bg_class().copy()
    paste(img, rrect(900, 560, 26, (40, 95, 70), bevel=20, spec=0.15, amb=0.7), 1050, 920)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 110)
    d.text((1050 - f.getlength('COMMAS') / 2, 690), 'COMMAS', font=f, fill=(238, 244, 238, 255))
    f = ImageFont.truetype(FONT, 230)
    for k in range(5):
        d.text((680 + k * 155, 800), ',', font=f, fill=(238, 244, 238, 255))
    return img


def tside(t, t0, mood='cheer', bg='snow', confetti=True, carrot=False, pot=False):
    """Twirl fills the frame and spins on the catchphrase."""
    w = blur_of(bg).copy()
    q = ease_out_back(p_(t, t0 - 0.14, 0.3))
    lp = p_(t, t0 + 0.1, 0.6)
    hp = 230 * math.sin(lp * math.pi) if confetti else 0
    s = 1.75 * (0.72 + 0.28 * q)
    if pot:
        draw_pot(w, t, 810, 2150, 2.0 * (0.72 + 0.28 * q), 'twirl', mood, ang=4 * math.sin(t * 2.5), shadow=False)
    else:
        draw_twirl(w, t, 810, 2420, s, mood, spin=1.0 if confetti else 0.25, hop=hp, carrot=carrot, shadow=False)
    if confetti:
        sparkles(w, 810, 1500, p_(t, t0, 0.9), spread=620, seed=int(t0), n=8, size=1.3)
    img = cam(w, 810, 1850, 1.1 + 0.1 * ease_out(p_(t, t0, 0.25)), lift=0.0)
    if not confetti:
        img = desat(img, 0.4)
    return img, ({'confetti': t0} if confetti else {})


def tcard(t, bg='snow'):
    w = blur_of(bg).copy()
    t0 = BOUNDS[N]
    draw_finn(w, t, 1030, 2760, 0.98, 'happy', (150, 12), shadow=False)
    draw_twirl(w, t, 440, 2560, 0.85, 'cheer', hop=60 * abs(math.sin(t * 5)), shadow=False)
    draw_pot(w, t, 560, 2820, 0.62, 'mayor', 'laugh', shadow=False)
    img = cam(w, 780, 1580, 1.12, lift=0.0)
    img = Image.blend(img, Image.new('RGBA', img.size, (30, 50, 90, 255)), 0.25)
    q1, q2 = p_(t, t0 + 0.15, 0.35), p_(t, t0 + 0.4, 0.4)
    if q1 > 0:
        paste_caption(img, 'Follow for', 120, (255, 255, 255), 330, ease_out_back(q1))
    if q2 > 0:
        paste_caption(img, NEXT_EP, 190, (255, 214, 0), 500, ease_out_back(q2), rot=-3 + 2 * math.sin(t * 3))
    sparkles(img, OW / 2, 450, p_(t, t0 + 0.4, 1.6), spread=420, seed=31, n=8, size=0.9)
    return img, {}


@lru_cache(maxsize=1)
def top_hat():
    c = Image.new('RGBA', (400, 330), (0, 0, 0, 0))
    paste(c, rrect(230, 230, 26, (40, 35, 50), bevel=30, spec=0.6), 200, 130)
    paste(c, rrect(230, 40, 10, (230, 60, 60), bevel=8), 200, 220)
    paste(c, rrect(380, 46, 22, (40, 35, 50), bevel=18, spec=0.6), 200, 262)
    return c

HC = HOUSE_COLS


def poof(world, x, y, p, size=1.0, col=(255, 255, 255), seed=0):
    """Engine poof, but no puff touches the bottom edge (the floor extension would smear it)."""
    if p <= 0 or p >= 1:
        return
    rnd = random.Random(seed)
    for k in range(11):
        a = k / 11 * 2 * math.pi + rnd.uniform(-0.3, 0.3)
        r = (60 + 260 * ease_out(p)) * size * rnd.uniform(0.7, 1.1)
        s = (0.5 + 1.2 * ease_out(p)) * size * rnd.uniform(0.7, 1.2)
        yy = min(y + math.sin(a) * r * 0.8, 2866 - 92 * s)
        put(world, puff_spr(col), x + math.cos(a) * r, yy, s=s, alpha=1 - clamp01((p - 0.45) / 0.55), shadow=False, anchor='c')
    s = (1.2 + 1.4 * ease_out(p)) * size
    put(world, puff_spr(col), x, min(y, 2866 - 92 * s), s=s, alpha=1 - clamp01((p - 0.3) / 0.5), shadow=False, anchor='c')
