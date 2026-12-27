"""Ayrıntı çekimleri, bölüm kartları, beden değiştirme geçişi ve logo."""
from engine import *
from engine import _hand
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
    text(c,0,-285,f"KURAL {n}",96,INK); c.save(); c.translate(0,-10); a=max(.05,ease(p01*3)); c.scale(a,a); icon(c,p,t); c.restore()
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
    a1,a2=(TAU*6/12,0) if h==1 else (TAU*7/12,0) if h==12 else (TAU*6.8/12,TAU*50/60)
    if h==10: c.set_source_rgba(*CORAL,.4); c.move_to(0,0); c.arc(0,0,262,-TAU/4+a2,-TAU/4+TAU); c.fill()
    a2+=ease(p01)*.12; p.line([(0,0),(math.sin(a1)*140,-math.cos(a1)*140)],lw=24); p.line([(0,0),(math.sin(a2)*214,-math.cos(a2)*214)],lw=16); s=math.floor(t*4)/4*2.2; p.line([(0,0),(math.sin(s)*236,-math.cos(s)*236)],lw=6,col=(*CORAL,1)); p.ell(0,0,18,18,fill=(*CORAL,1),lw=6)
    p.rr(-165,92,330,84,42,fill=(*INK,1),lw=0); text(c,0,134,"1 SAAT" if h==1 else "12 SAAT" if h==12 else "10 DAKİKA",62,CREAM)
def insert(c,W,H,name,t,p01,mouth=0,emo="neutral"):
    c.save(); e=ease(p01*4)
    if name in("f1","f2","f3","borek","corner","photo","plates","bike","watch1","family","sunset","oldphoto"): insert2(c,W,H,name,t,p01)
    elif name in INS4: insert4(c,W,H,name,t,p01)
    elif name in INS3: insert3(c,W,H,name,t,p01)
    elif name=="drawing":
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
def fam(c,p,a,who=(("bb",-300,.86),("an",-110,.86),("el",95,.95),("dz",290,.95)),y=300,hole="el",t=0,emo="happy"):
    """aile fotoğrafı; hole kişisi a saydamlığında"""
    for w,x,s in who:
        c.push_group(); character(c,w,x,y,d=1 if x<0 else -1,t=t,emo=emo,s=s); c.pop_group_to_source(); c.paint_with_alpha(a if w==hole else 1)
    if a<.99:
        x=[q[1] for q in who if q[0]==hole][0]; c.save(); c.set_dash([16,14]); c.set_line_width(6); c.set_source_rgba(1,1,1,.75*(1-a)); c.translate(x,y-300); c.scale(1,1.12); c.arc(0,0,92,0,TAU); c.restore(); c.stroke()
def photo(c,p,a,t,title="AİLEMİZ",col=BRASS):
    p.rr(-520,-420,1040,840,20,fill=(*col,1),shade=True); c.save(); p.rr(-470,-370,940,740,8,lw=6); c.rectangle(-470,-370,940,740); c.clip(); grad(c,-470,-370,940,740,(.99,.82,.55),(.93,.56,.44)); fam(c,p,a,t=t,y=345); c.restore(); p.rr(-470,-370,940,740,8,lw=6)
    p.rr(-170,378,340,70,16,fill=(*CREAM,1),lw=6); text(c,0,413,title,50,INK)
def borek(p,x,y,s=1,corner=True,rest=True):
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); G=(.93,.66,.28)
    if rest: p.rr(-430,-270,860,540,36,fill=(.42,.45,.55,1),shade=True)
    for i in range(4):
        for j in range(3):
            if (i,j)==(3,0):
                if not corner: continue
            elif not rest: continue
            X,Y=-395+i*200,-238+j*162; p.rr(X,Y,186,148,16,fill=(*mix(G,(.80,.44,.18),((i*7+j*5)%4)/8),1),shade=True,lw=6); [p.ell(X+30+(k*53)%130,Y+28+(k*37)%92,7,4,fill=(*CREAM,1),lw=2) for k in range(7)]
    c.restore()
def ic_forget(c,p,t):
    c.save(); c.translate(0,-50); c.scale(.86,.86); c.push_group(); character(c,"el",0,0,emo="worry",t=t,headonly=True); c.pop_group_to_source(); c.paint_with_alpha(.35+.3*math.sin(t*3)); c.restore(); [text(c,sg*280,-20,"?",230,CORAL,stroke=10) for sg in(-1,1)]
def ic_name(c,p,t):
    p.smooth([(-270,-110),(0,-150),(270,-110),(280,30),(40,70),(-10,125),(-40,70),(-280,30)],fill=(*CREAM,1),lw=8); text(c,0,-35,"E _ _ _",120,INK); p.line([(-250,80),(250,-130)],lw=22,col=(*CORAL,1),out=5)
def ic_call(c,p,t):
    ic_sun(c,p,t); p.smooth([(150,-150),(260,-170),(370,-150),(375,-60),(270,-40),(215,-5),(215,-42),(150,-60)],fill=(*CREAM,1),lw=7); text(c,262,-104,"Elif!",62,INK)
