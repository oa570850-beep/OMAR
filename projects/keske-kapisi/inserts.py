"""Ayrıntı çekimleri, bölüm kartları, beden değiştirme geçişi ve logo."""
from engine import *
def box(c,W,H,ins=False):
    c.translate(W/2,H/2-((62 if W>H else 250) if ins else 0)); k=min(W/1200,H/1000)*((.88 if W>H else 1.08) if ins else 1); c.scale(k,k); return k
def fill(c,W,H,a,b): grad(c,0,0,W,H,a,b)
def rays(c,W,H,t,a,b,n=14):
    c.set_source_rgb(*a); c.paint(); c.save(); c.translate(W/2,H/2); c.set_source_rgb(*b); R=math.hypot(W,H)
    for i in range(n): x=TAU*i/n+t*.25; c.move_to(0,0); c.line_to(math.cos(x)*R,math.sin(x)*R); c.line_to(math.cos(x+TAU/n/2)*R,math.sin(x+TAU/n/2)*R); c.fill()
    c.restore()
def table(c,W,H,col=(.62,.40,.27)):
    p=Pen(c,3); n=7
    for i in range(n): p.rr(-5,H*i/n,W+10,H/n+1,0,fill=(*dark(col,[.0,.07,.03,.1,.02,.06,.09][i]),1),lw=3,ink=dark(col,.4))
def sheet(p,x,y,w,h,r=0,col=CREAM):
    p.c.save(); p.c.rotate(r); p.c.set_source_rgba(*INK,.3); p.c.rectangle(x+14,y+18,w,h); p.c.fill(); p.rr(x,y,w,h,6,fill=(*col,1),shade=True); p.c.restore()
def art(p,k=0,s=1):
    """Deniz'in resimleri: çocuk eliyle çizilmiş gibi."""
    c=p.c; c.save(); c.scale(s,s)
    if k==0: # şehrin üstünde uçan mavi balina
        for i,x in enumerate(range(-330,330,95)): h=[90,140,110,170,120,150,100][i]; p.poly([(x,250),(x,250-h),(x+40,225-h),(x+84,250-h),(x+84,250)],fill=(*[CORAL,BRASS,TEAL][i%3],1),lw=6); p.rr(x+28,265-h,26,34,3,fill=(*CREAM,1),lw=3)
        p.smooth([(-230,-40),(-120,-150),(70,-150),(190,-70),(290,-150),(330,-60),(250,-10),(120,60),(-90,70),(-210,30)],fill=(*BLUE,1),shade=True,lw=8); p.smooth([(-200,10),(-60,20),(100,20),(60,58),(-90,68)],fill=(.8,.9,1,1),lw=4); p.ell(-140,-50,14,16,fill=(1,1,1,1),lw=5); p.ell(-143,-48,6,7,fill=(*INK,1),lw=0)
        [p.line([(-90+i*18,-160),(-110+i*40,-215)],lw=8,col=(.45,.75,1,1)) for i in range(3)]; p.ell(280,-220,44,44,fill=(*BRASS,1),lw=6)
    elif k==1:
        p.line([(-330,200),(0,60),(330,200)],lw=14,col=(.35,.6,.4,1)); 
        for x,h,col in((-60,250,(.93,.94,.95)),(70,150,BRASS)): p.line([(x-14,150),(x-14,95)],lw=9); p.line([(x+14,150),(x+14,95)],lw=9); p.rr(x-34,150-h*.62,68,h*.36,10,fill=(*col,1),lw=6); p.ell(x,150-h*.62-34,38,40,fill=(.98,.97,1,1),lw=6); p.ell(x-12,150-h*.62-38,4,5,fill=(*INK,1),lw=0); p.ell(x+12,150-h*.62-38,4,5,fill=(*INK,1),lw=0)
        p.line([(-28,60),(40,95)],lw=10); p.line([(-74,-22),(-60,-14),(-46,-22)],lw=5); p.line([(58,34),(70,30),(82,34)],lw=5); p.ell(230,-170,52,52,fill=(*BRASS,1),lw=6); [p.line([(230+math.cos(a)*70,-170+math.sin(a)*70),(230+math.cos(a)*98,-170+math.sin(a)*98)],lw=7,col=(*BRASS,1)) for a in [TAU*i/9 for i in range(9)]]
    elif k==2: p.poly([(-130,150),(-130,-30),(0,-140),(130,-30),(130,150)],fill=(*CORAL,1),lw=8); p.rr(-35,40,70,110,4,fill=(*BLUE,1),lw=6); p.rr(-100,-10,50,50,3,fill=(*BRASS,1),lw=5); p.rr(50,-10,50,50,3,fill=(*BRASS,1),lw=5)
    elif k==3: p.smooth([(-120,60),(-60,-90),(60,-90),(120,60),(60,120),(-60,120)],fill=(*TEAL,1),lw=8); p.ell(-40,-10,20,24,fill=(1,1,1,1),lw=5); p.ell(40,-10,20,24,fill=(1,1,1,1),lw=5); p.line([(-50,60),(0,90),(50,60)],lw=8)
    c.restore()
