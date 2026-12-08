"""Procedural sound effects and an upbeat music bed (numpy only)."""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=0.1, total=None):
    e = np.ones(n)
    na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def bp(x, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype='band', fs=SR, output='sos')
    return sosfilt(sos, x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype='low', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, btype='high', fs=SR, output='sos'), x)


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def noise(d):
    return rng.standard_normal(int(d * SR))


# ---------------- effects ----------------
def sneeze(big=False):
    d1 = 0.35 if not big else 0.6
    # "ahh" inhale: breathy formant noise rising
    n = noise(d1)
    a = bp(n, 700, 1500) * np.linspace(0.1, 1, len(n)) ** 2 * 0.5
    # "CHOO": sharp burst
    d2 = 0.32 if not big else 0.6
    b = noise(d2)
    b = hp(b, 1500) * 0.9 + bp(b, 300, 900) * 0.5
    e = np.exp(-t_(d2) * (9 if not big else 5))
    e[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    b *= e
    out = np.concatenate([a, b])
    if big:
        boom = np.sin(2 * np.pi * (60 + 80 * np.exp(-t_(d2) * 8)) * t_(d2)) * np.exp(-t_(d2) * 4)
        out[len(a):] += boom * 0.8
    return norm(out, 0.85)


def poof_boing():
    d = 0.55
    t = t_(d)
    # poof
    p = lp(noise(0.25), 1800) * np.exp(-t_(0.25) * 14)
    # boing: pitch wobble
    f = 220 + 260 * np.exp(-t * 6) * (1 + 0.35 * np.sin(2 * np.pi * 14 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    b = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-t * 5)
    out = b * 0.7
    out[:len(p)] += p * 0.6
    return norm(out, 0.8)


def pop():
    d = 0.18
    t = t_(d)
    f = 900 * np.exp(-t * 20) + 300
    ph = 2 * np.pi * np.cumsum(f) / SR
    return norm(np.sin(ph) * np.exp(-t * 22), 0.6)


def whoosh(d=0.6, up=True):
    n = noise(d)
    t = t_(d)
    out = np.zeros_like(n)
    seg = 512
    for i in range(0, len(n), seg):
        x = i / len(n)
        fc = 300 + (2500 if up else 2500 * (1 - x)) * (x if up else 1)
        out[i:i + seg] = bp(n[max(0, i - 2048):i + seg], max(80, fc * 0.6), fc * 1.6)[-len(n[i:i + seg]):]
    out *= np.sin(np.pi * t / d) ** 1.5
    return norm(out, 0.55)


def boom():
    d = 1.4
    t = t_(d)
    f = 45 + 70 * np.exp(-t * 5)
    ph = 2 * np.pi * np.cumsum(f) / SR
    b = np.sin(ph) * np.exp(-t * 2.6)
    n = lp(noise(d), 900) * np.exp(-t * 4)
    return norm(b + n * 0.6, 0.95)


def rumble(d=2.2):
    t = t_(d)
    n = lp(noise(d), 160, 4) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * t)) * np.sin(np.pi * t / d)
    return norm(n, 0.7)


def flash():
    d = 0.6
    t = t_(d)
    click = hp(noise(0.03), 2000) * np.exp(-t_(0.03) * 120)
    whine = np.sin(2 * np.pi * (2000 + 3000 * t / d) * t) * np.exp(-t * 4) * 0.25
    whine[:len(click)] += click
    return norm(whine, 0.6)


def chime_sparkle(d=1.0):
    t = t_(d)
    out = np.zeros_like(t)
    for i, f in enumerate([1568, 2093, 2637, 3136, 2637, 3520]):
        s = int(i * 0.07 * SR)
        tt = t[:len(t) - s]
        out[s:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6) * 0.5
    return norm(out, 0.45)


def munch(n=6):
    out = []
    for i in range(n):
        c = bp(noise(0.12), 300, 2500) * np.exp(-t_(0.12) * 30)
        out.append(c)
        out.append(np.zeros(int(0.08 * SR)))
    return norm(np.concatenate(out), 0.7)


def tick():
    d = 0.08
    t = t_(d)
    return norm(np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 80) + hp(noise(d), 3000) * np.exp(-t * 120) * 0.4, 0.5)


def cheer(d=2.2):
    t = t_(d)
    out = np.zeros_like(t)
    # crowd: many detuned "yay" formant voices
    for k in range(14):
        f0 = rng.uniform(180, 420)
        vib = 1 + 0.03 * np.sin(2 * np.pi * rng.uniform(4, 7) * t)
        ph = 2 * np.pi * np.cumsum(f0 * vib * (1 + 0.15 * np.clip(t / 0.4, 0, 1))) / SR
        v = np.sign(np.sin(ph)) * 0.3 + np.sin(ph)
        v = bp(v, 500, 2400)
        st = rng.uniform(0, 0.25)
        e = np.clip((t - st) / 0.15, 0, 1) * np.clip((d - t) / 0.8, 0, 1)
        out += v * e * rng.uniform(0.5, 1)
    clap = np.zeros_like(t)
    for _ in range(120):
        p = int(rng.uniform(0, d - 0.05) * SR)
        c = hp(noise(0.03), 1200) * np.exp(-t_(0.03) * 150)
        clap[p:p + len(c)] += c * rng.uniform(0.3, 1)
    return norm(out * 0.6 + clap * 0.5, 0.7)


