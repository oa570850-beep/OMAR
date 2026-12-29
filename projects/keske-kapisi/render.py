"""Kullanım: python render.py long|short timeline | still <sn..> | part <k> <n> | audio | join"""
import sys, json, os, subprocess, re
from inserts import *
import soundfile as sf
import voice as V
kind=sys.argv[1]; M=__import__("script_"+kind); LONG=kind.startswith("long")
W,H=(1920,1080) if LONG else (1080,1920); FPS=24; SR=48000; OUT=f"{H0}/build_{kind}"; os.makedirs(OUT,exist_ok=True)
def VOK(b,t):
    q=f"{H0}/ses_final/{V.key(b,t)}.wav"; return q if os.path.exists(q) else V.path(b,t)
def timeline():
    T=[]; t=0; ch=0
    def add(d,**k):
        nonlocal t; T.append(dict(t0=t,t1=t+d,**k)); t+=d
    for si,s in enumerate(M.SCENES):
        if s.get("ch"):
            ch+=1
            if si: add(1.9,kind="chapter",n=ch,name=s["ch"])
        for li,l in enumerate(s["lines"]):
            p=VOK(l[0],l[2]); d=sf.info(p).duration if os.path.exists(p) else len(l[2])*.075+.4
            ex=l[5] if len(l)>5 else {}
            pre=(.55 if li==0 and LONG else .14 if li else .08); post=.20 if LONG else .10
            if ex.get("vanish"): post=1.8
            if LONG and l[4].startswith("I:"): post+=.45
            if LONG and l[3]=="sad": post+=.30
            if li==len(s["lines"])-1 and LONG and not ex.get("flash"): post+=.45
            if s.get("end") and li==len(s["lines"])-1: post=1.6 if LONG else .8
            add(pre+d+post,kind="line",s=si,l=li,v0=t+pre,v1=t+pre+d,**ex)
            if ex.get("flash"): add(2.1 if getattr(M,"SWAP","")=="loop" else 2.8 if hasattr(M,"SWAP") else 2.0 if LONG else 1.15,kind="swap",s=si)
        if LONG and si==0: add(2.6,kind="title")
    return T
def load(): return json.load(open(f"{OUT}/timeline.json"))
ENV={}
def env(b,t):
    k=(b,t)
    if k not in ENV:
        p=VOK(b,t)
        if not os.path.exists(p): ENV[k]=np.abs(np.sin(np.arange(200)*1.3))
        else:
            x,sr=sf.read(p); n=sr//FPS; e=np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0,len(x),n)]); ENV[k]=np.clip(e/(np.percentile(e,92)+1e-6),0,1)
    return ENV[k]
def seg(l,it):
    """uzun repliklerde konuşanın yüzünden dinleyenin tepkisine kes"""
    return it["v1"]-it["v0"]>3.3 and l[4]=="C" and l[0]!="nr" and not(len(l)>5 and "f" in l[5])
