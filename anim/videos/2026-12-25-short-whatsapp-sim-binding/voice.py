"""Voice every line in Sharath's clone (full ZipVoice via sherpa-onnx 1.12.30), 3 takes, whisper word check, pick livelier."""
import json, os, re, sys, difflib, glob, time
import numpy as np, soundfile as sf
import sherpa_onnx as so
from scipy import signal

H = os.path.expanduser('~/.faceless-shorts/clone')
FULL = glob.glob(H + '/sherpa-onnx-zipvoice-zh-en-emilia')[0]
DIST = H + '/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia'
W = H + '/sherpa-onnx-whisper-base.en'
OUT = os.path.expanduser('~/work/short/voice'); os.makedirs(OUT, exist_ok=True)

def pick(d, *names):
    for n in names:
        p = os.path.join(d, n)
        if os.path.exists(p): return p
    raise FileNotFoundError(d + str(names))

tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(
    tokens=pick(FULL, 'tokens.txt'), encoder=pick(FULL, 'text_encoder_int8.onnx', 'text_encoder.onnx'),
    decoder=pick(FULL, 'fm_decoder_int8.onnx', 'fm_decoder.onnx'), vocoder=H + '/vocos_24khz.onnx',
    data_dir=pick(FULL, 'espeak-ng-data') if os.path.exists(FULL + '/espeak-ng-data') else DIST + '/espeak-ng-data',
    lexicon=DIST + '/lexicon.txt', guidance_scale=1.0), num_threads=2, provider='cpu')))
asr = so.OfflineRecognizer.from_whisper(encoder=pick(W, 'base.en-encoder.int8.onnx', 'base.en-encoder.onnx'),
                                        decoder=pick(W, 'base.en-decoder.int8.onnx', 'base.en-decoder.onnx'),
                                        tokens=pick(W, 'base.en-tokens.txt'), language='en', task='transcribe', num_threads=2)
PS, PSR = sf.read(os.path.expanduser('~/btsv-assets/voice/prompt_enhanced.wav'), dtype='float32')
PT = "The day will get warmer, reaching up to twenty-eight degrees. But wait, here's the twist."

NUM = {'23000': 'twenty three thousand', '2024': 'twenty twenty four', '22800': 'twenty two thousand eight hundred', '1': 'one', '1st': 'first'}
def norm(s):
    s = s.lower().replace('%', ' percent').replace('₹', ' ').replace(',', '')
    s = re.sub(r'\b(\d+)\b', lambda m: NUM.get(m.group(1), m.group(1)), s)
    s = s.replace('upi', 'u p i').replace('whats app','whatsapp').replace('sim card','sim')
    s = re.sub(r"[^a-z ]", ' ', s.replace('-', ' '))
    s = s.replace('rupees', 'rupee').replace('hundred and', 'hundred')
    return re.sub(r'\s+', ' ', s).strip()

def transcribe(x, sr):
    st = asr.create_stream(); st.accept_waveform(sr, x.astype(np.float32)); asr.decode_stream(st); return st.result.text

def median_pitch(x, sr):
    f = []; n = int(.04 * sr); hop = int(.02 * sr)
    for i in range(0, len(x) - n, hop):
        fr = x[i:i + n]
        if np.sqrt(np.mean(fr ** 2)) < .03: continue
        ac = np.correlate(fr, fr, 'full')[n - 1:]; lo, hi = int(sr / 300), int(sr / 70)
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] > .3 * ac[0]: f.append(sr / k)
    return float(np.median(f)) if f else 0.0

lines = json.load(open(os.path.expanduser('~/work/short/script.json')))['lines']
only = set(int(a) for a in sys.argv[1:])
report = json.load(open(OUT + '/report.json')) if os.path.exists(OUT + '/report.json') else {}
for L in lines:
    if only and L['id'] not in only: continue
    best = None; takes = []
    for k in range(3):
        g = tts.generate(L['tts'], prompt_text=PT, prompt_samples=PS.tolist(), sample_rate=PSR, speed=1.0, num_steps=16)
        x = np.asarray(g.samples, dtype=np.float32); sr = g.sample_rate
        x16 = signal.resample_poly(x, 16000, sr)
        txt = transcribe(x16, 16000)
        a, b = norm(txt).split(), norm(L['tts']).split()
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        pit = median_pitch(x, sr)
        fn = f"{OUT}/l{L['id']:02d}_t{k}.wav"; sf.write(fn, x, sr)
        takes.append(dict(file=fn, text=txt, ratio=round(ratio, 3), pitch=round(pit, 1)))
        print(time.strftime('%X'), L['id'], k, round(ratio, 3), round(pit, 1), txt, flush=True)
    ok = [t for t in takes if t['ratio'] >= 0.92]
    chosen = max(ok, key=lambda t: t['pitch']) if ok else None
    report[str(L['id'])] = dict(takes=takes, chosen=chosen['file'] if chosen else None)
    json.dump(report, open(OUT + '/report.json', 'w'), indent=1)
print('VOICE DONE')
