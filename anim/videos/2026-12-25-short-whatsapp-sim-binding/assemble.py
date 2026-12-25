"""Join chosen takes -> timeline.json, master, SFX, final level -13 LUFS."""
import json, os, re, subprocess
import numpy as np, soundfile as sf
from scipy import signal
D = os.path.expanduser('~/work/short'); V = D + '/voice'
lines = json.load(open(D + '/script.json'))['lines']
rep = json.load(open(V + '/report.json'))
SR = 48000

def trim(x, sr):
    env = np.abs(x); thr = 0.02 * env.max()
    idx = np.where(env > thr)[0]; a = max(0, idx[0] - int(.02 * sr)); b = min(len(x), idx[-1] + int(.05 * sr))
    y = x[a:b].copy(); fi, fo = int(.01 * sr), int(.04 * sr)
    y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo); return y

out = [np.zeros(int(.2 * SR))]; t = .2; tl = {}
for L in lines:
    f = rep[str(L['id'])]['chosen']; x, sr = sf.read(f, dtype='float64')
    x = trim(x, sr); x = signal.resample_poly(x, SR, sr)
    m = np.abs(x) > .03; rms = np.sqrt(np.mean(x[m] ** 2)) if m.any() else np.sqrt(np.mean(x ** 2))
    x *= .13 / rms
    tl[L['id']] = [round(t, 3), round(t + len(x) / SR, 3)]; out.append(x); t += len(x) / SR
    g = L['gap_after']; out.append(np.zeros(int(g * SR))); t += g
total = t + 1.0; out.append(np.zeros(int(1.0 * SR)))
narr = np.concatenate(out); narr = np.clip(narr, -1, 1)
sf.write(V + '/narr_raw.wav', narr, SR, subtype='FLOAT')
json.dump({"lines": tl, "total": round(total, 3)}, open(V + '/timeline.json', 'w'))
print('timeline', total)

CHAIN = ("highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-3.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=1800:t=q:w=1.0:g=1.5,"
         "equalizer=f=3400:t=q:w=0.9:g=0.5,highshelf=f=8000:g=-1,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=150:knee=6,"
         "acompressor=threshold=-16dB:ratio=4:attack=3:release=60:knee=4,aexciter=amount=0.6:drive=3:freq=5000:ceil=12000,deesser=i=0.35:m=0.5:f=0.5:s=o")
def run(a): subprocess.run(['ffmpeg', '-v', 'error', '-y'] + a, check=True)
def lufs(f):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
def final_level(src, dst):
    gain = -13 - lufs(src)
    for _ in range(5):
        run(['-i', src, '-af', f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000', '-ar', '48000', dst])
        m = lufs(dst)
        if abs(m + 13) <= .05: break
        gain += (-13 - m)
    return m
run(['-i', V + '/narr_raw.wav', '-af', CHAIN, '-ar', '48000', V + '/narr_m.wav'])
print('narr LUFS', final_level(V + '/narr_m.wav', V + '/narr_final.wav'))

# --- synthetic SFX at the on-screen actions
rng = np.random.default_rng(3)
def env(n, a, d): e = np.ones(n); ka = int(a * SR); e[:ka] = np.linspace(0, 1, ka); e[ka:] = np.exp(-np.arange(n - ka) / (d * SR)); return e
def thud(): n = int(.6 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * (70 - 30 * tt) * tt) + .4 * rng.normal(size=n) * np.exp(-tt * 30)) * env(n, .003, .12)
def whoosh():
    n = int(.7 * SR); x = rng.normal(size=n); b, a = signal.butter(2, [400, 3000], 'bandpass', fs=SR); x = signal.lfilter(b, a, x)
    return x * np.sin(np.pi * np.arange(n) / n) ** 2 * 2
def clunk(): n = int(.25 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * 180 * tt) + .6 * np.sin(2 * np.pi * 410 * tt) + .5 * rng.normal(size=n) * np.exp(-tt * 60)) * env(n, .002, .05)
def ding(): n = int(.8 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * 1320 * tt) + .4 * np.sin(2 * np.pi * 2640 * tt)) * env(n, .003, .25) * .7
def paper():
    n = int(.5 * SR); x = rng.normal(size=n); b, a = signal.butter(2, 2500, 'highpass', fs=SR); x = signal.lfilter(b, a, x)
    return x * (np.abs(np.sin(np.arange(n) / SR * 40)) ** 3) * env(n, .05, .2)
fx = np.zeros(len(narr))
def put(snd, at):
    i = int(at * SR); snd = snd / (np.abs(snd).max() + 1e-9); j = min(len(fx), i + len(snd)); fx[i:j] += snd[:j - i]
s = lambda lid: tl[lid][0]
events = [("clunk (SIM tray pops out)", clunk(), .45), ("whoosh (SIM flies away)", whoosh(), .7),
          ("ding (SIM found, chat unlocks)", ding(), s(3) + .85), ("clunk (scissors cut the thread)", clunk(), s(4) - .15 + .68),
          ("whoosh (account flies over the map)", whoosh(), s(6) + .3)]
for name, snd, at in events: put(snd, at)
sf.write(V + '/sfx.wav', fx, SR, subtype='FLOAT')
run(['-i', V + '/narr_final.wav', '-i', V + '/sfx.wav', '-filter_complex', '[1:a]volume=0.12[f];[0:a][f]amix=inputs=2:duration=first:normalize=0[m]', '-map', '[m]', '-ac', '1', '-ar', '48000', V + '/mix.wav'])
print('mix LUFS', final_level(V + '/mix.wav', V + '/audio_final.wav'))
json.dump([e[0] for e in events], open(V + '/sfx.json', 'w'))