def hand(p,x,y,w,flip=1,r=0):
    c=p.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(flip,1); sk=(*SK[w],1); top=TOP[w]
    p.line([(0,40),(0,1500)],lw=130,col=(*top,1),out=7); p.rr(-78,40,156,46,16,fill=(*dark(top,.12),1),lw=7); p.smooth([(-66,50),(-74,-40),(-30,-84),(44,-78),(72,-20),(62,50)],fill=sk,shade=True,lw=7)
    for i in range(3): p.line([(-22+i*32,-78+abs(i-1)*8),(-20+i*32,-40)],lw=6)
    p.smooth([(-70,0),(-112,-46),(-92,-76),(-48,-34)],fill=sk,lw=7); c.restore()
def plate(c,W,H,t,p01,n,title,icon):
    fill(c,W,H,dark(BLUE,.1),dark(BLUE,.5)); box(c,W,H,True); p=Pen(c,8); k=1+.03*(1-ease(p01*5)); c.scale(k,k)
    p.rr(-520,-400,1040,800,60,fill=(*BRASS,1),shade=True); p.rr(-484,-364,968,728,40,lw=6,ink=dark(BRASS,.5)); [p.ell(x,y,17,17,fill=(*dark(BRASS,.2),1),lw=5) for x in(-450,450) for y in(-330,330)]
    text(c,0,-285,f"KURAL {n}",96,INK); c.save(); c.translate(0,-10); a=ease(p01*3); c.scale(a,a); icon(c,p,t); c.restore()
    for i,l in enumerate(title): text(c,0,212+i*76,l,70,dark((.5,.2,.1),.3),alpha=ease(p01*3-.4*i))
def ic_sun(c,p,t):
    for i in range(12): a=TAU*i/12+t*.5; p.line([(math.cos(a)*112,-30+math.sin(a)*112),(math.cos(a)*150,-30+math.sin(a)*150)],lw=16,col=(*CORAL,1),out=4)
    p.ell(0,-30,88,88,fill=(*CORAL,1),shade=True); p.rr(-240,45,480,110,10,fill=(*BLUE,1),shade=True)
def ic_hush(c,p,t):
    c.save(); c.translate(0,-16); c.scale(1.15,1.15); character(c,"dz",0,0,emo="shock",t=t,headonly=True); c.restore(); p.rr(-38,-40+90,110,46,20,fill=(*CREAM,1),lw=7); p.line([(-24,60),(56,86)],lw=6); p.line([(-24,86),(56,60)],lw=6)
def ic_talk(c,p,t):
    for sg,k in((-1,"bb"),(1,"dz")):
        c.save(); c.translate(sg*300,-8); c.scale(.92,.92); character(c,k,0,0,d=-sg,emo="worry",t=t,headonly=True); c.restore()
    p.smooth([(-150,-100),(0,-140),(150,-100),(160,20),(20,50),(0,96),(-24,50),(-160,20)],fill=(*CREAM,1),lw=8); [p.ell(-60+i*60,-40-10*math.sin(t*5-i),16,16,fill=(*INK,1),lw=0) for i in range(3)]
