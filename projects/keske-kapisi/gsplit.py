"""Karakter dosyasını sessizlikten böler, faster-whisper ile satırlara eşler → audio/v2.  python gsplit.py short"""
import sys,os,json,difflib,numpy as np,soundfile as sf,librosa,voice as V,gvoice as G
from faster_whisper import WhisperModel
ep=sys.argv[1]; M=__import__("script_"+ep); O=V.H+"/audio/v2/"; os.makedirs(O,exist_ok=True); m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2); by={}
for s in M.SCENES:
    for l in s["lines"]:
        if l[2] not in by.setdefault(l[0],[]): by[l[0]].append(l[2])
asr=lambda x:" ".join(q.text for q in m.transcribe(librosa.resample(x.astype("float32"),orig_sr=G.SR,target_sr=16000),language="tr",beam_size=2,condition_on_previous_text=False)[0])
for b,T in by.items():
    if len(sys.argv)>2 and b not in sys.argv[2:]: continue
    p=f"{G.RAW}{ep}_{b}.wav"
    if not os.path.exists(p): print("YOK",b); continue
    x=sf.read(p)[0]; iv=librosa.effects.split(x,top_db=36,frame_length=1200,hop_length=240); seg=[]
    for a,c in iv:
        if seg and a-seg[-1][1]<.16*G.SR: seg[-1][1]=c
        elif c-a>.05*G.SR: seg.append([a,c])
    tx=[V.norm(asr(np.pad(x[a:c],4000))) for a,c in seg]; n,k=len(seg),len(T); W=[V.norm(t) for t in T]; best={(0,0):(0,None)}
    for j in range(1,k+1): # ardışık parçaları satırlara en iyi eşleyen bölme
        for e in range(j,n+1):
            for st in range(j-1,e):
                if (j-1,st) in best:
                    sc=best[(j-1,st)][0]+difflib.SequenceMatcher(None,"".join(tx[st:e]),W[j-1]).ratio()
                    if (j,e) not in best or sc>best[(j,e)][0]: best[(j,e)]=(sc,st)
    if (k,n) not in best: print("BÖLÜNEMEDİ",b,n,k,tx); continue
    e=n; cut=[]
    for j in range(k,0,-1): st=best[(j,e)][1]; cut.append((st,e)); e=st
    for t,(s0,e0) in zip(T,cut[::-1]):
        y=x[max(0,seg[s0][0]-700):seg[e0-1][1]+1400]; got=asr(np.pad(y,4000)); f,_,_=librosa.pyin(y,fmin=70,fmax=650,sr=G.SR,hop_length=480); sf.write(O+V.key(b,t)+".wav",G.finish(y,b),G.SR)
        print(f"{difflib.SequenceMatcher(None,V.norm(got),V.norm(t)).ratio():.2f} {np.nanmedian(f):.0f}Hz {len(y)/G.SR:.1f}s {len(V.norm(t))/len(y)*G.SR:.0f}cps {b} | {t} | {got}",flush=True)
