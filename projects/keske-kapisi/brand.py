"""Kanal kimliği: logo, afiş, filigran, karakter kartı, kapak görselleri."""
import sys
from inserts import *
K=f"{H0}/kanal/"
def new(w,h,f=cairo.FORMAT_RGB24): s=cairo.ImageSurface(f,w,h); return s,cairo.Context(s)
def bgd(c,loc,w,h,z=1,cx=960,cy=540,blur=0): c.save(); c.translate(w/2,h/2); c.scale(z/2,z/2); c.translate(-cx*2,-cy*2); c.set_source_surface(background(loc,blur)); c.paint(); c.restore()
def logo():
    s,c=new(800,800); rays(c,800,800,.1,(.08,.42,.46),(.11,.50,.53),12); c.save(); c.translate(400,400); glow(c,0,0,420,(1,.85,.45),.5); c.save(); c.scale(1.18,1.18); door(c,0,560,emo="happy",mouth=0,t=1); c.restore(); c.restore(); s.write_to_png(K+"logo.png")
    s,c=new(150,150,cairo.FORMAT_ARGB32); c.translate(75,66); tokmak(c,0,0,.60,1,0,"happy"); s.write_to_png(K+"filigran.png")
def banner():
    s,c=new(2560,1440); rays(c,2560,1440,.1,(.08,.36,.86),(.16,.48,.96),22); glow(c,1280,720,1000,(.62,.86,1),.75)
    rnd=random.Random(6); p=Pen(c,7)
    for i in range(70): # yıldızlar, konfeti
        x,y=rnd.uniform(0,2560),rnd.uniform(20,470); r=rnd.uniform(5,13); c.save(); c.translate(x,y); c.rotate(rnd.random()*3); c.set_source_rgba(*[BRASS,CORAL,CREAM,(.45,.85,.80)][i%4],.9); c.rectangle(-r,-r*.6,r*2,r*1.2); c.fill(); c.restore()
    p.smooth([(-200,985),(400,935),(1280,915),(2160,935),(2760,985),(2760,1600),(-200,1600)],fill=(.36,.20,.66,1),lw=9,k=.16)
    p.smooth([(-200,1130),(700,1060),(1280,1050),(1860,1060),(2760,1130),(2760,1600),(-200,1600)],fill=(.29,.14,.57,1),lw=0,k=.16)
    door(c,2395,972,t=1,s=.66,emo="happy",mouth=.5)
    for x,w,d,e,m in((135,"og",1,"happy",.5),(325,"pt",1,"neutral",.5),(2212,"cn",-1,"happy",.5),(690,"bb",1,"happy",.6),(880,"dz",1,"happy",.75),(1890,"an",-1,"happy",.4),(1715,"el",-1,"sly",0)): character(c,w,x,y=962,d=d,emo=e,mouth=m,s=.62,t=.5)
    wordmark(c,1298,655,.74); text(c,1298,893,"Dilek tut. Kapıyı aç. Hazır ol!",50,CREAM,"Baloo",stroke=8); s.write_to_png(K+"banner.png")
def sheet_():
    s,c=new(1920,1080); bgd(c,"salon",1920,1080,1,blur=7); door(c,1770,930,t=1,s=.84,emo="happy",mouth=.4)
    for i,(w,e) in enumerate(dict(bb="angry",dz="happy",el="sly",an="happy",pt="angry",og="happy",cn="shock").items()):
        x=142+i*226; character(c,w,x,y=930,emo=e,t=1,mouth=.5 if e!="sly" else 0,s=.76); p=Pen(c,5); p.rr(x-100,966,200,54,27,fill=(*SOUL[w],1)); text(c,x,993,NAME[w],36 if len(NAME[w])<8 else 30,INK,"Baloo")
    p=Pen(c,5); p.rr(1670,966,200,54,27,fill=(*SOUL["tk"],1)); text(c,1770,993,"TOKMAK",38,INK,"Baloo"); wordmark(c,960,100,.42) ; s.write_to_png(K+"karakterler.png")