def watch(c,W,H,t,p01,h):
    rays(c,W,H,t,(.99,.76,.40),(.99,.82,.50)) if h==12 else rays(c,W,H,t*3,(.90,.36,.30),(.96,.46,.36)); box(c,W,H,True); p=Pen(c,10); sh=math.sin(t*46)*9 if h==10 else 0; c.translate(sh,0)
    p.rr(-130,-520,260,1040,30,fill=(.40,.24,.17,1),shade=True); p.ell(0,0,352,352,fill=(*BRASS,1),shade=True); p.ell(0,0,302,302,fill=(*CREAM,1),shade=True)
    for i in range(12): a=TAU*i/12; p.line([(math.sin(a)*262,-math.cos(a)*262),(math.sin(a)*(226 if i%3==0 else 244),-math.cos(a)*(226 if i%3==0 else 244))],lw=14 if i%3==0 else 8)
    a1,a2=(TAU*7/12,0) if h==12 else (TAU*6.8/12,TAU*50/60)
    if h==10: c.set_source_rgba(*CORAL,.4); c.move_to(0,0); c.arc(0,0,262,-TAU/4+a2,-TAU/4+TAU); c.fill()
    a2+=ease(p01)*.12; p.line([(0,0),(math.sin(a1)*140,-math.cos(a1)*140)],lw=24); p.line([(0,0),(math.sin(a2)*214,-math.cos(a2)*214)],lw=16); s=math.floor(t*4)/4*2.2; p.line([(0,0),(math.sin(s)*236,-math.cos(s)*236)],lw=6,col=(*CORAL,1)); p.ell(0,0,18,18,fill=(*CORAL,1),lw=6)
    p.rr(-165,92,330,84,42,fill=(*INK,1),lw=0); text(c,0,134,"12 SAAT" if h==12 else "10 DAKİKA",62,CREAM)
