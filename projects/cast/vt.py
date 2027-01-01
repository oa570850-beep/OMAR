"""vt.warp: يغيّر الطبقة والرنين كلًّا على حدة (WORLD)"""
import numpy as np,pyworld as pw
def warp(x,sr,pit,fo,rng=1.0,bre=0.0):
    x=x.astype(np.float64); f,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=500); sp=pw.cheaptrick(x,f,t,sr); ap=pw.d4c(x,f,t,sr); m=np.median(f[f>0]); g=np.where(f>0,m*pit*np.exp(rng*np.log(np.maximum(f,1)/m)),0); n=sp.shape[1]; q=np.arange(n)/fo
    S=np.array([np.interp(q,np.arange(n),a) for a in np.log(sp)]); A=np.clip(np.array([np.interp(q,np.arange(n),a) for a in ap])+bre,0,1); return pw.synthesize(g,np.exp(S).copy(order="C"),A.copy(order="C"),sr)
