"""Synthesised SFX placed on scene events; writes data/sfx.wav (48 kHz stereo) at volume 0.12."""
import json, os, numpy as np, soundfile as sf
P = os.path.dirname(os.path.abspath(__file__)); SR = 48000
LJ = json.load(open(P + '/data/lines.json'))
rng = np.random.default_rng(7)
T = lambda n: np.arange(int(n * SR)) / SR
def env(n, a=.005, d=.2): t = T(n); return np.minimum(1, t / a) * np.exp(-t / d)
def clink(): t = T(.35); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t / .08) for f in (2900, 4100, 5300)) / 3
def coins(): x = np.zeros(int(1.2 * SR)); [x.__setitem__(slice(int(k * .13 * SR), int(k * .13 * SR) + int(.35 * SR)), x[int(k * .13 * SR):int(k * .13 * SR) + int(.35 * SR)] + clink() * (.6 + .4 * rng.random())) for k in range(6)]; return x
def whoosh(n=.7):
    w = rng.normal(0, 1, int(n * SR)); from scipy import signal
    b, a = signal.butter(2, [400 / (SR / 2), 3000 / (SR / 2)], 'band'); w = signal.lfilter(b, a, w)
    return w * np.sin(np.pi * T(n) / n) ** 2 * .6
def click(): t = T(.12); return (rng.normal(0, 1, len(t)) * np.exp(-t / .006) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t / .02)) * .7
def crack(): x = np.zeros(int(.8 * SR)); [x.__setitem__(slice(i, i + 600), x[i:i + 600] + rng.normal(0, 1, 600) * np.exp(-np.arange(600) / 80)) for i in rng.integers(0, int(.7 * SR), 14)]; return x * .8
def snip(): t = T(.18); return rng.normal(0, 1, len(t)) * np.exp(-t / .03) * np.sin(2 * np.pi * 60 * t) ** 2
def printer(): t = T(1.2); return np.sign(np.sin(2 * np.pi * 120 * t)) * .15 * (np.sin(2 * np.pi * 8 * t) > 0)
st = lambda i, d=0: LJ[i]['start'] + d
events = [(.35, printer()), (st(2, 3.0), whoosh()), (st(10, 1.6), click()), (st(13, 1.9), coins()),
          (st(35, .3), crack()), (st(44, -.1), snip()), (st(46, .3), coins()), (st(53, 0), whoosh(1.0))]
dur = LJ[-1]['end'] + 2.5
out = np.zeros(int(dur * SR))
for t0, x in events:
    i = int(t0 * SR); x = x / (np.abs(x).max() + 1e-9); out[i:i + len(x)] += x[:len(out) - i]
out *= .12
sf.write(P + '/data/sfx.wav', np.stack([out, out], 1).astype(np.float32), SR)
print('sfx events', len(events))
