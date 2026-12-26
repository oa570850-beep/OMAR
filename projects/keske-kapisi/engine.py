"""Keşke Kapısı çizim motoru: kâğıt kesme (cut-out) karakterler, mekânlar ve ayrıntı çekimleri. pycairo."""
import cairo, math, os, random
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H0=os.path.dirname(os.path.abspath(__file__)); TAU=math.tau
INK=(.09,.13,.22); CREAM=(.99,.95,.86); BLUE=(.10,.33,.72); BRASS=(.93,.68,.22); CORAL=(.94,.40,.32); TEAL=(.09,.55,.55)
GY=960  # zemin
SOUL=dict(dz=(1,.60,.16),bb=(.22,.72,.95),el=(.98,.45,.62),an=(.45,.82,.52),tk=(.98,.80,.30),pt=(.80,.80,.85),og=(.78,.62,.95),cn=(.62,.85,.35))
NAME=dict(dz="DENİZ",bb="BABA",el="ELİF",an="ANNE",tk="TOKMAK",pt="PATRON",og="ÖĞRETMEN",cn="CAN")
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def dark(c,k=.25): return mix(c,INK,k)
def lite(c,k=.25): return mix(c,(1,1,1),k)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)

# ---------- metin ----------
@lru_cache(400)
def _txt(s,size,col,font,stroke,scol):
    f=ImageFont.truetype(f"{H0}/fonts/{font}.ttf",size)
    if font=="Baloo": f.set_variation_by_axes([800])
    b=f.getbbox(s,stroke_width=stroke); im=Image.new("RGBA",(b[2]-b[0]+8,b[3]-b[1]+8))
    c=tuple(int(v*255) for v in col); k=tuple(int(v*255) for v in scol)
    ImageDraw.Draw(im).text((4-b[0],4-b[1]),s,font=f,fill=c+(255,),stroke_width=stroke,stroke_fill=k+(255,))
    return surf(im)
def surf(im):
    a=np.asarray(im.convert("RGBA")).astype(np.float32); al=a[...,3:]/255
    o=np.dstack([a[...,2:3]*al,a[...,1:2]*al,a[...,0:1]*al,a[...,3:]]).astype(np.uint8).copy()
    return cairo.ImageSurface.create_for_data(o,cairo.FORMAT_ARGB32,o.shape[1],o.shape[0])
def text(c,x,y,s,size,col=INK,font="Lalezar",stroke=0,scol=INK,rot=0,alpha=1,q=2,anchor=.5):
    t=_txt(s,int(size*q),col,font,int(stroke*q),scol); w,h=t.get_width()/q,t.get_height()/q
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(1/q,1/q); c.set_source_surface(t,-w*q*anchor,-h*q/2); c.paint_with_alpha(alpha); c.restore(); return w

# ---------- kalem ----------
class Pen:
    def __init__(s,c,lw=6,edge=False): s.c,s.lw,s.edge=c,lw,edge
    def _done(s,fill,lw,shade,ink):
        c=s.c; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if s.edge: c.set_source_rgb(*CREAM); c.set_line_width(24); c.stroke_preserve(); c.fill(); return
        if fill:
            c.set_source_rgba(*fill); c.fill_preserve()
            if shade:
                x0,y0,x1,y1=c.path_extents(); g=cairo.LinearGradient(x0,y0,x1,y1*.55+y0*.45)
                g.add_color_stop_rgba(0,1,1,1,.13); g.add_color_stop_rgba(.55,0,0,0,0); g.add_color_stop_rgba(1,*INK,.24); c.set_source(g); c.fill_preserve()
        w=s.lw if lw is None else lw
        if w: c.set_source_rgba(*ink); c.set_line_width(w); c.stroke()
        else: c.new_path()
    def poly(s,p,fill=None,lw=None,shade=False,ink=INK,close=True):
        s.c.new_path(); [s.c.line_to(*q) for q in p]
        if close: s.c.close_path()
        s._done(fill,lw,shade,ink)
    def smooth(s,p,fill=None,lw=None,shade=False,ink=INK,k=.18):
        c=s.c; n=len(p); c.new_path(); c.move_to(*p[0])
        for i in range(n):
            a,b,d,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
            c.curve_to(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,*d)
        c.close_path(); s._done(fill,lw,shade,ink)
    def ell(s,x,y,rx,ry,fill=None,lw=None,shade=False,ink=INK,a0=0,a1=TAU):
        c=s.c; c.new_path(); c.save(); c.translate(x,y); c.scale(max(rx,.1),max(ry,.1)); c.arc(0,0,1,a0,a1); c.restore(); s._done(fill,lw,shade,ink)
    def rr(s,x,y,w,h,r,fill=None,lw=None,shade=False,ink=INK):
        c=s.c; r=min(r,w/2,h/2); c.new_path(); c.arc(x+w-r,y+r,r,-TAU/4,0); c.arc(x+w-r,y+h-r,r,0,TAU/4); c.arc(x+r,y+h-r,r,TAU/4,TAU/2); c.arc(x+r,y+r,r,TAU/2,TAU*.75); c.close_path(); s._done(fill,lw,shade,ink)
    def line(s,p,lw=None,col=INK,out=0):
        c=s.c; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        lw=lw or s.lw
        def pth():
            c.new_path(); c.move_to(*p[0])
            if len(p)==3: a,b,d=p; c.curve_to(a[0]+(b[0]-a[0])*.8,a[1]+(b[1]-a[1])*.8,d[0]+(b[0]-d[0])*.8,d[1]+(b[1]-d[1])*.8,*d)
            else: [c.line_to(*q) for q in p[1:]]
        if s.edge: pth(); c.set_source_rgb(*CREAM); c.set_line_width(lw+out*2+16); c.stroke(); return
        if out: pth(); c.set_source_rgb(*INK); c.set_line_width(lw+out*2); c.stroke()
        pth(); c.set_source_rgba(*col); c.set_line_width(lw); c.stroke()
def grad(c,x,y,w,h,a,b,horiz=False):
    g=cairo.LinearGradient(x,y,x+w if horiz else x,y if horiz else y+h)
    for i,k in ((0,a),(1,b)): g.add_color_stop_rgba(i,*(k if len(k)==4 else (*k,1)))
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def glow(c,x,y,r,col,a=.6):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()

