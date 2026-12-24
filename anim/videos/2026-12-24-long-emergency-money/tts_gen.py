"""Generate ZipVoice HQ takes (full model, sherpa-onnx 1.12.30) and transcribe with whisper base.en.
usage: tts_gen.py jobs.json outdir   (jobs: [{"id":..., "text":...}])"""
import json, sys, os, time
import numpy as np, soundfile as sf, sherpa_onnx as so
H = os.path.expanduser('~/.faceless-shorts/clone')
M = H + '/sherpa-onnx-zipvoice-zh-en-emilia'; Dm = H + '/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia'
tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(
    tokens=M + '/tokens.txt', encoder=M + '/text_encoder.onnx', decoder=M + '/fm_decoder.onnx',
    vocoder=H + '/vocos_24khz.onnx', data_dir=M + '/espeak-ng-data', lexicon=Dm + '/lexicon.txt', guidance_scale=1.0),
    num_threads=2, provider='cpu')))
PS, PSR = sf.read(os.path.expanduser('~/btsv-assets/voice/prompt_enhanced.wav'), dtype='float32')
PT = "The day will get warmer, reaching up to twenty-eight degrees. But wait, here's the twist."
W = H + '/sherpa-onnx-whisper-base.en'
asr = so.OfflineRecognizer.from_whisper(encoder=W + '/base.en-encoder.int8.onnx', decoder=W + '/base.en-decoder.int8.onnx',
                                        tokens=W + '/base.en-tokens.txt', language='en', task='transcribe', num_threads=2)
jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
res = {}
rp = out + '/asr.json'
if os.path.exists(rp): res = json.load(open(rp))
for j in jobs:
    fn = f"{out}/{j['id']}.wav"
    if not os.path.exists(fn):
        t0 = time.time()
        g = tts.generate(j['text'], prompt_text=PT, prompt_samples=PS.tolist(), sample_rate=PSR, speed=1.0, num_steps=16)
        sf.write(fn, np.asarray(g.samples, dtype=np.float32), g.sample_rate)
        print(j['id'], f'{time.time()-t0:.1f}s', flush=True)
    a, sr = sf.read(fn, dtype='float32')
    s = asr.create_stream(); s.accept_waveform(sr, a); asr.decode_stream(s)
    res[j['id']] = s.result.text.strip()
    json.dump(res, open(rp, 'w'), indent=1)
print('DONE')