def thumb():
    s,c=new(1280,720); rays(c,1280,720,.2,(.94,.35,.28),(.98,.48,.34),16); glow(c,640,430,560,(1,.9,.5),.75)
    c.save(); c.translate(330,0); character(c,"bb",0,y=985,s=1.15,d=1,emo="shock",mouth=.9,soul="dz",t=1); c.restore(); character(c,"dz",960,y=900,s=1.42,d=-1,emo="angry",mouth=.8,soul="bb",t=1)
    p=Pen(c,9)
    for sg,y in((1,300),(-1,380)): 
        c.save(); c.translate(652,y); c.scale(sg,1); p.poly([(-95,-20),(30,-20),(30,-52),(98,4),(30,60),(30,28),(-95,28)],fill=(*(SOUL["dz"] if sg>0 else SOUL["bb"]),1)); c.restore()
    for x,l,k in((300,"OĞLU",SOUL["dz"]),(985,"BABASI",SOUL["bb"])): c.save(); c.translate(x,655); c.rotate(-.03); w=text(c,0,-9999,l,84); p.rr(-w/2-30,-56,w+60,108,24,fill=(*k,1),lw=9); text(c,0,0,l,84,INK); c.restore()
    text(c,650,66,"BABAMIN BEDENİNDEYİM!",104,(1,.93,.35),stroke=13); s.write_to_png(K+"kapak_uzun.png")
    for fn,(w1,s1),(w2,s2),L,k1,k2 in(("kapak_kisa",("el","dz"),("dz","el"),"ABLAMLA",(.10,.34,.74),(.16,.42,.82)),("kapak_kisa2",("bb","dz"),("dz","bb"),"BABAMLA",(.90,.34,.26),(.96,.46,.32))):
        s,c=new(1080,1920); rays(c,1080,1920,.2,k1,k2,16); glow(c,540,1050,800,(1,.85,.55),.6); z=1.75 if w1=="el" else 1.52
        character(c,w1,330,y=1640,s=z,d=1,emo="shock",mouth=.9,soul=s1,t=1); character(c,w2,800,y=1640,s=1.75,d=-1,emo="angry",mouth=.7,soul=s2,t=1)
        for i,(l,q,k) in enumerate(((L,190,(1,.93,.35)),("YER DEĞİŞTİRDİM!",128,CREAM))): text(c,540,330+i*170,l,q,k,stroke=16)
        s.write_to_png(K+fn+".png")
def thumb3():
    s,c=new(1080,1920); rays(c,1080,1920,.2,(.42,.24,.72),(.50,.32,.80),16); glow(c,540,1150,800,(1,.85,.55),.55); character(c,"og",250,y=1660,s=1.45,d=1,emo="angry",mouth=.8,t=1); character(c,"dz",770,y=1680,s=1.9,d=-1,emo="shock",mouth=0,t=1)
    for i,(l,q,k) in enumerate((("DÜŞÜNCEMİ",165,(1,.93,.35)),("HERKES DUYUYOR!",122,CREAM))): text(c,540,230+i*165,l,q,k,stroke=16)
    p=Pen(c,9)
    for a in(0,1):
        for i in range(7):
            for sg in(-1,1): p.ell(420+i*82,640+sg*44,92,80,fill=(1,1,1,1),lw=11 if not a else 0)
    for X,Y,r in((770,800,28),(790,858,18)): p.ell(X,Y,r,r,fill=(1,1,1,1),lw=8)
    text(c,666,640,"Soğana benziyor...",74,(.30,.16,.62),"Baloo"); s.write_to_png(K+"kapak_kisa3.png")
def profil():
    s,c=new(1600,1600); c.scale(2,2); rays(c,800,800,.1,(.08,.36,.86),(.16,.48,.96),14); glow(c,400,400,430,(1,.90,.50),.9)
    character(c,"dz",392,y=1032,s=1.92,d=1,emo="happy",mouth=.75,t=.5); s.write_to_png(K+"profil.png")
def thumb4():
    s,c=new(1080,1920); rays(c,1080,1920,.2,(.04,.52,.54),(.08,.62,.62),16); glow(c,540,1100,820,(.8,1,.95),.6); character(c,"dz",235,y=1690,s=1.5,d=1,emo="shock",mouth=.5,t=1); character(c,"ps",690,y=1760,s=2.5,d=-1,emo="sly",mouth=.8,t=1)
    for i,(l,q,k) in enumerate((("KEDİM",210,(1,.93,.35)),("KONUŞUYOR!",165,CREAM))): text(c,540,250+i*185,l,q,k,stroke=17)
    s.write_to_png(K+"kapak_kisa4.png")
