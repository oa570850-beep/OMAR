"""Ücretsiz, yerel sesler: Chatterbox multilingual (MIT) + önceki bölümlerdeki karakter seslerimiz referans.
python freevoice.py <bölüm> <parça> <parça sayısı>  → audio/free/<hash>.wav + .json ; python freevoice.py <bölüm> pick → ses_final/"""
import sys,os,json,difflib,subprocess,warnings; warnings.filterwarnings("ignore")
import numpy as np,soundfile as sf,voice as V
H=V.H; O=H+"/audio/free/"; os.makedirs(O,exist_ok=True); SR=24000; ep=sys.argv[1]; M=__import__("script_"+ep)
def tight(x,keep=.26):
    n=int(.02*SR); e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x),n)]); o=[]; run=0; th=.05*np.percentile(e,95)
    for i,q in enumerate(e<th):
        run=run+1 if q else 0
        if run<=int(keep/.02): o.append(x[i*n:(i+1)*n])
    return np.concatenate(o)
REF=dict(kk='cn',ay='dz',cm='pt',dd='pt',nr='ps',rz='bb',hk='bb',mt='dz',zy='el',df='el'); PITCH=dict(kk=.93,ay=.95,cm=1.06,dd=.90,df=1.10,rz=.86,hk=.94,mt=1.10,zy=.96)   # anlatıcı ve Rıza Amca için temel ses; rz perdesi pick'te düşürülür
SOFT={"sad","worry"}; F=lambda b,t:f"{H}/ses_final/{V.key(b,t)}.wav"
def refs():
    """karakter başına 'canlı' ve 'yumuşak' ~10 sn referans; yalnız onaylanmış bölümlerden"""
    P={}
    for k in "short short2 short3 short4 long".split():
        for s in __import__("script_"+k).SCENES:
            for l in s["lines"]:
                if os.path.exists(F(l[0],l[2])): P.setdefault(l[0],{})[l[2]]=l[3]
    for b,d in P.items():
        q=[(t,e in SOFT,sf.info(F(b,t)).duration) for t,e in d.items()]
        for soft in(0,1):
            a=sorted([x for x in q if x[1]==soft],key=lambda x:-x[2]); r=sorted([x for x in q if x[1]!=soft],key=lambda x:-x[2]); use=[]; n=0
            for t,_,L in a+r:
                if n>9.5: break
                use.append(sf.read(F(b,t))[0]); use.append(np.zeros(int(.22*SR))); n+=L
            sf.write(f"{O}ref_{b}{soft}.wav",np.concatenate(use),SR)
L=list(dict.fromkeys((l[0],l[2],l[3]) for s in M.SCENES for l in s["lines"]))
EX=dict(angry=.85,happy=.75,shock=.9,sly=.6,neutral=.5,worry=.6,sad=.5)
if __name__=="__main__":
    if sys.argv[2]=="refs": refs(); sys.exit()
    if sys.argv[2]=="pick":
        for b,t,e in L:
            j=O+V.key(b,t)+".json"
            if not os.path.exists(j): print("YOK",b,t); continue
            d=json.load(open(j)); x=tight(sf.read(j[:-5]+".wav")[0]); sf.write("/tmp/_i.wav",x,SR); cps=len(V.norm(t))/(len(x)/SR); tgt=dict(sad=12.5,worry=13.5).get(e,14.5); r=min(1.18,max(1.0,tgt/cps))
            subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/_i.wav","-af",f"rubberband=tempo={r:.3f}:formant={f'shifted:pitch={PITCH[b]}' if b in PITCH else 'preserved'},highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=5:release=80","-ar",str(SR),"/tmp/_f.wav"],check=True)
            x=sf.read("/tmp/_f.wav")[0]; x=x*.09/(np.sqrt(np.mean(x**2))+1e-9); sf.write(F(b,t),x/max(1,np.abs(x).max()/.96),SR)
        sys.exit()
    k,n=int(sys.argv[2]),int(sys.argv[3]); import torch,librosa,time; torch.set_num_threads(2)
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS; from faster_whisper import WhisperModel
    m=ChatterboxMultilingualTTS.from_pretrained(device="cpu"); w=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
    emb=lambda x:m.ve.embeds_from_wavs([librosa.resample(x.astype("float32"),orig_sr=SR,target_sr=16000)],sample_rate=16000).mean(0)
    E={}; last=None
    todo=[q for i,q in enumerate(sorted(L,key=lambda q:(q[0],q[2] in SOFT))) if i%n==k]
    for b,t,e in todo:
        p=O+V.key(b,t)
        if os.path.exists(p+".json") or os.path.exists(F(b,t)): continue
        r=f"{O}ref_{REF.get(b,b)}{int(e in SOFT)}.wav"; best=None; t0=time.time()
        if r not in E: E[r]=emb(sf.read(r)[0])
        for a,sd in enumerate([int(q) for q in os.environ.get('SEEDS','7,21,40,63').split(',')]):
            torch.manual_seed(sd); x=m.generate(t,language_id="tr",audio_prompt_path=r if r!=last else None,exaggeration=EX[e] if b!='nr' else .5,cfg_weight=.45,temperature=.7).squeeze(0).numpy(); last=r; x=V.trim(x)
            got=" ".join(s.text for s in w.transcribe(librosa.resample(x.astype("float32"),orig_sr=SR,target_sr=16000),language="tr",beam_size=1,condition_on_previous_text=False)[0]); g,z=V.norm(got),V.norm(t); sc=difflib.SequenceMatcher(None,g,z).ratio(); c=len(z)/(len(x)/SR); q=emb(x); sim=float(np.dot(q,E[r])/np.linalg.norm(q)/np.linalg.norm(E[r]))
            v=min(sc,.97)*2+sim-(.6 if not 5.5<c<22 else 0)
            if best is None or v>best[0]: best=(v,x,sc,sim,c,got)
            if sc>float(os.environ.get('OK','.93')) and sim>.76 and 6<c<21 and len(g)<len(z)+2 or 'OK' not in os.environ and a>=2 and best[2]>.85: break
        v,x,sc,sim,c,got=best; sf.write(p+".wav",x,SR); json.dump(dict(sc=sc,sim=sim,cps=c,got=got,b=b,t=t),open(p+".json","w")); print(f"{sc:.2f} sim{sim:.2f} {c:.0f}cps x{a+1} {time.time()-t0:.0f}s {b} | {t} | {got.strip()}",flush=True)