def doorx(s): return 1250 if s["loc"]=="hall" else s.get("door",1560)
def cam_for(s,l,t,it,li):
    cast=s["cast"]; m=l[4]; who=(l[5] if len(l)>5 else {}).get("f",l[0]); f=1 if LONG else 1.0
    vis=[k for k in cast if li>=s.get("late",{}).get(k,0)]
    def face(w,z):
        if w=="tk": return doorx(s)+0,GY-KN+30,(3.1 if LONG else 3.3)
        x,d=cast[w]; return x+d*30,head_y(w)+(70 if LONG else 90),z
    if m=="C":
        z=(1.95 if CH[who][0]<180 else 1.72) if who!="tk" else 0
        if not LONG: z=2.55 if who!="tk" else 0
        react=[k for k in vis if k!=who]
        if seg(l,it) and t>it["v0"]+(it["v1"]-it["v0"])*.62 and react: 
            prev=[q[0] for q in s["lines"][:li] if q[0] in react]; return face(prev[-1] if prev else react[0],z or 1.9)
        return face(who,z)
    xs=[cast[k][0] for k in vis]; dr=s["loc"]=="hall" or "door" in s
    top=min([GY-(CH[k][0]+CH[k][1]+2*CH[k][4])-75 for k in vis]+([205] if s["loc"]=="hall" else []))-(95 if s.get("hat") else 0)
    if m=="M":
        who2=[q[0] for q in s["lines"][max(0,li-3):li+1]][::-1]; pair=[]
        for q in who2:
            if q in cast and q not in pair: pair.append(q)
        for q in vis:
            if q not in pair: pair.append(q)
        if it.get("os"): return 895,600,1.9
        px=[cast[q][0] for q in pair[:2]]; span=max(px)-min(px)+430
        z=min(1.55,1920/span); return sum(px)/len(px),top+540/z if LONG else 600,z if LONG else 2.0
    if dr: xs=xs+[doorx(s)]
    span=max(xs)-min(xs)+620; z=max(1.0,min(1.4,1920/span)) if LONG else 1.78
    return (min(xs)+max(xs))/2,top+540/z if LONG else 540,z
def solma(S,it,t):
    g=S.get("gray",0); b=S.get("bloom")
    if b is not None and it["l"]>=b: g*=1-ease((t-next(x for x in load_() if x.get("s")==it["s"] and x.get("l")==b)["v0"])/1.2)
    return g
_T=[]
def load_():
    if not _T: _T.extend(load())
    return _T