def sticker(c,W,H,draw,w=9,fade=None,halo=(1,1,1)):
    """çizimi beyaz çıkartma konturu ve gölgeyle basar; fade: x'e göre silinme (x0,x1)"""
    from PIL import ImageFilter, ImageChops
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*2,H*2); k=cairo.Context(s); k.scale(2,2); draw(k); s.flush()
    a=np.ndarray((H*2,W*2,4),np.uint8,s.get_data()).astype(float); al=a[...,3]/255
    if fade is not None: m=fade(np.arange(W*2)[None,:]/2,np.arange(H*2)[:,None]/2); a*=m[...,None]
    solid=Image.fromarray(((al>.75)*255).astype(np.uint8)); r=w*4+1; o=solid.filter(ImageFilter.GaussianBlur(w)); o=np.clip((np.asarray(o)/255-.10)*9,0,1)
    if fade is not None: o=o*m
    def put(A,col,alpha,dx=0,dy=0):
        q=np.zeros((H*2,W*2,4),np.uint8); A=A*alpha
        for n,v in enumerate(col[::-1]): q[...,n]=(A*v*255).astype(np.uint8)
        q[...,3]=(A*255).astype(np.uint8); z=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,W*2,H*2); c.save(); c.scale(.5,.5); c.set_source_surface(z,dx,dy); c.paint(); c.restore()
    put(np.asarray(Image.fromarray((o*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22)))/255,(.10,.02,.25),.55,16,22); put(o,halo,1)
    q=a.clip(0,255).astype(np.uint8).copy(); z=cairo.ImageSurface.create_for_data(q,cairo.FORMAT_ARGB32,W*2,H*2); c.save(); c.scale(.5,.5); c.set_source_surface(z); c.paint(); c.restore()
def thumb5():
    W,H=1280,720; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); p=Pen(c,8)
    # sıcak / soğuk karşıtlığı
    def side(pts,a,b,cx,cy,r1,r2,n):
        c.save(); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.clip(); g=cairo.RadialGradient(cx,cy,40,cx,cy,820); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
        for i in range(n): x=TAU*i/n; c.set_source_rgba(*r1,r2); c.move_to(cx,cy); c.line_to(cx+math.cos(x)*1500,cy+math.sin(x)*1500); c.line_to(cx+math.cos(x+TAU/n/2)*1500,cy+math.sin(x+TAU/n/2)*1500); c.fill()
        c.restore()
    side([(0,0),(600,0),(500,720),(0,720)],(1,.86,.22),(1,.42,.12),250,400,(1,1,.75),.20,18)
    side([(600,0),(1280,0),(1280,720),(500,720)],(.10,.78,.95),(.30,.10,.72),900,400,(.75,1,1),.13,20)
    glow(c,900,400,430,(.75,1,1),.55); p.line([(604,-20),(496,740)],lw=16,col=(1,1,1,1),out=0)
    sticker(c,W,H,lambda k:character(k,"an",262,y=1190,d=1,emo="shock",mouth=.75,t=1,s=1.62))
    rnd=random.Random(8); f=lambda x,y:np.clip((1085-x+(y-380)*.10)/150,0,1)*np.ones_like(y+x)
    sticker(c,W,H,lambda k:character(k,"el",885,y=1035,d=-1,emo="sad",mouth=.95,t=1,s=1.80),fade=f)
    for i in range(150): # silinen parçalar
        u=rnd.random(); x=985+u*285; y=rnd.gauss(400,165); r=rnd.uniform(5,17)*(1.15-u*.75); col=rnd.choice([(.86,.30,.14),(.98,.36,.28),(1,.80,.25),(1,1,1),(1,.93,.55)]); c.save(); c.translate(x,y); c.rotate(rnd.random()*TAU); c.set_source_rgba(*col,1-.5*u); c.rectangle(-r,-r,2*r,2*r); c.fill(); c.restore()
    # balon
    c.save(); c.translate(292,104); c.rotate(-.05); c.scale(.92,.86); p.smooth([(-270,-60),(-180,-92),(180,-92),(270,-60),(278,40),(190,78),(30,82),(-8,140),(-52,82),(-190,78),(-278,40)],fill=(1,1,1,1),lw=11,k=.13); text(c,0,-6,"SEN KİMSİN?",96,(.90,.10,.22)); c.restore()
    c.save(); c.translate(598,634); c.rotate(-.025); [text(c,0,0,"BENİ UNUTTULAR!",142,(1,.92,.16),stroke=q) for q in(19,8)]; c.restore()
    s.flush(); im=Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS); im.save(K+"kapak_uzun2.png")
