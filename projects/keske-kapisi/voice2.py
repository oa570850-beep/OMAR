"""Yeni sesler: özgün tasarlanmış çocuk/anne sesleri (Qwen3-TTS VoiceDesign). Her satır için birkaç aday üretilir.
python voice2.py A|B  → build_cand/  (A: ses dönüştürme, B: doğrudan)   |   python voice2.py pick"""
import sys,os,json,difflib,glob,warnings; warnings.filterwarnings("ignore")
import numpy as np,soundfile as sf,voice as V,script_short as M
H=V.H; C=H+"/build_cand/"; os.makedirs(C,exist_ok=True); D=dict(dz="oglan",el="kiz",an="anne"); SR=24000
ref=lambda b:f"{H}/voice_refs/tasarim/{D[b]}.wav"
L=[(b,t) for b,t in dict.fromkeys((l[0],l[2]) for s in M.SCENES for l in s["lines"]) if b in D]
def rep(tag,b,t,x):
    import librosa
    y=librosa.resample(x.astype("float32"),orig_sr=SR,target_sr=16000); got=" ".join(s.text for s in asr.transcribe(y,language="tr",beam_size=1)[0]); f,_,_=librosa.pyin(y,fmin=90,fmax=650,sr=16000,hop_length=320); f=f[~np.isnan(f)]
    g,w=V.norm(got),V.norm(t); sc=difflib.SequenceMatcher(None,g,w).ratio()-(.3 if len(g)>1.25*len(w)+2 else 0); n=f"{V.key(b,t)}_{tag}"
    sf.write(C+n+".wav",x,SR); json.dump(dict(b=b,t=t,sc=sc,f0=float(np.median(f)) if len(f) else 0,d=len(x)/SR,got=got),open(C+n+".json","w")); print(f"{sc:.2f} {np.median(f):.0f}Hz {tag} {b} | {t} | {got}",flush=True); return sc
if sys.argv[1] in "AB":
    import torch; torch.set_num_threads(2)
    from faster_whisper import WhisperModel
    asr=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
    if sys.argv[1]=="A":
        from chatterbox.vc import ChatterboxVC; m=ChatterboxVC.from_pretrained("cpu")
        for b,t in L:
            for sd in (1,2): torch.manual_seed(sd); rep(f"A{sd}",b,t,V.trim(m.generate(V.path(b,t),target_voice_path=ref(b)).squeeze(0).numpy()))
    else:
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS; m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
        for b,t in L:
            for sd in (5,18,31):
                torch.manual_seed(sd)
                if rep(f"B{sd}",b,t,V.trim(m.generate(t,language_id="tr",audio_prompt_path=ref(b),exaggeration=.7,cfg_weight=.4,temperature=.7).squeeze(0).numpy()))>.95: break
elif sys.argv[1]=="pick":
    import subprocess
    O=H+"/audio/v2/"; os.makedirs(O,exist_ok=True); T=dict(dz=(235,300),el=(290,370),an=(200,265)); TEMPO=dict(dz=1.12,el=1.12,an=1.12,tk=1.08)
    for b,t in dict.fromkeys((l[0],l[2]) for s in M.SCENES for l in s["lines"]):
        if b in D:
            c=[(json.load(open(j)),j[:-4]+"wav") for j in glob.glob(f"{C}{V.key(b,t)}_*.json")]; lo,hi=T[b]
            def val(q):
                d=q[0]; off=max(0,lo-d["f0"],d["f0"]-hi)/100; return min(d["sc"],.97)*3-off*.25+(.12 if "_B" in q[1] else 0)-(.6 if not 5<len(V.norm(t))/d["d"]<22 else 0)
            d,w=max(c,key=val); p=min(1.18,max(.82,min(hi,max(lo,d["f0"]))/max(d["f0"],1)))
            print(f'{d["sc"]:.2f} {d["f0"]:.0f}→{d["f0"]*p:.0f}Hz {len(V.norm(t))/d["d"]*TEMPO[b]:.0f}cps {w[-6:-4]} {b} | {t} | {d["got"]}')
        else: w,p=V.path(b,t),1
        subprocess.run(["ffmpeg","-y","-v","error","-i",w,"-af",f"rubberband=pitch={p:.3f}:tempo={TEMPO[b]}:formant=shifted,highpass=f=80,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80","-ar",str(SR),"/tmp/_v2.wav"],check=True)
        x=sf.read("/tmp/_v2.wav")[0]; x=x*.09/(np.sqrt(np.mean(x**2))+1e-9); x/=max(1,np.abs(x).max()/.96); sf.write(f"{O}{V.key(b,t)}.wav",x,SR)