def world(c,s,l,li,it,t):
    m=l[4]; tk=l[0]=="tk"
    if m=="I:doorfar": cx,cy,z=doorx(s)-60,GY-KN+100,1.15+.5*ease((t-it["t0"])/(it["t1"]-it["t0"]))
    elif m=="I:tokmak": cx,cy,z=960,GY-KN+30,3.2
    else: cx,cy,z=cam_for(s,l,t,it,li)
    p=(t-it["t0"])/(it["t1"]-it["t0"]); z*=1+.045*p+.022*math.exp(-8*(t-it["t0"]))
    if l[3]=="angry" and it["v0"]<t<it["v1"]: a=5*mouth_at(l,it,t); cx+=math.sin(t*61)*a; cy+=math.cos(t*53)*a
    hw,hh=W/2/z,H/2/z; cx=min(max(cx,hw),1920-hw); cy=min(max(cy,hh),1080-hh)
    c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-cx,-cy)
    c.save(); c.scale(.5,.5); c.set_source_surface(background(s["loc"],0 if z<1.62 or (z<1.9 and not LONG) else 7)); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore(); g=solma(s,it,t)
    if g>.01: solgun(c,g)
    if s.get("bloom") is not None and li>=s["bloom"]: # renkler kapıdan geri döner
        a=1-g/s["gray"]; X=s.get("bx",doorx(s)); n=16; pop=1+.35*math.exp(-1.2*max(0,t-it["t0"])) if li==s["bloom"] else 1
        c.save();
        for j in range(n):
            b=TAU*j/n+t*.10; c.move_to(X,GY-330); c.line_to(X+1700*math.cos(b-.10),GY-330+1700*math.sin(b-.10)); c.line_to(X+1700*math.cos(b+.10),GY-330+1700*math.sin(b+.10)); c.close_path()
        q=cairo.RadialGradient(X,GY-330,120,X,GY-330,1500); q.add_color_stop_rgba(0,1,.80,.25,.85*a); q.add_color_stop_rgba(1,1,.42,.30,.10*a); c.set_source(q); c.fill(); glow(c,X,GY-330,900*pop,(1,.60,.18),.70*a); c.restore()
    dr=s["loc"]=="hall" or "door" in s or m=="I:tokmak"
    if dr:
        van=ease((t-it["v1"]-.3)/1.0) if it.get("vanish") else 0
        door(c,960 if m=="I:tokmak" else doorx(s),t=t,mouth=mouth_at(l,it,t) if tk else 0,emo=l[3] if tk else "neutral",vanish=van)
    if s.get("gk"): altin(Pen(c,6),*s["gk"],.30,t)   # gizli altın anahtar
    HAT[0]=bool(s.get("hat"))
    if m!="I:tokmak" and not (m=="I:doorfar"):
        spx=doorx(s) if tk else s["cast"].get(l[0],(960,1))[0]
        for i,(w,(x,d)) in enumerate(sorted(s["cast"].items(),key=lambda q:-CH[q[0]][0])):
            late=s.get("late",{}).get(w,0); walk=0
            if li<late: continue
            if late and li==late:
                u=ease((t-it["t0"])/.9); walk=u<1; x=x+(1-u)*(700 if x>960 else -700)
            if s.get("run") and li==1 and w in("bb","dz"): u=ease((t-it["t0"])/1.1); walk=u<1; x+=(1-u)*(-620 if w=="bb" else 620)
            sp=w==l[0]; soul=w; emo="neutral"
            for q in s["lines"][:li+1]:
                if q[0]==w: soul,emo=q[1],q[3]
            if soul==w:
                for q in s["lines"]:
                    if q[0]==w: soul=q[1] if q[1]!=w and not any(r[0]==w and r[1]==w for r in s["lines"][:li+1]) and not any(r[0]==w and r[1]==w for r in s["lines"]) else soul; 
            if not sp:
                emo={"angry":"worry","shock":"shock" if i%2 else "worry","sad":"sad","happy":"happy","sly":"neutral","worry":"neutral","neutral":emo if emo in("sad","worry") else "neutral"}[l[3]]
                if (spx-x)*d<0 and (tk or m!="M"): d=-d
            if it.get("f")==w: emo=l[3]; d=s["cast"][w][1]
            mv=mouth_at(l,it,t) if sp else 0
            if it.get("os") and w=="hk": continue
            on=it["v0"]-.12 if sp else it["v0"]+.18+.08*i; dt=t-on; A=dict(shock=.075,happy=.055,angry=.06,sad=.012,worry=.03).get(emo,.035)*(1 if sp else .6)
            k=-A*.6*math.sin(max(0,dt)/.12*math.pi) if sp and 0<dt<.12 else boing(dt-(.12 if sp else 0),A); hop=30*math.sin(min(1,(dt-.12)/.26)*math.pi) if emo=="shock" and sp and .12<dt<.38 else 0
            if w=="rz": cap=[n for n,q in enumerate(s["lines"]) if q[2].endswith("şapkam!")]; KASKET[0]=0 if not cap or li<cap[0] else 1 if li>cap[0] else max(0,min(1,(t-it["v1"]+1.0)/1.05))
            c.save(); c.translate(x,GY-hop); c.scale(1-.7*k,1+k); c.translate(-x,-GY)
            character(c,w,x,d=d,t=t,mouth=mv,emo=emo,soul=soul,talk=sp and it["v0"]<t<it["v1"] and not it.get("think"),walk=walk,seed=sum(map(ord,w)),look=0 if sp else .5); c.restore()
        if 0<KASKET[0]<1 and "rz" in s["cast"]: # rüzgâr
            for j in range(7): X=s["cast"]["rz"][0]-520+(t*1500+j*233)%1300; Y=head_y("rz")-150+j*52; Pen(c,5).line([(X,Y),(X+110,Y-7),(X+210,Y+3)],lw=6,col=(1,1,1,.55*math.sin(KASKET[0]*math.pi)))
        if isinstance(s.get("table"),str): onmasa(c,Pen(c,5),s["table"],t)
        elif s.get("table"): tabletop(c,Pen(c,5)); simit(Pen(c,4),860,858,.42)
    if s["loc"]=="parti" or s.get("bloom") is not None and li>=s["bloom"]: konfeti(c,t)
    c.restore()
    if it.get("os"): babaomuz(c,W,H,t)