def sad_trombone():
    notes = [(392, 0.35), (370, 0.35), (349, 0.35), (330, 1.0)]
    out = []
    for f, d in notes:
        t = t_(d)
        ff = f * (1 + 0.02 * np.sin(2 * np.pi * 5.5 * t * (t > 0.3)))
        ph = 2 * np.pi * np.cumsum(ff) / SR
        saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
        v = lp(saw, 1400) * env(len(t), 0.02, 0.08)
        out.append(v)
    return norm(np.concatenate(out), 0.6)


def wind(d=2.5):
    t = t_(d)
    n = noise(d)
    w = bp(n, 300, 1200) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t)) * np.sin(np.pi * t / d)
    return norm(w, 0.4)


def tickle():
    d = 0.9
    t = t_(d)
    f = 1800 + 400 * np.sin(2 * np.pi * 9 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return norm(np.sin(ph) * np.sin(np.pi * t / d) * 0.5, 0.35)


def stinger():
    d = 1.6
    t = t_(d)
    out = np.zeros_like(t)
    for f in (110, 130.8, 155.6):
        out += (np.sign(np.sin(2 * np.pi * f * t)) * 0.3 + np.sin(2 * np.pi * f * t)) * np.exp(-t * 1.8)
    return norm(lp(out, 2000), 0.7)


def rolling(d=2.0):
    t = t_(d)
    r = lp(noise(d), 300) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t) ** 2) * np.clip(t / 0.3, 0, 1)
    creak = np.sin(2 * np.pi * 90 * t + 3 * np.sin(2 * np.pi * 3 * t)) * 0.3
    return norm(r + creak * np.clip(t / 0.3, 0, 1), 0.6)


SFX = {k: v for k, v in dict(sneeze=sneeze, poof=poof_boing, pop=pop, whoosh=whoosh, boom=boom, rumble=rumble,
                             flash=flash, sparkle=chime_sparkle, munch=munch, tick=tick, cheer=cheer,
                             trombone=sad_trombone, wind=wind, tickle=tickle, stinger=stinger, rolling=rolling).items()}


def make(name):
    if name == 'bigsneeze':
        return sneeze(big=True)
    return SFX[name]()


# ---------------- music ----------------
def music(duration, bpm=118, mutes=()):
    """Bouncy toy-pop loop. mutes: list of (start, end) seconds where music drops out."""
    beat = 60 / bpm
    n = int(duration * SR)
    out = np.zeros(n)
    prog = [(60, [60, 64, 67]), (67, [59, 62, 67]), (69, [60, 64, 69]), (65, [60, 65, 69])]  # C G Am F
    mel_pat = [0, 4, 7, 9, 7, 4, 2, 4, 0, 2, 4, 7, 9, 12, 9, 7]

    def mtof(m):
        return 440 * 2 ** ((m - 69) / 12)

    def add(sig, start):
        s = int(start * SR)
        if s >= n:
            return
        e = min(n, s + len(sig))
        out[s:e] += sig[:e - s]

    def pluck(f, d, kind='marimba', vol=0.3):
        t = t_(d)
        if kind == 'marimba':
            s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)
            return s * np.exp(-t * 9) * vol
        if kind == 'bass':
            s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t)
            return s * np.exp(-t * 4) * env(len(t), 0.005, 0.05) * vol
        if kind == 'chord':
            s = np.sign(np.sin(2 * np.pi * f * t)) * 0.4 + np.sin(2 * np.pi * f * t)
            return lp(s, 1800) * np.exp(-t * 5) * env(len(t), 0.01, 0.05) * vol

    bars = int(duration / (4 * beat)) + 1
    for b in range(bars):
        root, chord = prog[b % 4]
        t0 = b * 4 * beat
        for i in range(4):
            tb = t0 + i * beat
            # kick
            k = t_(0.25); kick = np.sin(2 * np.pi * (50 + 120 * np.exp(-k * 30)) * k) * np.exp(-k * 12) * 0.55
            add(kick, tb)
            if i % 2 == 1:
                sn = bp(noise(0.18), 900, 6000) * np.exp(-t_(0.18) * 20) * 0.25
                add(sn, tb)
            for h in (0, 0.5):
                hh = hp(noise(0.05), 7000) * np.exp(-t_(0.05) * 60) * 0.12
                add(hh, tb + h * beat)
            add(pluck(mtof(root - 24), beat * 0.9, 'bass', 0.38), tb)
            add(pluck(mtof(root - 12 + (7 if i == 2 else 0)), beat * 0.45, 'bass', 0.18), tb + beat * 0.5)
            for m in chord:
                add(pluck(mtof(m), beat * 0.4, 'chord', 0.06), tb + beat * 0.5)
        for j in range(8):
            mi = mel_pat[(b * 8 + j) % 16]
            if (b * 8 + j) % 7 == 6:
                continue
            add(pluck(mtof(72 + mi + (root - 60 if root < 67 else root - 72)), beat * 0.5, 'marimba', 0.16), t0 + j * beat * 0.5)
    # dropouts with short fades
    g = np.ones(n)
    for s, e in mutes:
        si, ei = int(s * SR), int(e * SR)
        f = int(0.08 * SR)
        g[max(0, si - f):si] = np.minimum(g[max(0, si - f):si], np.linspace(1, 0, len(g[max(0, si - f):si])))
        g[si:ei] = 0
        g[ei:ei + f] = np.minimum(g[ei:ei + f], np.linspace(0, 1, len(g[ei:ei + f])))
    out *= g
    out = np.tanh(out * 1.2) / 1.2
    return norm(out, 0.8)