def thumb6():
    W,H=1080,1920; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); rays(c,W,H,.2,(1,.52,.14),(1,.70,.20),18); glow(c,540,1000,820,(1,.96,.55),.8)
    c.save(); c.translate(0,1590); c.rectangle(0,0,W,400); c.set_source_rgb(.20,.10,.42); c.fill(); c.restore()
    sticker(c,W,H,lambda k:character(k,"rz",545,y=1905,d=1,emo="shock",mouth=.6,t=1,s=2.15),w=11)
    for x,y,r,k in((150,1610,135,0),(925,1650,150,1),(545,1770,140,2)): sticker(c,W,H,lambda q:ball(Pen(q,8),x,y,r,BALLC[k*3+(k>0)],k!=1,.3+k,k),w=7)
    c.translate(540,250); c.rotate(-.03)
    for i,(l,q,k) in enumerate((("BU YAŞLI ADAM",138,(1,1,1)),("BENİM!",270,(1,.92,.16)))): [text(c,0,i*215,l,q,k,stroke=w_) for w_ in(20,8)]
    s.flush(); Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS).save(K+"kapak_kisa5.png")
def thumb7():
    from inserts import simit
    W,H=1080,1920; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); rays(c,W,H,.2,(.10,.50,.92),(.20,.66,1),18); glow(c,540,1050,860,(.75,1,1),.8)
    c.save(); c.rectangle(0,1600,W,400); c.set_source_rgb(.20,.10,.42); c.fill(); c.restore()
    sticker(c,W,H,lambda k:character(k,"hk",560,y=2010,d=1,emo="shock",mouth=.6,t=1,s=2.05),w=11)
    sticker(c,W,H,lambda k:character(k,"mt",225,y=1990,d=1,emo="sad",mouth=.3,t=1,s=1.62),w=9)
    def bk(k):
        p=Pen(k,9); k.save(); k.translate(850,1610); k.rotate(.13); p.rr(-165,-215,350,450,14,fill=(.95,.92,.84,1)); p.rr(-185,-230,350,450,18,fill=(.88,.12,.16,1),shade=True); p.rr(-185,-230,52,450,14,fill=(.60,.07,.13,1)); p.rr(-108,-150,240,150,12,fill=(*CREAM,1)); text(k,12,-105,"EV",66,INK); text(k,12,-45,"KURALLARI",48,INK); k.restore()
    sticker(c,W,H,bk,w=9)
    c.translate(540,250); c.rotate(-.03)
    for y,l,q,k in((-105,"BU EVDE",130,(1,1,1)),(70,"AĞLAMAK",210,(1,.92,.16)),(275,"YASAK!",225,(1,.30,.28))): [text(c,0,y,l,q,k,stroke=w_) for w_ in(20,8)]
    s.flush(); Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS).save(K+"kapak_kisa6.png")
