"""Keşke Kapısı çizim motoru: kâğıt kesme (cut-out) karakterler, mekânlar ve ayrıntı çekimleri. pycairo."""
import cairo, math, os, random
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H0=os.path.dirname(os.path.abspath(__file__)); TAU=math.tau
INK=(.11,.02,.34); CREAM=(.99,.95,.86); BLUE=(.10,.33,.72); BRASS=(.93,.68,.22); CORAL=(.94,.40,.32); TEAL=(.09,.55,.55)
GY=960  # zemin
SOUL=dict(kk=(.50,.88,.52),ay=(.66,.90,1),cm=(.45,.78,1),dd=(.80,.66,.98),dz=(1,.60,.16),bb=(.22,.72,.95),el=(.98,.45,.62),an=(.45,.82,.52),tk=(.98,.80,.30),pt=(.80,.80,.85),og=(.78,.62,.95),cn=(.62,.85,.35),ps=(.78,.74,1),rz=(.96,.72,.46),nr=(1,1,1),hk=(.98,.52,.40),zy=(.45,.85,.78),mt=(.72,.88,.40),df=(1,.86,.40))
NAME=dict(kk='KÜÇÜK KEMAL',ay='AYNA DENİZ',cm='CEMAL',dd='DEDE',df="DEFNE",hk="BABA",zy="ZEYNEP",mt="MERT",rz="RIZA AMCA",nr="",ps="PAŞA",dz="DENİZ",bb="BABA",el="ELİF",an="ANNE",tk="TOKMAK",pt="PATRON",og="ÖĞRETMEN",cn="CAN")
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def dark(c,k=.25): return mix(c,INK,k)
def lite(c,k=.25): return mix(c,(1,1,1),k)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x): x=max(0,min(1,x))-1; return max(1e-3,1+2.4*x**3+1.4*x*x) # hafif taşıp oturan giriş
def boing(dt,a): return a*math.exp(-6.5*dt)*math.sin(dt*20) if dt>0 else 0 # sönümlü yay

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
    def __init__(s,c,lw=6,edge=False,soft=False): s.c,s.lw,s.edge,s.soft=c,lw,edge,soft
    def _done(s,fill,lw,shade,ink):
        c=s.c; c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if s.edge: c.set_source_rgb(*CREAM); c.set_line_width(24); c.stroke_preserve(); c.fill(); return
        if s.soft: # dekor: kontursuz, yumuşak gölgeli, 3B hissi
            pt=c.copy_path(); w=s.lw if lw is None else lw; c.new_path()
            if fill and w:
                c.save(); c.translate(7,12); c.append_path(pt); c.restore()
                for k in(44,30,18,8): c.set_source_rgba(.13,.06,.05,.055); c.set_line_width(k); c.stroke_preserve()
                c.fill()
            c.append_path(pt)
            if fill:
                c.set_source_rgba(*fill); c.fill_preserve(); x0,y0,x1,y1=c.path_extents(); g=cairo.LinearGradient(x0,y0,x0+(x1-x0)*.4,y1); g.add_color_stop_rgba(0,1,.96,.86,.22); g.add_color_stop_rgba(.5,0,0,0,0); g.add_color_stop_rgba(1,.18,.07,.08,.26)
                if w: c.set_source(g); c.fill_preserve()
                if w: c.set_source_rgba(*mix(fill[:3],(.16,.07,.08),.45),.55); c.set_line_width(2); c.stroke()
                else: c.new_path()
            elif w: c.set_source_rgba(*mix(ink[:3],(.3,.16,.14),.5),.45); c.set_line_width(w*.7); c.stroke()
            else: c.new_path()
            return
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
        if s.soft:
            c.save(); c.translate(5,9); pth(); c.restore()
            for k in(24,12): c.set_source_rgba(.13,.06,.05,.07); c.set_line_width(lw+k); c.stroke_preserve()
            c.new_path(); col=(.35,.20,.18,.6) if col==INK else col
        elif out: pth(); c.set_source_rgb(*INK); c.set_line_width(lw+out*2); c.stroke()
        pth(); c.set_source_rgba(*col); c.set_line_width(lw); c.stroke()
def grad(c,x,y,w,h,a,b,horiz=False):
    g=cairo.LinearGradient(x,y,x+w if horiz else x,y if horiz else y+h)
    for i,k in ((0,a),(1,b)): g.add_color_stop_rgba(i,*(k if len(k)==4 else (*k,1)))
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def glow(c,x,y,r,col,a=.6):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()

# ---------- karakterler: yuvarlak beyaz kafa, kalın çivit kontur, iri koyu yarı kapalı gözler ----------
WHITE=(.985,.98,1); LAV=(.74,.72,.90); EYE=(.13,.01,.37)
SK={k:WHITE for k in("kk","ay","cm","dd","df","hk","zy","mt","rz","ps","dz","el","an","bb","pt","og","cn")}
CH=dict( # bacak, gövde yük., gövde gen., kafa yarı gen./yük.
 kk=(80,136,134,126,120),ay=(82,142,132,130,124),cm=(142,214,198,128,122),dd=(156,244,216,132,126),
 dz=(82,142,132,130,124),el=(118,168,136,128,124),an=(165,205,158,122,120),bb=(185,238,192,124,120),pt=(150,255,272,142,130),og=(168,215,160,122,120),cn=(80,138,132,128,120),ps=(188,112,150,116,100),rz=(140,222,212,130,124),hk=(150,236,238,134,126),zy=(112,164,136,126,122),mt=(62,116,120,118,112),df=(88,140,126,122,116)) # ps: 188 = puf yüksekliği
TOP=dict(kk=(.24,.66,.34),ay=(.62,.86,.98),cm=(.12,.50,.74),dd=(.36,.22,.50),df=(1,.80,.26),hk=(.58,.14,.22),zy=(.10,.60,.56),mt=(.60,.82,.36),rz=(.62,.36,.22),dz=(1,.72,.12),el=(.95,.30,.28),an=(.16,.62,.44),bb=(.90,.92,.98),pt=(.36,.36,.52),og=(.52,.32,.74),cn=(.22,.60,.92))
LEG=dict(kk=(.52,.34,.22),ay=(.46,.24,.70),cm=(.44,.34,.26),dd=(.22,.16,.32),df=(1,.80,.26),hk=(.26,.24,.34),zy=(.95,.90,.80),mt=(.60,.82,.36),rz=(.30,.30,.34),dz=(.04,.47,.56),el=(.20,.26,.56),an=(.50,.28,.34),bb=(.20,.22,.38),pt=(.24,.24,.40),og=(.28,.20,.42),cn=(.62,.40,.24))
SHOE=dict(kk=(.96,.94,.90),ay=(.20,.62,.86),cm=(.36,.22,.16),dd=(.16,.10,.20),df=(.80,.22,.30),hk=(.24,.16,.18),zy=(.96,.62,.22),mt=(.98,.98,1),rz=(.42,.26,.18),dz=(.90,.24,.24),cn=(.90,.24,.24),el=(.98,.98,1),an=(.34,.16,.24),bb=(.30,.18,.18),pt=(.16,.14,.22),og=(.34,.16,.24))
HAIR=dict(kk=(.36,.25,.22),ay=(.27,.24,.46),cm=(.70,.69,.78),dd=(.90,.90,.95),df=(.40,.24,.16),hk=(.19,.13,.16),zy=(.15,.11,.20),mt=(.86,.62,.26),rz=(.90,.90,.95),ps=(.45,.46,.60),dz=(.24,.15,.16),el=(.58,.20,.12),an=(.17,.13,.24),bb=(.33,.25,.25),og=(.17,.11,.12),cn=(.86,.46,.14),pt=(.60,.58,.64))
def head_y(w): l,th,tw,hw,hh=CH[w]; return GY-(l+th+hh-14)
# el hedefleri: (arka kol, ön kol) gövde genişliği oranında, omuzdan; el biçimi
POSE=dict(neutral=((-.10,.92,"open"),(.10,.80,"fist")),happy=((-.42,-.40,"open"),(.55,-.46,"open")),angry=((-.12,.72,"fist"),(.62,.10,"point")),worry=((.30,.46,"fist"),(.16,.40,"fist")),shock=((-.52,-.28,"open"),(.58,-.24,"open")),sad=((-.02,1.0,"open"),(.12,.62,"open")),sly=((-.10,.70,"fist"),(.36,-.02,"point")))
def _hand(p,x,y,r,kind,ang):
    c=p.c; c.save(); c.translate(x,y); c.rotate(ang); w=(*WHITE,1)
    if kind=="open":
        for a in(-.62,-.12,.38): p.line([(0,0),(math.cos(a)*r*1.62,math.sin(a)*r*1.62)],lw=r*.58,col=w,out=4)
        p.line([(0,0),(math.cos(-1.55)*r*1.35,math.sin(-1.55)*r*1.35)],lw=r*.56,col=w,out=4)
    elif kind=="point": p.line([(0,-r*.25),(r*2.0,-r*.45)],lw=r*.56,col=w,out=4)
    p.ell(0,0,r,r*.94,fill=w,lw=5,shade=True)
    if kind=="open": p.ell(r*.32,0,r*.72,r*.74,fill=w,lw=0)
    else:
        for i in range(3): p.ell(r*.62,-r*.42+i*r*.46,r*.42,r*.30,fill=w,lw=4)
        p.ell(r*.05,-r*.62,r*.46,r*.32,fill=w,lw=4)
    c.restore()
