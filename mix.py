import sys
import os
"""Mix voice + music (with dropouts and ducking) + sound effects on action words -> mix.wav"""
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
import importlib.util
from engine import wt, ls, le, BOUNDS, TOTAL, N
import sfx

SR = sfx.SR


def main():
    n = int(TOTAL * SR) + SR
    sr, v = wavfile.read('voice.wav')
    v = v.astype(np.float32) / 32768
    voice = np.zeros(n, np.float32)
    voice[:len(v)] = v[:n]
    spec = importlib.util.spec_from_file_location('scenes', sys.argv[1]); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    EV, mutes = mod.events()
    mus = sfx.music(n / SR, bpm=96, mutes=mutes).astype(np.float32)
    # ducking under the voice
    envv = uniform_filter1d(np.abs(voice), int(0.25 * SR))
    duck = np.clip(envv / 0.05, 0, 1)
    duck = uniform_filter1d(duck, int(0.15 * SR))
    mg = 0.24 - 0.13 * duck
    fx = np.zeros(n, np.float32)
    cache = {}
    for t, name, g in EV:
        if name not in cache:
            cache[name] = sfx.make(name).astype(np.float32)
        s = cache[name]
        i = int(max(0, t) * SR)
        e = min(n, i + len(s))
        fx[i:e] += s[:e - i] * g * 0.55
    mix = voice * 1.0 + (mus * mg if os.environ.get("MUSIC") == "1" else 0) + fx
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.93
    mix = mix[:int(TOTAL * SR)]
    wavfile.write('mix.wav', SR, (mix * 32767).astype(np.int16))
    print('mix', len(mix) / SR)


if __name__ == '__main__':
    main()
