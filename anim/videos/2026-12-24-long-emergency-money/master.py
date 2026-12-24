import subprocess, re, sys
def lufs(f):
    o = subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
def final_level(src, dst, extra=[]):
    g = -13 - lufs(src)
    for k in range(5):
        subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-af',f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.85:attack=2:release=60:level=0,aresample=48000']+extra+[dst],check=True)
        m = lufs(dst); print('pass',k,'gain',round(g,2),'LUFS',m)
        if abs(m + 13) <= 0.05: break
        g += -13 - m
    return m
if __name__ == '__main__':
    if sys.argv[1] == 'voice':
        EQ = 'highpass=f=85,equalizer=f=230:t=q:w=1.1:g=-3.5,equalizer=f=450:t=q:w=1.2:g=-1.5,equalizer=f=1800:t=q:w=1.0:g=1.5,equalizer=f=3400:t=q:w=0.9:g=0.5,highshelf=f=8000:g=-1,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=150:knee=6,acompressor=threshold=-16dB:ratio=4:attack=3:release=60:knee=4,aexciter=amount=0.6:drive=3:freq=5000:ceil=12000,deesser=i=0.35:m=0.5:f=0.5:s=o'
        subprocess.run(['ffmpeg','-y','-v','error','-i','data/narration_raw.wav','-af',EQ,'-ar','48000','data/narration_eq.wav'],check=True)
        final_level('data/narration_eq.wav','data/narration.wav')
    elif sys.argv[1] == 'mix':
        subprocess.run(['ffmpeg','-y','-v','error','-i','data/narration.wav','-i','data/sfx.wav','-filter_complex','[0:a]aformat=channel_layouts=stereo[v];[v][1:a]amix=inputs=2:duration=first:normalize=0[m]','-map','[m]','-ar','48000','data/mix_pre.wav'],check=True)
        final_level('data/mix_pre.wav','data/mix.wav',['-ac','2'])
