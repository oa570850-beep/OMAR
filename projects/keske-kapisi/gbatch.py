"""Reels 2 + uzun bölüm sesleri: karakter başına az sayıda istek.
python gbatch.py gen [toplu..]   |   split <toplu..>  (faster-whisper ile hizalar → ses_final/)"""
import sys,os,difflib,subprocess,numpy as np,soundfile as sf,voice as V,gvoice as G
import script_short2 as B,script_long as L
D={}
for M in(B,L):
    for s in M.SCENES:
        for l in s["lines"]:
            if not os.path.exists(f"{V.H}/ses_final/{V.key(l[0],l[2])}.wav") or "--all" in sys.argv: D.setdefault(l[0],{}).setdefault(l[2],l[3])
LITE,P31="gemini-3.8-flash-lite-tts","gemini-3.1-flash-tts-preview"
def half(b,i): q=list(D.get(b,{}).items()); h=(len(q)+1)//2; return q[:h] if i==0 else q[h:]
BT={"dz0":("dz",half("dz",0),LITE),"dz1":("dz",half("dz",1),LITE),"bb0":("bb",half("bb",0),LITE),"bb1":("bb",half("bb",1),LITE),"tk0":("tk",list(D.get("tk",{}).items()),LITE),"el0":("el",list(D.get("el",{}).items()),LITE)}
BT.update({b+"0":(b,list(D.get(b,{}).items()),P31) for b in("an","pt","og","cn")})
def save_plan():
    import json; p=G.RAW+"plan.json"
    if not os.path.exists(p): json.dump({k:[b,q,m] for k,(b,q,m) in BT.items()},open(p,"w"))
    return json.load(open(p))
def tight(x,keep=.17):
    n=int(.02*G.SR); e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x),n)]); o=[]; run=0
    for i,s in enumerate(e<.008):
        run=run+1 if s else 0
        if run<=int(keep/.02): o.append(x[i*n:(i+1)*n])
    return np.concatenate(o)
if __name__=="__main__":
    plan=save_plan(); names=[a for a in sys.argv[2:] if a in plan] or list(plan)
    if sys.argv[1]=="gen":
        import concurrent.futures as cf
        def one(k):
            b,q,m=plan[k]; p=f"{G.RAW}b_{k}.wav"
            if os.path.exists(p): return k,"var"
            G.MODEL=m; x=G.tts("\n\n[long pause]\n\n".join(f"[{G.TAG[e]}] {t}" for t,e in q),*G.VO[b]); sf.write(p,x,G.SR); return k,m,len(q),round(len(x)/G.SR,1)
        for m in(LITE,P31): # model değişkeni ortak: modeller sırayla
            with cf.ThreadPoolExecutor(3) as ex:
                for f in [ex.submit(one,k) for k in names if plan[k][2]==m]:
                    try: print(*f.result(),flush=True)
                    except Exception as e: print("HATA",str(e)[:500],flush=True)
    else:
        import librosa; from faster_whisper import WhisperModel
        w=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
        asr=lambda x:" ".join(q.text for q in w.transcribe(np.pad(librosa.resample(x.astype("float32"),orig_sr=G.SR,target_sr=16000),3000),language="tr",beam_size=2,condition_on_previous_text=False)[0])
        def packs(items): # [(ses,etiket)] → 26 sn'lik paketlerde kelime zamanlarıyla döküm: {etiket: metin}
            out={k:"" for _,k in items}; cur=[]; n=0
            def flush():
                if not cur: return
                y=np.concatenate([np.concatenate([a,np.zeros(int(.45*G.SR))]) for a,_ in cur]); t=0; sp=[]
                for a,k in cur: sp.append((t-.2,t+len(a)/G.SR+.25,k)); t+=len(a)/G.SR+.45
                for g in w.transcribe(librosa.resample(y.astype("float32"),orig_sr=G.SR,target_sr=16000),language="tr",beam_size=2,word_timestamps=True,condition_on_previous_text=False)[0]:
                    for q in g.words:
                        m=(q.start+q.end)/2; k=min(sp,key=lambda z:max(z[0]-m,m-z[1],0))[2]; out[k]+=q.word
            for a,k in items:
                if n+len(a)>26*G.SR: flush(); cur=[]; n=0
                cur.append((a,k)); n+=len(a)+int(.45*G.SR)
            flush(); return out
        R=lambda a,b:difflib.SequenceMatcher(None,a,b).ratio()
        for k in names:
            b,q,_=plan[k]; p=f"{G.RAW}b_{k}.wav"
            if not os.path.exists(p): print("YOK",k); continue
            x=sf.read(p)[0]; seg=[]
            for a,c in librosa.effects.split(x,top_db=38,frame_length=1200,hop_length=240):
                if seg and a-seg[-1][1]<.32*G.SR: seg[-1][1]=int(c)
                elif c-a>.06*G.SR: seg.append([int(a),int(c)])
            o=packs([(x[a:c],i) for i,(a,c) in enumerate(seg)]); tx=[V.norm(o[i]) for i in range(len(seg))]; W=[V.norm(t) for t,_ in q]; n,m=len(seg),len(W); best=[[(-9,None)]*(n+1) for _ in range(m+1)]
            for e in range(n+1): best[0][e]=(-.03*e,("s",0))
            for j in range(1,m+1):
                for e in range(1,n+1):
                    c=(best[j][e-1][0]-.03,("s",e-1))
                    for st in range(max(0,e-7),e):
                        v=best[j-1][st][0]+R("".join(tx[st:e]),W[j-1])
                        if v>c[0]: c=(v,("m",st))
                    if best[j-1][e][0]-.0>c[0]: c=(best[j-1][e][0],("x",e))
                    best[j][e]=c
            j,e=m,n; cut={}
            while j>0 and best[j][e][1]:
                o,st=best[j][e][1]
                if o=="m": cut[j-1]=(st,e); j-=1; e=st
                elif o=="s": e=st
                else: j-=1
            done=[]
            for i,(t,_) in enumerate(q):
                if i not in cut: print(f"0.00 {k} EKSİK | {t}",flush=True); continue
                s0,e0=cut[i]; y=tight(G.finish(x[max(0,seg[s0][0]-700):seg[e0-1][1]+1400],b)); tmp=f"/tmp/_{k}"
                sf.write(tmp+"a.wav",y,G.SR); subprocess.run(["ffmpeg","-y","-v","error","-i",tmp+"a.wav","-af",f"rubberband=tempo={1.06 if b=='tk' else 1.10}:formant=preserved,acompressor=threshold=-20dB:ratio=2:attack=5:release=80","-ar",str(G.SR),tmp+"b.wav"],check=True)
                y=G.finish(sf.read(tmp+"b.wav")[0],b); sf.write(f"{V.H}/ses_final/{V.key(b,t)}.wav",y,G.SR); done.append((y,t))
            o=packs(done)
            for y,t in done: print(f"{R(V.norm(o[t]),V.norm(t)):.2f} {k} {len(y)/G.SR:.1f}s {len(V.norm(t))/len(y)*G.SR:.0f}cps | {t} | {o[t]}",flush=True)
