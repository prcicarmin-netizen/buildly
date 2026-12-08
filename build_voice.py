"""Synthesize an episode line by line with local Kokoro; write voice.wav + timing.json for the engine."""
import json, os, re, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tts import synth, g2p, SR as KSR

SR = 44100
SLOW = ('sad', 'alone', 'stayed', 'hide', 'empty', 'cried', 'whispered', 'mine', 'leave', 'missing', 'quiet')


def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s, e = max(0, idx[0] - int(0.02 * KSR)), min(len(a), idx[-1] + int(0.06 * KSR))
    return a[s:e]


def phrases(text):
    parts = re.findall(r'.+?(?:\.\.\.|[.?!](?=\s|$))|.+$', text)
    return [p.strip() for p in parts if p.strip()]


def pitch_up(a, factor=1.3):
    # play faster (higher) then stretch back roughly by resampling chunks: simple chipmunk-lite
    up = resample_poly(a, 10, int(10 * factor))
    return up


def build(lines, out_prefix, hero_voice='af_heart', side_voice='af_bella'):
    voice = [np.zeros(int(0.45 * SR), np.float32)]
    cur = 0.45
    timing = []
    side_cache = {}
    for sp, text in lines:
        words = []
        if sp == 'side':
            key = text
            if key not in side_cache:
                a, _ = synth(text, side_voice, speed=1.05 if text.endswith('!') else 0.85)
                a = trim(a)
                a = pitch_up(a, 1.28 if text.endswith('!') else 1.18)
                side_cache[key] = a
            a = side_cache[key]
            a44 = resample_poly(a, 147, 80).astype(np.float32) * (1.0 if text.endswith('!') else 0.8)
            voice.append(np.zeros(int(0.1 * SR), np.float32)); cur += 0.1
            timing.append(dict(speaker='pip', start=round(cur, 3), end=round(cur + len(a44) / SR, 3),
                               words=[[text, round(cur, 3), round(cur + len(a44) / SR, 3)]]))
            voice.append(a44); cur += len(a44) / SR
            voice.append(np.zeros(int(0.35 * SR), np.float32)); cur += 0.35
            continue
        slow = any(w in text.lower() for w in SLOW)
        for ph in phrases(text):
            a, _ = synth(ph, hero_voice, speed=0.82 if slow else 0.9)
            a = trim(a)
            a44 = resample_poly(a, 147, 80).astype(np.float32)
            d = len(a44) / SR
            ps, spans = g2p(ph)
            tot = sum(b - s for _, s, b in spans) + 0.5 * len(spans)
            acc = 0
            lead = 0.03
            for (w, s, b) in spans:
                w0 = cur + lead + (d - lead - 0.06) * acc / tot
                acc += (b - s) + 0.5
                w1 = cur + lead + (d - lead - 0.06) * acc / tot
                words.append([w, round(w0, 3), round(w1, 3)])
            voice.append(a44); cur += d
            gap = 0.5 if ph.endswith('...') else 0.32
            if slow:
                gap += 0.12
            voice.append(np.zeros(int(gap * SR), np.float32)); cur += gap
        timing.append(dict(speaker='milo', start=words[0][1], end=words[-1][2], words=words))
        voice.append(np.zeros(int(0.2 * SR), np.float32)); cur += 0.2
    v = np.concatenate(voice)
    v = v / (np.max(np.abs(v)) + 1e-9) * 0.9
    wavfile.write(out_prefix + 'voice.wav', SR, (v * 32767).astype(np.int16))
    json.dump(dict(lines=timing, voice_dur=round(len(v) / SR, 3)), open(out_prefix + 'timing.json', 'w'), indent=1)
    return len(v) / SR


if __name__ == '__main__':
    story_dir = os.path.abspath(sys.argv[1])
    sys.path.insert(0, story_dir)
    from stories import P1, P2
    for name, L in (('p1', P1), ('p2', P2)):
        os.makedirs(f'{story_dir}/{name}', exist_ok=True)
        with open(f'{story_dir}/{name}/script.py', 'w') as f:
            f.write("import sys, os\nsys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n"
                    f"from stories import {name.upper()} as _L\n"
                    "LINES = [('milo' if s == 'hero' else 'pip', t) for s, t in _L]\n"
                    "def clean(w):\n    return w.strip('.,…\\\"?')\n")
        d = build(L, f'{story_dir}/{name}/')
        print(name, round(d, 1), 's')