# ---------- karakterler ----------
SK=dict(dz=(.90,.66,.47),el=(.93,.70,.52),an=(.90,.67,.50),bb=(.84,.60,.43),pt=(.93,.68,.58),og=(.72,.48,.34),cn=(.97,.78,.62))
CH=dict( # bacak, gövde yük., gövde gen., kafa yarı gen./yük.
 dz=(105,165,150,112,112),el=(150,190,160,108,122),an=(190,225,185,108,124),bb=(215,250,205,104,140),pt=(165,270,290,130,122),og=(190,235,180,106,124),cn=(105,160,150,118,106))
TOP=dict(dz=(.98,.74,.22),el=CORAL,an=(.30,.60,.42),bb=(.93,.94,.95),pt=(.36,.38,.47),og=(.50,.36,.66),cn=(.36,.64,.86))
LEG=dict(dz=(.13,.45,.50),el=(.24,.28,.50),an=(.55,.36,.30),bb=(.24,.27,.36),pt=(.28,.30,.38),og=(.30,.24,.38),cn=(.62,.42,.26))
def head_y(w): l,th,tw,hw,hh=CH[w]; return GY-(l+th+hh-14)
def squircle(hw,hh,n=3.0,m=28): return [(math.copysign(abs(math.cos(a))**(2/n),math.cos(a))*hw,math.copysign(abs(math.sin(a))**(2/n),math.sin(a))*hh) for a in [TAU*i/m for i in range(m)]]
POSE=dict(neutral=((62,60),(48,150)),happy=((120,-70),(-30,130)),angry=((150,-10),(12,95)),worry=((40,40),(62,55)),shock=((118,-60),(-100,-55)),sad=((30,170),(10,170)),sly=((60,70),(8,100)))
def character(c,w,x,y=GY,d=1,t=0,mouth=0,emo="neutral",soul=None,talk=False,walk=0,look=0,s=1.0,headonly=False,seed=0):
    soul=soul or w; swapped=soul!=w; l,th,tw,hw,hh=CH[w]; q=math.floor(t*12)/12  # stop-motion adımı
    br=math.sin(q*2.4+seed)*2.5; bob=(math.sin(q*9)*3+mouth*-7) if talk else 0
    hop=abs(math.sin(q*9))*14 if walk else 0
    c.save(); c.translate(x,y-hop); c.scale(d*s,s)
    if not headonly:
        c.save(); c.scale(1,.16); c.set_source_rgba(*INK,.30); c.arc(12,hop*6,tw*.72,0,TAU); c.fill(); c.restore()
    for edge in (True,False):
        p=Pen(c,6,edge); hyp=-(l+th); top=TOP[w]
        def arm(front):
            hx,hyy=POSE[emo][0 if front else 1]; k=tw/170
            sx=(-1 if not front else 1)*tw*.36 if front else -tw*.36
            sx=tw*.30 if front else -tw*.40; sy=hyp+38+br
            wob=(math.sin(q*8+seed)*16*(.4+mouth) if talk and front else math.sin(q*2+seed)*3)
            if emo=="shock" and not front: hx=-85
            ax,ay=sx+hx*k*(.95 if w in("dz","cn") else 1.1)+(0 if front else -14),sy+hyy*(.72 if w in("dz","cn") else 1)+wob
            ex=(sx+ax)/2+(34 if front else -40); ey=max(sy,ay)*.55+min(sy,ay)*.45+26
            sl=dark(top,.06) if w!="dz" else top
            p.line([(sx,sy),(ex,ey),(ax,ay)],lw=tw*.20,col=(*sl,1),out=5)
            p.ell(ax,ay,tw*.135,tw*.13,fill=(*SK[w],1),lw=5)
            if not edge:
                p.line([(ax+4,ay-tw*.03),(ax+tw*.09,ay-tw*.05)],lw=4); p.line([(ax+5,ay+tw*.03),(ax+tw*.10,ay+tw*.03)],lw=4)
                if emo=="angry" and front: p.line([(ax+tw*.08,ay-8),(ax+tw*.26,ay-16)],lw=tw*.075,col=(*SK[w],1),out=4)
        if not headonly:
            arm(False)
            for sg in(-1,1): # bacaklar
                st=math.sin(q*14)*38*sg if walk else 0
                p.line([(sg*tw*.2,-l-10),(sg*tw*.22+st,-22)],lw=tw*.23,col=(*LEG[w],1),out=5)
                p.smooth([(sg*tw*.2+st-22,-26),(sg*tw*.2+st+24,-28),(sg*tw*.2+st+50,-6),(sg*tw*.2+st+40,2),(sg*tw*.2+st-24,2)],fill=(*((.85,.30,.26) if w in("dz","cn") else (.20,.16,.20)),1),lw=5)
            if w in("an","og"): p.smooth([(-tw*.40,-l-70),(tw*.40,-l-70),(tw*.58,-l+72),(-tw*.58,-l+72)],fill=(*LEG[w],1),shade=True,k=.06)
            b=br; bod=[(-tw*.34,hyp+b),(tw*.34,hyp+b),(tw*.47,hyp+40+b),(tw*(.50 if w!="pt" else .60),-l-30),(tw*.42,-l+14),(-tw*.42,-l+14),(-tw*(.50 if w!="pt" else .60),-l-30),(-tw*.47,hyp+40+b)]
            p.smooth(bod,fill=(*top,1),shade=True,k=.12)
            if not edge: # giysi ayrıntıları
                if w=="dz":
                    for i in range(3): p.line([(-tw*.42,hyp+42+i*34+b),(tw*.44,hyp+42+i*34+b)],lw=9,col=(.96,.50,.20,1))
                    p.rr(-tw*.30,hyp+78+b,tw*.64,th-70,18,fill=(*LEG[w],1),lw=5,shade=True); p.line([(-tw*.26,hyp+84+b),(-tw*.30,hyp+8+b)],lw=15,col=(*LEG[w],1),out=3); p.line([(tw*.28,hyp+84+b),(tw*.30,hyp+8+b)],lw=15,col=(*LEG[w],1),out=3)
                    p.rr(-tw*.10,hyp+102+b,tw*.26,34,6,fill=(*dark(LEG[w],.2),1),lw=3); p.ell(tw*.2,hyp+128+b,7,9,fill=(*CORAL,1),lw=0)
                elif w=="el":
                    p.poly([(-tw*.12,hyp+b),(tw*.16,hyp+b),(tw*.12,-l+8),(-tw*.08,-l+8)],fill=(*CREAM,1),lw=4); p.ell(tw*.03,hyp+92+b,13,13,fill=(*TEAL,1),lw=3)
                elif w=="an":
                    p.poly([(-tw*.14,hyp+b),(tw*.2,hyp+b),(tw*.03,hyp+88+b)],fill=(*CREAM,1),lw=4); [p.ell(tw*.03,hyp+118+i*36+b,6,6,fill=(*BRASS,1),lw=2) for i in range(3)]
                elif w=="bb":
                    p.poly([(-tw*.18,hyp+b),(tw*.22,hyp+b),(tw*.02,hyp+44+b)],fill=(*SK[w],1),lw=4)
                    p.poly([(-6,hyp+36+b),(24,hyp+36+b),(32,hyp+150+b),(10,hyp+184+b),(-14,hyp+150+b)],fill=(.60,.16,.24,1),lw=5)
                    p.line([(-tw*.45,-l-4),(tw*.45,-l-4)],lw=20,col=(.36,.22,.16,1),out=3); p.rr(-6,-l-17,34,26,4,fill=(*BRASS,1),lw=3)
                elif w=="pt":
                    p.poly([(-tw*.16,hyp+b),(tw*.2,hyp+b),(tw*.03,hyp+140+b)],fill=(*CREAM,1),lw=5); p.poly([(-4,hyp+18+b),(22,hyp+18+b),(26,hyp+104+b),(9,hyp+124+b),(-8,hyp+104+b)],fill=(.16,.45,.36,1),lw=4)
                elif w=="og":
                    p.smooth([(-tw*.3,hyp+4+b),(tw*.3,hyp+4+b),(tw*.2,hyp+46+b),(-tw*.2,hyp+46+b)],fill=(*BRASS,1),lw=4)
                elif w=="cn": p.poly([(0,hyp+40+b),(12,hyp+70+b),(44,hyp+72+b),(18,hyp+92+b),(28,hyp+124+b),(0,hyp+104+b),(-28,hyp+124+b),(-18,hyp+92+b),(-44,hyp+72+b),(-12,hyp+70+b)],fill=(*BRASS,1),lw=4)
            p.line([(0,hyp+12+b),(0,hyp-16+b)],lw=46,col=(*dark(SK[w],.12),1),out=5)
        # kafa
        c.save(); c.translate(6,(hyp-hh+14+br+bob) if not headonly else 0)
        tilt=dict(sad=.07,worry=-.05,sly=.06,shock=-.04).get(emo,0)+(math.sin(q*6+seed)*.022 if talk else 0); c.rotate(tilt)
        _head(p,w,hw,hh,q,mouth,emo,soul,swapped,look,seed); c.restore()
        if not headonly: arm(True)
    c.restore()