def thumb8():
    from inserts import kutu,pastac,konfeti
    from engine import HAT,balloon,BCOL
    W,H=1280,720; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); p=Pen(c,8)
    def side(pts,cx,cy,a,b_,n):
        c.save(); c.new_path(); [c.line_to(*q) for q in pts]; c.close_path(); c.clip(); g=cairo.RadialGradient(cx,cy,30,cx,cy,800); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b_); c.set_source(g); c.paint()
        for i in range(n): x=TAU*i/n; c.set_source_rgba(1,1,1,.13); c.move_to(cx,cy); c.line_to(cx+math.cos(x)*1500,cy+math.sin(x)*1500); c.line_to(cx+math.cos(x+TAU/n/2)*1500,cy+math.sin(x+TAU/n/2)*1500); c.fill()
        c.restore()
    side([(0,0),(700,0),(580,720),(0,720)],300,400,(1,.93,.35),(1,.44,.20),18); side([(700,0),(1280,0),(1280,720),(580,720)],980,400,(.42,.48,.98),(.12,.05,.34),18)
    for i,(x,y,k) in enumerate(((64,250,1.0),(150,190,.85),(505,225,.9))): balloon(p,x,y,k,BCOL[(i*2+2)%6],300)
    c.save(); c.new_path(); [c.line_to(*q) for q in((0,0),(700,0),(580,720),(0,720))]; c.clip(); c.save(); c.scale(.70,.70); konfeti(c,3.0,110); c.restore(); c.restore()
    p.line([(706,-20),(574,740)],lw=15,col=(1,1,1,1))
    HAT[0]=True; sticker(c,W,H,lambda k:character(k,"dz",305,y=868,d=1,emo="happy",mouth=1,t=1,s=1.36)); HAT[0]=False
    def cry(k):
        character(k,"dz",1000,y=895,d=-1,emo="sad",mouth=1,t=1,s=1.50); q=Pen(k,6)
        for sg in(-1,1): X=942+sg*73; q.smooth([(X-20,440),(X+20,440),(X+27+sg*5,492),(X+30+sg*14,545),(X+2+sg*14,556),(X-26+sg*14,545),(X-24+sg*5,492)],fill=(.36,.74,1,1),lw=6,k=.12); q.line([(X-5,456),(X-4+sg*8,528)],lw=7,col=(1,1,1,.85))
    sticker(c,W,H,cry)
    glow(c,640,500,330,(1,.86,.35),.95)
    def bx(k): k.save(); k.translate(645,560); k.rotate(-.05); kutu(Pen(k,8),1.3,.50); k.restore()
    sticker(c,W,H,bx,w=9)
    for x,y,l,q,k,r in((128,74,"GÜN 1",98,(1,1,1),-.05),(1000,92,"GÜN 47",176,(1,.90,.14),.03)): c.save(); c.translate(x,y); c.rotate(r); [text(c,0,0,l,q,k,stroke=w_) for w_ in(19,8)]; c.restore()
    c.save(); c.translate(650,285); c.rotate(-.05); p.rr(-150,-52,300,104,26,fill=(.94,.10,.22,1),shade=True,lw=9); text(c,0,4,"AÇMA!",104,(1,1,1),stroke=6); c.restore(); p.poly([(628,339),(676,337),(652,385)],fill=(.94,.10,.22,1),lw=8)
    s.flush(); Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS).save(K+"kapak_uzun3.png")
def _dik(ad,renk,parla,zemin,ciz,yazi):
    """dikey kapak: ışınlar, zemin, çıkartmalar, iki-üç satır yazı"""
    W,H=1080,1920; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); rays(c,W,H,.2,*renk,18); glow(c,540,1050,880,parla,.8); c.rectangle(0,1600,W,400); c.set_source_rgb(*zemin); c.fill()
    for f,w in ciz: sticker(c,W,H,f,w=w)
    c.translate(540,250); c.rotate(-.03)
    for y,l,q,k in yazi: [text(c,0,y,l,q,k,stroke=w_) for w_ in(20,8)]
    s.flush(); Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS).save(K+ad)
def thumb9():
    _dik("kapak_kisa7.png",((.06,.62,.72),(.12,.76,.82)),(.85,1,.95),(.22,.10,.44),[(lambda k:character(k,"cm",800,y=1960,d=-1,emo="sad",mouth=.3,t=1,s=1.75),10),(lambda k:character(k,"rz",285,y=1960,d=1,emo="sad",mouth=.3,t=1,s=1.75),10),(lambda k:ball(Pen(k,8),545,1700,150,(1,1,1),True,.3,0),9)],((-90,"30 YIL",250,(1,.92,.16)),(130,"KÜS KALDILAR",150,(1,1,1)),(300,"BİR TOP YÜZÜNDEN!",116,(1,.42,.36))))
def thumb10():
    from inserts import INK as I_
    def kg(k): k.save(); k.translate(850,1650); k.rotate(.10); q=Pen(k,9); q.rr(-190,-170,380,330,14,fill=(.97,.88,.64,1),shade=True); text(k,0,-90,"KURAL 1",66,(.86,.12,.18)); text(k,0,0,"AĞLAMAK",74,I_); text(k,0,84,"YASAK",80,I_); k.restore()
    _dik("kapak_kisa8.png",((.96,.34,.26),(1,.50,.28)),(1,.92,.5),(.20,.08,.40),[(lambda k:character(k,"dd",575,y=2030,d=-1,emo="sad",mouth=.5,t=1,s=2.0),11),(lambda k:character(k,"mt",215,y=1990,d=1,emo="shock",mouth=.4,t=1,s=1.55),9),(kg,9)],((-105,"DEDENİN",150,(1,1,1)),(80,"60 YILLIK",195,(1,.92,.16)),(280,"SIRRI!",235,(1,1,1))))