def _cat(c,x,y,d,t,mouth,emo,talk,look,s,headonly,seed):
    """Paşa: pufunda oturan kedi"""
    l,th,tw,hw,hh=CH["ps"]; q=math.floor(t*12)/12; br=math.sin(q*2.2+seed)*2; G=HAIR["ps"]; p=Pen(c,6); c.save(); c.translate(x,y); c.scale(d*s,s); bob=(math.sin(q*9)*2.5-mouth*5) if talk else 0; R=(.80,.16,.28)
    if not headonly:
        c.save(); c.scale(1,.16); glow(c,10,0,180,(.10,.04,.16),.8); c.restore(); glow(c,-24,-l-150,210,(.16,.08,.10),.40)
        for a in(-86,86): p.line([(a,-34),(a*1.12,-4)],lw=17,col=(.50,.30,.20,1),out=4)
        p.rr(-122,-l+34,244,l-62,34,fill=(*R,1),shade=True); [p.line([(a,-l+62),(a*1.04,-38)],lw=4,col=(*dark(R,.45),1)) for a in(-62,0,62)]; p.rr(-134,-l+4,268,48,24,fill=(*lite(R,.18),1),shade=True); [p.ell(a,-l+30,6,6,fill=(*BRASS,1),lw=3) for a in(-96,-32,32,96)]
        w=math.sin(q*2.6+seed)*26; T=[(-52,-l-14),(-150,-l-6),(-142+w,-l-140)]; p.line(T,lw=34,col=(*G,1),out=5); p.line([(-141+w*.98,-l-128),(-142+w,-l-140)],lw=34,col=(*WHITE,1),out=0)
        p.smooth([(-34,-l-th-22+br),(34,-l-th-22+br),(66,-l-62),(76,-l-6),(40,-l+8),(-46,-l+8),(-80,-l-10),(-66,-l-66)],fill=(*G,1),shade=True)
        p.smooth([(-14,-l-th-4+br),(40,-l-th-4+br),(48,-l-58),(28,-l-20),(-6,-l-24),(-22,-l-60)],fill=(*WHITE,1),lw=0)
        up=emo in("sly","angry","happy","shock"); lift=(math.sin(q*8)*7*(.4+mouth) if talk else 0)
        p.line([(2,-l-52),(4,-l-6)],lw=30,col=(*G,1),out=5); p.ell(10,-l,24,14,fill=(*WHITE,1),lw=5)
        if up: p.line([(50,-l-66),(96,-l-60),(106,-l-104+lift)],lw=28,col=(*G,1),out=5); p.ell(107,-l-112+lift,19,18,fill=(*WHITE,1),lw=5); [p.ell(100+i*8,-l-119+lift+abs(i-1)*2,3,4,fill=(1,.55,.66,1),lw=0) for i in range(3)]
        else: p.line([(44,-l-52),(46,-l-6)],lw=30,col=(*G,1),out=5); p.ell(52,-l,24,14,fill=(*WHITE,1),lw=5)
    c.save(); c.translate(6,(-(l+th)-hh+18+br+bob) if not headonly else 0); c.rotate(dict(sad=.07,worry=-.05,sly=.06,shock=-.04).get(emo,0)+(math.sin(q*6)*.02 if talk else 0))
    tw_=.10 if (q*.9+seed)%2.7<.14 else 0
    for sg in(-1,1):
        c.save(); c.translate(sg*hw*.62,-hh*.66); c.rotate(sg*(.20+tw_)+(.25*sg if emo in("sad","worry") else 0)); p.poly([(-36,24),(0,-74),(36,24)],fill=(*G,1),shade=True,lw=7); p.poly([(-18,14),(0,-42),(18,14)],fill=(1,.62,.72,1),lw=0); c.restore()
    _head(p,"ps",hw,hh,q,mouth,emo,"ps",False,look,seed); c.restore()
    if not headonly: # papyon
        Y=-(l+th)+20+br; [p.poly([(8,Y),(8+sg*38,Y-19),(8+sg*38,Y+19)],fill=(*BRASS,1),lw=5) for sg in(-1,1)]; p.ell(8,Y,11,11,fill=(*lite(BRASS,.3),1),lw=5)
    c.restore()