HAIR=dict(dz=(.20,.13,.12),el=(.42,.17,.13),an=(.13,.12,.18),bb=(.27,.22,.22),og=(.15,.10,.10),cn=(.83,.44,.16),pt=(.62,.60,.60))
def _head(p,w,hw,hh,q,mouth,emo,soul,swapped,look,seed):
    e=p.edge; sk=(*SK[w],1); hr=(*HAIR[w],1); hl=(*lite(HAIR[w],.22),1); fx=hw*.20+look*8
    # arka saç
    if w=="el": p.smooth([(-hw*.8,-hh*.75),(hw*.4,-hh*1.1),(hw*1.0,-hh*.2),(hw*.8,hh*.9),(hw*.3,hh*1.0),(-hw*.6,hh*1.65),(-hw*1.35,hh*1.5),(-hw*1.22,hh*.4),(-hw*1.2,-hh*.3)],fill=hr,shade=True)
    if w=="an": p.smooth([(-hw*.9,-hh*.8),(0,-hh*1.2),(hw*.95,-hh*.7),(hw*1.05,hh*.5),(hw*.7,hh*.82),(-hw*.9,hh*.86),(-hw*1.3,hh*.6),(-hw*1.2,-hh*.1)],fill=hr,shade=True)
    if w=="og": p.ell(-hw*.55,-hh*1.12,hw*.48,hw*.46,fill=hr,shade=True)
    if w!="pt" and w!="cn": p.ell(-hw*.98,hh*.12,hw*.17,hh*.17,fill=sk,lw=5)
    else: p.ell(-hw*.99,hh*.05,hw*.19,hh*.2,fill=sk,lw=5)
    n=dict(dz=3.4,bb=4.0,cn=2.6,pt=2.5).get(w,2.7); pts=squircle(hw,hh,n)
    if w=="pt": pts=[(x*(1+.16*(y/hh)),y) for x,y in pts]
    if w in("el","an","og"): pts=[(x*(1-.10*max(0,y/hh)),y) for x,y in pts]
    p.smooth(pts,fill=sk,shade=True,k=.17)
    # ön saç
    if w=="dz": p.smooth([(-hw*1.04,hh*.02),(-hw*1.1,-hh*.7),(-hw*.72,-hh*1.12),(-hw*.5,-hh*1.42),(-hw*.12,-hh*1.16),(hw*.22,-hh*1.5),(hw*.42,-hh*1.14),(hw*.9,-hh*1.18),(hw*1.06,-hh*.55),(hw*.76,-hh*.62),(hw*.5,-hh*.36),(hw*.18,-hh*.66),(-hw*.18,-hh*.36),(-hw*.5,-hh*.62),(-hw*.8,-hh*.2)],fill=hr,shade=True,k=.13)
    if w=="el":
        p.smooth([(-hw*1.04,hh*.35),(-hw*1.08,-hh*.6),(-hw*.4,-hh*1.13),(hw*.5,-hh*1.08),(hw*1.03,-hh*.5),(hw*1.04,-hh*.1),(hw*.62,-hh*.52),(hw*.05,-hh*.60),(-hw*.5,-hh*.36),(-hw*.84,hh*.1)],fill=hr,shade=True)
        p.line([(-hw*.98,-hh*.62),(-hw*.2,-hh*1.16),(hw*.74,-hh*.92)],lw=20,col=(*BRASS,1),out=5)
    if w=="an":
        p.smooth([(-hw*1.06,hh*.5),(-hw*1.1,-hh*.5),(-hw*.5,-hh*1.12),(hw*.5,-hh*1.12),(hw*1.06,-hh*.5),(hw*1.05,hh*.2),(hw*.84,-hh*.2),(hw*.5,-hh*.62),(-hw*.1,-hh*.5),(-hw*.74,-hh*.2)],fill=hr,shade=True)
        p.ell(-hw*.98,hh*.40,10,15,fill=(*BRASS,1),lw=4)
    if w=="bb":
        p.smooth([(-hw*1.06,hh*.02),(-hw*1.10,-hh*.62),(-hw*.75,-hh*1.10),(-hw*.05,-hh*1.17),(hw*.62,-hh*1.13),(hw*1.0,-hh*.84),(hw*.94,-hh*.62),(hw*.40,-hh*.80),(-hw*.25,-hh*.66),(-hw*.72,-hh*.52),(-hw*.80,-hh*.02)],fill=hr,shade=True,k=.14)
        p.smooth([(-hw*1.05,hh*.05),(-hw*1.07,-hh*.34),(-hw*.84,-hh*.36),(-hw*.80,hh*.05)],fill=(.62,.62,.66,1),lw=4)
    if w=="og": p.smooth([(-hw*1.05,hh*.1),(-hw*1.05,-hh*.65),(-hw*.4,-hh*1.10),(hw*.5,-hh*1.08),(hw*1.03,-hh*.4),(hw*.6,-hh*.62),(-hw*.2,-hh*.68),(-hw*.76,-hh*.3)],fill=hr,shade=True)
    if w=="pt" : p.smooth([(-hw*1.08,hh*.12),(-hw*1.02,-hh*.42),(-hw*.76,-hh*.40),(-hw*.80,hh*.10)],fill=hr,lw=5)
    if w=="cn":
        p.smooth([(-hw*1.05,hh*.2),(-hw*1.0,-hh*.4),(-hw*.7,-hh*.4),(-hw*.76,hh*.15)],fill=hr,lw=5)
        p.smooth([(-hw*1.06,-hh*.36),(-hw*.86,-hh*1.05),(0,-hh*1.32),(hw*.84,-hh*1.0),(hw*1.02,-hh*.40),(0,-hh*.52)],fill=(.30,.62,.34,1),shade=True)
        p.smooth([(hw*.1,-hh*.54),(hw*1.0,-hh*.50),(hw*1.62,-hh*.30),(hw*1.5,-hh*.16),(hw*.8,-hh*.30)],fill=(.22,.50,.28,1),lw=6)
    if e: return
    # yüz
    ey=hh*(.02 if w!="cn" else .10); dx=hw*.36; er=hw*.205; eh=er*1.18
    bl=((q*1.0+seed*1.7)%3.1)<.13; op=dict(shock=1.22,sly=.62,sad=.74,angry=.80,worry=1.02).get(emo,1.0)
    for sg in(-1,1): p.ell(fx+sg*hw*.56,hh*.40,hw*.17,hh*.10,fill=(*CORAL,.30),lw=0)
    for sg in(-1,1):
        X=fx+sg*dx*(1 if sg<0 else .94)
        if bl: p.line([(X-er*.9,ey+4),(X,ey+er*.4),(X+er*.9,ey+4)],lw=7); continue
        p.c.save(); p.ell(X,ey,er,eh,fill=(1,.99,.96,1),lw=5)
        p.c.new_path(); p.c.save(); p.c.translate(X,ey); p.c.scale(er-2,eh-2); p.c.arc(0,0,1,0,TAU); p.c.restore(); p.c.clip()
        ir=er*(.62 if emo!="shock" else .46); ix=X+er*.24+look*er*.3; iy=ey+(er*.18 if emo=="sad" else 0)
        if swapped: glow(p.c,ix,iy,ir*1.7,SOUL[soul],.55); p.ell(ix,iy,ir,ir,fill=(*SOUL[soul],1),lw=3); p.ell(ix,iy,ir*.5,ir*.5,fill=(*INK,1),lw=0)
        else: p.ell(ix,iy,ir,ir,fill=(*((.30,.18,.12)),1),lw=0); p.ell(ix,iy,ir*.62,ir*.62,fill=(*INK,1),lw=0)
        p.ell(ix+ir*.32,iy-ir*.36,ir*.26,ir*.26,fill=(1,1,1,1),lw=0)
        if op<.95:
            cut=ey-eh+2*eh*(1-op); sl=(sg*(-10) if emo=="angry" else sg*8 if emo=="sad" else 0)
            p.poly([(X-er-6,ey-eh-6),(X+er+6,ey-eh-6),(X+er+6,cut+sl),(X-er-6,cut-sl)],fill=(*dark(SK[w],.10),1),lw=5)
        p.c.restore()
        if w in("el","an","og"): p.line([(X+sg*er*.75,ey-eh*.7),(X+sg*er*1.35,ey-eh*1.02)],lw=6)
        by=ey-eh-hh*.13; tl,li=dict(angry=(15,12),sad=(-13,2),worry=(-15,-4),shock=(-4,-20),happy=(-3,-8),sly=(10 if sg>0 else -8,4 if sg>0 else -8)).get(emo,(0,0))
        th=dict(pt=17,bb=13,dz=11).get(w,8); p.line([(X-er*.95,by+li+(-sg*tl if 1 else 0)*(1)+0),(X,by+li-5),(X+er*.95,by+li+sg*tl*-1*-1 if 0 else by+li+(-sg*tl)*-1)] if 0 else [(X-sg*er*.95,by+li+tl),(X,by+li-3),(X+sg*er*.95,by+li-tl)],lw=th,col=(*(dark(HAIR[w],.2) if w!="cn" else HAIR[w]),1))
    if w=="bb":
        for sg in(-1,1): p.rr(fx+sg*dx-er*1.28,ey-eh*1.08,er*2.56,eh*2.2,10,fill=(.8,.95,1,.13),lw=6,ink=(.16,.17,.22))
        p.line([(fx-dx+er*1.28,ey-4),(fx+dx-er*1.28,ey-4)],lw=6); p.line([(fx-dx-er*1.28,ey-6),(-hw*.95,ey-10)],lw=6)
    # burun
    nx=fx+hw*.16; ny=ey+hh*.30
    if w=="bb": p.line([(nx-8,ny-24),(nx+24,ny+10),(nx-6,ny+14)],lw=6)
    elif w=="pt": p.ell(nx+4,ny,24,19,fill=(*mix(SK[w],CORAL,.35),1),lw=5)
    else: p.line([(nx-7,ny-8),(nx+12,ny+4),(nx-5,ny+7)],lw=5)
    if w=="cn": [p.ell(fx+a*hw,ey+hh*.33+b,4,4,fill=(.78,.42,.22,1),lw=0) for a,b in((-.62,0),(-.48,8),(-.54,-9),(.60,0),(.72,7),(.68,-9))]
    if w=="dz": p.smooth([(fx-hw*.72,hh*.36),(fx-hw*.52,hh*.30),(fx-hw*.44,hh*.42),(fx-hw*.62,hh*.50)],fill=(*BLUE,.9),lw=0)
    if w=="el" or w=="an" : pass
    # ağız
    mx=fx+hw*.10; my=hh*(.62 if w!="bb" else .60); m=mouth
    if m>.10:
        rw=hw*(.20+.12*m)*(1.25 if emo in("happy","angry") else .95); rh=hh*(.05+.21*m)
        c=p.c; p.smooth([(mx-rw,my-rh*.35),(mx,my-rh*(.62 if emo!="happy" else .30)),(mx+rw,my-rh*.35),(mx+rw*.72,my+rh*.75),(mx,my+rh),(mx-rw*.72,my+rh*.75)],fill=(.36,.08,.13,1),lw=6)
        c.save(); c.rectangle(mx-rw*.95,my-rh*.6,rw*1.9,rh*1.55); c.clip()
        if m>.3: p.ell(mx,my+rh*.95,rw*.55,rh*.55,fill=(.92,.42,.42,1),lw=0)
        p.rr(mx-rw*.62,my-rh*.42,rw*1.24,max(3,rh*.34),4,fill=(1,1,.97,1),lw=0); c.restore()
    else:
        k=dict(happy=16,sad=-12,angry=-9,worry=-6,sly=9,shock=0).get(emo,5); r=hw*.24
        if emo=="shock": p.ell(mx,my,hw*.09,hh*.08,fill=(.36,.08,.13,1),lw=5)
        elif emo=="sly": p.line([(mx-r*.8,my+2),(mx+r*.4,my+6),(mx+r*1.1,my-13)],lw=7)
        else: p.line([(mx-r,my-k*.4),(mx,my+k),(mx+r,my-k*.4)],lw=7)
    if emo=="sad" : p.ell(fx-dx+2,ey+eh+16+((q*30+seed*9)%34),6,9,fill=(.55,.85,1,.95),lw=3)
    if emo=="worry": p.smooth([(-hw*.78,-hh*.40),(-hw*.66,-hh*.18),(-hw*.76,-hh*.06),(-hw*.88,-hh*.18)],fill=(.6,.88,1,1),lw=4)