def mouth_at(l,it,t):
    if it.get("think"): return 0
    e=env(l[0],l[2]); i=int((math.floor(t*12)/12+.02-it["v0"])*FPS); return float(e[i]) if 0<=i<len(e) and t<it["v1"] else 0
def chunks(s,n):
    w=s.split(); o=[]; cur=[]
    for x in w:
        cur.append(x)
        if len(cur)>=n or (x[-1] in ".!?," and len(cur)>1) or x[-1] in ".!?": o.append(" ".join(cur)); cur=[]
    if cur: o.append(" ".join(cur))
    return o
def caption(c,l,it,t):
    if not it["v0"]-.05<=t<=it["v1"]+.12: return
    ch=chunks(l[2],6 if LONG else 3); tot=sum(len(x)+2 for x in ch); u=(t-it["v0"])/(it["v1"]-it["v0"]); a=0
    for x in ch:
        b=a+(len(x)+2)/tot
        if u<b or x is ch[-1]: break
        a=b
    dt=(u-a)*(it["v1"]-it["v0"]); k=1+.10*max(0,1-dt/.10) if dt>=0 else 1; col=SOUL[l[1]]; nm=NAME[l[1]]+(f"  ({BED_OF[l[0]+l[1]]} bedeninde)" if l[0]!=l[1] else "")
    if not LONG: x=x.replace("i","İ").upper()
    size=66 if LONG else 92; y=H-92 if LONG else 1350 if l[4]=="M" else 1270
    th=it.get("think"); c.save(); c.translate(W/2,y); wd=text(c,-9999,0,x,size,(1,1,1),"Baloo",stroke=9,q=1); k*=min(1,(W-(170 if th else 70))/wd); c.scale(k,k)
    if th: # düşünce bulutu
        p=Pen(c,7); n=max(3,int(wd/110)); q=math.floor(t*6)
        for a,f in((0,None),(1,1)):
            for i in range(n+1):
                for sg in(-1,1): X=-wd/2+wd*i/n; r=58+7*math.sin(i*2.1+sg+q); p.ell(X,sg*26,r+12,r,fill=(1,1,1,1),lw=9 if not a else 0)
        for X,Y,r in((70,-128,20),(100,-176,13),(120,-216,8)): p.ell(X,Y,r,r,fill=(1,1,1,1),lw=6)
        text(c,0,0,x,size,(.30,.16,.62),"Baloo")
    else: text(c,0,0,x,size,(1,1,1),"Baloo",stroke=9 if LONG else 12); c.restore()
    nm=nm.replace("i","İ").upper() if l[0]!=l[1] else nm
    if th or not nm: return
    p=Pen(c,5); tw=_txt(nm,72,INK,"Baloo",0,INK).get_width()/2; yy=y-70 if LONG else y-98; p.rr(W/2-tw/2-22,yy-25,tw+44,50,25,fill=(*col,1),lw=5); text(c,W/2,yy,nm,36,INK,"Baloo")