def insert(c,W,H,name,t,p01,mouth=0,emo="neutral"):
    c.save(); e=ease(p01*4)
    if name=="drawing":
        table(c,W,H); box(c,W,H,True); p=Pen(c,7); sheet(p,-450,-340,900,640,-.03); c.save(); c.rotate(-.03); art(p,0,1.12); c.restore(); hand(p,-410,300,"dz",1,.35); hand(p,430,310,"dz",-1,-.35)
    elif name=="rule1": plate(c,W,H,t,p01,1,["Gün batımına kadar","yer değiştirirsiniz"],ic_sun)
    elif name=="rule2": plate(c,W,H,t,p01,2,["Kimseye","söyleyemezsiniz"],ic_hush)
    elif name=="rule3": plate(c,W,H,t,p01,3,["Hiç söylemediğiniz","o cümleyi söyleyin"],ic_talk)
    elif name=="milk":
        fill(c,W,H,(.35,.62,.62),(.25,.50,.52)); box(c,W,H,True); p=Pen(c,9); p.ell(0,330,420,70,fill=(*CREAM,1),shade=True); p.poly([(-150,-220),(150,-220),(118,310),(-118,310)],fill=(.93,.97,1,.65)); p.poly([(-140,-110+math.sin(t*4)*5),(140,-110-math.sin(t*4)*5),(116,300),(-116,300)],fill=(1,1,1,1),shade=True,lw=5); p.ell(0,-220,150,26,lw=8); hand(p,250,240,"dz",1,-.5)
        text(c,0,-390,"kahve değil...",92,CREAM,stroke=7)
    elif name in("watch12","watch10"): watch(c,W,H,t,p01,int(name[5:]))
    elif name=="phone":
        rays(c,W,H,t,(.24,.30,.42),(.28,.35,.48)); box(c,W,H,True); p=Pen(c,9); c.rotate(-.04); hand(p,60,440,"bb",1,-.1); p.rr(-290,-470,580,960,56,fill=(.13,.15,.22,1),shade=True); p.rr(-262,-430,524,880,34,fill=(.90,.94,.98,1),lw=4)
        text(c,0,-370,"NOTLAR",60,BLUE); p.rr(-232,-310,464,330,22,fill=(1,.92,.60,1),lw=6,shade=True)
        for i,l in enumerate(["Öğle yemeğini atla.","Deniz'in boya parası","= 340 TL"]): text(c,0,-240+i*92,l,46,INK,"Baloo",alpha=ease(p01*4-i*.6))
        p.rr(-232,60,464,130,22,fill=(1,1,1,1),lw=5); text(c,0,124,"Diz doktoru: ERTELE",40,(.6,.25,.2),"Baloo"); p.rr(-232,220,464,130,22,fill=(1,1,1,1),lw=5); text(c,0,284,"Yarışma: 24 Mayıs!",40,INK,"Baloo")
    elif name=="drawer":
        table(c,W,H,(.50,.34,.27)); box(c,W,H,True); p=Pen(c,8); o=60*(1-e); c.translate(0,-o); p.rr(-540,-380,1080,760,20,fill=(.36,.24,.20,1),shade=True)
        for i,(x,y,r,k) in enumerate(((-300,-160,-.16,2),(290,-170,.13,3),(-250,170,.10,1),(260,170,-.09,2),(0,-10,-.03,0))):
            a=ease(p01*5-i*.35); c.save(); c.translate(x,y-140*(1-a)); c.rotate(r); 
            if a>0: sheet(p,-215,-165,430,330); c.save(); c.scale(.52,.52); art(p,k,1.0); c.restore(); text(c,-140,-138,f"{i+1}. sınıf",30,CORAL,"Baloo")
            c.restore()
        p.rr(-580,350,1160,120,16,fill=(.60,.42,.32,1),shade=True); p.rr(-90,392,180,30,14,fill=(*BRASS,1))
    elif name=="notebook":
        table(c,W,H,(.72,.50,.32)); box(c,W,H,True); p=Pen(c,8); sheet(p,-500,-430,1000,860,.02); c.rotate(.02)
        for i in range(13): p.line([(-490,-370+i*62),(490,-370+i*62)],lw=2,col=(.55,.70,.85,.7))
        [p.ell(-462,-390+i*78,12,12,fill=(*INK,1),lw=0) for i in range(11)]; c.save(); c.translate(20,-110); art(p,1,1.12); c.restore()
        s="Babam bir gün benimle güler mi?"; text(c,20,250,s,56,BLUE,"Baloo"); p.smooth([(300,320),(318,350),(300,372),(282,350)],fill=(.55,.82,1,.8),lw=4)
    elif name=="carving":
        c.set_source_rgb(*dark(BLUE,.35)); c.paint(); box(c,W,H,True); p=Pen(c,8); p.rr(-1000,-430,2000,800,0,fill=(*BLUE,1),shade=True); p.rr(-560,-330,1120,600,30,fill=(*dark(BLUE,.18),1)); L=(.96,.88,.66)
        for i,(l,z) in enumerate((("KEMAL, 10 YAŞ",112),("“Keşke hemen",92),("büyüsem.”",92))):
            a=ease(p01*3.2-i*.7); text(c,5,-190+i*150+5,l,z,dark(BLUE,.7),alpha=a); text(c,0,-190+i*150,l,z,L,alpha=a)
        gx=-500+1000*((t*.4)%1); glow(c,gx,-30,280,(1,.95,.7),.28); p.rr(-1000,330,2000,60,0,fill=(*CREAM,1),shade=True)
    elif name=="vase":
        fill(c,W,H,(.98,.72,.36),(.93,.52,.36)); box(c,W,H,True); p=Pen(c,9); p.ell(0,300,460,70,fill=(*INK,.25),lw=0); f=ease(p01*3)
        for i,(pts,dx,r) in enumerate((([(-150,-60),(-60,-90),(-20,40),(-90,120),(-190,60)],-170,-.5),([(20,-90),(130,-60),(180,50),(70,110),(30,20)],180,.45),([(-100,110),(0,60),(100,120),(70,200),(-70,200)],0,.05),([(-60,-230),(60,-230),(40,-120),(-40,-110)],60,.9))):
            c.save(); c.translate(dx*f,120*f); c.rotate(r*f); p.poly(pts,fill=(*[TEAL,BLUE,TEAL,CREAM][i],1),shade=True); c.restore()
        for i,x in enumerate((-300,260,-40)): p.line([(x,300),(x+30,200),(x+90,150-40*i)],lw=10,col=(.3,.55,.35,1),out=3); p.ell(x+90,150-40*i,38,38,fill=(*CORAL,1)); p.ell(x+90,150-40*i,13,13,fill=(*BRASS,1),lw=4)
        text(c,0,-370,"ŞANGIR!",150,CREAM,stroke=10,rot=-.06)
    elif name=="msg":
        rays(c,W,H,t,(.93,.42,.50),(.97,.50,.56)); box(c,W,H,True); p=Pen(c,9); c.rotate(.04); hand(p,-40,440,"el",1,.1); p.rr(-300,-480,600,960,56,fill=(.13,.15,.22,1),shade=True); p.rr(-272,-440,544,880,34,fill=(.93,.95,.98,1),lw=4); text(c,0,-380,"Okul Müdürü",56,INK)
        a=ease(p01*4); p.rr(-190,-290,440,240,34,fill=(.55,.85,.62,1),lw=6); text(c,30,-220,"Naber kral!",52,INK,"Baloo"); text(c,30,-130,"Yarın tatil mi olsa?",44,INK,"Baloo",alpha=a); p.rr(-250,0,440,150,34,fill=(1,1,1,1),lw=6); text(c,-30,74,"Elif?!?!",64,CORAL,"Baloo",alpha=ease(p01*4-1.2))
    c.restore()