# ---------- kapı ve Tokmak ----------
def tokmak(c,x,y,s=1,t=0,mouth=0,emo="neutral"):
    q=math.floor(t*12)/12; p=Pen(c,6); c.save(); c.translate(x,y); c.scale(s,s); c.rotate(math.sin(q*3)*.02)
    pts=[]
    for i in range(24):
        a=TAU*i/24; r=88 if i%2 else 102; pts.append((math.cos(a)*r,math.sin(a)*r*1.02))
    p.smooth(pts,fill=(*dark(BRASS,.32),1),shade=True); p.ell(0,0,78,80,fill=(*BRASS,1),shade=True)
    p.ell(-28,-44,26,12,fill=(1,1,1,.35),lw=0)
    bl=(q%2.9)<.13
    for sg in(-1,1):
        X=sg*28; sq=dict(shock=1.2,sly=.65,sad=.75,angry=.75).get(emo,1)
        if bl: p.line([(X-15,-8),(X,-2),(X+15,-8)],lw=6)
        else:
            p.ell(X,-10,18,21*sq,fill=(1,.98,.9,1),lw=5); p.ell(X-3,-8,9,10*min(1,sq+.1),fill=(*INK,1),lw=0); p.ell(X,-12,3,3,fill=(1,1,1,1),lw=0)
        tl=dict(angry=11,sad=-10,shock=-3,sly=8 if sg>0 else -6).get(emo,0); p.line([(X-sg*17,-42+tl),(X+sg*18,-43-tl)],lw=11,col=(*dark(BRASS,.62),1))
    p.smooth([(-9,8),(9,8),(15,24),(0,30),(-15,24)],fill=(*dark(BRASS,.12),1),lw=4)
    if mouth>.1: p.ell(0,48,16+8*mouth,4+15*mouth,fill=(.30,.10,.10,1),lw=5)
    else: p.line([(-18,46),(0,46+dict(sad=-6,angry=-4).get(emo,8)),(18,46)],lw=6)
    sw=math.sin(q*7)*.16*(mouth*1.5+.25); c.rotate(sw)  # halka bıyık gibi sallanır
    for lw,col in((26,INK),(15,lite(BRASS,.12))): c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(0,60,62,.12,TAU/2-.12); c.stroke()
    for sg in(-1,1): p.ell(sg*62,64,14,14,fill=(*BRASS,1),lw=5)
    p.ell(0,122,20,17,fill=(*lite(BRASS,.2),1),lw=5); c.restore()
