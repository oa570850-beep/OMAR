"""مكتبة مشتركة لريلز «مشاكل يومية» (عمودي 1080x1920).
تحمّل مكتبة فيديو ميلغرام (ومعها مكتبات غيج والنوم والمحرّك وعناصر خاتمة القناة)، وتضبط المقاس عموديًّا،
وتضيف عناصر الحياة اليومية، ومولّد السيناريو المشترك.
"""
import importlib.util
import math
import os
import random

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("milgramlib_v", os.path.join(_HERE, "..", "milgram", "lib.py"))
_M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_M)
W, H = 1080, 1920
for _m in (_M._G.E, _M._G.P.E):
    _m.W, _m.H = W, H
for _m in (_M, _M._G, _M._G._L):
    _m.W, _m.H = W, H
globals().update({k: v for k, v in vars(_M).items() if not k.startswith("_") and k not in ("W", "H", "DIR", "IMG")})

SAMI = VIEWER
FLOOR = 1450
BLANKET = (70, 110, 160)


def setup(img_dir):
    for m in (_M._G.E, _M._G.P.E):
        m.IMG_OUT = img_dir


# ---------- عناصر يومية ----------
def bedroom(cv, seed=1, night=False):
    if night:
        room(cv, floor_y=FLOOR, seed=seed, wall0=(26, 30, 54), wall1=(50, 52, 84), floor0=(60, 54, 70), floor1=(30, 26, 36))
    else:
        room(cv, floor_y=FLOOR, seed=seed, wall0=(150, 170, 200), wall1=(210, 220, 230), floor0=(170, 140, 110), floor1=(110, 86, 66))


def window(cv, x0, y0, x1, y1, night=False, curtains=True, open_=True):
    if night:
        cv.vgrad((x0, y0, x1, y1), (14, 18, 44), (40, 50, 90))
        cv.circle(x1 - 90, y0 + 90, 40, fill=(240, 236, 210), out=None)
    else:
        cv.vgrad((x0, y0, x1, y1), (120, 190, 240), (250, 230, 170))
        cv.glow(x1 - 100, y0 + 100, 200, (255, 230, 150), 160)
        cv.circle(x1 - 100, y0 + 100, 50, fill=(255, 226, 120), out=None)
    cv.rect(x0, y0, x1, y1, w=10, out=WOOD_D)
    cv.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], w=8, c=WOOD_D)
    if curtains:
        cw = (x1 - x0) * (0.18 if open_ else 0.52)
        for side in (0, 1):
            cx0 = x0 - 40 if side == 0 else x1 + 40 - cw
            cv.rect(cx0, y0 - 40, cx0 + cw, y1 + 60, fill=(170, 70, 80), w=5)
        cv.rect(x0 - 70, y0 - 60, x1 + 70, y0 - 30, fill=WOOD_D, w=4)


def bed_v(cv, x0=80, x1=1000, top=1240, gy=1640, color=BLANKET):
    bed(cv, x0, x1, top, gy, blanket=color)


def in_bed(cv, x0=110, x1=990, top=1250, eyes="closed", mouth="flat", color=BLANKET, r=110, sweat=False):
    """سامي مستلقٍ في السرير: eyes = closed أو open أو tired (نصف مغمضتين)."""
    bed(cv, x0, x1, top, top + 380)
    hx, hy = x0 + 150, top - 90
    cv.rrect(x0 + 10, top - 80, x0 + 290, top + 20, 40, fill=(245, 242, 235), w=5)
    cv.circle(hx, hy, r, fill=SKIN, w=5)
    pts = []
    for i in range(10):
        a = math.radians(200 + 140 * i / 9)
        rr = r * (0.95 if i % 2 == 0 else 1.28)
        pts.append((hx + rr * math.cos(a), hy + rr * math.sin(a)))
    cv.poly(pts + [(hx + 0.9 * r, hy - 0.25 * r), (hx - 0.9 * r, hy - 0.25 * r)], fill=E.HAIR, w=3)
    for ex in (hx - 0.32 * r, hx + 0.32 * r):
        if eyes == "closed":
            cv.arc(ex, hy - 0.02 * r, 0.16 * r, 20, 160, w=5)
        elif eyes == "open":
            cv.ell(ex, hy, 0.14 * r, 0.2 * r, fill=(255, 255, 255), w=4)
            cv.circle(ex, hy - 0.04 * r, 0.08 * r, fill=OUT, out=None)
        else:
            cv.ell(ex, hy, 0.14 * r, 0.12 * r, fill=(255, 255, 255), w=4)
            cv.circle(ex, hy + 0.03 * r, 0.06 * r, fill=OUT, out=None)
            cv.line([(ex - 0.16 * r, hy - 0.04 * r), (ex + 0.16 * r, hy - 0.04 * r)], w=6)
            cv.arc(ex, hy + 0.2 * r, 0.12 * r, 20, 160, w=3, c=(120, 110, 150))
    if mouth == "flat":
        cv.line([(hx - 0.2 * r, hy + 0.45 * r), (hx + 0.2 * r, hy + 0.45 * r)], w=5)
    elif mouth == "wavy":
        cv.line([(hx - 0.22 * r, hy + 0.45 * r), (hx - 0.07 * r, hy + 0.38 * r), (hx + 0.07 * r, hy + 0.5 * r), (hx + 0.22 * r, hy + 0.43 * r)], w=5)
    elif mouth == "smile":
        cv.arc(hx, hy + 0.25 * r, 0.25 * r, 30, 150, w=5)
    if sweat:
        cv.ell(hx + 0.9 * r, hy - 0.5 * r, 12, 20, fill=(150, 200, 255), w=3)
    blanket(cv, x0 + 230, x1, top, color)
    return (hx, hy), r


