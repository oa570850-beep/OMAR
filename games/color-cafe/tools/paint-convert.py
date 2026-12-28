# صورة ملوّنة -> خطوط + ألوان مسطّحة + صورة نهائية
import sys,numpy as np,cv2
from scipy import ndimage as nd
cv2.setNumThreads(1)
W,H=1200,1400
def conv(src,name,K=26,mn=460,th=17):
    im=cv2.imread(src); h,w=im.shape[:2]; cw=int(min(w,h*W/H)); ch=int(min(h,w*H/W)); x=(w-cw)//2; im=im[:ch,x:x+cw]
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    s=cv2.pyrMeanShiftFiltering(cv2.bilateralFilter(im,9,40,9),10,18)
    lab=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    # الحبر: داكن ورفيع مقارنة بما حوله
    bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
    ink=((bh>38)&(g<120))|(g<34)&(bh>12)
    ink=cv2.morphologyEx(ink.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))>0
    a,n=nd.label(ink); sz=np.bincount(a.ravel()); ink&=sz[a]>30
    P=lab[~ink]; P=P[np.random.RandomState(0).choice(len(P),40000)]
    _,_,C=cv2.kmeans(P*[.8,1.15,1.15]if 0 else P,K,None,(3,30,.5),2,cv2.KMEANS_PP_CENTERS)
    flat=lab.reshape(-1,3); q=np.empty(W*H,np.int32)
    for i in range(0,W*H,200000): q[i:i+200000]=((flat[i:i+200000,None]-C[None])**2).sum(2).argmin(1)
    q=cv2.medianBlur(q.reshape(H,W).astype(np.uint8),9).astype(np.int32)
    # مساحات متصلة، والصغيرة تذوب في جارتها
    L=np.zeros((H,W),np.int32); n=0
    for k in range(K):
        a,m=nd.label((q==k)&~ink); L[a>0]=a[a>0]+n; n+=m
    sz=np.bincount(L.ravel(),minlength=n+1); keep=sz>=mn; keep[0]=False
    # مساحة عرضها أقل من أصبع تذوب أيضا
    d=cv2.distanceTransform((L>0).astype(np.uint8),cv2.DIST_L2,3)
    e=np.zeros((H,W),bool); e[:,1:]|=L[:,1:]!=L[:,:-1]; e[1:]|=L[1:]!=L[:-1]
    d=cv2.distanceTransform((~e).astype(np.uint8),cv2.DIST_L2,3); mx=nd.maximum(d,L,np.arange(n+1)); keep&=mx>=6.5
    M=np.where(keep[L],L,0)
    # التمدد لا يعبر الحبر أولا، ثم يملأ ما تحته
    hole=(M==0)&~ink
    for _ in range(2):
        cost=nd.distance_transform_edt(M==0,return_indices=True)[1]; near=M[cost[0],cost[1]]; M=np.where(hole,near,M); break
    idx=nd.distance_transform_edt(M==0,return_indices=True)[1]; F=M[idx[0],idx[1]]
    # دمج الجيران المتقاربين في اللون (تدرّج السماء، ظل الخد)
    ids=np.unique(F); F=np.searchsorted(ids,F); m=len(ids); cnt=np.bincount(F.ravel(),minlength=m).astype(float)
    ok=~ink; c2=np.bincount(F[ok],minlength=m)+1e-6; mu=np.stack([np.bincount(F[ok],lab[...,k][ok],minlength=m)/c2 for k in range(3)],1)
    E={}
    for A,B,I in ((F[:,1:],F[:,:-1],ink[:,1:]|ink[:,:-1]),(F[1:],F[:-1],ink[1:]|ink[:-1])):
        z=A!=B; p=np.stack([np.minimum(A[z],B[z]),np.maximum(A[z],B[z])],1); key=p[:,0]*m+p[:,1]
        u,iv=np.unique(key,return_inverse=True); t=np.bincount(iv); o=np.bincount(iv,~I[z])
        for k,tt,oo in zip(u,t,o): e=E.setdefault((k//m,k%m),[0,0]); e[0]+=tt; e[1]+=oo
    nb=[dict() for _ in range(m)]
    for (i,j),(t,o) in E.items(): nb[i][j]=nb[j][i]=[t,o]
    par=np.arange(m); import heapq
    dist=lambda i,j: float(np.sqrt((((mu[i]-mu[j])*[.75,1.2,1.2])**2).sum()))
    hp=[(dist(i,j),i,j) for i in range(m) for j in nb[i] if i<j]; heapq.heapify(hp); dead=np.zeros(m,bool)
    while hp:
        d0,i,j=heapq.heappop(hp)
        if d0>th: break
        if dead[i] or dead[j] or j not in nb[i] or abs(dist(i,j)-d0)>1e-6: continue
        t,o=nb[i][j]
        if o<.35*t or o<14: continue   # يفصل بينهما حبر
        w=cnt[i]+cnt[j]; mu[i]=(mu[i]*cnt[i]+mu[j]*cnt[j])/w; cnt[i]=w; dead[j]=True; par[j]=i; del nb[i][j]
        for k,v in nb[j].items():
            if k==i: continue
            del nb[k][j]; e=nb[i].get(k); v=[v[0]+(e[0] if e else 0),v[1]+(e[1] if e else 0)]; nb[i][k]=nb[k][i]=v
        for k in nb[i]: heapq.heappush(hp,(dist(i,k),i,k))
    for i in range(m):
        r=i
        while par[r]!=r: r=par[r]
        par[i]=r
    F=par[F]
    F=cv2.medianBlur(np.searchsorted(np.unique(F),F).astype(np.uint16) ,5).astype(np.int32) if 1 else F
    b=np.zeros((H,W),np.uint8); b[:,1:]|=(F[:,1:]!=F[:,:-1]).astype(np.uint8); b[1:]|=(F[1:]!=F[:-1]).astype(np.uint8)
    b=cv2.dilate(b,np.ones((3,3),np.uint8)); line=np.maximum(ink.astype(np.uint8),b)*255
    line=cv2.GaussianBlur(line,(0,0),1.0); line=np.clip((line.astype(np.float32)-70)*1.9,0,255).astype(np.uint8)
    # أرقام اللوحة: تجميع ألوان المساحات في لوحة ألوان محدودة
    R=np.unique(F); mu2=np.array([[lab[...,k][(F==r)&ok].mean() if ((F==r)&ok).any() else 0 for k in range(3)] for r in R],np.float32); wt=np.bincount(F.ravel())[R]
    cl=[[mu2[i]*wt[i],float(wt[i]),[i]] for i in range(len(R))]
    ce=lambda c:c[0]/c[1]
    while len(cl)>1:
        X=np.array([ce(c) for c in cl]); D=np.sqrt((((X[:,None]-X[None])*[.8,1.2,1.2])**2).sum(2)); np.fill_diagonal(D,1e9); i,j=np.unravel_index(D.argmin(),D.shape)
        if D[i,j]>11 and len(cl)<=24: break
        cl[i]=[cl[i][0]+cl[j][0],cl[i][1]+cl[j][1],cl[i][2]+cl[j][2]]; cl.pop(j)
    pal=np.zeros((F.max()+1,3),np.uint8)
    for c in cl:
        v=cv2.cvtColor(ce(c).reshape(1,1,3).clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)[0,0]
        for i in c[2]: pal[R[i]]=v
    fl=pal[F]; ids=R
    print(name,"regions",len(ids),"colors",len(cl))
    return im,line,fl
import sys,os,cv2,numpy as np
from PIL import Image
D=os.path.join(os.path.dirname(__file__),"..","paint","")
for a in sys.argv[1:]:  # مسار الصورة
    im,line,fl=conv(a,a)
    Image.fromarray(im[...,::-1]).save(D+os.path.basename(a)[:-4]+"-c.webp",quality=80,method=6)
    L=Image.fromarray(255-line); L.save(D+os.path.basename(a)[:-4]+"-l.webp",quality=70,method=6)
    L.resize((360,420),Image.LANCZOS).save(D+os.path.basename(a)[:-4]+"-t.webp",quality=70,method=6)
    Image.fromarray(fl[...,::-1]).quantize(64,dither=0).save(D+os.path.basename(a)[:-4]+"-f.png",optimize=True)