KN=430  # tokmak yüksekliği
def door(c,x,y=GY,t=0,mouth=0,emo="neutral",vanish=0,s=1.0):
    c.save(); c.push_group(); c.translate(x,y); c.scale(s,s)
    glow(c,0,-330,560,(.35,.65,1),.42+.08*math.sin(t*3))
    p=Pen(c,7); w,h=165,650
    def arch(g):
        c.new_path(); c.move_to(-w-g,0); c.line_to(-w-g,-h+w); c.arc(0,-h+w,w+g,TAU/2,TAU); c.line_to(w+g,0); c.close_path()
    arch(34); p._done((*CREAM,1),7,True,INK); arch(14); p._done((*BRASS,1),5,True,INK); arch(0); p._done((*BLUE,1),6,True,INK)
    for sx in(-1,1):
        p.rr(sx*78-54,-250,108,205,14,fill=(*dark(BLUE,.22),1),lw=5); p.rr(sx*78-40,-236,80,177,10,fill=(*lite(BLUE,.10),1),lw=3)
    for i in range(7): a=TAU/2+TAU/2*(i+.5)/7; p.poly([(math.cos(a)*92,-h+w+6+math.sin(a)*92),(math.cos(a-.12)*138,-h+w+6+math.sin(a-.12)*138),(math.cos(a+.12)*138,-h+w+6+math.sin(a+.12)*138)],fill=(*BRASS,1),lw=4)
    p.rr(-205,-6,410,22,6,fill=(*dark(CREAM,.2),1),lw=6)
    p.ell(128,-300,13,13,fill=(*BRASS,1),lw=4)
    tokmak(c,0,-KN,.92,t,mouth,emo); c.pop_group_to_source(); c.paint_with_alpha(1-vanish); c.restore()

# ---------- mekânlar (2x önbellek) ----------
def _wood(p,x,y,w,h,col,n=7,r=1):
    rnd=random.Random(r)
    for i in range(n):
        yy=y+h*i/n; k=dark(col,rnd.uniform(0,.12)); p.rr(x,yy,w,h/n,0,fill=(*k,1),lw=2,ink=dark(col,.35))
