"""Fazla kelimeleri keser, iç sessizlikleri kısaltır, tempoyu artırır → ses_final/ (depoda saklanan son sesler)."""
import subprocess,numpy as np,soundfile as sf,voice as V,gvoice as G,script_short as M
CUT={("dz","Ablamın hayatı çok kolay! Keşke onun yerinde olsam!"):(0,3.25),("tk","Duydum! Keşke Kapısı açıldı."):(20.62,23.1),("tk","Tek kural: Gün batımına kadar sen osun, o da sen."):(25.12,29.3),("tk","Dürüstlük! İşte dönüş bileti."):(31.36,33.7),("an","Elif! Bulaşıklar, çamaşırlar, sonra da Deniz'in ödevi!"):(0,5.05)}
def tight(x,keep=.17):
    n=int(.02*G.SR); e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x),n)]); q=e<.008; o=[]; run=0; m=int(keep/.02)
    for i,s in enumerate(q):
        run=run+1 if s else 0
        if run<=m: o.append(x[i*n:(i+1)*n])
    return np.concatenate(o)
for b,t in dict.fromkeys((l[0],l[2]) for s in M.SCENES for l in s["lines"]):
    k=V.key(b,t)+".wav"
    if (b,t) in CUT: a,c=CUT[b,t]; x=sf.read(f"{G.RAW}short_{b}.wav")[0][int(a*G.SR):int(c*G.SR)]
    else: x=sf.read(V.H+"/audio/v2/"+k)[0]
    x=tight(G.finish(x,b)); sf.write("/tmp/_g.wav",x,G.SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/_g.wav","-af",f"rubberband=tempo={1.06 if b=='tk' else 1.10}:formant=preserved,acompressor=threshold=-20dB:ratio=2:attack=5:release=80","-ar",str(G.SR),"/tmp/_h.wav"],check=True)
    x=G.finish(sf.read("/tmp/_h.wav")[0],b); sf.write(V.H+"/ses_final/"+k,x,G.SR); print(f"{len(x)/G.SR:.1f}s {len(V.norm(t))/len(x)*G.SR:.0f}cps {b} {t}")
