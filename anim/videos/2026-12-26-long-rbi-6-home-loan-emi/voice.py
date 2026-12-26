import sys,os,re,json,subprocess
import numpy as np,soundfile as sf,sherpa_onnx as so
from scipy import signal
H='/root/work/skill/voice'; M=H+'/models'; F=M+'/sherpa-onnx-zipvoice-zh-en-emilia/'; D=M+'/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/'; W=M+'/sherpa-onnx-whisper-base.en/base.en-'; SR=48000
OUT=sys.argv[2]; os.makedirs(OUT+'/takes',exist_ok=True)
SPELL={'EMI':['eeyem-eye','eeyem-eye','eeyem-eye','ee em-eye','ee em-eye','E.M.I.'],'RBI':['RBI','RBI','RBI','ar-bee-eye','ar-bee-eye','ar-bee-eye']}
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
ref=OUT+'/prompt_enhanced.wav'
ff('-ss','3.95','-i',os.path.expanduser('~/btsv-assets/voice/sharath_prompt.wav'),'-af','highpass=f=75,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=0.8:g=4,highshelf=f=6000:g=5,volume=3dB,alimiter=limit=0.9:level=0','-ar','24000','-ac','1',ref)
ps,psr=sf.read(ref,dtype='float32'); pt="The day will get warmer, reaching up to twenty-eight degrees. But wait, here's the twist."
fe=F+'text_encoder.onnx' if os.path.exists(F+'text_encoder.onnx') else F+'text_encoder_int8.onnx'; fd=F+'fm_decoder.onnx' if os.path.exists(F+'fm_decoder.onnx') else F+'fm_decoder_int8.onnx'
print('model',fe,fd,flush=True)
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(tokens=F+'tokens.txt',encoder=fe,decoder=fd,vocoder=M+'/vocos_24khz.onnx',data_dir=F+'espeak-ng-data',lexicon=D+'lexicon.txt',guidance_scale=1.0),num_threads=2,provider='cpu')))
asr=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',task='transcribe',num_threads=2)
def heard(x,sr): q=asr.create_stream(); q.accept_waveform(16000,signal.resample_poly(x,16000,sr).astype(np.float32)); asr.decode_stream(q); return q.result.text.strip()
NUM={'4th':'fourth','6':'six','2023':'twenty twenty three'}
def words(s): return re.findall(r"[a-z]+",s.lower().replace('-',' ').replace("'",''))
def pitch(x,sr):
    f=int(.04*sr); hop=int(.02*sr); ps=[]
    for i in range(0,len(x)-f,hop):
        w=x[i:i+f]
        if np.sqrt((w**2).mean())<.03: continue
        a=np.correlate(w,w,'full')[f-1:]; lo,hi=int(sr/300),int(sr/70); k=lo+np.argmax(a[lo:hi])
        if a[k]>.4*a[0]: ps.append(sr/k)
    return float(np.median(ps)) if ps else 0
def gapcheck(x,sr,frac):
    """silent run (>0.06 s) near the estimated short-form position"""
    e=np.convolve(np.abs(x),np.ones(int(.01*sr))/int(.01*sr),'same'); thr=.02*e.max(); c=int(frac*len(x)); w=int(.12*sr)
    seg=e[max(0,c-w):c+w]<thr; run=best=0
    for v in seg: run=run+1 if v else 0; best=max(best,run)
    # only count runs bounded by speech on both sides
    return best/sr
T=json.load(open(sys.argv[1])); only=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else None
log=open(OUT+'/takes.log','a')
for i,l in enumerate(T):
    if only is not None and i not in only: continue
    say=l['tts']; short=[k for k in SPELL if re.search(rf'\b{k}\b',say)]; need=3 if (l.get('key') or short) else 1; most=6 if short else 3; good=[]
    for n in range(most):
        s=say
        for k in short: s=re.sub(rf'\b{k}\b',SPELL[k][n],s)
        g=tts.generate(s,prompt_text=pt,prompt_samples=ps.tolist(),sample_rate=psr,speed=1.0,num_steps=16); x=np.asarray(g.samples,np.float32); h=heard(x,g.sample_rate)
        hw=set(words(h)); sw=[v for v in words(say)]; NW={'zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety','hundred','thousand','lakh','point','percent','half','rupees','fourth','and'}
        miss=[v for v in sw if v not in hw and v not in ('s','the','a') and v not in NW]
        ok=all(re.search(rf'\b{k}\b',h) for k in short) and not re.search(r'\bemmy\b|\bem i\b|\brb i\b',h.lower())
        gp=0
        for k in short:
            m=re.search(rf'\b{k}\b',say); gp=max(gp,gapcheck(x,g.sample_rate,m.start()/len(say)))
        gok=gp<=.06; p=pitch(x,g.sample_rate); pas=ok and gok and len(miss)==0
        sf.write(f'{OUT}/takes/{i:02d}_{n}.wav',x,g.sample_rate)
        good.append(dict(n=n,pas=pas,miss=len(miss),ok=ok,gp=gp,p=p,sr=g.sample_rate,h=h,spell=s))
        print(i,n,'PASS' if pas else 'fail',f'miss={miss} sf_ok={ok} gap={gp:.3f} f0={p:.0f}',h,flush=True); log.write(f'{i} {n} {pas} {miss} {ok} {gp:.3f} {p:.0f} | {h}\n'); log.flush()
        if sum(q['pas'] for q in good)>=need: break
    ps_=[q for q in good if q['pas']]
    b=max(ps_,key=lambda q:q['p']) if ps_ else min(good,key=lambda q:(not q['ok'],q['miss'],q['gp']))
    json.dump(dict(i=i,choice=b['n'],pas=b['pas'],h=b['h'],spell=b['spell'],gp=b['gp']),open(f'{OUT}/takes/{i:02d}_choice.json','w'))
print('ALLDONE',flush=True)
