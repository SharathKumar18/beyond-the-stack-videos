"""LF29 voicing: ZipVoice full model, LIVELY B prompt as-is, speed 1.07, 16 steps, guidance 1.0; whisper base.en word check.
usage: python voice.py script.json OUTDIR [only=1,2,3]"""
import sys,os,re,json
import numpy as np,soundfile as sf,sherpa_onnx as so
from scipy import signal
M=os.path.expanduser('~/.faceless-shorts/clone'); F=M+'/sherpa-onnx-zipvoice-zh-en-emilia/'; D=M+'/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/'; W=M+'/sherpa-onnx-whisper-base.en/base.en-'
OUT=sys.argv[2]; os.makedirs(OUT+'/takes',exist_ok=True)
SPELL={}
ps,psr=sf.read(os.path.expanduser('~/btsv-assets/voice/prompt_lively_B.wav'),dtype='float32')
pt="The day will get warmer, reaching up to twenty-eight degrees. But wait, here's the twist."
fe=F+'text_encoder.onnx'; fd=F+'fm_decoder.onnx'; print('model',fe,fd,flush=True)
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(tokens=F+'tokens.txt',encoder=fe,decoder=fd,vocoder=M+'/vocos_24khz.onnx',data_dir=F+'espeak-ng-data',lexicon=D+'lexicon.txt',guidance_scale=1.0),num_threads=2,provider='cpu')))
asr=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',task='transcribe',num_threads=2)
def heard(x,sr): q=asr.create_stream(); q.accept_waveform(16000,signal.resample_poly(x,16000,sr).astype(np.float32)); asr.decode_stream(q); return q.result.text.strip()
NW=set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand lakh point percent half rupees and the a s k th st nd rd kavya kavyas rohan pune aon crore'.split())
SYN={'night':'knight','clue':'clue','tons':'tonnes','oz':'ounce','isnt':'isnt','ok':'ok','us':'us'}
EXP={'is not':'isnt','it is':'its','that is':'thats','there is':'theres','do not':'dont','you are':'youre'}
def words(s):
    s=s.lower().replace('-',' ').replace("'",'').replace('’','')
    for a,b in EXP.items(): s=s.replace(a,b)
    return [SYN.get(v,v) for v in re.findall(r"[a-z]+",s)]
def pitch(x,sr):
    f=int(.04*sr); hop=int(.02*sr); ps=[]
    for i in range(0,len(x)-f,hop):
        w=x[i:i+f]
        if np.sqrt((w**2).mean())<.03: continue
        a=np.correlate(w,w,'full')[f-1:]; lo,hi=int(sr/300),int(sr/70); k=lo+np.argmax(a[lo:hi])
        if a[k]>.4*a[0]: ps.append(sr/k)
    return float(np.median(ps)) if ps else 0
def gapcheck(x,sr,frac):
    e=np.convolve(np.abs(x),np.ones(int(.01*sr))/int(.01*sr),'same'); thr=.02*e.max(); c=int(frac*len(x)); w=int(.12*sr)
    seg=e[max(0,c-w):c+w]<thr; run=best=0
    for v in seg: run=run+1 if v else 0; best=max(best,run)
    return best/sr
def longgap(x,sr):
    """longest internal silence (s) - catches odd pauses inside phrases"""
    e=np.convolve(np.abs(x),np.ones(int(.01*sr))/int(.01*sr),'same'); thr=.02*e.max(); on=np.where(e>thr)[0]; s=e[on[0]:on[-1]]<thr; run=best=0
    for v in s: run=run+1 if v else 0; best=max(best,run)
    return best/sr
T=json.load(open(sys.argv[1])); only=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else None
log=open(OUT+'/takes.log','a')
for i,l in enumerate(T):
    if only is not None and i not in only: continue
    say=l['tts']; short=[k for k in SPELL if re.search(rf'\b{k}\b',say)]; jp='jay-pee' in say
    need=1; most=3; good=[]
    for n in range(10,10+most):
        s=say
        for k in short: s=re.sub(rf'\b{k}\b',SPELL[k][n],s)
        g=tts.generate(s,prompt_text=pt,prompt_samples=ps.tolist(),sample_rate=psr,speed=1.07,num_steps=16); x=np.asarray(g.samples,np.float32); sr=g.sample_rate; h=heard(x,sr)
        hw=set(words(h)); cw=[v for v in words(l['text'])+words(say) if v not in NW and v not in ('jay','pee')]
        miss=sorted(set(v for v in words(l['text']) if v not in hw and v not in NW))
        ok=all(re.search(rf'\b{k}\b',h) for k in short) and not re.search(r'\bG S T\b|\bG\.S\.T\b',h)
        if jp: ok=ok and bool(re.search(r'J\.? ?P\.? ?Morgan',h))
        gp=max([gapcheck(x,sr,re.search(rf'\b{k}\b',say).start()/len(say)) for k in short] or [0]); lg=longgap(x,sr)
        p=pitch(x,sr); nm=lambda q:[v.replace(',','') for v in re.findall(r'\d[\d,]*(?:\.\d+)?',q)]; gn=nm(h); nbad=[e for e in nm(l['text']) if e not in gn and e.rstrip('0').rstrip('.') not in gn]; miss=miss+nbad; pas=ok and gp<=.06 and not miss and lg<.55
        sf.write(f'{OUT}/takes/{i:02d}_{n}.wav',x,sr)
        good.append(dict(n=n,pas=pas,miss=len(miss),ok=ok,gp=gp,p=p,h=h,spell=s,lg=lg))
        print(i,n,'PASS' if pas else 'fail',f'miss={miss} ok={ok} gap={gp:.3f} lg={lg:.2f} f0={p:.0f} |',h,flush=True); log.write(f'{i} {n} {pas} {miss} {ok} {gp:.3f} {lg:.2f} {p:.0f} | {h}\n'); log.flush()
        if sum(q['pas'] for q in good)>=need: break
    pp=[q for q in good if q['pas']]
    if pp:
        inb=[q for q in pp if 110<=q['p']<=132]; b=max(inb or pp,key=lambda q:(q['p'] if inb else -abs(q['p']-121)))
    else: b=min(good,key=lambda q:(not q['ok'],q['miss'],q['gp']))
    json.dump(dict(i=i,choice=b['n'],pas=b['pas'],h=b['h'],spell=b['spell'],gp=b['gp'],p=b['p']),open(f'{OUT}/takes/{i:02d}_choice.json','w'))
print('ALLDONE',flush=True)
