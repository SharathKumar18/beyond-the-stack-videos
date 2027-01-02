"""Voice every line of script.json with ZipVoice full (LIVELY C), check words with whisper, keep the liveliest accurate take.
usage: voice_run.py script.json OUTDIR [ids...]"""
import sys,os,re,json,difflib
import numpy as np,soundfile as sf,sherpa_onnx as so
from scipy import signal
from num2words import num2words
C=os.path.expanduser('~/.faceless-shorts/clone/'); F=C+'sherpa-onnx-zipvoice-zh-en-emilia/'; D=C+'sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/'; W=C+'sherpa-onnx-whisper-base.en/base.en-'
script,out=sys.argv[1],sys.argv[2]; only=set(int(x) for x in sys.argv[3:]); os.makedirs(out,exist_ok=True)
ps,psr=sf.read(os.path.expanduser('~/btsv-assets/voice/prompt_lively_C.wav'),dtype='float32')
PT="The day will get warmer, reaching up to twenty-eight degrees. But wait, here's the twist."
tts=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(zipvoice=so.OfflineTtsZipvoiceModelConfig(tokens=F+'tokens.txt',encoder=F+'text_encoder.onnx',decoder=F+'fm_decoder.onnx',vocoder=C+'vocos_24khz.onnx',data_dir=F+'espeak-ng-data',lexicon=D+'lexicon.txt',guidance_scale=1.0),num_threads=2,provider='cpu')))
asr=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='en',task='transcribe',num_threads=2)
def heard(x,sr):
    q=asr.create_stream(); q.accept_waveform(16000,signal.resample_poly(x,16000,sr).astype(np.float32)); asr.decode_stream(q); return q.result.text.strip()
def norm(s):
    s=s.replace('%',' percent').replace('₹',' ')
    def num(m):
        t=m.group(0).replace(',','')
        try:
            if '.' in t: return num2words(float(t))
            n=int(t); return num2words(n,to='year') if 1990<=n<=2099 else num2words(n)
        except Exception: return t
    s=re.sub(r'\d[\d,]*(\.\d+)?',num,s)
    HOM={'to':'two','too':'two','there':'their','theyre':'their','jewelry':'jewellery','judgment':'judgement','ok':'okay','cloud':'claude','claud':'claude','clod':'claude','infosis':'infosys','unilever':'unilever'}
    s=re.sub(r'hindust\w*\s+(on|and|an|in)\b','hindustan',s.lower()); s=re.sub(r'hindus\w*','hindustan',s)
    return [HOM.get(w,w) for w in re.findall(r"[a-z]+(?:'[a-z]+)?",s.lower().replace('-',' '))]
NW=set('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand point'.split())
def split_nums(s):
    s=s.replace('₹',' ').replace('%',' ').replace('–',' to ')
    nums=[float(m.replace(',','')) for m in re.findall(r'\d[\d,]*(?:\.\d+)?',s)]
    s=re.sub(r'\d[\d,]*(?:\.\d+)?',' ',s)
    HOM={'to':'two','too':'two','there':'their','cloud':'claude','claud':'claude','infosis':'infosys'}
    s=re.sub(r'hindust\w*\s+(on|and|an|in)\b','hindustan',s.lower()); s=re.sub(r'hindus\w*','hindustan',s)
    ws=[HOM.get(w,w) for w in re.findall(r"[a-z]+(?:'[a-z]+)?",s.lower().replace('-',' ')) if w not in NW and w not in ('percent','rupees','rupee','and','a')]
    return ws,[n for n in nums if n>0]
def alt_ok(text,h):
    A,an=split_nums(text); B,bn=split_nums(h)
    if A!=B: return False
    i=0
    for tg in an:
        acc=0
        while i<len(bn) and acc<tg-1e-6: acc+=bn[i]; i+=1
        if abs(acc-tg)>1e-6: return False
    return i==len(bn)
def pitch(x,sr):
    x=signal.resample_poly(x,16000,sr); fr=640; hop=160; f0=[]
    for i in range(0,len(x)-fr,hop):
        w=x[i:i+fr]
        if np.sqrt((w**2).mean())<.02: continue
        w=w-w.mean(); a=np.correlate(w,w,'full')[fr-1:]; a/=a[0]+1e-9; lo,hi=16000//320,16000//70
        k=lo+np.argmax(a[lo:hi])
        if a[k]>.55: f0.append(16000/k)
    if len(f0)<10: return 0,0
    st=12*np.log2(np.array(f0)/100); return float(np.percentile(st,90)-np.percentile(st,10)),float(np.median(f0))
def gaps(x,sr):   # longest silence inside the speech (s)
    e=np.convolve(np.abs(x),np.ones(int(.01*sr))/(.01*sr),'same'); on=np.where(e>.01)[0]
    if len(on)<2: return 9
    d=np.diff(on); return float(d.max()/sr)
T=json.load(open(script)); log=json.load(open(out+'/log.json')) if os.path.exists(out+'/log.json') else {}
for l in T:
    i=l['id']
    if only and i not in only: continue
    if not only and str(i) in log: continue
    key=l.get('key') or i in (0,1) or i==len(T)-2
    want=3 if key else 1; takes=[]; n=0
    while True:
        g=tts.generate(l['tts'],prompt_text=PT,prompt_samples=ps.tolist(),sample_rate=psr,speed=1.0,num_steps=16)
        x=np.asarray(g.samples,np.float32); sr=g.sample_rate; h=heard(x,sr)
        A,B=norm(l['tts']),norm(h); miss=max(len(A),len(B))-sum(m.size for m in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks())
        if miss and alt_ok(l['text'],h): miss=0
        rng,med=pitch(x,sr); gp=gaps(x,sr); f=f"{out}/l{i:02d}_r{len(only)}_t{n}.wav"; sf.write(f,x,sr)
        takes.append(dict(n=n,file=f,heard=h,miss=miss,range=round(rng,2),median=round(med,1),maxgap=round(gp,2),dur=round(len(x)/sr,2)))
        print(i,n,miss,round(rng,1),round(med),gp.__round__(2),h,flush=True); n+=1
        good=[t for t in takes if t['miss']==0 and t['maxgap']<.75]
        if len(good)>=want and (not key or max(t['range'] for t in good)>=6 or n>=want+1): break
        if n>=(4 if key else 2): break
    good=[t for t in takes if t['miss']==0 and t['maxgap']<.75] or sorted(takes,key=lambda t:(t['miss'],t['maxgap']))[:1]
    best=max(good,key=lambda t:t['range']-(3 if not 120<=t['median']<=155 else 0))
    log[str(i)]=dict(best=best,takes=takes,ok=best['miss']==0); json.dump(log,open(out+'/log.json','w'),indent=1)
print('VOICE_DONE')