def phone_v(cv, cx, cy, w=300, h=560, screen=(30, 34, 44), gray=False, glow=True, content=None):
    if glow:
        cv.glow(cx, cy, w * 1.3, (140, 200, 255) if not gray else (220, 220, 220), 110)
    cv.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * 0.14, fill=(30, 30, 34), w=6)
    cv.rrect(cx - w / 2 + 16, cy - h / 2 + 40, cx + w / 2 - 16, cy + h / 2 - 40, w * 0.08, fill=screen, out=None)
    cv.rrect(cx - w * 0.12, cy - h / 2 + 14, cx + w * 0.12, cy - h / 2 + 26, 6, fill=(60, 60, 66), out=None)
    return (cx - w / 2 + 16, cy - h / 2 + 40, cx + w / 2 - 16, cy + h / 2 - 40)


def app_grid(cv, box, gray=False, n=12, seed=3, empty=False):
    x0, y0, x1, y1 = box
    cols = [(240, 80, 90), (80, 170, 240), (250, 200, 60), (120, 210, 120), (200, 110, 230), (250, 140, 60)]
    rnd = random.Random(seed)
    s = (x1 - x0) / 4
    for k in range(n):
        if empty and k > 2:
            break
        cx, cy = x0 + s * (k % 3 + 0.5) + s * 0.25, y0 + s * (k // 3 + 0.7)
        c = rnd.choice(cols)
        if gray:
            g = int(sum(c) / 3)
            c = (g, g, g)
        cv.rrect(cx - s * 0.32, cy - s * 0.32, cx + s * 0.32, cy + s * 0.32, s * 0.12, fill=c, w=3)


def feed(cv, box, seed=1):
    """منشورات متتالية داخل الشاشة."""
    x0, y0, x1, y1 = box
    rnd = random.Random(seed)
    y = y0 + 20
    cols = [(250, 120, 120), (120, 180, 250), (250, 210, 100), (140, 220, 150), (210, 140, 240)]
    while y < y1 - 60:
        h = rnd.randint(110, 170)
        cv.rrect(x0 + 16, y, x1 - 16, min(y + h, y1 - 10), 12, fill=rnd.choice(cols), out=None)
        cv.circle(x1 - 50, y + 30, 12, fill=(255, 255, 255), out=None)
        y += h + 18


def snooze_alarm(cv, x, y, s=1.0, ring=True):
    alarm(cv, x, y, s=s, ring=ring)


def tip_badge(cv, x, y, n, r=70, color=GOLD):
    cv.circle(x, y, r, fill=color, w=6)
    text(cv, x, y + 4, n, r * 1.2, color=OUT)


def cloud_head(cv, head, r, color=(150, 150, 160)):
    hx, hy = head
    for dx, dy, rr in ((-0.9, -1.2, 0.6), (-0.2, -1.5, 0.75), (0.7, -1.25, 0.6), (0.2, -1.0, 0.55)):
        cv.circle(hx + dx * r, hy + dy * r, rr * r, fill=color, w=4)


def follow_end(cv, seed=1, title=None):
    """المشهد الأخير: سامي يلوّح، وزر المتابعة، وتعليقات."""
    room(cv, floor_y=FLOOR, seed=seed, wall0=(70, 56, 80), wall1=(120, 96, 120))
    cv.glow(540, 520, 600, (255, 200, 150), 110)
    character(cv, 540, 1780, h=1000, face=0, arms=((-140, -100), (80, 90)), mouth="grin", brows="raised", **SAMI)
    cv.rrect(240, 330, 840, 490, 80, fill=(240, 40, 80), w=6)
    text(cv, 540, 412, "تابعني", 90, color=(255, 255, 255))
    cursor_hand(cv, 760, 430, s=0.8)
    comment_bubble(cv, 230, 690, w=300, h=120, fill=(250, 248, 240))
    comment_bubble(cv, 850, 760, w=300, h=120, fill=(220, 240, 255))
    for x, y in ((230, 690), (850, 760)):
        for k in range(3):
            cv.circle(x - 60 + k * 60, y, 14, fill=(120, 120, 130), out=None)


# ---------- مولّد السيناريو ----------
def write_script(DIR, TITLE, HOOK_BIG, HOOK_VOICE, HOOK_DESC, CHAPTERS, S):
    words = sum(len(s[1].split()) for s in S)
    out = [f"# {TITLE}\n",
           "\n- **المنصة:** تيك توك وإنستغرام ريلز ويوتيوب شورتس، عمودي ٩:١٦ (1080×1920)",
           f"\n- **عدد المشاهد:** {len(S)} + مقطع افتتاحي",
           f"\n- **عدد الكلمات:** {words} (نحو دقيقة وربع)\n",
           "\n## المقطع الافتتاحي (الخطّاف)\n",
           f"- **النص الكبير:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n",
           f"- **تعليق المقدمة:** {HOOK_VOICE}\n",
           f"- **وصف المشهد:** {HOOK_DESC}\n"]
    out.append(f"\n# {CHAPTERS[0]}\n")
    for i, (c, narr, title, desc) in enumerate(S, 1):
        out.append(f"\n## المشهد {i}\n- **الفصل:** {c}\n- **التعليق الصوتي:** {narr}\n"
                   f"- **النص على الشاشة:** {title or '—'}\n- **وصف المشهد:** {desc}\n")
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    p = [f"# برومت التعليق الصوتي — «{TITLE}»\n\n",
         "## وصف الصوت\n",
         "الصوت نفسه في الفيديوهات السابقة: راوٍ رجالي دافئ بالفصحى، يتكلّم كصديقٍ يشرح لصديقه، بإيقاعٍ أسرع قليلًا يناسب تيك توك. "
         "نبرة فهمٍ وتعاطف عند وصف المشكلة، ونبرة واثقة ومشجّعة عند الحلول المرقّمة، ووقفة قصيرة عند علامة الحذف (…). "
         "وفي الجملة الأخيرة يخاطب المشاهد مباشرةً بنبرة ودودة مبتسمة.\n\n",
         "## طريقة التوليد\nملف واحد بالترتيب: جملة المقدمة بحماس، ثم وقفة ثانية واحدة، ثم الباقي.\n\n",
         "## ١) جملة المقدمة\n```\n" + HOOK_VOICE + "\n```\n\n",
         "## ٢) الشرح والحلول\n```\n" + "\n".join(s[1] for s in S) + "\n```\n"]
    open(os.path.join(DIR, "voiceover_prompt.md"), "w", encoding="utf-8").write("".join(p))
    print(len(S), "scenes,", words, "words")
desk_lamp, armchair = E.desk_lamp, E.armchair


# ---------- عناصر قصص الجريمة ----------
POLICE_BLUE = (40, 60, 110)
ROBBER = dict(glasses=False, scarf=False, coat=(70, 70, 80))
COP = dict(glasses=False, scarf=False, coat=POLICE_BLUE)


def police(cv, x, gy, h=900, face=0, **kw):
    """شرطي: معطف أزرق وقبّعة."""
    kw.setdefault("mouth", "flat")
    o, head, r = character(cv, x, gy, h=h, face=face, **dict(COP, **kw))
    hx, hy = head
    cv.rrect(hx - 1.05 * r, hy - 1.25 * r, hx + 1.05 * r, hy - 0.55 * r, 0.3 * r, fill=POLICE_BLUE, w=5)
    cv.rect(hx - 1.25 * r, hy - 0.7 * r, hx + 1.25 * r, hy - 0.5 * r, fill=(25, 30, 50), w=4)
    cv.circle(hx, hy - 0.92 * r, 0.18 * r, fill=GOLD, w=3)
    cv.circle(x - 0.06 * h if face == 0 else x, gy - 0.5 * h, 0.03 * h, fill=GOLD, w=3)
    return o, head, r


def lemon(cv, x, y, s=1.0):
    cv.ell(x, y, 110 * s, 80 * s, fill=(250, 220, 60), w=6 * s)
    cv.ell(x + 108 * s, y, 18 * s, 14 * s, fill=(240, 205, 50), w=4 * s)
    cv.ell(x - 30 * s, y - 30 * s, 30 * s, 14 * s, fill=(255, 245, 170), out=None)
    cv.poly([(x - 100 * s, y - 40 * s), (x - 150 * s, y - 90 * s), (x - 70 * s, y - 70 * s)], fill=(110, 180, 80), w=4 * s)


def cctv(cv, x, y, s=1.0, face=1):
    cv.rect(x - 10 * s, y - 80 * s, x + 10 * s, y, fill=(120, 120, 130), w=4 * s)
    cv.rot_rect(x + face * 80 * s, y + 26 * s, 170 * s, 70 * s, 20 * face, fill=(230, 230, 236), lw=5 * s)
    cv.circle(x + face * 150 * s, y + 46 * s, 22 * s, fill=(30, 30, 40), w=4 * s)
    cv.circle(x + face * 20 * s, y + 8 * s, 9 * s, fill=RED, out=None)


def bank(cv, x0, x1, top, gy, label="BANK"):
    cv.poly([(x0 - 40, top + 160), ((x0 + x1) / 2, top), (x1 + 40, top + 160)], fill=(220, 214, 200), w=6)
    cv.rect(x0 - 40, top + 160, x1 + 40, top + 220, fill=(210, 204, 190), w=6)
    n = 5
    for k in range(n):
        cx = x0 + 40 + k * (x1 - x0 - 80) / (n - 1)
        cv.rect(cx - 26, top + 220, cx + 26, gy - 40, fill=(236, 232, 220), w=5)
    cv.rect(x0 - 60, gy - 40, x1 + 60, gy, fill=(200, 194, 180), w=6)
    text(cv, (x0 + x1) / 2, top + 105, label, 64)


def money_bag(cv, x, y, s=1.0):
    cv.circle(x, y, 90 * s, fill=(200, 170, 110), w=6 * s)
    cv.poly([(x - 40 * s, y - 80 * s), (x + 40 * s, y - 80 * s), (x + 20 * s, y - 120 * s), (x - 20 * s, y - 120 * s)], fill=(200, 170, 110), w=5 * s)
    text(cv, x, y + 10 * s, "$", 100 * s, color=(90, 130, 60))


def bars(cv, x0, y0, x1, y1, n=6, c=(70, 74, 84)):
    for k in range(n + 1):
        x = x0 + k * (x1 - x0) / n
        cv.rect(x - 10, y0, x + 10, y1, fill=c, w=3)
    cv.rect(x0 - 10, y0, x1 + 10, y0 + 24, fill=c, w=3)
    cv.rect(x0 - 10, y1 - 24, x1 + 10, y1, fill=c, w=3)


def painting(cv, cx, cy, w=300, h=420, frame=GOLD, lisa=True):
    cv.rect(cx - w / 2 - 30, cy - h / 2 - 30, cx + w / 2 + 30, cy + h / 2 + 30, fill=frame, w=6)
    cv.vgrad((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), (110, 130, 90), (70, 60, 40))
    cv.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w=4)
    if lisa:
        cv.poly([(cx - w * 0.42, cy + h / 2), (cx - w * 0.25, cy + h * 0.05), (cx + w * 0.25, cy + h * 0.05), (cx + w * 0.42, cy + h / 2)], fill=(60, 40, 30), out=None)
        cv.ell(cx, cy - h * 0.12, w * 0.24, h * 0.2, fill=(70, 46, 30), out=None)
        cv.ell(cx, cy - h * 0.1, w * 0.15, h * 0.15, fill=(220, 180, 130), out=None)
        cv.arc(cx, cy - h * 0.06, w * 0.05, 20, 160, w=3, c=(120, 70, 50))


def empty_wall(cv, cx, cy, w=300, h=420):
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        cv.circle(cx + dx * w / 2, cy + dy * h / 2, 12, fill=(90, 90, 96), w=3)
    cv.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fill=(0, 0, 0, 30), out=None)
