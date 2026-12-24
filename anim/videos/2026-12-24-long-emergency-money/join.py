"""Pick takes (words checked, livelier pitch), trim, level, join -> data/narration_raw.wav + data/lines.json + data/check.json"""
import json, re, difflib, os, sys
import numpy as np, soundfile as sf
from scipy import signal
P = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(P + '/data/script.json'))['lines']
asr = json.load(open(P + '/data/takes/asr.json'))
SR = 48000


def norm(s):
    s = s.lower().replace('₹', ' ').replace('rupees', ' ').replace('%', ' percent ')
    s = re.sub(r'(\d),(\d)', r'\1\2', s)
    s = re.sub(r"[^a-z0-9. ]", ' ', s)
    return [w.strip('.') for w in s.split() if w.strip('.')]


def score(exp, got):
    return difflib.SequenceMatcher(None, norm(exp), norm(got)).ratio()


def median_f0(x, sr):
    f = []
    n = int(.04 * sr)
    for i in range(0, len(x) - n, n):
        fr = x[i:i + n]
        if np.sqrt(np.mean(fr ** 2)) < .02: continue
        fr = fr - fr.mean(); ac = np.correlate(fr, fr, 'full')[n - 1:]
        lo, hi = int(sr / 300), int(sr / 70)
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > .3 * ac[0]: f.append(sr / k)
    return float(np.median(f)) if f else 0.0


def trim(x, sr):
    a = np.abs(x); th = max(1e-3, .02 * a.max())
    idx = np.where(a > th)[0]
    s = max(0, idx[0] - int(.02 * sr)); e = min(len(x), idx[-1] + int(.05 * sr))
    y = x[s:e].copy()
    fi, fo = int(.01 * sr), int(.04 * sr)
    y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
    return y


chosen, check = {}, {}
OV = json.load(open(P + '/data/override.json')) if os.path.exists(P + '/data/override.json') else {}
for l in S:
    i = l['i']; takes = sorted(k for k in asr if k.startswith(f'l{i:02d}_'))
    best = None
    for k in takes:
        sc = score(l['text'], asr[k])
        x, sr = sf.read(f'{P}/data/takes/{k}.wav', dtype='float32')
        f0 = median_f0(x, sr)
        check[k] = dict(score=round(sc, 3), f0=round(f0, 1), asr=asr[k])
        ok = sc >= .86 if str(i) not in OV else k in OV[str(i)]
        key = (ok, f0 if ok else sc)
        if best is None or key > best[0]: best = (key, k)
    chosen[i] = best[1]

out, lines, tcur = [], [], 0.0
gap = {'s': .42, 'b': 1.0, 'r': .8}
lead = np.zeros(int(.3 * SR), np.float32); out.append(lead); tcur = .3
for l in S:
    k = chosen[l['i']]
    x, sr = sf.read(f'{P}/data/takes/{k}.wav', dtype='float32')
    x = signal.resample_poly(x, SR, sr).astype(np.float32)
    x = trim(x, SR)
    v = x[np.abs(x) > .03]
    rms = np.sqrt(np.mean(v ** 2)) if len(v) else .1
    x = np.clip(x * (.13 / rms), -1, 1)
    lines.append(dict(i=l['i'], take=k, start=round(tcur, 3), end=round(tcur + len(x) / SR, 3), text=l['text']))
    out.append(x); tcur += len(x) / SR
    g = gap[l['gap']]; out.append(np.zeros(int(g * SR), np.float32)); tcur += g
out.append(np.zeros(int(1.5 * SR), np.float32))
sf.write(P + '/data/narration_raw.wav', np.concatenate(out), SR)
json.dump(lines, open(P + '/data/lines.json', 'w'), indent=1, ensure_ascii=False)
json.dump(dict(chosen=chosen, takes=check), open(P + '/data/check.json', 'w'), indent=1, ensure_ascii=False)
bad = [(l['i'], check[chosen[l['i']]]['score'], check[chosen[l['i']]]['asr']) for l in S if check[chosen[l['i']]]['score'] < .86]
print('duration', round(tcur, 1)); print('LOW', bad)