from engine import _txt
BED_OF=dict(bbdz="babasının",dzbb="oğlunun",eldz="ablasının",dzel="kardeşinin")
def frame(T,t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); it=next((x for x in T if x["t0"]<=t<x["t1"]),T[-1]); p=(t-it["t0"])/(it["t1"]-it["t0"]); cap=None
    if it["kind"]=="title": title(c,W,H,t,p)
    elif it["kind"]=="chapter": chapter(c,W,H,t,p,it["n"],it["name"])
    elif it["kind"]=="swap" and getattr(M,"SWAP","")=="loop": loopback(c,W,H,t,p,M.SCENES[it["s"]]["day"],M.SCENES[it["s"]+1]["day"])
    elif it["kind"]=="swap" and hasattr(M,"SWAP"): forget(c,W,H,t,p,back=it["s"]>5)
    elif it["kind"]=="swap": swap(c,W,H,t,p,*getattr(M,"PAIR",("bb","dz") if LONG else ("el","dz")))
    else:
        S=M.SCENES[it["s"]]; l=S["lines"][it["l"]]; cap=l
        if l[4].startswith("I:") and l[4] not in("I:doorfar","I:tokmak"): k=1+.09*math.exp(-9*(t-it["t0"])); c.save(); c.translate(W/2,H/2); c.scale(k,k); c.translate(-W/2,-H/2); insert(c,W,H,l[4][2:],t,p); c.restore()
        else: world(c,S,l,it["l"],it,t)
        HAT[0]=False; g=solma(S,it,t)*(.40 if l[4].startswith("I:") and l[4] not in("I:doorfar","I:tokmak") else 0)
        if g>.01: renksiz(c,W,H,g)
    c.set_source_surface(vignette(W,H)); c.paint()
    if cap and S.get("day"): f0=next(x for x in T if x.get("s")==it["s"])["t0"]; gunkutu(c,W,S["day"],S.get("let",""),t,t-f0)
    if cap:
        if S.get("end") and it["l"]==len(S["lines"])-1 or (not LONG and it is T[-1]): subscribe(c,W,H,t)
        caption(c,cap,it,t)
        if it.get("flash"): 
            f=ease((t-it["v1"])/(it["t1"]-it["v1"])); c.set_source_rgba(1,.95,.75,f); c.paint()
    dt=t-it["t0"]
    if it["kind"]=="swap" or (it["l"]==0 if "l" in it else 0):
        if dt<.3 and T.index(it) and T[T.index(it)-1]["kind"]=="swap" or it["kind"]=="swap" and dt<.25: c.set_source_rgba(1,.95,.75,1-dt/.3); c.paint()
    if t>T[-1]["t1"]-.5: c.set_source_rgba(0,0,0,ease((t-T[-1]["t1"]+.5)/.5)); c.paint()
    s.flush(); return s
