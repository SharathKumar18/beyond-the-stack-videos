"""join chosen takes -> narration, timing.json, master to -13 LUFS, add SFX. python3 assemble.py pick.json"""
import sys, json, subprocess, re, os
import numpy as np, soundfile as sf
from scipy import signal
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
pick = json.load(open(sys.argv[1]))           # {"0": "l00_t1.wav", ...}
GAPS = [0.30, 0.24, 0.32, 0.30, 0.50, 0.30, 0.26, 0.24, 0.26, 0.32]
SR = 48000
def trim(x, sr):
    e = np.abs(x); thr = 0.02; idx = np.where(e > thr)[0]
    a = max(0, idx[0] - int(.02 * sr)); b = min(len(x), idx[-1] + int(.05 * sr)); y = x[a:b].copy()
    fi, fo = int(.01 * sr), int(.04 * sr); y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo); return y
segs = []
for i in range(len(pick)):
    x, sr = sf.read(pick[str(i)], dtype='float64'); y = trim(x, sr); y = signal.resample_poly(y, SR, sr)
    m = np.abs(y) > .03; r = np.sqrt(np.mean(y[m] ** 2)); y *= 0.13 / r; segs.append(y)
t = 0.15; out = [np.zeros(int(.15 * SR))]; lines = []
for i, y in enumerate(segs):
    lines.append([round(t, 3), round(t + len(y) / SR, 3)]); out.append(y); t += len(y) / SR
    g = GAPS[i] if i < len(GAPS) else 0.25; out.append(np.zeros(int(g * SR))); t += g
nar = np.concatenate(out)
w = np.random.default_rng(1).standard_normal(len(nar)); b, a = signal.butter(1, 0.02); pink = signal.lfilter([1], [1, -0.98], w)  # quiet room tone under the whole narration; pink /= np.sqrt(np.mean(pink ** 2)); nar += pink * 10 ** (-60 / 20)
sf.write('narr_raw.wav', nar.astype(np.float32), SR)
json.dump(dict(lines=lines, total=round(t, 3)), open('timing.json', 'w'), indent=1); print('total', round(t, 2))
CHAIN = "highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-3.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=1800:t=q:w=1.0:g=1.5,equalizer=f=3400:t=q:w=0.9:g=0.5,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=150:knee=6,acompressor=threshold=-16dB:ratio=4:attack=3:release=60:knee=4,aexciter=amount=0.6:drive=3:freq=5000:ceil=12000,deesser=i=0.35:m=0.5:f=0.5:s=o,equalizer=f=3500:t=q:w=0.9:g=3,highshelf=f=6000:g=4"
def run(*a): return subprocess.run(a, capture_output=True, text=True)
run('ffmpeg', '-y', '-v', 'error', '-i', 'narr_raw.wav', '-af', CHAIN, '-ar', '48000', '-ac', '2', 'narr_eq.wav')
def lufs(f):
    e = run('ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-').stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
def level(src, dst):
    g = -13 - lufs(src)
    for _ in range(8):
        run('ffmpeg', '-y', '-v', 'error', '-i', src, '-af', f'volume={g:.3f}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000', '-ar', '48000', '-ac', '2', dst)
        L = lufs(dst)
        if abs(L + 13) < .05: break
        g += -13 - L
    return lufs(dst)
print('narration LUFS', level('narr_eq.wav', 'narr_master.wav'))
# SFX (synthetic), times from timing
L = lines; wl = lambda i, f: L[i][0] + f * (L[i][1] - L[i][0])
n = int((t + .2) * SR); sfx = np.zeros(n); rng = np.random.default_rng(7)
def put(at, y):
    i = int(at * SR); y = y[:max(0, n - i)]; sfx[i:i + len(y)] += y
def whoosh(d=.5):
    k = int(d * SR); x = rng.standard_normal(k); env = np.sin(np.linspace(0, np.pi, k)) ** 2
    b, a = signal.butter(2, [300 / 24000, 3000 / 24000], 'band'); return signal.lfilter(b, a, x) * env * .9
def thud(f=70, d=.35):
    k = int(d * SR); tt = np.arange(k) / SR; return np.sin(2 * np.pi * f * tt * (1 - .4 * tt)) * np.exp(-tt * 14) * 1.2 + rng.standard_normal(k) * np.exp(-tt * 60) * .4
def snap():
    k = int(.12 * SR); tt = np.arange(k) / SR; return rng.standard_normal(k) * np.exp(-tt * 70) * 1.0 + np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 50) * .4
def chime():
    k = int(.9 * SR); tt = np.arange(k) / SR; return (np.sin(2 * np.pi * 880 * tt) + .5 * np.sin(2 * np.pi * 1320 * tt)) * np.exp(-tt * 4) * .5
put(wl(0, .15), snap()); put(wl(2, .8), whoosh(.6)); put(L[3][0] + .35, thud()); put(L[5][0] + .05, chime() * .4); put(wl(6, .6), snap())
sfx = sfx / np.max(np.abs(sfx)) * 0.12
sf.write('sfx.wav', np.stack([sfx, sfx], 1).astype(np.float32), SR)
run('ffmpeg', '-y', '-v', 'error', '-i', 'narr_master.wav', '-i', 'sfx.wav', '-filter_complex', 'amix=inputs=2:normalize=0:duration=longest', '-ar', '48000', '-ac', '2', 'mix_pre.wav')
print('final LUFS', level('mix_pre.wav', 'final_audio.wav'))