def character(c,w,x,y=GY,d=1,t=0,mouth=0,emo="neutral",soul=None,talk=False,walk=0,look=0,s=1.0,headonly=False,seed=0):
    if w=="ps": return _cat(c,x,y,d,t,mouth,emo,talk,look,s,headonly,seed)
    soul=soul or w; swapped=soul!=w; l,th,tw,hw,hh=CH[w]; q=math.floor(t*12)/12
    br=math.sin(q*2.4+seed)*2.5; bob=(math.sin(q*9)*3+mouth*-7) if talk else 0; hop=abs(math.sin(q*9))*14 if walk else 0
    c.save(); c.translate(x,y-hop); c.scale(d*s,s); p=Pen(c,6); hyp=-(l+th); top=TOP[w]; kid=w in("kk","ay","dz","cn","el","mt","zy","df"); b=br
    if not headonly: # zemin gölgesi ve arkadaki yumuşak gölge
        c.save(); c.scale(1,.16); glow(c,12,hop*6,tw*1.05,(.10,.04,.16),.75); c.restore(); glow(c,-26,hyp-hh*.55,hw*1.75,(.16,.08,.10),.42); glow(c,-14,hyp*.45,tw*1.05,(.16,.08,.10),.30)
    def arm(front):
        hx,hy,kind=POSE[emo][1 if front else 0]; sx=tw*.33 if front else -tw*.37; sy=hyp+tw*.20+b; R=tw*(.165 if kid else .14); L=th*.86
        wob=(math.sin(q*8+seed)*.10*(.4+mouth) if talk and front else math.sin(q*2+seed)*.015)
        ax=sx+hx*tw*1.05+(tw*.10 if front else -tw*.10); ay=sy+(hy+wob)*L*.80
        dx,dy=ax-sx,ay-sy; D=math.hypot(dx,dy)+1e-6; seg=max(L*.50,D*.53); h=math.sqrt(max(0,seg*seg-D*D/4)); sg=1 if front else -1
        n1,n2=(-dy/D,dx/D),(dy/D,-dx/D); n=n1 if n1[0]*sg>=n2[0]*sg else n2; ex,ey=(sx+ax)/2+n[0]*h,(sy+ay)/2+n[1]*h; an=math.atan2(ay-ey,ax-ex); lw=tw*.205; sl=top if front else dark(top,.16); wr=(ax-math.cos(an)*R*.9,ay-math.sin(an)*R*.9)
        cx_,cy_=ex+(wr[0]-ex)*.62,ey+(wr[1]-ey)*.62
        if not kid or w=="el": # bilek, manşet
            p.line([(ex,ey),wr],lw=lw*.72,col=(*WHITE,1),out=5)
        else: cx_,cy_=wr
        _hand(p,ax,ay,R,kind,an if kind!="fist" else an*.6)
        p.line([(ex,ey),(cx_,cy_)],lw=lw*.94,col=(*sl,1),out=5); u=(math.cos(an+TAU/4)*lw*.50,math.sin(an+TAU/4)*lw*.50)
        p.line([(cx_-u[0],cy_-u[1]),(cx_+u[0],cy_+u[1])],lw=tw*.07,col=(*dark(top,.14),1),out=4)
        p.line([(sx,sy),(ex,ey)],lw=lw,col=(*sl,1),out=5); p.line([(sx-lw*.12,sy),(ex-lw*.16,ey)],lw=lw*.16,col=(*lite(top,.35),.7))
    if not headonly:
        arm(False)
        for sg in(-1,1):
            st=math.sin(q*14)*32*sg if walk else 0; X=sg*tw*.21
            p.line([(X,-l-12),(X+st,-24)],lw=tw*.27,col=(*(LEG[w] if sg>0 else dark(LEG[w],.18)),1),out=5)
            f=X+st; p.smooth([(f-tw*.15,-34),(f+tw*.13,-34),(f+tw*.30,-14),(f+tw*.30,0),(f-tw*.17,0)],fill=(*SHOE[w],1),lw=5,shade=True,k=.13); p.line([(f-tw*.15,-4),(f+tw*.29,-4)],lw=5,col=(*dark(SHOE[w],.45),1))
        if w in("an","og","zy","df"): p.smooth([(-tw*.38,-l-66),(tw*.38,-l-66),(tw*.54,-l+70),(-tw*.54,-l+70)],fill=(*LEG[w],1),shade=True,k=.06); [p.line([(a*tw*.7,-l-20),(a*tw,-l+62)],lw=3,col=(*dark(LEG[w],.5),1)) for a in(-.3,0,.3)]
        wd=.62 if w=="pt" else .48; p.smooth([(-tw*.30,hyp+b),(tw*.30,hyp+b),(tw*.46,hyp+tw*.20+b),(tw*wd,-l-26),(tw*.40,-l+12),(-tw*.40,-l+12),(-tw*wd,-l-26),(-tw*.46,hyp+tw*.20+b)],fill=(*top,1),shade=True,k=.14)
        if w=="kk": # annenin ördüğü yeşil kazak
            for i in range(2): Y=hyp+58+i*34+b; p.line([(-tw*.40+j*tw*.103,Y+(9 if j%2 else -9)) for j in range(9)],lw=8,col=(1,.93,.72,1))
            p.rr(-tw*.17,hyp-8+b,tw*.40,26,12,fill=(*dark(top,.18),1),lw=5); p.rr(-tw*.43,-l-16,tw*.86,22,8,fill=(*dark(top,.22),1),lw=5)
        if w in("dz","ay"):
            for i in range(2): p.line([(-tw*.40,hyp+36+i*28+b),(tw*.42,hyp+36+i*28+b)],lw=9,col=(.98,.48,.12,1))
            for a in(-.27,.29): p.line([(tw*a,hyp+76+b),(tw*a*1.05,hyp+8+b)],lw=13,col=(*LEG[w],1),out=4)
            p.rr(-tw*.34,hyp+66+b,tw*.70,th-56,18,fill=(*LEG[w],1),lw=5,shade=True); p.rr(-tw*.13,hyp+84+b,tw*.30,28,7,fill=(*dark(LEG[w],.22),1),lw=4); [p.ell(tw*a,hyp+76+b,6,6,fill=(*BRASS,1),lw=3) for a in(-.26,.28)]
        elif w=="el":
            p.poly([(-tw*.12,hyp+b),(tw*.17,hyp+b),(tw*.13,-l+6),(-tw*.08,-l+6)],fill=(1,.95,.86,1),lw=4); p.ell(tw*.03,hyp+78+b,11,11,fill=(*TEAL,1),lw=4); [p.line([(tw*a,hyp+6+b),(tw*a,hyp+60+b)],lw=5,col=(1,.86,.40,1),out=2) for a in(-.17,.23)]
        elif w=="an":
            p.poly([(-tw*.15,hyp+b),(tw*.21,hyp+b),(tw*.03,hyp+76+b)],fill=(1,.95,.86,1),lw=4); p.line([(tw*.03,hyp+76+b),(tw*.03,-l+8)],lw=4); [p.ell(tw*.10,hyp+100+i*34+b,6,6,fill=(*BRASS,1),lw=3) for i in range(3)]
        elif w in("bb","dd"):
            p.poly([(-6,hyp+20+b),(24,hyp+20+b),(32,hyp+140+b),(10,hyp+172+b),(-14,hyp+140+b)],fill=(.74,.14,.26,1),lw=5); p.poly([(-tw*.22,hyp-4+b),(6,hyp+34+b),(-tw*.10,hyp+50+b)],fill=(*WHITE,1),lw=4); p.poly([(tw*.27,hyp-4+b),(12,hyp+34+b),(tw*.18,hyp+50+b)],fill=(*WHITE,1),lw=4)
            p.line([(-tw*.43,-l-4),(tw*.43,-l-4)],lw=18,col=(.40,.22,.16,1),out=4); p.rr(-6,-l-16,32,24,4,fill=(*BRASS,1),lw=4)
        elif w=="hk": # örgü kazak, yaka
            for i in range(4): p.line([(-tw*.40,hyp+92+i*36+b),(tw*.42,hyp+92+i*36+b)],lw=5,col=(*dark(top,.32),.55))
            p.poly([(-tw*.17,hyp-2+b),(tw*.05,hyp+44+b),(-tw*.09,hyp+58+b)],fill=(.80,.84,.92,1),lw=5); p.poly([(tw*.25,hyp-2+b),(tw*.05,hyp+44+b),(tw*.17,hyp+58+b)],fill=(.80,.84,.92,1),lw=5); p.rr(-tw*.43,-l-22,tw*.86,26,8,fill=(*dark(top,.25),1),lw=5)
        elif w=="df": # eski usul çiçekli elbise
            [(p.ell(tw*x_,hyp+y_+b,9,9,fill=(1,1,1,1),lw=0),p.ell(tw*x_,hyp+y_+b,4,4,fill=(*CORAL,1),lw=0)) for x_,y_ in((-.24,46),(.02,58),(.27,44),(-.13,86),(.17,90),(-.30,116),(.04,122),(.32,120))]; p.smooth([(-tw*.26,hyp+2+b),(tw*.02,hyp+12+b),(tw*.30,hyp+2+b),(tw*.18,hyp+36+b),(tw*.02,hyp+24+b),(-tw*.14,hyp+36+b)],fill=(1,1,1,1),lw=5)
        elif w=="zy": # yakalı elbise
            p.smooth([(-tw*.27,hyp+2+b),(tw*.02,hyp+14+b),(tw*.31,hyp+2+b),(tw*.24,hyp+40+b),(tw*.03,hyp+24+b),(-tw*.20,hyp+40+b)],fill=(1,.95,.86,1),lw=5); [p.ell(tw*.03,hyp+62+i*30+b,7,7,fill=(*BRASS,1),lw=3) for i in range(3)]
        elif w=="mt": # puantiyeli pijama
            [p.ell(tw*x_,hyp+y_+b,8,8,fill=(1,1,1,.95),lw=0) for x_,y_ in((-.24,40),(.02,34),(.28,44),(-.12,72),(.16,74),(-.30,100),(.02,104),(.32,98))]
        elif w in("rz","cm"): # hırka, kareli gömlek
            p.poly([(-tw*.20,hyp+b),(tw*.25,hyp+b),(tw*.05,hyp+128+b)],fill=(.86,.90,.80,1),lw=5); [p.line([(tw*.03+a-26,hyp+8+b),(tw*.03+a*.4,hyp+100+b)],lw=4,col=(.35,.55,.48,.8)) for a in(0,26,52)]; p.line([(tw*.05,hyp+128+b),(tw*.05,-l+8)],lw=5); [p.ell(tw*.11,hyp+146+i*34+b,7,7,fill=(*BRASS,1),lw=3) for i in range(3)]
            p.rr(-tw*.38,-l-74,tw*.27,44,8,fill=(*dark(top,.15),1),lw=5); p.rr(tw*.18,-l-74,tw*.25,44,8,fill=(*dark(top,.15),1),lw=5)
        elif w=="pt": p.poly([(-tw*.16,hyp+b),(tw*.2,hyp+b),(tw*.03,hyp+130+b)],fill=(*WHITE,1),lw=5); p.poly([(-4,hyp+18+b),(22,hyp+18+b),(26,hyp+100+b),(9,hyp+120+b),(-8,hyp+100+b)],fill=(.10,.50,.38,1),lw=4)
        elif w=="og": p.smooth([(-tw*.3,hyp+2+b),(tw*.3,hyp+2+b),(tw*.2,hyp+44+b),(-tw*.2,hyp+44+b)],fill=(*BRASS,1),lw=5)
        elif w=="cn": p.poly([(0,hyp+34+b),(11,hyp+60+b),(40,hyp+62+b),(17,hyp+80+b),(26,hyp+110+b),(0,hyp+92+b),(-26,hyp+110+b),(-17,hyp+80+b),(-40,hyp+62+b),(-11,hyp+60+b)],fill=(*BRASS,1),lw=4)
        p.line([(0,hyp+6+b),(0,hyp-14+b)],lw=30,col=(*LAV,1),out=4)
        if emo in("angry","neutral"): arm(True)
    c.save(); c.translate(4,(hyp-hh+14+br+bob) if not headonly else 0)
    c.rotate(dict(sad=.07,worry=-.05,sly=.06,shock=-.04).get(emo,0)+(math.sin(q*6+seed)*.022 if talk else 0)); _head(p,w,hw,hh,q,mouth,emo,soul,swapped,look,seed); c.restore()
    if not headonly and emo not in("angry","neutral"): arm(True)
    c.restore()