def _floor(c,p,col,kind="wood",y=880):
    if kind=="wood":
        rnd=random.Random(4); yy=y; h=22
        while yy<1080:
            x=-rnd.random()*300
            while x<1920: w=rnd.uniform(260,460); p.poly([(x,yy),(x+w,yy),(x+w,yy+h),(x,yy+h)],fill=(*dark(col,rnd.uniform(0,.16)),1),lw=2,ink=dark(col,.4)); x+=w
            yy+=h; h*=1.35
    else:
        for r in range(6):
            y0,y1=y+200*(r/6)**1.4,y+200*((r+1)/6)**1.4
            for i in range(-12,12):
                f=lambda i,yy:960+i*(110+(yy-y)*.75)
                p.poly([(f(i,y0),y0),(f(i+1,y0),y0),(f(i+1,y1),y1),(f(i,y1),y1)],fill=(*(col if (i+r)%2 else CREAM),1),lw=2,ink=dark(col,.3))
    grad(c,0,y,1920,70,(*INK,.35),(*INK,0))
def _window(c,p,x,y,w,h,sky=((.55,.82,.95),(.96,.93,.78)),night=False):
    p.rr(x-16,y-16,w+32,h+32,8,fill=(*CREAM,1),shade=True); grad(c,x,y,w,h,*sky); c.save(); c.rectangle(x,y,w,h); c.clip()
    rnd=random.Random(int(x))
    if night: glow(c,x+w*.7,y+h*.28,90,(1,.96,.8),.9); [p.ell(x+rnd.random()*w,y+rnd.random()*h*.6,2.4,2.4,fill=(1,1,.9,1),lw=0) for _ in range(22)]
    else: [p.ell(x+w*.3+i*34,y+h*.28+(i%2)*10,40,24,fill=(1,1,1,.85),lw=0) for i in range(4)]
    xx=x
    while xx<x+w: ww=rnd.uniform(40,80); hh=rnd.uniform(.2,.5)*h; p.poly([(xx,y+h),(xx,y+h-hh),(xx+ww/2,y+h-hh-22),(xx+ww,y+h-hh),(xx+ww,y+h)],fill=(*((.22,.28,.46) if night else mix(CORAL,CREAM,rnd.uniform(.2,.6))),1),lw=3); xx+=ww
    c.restore(); p.rr(x,y,w,h,2,lw=6); p.line([(x+w/2,y),(x+w/2,y+h)],lw=9,col=(*CREAM,1),out=3); p.line([(x,y+h/2),(x+w,y+h/2)],lw=9,col=(*CREAM,1),out=3); p.rr(x-30,y+h+14,w+60,20,4,fill=(*CREAM,1),shade=True)
def _frame(c,p,x,y,w,h,col,k=0):
    p.rr(x,y,w,h,5,fill=(*col,1),shade=True); p.rr(x+12,y+12,w-24,h-24,2,fill=(*CREAM,1),lw=3)
    if k==0: p.ell(x+w*.38,y+h*.5,w*.13,w*.13,fill=(*TEAL,1),lw=3); p.ell(x+w*.63,y+h*.55,w*.10,w*.10,fill=(*CORAL,1),lw=3)
    else: p.poly([(x+20,y+h-20),(x+w*.45,y+h*.35),(x+w-20,y+h-20)],fill=(.45,.65,.5,1),lw=3); p.ell(x+w*.72,y+h*.3,11,11,fill=(*BRASS,1),lw=2)
def _plant(p,x,y,s=1):
    for i,a in enumerate((-1.1,-.65,-.2,.25,.7,1.1)):
        X,Y=x+math.sin(a)*110*s,y-60*s-math.cos(a)*150*s; p.smooth([(x,y-50*s),((x+X)/2-22*s,(y+Y)/2-26*s),(X,Y),((x+X)/2+22*s,(y+Y)/2-12*s)],fill=(*mix((.16,.48,.36),(.40,.68,.38),i/6),1),shade=True,lw=5)
    p.poly([(x-48*s,y-62*s),(x+48*s,y-62*s),(x+34*s,y+10*s),(x-34*s,y+10*s)],fill=(*CORAL,1),shade=True)
