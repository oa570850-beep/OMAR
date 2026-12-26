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
def thumb5():
    s,c=new(1280,720); rays(c,1280,720,.2,(.30,.20,.62),(.38,.27,.72),16); glow(c,930,430,520,(.95,.70,1),.7)
    for w,x,y,z in(("bb",112,875,.88),("an",322,870,.92),("dz",532,790,.98)): character(c,w,x,y=y,d=1,emo="shock" if w=="dz" else "worry",mouth=.5 if w=="dz" else 0,t=1,s=z); text(c,x+12,{"bb":225,"an":255,"dz":318}[w],"?",120,(1,.93,.35),stroke=11)
    character(c,"el",945,y=905,d=-1,emo="sad",mouth=.6,t=1,s=1.42)
    text(c,640,84,"HERKES BENİ UNUTTU!",122,(1,.93,.35),stroke=14); s.write_to_png(K+"kapak_uzun2.png")
dict(e=thumb5,d=thumb4,p=profil,a=lambda:(logo(),sheet_()),b=lambda:(banner(),thumb()),c=thumb3)[sys.argv[1]]()