def _hairp(p,pts,col,k=.16,root=(0,-1),n=11,seed=1):
    """saç kütlesi + tel dokusu + parlama"""
    c=p.c; p.smooth(pts,fill=(*col,1),shade=True,k=k); m=len(pts); c.save(); c.new_path(); c.move_to(*pts[0])
    for i in range(m):
        a,b,d,e=pts[i-1],pts[i],pts[(i+1)%m],pts[(i+2)%m]; c.curve_to(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,*d)
    c.close_path(); c.clip(); rnd=random.Random(seed); x0=min(q[0] for q in pts); x1=max(q[0] for q in pts); y1=max(q[1] for q in pts)
    for i in range(n):
        u=(i+.5)/n; X=x0+(x1-x0)*u+rnd.uniform(-6,6); lt=rnd.random()<.28; p.line([root,(X+(X-root[0])*.22,root[1]+(y1-root[1])*.30),(X,y1+10)],lw=3 if not lt else 6,col=(*(lite(col,.38) if lt else dark(col,.55)),.55 if not lt else .45))
    c.restore(); p.smooth(pts,k=k)
def _arc(hw,hh,a0,a1,n,r=1.05,spike=None): 
    o=[]
    for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); q=r+(spike if spike and i%2 else 0); o.append((math.cos(a)*hw*q,math.sin(a)*hh*q))
    return o
HAT=[False]; KASKET=[0]
def kasket(p,hw,hh):
    u=KASKET[0]; c=p.c; H_=lambda *q:[(hw*x,hh*y) for x,y in q]
    if u>=1: return
    c.save(); c.translate(hw*6.2*u**1.5,-hh*(.62*math.sin(u*2.9)+.10*math.sin(u*13)*u)); c.translate(0,-hh*.7); c.rotate(-.35*math.sin(u*3)+u*u*5); c.translate(0,hh*.7)
    C_=(.46,.40,.36); p.smooth(_arc(hw,hh,192,346,8,1.10)+H_((.70,-.50),(-.2,-.62),(-.9,-.34)),fill=(*C_,1),shade=True); [p.line([(hw*a,-hh*1.0*math.sqrt(1-a*a)),(hw*(a+.08),-hh*.64)],lw=4,col=(*dark(C_,.4),.8)) for a in(-.5,-.2,.1,.4)]; p.smooth(H_((-.10,-.64),(.70,-.66),(1.30,-.44),(1.22,-.30),(.60,-.46),(0,-.50)),fill=(*dark(C_,.25),1),lw=6); p.ell(hw*.02,-hh*1.10,11,8,fill=(*dark(C_,.2),1),lw=5)
    c.restore()
HATC=dict(dz=((.10,.55,.95),(1,.85,.25)),el=((.62,.35,.95),(1,1,1)),an=((1,.45,.60),(1,.92,.45)),bb=((1,.62,.15),(1,1,1)),cn=((.95,.30,.35),(1,.88,.35)))
def partyhat(p,w,hw,hh):
    a,b=HATC[w]; c=p.c; c.save(); c.translate(-hw*.02,-hh*.98); c.rotate(-.10); T=[(-52,0),(0,-138),(52,0)]; c.new_path(); [c.line_to(*q) for q in T]; c.close_path(); c.set_source_rgb(*a); c.fill_preserve(); c.save(); c.clip(); [p.line([(-70,-8-i*44),(70,-40-i*44)],lw=16,col=(*b,1)) for i in range(4)]; c.restore(); p.poly(T,lw=7); p.ell(0,-142,19,19,fill=(*b,1),lw=6); p.line([(-54,2),(0,12),(54,2)],lw=7); c.restore()
def leaf(p,x,y,s=1,r=0):
    c=p.c; c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); p.smooth([(-120,0),(-40,-46),(50,-40),(128,0),(50,40),(-40,46)],fill=(.30,.62,.30,1),shade=True,lw=9); p.line([(-160,4),(112,0)],lw=8,col=(.12,.34,.18,1)); [p.line([(-60+i*42,0),(-34+i*42,sg*26)],lw=5,col=(.12,.34,.18,1)) for i in range(4) for sg in(-1,1)]; c.restore()
