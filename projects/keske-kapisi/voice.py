"""Türkçe karakter sesleri: Chatterbox multilingual (MIT), her satır faster-whisper ile denetlenir.
Kullanım: python voice.py <parça> <parça sayısı>   (önbellek: audio/lines/<hash>.wav)"""
import sys, os, re, hashlib, difflib, subprocess, tempfile, warnings
warnings.filterwarnings("ignore")
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import numpy as np, soundfile as sf
# beden: (referans, perde, exaggeration)
VO=dict(dz=("tr_g",1.16,.7), el=("tr_g",1.0,.55), an=("tr_w",1.02,.45), og=("fr_f1",1.0,.45),
        bb=("dfki",1.0,.6), tk=("tr_m",.80,.8), pt=("dfki",.84,.75), cn=("tr_g",1.32,.75))
SR=24000; C=os.path.join(H,"audio","lines"); os.makedirs(C,exist_ok=True)
def key(b,t): return hashlib.md5((repr(VO.get(b,b))+t).encode()).hexdigest()[:12]
def path(b,t): return os.path.join(C,key(b,t)+".wav")
def lines():
    seen={}
    for M in [__import__('script_'+k) for k in os.environ.get('EPS','short,short2,long').split(',')]:
        for s in M.SCENES:
            for l in s["lines"]: seen[path(l[0],l[2])]=(l[0],l[2])
    return seen
def norm(s):
    s=s.replace("İ","i").replace("I","ı").lower(); return re.sub(r"[^a-zçğıöşüâ]","",s)
def trim(x):
    e=np.convolve(np.abs(x),np.ones(240)/240,"same"); i=np.where(e>.012)[0]
    return x if not len(i) else x[max(0,i[0]-1000):i[-1]+1800]
def main():
    import torch, librosa; torch.set_num_threads(int(os.environ.get("TH","2")))
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from faster_whisper import WhisperModel
    k,n=int(sys.argv[1]),int(sys.argv[2])
    todo=[(p,v) for i,(p,v) in enumerate(lines().items()) if i%n==k and not os.path.exists(p)]
    if len(sys.argv)>3: todo=todo[:int(sys.argv[3])]
    m=ChatterboxMultilingualTTS.from_pretrained(device="cpu"); asr=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
    for p,(b,t) in todo:
        ref,pit,ex=VO[b]; best=None
        for a in range(3):
            torch.manual_seed(5+a*13)
            x=trim(m.generate(t,language_id="tr",audio_prompt_path=os.path.join(H,"voice_refs",ref+".wav"),exaggeration=ex,cfg_weight=.4,temperature=.7).squeeze(0).numpy())
            sg,_=asr.transcribe(librosa.resample(x.astype("float32"),orig_sr=SR,target_sr=16000),language="tr",beam_size=1)
            got=" ".join(s.text for s in sg); g,w=norm(got),norm(t)
            sc=difflib.SequenceMatcher(None,g,w).ratio()-(.3 if len(g)>1.25*len(w)+2 else 0)
            r=len(w)/(len(x)/SR); 
            if not 5<r<22: sc-=.3
            if best is None or sc>best[0]: best=(sc,x,got)
            if sc>.86: break
        x=best[1]
        with tempfile.TemporaryDirectory() as d:
            sf.write(d+"/a.wav",x,SR)
            subprocess.run(["ffmpeg","-y","-v","error","-i",d+"/a.wav","-af",f"rubberband=pitch={pit}:formant=shifted","-ar",str(SR),d+"/b.wav"],check=True)
            x=sf.read(d+"/b.wav")[0]
        x=x*.085/(np.sqrt(np.mean(x**2))+1e-9); x/=max(1,np.abs(x).max()/.96)
        sf.write(p+".tmp.wav",x,SR); os.replace(p+".tmp.wav",p)
        print(f"{best[0]:.2f} {len(x)/SR:.1f}s {b} | {t} | {best[2].strip()}",flush=True)
if __name__=="__main__": main()