SFX=f"{H0}/../daily-common/sfx_lib/"
BED=dict(yatak=("amb_birds",.06),parti=("hushed_crowd",.05),parti2=("amb_wind",.04),oda=("amb_wind",.05),hall=("amb_night",.10),kitchen=("amb_birds",.07),street=("car_idle",.03),roof=("amb_wind",.09),school=("hushed_crowd",.05),office=("rotary_dial",.0),salon=("amb_birds",.03))
INS=dict(povsinif=("heartbeat",.5),sifir=("impact",.45),ikikutu=("latch",.45),defter=("scroll",.3),defter2=("paper",.4),dolap=("creak",.35),nermin=("paper",.45),notkutu=("sparkle",.4),simitkutu=("pop",.45),ayna=("sparkle",.45),ayna2=("glass_clink",.55),ayna3=("glass_clink",.5),yuz=("tada",.35),brokoli=("pop",.5),camel=("tension",.22),ikisi=("heartbeat",.5),anahtar=("keys",.45),yarim=("impact",.4),m1=("latch",.45),m2=("latch",.45),m3=("latch",.45),telefon=("pop",.45),harita=("paper",.45),teneke=("impact",.35),tenekeic=("latch",.45),elsol=("tension",.22),ayaksol=("stinger",.28),duduk=("crowd_cheer",.22),gunbat=("alarm_bell",.22),mektupk=("paper",.45),mektupk2=("heartbeat",.35),kucak=("sparkle",.5),kalp=("heartbeat",.5),duvar=("sparkle",.4),knock=("impact",.45),geldiler=("paper",.45),bell=("ringtone",.4),tea2=("glass_clink",.5),bros=("tension",.18),dial=("rotary_dial",.5),call=("ringtone",.16),cemal=("creak",.4),geldi=("sparkle",.45),struck=("stinger",.28),slip=("paper",.45),slip2=("heartbeat",.45),horse=("sparkle",.45),draw=("scroll",.3),strip2=("keys",.45),kutu=("keys",.3),kutu2=("impact",.4),kilit0=("latch",.45),kilit1=("lever",.5),kilit2=("lever",.5),kilit3=("tada",.4),saat7=("alarm_bell",.3),pasta=("cheer",.3),pastacan=("impact",.5),corap=("pop",.5),yaprak=("glass_clink",.45),k1=("latch",.45),k2=("latch",.45),k3=("latch",.45),balonlar=("whoosh",.35),h1=("sparkle",.45),h2=("sparkle",.45),h3=("sparkle",.45),h4=("sparkle",.45),h5=("sparkle",.45),kart=("paper",.45),harfler=("tension",.2),cozum=("tada",.45),birdk=("heartbeat",.6),kutuic=("sparkle",.5),mektup=("paper",.45),takvim=("paper",.5),povsimit=("heartbeat",.5),redbook=("latch",.45),rules1=("paper",.45),rules2=("scroll",.3),rules3=("scroll",.3),rules4=("scroll",.35),strike=("paper",.4),keydraw=("keys",.3),strip=("keys",.4),firstpage=("paper",.45),newrule=("sparkle",.4),lock=("lever",.6),dede=("creak_horror",.35),povball=("heartbeat",.5),plate=("creak",.35),shelf=("latch",.4),patch=("pop",.4),note=("paper",.45),tea=("glass_clink",.5),cal1=("paper",.4),cal2=("paper",.4),cal3=("scroll",.35),write=("paper",.4),dawn=("stinger",.28),balls=("creak",.35),f1=("latch",.45),f2=("latch",.45),f3=("latch",.45),borek=("glass_clink",.4),corner=("glass_clink",.4),photo=("tension",.16),plates=("glass_clink",.5),bike=("whoosh",.2),watch1=("alarm_bell",.2),family=("paper",.45),sunset=("alarm_bell",.22),oldphoto=("paper",.45),drawing=("paper",.4),doorfar=("creak",.4),rule1=("latch",.45),rule2=("latch",.45),rule3=("latch",.45),milk=("glass_clink",.5),watch12=("alarm_bell",.18),watch10=("alarm_bell",.28),phone=("pop",.5),drawer=("latch",.5),notebook=("paper",.45),carving=("creak",.35),vase=("impact",.6),msg=("ringtone",.22),tokmak=("sparkle",.4))
KEY={"Kapı açılıyor!":("creak",.5),"Abi! Sen ne kadar küçüksün!":("stinger",.25),"Kedi konuştu!":("pop",.45),"Sen benim çocukluğumsun!":("heartbeat",.5),"Evet! Sonunda beni buldun!":("sparkle",.4),"Kemal! Rapor!":("impact",.35),"Emin misin?":("stinger",.35),"Sen benim oğlum değilsin.":("stinger",.3),"Abla? Sen hangi ablasın?":("stinger",.35),"Öğretmenim, hep siz miydiniz?":("sparkle",.25),"Selam! Sonunda çıkabildim.":("whoosh",.4),"Bu evde kim gülüyor?":("steps_wood",.4),"Bunu kim yaptı?":("heartbeat",.45),"Abi, topunu geri getirdim.":("sparkle",.3),"Dede de oynayabilir.":("tada",.3),"Kural bir! Dede de oynayabilir.":("tada",.3),"Sürpriz! İyi ki doğdun oğlum!":("cheer",.3),"Aa, kapı çaldı! Ben bakarım!":("ringtone",.2),"Şimdi bir köpek havlayacak.":("dog_bark",.5),"Bu çocuk geleceği görüyor!":("crowd_ooh",.35),"Can'ın gülüşü silinmiş.":("tension",.18),"Sesim silinecek. Yarın sadece miyavlayacağım.":("heartbeat",.4),"Hangi abla canım? Sen tek çocuksun.":("stinger",.3),"Abi? Sen misin?":("sparkle",.5),"Defne! Sobe! Seni buldum!":("stinger",.25),"Oyun bitti. Artık eve gidiyoruz.":("applause",.25),"Bu ses ne? İçeride biri mi var?":("creak_horror",.35),"Babam mı? Ama babam yukarıda uyuyor!":("heartbeat",.5),"Peki, yukarıda uyuyan kim?":("stinger",.4),"Paşa! Konuşuyorsun!":("tada",.3),"Ne şapkası evlat? Hava gayet güzel... Aa, şapkam!":("whoosh",.4),"Gelen, o kuralları ilk yazan adam. Yani dede!":("stinger",.35),"Bu evde kimse ağlamaz.":("tension",.16),"Bu kuralları bana da babam yazmış.":("heartbeat",.4),"Evet. Babalar bile ağlayabilir.":("sparkle",.3),"Elif!":("steps_concrete",.35),"Elif! Benim kızım Elif!":("heartbeat",.45),"Hâlâ kapının arkasında bekliyor.":("stinger",.30),"Hangi kız? Ben tek çocuktum.":("tension",.16),"Adım... Misafir!":("pop",.45),"Günaydın canım. Sen kimsin?":("pop",.45),"Yarın sunumum var! Beni dinler misiniz?":("steps_wood",.35),"Köşe!":("pop",.4),"Dokundum bile!":("lever",.5),"Baba!":("steps_concrete",.35),"Hay aksi!":("pop",.5),"Dün burada kapı yoktu!":("stinger",.25),"Kapının altına bak.":("tension",.16),"Ama o, geri":("stinger",.3),"Geçti. Ama o, geri dönmedi.":("stinger",.30),"İşte, o cümle.":("sparkle",.4),"Bu kapı... Ben bu kapıyı... Hayır, olamaz.":("heartbeat",.5),"Deniz, okuldan aradılar! Resmin yarışmaya katılmış!":("tada",.3),"Kemal! Rapor nerede?":("paper",.5),"Şey... Tokmak! Kapıyı aç!":("steps_wood",.35),"Deniz! Bu ne?":("steps_wood",.35),"Ben bu aileye neden normal diyorum ki?":("pop",.4),"Neden kendine babam diyorsun?":("pop",.45),"Anneciğim mi?":("pop",.45),"Seni seviyorum!":("pop",.4),"Boya parası mı? Ama boyaları annem almıştı.":("heartbeat",.35)}
SC={}
def clip(n):
    if n not in SC:
        r=subprocess.run(["ffmpeg","-v","error","-i",SFX+n+".ogg","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout; x=np.frombuffer(r,np.float32).copy(); SC[n]=x/(np.abs(x).max()+1e-9)
    return SC[n]
def audio(T):
    N=int(T[-1]["t1"]*SR)+SR; v=np.zeros(N); fx=np.zeros(N); bd=np.zeros(N)
    def put(b,x,t,g,mx=None):
        x=x[:int(mx*SR)].copy() if mx else x.copy(); f=min(len(x)//2,int(.15*SR)); x[-f:]*=np.linspace(1,0,f); i=int(max(0,t)*SR); x=x[:N-i]; b[i:i+len(x)]+=x*g
    last=None
    for it in T:
        d=it["t1"]-it["t0"]
        if it["kind"]=="line":
            l=M.SCENES[it["s"]]["lines"][it["l"]]; loc=M.SCENES[it["s"]]["loc"]; x,_=sf.read(VOK(l[0],l[2])); x=np.interp(np.arange(0,len(x),V.SR/SR),np.arange(len(x)),x)
            if it.get("think"): # iç ses: hafif yankı
                y=np.concatenate([x,np.zeros(int(.3*SR))]); z=y.copy()
                for d_,g_ in((.045,.42),(.09,.30),(.15,.20),(.23,.12)): k_=int(d_*SR); z[k_:]+=y[:-k_]*g_
                x=z*.85
            put(v,x,it["v0"],1.0)
            n,g=BED[loc]; 
            if g and (it["l"]==0): 
                e=[q for q in T if q.get("s")==it["s"] and q["kind"]=="line"][-1]["t1"]; y=clip(n); L=int((e-it["t0"])*SR); y=np.tile(y,L//len(y)+1)[:L].copy(); f=min(L//3,SR//2); y[:f]*=np.linspace(0,1,f); put(bd,y,it["t0"],g)
            if l[4].startswith("I:"): n,g=INS[l[4][2:]]; put(fx,clip(n),it["t0"]+.03,g,2.2)
            if l[2] in KEY: n,g=KEY[l[2]]; put(fx,clip(n),it["v1"]-1.05 if l[2].endswith("şapkam!") else it["t0"],g,2.6)
            elif not l[4].startswith("I:") and l[0]=="tk" and it["l"]%2==0: put(fx,clip("keys"),it["t0"],.12,.6)
            if it.get("vanish"): put(fx,clip("sparkle"),it["v1"]+.2,.4,2.5)
        elif it["kind"]=="swap": put(fx,clip("whoosh"),it["t0"]-.35,.6); put(fx,clip("whoosh"),it["t0"]+.5,.5); put(fx,clip("sparkle"),it["t0"]+.2,.4,2)
        elif it["kind"]=="title": put(fx,clip("creak"),it["t0"],.35,1.4); put(fx,clip("sparkle"),it["t0"]+.7,.45,2)
        else: put(fx,clip("whoosh"),it["t0"]-.1,.35); put(fx,clip("latch"),it["t0"]+.35,.5,1)
    e=np.sqrt(np.convolve(v[::480]**2,np.ones(25)/25,"same")); duck=1-.5*np.clip(np.interp(np.arange(N),np.arange(len(e))*480,e)/.05,0,1)
    y=v+(fx*.55+bd)*duck; y/=max(1,np.abs(y).max()/.98); sf.write(f"{OUT}/mix.wav",y,SR)
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"{OUT}/mix.wav","-af","loudnorm=I=-14:TP=-1.2:LRA=9","-ar","48000","-ac","2","-c:a","aac","-b:a","192k",f"{OUT}/mix.m4a"],check=True)
if __name__=="__main__":
    cmd=sys.argv[2]
    if cmd=="timeline": T=timeline(); json.dump(T,open(f"{OUT}/timeline.json","w")); print("total",round(T[-1]["t1"],1),"missing",sum(not os.path.exists(VOK(l[0],l[2])) for s in M.SCENES for l in s["lines"]))
    elif cmd=="still":
        T=load(); fr=[frame(T,float(x)) for x in sys.argv[4:]]; ims=[Image.fromarray(np.ndarray((H,W,4),np.uint8,f.get_data())[...,2::-1].copy()).resize((W//3,H//3)) for f in fr]; n=3 if LONG else 6; R=(len(ims)+n-1)//n; o=Image.new("RGB",(W//3*n,H//3*R)); [o.paste(im,((i%n)*(W//3),(i//n)*(H//3))) for i,im in enumerate(ims)]; o.save(sys.argv[3])
    elif cmd=="part":
        T=load(); k,n=int(sys.argv[3]),int(sys.argv[4]); F=round(T[-1]["t1"]*FPS); a,b=F*k//n,F*(k+1)//n
        ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr0","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-threads","1","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",f"{OUT}/p{k:02d}.mp4"],stdin=subprocess.PIPE)
        for i in range(a,b): ff.stdin.write(frame(T,i/FPS+1e-4).get_data())
        ff.stdin.close(); sys.exit(ff.wait())
    elif cmd=="audio": audio(load())
    elif cmd=="join":
        ps=sorted(x for x in os.listdir(OUT) if re.match(r"p\d+\.mp4$",x)); open(f"{OUT}/l.txt","w").write("".join(f"file '{x}'\n" for x in ps)); subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{OUT}/l.txt","-i",f"{OUT}/mix.m4a","-map","0:v","-map","1:a","-c","copy","-shortest","-movflags","+faststart",f"{H0}/final_{kind}.mp4"],check=True)
