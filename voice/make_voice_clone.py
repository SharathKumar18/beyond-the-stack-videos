"""Turn faceless-shorts scripts/voice.py into tools/voice_clone.py that narrates in Sharath's cloned voice.
   python3 make_voice_clone.py <SKILL>/scripts/voice.py <project>/tools/voice_clone.py
Same outputs as voice.py (data/narration.wav + data/lines.json). Speed comes from script.json "speed" (use 0.97)."""
import sys
s = open(sys.argv[1]).read()
def rep(old, new):
    global s
    assert old in s, 'voice.py changed: ' + old[:60]
    s = s.replace(old, new)
rep("    ensure_models()\n", "")
rep("    from kokoro_onnx import Kokoro\n", "")
rep("    k = Kokoro(str(KDIR / 'kokoro-v1.0.onnx'), str(KDIR / 'voices-v1.0.bin'))\n", '''    import sherpa_onnx as so, soundfile as sf
    CD = HOME / 'clone'; M = CD / 'sherpa-onnx-zipvoice-distill-int8-zh-en-emilia'
    tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(
        tokens=str(M / 'tokens.txt'), encoder=str(M / 'encoder.int8.onnx'), decoder=str(M / 'decoder.int8.onnx'),
        vocoder=str(CD / 'vocos_24khz.onnx'), data_dir=str(M / 'espeak-ng-data'), lexicon=str(M / 'lexicon.txt'), guidance_scale=3.0),
        num_threads=os.cpu_count() or 2, provider='cpu')))
    PS, PSR = sf.read(str(CD / 'sharath_prompt.wav'), dtype='float32'); PT = (CD / 'sharath_prompt.txt').read_text().strip(); PS = PS.tolist()
    voice = 'sharath_clone'
    def _gen(text):
        g = tts.generate(text, prompt_text=PT, prompt_samples=PS, sample_rate=PSR, speed=speed, num_steps=8)
        x = np.asarray(g.samples, dtype=np.float64)
        if g.sample_rate != SR:
            from scipy import signal; x = signal.resample_poly(x, SR, g.sample_rate)
        return x
''')
rep("    say = lambda text: trim(np.asarray(k.create(text, voice=voice, speed=speed, lang=lang)[0], dtype=np.float64))",
    "    say = lambda text: trim(_gen(text))")
rep("            lens = np.array([len(say(S['lines'][i]['text'])) for i in g], dtype=float)",
    "            lens = np.array([len(S['lines'][i]['text']) + 4 for i in g], dtype=float)")
# exact finishing used for the approved chat samples (1 Dec 2026): highpass 70 Hz + loudness -16 LUFS, true peak -1.5 dB
FINISH = """
    import subprocess as _sp
    _n = P / 'data/narration.wav'; _t = P / 'data/narration_finish.wav'
    _sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(_n), '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5', '-ar', '24000', '-ac', '1', '-c:a', 'pcm_s16le', str(_t)], check=True)
    _t.replace(_n); print('voice finished like the approved sample (highpass 70, -16 LUFS)')
"""
rep("    print(f'data/narration.wav ({dur:.2f} s, {voice} x{speed}) + data/lines.json. Next: words.py')",
    FINISH.strip('\n') + "\n    print(f'data/narration.wav ({dur:.2f} s, {voice} x{speed}) + data/lines.json. Next: words.py')")
open(sys.argv[2], 'w').write(s); print('voice_clone ready (sharath_clone)')