def _head(p,w,hw,hh,q,mouth,emo,soul,swapped,look,seed):
    c=p.c; H=HAIR[w]; fx=hw*.20+look*7; P=lambda *a:[(x*hw,y*hh) for x,y in a]; root=(-hw*.1,-hh*1.12)
    if w=="el": _hairp(p,P((-.7,-.8),(.4,-1.0),(1.0,-.2),(.92,.7),(.60,1.12),(-.2,1.5),(-.72,1.72),(-1.22,1.45),(-1.24,.5),(-1.12,-.3)),H,root=root,seed=3,n=15)
    if w=="zy": # sol omuza inen örgü
        for i in range(5): p.ell(-hw*(1.02+.05*math.sin(i)),hh*(.30+i*.30),hw*(.23-.018*i),hh*.21,fill=(*H,1),shade=True); p.line([(-hw*1.10,hh*(.24+i*.30)),(-hw*.95,hh*(.38+i*.30))],lw=4,col=(*lite(H,.4),.7))
        p.rr(-hw*1.14,hh*1.60,hw*.26,hh*.12,6,fill=(*CORAL,1),lw=5); p.smooth([(-hw*1.10,hh*1.72),(-hw*.92,hh*1.72),(-hw*.86,hh*2.0),(-hw*1.18,hh*2.0)],fill=(*H,1))
    if w=="an": _hairp(p,P((-.9,-.7),(0,-1.1),(.95,-.6),(1.10,.4),(.92,.92),(.3,.98),(-.9,1.02),(-1.26,.86),(-1.20,0)),H,root=root,seed=4,n=13)
    if w=="og": _hairp(p,[(x-hw*.62,y-hh*1.05) for x,y in _arc(hw*.42,hh*.42,0,330,9)],H,root=(-hw*.6,-hh*1.5),n=6)
    c.new_path(); c.save(); c.scale(hw,hh); c.arc(0,0,1,0,TAU); c.restore() # kafa
    g=cairo.RadialGradient(hw*.20,-hh*.25,hw*.35,hw*.05,-hh*.08,hw*1.18); g.add_color_stop_rgb(0,1,1,1); g.add_color_stop_rgb(.62,*WHITE); g.add_color_stop_rgb(1,*LAV); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    if w not in("el","an","ps"): p.ell(-hw*.99,hh*.14,hw*.13,hh*.16,fill=(*WHITE,1),lw=5,shade=True); 
    # ön saç
    if w in("dz","ay"): _hairp(p,P((-1.03,.10),(-1.12,-.22),(-1.06,-.44))+_arc(hw,hh,212,338,8,1.06,.20)+P((.74,-.50),(.52,-.74),(.34,-.44),(.10,-.72),(-.14,-.40),(-.40,-.66),(-.62,-.22),(-.80,-.12)),H,k=.07,root=root,seed=5)
    if w=="el":
        _hairp(p,_arc(hw,hh,158,352,9,1.06)+P((.86,-.36),(.52,-.66),(.18,-.80),(-.24,-.50),(-.62,-.10),(-.82,.26)),H,root=(hw*.18,-hh*1.1),seed=6)
        p.line([(-hw*.98,-hh*.56),(-hw*.25,-hh*1.19),(hw*.70,-hh*.84)],lw=19,col=(*BRASS,1),out=5); p.line([(-hw*.72,-hh*.84),(-hw*.4,-hh*1.06)],lw=5,col=(1,.95,.7,1))
    if w=="an": _hairp(p,_arc(hw,hh,150,378,10,1.06)+P((.82,-.02),(.70,-.42),(.30,-.56),(-.20,-.50),(-.62,-.40),(-.80,.16)),H,root=root,seed=7); p.ell(-hw*.93,hh*.52,9,13,fill=(*BRASS,1),lw=4)
    if w in("bb","kk"): _hairp(p,_arc(hw,hh,176,322,8,1.05,.05)+P((.50,-.68),(.10,-.60),(-.36,-.62),(-.70,-.30),(-.78,.02)),H,k=.12,root=root,seed=8); 0 if w=='kk' else p.smooth(P((-1.05,.04),(-1.04,-.26),(-.80,-.28),(-.78,.06)),fill=(.66,.64,.72,1),lw=4)
    if w=="og": _hairp(p,_arc(hw,hh,165,345,9,1.05)+P((.60,-.60),(-.10,-.70),(-.66,-.34),(-.82,.06)),H,root=(-hw*.6,-hh*.9),seed=9)
    if w=="pt": _hairp(p,P((-1.08,.24),(-1.10,-.20),(-.90,-.52),(-.72,-.40),(-.80,.16)),H,root=root,n=5); p.ell(hw*.12,-hh*.72,hw*.24,hh*.08,fill=(1,1,1,1),lw=0)
    if w=="cn":
        _hairp(p,P((-1.05,.24),(-1.04,-.30),(-.60,-.42),(-.2,-.30),(-.62,-.12),(-.78,.20)),H,root=root,n=6)
        p.smooth(_arc(hw,hh,198,342,7,1.08)+P((.4,-.46),(-.4,-.46)),fill=(.20,.66,.36,1),shade=True); p.smooth(P((.0,-.50),(.95,-.48),(1.58,-.28),(1.46,-.14),(.7,-.30)),fill=(.14,.52,.28,1),lw=6)
    if w=="hk": _hairp(p,_arc(hw,hh,178,350,10,1.05,.06)+P((.92,-.30),(.66,-.60),(.26,-.50),(-.10,-.66),(-.52,-.50),(-.74,-.20),(-.80,.12)),H,k=.10,root=root,seed=12)
    if w=="zy":
        _hairp(p,_arc(hw,hh,160,358,9,1.06)+P((.90,-.14),(.66,-.52),(.20,-.74),(-.30,-.56),(-.66,-.14),(-.84,.24)),H,root=(hw*.1,-hh*1.1),seed=13)
        X,Y=hw*.52,-hh*1.0; [p.smooth([(X,Y),(X+sg*hw*.34,Y-hh*.22),(X+sg*hw*.40,Y+hh*.16)],fill=(*CORAL,1),shade=True,lw=6,k=.1) for sg in(-1,1)]; p.ell(X,Y,13,14,fill=(*dark(CORAL,.15),1),lw=5)
    if w=="df": # kısa küt saç, yaprak toka
        _hairp(p,_arc(hw,hh,140,400,11,1.07)+P((.84,.36),(.86,-.12),(.60,-.36),(.10,-.40),(-.40,-.36),(-.74,-.20),(-.80,.50)),H,k=.1,root=root,seed=21)
        X,Y=hw*.60,-hh*.72; c.save(); c.translate(X,Y); c.rotate(-.5); leaf(p,0,0,.42); c.restore()
    if w=="mt": # kıvırcık
        for a in range(196,352,17): r=hw*(.27+.03*(a%2)); p.ell(math.cos(math.radians(a))*hw*.98,math.sin(math.radians(a))*hh*.94,r,r,fill=(*H,1),lw=6,shade=True)
        for a in range(206,345,20): r=hw*.25; p.ell(math.cos(math.radians(a))*hw*.74,math.sin(math.radians(a))*hh*.72,r,r,fill=(*H,1),lw=0); p.ell(math.cos(math.radians(a))*hw*.80,math.sin(math.radians(a))*hh*.78,r*.5,r*.5,lw=4,ink=dark(H,.35),a0=.4,a1=4.2)
    if w in("rz","cm","dd"): # kır saç, kasket
        _hairp(p,P((-1.06,.30),(-1.10,-.22),(-.92,-.44),(-.70,-.36),(-.78,.20)),H,root=root,n=6)
        if w=="rz": kasket(p,hw,hh)
        if w=="cm": _hairp(p,P((-1.04,-.20),(-.96,-.62),(-.56,-1.02),(.02,-1.16),(.60,-1.0),(.94,-.56),(.70,-.62),(.36,-.80),(-.10,-.74),(-.56,-.62),(-.84,-.30)),H,root=root,seed=17,n=9)
        if w=="dd": # fötr şapka
            F=(.26,.15,.38); p.smooth(P((-.80,-.60),(-.76,-1.26),(-.34,-1.50),(.04,-1.34),(.42,-1.50),(.80,-1.22),(.84,-.60)),fill=(*F,1),shade=True,k=.12); p.poly(P((-.80,-.84),(.83,-.84),(.84,-.62),(-.80,-.62)),fill=(.86,.20,.30,1),lw=5); p.smooth(P((-1.36,-.62),(-.70,-.74),(.02,-.70),(.76,-.74),(1.42,-.60),(.80,-.46),(.02,-.42),(-.76,-.46)),fill=(*dark(F,.12),1),shade=True,k=.14)
    if HAT[0] and w in HATC: partyhat(p,w,hw,hh)
    if w=="ps": # tüy maskesi, bıyık, burun
        _hairp(p,_arc(hw,hh,172,368,12,1.0)+P((.80,-.06),(.62,-.44),(.34,-.60),(.20,-.20),(.04,-.60),(-.34,-.52),(-.68,-.24),(-.84,.10)),H,root=(hw*.18,-hh*1.2),seed=11,n=9); [p.line([(hw*(.18+a),-hh*.92),(hw*(.18+a*.8),-hh*.66)],lw=8,col=(*dark(H,.5),1)) for a in(-.20,0,.20)]
        for sg in(-1,1): [p.line([(fx+sg*hw*.52,hh*(.50+k*.09)),(fx+sg*hw*(1.12 if sg>0 else 1.36),hh*(.42+k*.17))],lw=4) for k in(0,1,2)]
        p.poly([(fx-hw*.02,hh*.34),(fx+hw*.16,hh*.34),(fx+hw*.07,hh*.44)],fill=(1,.52,.64,1),lw=5)
    # yüz
    ey=hh*.06; dx=hw*.39; er=hw*.205; eh=hh*.275
    bl=((q*1.0+seed*1.7)%3.1)<.13; op=dict(shock=1.0,sly=.52,sad=.62,angry=.60,worry=.78,happy=.84).get(emo,.66); 
    if emo=="shock": eh*=1.12
    tilt=dict(angry=.24,sad=-.24,worry=-.18,sly=.05).get(emo,.02)
    for sg in(-1,1):
        X=fx+sg*dx*(1 if sg<0 else .92)+look*er*.35; Y=ey
        glow(c,X+sg*er*.9,ey+eh*1.10,hw*.24,(1,.45,.62),.34)
        for i in range(3): x_=X+sg*er*.75+(i-1)*hw*.055; p.line([(x_-4,ey+eh*1.16),(x_+4,ey+eh*.98)],lw=3,col=(1,.42,.58,.75))
        lashed=w in("el","an","og","zy","df")
        if bl or(emo=="happy" and mouth<=.1 and (q+seed)%4<1.2):
            up=-1 if not bl else 1; p.line([(X-er*1.05,Y+er*.25),(X,Y+up*er*.45+er*.25),(X+er*1.05,Y+er*.25)],lw=8,col=(*EYE,1))
            if lashed: p.line([(X+sg*er*1.0,Y+er*.2),(X+sg*er*1.4,Y)],lw=6,col=(*EYE,1))
        else:
            cut=Y+eh-2*eh*op; sl=tilt*er*sg*-1
            c.save(); c.new_path(); c.move_to(X-er*2,cut-sl*2); c.line_to(X+er*2,cut+sl*2); c.line_to(X+er*2,Y+eh*2); c.line_to(X-er*2,Y+eh*2); c.close_path(); c.clip()
            p.ell(X,Y,er,eh,fill=(*EYE,1),lw=0); c.new_path(); c.save(); c.translate(X,Y); c.scale(er,eh); c.arc(0,0,1,0,TAU); c.restore(); c.clip()
            if swapped: glow(c,X,Y+eh*.55,er*1.35,SOUL[soul],1); glow(c,X,Y+eh*.75,er*.9,lite(SOUL[soul],.4),.9); p.ell(X,Y-eh*.02,er*.44,eh*.40,fill=(*EYE,1),lw=0)
            else: glow(c,X-er*.1,Y+eh*.80,er*1.1,(.62,.36,.92),.75)
            if emo in("shock","happy","sad","worry") or swapped: p.ell(X+er*.34,cut+eh*.42,er*.20,eh*.17,fill=(1,1,1,.95),lw=0)
            c.restore()
            if emo!="shock":
                e_=1.18; p.line([(X-er*e_,cut-sl*e_),(X,cut-2),(X+er*e_,cut+sl*e_)],lw=9,col=(*EYE,1))
                if lashed: p.line([(X+sg*er*1.12,cut+sl*sg*1.1),(X+sg*er*1.55,cut+sl*sg-er*.42)],lw=7,col=(*EYE,1))
            elif lashed: p.line([(X+sg*er*.8,Y-eh*.72),(X+sg*er*1.4,Y-eh*1.05)],lw=7,col=(*EYE,1))
        top_=Y+eh-2*eh*op; by=min(top_,Y-eh*.30)-hh*(.17 if w!='bb' else .30); tl,li=dict(angry=(13,10),sad=(-13,-2),worry=(-14,-5),shock=(-4,-14),happy=(-3,-8),sly=(9 if sg>0 else -7,4 if sg>0 else -10)).get(emo,(1,0))
        p.line([(X-sg*er*1.0,by+li+tl),(X,by+li-5),(X+sg*er*1.0,by+li-tl)],lw=dict(pt=17,bb=14,dz=13,cn=12,rz=21,hk=19,cm=17,dd=22).get(w,10),col=(*(EYE if w not in('rz','cm','dd') else (.88,.88,.94)),1),out=0 if w not in('rz','cm','dd') else 5)
        if w=="bb": p.rr(X-er*1.42,Y-eh*1.05,er*2.84,eh*2.2,18,lw=8,ink=(.08,.44,.60)); 
    if w=="bb": p.line([(fx-dx+er*1.42,ey-4),(fx+dx*.92-er*1.42,ey-4)],lw=8,col=(.08,.44,.60,1)); p.line([(fx-dx-er*1.42,ey-6),(-hw*.92,ey-2)],lw=8,col=(.08,.44,.60,1))
    if w=="pt": p.ell(fx+hw*.10,hh*.38,20,15,fill=(1,.72,.76,1),lw=5)
    if w=="cn": [p.ell(fx+a*hw,hh*.50+b_,3.6,3.6,fill=(.86,.50,.30,1),lw=0) for a,b_ in((-.62,0),(-.50,9),(-.54,-9),(.50,0),(.62,8),(.58,-9))]
    if w=="kk": # yanakta yara bandı
        c.save(); c.translate(fx+hw*.60,hh*.52); c.rotate(-.35); p.rr(-24,-9,48,18,8,fill=(.98,.78,.56,1),lw=4); p.rr(-8,-9,16,18,2,fill=(1,.90,.74,1),lw=0); c.restore()
    if w=="ay": p.smooth([(fx+hw*.80,hh*.50),(fx+hw*.62,hh*.44),(fx+hw*.52,hh*.55),(fx+hw*.68,hh*.63)],fill=(.10,.44,.95,1),lw=4)
    if w=="dz": p.smooth([(fx-hw*.80,hh*.50),(fx-hw*.62,hh*.44),(fx-hw*.52,hh*.55),(fx-hw*.68,hh*.63)],fill=(.10,.44,.95,1),lw=4)
    mx=fx+hw*.06; my=hh*.60; m=mouth
    if w in("hk","dd"): # sakal
        o=m*9; B=P((-.99,.02),(-.95,.46),(-.66,.86))+[(0,hh*1.10+o)]+P((.68,.84),(.95,.44),(.99,.0),(.86,.24),(.70,.44),(.46,.42),(.26,.36),(.02,.42),(-.30,.46),(-.62,.44),(-.82,.26)); _hairp(p,B,HAIR[w],k=.12,root=(mx,hh*.2),seed=14,n=15); p.ell(mx,my+o*.3,hw*(.25+.06*m),hh*(.125+.12*m),fill=(*WHITE,1),lw=5)
    if m>.10:
        rw=hw*(.13+.11*m)*(1.25 if emo in("happy","angry") else 1); rh=hh*(.05+.17*m); up=emo=="happy"
        pts=[(mx-rw,my-rh*.45),(mx,my-rh*(.30 if up else .70)),(mx+rw,my-rh*.45),(mx+rw*.74,my+rh*.70),(mx,my+rh),(mx-rw*.74,my+rh*.70)]
        p.smooth(pts,fill=(*EYE,1),lw=6,ink=EYE); c.save(); c.rectangle(mx-rw,my-rh*.5,rw*2,rh*1.45); c.clip()
        if m>.3: p.ell(mx,my+rh*.95,rw*.60,rh*.55,fill=(.93,.36,.52,1),lw=0)
        p.rr(mx-rw*.58,my-rh*.40,rw*1.16,max(3,rh*.30),4,fill=(1,1,1,1),lw=0); c.restore()
    else:
        k=dict(happy=13,sad=-10,angry=-8,worry=-6,sly=6).get(emo,2); r=hw*.15
        if emo=="shock": p.ell(mx,my,hw*.07,hh*.075,fill=(*EYE,1),lw=0)
        elif emo=="sly": p.line([(mx-r,my+2),(mx+r*.4,my+6),(mx+r*1.5,my-10)],lw=8,col=(*EYE,1))
        else: p.line([(mx-r,my-k*.4),(mx,my+k),(mx+r,my-k*.4)],lw=8,col=(*EYE,1))
    if w in("rz","cm"): # pala bıyık, kırışıklık
        lift=-6 if emo=="happy" else 0; mu=my-hh*.17-mouth*5; p.smooth([(mx,mu-11),(mx+hw*.20,mu-15),(mx+hw*.40,mu+2+lift),(mx+hw*.52,mu-10+lift*2),(mx+hw*.42,mu+22+lift),(mx+hw*.16,mu+20),(mx,mu+11),(mx-hw*.16,mu+20),(mx-hw*.42,mu+22+lift),(mx-hw*.52,mu-10+lift*2),(mx-hw*.40,mu+2+lift),(mx-hw*.20,mu-15)],fill=(.93,.93,.97,1),shade=True,lw=6); p.ell(mx+2,mu-17,15,11,fill=(1,.80,.80,1),lw=5)
        [p.line([(fx+sg*hw*.70,hh*(.20+k*.09)),(fx+sg*hw*.80,hh*(.17+k*.13))],lw=4,col=(*EYE,.55)) for sg in(-1,1) for k in(0,1)]
    if emo=="sad": p.ell(fx-dx-er*.5,ey+eh+10+((q*30+seed*9)%30),6,10,fill=(.55,.85,1,.95),lw=3)
    if emo=="worry": p.smooth(P((-.60,-.44),(-.50,-.22),(-.58,-.10),(-.70,-.22)),fill=(.6,.88,1,1),lw=4)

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
    grad(c,0,0,1920,900,(.84,.66,.50),(.70,.50,.38))
    for x in range(0,1920,96):
        c.set_source_rgba(1,1,1,.05); c.rectangle(x,0,48,890); c.fill()
        for y in range(40+(x//96%2)*60,700,120): p.smooth([(x+48,y-15),(x+60,y),(x+48,y+15),(x+36,y)],fill=(.95,.80,.62,.30),lw=0)
    p.rr(-10,720,1940,170,0,fill=(.88,.80,.68,1),shade=True); [p.rr(x+14,740,150,128,6,lw=4,ink=dark(CREAM,.35)) for x in range(-20,1920,178)]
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
    grad(c,0,0,1920,900,(.15,.16,.46),(.38,.27,.64)); glow(c,1250,560,760,(1,.72,.40),.42)
    for x in range(30,1920,120): c.set_source_rgba(.6,.6,1,.05); c.rectangle(x,0,50,890); c.fill()
    p.rr(-10,740,1940,150,0,fill=(.34,.28,.48,1),shade=True); [p.rr(x,760,160,108,6,lw=4,ink=(.20,.16,.32)) for x in range(10,1920,190)]
    _window(c,p,150,190,250,340,((.08,.12,.32),(.24,.28,.55)),True)
    _frame(c,p,600,230,150,190,BRASS); _frame(c,p,800,290,170,130,CORAL,1)
    c.set_source_rgba(.75,.85,1,.13); c.move_to(170,530); c.line_to(400,530); c.line_to(820,1060); c.line_to(420,1060); c.fill()
    _floor(c,p,(.36,.27,.38)); p.poly([(120,960),(1720,960),(1820,1050),(40,1050)],fill=(.55,.20,.30,1)); p.poly([(170,972),(1670,972),(1745,1036),(112,1036)],lw=4,ink=BRASS)
    p.rr(1590,640,250,40,6,fill=(.45,.30,.26,1),shade=True); p.rr(1610,680,24,220,3,fill=(.45,.30,.26,1)); p.rr(1796,680,24,220,3,fill=(.45,.30,.26,1)); _plant(p,1715,630,.8)
def bg_kitchen(c,p):
    grad(c,0,0,1920,900,(1,.82,.50),(.98,.68,.46))
    for x in range(0,1920,80):
        for y in range(400,680,70): p.rr(x+(y//70%2)*40-40,y,76,66,5,fill=(*mix((.50,.70,.66),(.90,.88,.78),random.Random(x*y+3).random()*.4),1),lw=2,ink=(.45,.62,.62))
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
    p.rr(-10,872,1940,60,0,fill=(.72,.62,.62,1),shade=True); grad(c,0,932,1920,150,(.46,.36,.60),(.32,.26,.50)); [p.rr(x,1010,150,16,4,fill=(*CREAM,.9),lw=0) for x in range(40,1920,300)]
    for x in(300,1300): p.line([(x,460),(x,900)],lw=13,col=(.16,.18,.28,1),out=3); p.ell(x,440,30,36,fill=(1,.92,.62,1)); glow(c,x,440,170,(1,.88,.5),.5)
def ball(p,x,y,r,col=(1,1,1),patch=True,rot=0,k=0):
    c=p.c; c.save(); c.translate(x,y); c.rotate(rot); p.ell(0,0,r,r,fill=(*col,1),shade=True)
    D=dark(col,.75) if k%3 else INK
    c.save(); c.new_path(); c.arc(0,0,r*.97,0,TAU); c.clip()
    if k%3==0:
        p.poly([(math.cos(TAU*i/5-1.57)*r*.36,math.sin(TAU*i/5-1.57)*r*.36) for i in range(5)],fill=(*D,1),lw=0)
        for i in range(5): a=TAU*i/5-1.57; p.line([(math.cos(a)*r*.36,math.sin(a)*r*.36),(math.cos(a)*r*.72,math.sin(a)*r*.72)],lw=r*.05,col=(*D,1)); p.poly([(math.cos(a+j)*r*q,math.sin(a+j)*r*q) for j,q in((-.22,.74),(.22,.74),(.32,1.1),(-.32,1.1))],fill=(*D,1),lw=0)
    elif k%3==1: [p.line([(-r,r*o),(0,r*(o+.22)),(r,r*o)],lw=r*.13,col=(1,1,1,.9)) for o in(-.45,.15)]
    else: p.line([(0,-r),(0,r)],lw=r*.06,col=(*D,1)); [p.line([(sg*r*.85,-r*.75),(sg*r*.35,0),(sg*r*.85,r*.75)],lw=r*.06,col=(*D,1)) for sg in(-1,1)]
    c.restore(); p.ell(0,0,r,r)
    if patch: c.save(); c.translate(r*.28,-r*.18); c.rotate(.35); q=r*.34; p.rr(-q,-q*.8,2*q,1.6*q,q*.25,fill=(*[(.95,.62,.30),(.40,.72,.60),(.93,.45,.48)][k%3],1),lw=max(3,r*.05)); [p.line([(a*q*.6,s_*q*.62),(a*q*.6,s_*q*.98)],lw=max(2,r*.035)) for a in(-1,0,1) for s_ in(-1,1)]; c.restore()
    c.restore()
BALLC=[(1,1,1),(.96,.34,.28),(.98,.60,.20),(1,1,1),(.25,.60,.92),(.98,.82,.30),(1,1,1),(.45,.75,.45),(.95,.50,.62),(1,1,1),(.98,.46,.26),(.45,.55,.92)]
def shelf(p,x,y,w,n=4,rows=3,r=60,gap=190,lw=None):
    for j in range(rows):
        Y=y+j*gap; p.rr(x,Y,w,24,5,fill=(.55,.34,.22,1),shade=True)
        for i in range(n): k=j*n+i; ball(p,x+w*(i+.5)/n,Y-r-1,r,BALLC[k%12],rot=k*.9,k=k)
def bg_oda(c,p):
    grad(c,0,0,1920,900,(.62,.60,.42),(.50,.44,.32))
    for x in range(0,1920,110): c.set_source_rgba(1,1,.8,.06); c.rectangle(x,0,55,890); c.fill()
    p.rr(-10,730,1940,160,0,fill=(.50,.34,.24,1),shade=True); [p.rr(x+12,750,170,118,6,lw=4) for x in range(-20,1920,200)]
    _window(c,p,300,170,320,380,((.99,.66,.38),(1,.88,.58))); [p.smooth([(sx,130),(sx+66,130),(sx+58,420),(sx+80,690),(sx-10,690),(sx+8,420)],fill=(.46,.56,.42,1),shade=True) for sx in(240,620)]
    p.rr(1080,130,640,600,10,fill=(.42,.26,.18,1),shade=True); shelf(p,1100,290,600,4,3,58,185)
    p.rr(820,250,150,190,6,fill=(.98,.95,.86,1),shade=True); p.rr(820,250,150,40,6,fill=(*CORAL,1)); _frame(c,p,800,480,180,130,BRASS,1)
    _floor(c,p,(.52,.32,.22)); p.ell(900,1000,600,60,fill=(.44,.52,.40,1)); p.ell(900,1000,500,46,fill=(.86,.78,.58,1),lw=4); _plant(p,150,900,1.3)
BCOL=[(1,.32,.42),(1,.78,.16),(.22,.66,.98),(.40,.84,.46),(.74,.42,.98),(1,.52,.18)]
def balloon(p,x,y,s,col,string=260):
    c=p.c; c.save(); c.translate(x,y); c.scale(s,s); p.line([(0,70),(18,70+string*.5),(-6,70+string)],lw=4,col=(1,1,1,.85)); p.poly([(-11,80),(11,80),(0,60)],fill=(*dark(col,.15),1),lw=4); p.ell(0,0,58,70,fill=(*col,1),shade=True); c.save(); c.translate(-20,-28); c.rotate(.5); p.ell(0,0,9,18,fill=(1,1,1,.7),lw=0); c.restore(); c.restore()
def bg_parti(c,p,gri=False):
    grad(c,0,0,1920,900,(.30,.80,.84),(.14,.58,.74))
    for x in range(0,1920,120): c.set_source_rgba(1,1,1,.09); c.rectangle(x,0,60,890); c.fill()
    glow(c,960,300,800,(1,1,.8),.35); p.rr(-10,740,1940,150,0,fill=(.99,.93,.82,1),shade=True); [p.rr(x+14,758,170,112,6,lw=4) for x in range(-20,1920,196)]
    for Y,o in((70,0),(120,5)):
        for i in range(17): x=i*120+o*12; y=Y+46*math.sin(math.pi*((x%640)/640)); p.poly([(x-40,y),(x+40,y),(x,y+66)],fill=(*(BCOL[(i+o)%6] if not gri else (.66,.66,.70)),1),shade=True,lw=4)
    p.rr(560,196,800,128,30,fill=(1,.95,.72,1),shade=True); text(c,960,262,"İYİ Kİ DOĞDUN DENİZ!",78,(.92,.22,.40))
    for cx in(130,1790):
        for i,(dx,dy) in enumerate(((-70,40),(60,10),(-10,-90),(100,130),(-100,170),(10,120))): balloon(p,cx+dx,400+dy,1.05,BCOL[i] if not gri else [(.62,.62,.66),(.74,.74,.78),(.54,.54,.60)][i%3],300)
    p.rr(470,560,980,250,60,fill=(1,.62,.42,1),shade=True); [p.rr(510+i*300,604,288,150,34,fill=(1,.74,.50,1),shade=True,lw=5) for i in range(3)]; p.rr(490,716,940,110,30,fill=(.98,.54,.36,1),shade=True)
    _floor(c,p,(.78,.50,.32)); p.ell(960,1000,720,70,fill=(.98,.42,.52,1)); p.ell(960,1000,620,56,fill=(1,.93,.80,1),lw=4)
    for x,y,w,h,k,r in((330,850,150,130,(.62,.40,.95),(1,.85,.25)),(440,880,110,96,(1,.80,.22),(.95,.30,.35)),(1560,850,160,140,(.96,.34,.44),(1,1,1))): p.rr(x-w/2,y-h/2,w,h,8,fill=(*k,1),shade=True); p.rr(x-13,y-h/2,26,h,0,fill=(*r,1),lw=4); [p.smooth([(x,y-h/2),(x+sg*44,y-h/2-34),(x+sg*50,y-h/2+4)],fill=(*r,1),lw=4,k=.1) for sg in(-1,1)]
def bg_parti2(c,p): bg_parti(c,p,True)
def bg_yatak(c,p):
    grad(c,0,0,1920,900,(.45,.42,.86),(.74,.50,.84)); rnd=random.Random(6)
    for _ in range(46): x,y=rnd.uniform(0,1920),rnd.uniform(20,680); r=rnd.uniform(9,20); p.poly([(x+math.cos(TAU*i/10-1.57)*r*(1 if i%2==0 else .45),y+math.sin(TAU*i/10-1.57)*r*(1 if i%2==0 else .45)) for i in range(10)],fill=(1,.92,.55,.75),lw=0)
    _window(c,p,790,130,340,330,((1,.70,.45),(1,.92,.66))); [p.smooth([(sx,96),(sx+66,96),(sx+60,330),(sx+84,600),(sx-8,600),(sx+8,330)],fill=(.24,.74,.78,1),shade=True) for sx in(720,1130)]; p.line([(690,98),(1230,98)],lw=13,col=(*BRASS,1),out=4)
    p.rr(-10,740,1940,150,0,fill=(.98,.90,.86,1),shade=True)
    p.rr(60,420,60,480,20,fill=(.95,.60,.30,1),shade=True); p.rr(90,640,560,190,34,fill=(1,1,1,1),shade=True); p.rr(250,620,420,220,40,fill=(.16,.62,.92,1),shade=True); [p.ell(310+i*70,690+(i%2)*70,17,17,fill=(1,.86,.30,1),lw=0) for i in range(5)]; p.rr(110,600,170,96,40,fill=(1,.95,.80,1),shade=True)
    for x,y,w,h,k in((180,150,190,150,CORAL),(410,220,170,130,(.35,.80,.55)),(1290,140,170,210,BRASS)): p.rr(x,y,w,h,4,fill=(1,1,1,1),shade=True); p.ell(x+w*.4,y+h*.55,w*.2,w*.2,fill=(*k,1),lw=4); p.poly([(x+w*.5,y+h*.85),(x+w*.7,y+h*.35),(x+w*.92,y+h*.85)],fill=(.30,.55,.95,1),lw=4)
    p.rr(1500,180,340,720,12,fill=(.98,.66,.34,1),shade=True)
    for j in range(4):
        Y=330+j*165; p.rr(1516,Y,308,16,3,fill=(.80,.48,.24,1),lw=4)
        for i in range(4): k=BCOL[(i*2+j)%6]; (p.ell(1560+i*74,Y-34,32,32,fill=(*k,1),shade=True,lw=4) if (i+j)%3==0 else p.rr(1534+i*74,Y-92+(i%2)*14,46,92-(i%2)*14,4,fill=(*k,1),shade=True,lw=4))
    _floor(c,p,(.82,.58,.40)); p.ell(980,1000,620,62,fill=(.98,.46,.56,1)); p.ell(980,1000,520,48,fill=(1,.90,.60,1),lw=4)
def bg_roof(c,p):
    _sunset(c,p,760); glow(c,820,640,680,(1,.9,.55),.9); p.ell(820,650,130,130,fill=(1,.92,.62,1),lw=0)
    for i in range(9): a=i*211%1900; p.ell(a,130+i*37%260,170,16,fill=(1,.75,.62,.42),lw=0)
    c.set_source_rgba(.46,.28,.46,1); c.move_to(0,760); [c.line_to(x,740-40*math.sin(x/210)-22*math.sin(x/70)) for x in range(0,1940,20)]; c.line_to(1920,1080); c.line_to(0,1080); c.fill()
    _houses(p,860,random.Random(5),[(.42,.26,.44),(.50,.30,.46),(.36,.24,.42)],70,210,.45)
    for x in(180,1700): p.rr(x-30,420,60,14,2,fill=(.26,.18,.32,1),lw=3); p.line([(x,300),(x,880)],lw=8,col=(.26,.18,.32,1)); 
    p.line([(180,330),(940,430),(1700,330)],lw=4); [p.ell(180+i*152,330+92*math.sin(math.pi*i/10),13,17,fill=(1,.88,.48,1),lw=3) for i in range(1,10)]; [glow(c,180+i*152,330+92*math.sin(math.pi*i/10),62,(1,.86,.5),.5) for i in range(1,10)]
    p.rr(-10,800,1940,70,0,fill=(.80,.48,.42,1),shade=True); p.rr(-10,786,1940,24,4,fill=(.93,.64,.50,1)); _floor(c,p,(.70,.44,.42),"tile",868); _plant(p,110,900,1.2)
LOCS=dict(parti=bg_parti,parti2=bg_parti2,yatak=bg_yatak,oda=bg_oda,salon=bg_salon,hall=bg_hall,kitchen=bg_kitchen,office=bg_office,school=bg_school,street=bg_street,roof=bg_roof)
def _light(c,loc):
    """pencereden duvara vuran sıcak ışık"""
    X=dict(oda=760,yatak=760,parti=700,parti2=700,salon=640,kitchen=560,school=560,office=900).get(loc)
    if X is None: return
    c.set_operator(cairo.OPERATOR_SOFT_LIGHT)
    for k in range(8):
        for i in(0,1):
            for j in(0,1): x,y=X+i*190-j*50,250+j*200+i*38; g=16-k*4; c.move_to(x-g,y-g); c.line_to(x+165+g,y+32-g); c.line_to(x+120+g,y+205+g); c.line_to(x-45-g,y+172+g); c.close_path()
        c.set_source_rgba(1,.93,.62,.17); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); glow(c,X+100,430,760,(1,.86,.55),.20)
DOY=dict(parti=1.22,parti2=1.28,yatak=1.30,roof=1.24,street=1.42,hall=1.40,kitchen=1.30)
@lru_cache(None)
def background(loc,blur):
    os.makedirs(f"{H0}/build_bg",exist_ok=True); pth=f"{H0}/build_bg/{loc}_{blur}_v2.png"
    if os.path.exists(pth): return cairo.ImageSurface.create_from_png(pth)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,3840,2160); c=cairo.Context(s); c.scale(2,2); LOCS[loc](c,Pen(c,5,soft=True)); _light(c,loc)
    g=cairo.RadialGradient(960,500,500,960,540,1200); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.16,.05,.30,.30); c.set_source(g); c.paint(); s.flush()
    a=np.ndarray((2160,3840,4),np.uint8,s.get_data())[...,2::-1].astype(np.int16)
    n=np.random.default_rng(1); g=n.normal(0,1,(540,960)); g=np.asarray(Image.fromarray(g.astype(np.float32)).resize((3840,2160),3))*5+n.normal(0,3.0,(2160,3840))
    L=(a@np.array([.30,.59,.11]))[...,None]; a=L+(a-L)*DOY.get(loc,1.28); a=a+10*np.sin((L/255-.5)*math.pi) # canlılık ve hafif karşıtlık
    im=Image.fromarray(np.clip(a+g[...,None],0,255).astype(np.uint8))
    im=im.filter(ImageFilter.GaussianBlur(blur+1.6))
    o=surf(im); tmp=pth+f".{os.getpid()}"; o.write_to_png(tmp); os.replace(tmp,pth); return o
@lru_cache(None)
def vignette(W,H):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); r=math.hypot(W,H)/2; g=cairo.RadialGradient(W/2,H/2,r*.55,W/2,H/2,r); g.add_color_stop_rgba(0,*INK,0); g.add_color_stop_rgba(1,*INK,.28); c.set_source(g); c.paint(); return s
