"""Local Kokoro TTS (onnxruntime) with dictionary G2P and per-word timings from the model's durations."""
import json, re, sys
import numpy as np
import onnxruntime as ort

import os
D = os.environ.get('KOKORO_DIR', '/home/claude/kokoro') + '/'
VOCAB = json.load(open(D + 'kokoro-onnx/src/kokoro_onnx/config.json'))['vocab']
GOLD = json.load(open(D + 'misaki/misaki/data/us_gold.json'))
SILVER = json.load(open(D + 'misaki/misaki/data/us_silver.json'))
VOICES = np.load(D + 'voices-v1.0.bin')
_so = ort.SessionOptions(); _so.intra_op_num_threads = 2
SESS = ort.InferenceSession(D + 'kokoro-v1.0.onnx', _so, providers=['CPUExecutionProvider'])
INPUTS = {i.name: i for i in SESS.get_inputs()}
SR = 24000

OVERRIDE = {
    'brring': 'bɹˈɪŋ', 'promised': 'pɹˈɑməst', 'ava': 'ˈAvə', 'netty': 'nˈɛɾi', 'kai': 'kˈI', 'hated': 'hˈAɾᵻd', 'wanted': 'wˈɑntᵻd', 'tiptoed': 'tˈɪptˌOd', 'shouted': 'ʃˈWɾᵻd',
    'a': 'ɐ', 'the': 'ðə', 'opened': 'ˈOpənd', 'floated': 'flˈOɾᵻd',
    'noa': 'nˈOə', "noa's": 'nˈOəz', 'drizzle': 'dɹˈɪzᵊl', 'mildew': 'mˈɪldˌu', 'gobbled': 'ɡˈɑbəld', 'fireflies': 'fˈIəɹflˌIz',
    'shushed': 'ʃˈʊʃt', 'theo': 'θˈiO', 'snorted': 'snˈɔɹɾᵻd', 'stomped': 'stˈɔmpt',
    'hiccupped': 'hˈɪkəpt', 'teleported': 'tˈɛləpˌɔɹɾᵻd',
    'mia': 'mˈiə', 'babies': 'bˈAbiz', 'tock': 'tˈɑk',
    'tummies': 'tˈʌmiz', 'sprinkled': 'spɹˈɪŋkəld', 'achoo': 'ɑʧˈu',
    'nico': 'nˈikO', 'donuts': 'dˈOnˌʌts', 'waited': 'wˈAɾᵻd', 'lived': 'lˈɪvd',
    'bee': 'bˈi', 'utiful': 'juɾəfəl',
    'remembered': 'ɹᵻmˈɛmbəɹd', 'fluffles': 'flˈʌfəlz',
    'fries': 'fɹˈIz', 'noticed': 'nˈOɾᵻst', 'read': 'ɹˈɛd',
    'broccoli': 'bɹˈɑkəli', 'toby': 'tˈObi', 'puppies': 'pˈʌpiz', 'puppie': 'pˈʌpi',
    'grudgeworth': 'ɡɹˈʌʤwˌɜɹθ', 'lightest': 'lˈIɾᵻst',
    'zoe': 'zˈOi', 'listened': 'lˈɪsᵊnd', 'belonged': 'bəlˈɔŋd', 'swallowed': 'swˈɑlOd',
}
PUNCT = {'...': '…', '.': '.', ',': ',', '!': '!', '?': '?', ':': ':', ';': ';'}


def lookup(w):
    for cand in (w, w.lower(), w.capitalize()):
        if cand.lower() in OVERRIDE:
            return OVERRIDE[cand.lower()]
        for dct in (GOLD, SILVER):
            if cand in dct:
                v = dct[cand]
                if isinstance(v, dict):
                    v = v.get('DEFAULT') or v.get(None) or next(iter(v.values()))
                if v:
                    return v
    if w.lower().endswith("'s") and lookup(w[:-2]):
        base = lookup(w[:-2])
        return base + ('s' if base[-1] in 'ptkfθ' else 'z')
    if w.lower().endswith('s') and len(w) > 3 and lookup(w[:-1]):
        base = lookup(w[:-1])
        return base + ('s' if base[-1] in 'ptkfθ' else 'z')
    raise KeyError(w)


def g2p(text):
    """Return phoneme string and list of (word, start_char, end_char) spans in it."""
    toks = re.findall(r"[A-Za-z][A-Za-z']*|\.\.\.|[.,!?:;]", text)
    out = ''
    spans = []
    for t in toks:
        if t in PUNCT:
            out = out.rstrip(' ') + PUNCT[t] + ' '
            continue
        ph = lookup(t)
        s = len(out)
        out += ph
        spans.append((t, s, len(out)))
        out += ' '
    return out.strip(), spans


def synth(text, voice='af_heart', speed=0.9):
    ph, spans = g2p(text)
    ids = [VOCAB[c] for c in ph if c in VOCAB]
    # map char index -> token index (only chars in vocab are tokens)
    tok_of_char = []
    k = 0
    for c in ph:
        tok_of_char.append(k)
        if c in VOCAB:
            k += 1
    v = VOICES[voice] if isinstance(voice, str) else voice
    style = v[len(ids) - 1]
    name = 'input_ids' if 'input_ids' in INPUTS else 'tokens'
    out = SESS.run(None, {name: np.array([[0, *ids, 0]], dtype=np.int64), 'style': np.asarray(style, np.float32),
                          'speed': np.array([speed], dtype=np.float32)})
    audio = np.asarray(out[0]).ravel().astype(np.float32)
    words = []
    if len(out) > 1:
        dur = np.asarray(out[1]).ravel().astype(np.float64)  # includes the 2 pad tokens
        hop = len(audio) / dur.sum()
        cum = np.concatenate([[0], np.cumsum(dur)]) * hop / SR  # cum[i] = start time of token i (0 = pad)
        for (w, a, b) in spans:
            ta, tb = tok_of_char[a] + 1, tok_of_char[b - 1] + 2
            words.append([w, round(float(cum[ta]), 3), round(float(cum[tb]), 3)])
    return audio, words


if __name__ == '__main__':
    import time
    from scipy.io import wavfile
    t = time.time()
    a, w = synth(sys.argv[1] if len(sys.argv) > 1 else "Every morning... I wake up with a tiny rain cloud over my head.")
    print(round(time.time() - t, 2), 's for', round(len(a) / SR, 2), 's audio')
    print(w)
    wavfile.write('test.wav', SR, (a * 32767).astype(np.int16))