def insert2(c,W,H,name,t,p01):
    p=Pen(c,8); e=ease(p01*4)
    if name=="f1": plate(c,W,H,t,p01,1,["Seni tanıyan herkes","seni unutur"],ic_forget)
    elif name=="f2": plate(c,W,H,t,p01,2,["Adını kimseye","söyleyemezsin"],ic_name)
    elif name=="f3": plate(c,W,H,t,p01,3,["Gün batımından önce","biri adını söylemeli"],ic_call)
    elif name in("borek","corner"):
        table(c,W,H,(.72,.50,.32)); box(c,W,H,True)
        if name=="borek":
            borek(p,0,30,1.12); k=1+.05*math.sin(t*8); x,y=430,-300; c.save(); c.translate(x,y); c.scale(k,k); p.poly([(40,-60),(-60,30),(-20,34),(-90,96),(8,60),(24,92),(74,-30)],fill=(*CORAL,1)); c.restore(); text(c,520,-395,"KÖŞE!",96,CREAM,stroke=9)
        else: p.ell(0,20,400,330,fill=(*CREAM,1),shade=True); p.ell(0,20,300,240,lw=5,ink=dark(CREAM,.3)); borek(p,-485,260,1.6,rest=False); p.line([(-560,-190),(-560,260)],lw=26,col=(.80,.84,.90,1),out=6); [p.line([(-600+i*40,-260),(-600+i*40,-170)],lw=12,col=(.80,.84,.90,1),out=5) for i in range(3)]
        for i in range(3): c.set_source_rgba(1,1,1,.35); c.set_line_width(14); X=-140+i*140; c.move_to(X,-250); c.curve_to(X+40*math.sin(t*3+i),-310,X-40*math.sin(t*3+i),-350,X+20,-420); c.stroke()
    elif name=="photo": fill(c,W,H,(.80,.60,.45),(.62,.42,.34)); box(c,W,H,True); c.translate(0,-45); c.scale(.9,.9); c.rotate(-.02); photo(c,p,0,t)
    elif name=="plates":
        table(c,W,H,(.72,.50,.32)); box(c,W,H,True)
        for i in range(4):
            X=-510+i*340; q=i==3
            if q: glow(c,X,0,300,(1,.95,.6),.6+.2*math.sin(t*5))
            p.ell(X,0,150,150,fill=(*CREAM,1),shade=True); p.ell(X,0,104,104,lw=5,ink=[BLUE,TEAL,BRASS,CORAL][i]); p.line([(X-150,170),(X+150,170)],lw=14,col=(.80,.84,.90,1),out=5)
            text(c,X,-250,["Selin","Kemal","Deniz","???"][i],66,CREAM if not q else (1,.93,.35),stroke=8)
    elif name=="bike":
        fill(c,W,H,(.99,.80,.50),(.95,.58,.42)); box(c,W,H,True); p.rr(-1500,330,3000,900,0,fill=(.55,.50,.62,1)); d=math.sin(t*7)*5; c.translate(0,d)
        for X in(-190,230): p.ell(X,240,120,120,lw=16); a=t*6; [p.line([(X,240),(X+math.cos(a+k*TAU/6)*112,240+math.sin(a+k*TAU/6)*112)],lw=4) for k in range(6)]
        p.line([(-190,240),(-60,60),(150,60),(20,240),(-190,240)],lw=18,col=(*CORAL,1)); p.line([(-60,60),(20,240)],lw=18,col=(*CORAL,1)); p.line([(230,240),(150,60),(130,-20),(200,-40)],lw=16,col=(*CORAL,1))
        character(c,"cn",-20,190,d=1,t=t,emo="happy",mouth=.5,s=1.35)
        c.push_group(); character(c,"el",-420,330,d=1,t=t,emo="happy",s=1.45,walk=1); c.pop_group_to_source(); c.paint_with_alpha(.30+.08*math.sin(t*4))
    elif name=="watch1": watch(c,W,H,t,p01,1)
    elif name=="family":
        table(c,W,H); box(c,W,H,True); sheet(p,-500,-370,1000,700,-.02); c.rotate(-.02); p.line([(-460,270),(460,270)],lw=16,col=(.4,.68,.4,1),out=0); p.ell(370,-250,56,56,fill=(*BRASS,1),lw=6)
        for w,x,h in(("bb",-330,1.15),("an",-130,1.05),("dz",290,.8)):
            c.save(); c.translate(x,262); c.scale(h,h); top=TOP[w]; [p.line([(q,0),(q,-90)],lw=12) for q in(-22,22)]; p.poly([(-52,-90),(52,-90),(36,-230),(-36,-230)],fill=(*top,1),lw=7); p.line([(-40,-205),(-92,-150)],lw=10); p.line([(40,-205),(92,-150)],lw=10); p.ell(0,-292,60,62,fill=(1,1,1,1),lw=7); [p.ell(q,-296,6,8,fill=(*INK,1),lw=0) for q in(-20,20)]; p.line([(-22,-272),(0,-260),(22,-272)],lw=6); p.smooth([(-60,-310),(-46,-366),(0,-378),(46,-366),(60,-310),(0,-340)],fill=(*HAIR[w][:3],1) if not isinstance(HAIR[w][0],tuple) else (*INK,1),lw=6); c.restore()
        c.save(); c.set_dash([18,14]); c.set_line_width(7); c.set_source_rgba(*INK,.55); c.arc(85,-30,62,0,TAU); c.stroke(); c.move_to(85,34); c.line_to(85,180); c.stroke(); c.restore(); a=ease(p01*2.2); p.line([(120,-84),(150,-84+70*a),(140,-84+150*a+.1)],lw=16,col=(.86,.22,.14,1),out=0); hand(p,-440,330,"dz",1,.35)
    elif name=="sunset":
        fill(c,W,H,(.36,.18,.50),(.98,.50,.30)); box(c,W,H,True); y=40+170*p01; glow(c,0,y,700,(1,.80,.40),.9); p.ell(0,y,210,210,fill=(1,.72,.26,1),lw=0); rnd=random.Random(4); X=-1500
        while X<1500: w=rnd.uniform(130,240); h=rnd.uniform(60,210); p.rr(X,230-h*.4,w+6,1200,0,fill=(.17,.08,.30,1),lw=0); [p.rr(X+w*.3,270+k*80,26,34,3,fill=(1,.8,.4,1),lw=0) for k in range(2)]; X+=w
        k=1+.06*math.sin(t*16); c.save(); c.translate(0,-330); c.scale(k,k); text(c,0,0,"SON SANİYELER!",130,CREAM,stroke=12); c.restore()
    elif name=="oldphoto":
        table(c,W,H,(.50,.34,.27)); box(c,W,H,True); c.rotate(.03); p.rr(-420,-430,840,900,10,fill=(.96,.90,.76,1),shade=True); c.save(); c.rectangle(-370,-380,740,660); c.clip(); c.push_group(); grad(c,-370,-380,740,660,(.86,.76,.56),(.70,.55,.38)); door(c,235,250,t=0,s=.74); character(c,"dz",-190,240,d=1,emo="happy",s=1.25); character(c,"og",25,240,d=-1,emo="happy",s=.88); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.80,.60,.36,.85); c.paint(); c.pop_group_to_source(); c.paint(); c.restore(); p.rr(-370,-380,740,660,4,lw=7); hand(p,-430,430,"el",1,.35)
        text(c,0,370,"Kemal ve ...",74,(.40,.26,.20),"Baloo")