def thumb11():
    """uzun 4: Babam Benden Küçük"""
    from inserts import altin
    W,H=1280,720; s=cairo.ImageSurface(cairo.FORMAT_RGB24,W*2,H*2); c=cairo.Context(s); c.scale(2,2); p=Pen(c,8)
    def side(pts,cx,cy,a,b_,n):
        c.save(); c.new_path(); [c.line_to(*q) for q in pts]; c.close_path(); c.clip(); g=cairo.RadialGradient(cx,cy,30,cx,cy,800); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b_); c.set_source(g); c.paint()
        for i in range(n): x=TAU*i/n; c.set_source_rgba(1,1,1,.14); c.move_to(cx,cy); c.line_to(cx+math.cos(x)*1500,cy+math.sin(x)*1500); c.line_to(cx+math.cos(x+TAU/n/2)*1500,cy+math.sin(x+TAU/n/2)*1500); c.fill()
        c.restore()
    side([(0,0),(700,0),(580,720),(0,720)],300,380,(1,.92,.30),(1,.42,.14),18); side([(700,0),(1280,0),(1280,720),(580,720)],980,400,(.20,.86,.98),(.12,.20,.74),18); p.line([(706,-20),(574,740)],lw=15,col=(1,1,1,1))
    sticker(c,W,H,lambda k:character(k,"dz",318,y=905,d=1,emo="shock",mouth=1,t=1,s=1.52)); sticker(c,W,H,lambda k:character(k,"kk",960,y=905,d=-1,emo="happy",mouth=1,t=1,s=1.60))
    c.save(); c.translate(1070,112); c.rotate(.05); p.rr(-168,-76,336,152,34,fill=(.94,.10,.22,1),shade=True,lw=10); text(c,0,4,"10 YAŞ",118,(1,1,1),stroke=6); c.restore()
    c.save(); c.translate(205,104); c.rotate(-.05); p.smooth([(-180,-58),(-120,-84),(120,-84),(180,-58),(186,40),(120,76),(80,80),(66,134),(20,80),(-120,76),(-186,40)],fill=(1,1,1,1),lw=11,k=.13); text(c,0,-4,"BABA?!",104,(.90,.10,.22)); c.restore()
    c.save(); c.translate(640,636); c.rotate(-.025); [text(c,0,0,"BABAM BENDEN KÜÇÜK!",118,(1,.92,.16),stroke=q) for q in(19,8)]; c.restore()
    s.flush(); Image.fromarray(np.ndarray((H*2,W*2,4),np.uint8,s.get_data())[...,2::-1].copy()).resize((W,H),Image.LANCZOS).save(K+"kapak_uzun4.png")
def thumb12():
    from inserts import yemek
    _dik("kapak_kisa9.png",((.88,.18,.32),(.97,.28,.40)),(1,.85,.55),(.22,.08,.42),[(lambda k:character(k,"og",400,y=2010,d=1,emo="sad",mouth=.3,t=1,s=1.95),11),(lambda k:character(k,"cn",845,y=1960,d=-1,emo="shock",mouth=.6,t=1,s=1.45),10),(lambda k:yemek(Pen(k,8),600,1665,(.98,.60,.20),.92,ad="Can"),9)],((-90,"SIFIRCI",235,(1,.92,.16)),(115,"ÖĞRETMENİN",165,(1,1,1)),(290,"GİZLİ KUTUSU!",140,(1,1,1))))
def thumb13():
    from inserts import aynac
    def ay(k): k.save(); k.translate(730,1230); k.rotate(.04); q=Pen(k,9); aynac(k,q,1,lambda:character(k,"ay",0,720,d=-1,t=1,emo="sly",s=1.95),1); k.restore()
    _dik("kapak_kisa10.png",((.36,.20,.80),(.48,.30,.92)),(.75,.95,1),(.14,.06,.36),[(ay,10),(lambda k:character(k,"dz",300,y=2000,d=1,emo="shock",mouth=1,t=1,s=1.80),11)],((-105,"AYNADAKİ",185,(1,1,1)),(80,"BEN",230,(1,.92,.16)),(270,"DIŞARI ÇIKTI!",146,(1,1,1))))
dict(k=thumb11,l=thumb12,m=thumb13,i=thumb9,j=thumb10,h=thumb8,g=thumb7,f=thumb6,e=thumb5,d=thumb4,p=profil,a=lambda:(logo(),sheet_()),b=lambda:(banner(),thumb()),c=thumb3)[sys.argv[1]]()