def bg_salon(c,p):
    grad(c,0,0,1920,900,(.18,.50,.52),(.32,.63,.60))
    for x in range(0,1920,96):
        c.set_source_rgba(1,1,1,.05); c.rectangle(x,0,48,890); c.fill()
        for y in range(40+(x//96%2)*60,700,120): p.smooth([(x+48,y-15),(x+60,y),(x+48,y+15),(x+36,y)],fill=(*BRASS,.32),lw=0)
    p.rr(-10,720,1940,170,0,fill=(*CREAM,1),shade=True); [p.rr(x+14,740,150,128,6,lw=4,ink=dark(CREAM,.35)) for x in range(-20,1920,178)]
    _window(c,p,1180,150,360,360,((.98,.62,.42),(.99,.86,.60)))
    for sx in(1120,1540): p.smooth([(sx,110),(sx+70,110),(sx+62,400),(sx+90,690),(sx-14,690),(sx+10,400)],fill=(*CORAL,1),shade=True)
    p.line([(1090,112),(1640,112)],lw=13,col=(*BRASS,1),out=4)
    _frame(c,p,210,170,170,200,BRASS); _frame(c,p,420,230,210,150,(.55,.30,.22),1); _frame(c,p,240,410,130,130,CORAL,1)
    # koltuk
    p.rr(420,560,760,250,60,fill=(.93,.66,.28,1),shade=True); [p.rr(470+i*225,610,212,150,34,fill=(.98,.75,.36,1),shade=True,lw=5) for i in range(3)]
    p.rr(440,720,720,120,30,fill=(.90,.60,.24,1),shade=True); p.rr(380,640,100,210,44,fill=(.93,.66,.28,1),shade=True); p.rr(1120,640,100,210,44,fill=(.93,.66,.28,1),shade=True)
    _floor(c,p,(.66,.42,.28)); p.ell(900,1000,640,66,fill=(*CORAL,1)); p.ell(900,1000,560,52,fill=(*CREAM,1),lw=4); p.ell(900,1000,480,42,fill=(*TEAL,1),lw=4)
    p.line([(1700,300),(1700,900)],lw=12,col=(.3,.22,.2,1),out=3); p.poly([(1640,210),(1760,210),(1800,330),(1600,330)],fill=(1,.88,.58,1)); glow(c,1700,330,360,(1,.86,.5),.45); p.ell(1700,902,62,14,fill=(.3,.22,.2,1)); _plant(p,110,900,1.5)
def bg_hall(c,p):
    grad(c,0,0,1920,900,(.12,.13,.30),(.24,.22,.44))
    for x in range(30,1920,120): c.set_source_rgba(.6,.6,1,.05); c.rectangle(x,0,50,890); c.fill()
    p.rr(-10,740,1940,150,0,fill=(.34,.28,.48,1),shade=True); [p.rr(x,760,160,108,6,lw=4,ink=(.20,.16,.32)) for x in range(10,1920,190)]
    _window(c,p,150,190,250,340,((.08,.12,.32),(.24,.28,.55)),True)
    _frame(c,p,600,230,150,190,BRASS); _frame(c,p,800,290,170,130,CORAL,1)
    c.set_source_rgba(.75,.85,1,.13); c.move_to(170,530); c.line_to(400,530); c.line_to(820,1060); c.line_to(420,1060); c.fill()
    _floor(c,p,(.36,.27,.38)); p.poly([(120,960),(1720,960),(1820,1050),(40,1050)],fill=(.55,.20,.30,1)); p.poly([(170,972),(1670,972),(1745,1036),(112,1036)],lw=4,ink=BRASS)
    p.rr(1590,640,250,40,6,fill=(.45,.30,.26,1),shade=True); p.rr(1610,680,24,220,3,fill=(.45,.30,.26,1)); p.rr(1796,680,24,220,3,fill=(.45,.30,.26,1)); _plant(p,1715,630,.8)
def bg_kitchen(c,p):
    grad(c,0,0,1920,900,(.99,.86,.62),(.98,.92,.78))
    for x in range(0,1920,80):
        for y in range(400,680,70): p.rr(x+(y//70%2)*40-40,y,76,66,5,fill=(*mix((.55,.80,.78),(1,1,1),random.Random(x*y+3).random()*.4),1),lw=2,ink=(.45,.62,.62))
    _window(c,p,760,90,420,270)
    for x in(120,420,1290): p.rr(x,70,270,280,10,fill=(.20,.50,.55,1),shade=True); p.rr(x+18,88,112,244,8,lw=4); p.rr(x+140,88,112,244,8,lw=4); p.ell(x+122,220,7,7,fill=(*BRASS,1),lw=3); p.ell(x+150,220,7,7,fill=(*BRASS,1),lw=3)
    p.rr(-10,660,1430,34,4,fill=(*CREAM,1),shade=True); p.rr(-10,694,1430,200,0,fill=(.20,.50,.55,1),shade=True); [p.rr(x,714,190,160,8,fill=(.25,.57,.60,1),lw=4) for x in range(20,1400,215)]
    p.rr(300,560,160,98,16,fill=(*CORAL,1),shade=True); p.line([(455,600),(505,575)],lw=14,col=(*CORAL,1),out=4)
    for i,k in enumerate((CORAL,BRASS,(.45,.66,.36))): p.rr(1010+i*70,590-i*12,56,70+i*12,10,fill=(*k,1),shade=True,lw=5)
    p.rr(1500,190,330,710,34,fill=(.95,.52,.40,1),shade=True); p.line([(1500,440),(1830,440)],lw=6); p.rr(1520,330,18,80,8,fill=(*CREAM,1),lw=4); p.rr(1520,480,18,130,8,fill=(*CREAM,1),lw=4)
    p.rr(1620,500,90,110,2,fill=(*CREAM,1),lw=3); p.ell(1650,545,16,16,fill=(*BRASS,1),lw=2); p.ell(1665,500,8,8,fill=(*TEAL,1),lw=3); p.rr(1730,250,64,64,2,fill=(1,.95,.55,1),lw=3)
    _floor(c,p,(.35,.62,.62),"tile"); c.set_source_rgba(1,.95,.7,.22); c.move_to(780,360); c.line_to(1160,360); c.line_to(1000,1070); c.line_to(420,1070); c.fill()
def bg_office(c,p):
    grad(c,0,0,1920,900,(.52,.57,.66),(.68,.71,.76))
    for x in(120,520,1380): _window(c,p,x,120,310,340,((.62,.68,.76),(.80,.82,.84)))
    for x in(860,): p.rr(x,130,400,250,6,fill=(.98,.98,.98,1),shade=True); [p.line([(x+30,340-i*0),(x+100,300),(x+180,315),(x+270,230),(x+370,170)],lw=9,col=(*CORAL,1)) for i in(0,)]; p.line([(x+30,160),(x+30,345),(x+375,345)],lw=5)
    for i in range(4):
        for j in range(5): p.rr(30+i*0+j*17,820-i*0-j*16,60,18,2,fill=(*CREAM,1),lw=3)
    c.set_source_rgba(1,1,1,.4); [c.rectangle(x,18,300,24) for x in(200,820,1440)]; c.fill()
    _floor(c,p,(.40,.44,.52)); p.rr(200,640,470,36,6,fill=(.60,.42,.32,1),shade=True); p.rr(225,676,420,240,4,fill=(.50,.34,.27,1),shade=True); [p.rr(455,700+i*68,170,56,5,fill=(.60,.42,.32,1),lw=4) for i in range(3)]
    p.rr(300,480,190,130,10,fill=(.2,.24,.32,1)); p.rr(314,494,162,100,4,fill=(.55,.82,.92,1),lw=3); p.line([(395,612),(395,638)],lw=20,col=(.2,.24,.32,1))
    for i in range(9): p.rr(545+(i%2)*5,626-i*13,100,13,2,fill=(*CREAM,1),lw=3)
    _plant(p,1780,900,1.2); p.ell(1240,250,0,0)
def bg_school(c,p):
    grad(c,0,0,1920,900,(.96,.80,.52),(.98,.88,.68)); p.rr(420,120,900,430,10,fill=(.55,.34,.22,1),shade=True); p.rr(446,146,848,378,4,fill=(.13,.38,.34,1),shade=True)
    text(c,690,240,"24 × 3 = ?",74,CREAM); text(c,1090,250,"72 ÷ 8 = 9",58,(.98,.82,.45)); p.line([(520,360),(760,360),(640,470),(520,360)],lw=6,col=(*CREAM,1)); p.ell(980,410,60,60,lw=6,ink=CREAM); p.rr(560,540,120,16,4,fill=(*CREAM,1),lw=3)
    _window(c,p,60,150,270,350); _window(c,p,1420,150,330,350)
    for i,k in enumerate((CORAL,TEAL,BRASS,BLUE,CORAL,TEAL,BRASS,BLUE,CORAL,TEAL,BRASS,BLUE,CORAL)): p.poly([(i*150-10,30),(i*150+130,30),(i*150+60,100)],fill=(*k,1),lw=4)
    p.rr(-10,730,1940,160,0,fill=(.35,.60,.60,1),shade=True); _floor(c,p,(.72,.50,.32))
    for x in(90,1420): p.rr(x,690,370,30,8,fill=(.80,.55,.33,1),shade=True); p.line([(x+40,720),(x+24,920)],lw=14,col=(.35,.38,.45,1),out=3); p.line([(x+330,720),(x+346,920)],lw=14,col=(.35,.38,.45,1),out=3); p.rr(x+70,664,130,26,4,fill=(*BLUE,1),lw=4); p.rr(x+80,642,110,22,4,fill=(*CORAL,1),lw=4)
def _sunset(c,p,hz=700):
    g=cairo.LinearGradient(0,0,0,hz+80)
    for i,k in((0,(.28,.22,.50)),(.4,(.86,.40,.46)),(.75,(.99,.66,.38)),(1,(1,.88,.60))): g.add_color_stop_rgb(i,*k)
    c.set_source(g); c.rectangle(0,0,1920,1080); c.fill()
def _houses(p,y,rnd,cols,hmin,hmax,lit=.4):
    x=-30
    while x<1950:
        w=rnd.uniform(130,230); h=rnd.uniform(hmin,hmax); k=cols[rnd.randrange(len(cols))]; p.rr(x,y-h,w,h+300,0,fill=(*k,1),shade=True,lw=5); p.poly([(x-12,y-h),(x+w/2,y-h-rnd.uniform(40,80)),(x+w+12,y-h)],fill=(*dark(k,.35),1),lw=5)
        for i in range(int(w//62)):
            for j in range(int(h//95)): p.rr(x+18+i*60,y-h+22+j*92,34,50,4,fill=(*((1,.88,.5) if rnd.random()<lit else dark(k,.45)),1),lw=3)
        x+=w-4
def bg_street(c,p):
    _sunset(c,p); glow(c,900,560,560,(1,.92,.6),.8); p.ell(900,560,90,90,fill=(1,.93,.66,1),lw=0); rnd=random.Random(8)
    _houses(p,820,rnd,[(.56,.34,.48),(.66,.38,.46)],200,330,.3); _houses(p,880,random.Random(21),[CORAL,(.92,.66,.36),(.35,.55,.58),(.80,.50,.50)],330,560,.5)
    c.set_source_rgba(1,.75,.4,.10); c.rectangle(0,0,1920,900); c.fill()
    p.rr(-10,872,1940,60,0,fill=(.72,.62,.62,1),shade=True); grad(c,0,932,1920,150,(.42,.36,.46),(.32,.28,.40)); [p.rr(x,1010,150,16,4,fill=(*CREAM,.9),lw=0) for x in range(40,1920,300)]
    for x in(300,1300): p.line([(x,460),(x,900)],lw=13,col=(.16,.18,.28,1),out=3); p.ell(x,440,30,36,fill=(1,.92,.62,1)); glow(c,x,440,170,(1,.88,.5),.5)
def bg_roof(c,p):
    _sunset(c,p,760); glow(c,820,640,680,(1,.9,.55),.9); p.ell(820,650,130,130,fill=(1,.92,.62,1),lw=0)
    for i in range(9): a=i*211%1900; p.ell(a,130+i*37%260,170,16,fill=(1,.75,.62,.42),lw=0)
    c.set_source_rgba(.46,.28,.46,1); c.move_to(0,760); [c.line_to(x,740-40*math.sin(x/210)-22*math.sin(x/70)) for x in range(0,1940,20)]; c.line_to(1920,1080); c.line_to(0,1080); c.fill()
    _houses(p,860,random.Random(5),[(.42,.26,.44),(.50,.30,.46),(.36,.24,.42)],70,210,.45)
    for x in(180,1700): p.rr(x-30,420,60,14,2,fill=(.26,.18,.32,1),lw=3); p.line([(x,300),(x,880)],lw=8,col=(.26,.18,.32,1)); 
    p.line([(180,330),(940,430),(1700,330)],lw=4); [p.ell(180+i*152,330+92*math.sin(math.pi*i/10),13,17,fill=(1,.88,.48,1),lw=3) for i in range(1,10)]; [glow(c,180+i*152,330+92*math.sin(math.pi*i/10),62,(1,.86,.5),.5) for i in range(1,10)]
    p.rr(-10,800,1940,70,0,fill=(.80,.48,.42,1),shade=True); p.rr(-10,786,1940,24,4,fill=(.93,.64,.50,1)); _floor(c,p,(.70,.44,.42),"tile",868); _plant(p,110,900,1.2)
LOCS=dict(salon=bg_salon,hall=bg_hall,kitchen=bg_kitchen,office=bg_office,school=bg_school,street=bg_street,roof=bg_roof)
@lru_cache(None)
def background(loc,blur):
    os.makedirs(f"{H0}/build_bg",exist_ok=True); pth=f"{H0}/build_bg/{loc}_{blur}.png"
    if os.path.exists(pth): return cairo.ImageSurface.create_from_png(pth)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,3840,2160); c=cairo.Context(s); c.scale(2,2); LOCS[loc](c,Pen(c,5))
    g=cairo.RadialGradient(960,500,500,960,540,1200); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,*INK,.42); c.set_source(g); c.paint(); s.flush()
    a=np.ndarray((2160,3840,4),np.uint8,s.get_data())[...,2::-1].astype(np.int16)
    n=np.random.default_rng(1); g=n.normal(0,1,(540,960)); g=np.asarray(Image.fromarray(g.astype(np.float32)).resize((3840,2160),3))*5+n.normal(0,3.0,(2160,3840))
    im=Image.fromarray(np.clip(a+g[...,None],0,255).astype(np.uint8))
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    o=surf(im); tmp=pth+f".{os.getpid()}"; o.write_to_png(tmp); os.replace(tmp,pth); return o
@lru_cache(None)
def vignette(W,H):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); r=math.hypot(W,H)/2; g=cairo.RadialGradient(W/2,H/2,r*.55,W/2,H/2,r); g.add_color_stop_rgba(0,*INK,0); g.add_color_stop_rgba(1,*INK,.45); c.set_source(g); c.paint(); return s
