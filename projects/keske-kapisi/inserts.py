"""Ayrıntı çekimleri, bölüm kartları, beden değiştirme geçişi ve logo."""
from engine import *
from engine import _hand, leaf, balloon, BCOL, partyhat, HAT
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
def plate(c,W,H,t,p01,n,title,icon,col=None):
    if col: rays(c,W,H,t,col,lite(col,.12),18)
    else: fill(c,W,H,dark(BLUE,.1),dark(BLUE,.5))
    box(c,W,H,True); p=Pen(c,8); k=1+.03*(1-ease(p01*5)); c.scale(k,k)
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
    elif name in INS7: insert7(c,W,H,name,t,p01)
    elif name in INS6: insert6(c,W,H,name,t,p01)
    elif name in INS5: insert5(c,W,H,name,t,p01)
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
        table(c,W,H,(.50,.34,.27)); box(c,W,H,True); c.rotate(.03); p.rr(-420,-430,840,900,10,fill=(.96,.90,.76,1),shade=True); c.save(); c.rectangle(-370,-380,740,660); c.clip(); c.push_group(); grad(c,-370,-380,740,660,(.86,.76,.56),(.70,.55,.38)); door(c,235,250,t=0,s=.74); character(c,"dz",-190,240,d=1,emo="happy",s=1.25); character(c,"df",60,240,d=-1,emo="happy",s=1.08); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.80,.60,.36,.85); c.paint(); c.pop_group_to_source(); c.paint(); c.restore(); p.rr(-370,-380,740,660,4,lw=7); hand(p,-430,430,"el",1,.35)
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
    elif name in("tea","tea2"):
        table(c,W,H,(.66,.44,.28)); box(c,W,H,True); glow(c,-60,0,700,(1,.90,.6),.35); p.ell(-10,150,440,300,fill=(.93,.90,.84,1),shade=True); p.ell(-10,150,390,262,lw=5,ink=(.80,.35,.30))
        for x,f in((-190,1),(180,name=="tea2")):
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
def onmasa(c,p,kind,t):
    """partide pasta, akşam yemeğinde çorba kâseleri"""
    y=880
    if kind=="cake": 
        c.save(); c.translate(950,y-28); pastac(p,t,1,.40); c.restore()
    p.rr(-20,y,1960,400,18,fill=((1,.88,.40,1) if kind=="cake" else (.96,.97,1,1)),shade=True); [p.line([(x,y+4),(x,y+400)],lw=30,col=((1,.52,.42,.55) if kind=="cake" else (.36,.70,.95,.45))) for x in range(0,1920,110)]; p.line([(-10,y+3),(1930,y+3)],lw=6)
    if kind=="cake": c.save(); c.translate(950,y-70); pastac(p,t,1,.44); c.restore()
    for x in((330,600,1300,1570) if kind=="cake" else (330,690,1230,1560)):
        if kind=="cake": p.poly([(x-26,y-52),(x+26,y-52),(x+19,y+14),(x-19,y+14)],fill=(*BCOL[x//30%6],1),lw=5,shade=True); p.line([(x+6,y-40),(x+16,y-84)],lw=7,col=(1,1,1,1),out=3)
        else: p.ell(x+90,y+4,62,17,fill=(1,1,1,1),lw=5); p.smooth([(x+42,y-24),(x+138,y-24),(x+118,y+6),(x+62,y+6)],fill=(.24,.56,.86,1),lw=5,shade=True,k=.12); p.ell(x+90,y-24,48,11,fill=(.98,.62,.22,1),lw=5)
def konfeti(c,t,n=70):
    r=random.Random(9)
    for j in range(n):
        x=r.uniform(0,1920)+26*math.sin(t*1.5+j); v=r.uniform(90,170); y=(r.uniform(0,1180)+t*v)%1180-50; c.save(); c.translate(x,y); c.rotate(t*r.uniform(-3,3)+j); c.scale(1,.35+.65*abs(math.sin(t*3+j))); c.set_source_rgba(*BCOL[j%6],.95); c.rectangle(-9,-6,18,12); c.fill(); c.restore()
def gunkutu(c,W,day,let,t,dt):
    """sol üstte gün sayacı, sağ üstte toplanan harfler"""
    p=Pen(c,6); s=day if isinstance(day,str) else f"GÜN {day}"; w=250 if len(s)<7 else 280 if len(s)<9 else 340; c.save(); c.translate(56+w/2,82); k=1+.25*max(0,1-dt/.35); c.scale(k,k); c.rotate(-.03); p.rr(-w/2,-42,w,84,28,fill=(1,.34,.46,1) if not isinstance(day,str) else ((.20,.76,.46,1) if s=='YARIN' else (.98,.46,.12,1)),shade=True); text(c,0,3,s,60,(1,1,1),stroke=6); c.restore()
    if let:
        for j in range(5): tile(p,W-440+j*88,84,let[j] if j<len(let) else " ",.46,0,None if j<len(let) else (.42,.38,.62))
def solgun(c,g):
    """dünya solar, kişiler solmaz: yalnız arka plana gri değil, soğuk leylak bir solma"""
    c.save(); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgb(.60,.56,.86); c.paint_with_alpha(min(.92,g*1.45)); c.set_operator(cairo.OPERATOR_SOFT_LIGHT); c.set_source_rgb(.72,.70,.95); c.paint_with_alpha(g*.5); c.restore()
def renksiz(c,W,H,a):
    c.save(); c.set_operator(cairo.OPERATOR_HSL_SATURATION); c.set_source_rgb(.5,.5,.5); c.paint_with_alpha(a); c.restore()
def babaomuz(c,W,H,t):
    """babanın omzundan çekim: ön planda bulanık olmayan iri baş ve omuz"""
    p=Pen(c,12); b=math.sin(t*2)*5; c.save(); c.translate(W+90,H*.80+b); p.smooth([(-430,980),(-400,560),(-250,400),(60,340),(300,500),(300,980)],fill=(*TOP["hk"],1),shade=True); p.ell(-20,60,330,320,fill=(*WHITE,1),shade=True)
    X=[(-330,60),(-300,-150),(-170,-300),(40,-330),(260,-260),(320,0),(300,230),(120,330),(-40,250),(-120,90),(-230,40)]; p.smooth(X,fill=(*HAIR["hk"],1),shade=True); [p.line([(20,-300),(-200+k*52,-120),(-190+k*56,40+k*18)],lw=6,col=(.46,.34,.36,.6)) for k in range(8)]; p.ell(-128,130,58,72,fill=(*WHITE,1),shade=True); c.restore()
HARF=dict(N=(.22,.66,.98),F=(1,.72,.12),E=(1,.34,.46),D=(.40,.82,.42),I=(.7,.5,.95),Z=(.6,.6,.7))
def tile(p,x,y,l,s=1,r=0,col=None):
    c=p.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); p.rr(-78,-78,156,156,30,fill=(*(col or HARF.get(l,(.7,.5,.95))),1),shade=True,lw=9)
    if l!=" ": text(c,0,2,l,132,(1,1,1),stroke=9)
    c.restore()
def kilit(p,W5,t,state=0,s=1):
    c=p.c; c.save(); c.scale(s,s); up=70*state if state>0 else 0; c.save(); c.translate(0,-up); c.new_path(); c.arc(0,-150,130,TAU/2,TAU); c.line_to(130,-90); c.move_to(-130,-150); c.line_to(-130,-90 if not up else -150); c.set_line_cap(1)
    for w,k in((62,INK),(42,(.80,.82,.92))): c.set_source_rgb(*k); c.set_line_width(w); c.stroke_preserve()
    c.new_path(); c.restore(); p.rr(-470,-110,940,300,50,fill=(*BRASS,1),shade=True,lw=11); p.rr(-440,-78,880,236,34,lw=6,ink=dark(BRASS,.4))
    for j,l in enumerate(W5):
        x=-344+j*172; p.rr(x-74,-58,148,196,22,fill=(.99,.97,.90,1) if not state else ((.55,.92,.55,1) if state>0 else (1,.62,.58,1)),lw=8,shade=True)
        if l=="*": o=(t*3+j*.37)%1; A="ABCÇDEFGHIİKLMNORSTUVYZ"; q=int(t*3+j*.37); [text(c,x,40+(z-o)*170,A[(q*7+j*5+z*7)%len(A)],130,(.45,.42,.60),alpha=max(0,1-abs(z-o)*1.4)) for z in(0,1)]
        else: text(c,x,42,l,140,INK)
    c.restore()
def kutu(p,t,s=1,shake=0,open_=0,lock=True):
    c=p.c; c.save(); c.scale(s,s); c.rotate(shake*.035*math.sin(t*38)); K=(.13,.10,.24); G=(1,.80,.22); p.ell(0,300,400,60,fill=(*INK,.35),lw=0)
    if open_: glow(c,0,-90,560*open_,(1,.93,.5),.95); [(c.move_to(0,-60),c.line_to(math.cos(a-.06)*760,-60+math.sin(a-.06)*760),c.line_to(math.cos(a+.06)*760,-60+math.sin(a+.06)*760),c.set_source_rgba(1,.95,.6,.35*open_),c.fill()) for a in[-2.7+j*.36+.04*math.sin(t) for j in range(7)]]
    p.rr(-300,-60,600,360,14,fill=(*K,1),shade=True,lw=10); p.rr(-42,-60,84,360,0,fill=(*G,1),shade=True,lw=7)
    c.save()
    if open_: c.translate(330*open_,-120*open_); c.rotate(.6*open_)
    p.rr(-330,-170,660,124,14,fill=(*lite(K,.12),1),shade=True,lw=10); p.rr(-46,-170,92,124,0,fill=(*G,1),lw=7)
    for sg in(-1,1): p.smooth([(0,-172),(sg*70,-290),(sg*210,-300),(sg*190,-196)],fill=(*G,1),shade=True,lw=9,k=.14)
    p.ell(0,-188,40,36,fill=(*dark(G,.12),1),lw=9); c.restore()
    if lock and not open_: c.save(); c.translate(0,130); c.scale(.36,.36); kilit(p,"*****",t); c.restore()
    c.restore()
def corapc(p,x,flip,col):
    c=p.c; c.save(); c.translate(x,0); c.scale(flip,1); p.smooth([(-80,-300),(80,-300),(84,60),(210,130),(230,230),(150,290),(-10,280),(-84,170)],fill=(*col,1),shade=True,lw=11,k=.13); p.rr(-92,-330,184,84,20,fill=(1,1,1,1),lw=9); [p.line([(-60+j*30,-316),(-60+j*30,-262)],lw=5) for j in range(5)]; G=(.28,.72,.36)
    c.translate(-4,-90); p.smooth([(-60,70),(-50,-10),(0,-60),(50,-64),(62,-20),(26,-4),(34,60)],fill=(*G,1),lw=7); p.ell(28,-40,6,8,fill=(*INK,1),lw=0); [p.poly([(-62+j*16,20-j*26),(-86+j*18,0-j*28),(-48+j*16,-4-j*26)],fill=(1,.80,.2,1),lw=4) for j in range(3)]; c.restore()
def pastac(p,t,lit=1,s=1):
    c=p.c; c.save(); c.scale(s,s); p.ell(0,240,470,60,fill=(1,1,1,1),shade=True,lw=9)
    for y,w,h,k in((60,760,180,(1,.55,.66)),(-100,560,170,(1,.88,.55))):
        p.rr(-w/2,y,w,h,34,fill=(*k,1),shade=True,lw=9); n=int(w/80); q=[(-w/2+4,y+6)]+[(-w/2+w*j/n,y+(62 if j%2 else 30)) for j in range(1,n)]+[(w/2-4,y+6),(w/2-30,y-12),(-w/2+30,y-12)]; p.smooth(q,fill=(1,.98,.95,1),lw=7,k=.2)
        [p.ell(-w/2+60+j*(w-120)/7,y+h-44,15,15,fill=(*BCOL[j%6],1),lw=5) for j in range(8)]
    for j in range(12):
        x=-242+j*44; y=-196+(j%2)*10; p.rr(x-9,y,18,88,6,fill=(*BCOL[j%6],1),lw=5)
        if lit>.02: f=1+.15*math.sin(t*16+j*2); glow(c,x,y-26,62,(1,.85,.35),.6*lit); p.smooth([(x-13*lit,y-14),(x,y-14-50*f*lit),(x+13*lit,y-14),(x,y-2)],fill=(1,.66,.14,1),lw=5)
        else: c.set_source_rgba(1,1,1,.5); c.set_line_width(6); c.move_to(x,y-8); c.curve_to(x+14*math.sin(t*4+j),y-40,x-14*math.sin(t*4+j),y-70,x+6,y-104); c.stroke()
    c.restore()
def ic_basa(c,p,t):
    c.save(); c.translate(0,-30); c.rotate(-t*2.2); c.new_path(); c.arc(0,0,128,.5,TAU-.3); [(c.set_source_rgb(*k),c.set_line_width(w),c.stroke_preserve()) for w,k in((52,INK),(34,CORAL))]; c.new_path(); c.rotate(.5); p.poly([(80,-10),(180,-10),(128,-80)],fill=(*CORAL,1)); c.restore(); text(c,0,-28,"24",120,INK)
def ic_sil(c,p,t):
    for j,x in enumerate((-240,0,240)):
        c.push_group(); balloon(p,x,-60,1.2,BCOL[j*2],90); c.pop_group_to_source(); c.paint_with_alpha([1,.5+.4*math.sin(t*4),.14][j])
def ic_kutu(c,p,t): c.save(); c.translate(0,-30); kutu(p,t,.42,1); c.restore()
def harfsahne(c,p,W,H,t,p01,l,a,b): rays(c,W,H,t,a,b,18); box(c,W,H,True); return back(p01*3.2-.9)
def insert5(c,W,H,name,t,p01):
    p=Pen(c,8); q=math.floor(t*12)/12
    if name in("kutu","kutu2"):
        rays(c,W,H,t,(.46,.20,.70),(.56,.28,.80),18); box(c,W,H,True); glow(c,0,60,640,(1,.85,.45),.55); c.translate(0,70+(1-ease(p01*5))*(-500 if name=="kutu2" else 0)); kutu(p,t,1.18*(1+.06*p01),1 if (t*1.1)%1<.35 or name=="kutu2" else 0)
        if name=="kutu": [text(c,x*570,-250+26*x,l,96,(1,.92,.45),stroke=10,rot=.18*x,alpha=1 if (int(t*2)%2==0)==(x<0) else .15) for x,l in((-1,"TİK"),(1,"TAK"))]
    elif name.startswith("kilit"):
        n=int(name[5]); C=[((.20,.36,.80),(.26,.45,.90)),((.86,.24,.34),(.94,.32,.42)),((.86,.24,.34),(.94,.32,.42)),((.20,.72,.48),(.28,.82,.56))][n]; rays(c,W,H,t,*C,18); box(c,W,H,True); c.translate(0,70); glow(c,0,0,700,(1,.95,.7),.45); on=p01>.42
        w5=["*****","DENİZ",["FENED","EDFEN","NEFED","DEEFN"][min(3,int(p01*4))],"DEFNE"][n]; st=0
        if n==1 and on: st=-1
        if n==2: st=-1
        if n==3 and on: st=ease((p01-.42)*6)
        if st<0: c.translate(12*math.sin(t*60)*max(0,1-(p01-.42)*3 if n==1 else 1),0)
        kilit(p,w5[:max(1,int(p01*14))]+"*"*(5-min(5,max(1,int(p01*14)))) if n in(1,3) else w5,t,st,1.05)
        if n==1 and on: text(c,0,-390,"YANLIŞ!",150,(1,1,1),stroke=13,rot=-.04)
        if n==3 and on: text(c,0,-400,"AÇILDI!",150,(1,.95,.40),stroke=13,rot=-.04)
    elif name=="saat7":
        rays(c,W,H,t,(1,.66,.24),(1,.76,.36),18); box(c,W,H,True); c.translate(9*math.sin(t*55),20+6*abs(math.sin(t*22))); [(p.ell(sg*210,-300,120,96,fill=(1,.36,.40,1),shade=True,lw=10),p.line([(sg*180,270),(sg*260,370)],lw=44,col=(1,.36,.40,1),out=8)) for sg in(-1,1)]; p.rr(-16,-400,32,90,10,fill=(*BRASS,1)); p.ell(0,0,340,330,fill=(1,.36,.40,1),shade=True,lw=12); p.ell(0,0,272,264,fill=(1,.99,.93,1),lw=9)
        for j in range(12): a=TAU*j/12; text(c,math.sin(a)*222,-math.cos(a)*214,str(j or 12),58,INK)
        p.line([(0,0),(math.sin(TAU*7/12)*130,-math.cos(TAU*7/12)*130)],lw=26); p.line([(0,0),(0,-190)],lw=16); p.ell(0,0,20,20,fill=(1,.36,.40,1)); [text(c,sg*620,-220,"ZIRR!",120,(1,1,1),stroke=12,rot=sg*.2) for sg in(-1,1)]
    elif name=="pasta": rays(c,W,H,t,(.24,.62,.95),(.32,.70,1),18); box(c,W,H,True); glow(c,0,-160,700,(1,.9,.5),.7*(p01<.62)); c.translate(0,130); pastac(p,t,1-ease((p01-.58)*7),1.18)
    elif name=="pastacan":
        rays(c,W,H,t,(1,.80,.24),(1,.88,.38),18); box(c,W,H,True); k=1+.12*(1-ease(p01*6)); c.scale(k,k); character(c,"cn",0,620,emo="happy",t=t,mouth=abs(math.sin(q*9))*.8,s=2.15); r=random.Random(3)
        c.translate(20,120); [p.ell(x,y,w,h,fill=(1,.98,.95,1),lw=8,shade=True) for x,y,w,h in((-150,-150,96,60),(150,-190,110,64),(-20,-90,70,48),(-210,-20,70,56),(210,-40,78,60),(0,-420,190,70),(-90,-470,90,60),(70,-480,100,64))]; p.ell(10,-540,40,40,fill=(.94,.16,.24,1),lw=8); [p.ell(r.uniform(-900,900),r.uniform(-480,360),r.uniform(12,30),r.uniform(12,26),fill=(*[(1,.98,.95),(1,.55,.66)][j%2],1),lw=6) for j in range(26)]; text(c,-560,-420,"ŞLAP!",180,(1,.40,.52),stroke=15,rot=-.15)
    elif name=="corap": rays(c,W,H,t,(.40,.78,.50),(.50,.86,.58),18); box(c,W,H,True); c.translate(0,10+10*math.sin(q*3)); corapc(p,-190,-1,(.28,.55,.96)); corapc(p,190,1,(.28,.55,.96)); hand(p,-470,340,"dz",1,.4); hand(p,470,340,"dz",-1,-.4)
    elif name=="yaprak":
        table(c,W,H,(.86,.56,.32)); box(c,W,H,True); k=1+.10*p01; c.scale(k,k); p.ell(0,40,560,400,fill=(1,1,1,1),shade=True,lw=10); p.ell(0,40,480,332,fill=(.24,.56,.86,1),lw=8); p.ell(0,44,446,302,fill=(.98,.62,.22,1),lw=7,shade=True); rnd=random.Random(4)
        for j in range(16): p.ell(rnd.uniform(-340,340),44+rnd.uniform(-190,190),rnd.uniform(12,28),rnd.uniform(9,18),fill=(1,.80,.40,.8),lw=0)
        glow(c,0,40+6*math.sin(t*3),330,(1,1,.7),.55); leaf(p,0,40+6*math.sin(t*3),1.7,-.35+.04*math.sin(t*2)); [(c.set_source_rgba(1,1,1,.4),c.set_line_width(18),c.move_to(x,-170),c.curve_to(x+50*math.sin(t*2+x),-260,x-50*math.sin(t*2+x),-330,x+14,-430),c.stroke()) for x in(-190,190)]; p.line([(420,330),(760,560)],lw=34,col=(.80,.84,.92,1),out=7)
    elif name in("k1","k2","k3"): n=int(name[1]); plate(c,W,H,t,p01,n,[["Her gece yarısı","gün başa sarar"],["Her tekrarda","bir şey silinir"],["Günü ancak","siyah kutu bitirir"]][n-1],[ic_basa,ic_sil,ic_kutu][n-1],[(.10,.44,.78),(.52,.24,.70),(.82,.22,.34)][n-1])
    elif name=="balonlar":
        fill(c,W,H,(.56,.62,.72),(.40,.46,.58)); box(c,W,H,True); [balloon(p,-560+j*225,-70+60*math.sin(t*1.6+j*1.3)+(j%2)*90,2.0,mix(BCOL[j],(.62,.62,.66),ease(p01*2.6-.15*j)),330) for j in range(6)]
    elif name in("h1","h2","h3","h4","h5"):
        n=int(name[1]); l="NFEDE"[n-1]; C=[((.10,.52,.80),(.16,.62,.90)),((.94,.52,.10),(1,.62,.20)),((.86,.24,.42),(.95,.34,.52)),((.20,.64,.36),(.28,.74,.44)),((.60,.24,.66),(.70,.34,.76))][n-1]; rays(c,W,H,t,*C,18); box(c,W,H,True); a=back(p01*3.6-.5); X,Y,z=0,0,2.6
        if n==1: p.rr(-900,230,1800,60,10,fill=(.62,.40,.26,1),shade=True); [(p.poly([(x-70,230),(x-54,30),(x+54,30),(x+70,230)],fill=(.95,.98,1,.85),shade=True),p.rr(x-60,-20,120,56,16,fill=(.72,.75,.84,1),shade=True),text(c,x,140,m,56,INK,"Baloo")) for x,m in((-520,"ŞEKER"),(520,"BİBER"))]; Y=30
        if n==2: balloon(p,0,-330,1.9,(.66,.66,.70),60); p.line([(0,-190),(30,-120),(0,-60)],lw=8,col=(1,1,1,1)); Y=120
        if n==3: c.save(); c.rotate(-.07); sheet(p,-430,-330,860,660); [p.ell(x,y,20,20,fill=(*BCOL[(x+y)//40%6],1),lw=0) for x in range(-390,400,130) for y in(-290,290)]; c.restore(); hand(p,-470,330,"dz",1,.4)
        if n==4: c.save(); c.translate(0,470); character(c,"ps",0,-560,emo="sad",t=t,s=2.1,headonly=True); c.restore(); p.line([(-230,118),(0,200),(230,118)],lw=44,col=(.86,.20,.30,1),out=8); Y=235; z=1.35
        if n==5: p.rr(-330,-520,660,1300,20,fill=(.98,.72,.80,1),shade=True,lw=12); p.rr(-260,-450,520,480,14,lw=7,ink=dark((.98,.72,.80),.3)); p.ell(250,160,34,34,fill=(*BRASS,1)); text(c,0,-370,"ELİF",120,(1,1,1),alpha=.25+.5*(1-ease(p01*2)),stroke=6,scol=dark((.98,.72,.80),.25)); Y=20; z=1.9
        glow(c,X,Y,420,(1,1,.75),.9*a); 
        if a>.02: tile(p,X,Y,l,z*a*(1+.03*math.sin(t*6)),.05*math.sin(t*3))
    elif name=="kart":
        rays(c,W,H,t,(.46,.20,.70),(.56,.28,.80),18); box(c,W,H,True); k=1+.06*p01; c.scale(k,k); c.rotate(-.03); sheet(p,-560,-330,1120,640,0,(1,.96,.82)); p.rr(-530,-300,1060,580,10,lw=6,ink=BRASS); text(c,0,-150,"Deniz,",170,(.14,.18,.52),"Hand"); a=ease(p01*3.4-1); c.save(); c.rectangle(-540,-40,1080*a,260); c.clip(); text(c,0,80,"bunu babana ver.",152,(.88,.16,.28),"Hand"); c.restore(); hand(p,-600,330,"dz",1,.45)
    elif name=="harfler":
        fill(c,W,H,(.30,.26,.62),(.16,.12,.40)); box(c,W,H,True); [glow(c,-520+j*260,20,190,HARF[l],.55) for j,l in enumerate("NFEDE")]; [tile(p,-520+j*260,20+26*math.sin(t*2.4+j*1.1),l,1.45*ease(p01*6-j*.5)+.01,.07*math.sin(t*2+j)) for j,l in enumerate("NFEDE")]; text(c,0,-330,"? ? ? ? ?",150,(1,.92,.45),stroke=10)
    elif name=="cozum":
        rays(c,W,H,t,(.22,.72,.42),(.32,.82,.52),18); box(c,W,H,True); glow(c,0,0,760,(1,1,.7),.7); leaf(p,20,-250,2.1,-.08+.03*math.sin(t*3)); a=ease((p01-.22)*2.6); D=(3,1,0,2,4)  # N F E D E -> D E F N E
        for j,(l,to) in enumerate(zip("NFEDE",(3,2,1,0,4))): x=(-520+j*260)*(1-a)+(-520+to*260)*a; tile(p,x,120-150*math.sin(math.pi*a)*(1 if j%2 else -1),l,1.5+.12*ease((p01-.62)*8),0)
    elif name=="birdk":
        rays(c,W,H,t*2,(.80,.18,.30),(.92,.28,.38),20); box(c,W,H,True); c.translate(8*math.sin(t*50),0); p.ell(0,0,420,420,fill=(*BRASS,1),shade=True,lw=12); p.ell(0,0,356,356,fill=(1,.99,.93,1),lw=9); [text(c,math.sin(TAU*j/12)*290,-math.cos(TAU*j/12)*290,str(j or 12),78,INK) for j in range(12)]; c.set_source_rgba(1,.3,.3,.35); c.move_to(0,0); c.arc(0,0,250,-TAU/4-TAU/20,-TAU/4); c.fill(); a=-TAU/60*(1-p01*.6); p.line([(0,0),(math.sin(a/6)*170,-math.cos(a/6)*170)],lw=30); p.line([(0,0),(math.sin(a)*250,-math.cos(a)*250)],lw=18); z=math.floor(t*4)/4*TAU/8; p.line([(0,0),(math.sin(z)*270,-math.cos(z)*270)],lw=7,col=(.92,.2,.28,1)); p.ell(0,0,24,24,fill=(.92,.2,.28,1)); p.rr(-190,110,380,110,40,fill=(*INK,1),lw=0); text(c,0,168,"23:59",96,(1,.92,.40))
    elif name=="kutuic":
        rays(c,W,H,t,(.98,.62,.20),(1,.74,.34),20); box(c,W,H,True); a=ease(p01*3); c.translate(0,150); kutu(p,t,1.1,0,a); c.translate(-90,-190*a); c.rotate(-.12); p.rr(-60,-60,330,220,10,fill=(1,.95,.80,1),shade=True); p.line([(-60,-55),(105,70),(270,-55)],lw=8); p.smooth([(80,50),(104,30),(130,52),(105,86)],fill=(.92,.24,.32,1),lw=6)
        c.translate(-110,-40); p.ell(0,-128,26,26,lw=12); p.ell(0,0,112,112,fill=(*BRASS,1),shade=True,lw=9); p.ell(0,0,86,86,fill=(1,.99,.93,1),lw=6); p.line([(0,0),(0,-58)],lw=9); p.line([(0,0),(math.sin(t*2)*62,-math.cos(t*2)*62)],lw=7,col=(.92,.2,.28,1))
    elif name=="mektup":
        table(c,W,H,(.48,.30,.24)); box(c,W,H,True); k=1+.07*p01; c.scale(k,k); c.rotate(-.02); sheet(p,-620,-440,1240,900,0,(.97,.89,.70)); [p.line([(-600,-250+j*130),(600,-250+j*130)],lw=3,col=(.55,.45,.35,.4)) for j in range(6)]
        for j,l in enumerate(("Abi, ben hâlâ saklanıyorum.","Çok üşüdüm.","Ne olur artık beni bul.")): a=ease(p01*4.2-j*1.05); c.save(); c.rectangle(-610,-385+j*130,1220*a,140); c.clip(); text(c,-560,-305+j*130,l,106,(.16,.18,.52),"Hand",anchor=0); c.restore()
        a=ease(p01*4-3); text(c,240,215,"Defne",190,(.88,.16,.28),"Hand",alpha=a,rot=-.05); text(c,250,345,"8 yaşında",84,(.88,.16,.28),"Hand",alpha=a); leaf(p,-360,260,1.1,-.4); [glow(c,x,y,70,(.45,.60,.85),.30) for x,y in((90,60),(-160,30))]
    elif name=="takvim":
        rays(c,W,H,t,(.24,.70,.98),(.36,.80,1),20); box(c,W,H,True); glow(c,0,0,760,(1,1,.7),.7); a=ease((p01-.25)*2.2)
        def sayfa(n,al,kk):
            p.rr(-300,-330,600,720,26,fill=(1,1,1,1),shade=True,lw=11); p.rr(-300,-330,600,170,26,fill=(*kk,1),lw=11); text(c,0,-240,"MAYIS",124,(1,1,1)); text(c,0,70,n,400,INK); text(c,0,310,al,84,kk)
        sayfa("15","YEPYENİ GÜN!",(.20,.74,.44)); 
        if a<1: c.save(); c.translate(1000*a*a,700*a*a-260*a); c.rotate(.9*a); sayfa("14","DOĞUM GÜNÜ",(.96,.30,.40)); c.restore()
        [p.ell(x,-340,20,44,fill=(.8,.82,.9,1),lw=8) for x in(-170,170)]
INS5=("kutu","kutu2","kilit0","kilit1","kilit2","kilit3","saat7","pasta","pastacan","corap","yaprak","k1","k2","k3","balonlar","h1","h2","h3","h4","h5","kart","harfler","cozum","birdk","kutuic","mektup","takvim")
def loopback(c,W,H,t,p,a,b):
    """günün başa sarması: girdap, geriye dönen saat, değişen gün sayısı"""
    s=1-p; c.set_source_rgb(.20,.06,.44); c.paint(); c.save(); c.translate(W/2,H/2); R=math.hypot(W,H)/2
    for j in range(16):
        c.new_path(); c.move_to(0,0); A=TAU*j/16-t*2.6
        for k in range(21): r=R*k/20; g=A+1.9*k/20; c.line_to(math.cos(g)*r,math.sin(g)*r)
        for k in range(20,-1,-1): r=R*k/20; g=A+1.9*k/20+TAU/32; c.line_to(math.cos(g)*r,math.sin(g)*r)
        c.set_source_rgb(*[(.98,.36,.56),(.40,.30,.90),(1,.72,.24),(.16,.70,.92)][j%4]); c.fill()
    glow(c,0,0,520,(1,1,.85),.8); P=Pen(c,12); k=1+.06*math.sin(t*14); c.scale(k,k); P.ell(0,0,350,350,fill=(*BRASS,1),shade=True); P.ell(0,0,298,298,fill=(1,.99,.93,1)); [P.line([(math.sin(TAU*j/12)*262,-math.cos(TAU*j/12)*262),(math.sin(TAU*j/12)*232,-math.cos(TAU*j/12)*232)],lw=12) for j in range(12)]
    g=-ease(p)*TAU*5; P.line([(0,0),(math.sin(g/12)*150,-math.cos(g/12)*150)],lw=26,col=(.5,.45,.65,1)); P.line([(0,0),(math.sin(g)*225,-math.cos(g)*225)],lw=16,col=(.5,.45,.65,1)); n=round(a+(b-a)*ease((p-.2)*1.7)); text(c,0,-70,"GÜN",120,(.92,.22,.40),stroke=10,scol=(1,1,1)); text(c,0,70,str(n),260,INK,stroke=12,scol=(1,1,1)); c.restore()
INS4=("povsimit","redbook","rules1","rules2","rules3","rules4","strike","keydraw","strip","firstpage","newrule","lock","dede")
INS3=("povball","plate","shelf","patch","note","tea","tea2","cal1","cal2","cal3","write","dawn","balls")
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
    k=[(.08,.38,.86),(.02,.58,.62),(.96,.48,.12),(.90,.24,.50),(.36,.28,.80),(.58,.26,.76),(.84,.20,.32),(.10,.30,.70),(.10,.62,.42)][(n-1)%9]; rays(c,W,H,t,k,lite(k,.12)); c.save(); box(c,W,H); p=Pen(c,8); e=back(p01*4.2); c.translate(0,420*(1-e)); c.rotate(.06*(1-e)); p.rr(-560,-210,1120,420,40,fill=(*CREAM,1),shade=True); p.rr(-535,-185,1070,370,28,lw=5,ink=BRASS); text(c,0,-95,f"{n}. BÖLÜM",78,CORAL); text(c,0,55,name,min(150,int(150*13/max(13,len(name)))),INK); c.save(); c.translate(0,-275); tokmak(c,0,0,.75,t,0,"happy"); c.restore(); c.restore()
def subscribe(c,W,H,t):
    c.save(); box(c,W,H); y=-395 if W>H else 560; k=1+.05*math.sin(t*7); c.translate(0 if W<H else -600,y); c.scale(k,k); p=Pen(c,8); p.rr(-260,-60,520,120,60,fill=(.90,.20,.20,1),shade=True); text(c,0,0,"ABONE OL" if W>H else "TAKİP ET",72,(1,1,1)); c.restore()

INS6=("knock","geldiler","bell","bros","dial","call","cemal","geldi","struck","slip","slip2","horse","draw","strip2")
def scene_bg(c,W,H,loc,z,cx,cy,fy=.42):
    c.translate(W/2,H*fy); c.scale(z,z); c.translate(-cx,-cy); c.save(); c.scale(.5,.5); c.set_source_surface(background(loc,7)); c.paint(); c.restore()
def kid(p,x,y,col,hair,s=1,emo=1):
    """çocuk çizimi: çöp adam"""
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); [p.line(q,lw=13,col=(*col,1)) for q in([(0,60),(0,190)],[(0,100),(-80,40)],[(0,100),(80,40)],[(0,190),(-46,280)],[(0,190),(46,280)])]; p.ell(0,0,62,60,fill=(1,1,1,1),lw=11,ink=col); [p.ell(a,-10,7,10,fill=(*col,1),lw=0) for a in(-22,22)]; p.line([(-24,18),(0,34),(24,18)],lw=8,col=(*col,1)); [p.line([(a,-54),(a*1.25,-86)],lw=9,col=(*hair,1)) for a in(-36,-18,0,18,36)]; c.restore()
def insert6(c,W,H,name,t,p01):
    p=Pen(c,8); q=math.floor(t*12)/12; e=ease(p01*3.5)
    if name in("knock","bell"):
        fill(c,W,H,(.52,.28,.20),(.30,.14,.16)); box(c,W,H,True); sh=0
        if name=="knock": kn=max(0,math.sin(t*9)); sh=4*(kn>.9)
        c.translate(sh,0); [p.rr(x,-1500,190,3000,10,fill=(.62,.36,.24,1),shade=True,lw=5) for x in range(-950,950,196)]
        if name=="knock":
            k=1+.05*p01; c.scale(k,k); p.rr(-390,-400,780,300,30,fill=(*BRASS,1),shade=True); p.rr(-360,-370,720,240,20,lw=5,ink=dark(BRASS,.5)); text(c,0,-285,"RIZA DEMİR",112,INK); text(c,0,-180,"RAHATSIZ ETMEYİN",56,(.60,.12,.10))
            c.save(); c.translate(70-34*kn,300-26*kn); c.rotate(-.35); hand(p,0,0,"cn",1,0); c.restore()
            if kn>.55: text(c,-230,60,"TAK!",190,(1,.92,.30),stroke=15,rot=-.14)
            text(c,250,30,"TAK!",130,(1,.92,.30),stroke=12,rot=.12,alpha=.0+1.0*(kn>.8))
        else:
            glow(c,0,-60,560,(1,.85,.4),.55); r=.10*math.sin(t*46); c.save(); c.translate(0,-120); c.rotate(r); p.smooth([(-150,130),(-128,-60),(-70,-160),(0,-186),(70,-160),(128,-60),(150,130)],fill=(1,.80,.24,1),shade=True,k=.13,lw=11); p.rr(-190,120,380,54,27,fill=(*dark(BRASS,.12),1),shade=True,lw=10); p.ell(0,206,38,38,fill=(*dark(BRASS,.35),1),lw=9); p.ell(0,-204,26,26,fill=(*BRASS,1),lw=8); c.restore()
            for sg in(-1,1): [p.line([(sg*(230+j*62),-190-j*26),(sg*(262+j*62),-80),(sg*(230+j*62),30+j*26)],lw=20,col=(1,.95,.6,1),out=6) for j in range(3) if (q*6+j)%3<2]
            text(c,0,330,"DING DONG!",170,(1,.92,.30),stroke=15,rot=-.04)
    elif name=="geldiler":
        fill(c,W,H,(.99,.72,.40),(.85,.42,.44)); box(c,W,H,True); c.rotate(-.015); cal(c,p,-560,14,"Kimse gelmedi.",9,4,0); glow(c,40,-50,480,(1,.88,.4),.55); k=1+.12*math.sin(q*5)*.4; c.save(); c.translate(30,-48); c.scale(k,k); p.rr(-330,-74,660,148,30,fill=(1,.92,.30,1),lw=8,shade=True); text(c,0,0,"Geldiler!",130,(.90,.16,.18),"Baloo"); c.restore(); text(c,330,-250,"?",300,(1,1,1),stroke=20,rot=.15+.05*math.sin(q*6)); hand(p,-330,330,"rz",1,.55)
    elif name=="bros":
        table(c,W,H,(.55,.34,.28)); box(c,W,H,True); k=1+.08*p01; c.scale(k,k); c.rotate(-.04); p.rr(-440,-500,880,960,14,fill=(.98,.94,.84,1),shade=True); c.save(); c.rectangle(-390,-450,780,740); c.clip(); c.push_group(); grad(c,-390,-450,780,740,(.98,.82,.52),(.80,.62,.40)); glow(c,150,-300,260,(1,1,.8),.9); c.rectangle(-390,190,780,110); c.set_source_rgb(.55,.60,.32); c.fill()
        character(c,"dz",-190,240,d=1,emo="angry",s=1.38,t=1); character(c,"cn",200,240,d=-1,emo="angry",s=1.38,t=1); ball(p,0,10,92,(1,1,1),False,.3,0); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.80,.60,.36,.80); c.paint(); c.pop_group_to_source(); c.paint(); c.restore(); p.rr(-390,-450,780,740,4,lw=7); text(c,0,375,"Rıza ve Cemal, 10 yaş",76,(.40,.26,.20),"Baloo")
        a=ease(p01*4-1.6) # yırtık
        if a>0: Z=[(0,-520),(26,-400),(-22,-290),(30,-170),(-18,-60),(24,60),(-26,190),(18,310),(-8,480)]; n=max(2,int(a*len(Z))); p.line(Z[:n],lw=22,col=(1,1,1,1),out=6)
        hand(p,-430,450,"rz",1,.35)
    elif name in("dial","call"):
        A=((.10,.60,.70),(.12,.66,.76)) if name=="dial" else ((.98,.62,.30),(1,.70,.38)); rays(c,W,H,t,*A,16); box(c,W,H,True); glow(c,0,0,640,(1,1,.85),.45); R=(.88,.16,.24)
        if name=="dial":
            c.scale(1.12,1.12); p.smooth([(-330,300),(-290,-40),(-160,-170),(160,-170),(290,-40),(330,300)],fill=(*R,1),shade=True,k=.08,lw=11); p.rr(-340,-330,680,120,58,fill=(*dark(R,.12),1),shade=True,lw=11); [p.rr(x,-300,130,150,40,fill=(*dark(R,.12),1),shade=True,lw=10) for x in(-350,220)]
            p.ell(0,80,196,196,fill=(*CREAM,1),shade=True,lw=10); c.save(); c.translate(0,80); u=(p01*3)%1; c.rotate(2.2*(ease(u*2.2) if u<.5 else 1-ease((u-.5)*2))); [p.ell(math.cos(-1.2-i*.52)*142,math.sin(-1.2-i*.52)*142,31,31,fill=(*INK,1),lw=5) for i in range(10)]; h=(math.cos(-1.2)*142,math.sin(-1.2)*142); c.restore(); p.ell(0,80,72,72,fill=(*BRASS,1),lw=8,shade=True); text(c,0,82,"Cemal",48,INK,"Baloo"); hand(p,210,230,"cn",-1,-.40)
        else:
            c.save(); s_=2.7; character(c,"cm",-20,y=1190,d=-1,t=t,emo="shock" if p01<.6 else "sad",mouth=.55*abs(math.sin(q*11))*(p01<.8),talk=True,s=s_,seed=3); c.restore()
            c.save(); c.translate(318,-30); c.scale(-1.5,1.5); c.rotate(.16); p.smooth([(-20,-200),(50,-190),(66,-120),(18,-80),(18,110),(66,150),(50,220),(-20,230),(-62,140),(-62,-110)],fill=(*R,1),shade=True,k=.12,lw=10); c.restore()
            [p.line([(-400-j*50,-160-j*30),(-430-j*50,-40),(-400-j*50,80+j*30)],lw=18,col=(1,1,1,1),out=6) for j in range(2) if (q*5+j)%3<2]
    elif name=="cemal":
        c.set_source_rgb(.30,.20,.38); c.paint(); c.save(); scene_bg(c,W,H,"street",1.75+.10*p01,620,-0+700,.46); pr=Pen(c,6); glow(c,620,650,620,(1,.85,.4),.55); character(c,"cm",620,GY,d=-1,t=t,emo="worry",s=1.0,seed=3); ball(pr,560,770,62,(1,1,1),True,.3+.1*math.sin(q*2),0); pr.ell(505,800,21,21,fill=(1,1,1,1),lw=5); pr.ell(615,800,21,21,fill=(1,1,1,1),lw=5)
        a=1-ease(p01*2.2); X=330+580*(1-a); pr.rr(330,200,620,900,8,lw=26,ink=(.36,.20,.20))
        if a>.01: pr.rr(330,200,620*a,900,8,fill=(.62,.36,.24,1),shade=True); pr.ell(330+560*a,680,20,20,fill=(*BRASS,1),lw=6)
        c.restore()
    elif name=="geldi":
        rays(c,W,H,t,(1,.72,.24),(1,.80,.36),16); box(c,W,H,True); c.rotate(-.02); c.save(); c.scale(.98,.98); cal(c,p,-560,14,"Kimse gelmedi.",10,4,0); c.restore(); a=ease(p01*3-.4); glow(c,30,-50,500,(1,.9,.4),.7*a); c.save(); c.translate(30,-48); p.rr(-360,-90,720,180,34,fill=(1,.92,.30,1),lw=8,shade=True); c.rectangle(-340,-90,680*a,180); c.clip(); text(c,0,0,"Geldi.",170,(.90,.16,.18),"Baloo"); c.restore(); X=-250+480*a; p.line([(X+20,-10),(X+110,120)],lw=26,col=(*BLUE,1),out=6); hand(p,X+130,170,"rz",-1,-.35)
        [p.smooth([(x,y+20*s),(x-34*s,y-14*s),(x-18*s,y-38*s),(x,y-20*s),(x+18*s,y-38*s),(x+34*s,y-14*s)],fill=(1,.32,.42,1),lw=7,k=.12) for x,y,s in((-330,-250-60*p01,2.0),(330,-300-90*p01,1.5))]
    elif name=="struck":
        table(c,W,H,(.68,.38,.28)); box(c,W,H,True); c.rotate(-.02); rulepage(c,p,33.5-1.4*ease(p01),41); hand(p,-440,330,"dd",1,.30); a=ease(p01*4-1.4); c.save(); c.translate(250,-470); c.scale(a+.01,a+.01); text(c,0,0,"!!",330,(1,.92,.30),stroke=20,rot=.12); c.restore()
    elif name in("slip","slip2"):
        fill(c,W,H,(.52,.36,.70),(.26,.14,.42)); box(c,W,H,True)
        if name=="slip":
            C_=TOP["dd"]; p.rr(-1000,-1500,2000,3400,0,fill=(*C_,1),lw=0); [p.line([(x,-1500),(x,1900)],lw=5,col=(*lite(C_,.22),.8)) for x in range(-560,600,140)]; u=ease(p01*1.6); c.save(); c.translate(20,70-330*u); c.rotate(-.08+.05*u); p.rr(-170,-190,340,420,8,fill=(.95,.85,.62,1),shade=True,lw=8); p.line([(-170,20),(170,8)],lw=4,col=(.60,.45,.28,.8)); hand(p,150,-60,"dd",-1,2.6) if 0 else None; c.restore(); p.rr(-310,70,640,1000,40,fill=(*dark(C_,.10),1),shade=True,lw=10); p.line([(-285,120),(305,120)],lw=6,col=(*lite(C_,.4),.8)); c.save(); c.translate(230,70-330*u); hand(p,0,40,"dd",-1,-.55); c.restore()
        else:
            glow(c,0,0,700,(1,.85,.55),.55); k=1+.08*p01; c.scale(k,k); c.rotate(-.04); p.poly([(-430,-330),(-120,-350),(180,-326),(436,-344),(424,-60),(440,220),(410,360),(100,340),(-190,366),(-428,344),(-440,60)],fill=(.95,.85,.62,1),shade=True,lw=8); [p.line(z,lw=4,col=(.60,.45,.28,.6)) for z in([(-436,8),(432,-6)],[(4,-342),(-6,352)])]; glow(c,240,210,170,(.62,.42,.20),.30)
            for j,(l,z) in enumerate((("KURAL 1",104),("Ağlayan çocuk",116),("oyun oynayamaz.",112))): a=ease(p01*4.2-j*.9); Y=-190+j*165; c.save(); c.rectangle(-430,Y-90,860*a,180); c.clip(); text(c,0,Y,l,z,(.75,.14,.18) if j==0 else (.20,.14,.34),"Hand"); c.restore()
    elif name=="horse":
        rays(c,W,H,t,(.98,.62,.30),(1,.72,.40),16); box(c,W,H,True); glow(c,0,-40,620,(1,.97,.70),.8); k=1.12+.10*p01; c.scale(k,k); hand(p,-250,250,"dd",1,.95); hand(p,250,250,"dd",-1,-.95); c.rotate(.05*math.sin(q*3)); w_=(.80,.50,.26)
        for x in(-120,-60,90,150): p.line([(x,60),(x-6,190)],lw=34,col=(*w_,1),out=8)
        p.smooth([(-170,-30),(-60,-60),(90,-50),(170,-60),(200,30),(170,100),(-140,100),(-186,50)],fill=(*w_,1),shade=True,k=.12,lw=9); p.poly([(-176,30),(-120,-50),(-170,-190),(-250,-160),(-318,-90),(-296,-50),(-226,-74)],fill=(*w_,1),shade=True,lw=9); p.poly([(-176,-186),(-150,-236),(-200,-192)],fill=(*w_,1),lw=8); p.line([(-150,-180),(-112,-100),(-100,-40)],lw=26,col=(.42,.22,.14,1),out=6); p.line([(196,-20),(240,60),(222,120)],lw=26,col=(.42,.22,.14,1),out=6); p.ell(-232,-124,9,11,fill=(*INK,1),lw=0); p.rr(-50,-72,110,66,18,fill=(.90,.20,.26,1),lw=7)
        p.rr(-240,186,470,34,17,fill=(*dark(w_,.25),1),shade=True,lw=8); [p.ell(x,226,30,30,fill=(*BLUE,1),lw=8,shade=True) for x in(-170,160)]
    elif name=="draw":
        table(c,W,H,(.98,.66,.34)); box(c,W,H,True); c.rotate(.02); k=1+.05*p01; c.scale(k,k); sheet(p,-460,-430,920,860); text(c,-10,-330,"1.",150,(.92,.16,.20),"Hand",alpha=e)
        for j,(x,s,cl,h) in enumerate(((-300,.78,(.40,.70,.20),(.86,.62,.26)),(-110,.95,(.10,.60,.56),(.15,.11,.20)),(100,1.18,(.75,.16,.26),(.19,.13,.16)),(315,1.15,(.45,.25,.68),(.70,.70,.78)))):
            a=ease(p01*4.4-j*.9)
            if a>0: c.save(); c.translate(x,250-280*s); c.scale(a,a); kid(p,0,0,cl,h,s); c.restore()
        hand(p,-420+760*min(1,p01*1.15),400+12*math.sin(t*20),"mt",-1,-.30)
    elif name=="strip2":
        table(c,W,H,(.40,.72,.42)); box(c,W,H,True); c.rotate(.015); paper(p); a=[ease(p01*3.4-j*1.0) for j in range(3)]
        for j,y in enumerate((-370,-40,330)):
            if a[j]<=0: continue
            c.save(); c.translate(30,y); c.scale(.6+.4*a[j],.6+.4*a[j])
            if j==0: keyart(p,-10,0,1.3); [p.line([(180+o*36,-46-o*8),(204+o*36,0),(180+o*36,46+o*8)],lw=10,col=(.93,.62,.10,1)) for o in range(3)]
            elif j==1: p.ell(0,0,112,108,fill=(1,.90,.35,1),lw=12,ink=(.98,.55,.10)); [p.ell(x,-22,11,16,fill=(*INK,1),lw=0) for x in(-40,40)]; p.smooth([(-56,24),(0,34),(56,24),(30,72),(-30,72)],fill=(.90,.20,.30,1),lw=6); text(c,250,-20,"Geldi!",110,(.92,.16,.20),"Hand")
            else: [kid(p,x+8*math.sin(q*8+x),-60-abs(math.sin(q*8+x))*22,cl,h,.62) for x,cl,h in((-210,(.40,.70,.20),(.86,.62,.26)),(-60,(.10,.60,.56),(.15,.11,.20)))]; p.rr(110,-140,190,280,10,fill=(.55,.80,1,1),lw=11,ink=(.10,.40,.80)); p.ell(266,10,12,12,fill=(1,.80,.2,1),lw=6)
            c.restore()
            if j<2 and a[j+1]>.2: p.line([(-330,y+60),(-360,y+150),(-330,y+235)],lw=12,col=(.28,.28,.36,.9)); p.line([(-362,y+208),(-328,y+238),(-318,y+194)],lw=12,col=(.28,.28,.36,.9))

INS7=("povsinif","sifir","ikikutu","defter","defter2","dolap","nermin","notkutu","simitkutu","ayna","ayna2","ayna3","yuz","brokoli","camel","ikisi","anahtar","yarim","m1","m2","m3","telefon","harita","teneke","tenekeic","elsol","ayaksol","duduk","gunbat","mektupk","mektupk2","kucak","kalp","duvar")
GOLD=(1,.80,.20)
def altin(p,x,y,s=1,t=0,r=-.6):
    """altın anahtar"""
    c=p.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); glow(c,0,0,170,(1,.92,.45),.55+.2*math.sin(t*4)); p.line([(-20,0),(150,0)],lw=24,col=(*GOLD,1),out=8); [p.line([(a,0),(a,46)],lw=22,col=(*GOLD,1),out=8) for a in(100,142)]; p.ell(-70,0,62,62,fill=(*GOLD,1),lw=8,shade=True); p.ell(-70,0,28,28,fill=(.45,.22,.40,1),lw=7); c.restore()
def yemek(p,x,y,col,s=1,open_=0,ic=None,ad=None):
    """beslenme kutusu"""
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s)
    if open_: p.rr(-190,-250*open_,380,250*open_+20,34,fill=(*lite(col,.35),1),shade=True,lw=9)
    if ic: ic()
    p.rr(-200,0,400,200,36,fill=(*col,1),shade=True,lw=10); 
    if not open_: p.rr(-208,-56,416,80,30,fill=(*lite(col,.2),1),shade=True,lw=10); p.rr(-60,-96,120,44,20,lw=16,ink=INK)
    p.rr(-34,-6,68,42,12,fill=(*BRASS,1),lw=7)
    if ad is not None: p.rr(-130,70,260,86,12,fill=(*CREAM,1),lw=6); text(c,0,114,ad,58,INK,"Hand")
    c.restore()
def aynac(c,p,t,ic,kirik=0):
    """boy aynası: ic() cam içinde çizilir"""
    p.rr(-330,-560,660,1120,300,fill=(.98,.72,.24,1),shade=True,lw=12); c.save(); c.new_path(); c.translate(0,0); c.save(); c.scale(270,500); c.arc(0,0,1,0,TAU); c.restore(); c.clip(); grad(c,-270,-500,540,1000,(.62,.86,1),(.30,.44,.86)); ic(); [p.line([(x,-520),(x-260,520)],lw=w_,col=(1,1,1,.20)) for x,w_ in((60,46),(170,20))]
    if kirik: O=(60,-120); [p.line([O]+[(O[0]+math.cos(a)*r+((j%2)*2-1)*14,O[1]+math.sin(a)*r) for j,r in enumerate((90,200,330,520))],lw=9,col=(1,1,1,.95),out=4) for a in(.4,1.5,2.7,3.7,4.6,5.6)]
    c.restore(); p.ell(0,0,270,500,lw=11); p.ell(0,-560,46,46,fill=(.98,.36,.42,1),lw=9,shade=True)
def mektupsayfa(c,p,t,p01,satir,imza=None):
    k=1+.05*p01; c.scale(k,k); c.rotate(-.025); p.rr(-560,-430,1120,820,12,fill=(.96,.88,.66,1),shade=True,lw=8); [p.line([(-530,-290+j*132),(530,-290+j*132)],lw=3,col=(.60,.46,.30,.45)) for j in range(6)]
    for j,l in enumerate(satir): a=ease(p01*4.0-j*.95); Y=-340+j*132; c.save(); c.rectangle(-540,Y-80,1080*a,160); c.clip(); text(c,-500,Y,l,100,(.16,.18,.52),"Hand",anchor=0); c.restore()
    if imza: text(c,255,300,imza,92,(.80,.16,.20),"Hand",alpha=ease(p01*4-2.6))
def insert7(c,W,H,name,t,p01):
    p=Pen(c,8); q=math.floor(t*12)/12; e=ease(p01*3.5); b=back(p01*3.2)
    if name=="povsinif":
        c.save(); scene_bg(c,W,H,"school",1.75+.10*p01,1040,700,.42); character(c,"dz",1290,GY,d=-1,t=t,emo="shock",seed=2); character(c,"cn",950,GY,d=1,t=t,emo="worry" if p01>.4 else "shock",seed=4); pr=Pen(c,6)
        for x in(780,1130): pr.rr(x,880,300,34,8,fill=(.86,.58,.32,1),shade=True); [pr.line([(x+a,914),(x+a,1100)],lw=16,col=(.35,.38,.45,1),out=3) for a in(34,266)]
        c.restore(); p.rr(-30,H-500,W+60,700,20,fill=(.62,.36,.22,1),shade=True); p.rr(-30,H-500,W+60,56,12,fill=(.78,.50,.30,1),lw=8); c.save(); c.translate(W/2,H-260+6*math.sin(q*3)); c.scale(1.3,1.3); hand(p,-290,70,"og",1,.42); p.line([(236,-120),(300,60)],lw=26,col=(.92,.14,.20,1),out=7); hand(p,290,90,"og",-1,-.38); c.restore()
        o=1-ease((p01-.02)/.26)
        if o>0: c.set_source_rgb(.05,.02,.10); [(c.new_path(),c.move_to(0,y),c.curve_to(W*.3,y+s*H*.62*o,W*.7,y+s*H*.62*o,W,y),c.close_path(),c.fill()) for y,s in((0,1),(H,-1))]
    elif name in("sifir","yuz"):
        z=name=="yuz"; rays(c,W,H,t,*(((.20,.70,.46),(.28,.80,.54)) if z else ((.84,.18,.28),(.94,.28,.34))),16); box(c,W,H,True); c.rotate(-.05); k=1+.06*p01; c.scale(k,k); sheet(p,-420,-500,840,960); text(c,-150,-420,"Deniz" if z else "Can",80,(.20,.24,.60),"Hand"); [p.line([(-360,-330+j*92),(360-(j*67)%190,-330+j*92)],lw=9,col=(.45,.50,.66,.55)) for j in range(8)]
        c.save(); c.scale(b,b); c.rotate(-.10); text(c,20,40,"100" if z else "0",430 if z else 620,(.10,.62,.30) if z else (.92,.10,.18),stroke=24); c.restore(); text(c,170,370,"Süper!" if z else "Yetersiz!",100,(.10,.62,.30) if z else (.92,.10,.18),"Hand",rot=-.08,alpha=ease(p01*4-1.6))
    elif name=="ikikutu":
        table(c,W,H,(.98,.66,.36)); box(c,W,H,True); glow(c,0,0,640,(1,.96,.7),.6); yemek(p,-10,-330*1,(.52,.32,.74),1.15,ad="Nermin"); yemek(p,-10,170+260*(1-b),(.98,.60,.20),1.15,ad="?" if p01>.45 else "")
    elif name in("defter","defter2"):
        table(c,W,H,(.50,.32,.52)); box(c,W,H,True); c.rotate(-.02); paper(p); D=("Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Pazartesi","Salı","Çarşamba"); off=-260*p01 if name=="defter" else -262
        for j,d_ in enumerate(D): Y=-330+j*165+off; p.line([(-466,Y+62),(466,Y+62)],lw=3,col=(.50,.60,.82,.55)); text(c,-330,Y-36,d_,54,(.80,.16,.24),"Hand",anchor=0); text(c,-330,Y+26,"Can yine aç geldi.",78,(.12,.06,.38),"Hand",anchor=0)
        if name=="defter2": glow(c,0,300,500,(1,.85,.4),.25); hand(p,-430,420,"og",1,.35)
    elif name=="dolap":
        fill(c,W,H,(.16,.58,.72),(.08,.38,.58)); box(c,W,H,True); p.rr(-420,-700,840,1300,20,fill=(.98,.76,.34,1),shade=True,lw=11); text(c,0,-600,"KAYIP EŞYA",128,(1,1,1),stroke=10); [p.rr(-380,y,760,24,6,fill=(.80,.52,.24,1),lw=7) for y in(-180,300)]
        for x,k_ in((-250,CORAL),(-20,TEAL)): p.smooth([(x-80,-190),(x-90,-330),(x,-400),(x+90,-330),(x+80,-190)],fill=(*k_,1),shade=True,k=.12); p.ell(x,-404,24,24,fill=(1,1,1,1),lw=6)
        p.line([(190,-190),(190,-420),(250,-450)],lw=22,col=(.62,.35,.95,1),out=6); glow(c,0,170,380,(1,.95,.6),.9*e); yemek(p,0,110-20*abs(math.sin(q*5)),(.98,.60,.20),.95); hand(p,-330,420-60*e,"cn",1,.5); hand(p,330,420-60*e,"cn",-1,-.5)
    elif name=="nermin":
        table(c,W,H,(.58,.38,.36)); box(c,W,H,True); k=1+.08*p01; c.scale(k,k); c.rotate(.05-.15*(1-e)); p.rr(-400,-480,800,920,14,fill=(.98,.94,.84,1),shade=True); c.save(); c.rectangle(-350,-430,700,700); c.clip(); c.push_group(); grad(c,-350,-430,700,700,(.90,.80,.62),(.70,.58,.44)); character(c,"zy",0,300,d=1,emo="sad",s=1.55,t=1); yemek(p,215,120,(.7,.6,.5),.52,open_=.6); c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgba(.80,.60,.36,.88); c.paint(); c.pop_group_to_source(); c.paint(); c.restore(); p.rr(-350,-430,700,700,4,lw=7); text(c,0,355,"Nermin, 2. sınıf",80,(.40,.26,.20),"Baloo"); hand(p,-410,430,"og",1,.35)
    elif name=="notkutu":
        rays(c,W,H,t,(1,.72,.28),(1,.80,.40),16); box(c,W,H,True); glow(c,0,0,640,(1,.97,.75),.8)
        yemek(p,0,60,(.98,.60,.20),1.7,open_=1,ic=lambda:(simit(p,-86,-40,1.25),p.ell(90,-20,74,74,fill=(.92,.20,.22,1),shade=True),p.line([(90,-88),(104,-130)],lw=13,col=(.40,.24,.14,1))))
        c.save(); c.translate(60,-470+260*(e-1)); c.rotate(-.07); p.rr(-330,-150,660,290,14,fill=(1,.93,.52,1),shade=True); text(c,0,-60,"Afiyet olsun.",100,(.14,.10,.42),"Hand"); text(c,60,60,"Sıfırcı Nermin",82,(.90,.14,.22),"Hand",alpha=ease(p01*4-1.4)); c.restore()
    elif name=="simitkutu":
        rays(c,W,H,t,(.20,.68,.84),(.28,.76,.92),16); box(c,W,H,True); glow(c,0,0,640,(1,.97,.75),.8)
        def ic(): c.save(); c.rectangle(-300,-300,300,400); c.clip(); simit(p,0,-60,1.7); c.restore()
        yemek(p,0,80,(.24,.72,.46),1.7,open_=1,ic=ic); c.save(); c.translate(130,-330); c.rotate(.08); c.scale(b,b); p.rr(-240,-90,480,180,14,fill=(1,1,1,1),shade=True); text(c,0,0,"Yarısı sizin!",96,(.10,.42,.84),"Hand"); c.restore()
    elif name in("ayna","ayna2","ayna3"):
        fill(c,W,H,(.42,.34,.82),(.70,.42,.80)); box(c,W,H,True); k=.95+.06*p01; c.scale(k,k)
        if name=="ayna": aynac(c,p,t,lambda:character(c,"ay",0,640,d=-1,t=t,emo="sly" if .35<p01<.75 else "neutral",s=1.75)); 
        elif name=="ayna2": aynac(c,p,t,lambda:character(c,"ay",30,680,d=-1,t=t,emo="angry",mouth=.4,s=1.75),1)
        else: # gerçek Elif aynanın içinde
            aynac(c,p,t,lambda:character(c,"el",10+5*math.sin(t*30),800,d=-1,t=t,emo="shock",mouth=.35+.45*abs(math.sin(q*9)),talk=True,s=1.75),1); c.save(); c.translate(-250,-430); u=back(p01*4-.8); c.scale(u,u); text(c,0,0,"İMDAT!",170,(1,.92,.30),stroke=15,rot=-.12); c.restore()
        if name=="ayna" and p01>.4: c.save(); c.translate(250,-420); u=back((p01-.4)*4); c.scale(u,u); text(c,0,0,"KIRP!",170,(1,.92,.30),stroke=15,rot=.12); c.restore()
    elif name=="brokoli":
        rays(c,W,H,t,(.98,.62,.22),(1,.72,.34),16); box(c,W,H,True); glow(c,0,0,620,(1,.97,.7),.7); p.ell(0,250,430,150,fill=(.95,.96,1,1),shade=True,lw=10); p.ell(0,240,330,104,lw=6,ink=(.30,.60,.90)); G=(.22,.62,.26)
        for x,y,s_ in((-170,170,1),(150,180,.95),(0,-60-24*math.sin(q*6),1.5)):
            c.save(); c.translate(x,y); c.scale(s_,s_); p.poly([(-28,0),(28,0),(38,100),(-38,100)],fill=(.62,.84,.40,1),shade=True,lw=8); [p.ell(a,b_,52,48,fill=(*G,1),shade=True,lw=8) for a,b_ in((-62,-10),(62,-10),(-34,-62),(34,-62),(0,-18))]; c.restore()
        p.line([(0,60),(-20,560)],lw=26,col=(.80,.84,.94,1),out=7); hand(p,-20,420,"ay",1,.05); text(c,0,-420,"NYAM!",190,(1,1,1),stroke=16,rot=-.06)
    elif name in("camel","elsol"):
        w_="dz" if name=="camel" else "kk"; fill(c,W,H,*(((.30,.52,.92),(.36,.24,.70)) if name=="camel" else ((.62,.56,.86),(.34,.28,.62)))); box(c,W,H,True); glow(c,0,-40,640,(.85,.95,1),.6); c.save(); c.rotate(.04*math.sin(q*9)); c.push_group(); c.save(); c.scale(2.4,2.4); hand(p,0,60,w_,1,0); c.restore(); g_=c.pop_group(); c.set_source(g_); c.paint_with_alpha(1-.62*ease(p01*1.5)); c.restore()
        r=random.Random(5)
        if name=="camel": [p.line([(-120,-90+i*56),(-60+i*30,-130+i*56)],lw=14,col=(1,1,1,.9*e)) for i in range(4)]
        for k_ in range(26): a=r.uniform(0,TAU); R=150+260*((p01*.8+r.random())%1); c.save(); c.translate(math.cos(a)*R,-40+math.sin(a)*R); c.rotate(t+k_); s_=r.uniform(7,18); c.set_source_rgba(.92,.97,1,.85); c.rectangle(-s_,-s_,2*s_,2*s_); c.fill(); c.restore()
    elif name=="ayaksol":
        c.save(); scene_bg(c,W,H,"roof",1.8+.1*p01,960,840,.55); solgun(c,.35); c.push_group(); character(c,"kk",960,GY,d=-1,t=t,emo="shock",seed=3); g_=c.pop_group(); a=ease(p01*1.6); m=cairo.LinearGradient(0,GY-190,0,GY-20); m.add_color_stop_rgba(0,1,1,1,1); m.add_color_stop_rgba(1,1,1,1,1-.95*a); c.set_source(g_); c.mask(m); r=random.Random(7)
        for k_ in range(34): u=(t*.35+r.random())%1; s_=r.uniform(3,8); c.set_source_rgba(.75,1,.80,(1-u)*a); c.rectangle(960+r.uniform(-90,90),GY-30-220*u,s_*2,s_*2); c.fill()
        c.restore()
    elif name=="ikisi":
        c.set_source_rgb(.12,.06,.26); c.paint()
        for s_,w_,x in((-1,"bb",-430),(1,"kk",430)):
            c.save(); c.rectangle(0 if s_<0 else W/2,0,W/2,H); c.clip(); rays(c,W,H,t*s_,*(((.10,.40,.76),(.16,.48,.86)) if s_<0 else ((.16,.62,.38),(.24,.72,.46))),16); box(c,W,H); glow(c,x,40,420,(1,1,.8),.5); a=.5+.5*math.sin(t*3.4+(0 if s_<0 else math.pi)); c.push_group(); character(c,w_,x,470,d=-s_,t=t,emo="worry",s=1.28 if w_=="bb" else 1.75); c.pop_group_to_source(); c.paint_with_alpha(.30+.70*a); c.restore()
        box(c,W,H); p.line([(0,-700),(0,700)],lw=18,col=(1,1,1,1)); c.save(); c.scale(b,b); text(c,0,-60,"?",560,(1,.90,.20),stroke=34); c.restore()
    elif name=="anahtar":
        rays(c,W,H,t,(.40,.16,.66),(.50,.24,.78),18); box(c,W,H,True); glow(c,0,-40,620,(1,.90,.45),.6); altin(p,-40,-70,2.0*b,t,-.35+.08*math.sin(q*3)); text(c,0,330,"7 ALTIN ANAHTAR",170,(1,.90,.20),stroke=16,alpha=ease(p01*4-.8))
        for j in range(7): a=back(p01*5-1.4-j*.35); c.save(); c.translate(-540+j*180,-420); c.scale(a,a); altin(p,0,0,.42,t+j,-.6); c.restore()
    elif name=="yarim":
        rays(c,W,H,t,(.24,.22,.62),(.32,.28,.74),16); box(c,W,H,True); g=130*ease(p01*2-.3)
        for s_,w_ in((-1,"bb"),(1,"kk")):
            c.save(); c.translate(s_*(90+g),0); c.rectangle(-900 if s_<0 else -90,-700,900+(90 if s_<0 else 90),1500); c.clip(); glow(c,s_*60,0,420,(.6,.8,1) if s_<0 else (.7,1,.6),.6); character(c,w_,s_*170,470,d=-s_,t=t,emo="sad" if s_<0 else "neutral",s=1.35 if s_<0 else 1.95); c.restore()
        Z=[(math.sin(j*2.4)*26,-560+j*112) for j in range(11)]; p.line(Z,lw=20,col=(1,.92,.40,1),out=9); text(c,-560,-430,"40",190,(1,1,1),stroke=16); text(c,560,-430,"10",190,(1,.90,.20),stroke=16)
    elif name in("m1","m2","m3"):
        n=int(name[1])
        def i1(c,p,t): p.ell(0,0,70,70,fill=(1,.72,.22,1),lw=8); [p.line([(math.cos(a+t)*92,math.sin(a+t)*92),(math.cos(a+t)*120,math.sin(a+t)*120)],lw=12,col=(1,.60,.16,1)) for a in[TAU*j/10 for j in range(10)]]; p.rr(-190,30,380,70,8,fill=(.40,.24,.50,1),lw=7)
        def i2(c,p,t): [p.line([(s_*170,40),(s_*44,0)],lw=46,col=(*k_,1),out=6) for s_,k_ in((-1,(.90,.92,.98)),(1,(.24,.66,.34)))]; [p.ell(s_*36,0,32,30,fill=(1,1,1,1),lw=7) for s_ in(-1,1)]; text(c,0,-90,"!",130,(.94,.16,.22))
        def i3(c,p,t): p.ell(-20,-20,82,82,fill=(.75,.92,1,1),lw=13); p.line([(42,42),(110,106)],lw=26,col=(.50,.30,.20,1),out=6); [p.ell(x,-30,9,13,fill=(*INK,1),lw=0) for x in(-46,8)]; p.line([(-46,14),(-20,24),(8,14)],lw=8)
        plate(c,W,H,t,p01,n,[["İki Kemal","gün batımına kadar"],["Dokunurlarsa","biri silinir"],["Onu kendisi","tanımalı"]][n-1],[i1,i2,i3][n-1],[(.96,.52,.14),(.90,.20,.36),(.12,.56,.80)][n-1])
    elif name=="telefon":
        rays(c,W,H,t,(.20,.62,.80),(.28,.72,.88),16); box(c,W,H,True); glow(c,0,0,600,(1,1,.85),.6); c.rotate(-.06+.08*math.sin(q*4)); hand(p,-270,330,"kk",1,.45); hand(p,270,330,"kk",-1,-.45); p.rr(-220,-440,440,850,54,fill=(.14,.14,.22,1),shade=True,lw=11); p.rr(-190,-400,380,770,30,fill=(.30,.60,1,1)); c.save(); p.c.rectangle(-190,-400,380,770); c.clip(); glow(c,0,0,420,(.8,.95,1),.7); character(c,"kk",0,330,d=1,t=t,emo="shock",s=1.5); c.restore(); text(c,-430,-300,"?",260,(1,.92,.30),stroke=18,rot=-.2); text(c,440,-250,"?",200,(1,.92,.30),stroke=16,rot=.2)
    elif name=="harita":
        table(c,W,H,(.56,.36,.26)); box(c,W,H,True); k=1+.08*p01; c.scale(k,k); c.rotate(.03); p.poly([(-620,-420),(-200,-440),(240,-414),(626,-434),(610,-60),(632,240),(604,430),(150,412),(-240,434),(-616,414),(-630,60)],fill=(.95,.84,.58,1),shade=True,lw=9); [p.line([(x,-430),(x+8,424)],lw=4,col=(.66,.50,.30,.6)) for x in(-210,214)]; K=(.24,.20,.50,1)
        p.poly([(-500,-120),(-500,-250),(-400,-330),(-300,-250),(-300,-120)],lw=11,ink=K[:3],fill=(1,1,1,.4)); text(c,-400,-70,"ev",80,K[:3],"Hand"); D=[(-290,-140),(-170,-60),(-190,80),(-40,150),(80,60),(220,90)]; n=max(2,int(1+len(D)*min(1,p01*1.6))); [p.line([(D[j][0]+(D[j+1][0]-D[j][0])*a,D[j][1]+(D[j+1][1]-D[j][1])*a),(D[j][0]+(D[j+1][0]-D[j][0])*(a+.14),D[j][1]+(D[j+1][1]-D[j][1])*(a+.14))],lw=13,col=(.90,.20,.24,1)) for j in range(min(n,len(D))-1) for a in(0,.25,.5,.75)]
        p.ell(380,-110,120,96,lw=12,ink=K[:3],fill=(.45,.75,.35,.55)); p.line([(380,-14),(380,110)],lw=15,col=K); [p.line([(380+s_*104,-110+j*40),(380+s_*170,-150+j*70)],lw=11,col=K) for s_ in(-1,1) for j in(0,1,2)]; a=back(p01*4-1.8); c.save(); c.translate(300,190); c.scale(a,a); [p.line([(-60*s_,-56),(60*s_,56)],lw=30,col=(.92,.12,.18,1),out=0) for s_ in(-1,1)]; c.restore(); text(c,-330,320,"Gizli! Kemal, 10",84,(.90,.16,.20),"Hand")
    elif name in("teneke","tenekeic"):
        rays(c,W,H,t,*(((.98,.60,.24),(1,.70,.34)) if name=="teneke" else ((.18,.66,.62),(.26,.76,.72))),16); box(c,W,H,True); glow(c,0,0,680,(1,.96,.65),.8); T=(.86,.24,.28)
        if name=="teneke": hand(p,-390,250,"rz",1,.7); hand(p,390,250,"rz",-1,-.7); c.save(); c.translate(0,40*(1-e)); p.rr(-340,-130,680,380,34,fill=(*T,1),shade=True,lw=11); p.rr(-360,-200,720,110,30,fill=(*lite(T,.15),1),shade=True,lw=11); p.ell(0,90,130,100,fill=(*CREAM,1),lw=8); text(c,0,90,"KEMAL",78,INK,"Hand"); [p.ell(x,y,r,r*.6,fill=(.55,.34,.22,.8),lw=0) for x,y,r in((-270,190,40),(250,-150,34),(290,150,26))]; c.restore()
        else:
            p.rr(-560,-60,1120,470,40,fill=(*T,1),shade=True,lw=12); p.rr(-510,-20,1020,390,26,fill=(.40,.12,.20,1),lw=8); a=[back(p01*4-j*.8) for j in range(3)]
            c.save(); c.translate(-340,150); c.scale(a[0],a[0]); p.ell(0,0,108,108,fill=(.30,.70,1,1),shade=True,lw=9); p.smooth([(-60,10),(0,-60),(64,-6),(0,40)],fill=(1,.80,.24,1),lw=0); p.ell(-36,-46,22,15,fill=(1,1,1,.9),lw=0); c.restore()
            c.save(); c.translate(-10,160); c.scale(a[1],a[1]); duduk_(p,0,0,1.0); c.restore(); c.save(); c.translate(330,140); c.scale(a[2],a[2]); c.rotate(.08); p.rr(-150,-100,300,200,8,fill=(.97,.90,.70,1),shade=True,lw=8); p.line([(-150,-96),(0,20),(150,-96)],lw=8); text(c,0,64,"Büyük Kemal'e",52,(.16,.18,.52),"Hand"); c.restore()
    elif name=="duduk":
        rays(c,W,H,t*2,(1,.74,.22),(1,.84,.38),20); box(c,W,H,True); glow(c,0,0,700,(1,1,.8),.8); s_=5*math.sin(t*50); c.save(); c.translate(-260+s_,120); character(c,"bb",0,560,d=1,t=t,emo="shock",mouth=.35,s=1.65); c.restore(); duduk_(p,72+s_,6,.80); u=(q*1.6)%1; [p.line([(330+j*110+u*60,-190-j*34),(366+j*110+u*60,-90),(330+j*110+u*60,10+j*34)],lw=22,col=(1,1,1,1),out=7) for j in range(3)]; c.save(); c.translate(420,260); c.scale(b,b); text(c,0,0,"FİİİT!",250,(.94,.16,.26),stroke=22,rot=-.06,halo=(1,1,1)) if 0 else text(c,0,0,"FİİİT!",250,(1,1,1),stroke=22,rot=-.06); c.restore()
    elif name=="gunbat":
        fill(c,W,H,(.42,.14,.50),(1,.48,.24)); box(c,W,H,True); y=60+230*p01; glow(c,0,y,760,(1,.82,.40),.95); p.ell(0,y,230,230,fill=(1,.76,.26,1),lw=0); rnd=random.Random(4); X=-1500
        while X<1500: w=rnd.uniform(130,240); h=rnd.uniform(60,210); p.rr(X,300-h*.4,w+6,1200,0,fill=(.17,.08,.30,1),lw=0); [p.rr(X+w*.3,340+k*80,26,34,3,fill=(1,.8,.4,1),lw=0) for k in range(2)]; X+=w
        text(c,0,-380,"SON 5 DAKİKA!",190,(1,1,1),stroke=18)
    elif name=="mektupk": table(c,W,H,(.60,.36,.30)); box(c,W,H,True); mektupsayfa(c,p,t,p01,("Büyük Kemal,","Umarım ressam","olmuşsundur."))
    elif name=="mektupk2": table(c,W,H,(.60,.36,.30)); box(c,W,H,True); mektupsayfa(c,p,t,p01,("Olamadıysan üzülme.","Ama ne olur,","beni unutma."),"Kemal, 10 yaş")
    elif name=="kucak":
        rays(c,W,H,t*1.5,(1,.72,.24),(1,.82,.40),22); box(c,W,H); u=ease(p01*1.5); glow(c,0,60,500+500*u,(1,1,.85),.95); g=300*(1-ease(p01*2.4)); character(c,"bb",-90-g,520,d=1,t=t,emo="sad" if p01<.4 else "happy",s=1.35); c.push_group(); character(c,"kk",120+g,520,d=-1,t=t,emo="happy",s=1.5); c.pop_group_to_source(); c.paint_with_alpha(1-ease((p01-.45)*2.2)); r=random.Random(3)
        for k_ in range(70): v=(p01*1.3+r.random())%1; a=ease((p01-.4)*4); X=120+r.uniform(-150,150); c.set_source_rgba(1,.96,.60,a*(1-v)); s_=r.uniform(4,11); c.arc(X+(-200-X)*v,r.uniform(-50,480)*(1-v)+120*v,s_,0,TAU); c.fill()
        z=ease((p01-.78)*4.5); c.set_source_rgba(1,.98,.88,z); c.paint()
    elif name=="kalp":
        rays(c,W,H,t,(.98,.50,.30),(1,.62,.38),18); box(c,W,H); character(c,"bb",0,900,d=1,t=t,emo="happy",s=2.5); y=215; k=1+.07*abs(math.sin(t*3.2)); c.save(); c.translate(-10,y-30); c.scale(k,k); glow(c,0,0,330,(1,.95,.55),.9); p.smooth([(0,150),(-160,10),(-150,-110),(-70,-130),(0,-70),(70,-130),(150,-110),(160,10)],fill=(1,.36,.44,1),shade=True,lw=11,k=.14); c.scale(.62,.62); character(c,"kk",0,20,d=1,t=t,emo="happy",headonly=True); c.restore()
    elif name=="duvar":
        fill(c,W,H,(.98,.88,.70),(.94,.78,.58)); box(c,W,H,True); a=[ease(p01*3.6-j*.6) for j in range(5)]
        c.save(); c.scale(max(.01,a[0]),max(.01,a[0])); p.line([(0,430),(-4,-80)],lw=110,col=(.58,.36,.22,1),out=9); [p.line([(-6,140),(s_*230,-80)],lw=46,col=(.58,.36,.22,1),out=8) for s_ in(-1,1)]; [p.ell(x,y,r,r*.86,fill=(*g_,1),shade=True,lw=9) for x,y,r,g_ in((-280,-160,190,(.30,.70,.36)),(270,-170,200,(.38,.78,.40)),(0,-280,240,(.46,.84,.42)))]; [p.ell(x,y,26,26,fill=(.72,.46,.24,1),lw=6) for x,y in((-330,-140),(-60,-300),(110,-220),(300,-190),(200,-90),(-210,-70))]; c.restore()
        for j,(x,cl,h,s_) in enumerate(((-640,(.90,.92,.98),(.33,.25,.25),1.15),(-440,(.24,.66,.34),(.36,.25,.22),.85),(430,(1,.72,.12),(.24,.15,.16),.9),(620,(.95,.30,.28),(.58,.20,.12),1.0))):
            u=a[min(4,j+1)]
            if u>0: c.save(); c.translate(x,430-280*s_); c.scale(u,u); kid(p,0,0,cl if j else (.16,.42,.80),h,s_); c.restore()
        hand(p,-300+640*min(1,p01*1.1),330+14*math.sin(t*18),"bb",-1,-.32)
def duduk_(p,x,y,s=1):
    """hakem düdüğü"""
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); M=(.80,.86,.96); p.poly([(-190,-66),(60,-66),(60,16),(-190,-6)],fill=(*M,1),shade=True,lw=10); p.ell(80,30,112,104,fill=(*M,1),shade=True,lw=10); p.ell(80,34,44,42,fill=(.34,.38,.56,1),lw=8); p.rr(-40,-78,60,34,6,fill=(.34,.38,.56,1),lw=7); p.ell(206,-20,28,28,lw=11); c.restore()