def cal(c,p,y0,n,note,first=1,mark=None,a=1):
    """takvim yaprağı: y0 kaydırma"""
    p.rr(-430,-3000,860,9000,0,fill=(*CREAM,1),lw=7)
    for k in range(n):
        Y=y0+k*128; 
        if not -1500<Y<1500: continue
        p.line([(-400,Y+58),(400,Y+58)],lw=3,col=(.55,.60,.75,.7)); p.rr(-392,Y-42,118,84,14,fill=(*(CORAL if k%7==6 else BLUE),1),lw=5); text(c,-333,Y,str((first+k-1)%30+1),58,CREAM)
        if k==mark: 
            if a>0: c.save(); c.rectangle(-250,Y-70,640*a,140); c.clip(); text(c,40,Y,"Geldiler!",96,(.90,.22,.16),"Baloo"); c.restore()
        elif mark is None or k<mark: text(c,45,Y,note,62,(.30,.28,.42),"Baloo")
def insert3(c,W,H,name,t,p01):
    p=Pen(c,8); e=ease(p01*4); q=math.floor(t*12)/12
    if name=="povball":
        c.set_source_rgb(.30,.25,.38); c.paint(); c.save(); z=1.95+.10*p01; c.translate(W/2,H*.40); c.scale(z,z); c.translate(-1085,-740); c.save(); c.scale(.5,.5); c.set_source_surface(background("street",7)); c.paint(); c.restore()
        character(c,"cn",1210,GY,d=-1,t=t,emo="shock" if p01>.45 else "worry",seed=4); character(c,"dz",980,GY,d=1,t=t,emo="shock",seed=2); c.restore()
        b=math.sin(q*3)*6; c.translate(W/2,H-330+b); c.scale(1.35,1.35); ball(p,-150,-40,170,(1,1,1),False,.3,0); hand(p,-270,120,"rz",1,.42); hand(p,300,140,"rz",-1,-.30)
        o=1-ease((p01-.02)/.30); c.identity_matrix() # göz kapakları
        if o>0: c.set_source_rgb(.05,.02,.10); [(c.new_path(),c.move_to(0,y),c.curve_to(W*.3,y+s*H*.62*o,W*.7,y+s*H*.62*o,W,y),c.close_path(),c.fill()) for y,s in((0,1),(H,-1))]
    elif name=="plate":
        fill(c,W,H,(.40,.24,.18),(.26,.15,.13)); box(c,W,H,True); [p.rr(x,-1500,190,3000,10,fill=(.50,.31,.22,1),shade=True,lw=5) for x in range(-950,950,196)]
        k=1+.05*p01; c.scale(k,k); p.rr(-390,-170,780,320,30,fill=(*BRASS,1),shade=True); p.rr(-360,-140,720,260,20,lw=5,ink=dark(BRASS,.5)); [p.ell(x,-10,13,13,fill=(*dark(BRASS,.3),1),lw=4) for x in(-335,335)]; text(c,0,-50,"RIZA DEMİR",112,INK); text(c,0,62,"RAHATSIZ ETMEYİN",56,(.60,.12,.10)); p.ell(0,280,54,54,fill=(*dark(BRASS,.1),1),shade=True); p.ell(0,280,24,24,fill=(*CREAM,1),lw=5)
        c.save(); c.rotate(.35); c.translate(150,-330); [p.line([(0,0),(math.cos(a)*170,math.sin(a)*130)],lw=2,col=(1,1,1,.45)) for a in(.2,.7,1.2,1.7)]; c.restore()
    elif name=="shelf":
        fill(c,W,H,(.40,.25,.18),(.24,.14,.12)); box(c,W,H,True); c.translate(0,430-900*ease(p01*1.15-.05)); shelf(p,-520,-330,1040,3,4,128,390); glow(c,0,250,760,(1,.85,.5),.16)
    elif name=="patch":
        fill(c,W,H,(.98,.74,.38),(.90,.50,.32)); box(c,W,H,True); k=1+.12*p01; c.scale(k,k); glow(c,0,0,560,(1,.95,.7),.7); ball(p,-20,10,380,(1,1,1),True,.0,0)
        if p01>.45: a=ease((p01-.45)*5); c.save(); c.translate(230,330+(1-a)*300); c.rotate(.12); p.line([(0,-140),(-40,-250)],lw=6); p.rr(-200,-140,400,240,14,fill=(1,.93,.55,1),shade=True); [p.line([(-150,-80+i*50),(150-i*40,-80+i*50)],lw=9,col=(.35,.35,.5,.8)) for i in range(4)]; c.restore()
    elif name=="note":
        table(c,W,H,(.62,.40,.27)); box(c,W,H,True); c.rotate(-.04); k=1+.05*p01; c.scale(k,k); sheet(p,-430,-360,860,700,0,(1,.93,.55)); p.ell(0,-300,26,26,fill=(*CORAL,1),lw=5)
        for j,l in enumerate(("Tamir ettim.","Kapıyı çalarlarsa","vereceğim.")): 
            a=ease(p01*4.5-j*1.0); Y=-150+j*135; c.save(); c.rectangle(-420,Y-80,840*a,160); c.clip(); text(c,0,Y,l,104,(.20,.18,.42),"Baloo"); c.restore()
        text(c,250,285,"— Rıza",64,(.55,.20,.16),"Baloo",alpha=ease(p01*4-3)); hand(p,-400,420,"rz",1,.40)
    elif name=="tea":
        table(c,W,H,(.66,.44,.28)); box(c,W,H,True); glow(c,-60,0,700,(1,.90,.6),.35); p.ell(-10,150,440,300,fill=(.93,.90,.84,1),shade=True); p.ell(-10,150,390,262,lw=5,ink=(.80,.35,.30))
        for x,f in((-190,1),(180,0)):
            p.ell(x,270,150,56,fill=(*CREAM,1),shade=True); G=[(x-88,-90),(x+88,-90),(x+58,60),(x+80,190),(x+52,262),(x-52,262),(x-80,190),(x-58,60)]; p.smooth(G,fill=(.90,.96,1,.75),lw=8,k=.12)
            if f: p.smooth([(x-78,-30),(x+78,-30),(x+54,62),(x+72,188),(x+46,250),(x-46,250),(x-72,188),(x-54,62)],fill=(.80,.26,.10,.95),lw=0,k=.12); [(c.set_source_rgba(1,1,1,.45),c.set_line_width(13),c.move_to(x+o,-130),c.curve_to(x+o+34*math.sin(t*3+o),-190,x+o-34*math.sin(t*3+o),-240,x+o+14,-310),c.stroke()) for o in(-34,34)]
            else: p.line([(x-60,-60),(x-44,40)],lw=8,col=(1,1,1,.9)); text(c,x,-170,"boş",70,CREAM,"Baloo",stroke=7,alpha=ease(p01*4-1.6))
    elif name in("cal1","cal2","cal3"):
        fill(c,W,H,(.55,.52,.38),(.40,.35,.27)); box(c,W,H,True); c.rotate(-.015)
        if name=="cal1": cal(c,p,-230-60*p01,14,"Kimse gelmedi."); p.rr(-460,-620,920,300,24,fill=(*CORAL,1),shade=True); text(c,0,-430,"TAKVİM",130,CREAM,stroke=8)
        elif name=="cal2": cal(c,p,-300-1500*p01,40,"Kimse gelmedi.")
        else: cal(c,p,-300-5200*ease(p01*1.1),70,"Kimse gelmedi.",9); a=ease(p01*5-1); c.save(); c.translate(0,-20); c.rotate(-.06); c.scale(a+.01,a+.01); p.rr(-400,-150,800,300,40,fill=(*INK,.94),lw=0); text(c,0,0,"214 GÜN",210,(1,.92,.30)); c.restore()
    elif name=="write":
        fill(c,W,H,(.95,.62,.36),(.72,.38,.34)); box(c,W,H,True); c.rotate(-.015); a=ease((p01-.25)/.5); cal(c,p,-330,14,"Kimse gelmedi.",14,5,a); glow(c,40,310,420,(1,.85,.4),.35*a); X=-240+560*a; hand(p,X+120,470+10*math.sin(t*20)*(0<a<1),"rz",-1,-.35); p.line([(X+20,335),(X+100,440)],lw=22,col=(*BLUE,1),out=6)
    elif name=="dawn":
        u=ease((p01-.42)/.12); c.save(); z=1.72+.12*p01; c.translate(W/2,H*.44); c.scale(z,z); c.translate(-800,-(1078-.56*H/z)); c.save(); c.scale(.5,.5); c.set_source_surface(background("oda",0)); c.paint(); c.restore(); glow(c,460,360,700,(1,.85,.5),.35+.2*p01)
        pr=Pen(c,6); pr.rr(815,235,170,215,8,fill=(*CREAM,1),shade=True); pr.rr(815,235,170,46,8,fill=(*CORAL,1)); text(c,900,365,"Geldiler!",38,(.90,.22,.16),"Baloo"); character(c,"rz",740,GY,d=1,t=t,emo="shock" if u>.5 else "neutral",s=.92); c.restore()
        if u>0: c.save(); c.translate(W*.30,H*.17); c.scale(u*(1+.04*math.sin(t*12)),u*(1+.04*math.sin(t*12))+.001); text(c,0,0,"?!",300,(1,.92,.30),stroke=18); c.restore()
    elif name=="balls":
        c.set_source_rgb(.30,.25,.38); c.paint(); c.save(); z=1.75+.10*p01; c.translate(W/2,H*.46); c.scale(z,z); c.translate(-620,-700); c.save(); c.scale(.5,.5); c.set_source_surface(background("street",7)); c.paint(); c.restore(); pr=Pen(c,6); pr.rr(400,380,440,640,10,fill=(.36,.22,.17,1),shade=True); pr.rr(430,410,380,610,8,fill=(1,.86,.55,1)); glow(c,620,700,420,(1,.95,.7),.7); character(c,"rz",620,GY,d=1,t=t,emo="happy",s=1.0); rnd=random.Random(3)
        for k in range(12): r=44; X=620+(-150+(k%4)*100+(50 if k//4%2 else 0))*.92; Y=905-(k//4)*66+math.sin(t*7+k)*4; ball(pr,X,Y,r,BALLC[k],k%2==0,k*.8+t*.6,k)
        c.restore()
RULES={1:"Kahvaltı beş dakika sürer.",9:"Evde koşmak yok.",20:"Sofrada konuşmak yok.",40:"Bu evde kimse ağlamaz."}
def simit(p,x,y,s=1):
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.arc(0,0,62,.35,TAU-.05); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke_preserve(); c.set_source_rgb(.80,.44,.16); c.set_line_width(40); c.stroke(); c.arc(-4,-5,62,.4,TAU-.1); c.set_source_rgba(1,.74,.36,.8); c.set_line_width(12); c.stroke()
    rnd=random.Random(2)
    for k in range(34): a=rnd.uniform(.4,TAU-.15); r=62+rnd.uniform(-14,14); p.line([(math.cos(a)*r,math.sin(a)*r),(math.cos(a)*r+4,math.sin(a)*r+3)],lw=6,col=(1,.93,.72,1))
    c.restore()
def paper(p,x=-470,w=940,old=False):
    c=p.c; c.save(); c.set_source_rgba(*INK,.35); c.rectangle(x+16,-3000,w,6000); c.fill(); c.restore(); p.rr(x,-3000,w,6000,0,fill=((.93,.83,.62,1) if old else (.985,.965,.90,1)),lw=7); p.line([(x+118,-3000),(x+118,3000)],lw=4,col=(.92,.35,.35,.7))
def rulepage(c,p,top,strike=0,sp=118):
    """top: hangi kuraldan başlanıyor (kesirli); strike: kaç kuralın üstü çizili"""
    paper(p)
    for k in range(1,41):
        Y=-330+(k-top)*sp
        if not -1500<Y<1500: continue
        p.line([(-466,Y+48),(466,Y+48)],lw=3,col=(.50,.60,.82,.55)); text(c,-408,Y,f"{k}.",66,(.16,.12,.42),"Hand"); rnd=random.Random(k*7)
        if k in RULES:
            wd=text(c,-330,Y,RULES[k],78,(.12,.06,.38),"Hand",anchor=0)
            if k==40: [p.line([(-330,Y+44+o),(-330+wd,Y+40+o)],lw=6,col=(.85,.12,.16,1)) for o in(0,16)]
        else: # okunmayan karalama
            n=rnd.randint(16,30); q=[(-325+j*20,Y+rnd.uniform(-16,16)*(1.4 if rnd.random()<.2 else .8)) for j in range(n)]
            for lw,a in((17,.10),(11,.16),(6,.34)): p.line(q,lw=lw,col=(.20,.16,.42,a))
        if k<strike+1: u=min(1,strike+1-k); p.line([(-345,Y+4),(-345+760*u,Y-8)],lw=13,col=(.92,.16,.20,.95))
def pencil(p,q,col=(.28,.28,.36,.95),lw=9): p.line(q,lw=lw,col=col)
def keyart(p,x,y,s=1):
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); G=(.93,.62,.10,1); p.ell(-90,0,52,50,lw=17,ink=G[:3]); [p.line(q,lw=17,col=G) for q in([(-38,0),(120,4)],[(84,4),(84,46)],[(116,4),(116,40)])]; c.restore()
def insert4(c,W,H,name,t,p01):
    p=Pen(c,8); q=math.floor(t*12)/12
    if name=="povsimit":
        c.set_source_rgb(.35,.62,.62); c.paint(); c.save(); z=2.15+.12*p01; c.translate(W/2,H*.40); c.scale(z,z); c.translate(-930,-700); c.save(); c.scale(.5,.5); c.set_source_surface(background("kitchen",7)); c.paint(); c.restore()
        character(c,"zy",1090,GY,d=-1,t=t,emo="worry",seed=4); character(c,"mt",890,GY,d=1,t=t,emo="shock" if p01<.5 else "worry",seed=2); pr=Pen(c,5); simit(pr,930+(-12 if p01>.5 else 0),838,.62); _hand(pr,890,846,19,"fist",0); _hand(pr,968,848,19,"fist",math.pi); tabletop(c,pr,890); c.restore()
        c.save(); c.translate(W/2,H-200+5*math.sin(q*3)); c.scale(1.3,1.3); hand(p,-300,70,"hk",1,.42); hand(p,300,80,"hk",-1,-.38); c.restore()
        o=1-ease((p01-.02)/.28)
        if o>0: c.set_source_rgb(.05,.02,.10); [(c.new_path(),c.move_to(0,y),c.curve_to(W*.3,y+s*H*.62*o,W*.7,y+s*H*.62*o,W,y),c.close_path(),c.fill()) for y,s in((0,1),(H,-1))]
    elif name=="redbook":
        rays(c,W,H,t,(.98,.72,.34),(1,.80,.44),16); box(c,W,H,True); glow(c,0,0,620,(1,.97,.75),.7); a=ease(p01*3.5); c.translate(0,(1-a)*700); c.rotate(-.05+.02*math.sin(q*2)); k=1+.05*p01; c.scale(k,k)
        p.rr(-318,-392,660,820,22,fill=(.95,.92,.84,1),lw=7); [p.line([(345,-370+j*1),(345,-370+j*1)],lw=1) for j in(0,)]; p.rr(-340,-410,660,820,26,fill=(.80,.12,.16,1),shade=True); p.rr(-340,-410,90,820,20,fill=(.58,.07,.13,1),lw=6); p.rr(220,-410,34,820,0,fill=(.18,.08,.18,1),lw=5); p.rr(-215,-250,400,240,16,fill=(*CREAM,1),lw=7,shade=True); text(c,-15,-175,"EV",120,INK); text(c,-15,-70,"KURALLARI",76,INK)
        hand(p,-380,330,"zy",1,.30); hand(p,380,330,"zy",-1,-.30)
    elif name in("rules1","rules2","rules3","rules4","strike"):
        table(c,W,H,(.60,.38,.25)); box(c,W,H,True); c.rotate(-.02); e=ease(p01*1.5)
        if name=="strike": u=max(0,(p01-.08)/.86); n=u*u*40; tp=max(1,n-3.0) if n<36 else 33+ease((n-36)/4)*1.5; rulepage(c,p,tp,n); f=n%1; Y=-330+(int(n)+1-tp)*118; hand(p,-345+760*f+60,Y+160,"hk",-1,-.35); p.line([(-345+760*f,Y),(-345+760*f+56,Y+100)],lw=26,col=(.92,.16,.20,1),out=6)
        else:
            a,b=dict(rules1=(1,2.2),rules2=(2.2,6.8),rules3=(6.8,17.8),rules4=(17.8,36.6))[name]; rulepage(c,p,a+(b-a)*e); r=dict(rules2=9,rules3=20,rules4=40).get(name)
            if r: # vurgu
                c.save(); Y=-330+(r-(a+(b-a)*e))*118; c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgba(1,.88,.25,.75*ease(p01*4-1.6)); c.rectangle(-345,Y-48,780*ease(p01*4-1.6),92); c.fill(); c.restore()
    elif name=="keydraw":
        table(c,W,H,(.60,.38,.25)); box(c,W,H,True); k=1.15+.35*ease(p01*1.2); c.scale(k,k); c.translate(-40*ease(p01),0); c.rotate(-.02); paper(p); [p.line([(-466,-900+j*118),(466,-900+j*118)],lw=3,col=(.50,.60,.82,.5)) for j in range(20)]; text(c,-100,-215,"40.  Bu evde kimse ağlamaz.",74,(.12,.06,.38),"Hand"); [p.line([(-330,-168+o),(270,-172+o)],lw=6,col=(.85,.12,.16,1)) for o in(0,16)]; keyart(p,40,60,1.35); glow(c,40,60,300,(1,.9,.4),.25)
    elif name=="strip":
        table(c,W,H,(.60,.38,.25)); box(c,W,H,True); c.rotate(.015); paper(p); a=[ease(p01*4-j*1.1) for j in range(3)]
        for j,(y,cl) in enumerate(((-330,(.93,.62,.10)),(-20,(.20,.55,.85)),(290,(.30,.65,.35)))):
            if a[j]<=0: continue
            c.save(); c.translate(30,y); c.scale(.6+.4*a[j],.6+.4*a[j])
            if j==0: keyart(p,-10,0,1.25); [p.line([(170+o*34,-46-o*8),(192+o*34,0),(170+o*34,46+o*8)],lw=9,col=(*cl,1)) for o in range(3)]
            elif j==1: p.ell(0,0,112,108,fill=(1,1,1,.7),lw=12,ink=cl); [p.ell(x,-22,10,14,fill=(*cl,1),lw=0) for x in(-40,40)]; p.line([(-24,40),(24,40)],lw=10,col=(*cl,1)); p.line([(4,92),(4,14)],lw=22,col=(*cl,1)); text(c,215,-30,"Şşş!",92,cl,"Hand")
            else: p.poly([(-150,-30),(150,-30),(130,110),(-130,110)],fill=(.96,.78,.50,.9),lw=11,ink=cl); p.ell(-60,-54,44,44,fill=(.95,.40,.34,1),lw=9,ink=cl); p.poly([(20,-34),(20,-110),(96,-110),(96,-34)],fill=(.35,.62,.92,1),lw=9,ink=cl); p.line([(-150,-30),(150,-30)],lw=12,col=(*cl,1))
            c.restore()
            if j<2 and a[j+1]>.2: p.line([(-330,y+60),(-360,y+140),(-330,y+215)],lw=12,col=(.28,.28,.36,.9)); p.line([(-362,y+190),(-328,y+218),(-318,y+176)],lw=12,col=(.28,.28,.36,.9))
    elif name=="firstpage":
        table(c,W,H,(.42,.27,.20)); box(c,W,H,True); k=1+.09*p01; c.scale(k,k); c.rotate(-.03); paper(p,old=True); [p.line([(-466,-900+j*118),(466,-900+j*118)],lw=3,col=(.55,.45,.35,.45)) for j in range(20)]
        for x,y,r in((250,-420,120),(-250,420,150),(330,300,70)): glow(c,x,y,r,(.62,.42,.20),.28)
        a=ease(p01*3); c.save(); c.rectangle(-460,-500,930*a,420); c.clip(); text(c,40,-300,"Haluk",190,(.16,.18,.52),"Hand",rot=-.03); c.restore(); text(c,50,-130,"8 yaşında",112,(.16,.18,.52),"Hand",alpha=ease(p01*3-1))
        c.save(); c.translate(40,150); G=(.34,.30,.36); p.ell(0,0,118,114,lw=10,ink=G); [p.line([(-100+j*28,-62),(-88+j*28,-128+abs(j-3)*8)],lw=9,col=(*G,1)) for j in range(8)]; [p.ell(x,-14,10,14,fill=(*G,1),lw=0) for x in(-42,42)]; p.line([(-38,60),(0,34),(38,60)],lw=9,col=(*G,1)); y=8+((q*40)%60); p.ell(-46,20+y,11,17,fill=(.40,.70,.98,1),lw=4,ink=G); c.restore(); hand(p,-440,440,"hk",1,.42)
    elif name=="newrule":
        rays(c,W,H,t,(1,.80,.36),(1,.87,.50),16); box(c,W,H,True); c.rotate(-.03); k=1+.05*p01; c.scale(k,k); sheet(p,-450,-430,900,800); [p.line([(-440,-250+j*110),(440,-250+j*110)],lw=3,col=(.50,.60,.82,.5)) for j in range(6)]; text(c,0,-330,"YENİ KURAL",120,(.92,.16,.20))
        for j,l in enumerate(("Bu evde herkes","gülebilir!")): a=ease(p01*3.6-.9-j); c.save(); c.rectangle(-450,-215+j*165,900*a,170); c.clip(); text(c,0,-125+j*165,l,136 if j==0 else 168,(.10,.30,.70),"Hand"); c.restore()
        a=ease(p01*3.5-2.1); c.save(); c.translate(0,235); c.scale(a+.01,a+.01); p.ell(0,0,66,66,fill=(1,.82,.24,1),lw=8); [p.line([(math.cos(g+t)*84,math.sin(g+t)*84),(math.cos(g+t)*110,math.sin(g+t)*110)],lw=12,col=(.98,.60,.14,1)) for g in[TAU*j/10 for j in range(10)]]; [p.ell(x,-12,6,9,fill=(*INK,1),lw=0) for x in(-22,22)]; p.line([(-28,14),(0,40),(28,14)],lw=8); c.restore()
    elif name=="lock":
        fill(c,W,H,(.22,.16,.34),(.10,.06,.20)); box(c,W,H,True); [p.rr(x,-1500,240,3000,10,fill=(.36,.22,.24,1),shade=True,lw=5) for x in range(-1100,1100,246)]; k=1+.14*p01; c.scale(k,k); sh=5*math.sin(t*50)*(p01>.35); c.translate(sh,0); p.rr(-150,-330,300,660,60,fill=(*dark(BRASS,.12),1),shade=True); [p.ell(0,y,15,15,fill=(*dark(BRASS,.4),1),lw=5) for y in(-285,285)]
        p.ell(0,-150,84,84,fill=(*BRASS,1),shade=True); p.ell(0,100,64,64,fill=(*dark(BRASS,.35),1),lw=7); c.save(); c.translate(0,100); c.rotate(1.35*ease((p01-.35)*3)); p.rr(-16,-52,32,104,10,fill=(.80,.82,.90,1),lw=6); p.ell(0,118,74,66,fill=(.86,.88,.95,1),lw=8,shade=True); p.ell(0,124,30,26,fill=(.22,.12,.22,1),lw=6); c.restore()
        if p01>.4: text(c,250,-330,"ÇIT!",150,(1,.92,.30),stroke=13,rot=.12)
    elif name=="dede":
        fill(c,W,H,(.13,.09,.26),(.07,.04,.16)); box(c,W,H,True); k=1+.13*p01; c.scale(k,k); a=ease(p01*3); w_=60+500*a; c.save(); c.rectangle(-290,-620,w_,1130); c.clip(); grad(c,-290,-620,580,1130,(1,.90,.60),(1,.66,.34)); glow(c,0,-100,520,(1,1,.85),.8)
        D=(.10,.04,.18,1); p.smooth([(-150,-120),(0,-170),(150,-120),(178,120),(165,540),(-165,540),(-178,120)],fill=D,lw=0); p.ell(0,-265,132,126,fill=D,lw=0); p.smooth([(-215,-318),(0,-345),(215,-318),(0,-292)],fill=D,lw=0,k=.2); p.smooth([(-122,-320),(-104,-440),(0,-424),(104,-440),(122,-320)],fill=D,lw=0,k=.1); p.line([(165,-60),(222,130)],lw=60,col=D); p.line([(222,130),(222,540)],lw=20,col=D); p.line([(180,120),(222,112),(232,150)],lw=22,col=D)
        g=.6+.4*math.sin(t*5); [glow(c,x,-262,40,(1,.45,.25),.9*g) for x in(-46,46)]; [p.line([(x-26,-270+(8 if x<0 else -8)*-1),(x+26,-270+(8 if x<0 else -8))],lw=12,col=(1,.86,.6,1)) for x in(-46,46)]; c.restore()
        p.rr(-300,-630,600,1150,6,lw=22,ink=(.34,.20,.28)); c.set_source_rgba(1,.75,.4,.28*a); c.move_to(-290,520); c.line_to(290,520); c.line_to(560,1300); c.line_to(-560,1300); c.fill()
def tabletop(c,p,y=868):
    """ön plandaki kahvaltı masası"""
    p.rr(-20,y,1960,400,18,fill=(.98,.95,.88,1),shade=True)
    rnd=random.Random(5)
    for k in range(120): x,Y=rnd.uniform(0,1920),rnd.uniform(y+22,y+200); p.ell(x,Y,6,4,fill=(*[CORAL,BRASS,TEAL][k%3],.75),lw=0)
    p.line([(-10,y+3),(1930,y+3)],lw=6)
def babaomuz(c,W,H,t):
    """babanın omzundan çekim: ön planda bulanık olmayan iri baş ve omuz"""
    p=Pen(c,12); b=math.sin(t*2)*5; c.save(); c.translate(W+90,H*.80+b); p.smooth([(-430,980),(-400,560),(-250,400),(60,340),(300,500),(300,980)],fill=(*TOP["hk"],1),shade=True); p.ell(-20,60,330,320,fill=(*WHITE,1),shade=True)
    X=[(-330,60),(-300,-150),(-170,-300),(40,-330),(260,-260),(320,0),(300,230),(120,330),(-40,250),(-120,90),(-230,40)]; p.smooth(X,fill=(*HAIR["hk"],1),shade=True); [p.line([(20,-300),(-200+k*52,-120),(-190+k*56,40+k*18)],lw=6,col=(.46,.34,.36,.6)) for k in range(8)]; p.ell(-128,130,58,72,fill=(*WHITE,1),shade=True); c.restore()
INS4=("povsimit","redbook","rules1","rules2","rules3","rules4","strike","keydraw","strip","firstpage","newrule","lock","dede")
INS3=("povball","plate","shelf","patch","note","tea","cal1","cal2","cal3","write","dawn","balls")
def forget(c,W,H,t,p01,back=False):
    rays(c,W,H,t*(3 if back else 1),(.30,.22,.48) if not back else BLUE,(.36,.27,.55) if not back else lite(BLUE,.12)); c.save(); box(c,W,H); p=Pen(c,8); a=ease((p01-.12)/.7); a=a if back else 1-a; c.scale(1.02,1.02); photo(c,p,a,t)
    c.new_path(); rnd=random.Random(3); u=ease((p01-.12)/.7)
    for i in range(60):
        q=(rnd.random()+p01*1.2)%1; an=rnd.random()*TAU; r=q*420 if not back else (1-q)*420; c.set_source_rgba(1,.93,.6,(1-q)*min(1,u*6)*(1 if p01<.95 else .3)); c.arc(95+math.cos(an)*r,40+math.sin(an)*r,rnd.uniform(4,11),0,TAU); c.fill()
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