def swap(c,W,H,t,p01,a,b):
    rays(c,W,H,t*9,BLUE,lite(BLUE,.16),18); c.save(); box(c,W,H); glow(c,0,0,520,(1,.92,.6),.9); th=ease(p01)*TAU*1.5
    for k,ph in((a,0),(b,TAU/2)):
        c.save(); an=th+ph+TAU/2; c.translate(math.cos(an)*340,math.sin(an)*250); c.rotate(math.sin(t*22)*.18); s=(1.12+.16*math.sin(an))*(1 if W>H else 1.55); c.scale(s,s); character(c,k,0,0,emo="shock",mouth=.9,t=t,headonly=True,d=1 if math.cos(an)<0 else -1,soul=b if (k==a) == (p01>.5) else a); c.restore()
    rnd=random.Random(2)
    for i in range(46):
        an=rnd.random()*TAU+t*2; r=(rnd.random()+p01*1.3)%1.3*620; c.save(); c.translate(math.cos(an)*r,math.sin(an)*r); c.rotate(t*5+i); c.set_source_rgb(*[BRASS,CORAL,CREAM,TEAL][i%4]); c.rectangle(-13,-9,26,18); c.fill(); c.restore()
    c.restore()
def logo_mark(c,s=1,t=0,mouth=0,emo="happy"): c.save(); c.scale(s,s); door(c,0,330,t=t,mouth=mouth,emo=emo); c.restore()
def wordmark(c,x,y,s,col=(.99,.80,.32)):
    c.save(); c.translate(x,y); c.scale(s,s); text(c,6,10,"KEŞKE",250,INK,stroke=26); text(c,0,0,"KEŞKE",250,col,stroke=20); text(c,4,205,"KAPISI",176,INK,stroke=22); text(c,0,197,"KAPISI",176,CREAM,stroke=17); c.restore()
def title(c,W,H,t,p01):
    rays(c,W,H,t,(.08,.40,.44),(.10,.47,.50)); c.save(); box(c,W,H); a=1+.18*math.sin(min(1,p01*4)*math.pi)*(1-p01)
    if W>H: c.save(); c.translate(-390,40); logo_mark(c,.98*a,t); c.restore(); wordmark(c,270,-90,.98)
    else: c.save(); c.translate(0,-160); logo_mark(c,.8*a,t); c.restore(); wordmark(c,0,300,.8)
    c.restore()
def chapter(c,W,H,t,p01,n,name):
    rays(c,W,H,t,BLUE,lite(BLUE,.07)); c.save(); box(c,W,H); p=Pen(c,8); e=ease(p01*5); c.translate(0,60*(1-e)); p.rr(-560,-210,1120,420,40,fill=(*CREAM,1),shade=True); p.rr(-535,-185,1070,370,28,lw=5,ink=BRASS); text(c,0,-95,f"{n}. BÖLÜM",78,CORAL); text(c,0,55,name,150,INK); c.save(); c.translate(0,-275); tokmak(c,0,0,.75,t,0,"happy"); c.restore(); c.restore()
def subscribe(c,W,H,t):
    c.save(); box(c,W,H); y=-395 if W>H else 560; k=1+.05*math.sin(t*7); c.translate(0 if W<H else -600,y); c.scale(k,k); p=Pen(c,8); p.rr(-260,-60,520,120,60,fill=(.90,.20,.20,1),shade=True); text(c,0,0,"ABONE OL" if W>H else "TAKİP ET",72,(1,1,1)); c.restore()
