"""يبني timeline.json و audio/voice.wav من تسجيلات الجمل: python timeline.py [مجلد_التسجيلات] (بلا مجلد: مدد تقديرية)"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; FPS = 24
dlg = json.load(open(f"{D}/dialogue.json", encoding="utf-8")); LJ = f"{D}/audio/lines.json"; have = os.path.exists(LJ)
PITCH = {"Mina": 1.06, "Can": 1.16, "Çocuk": 1.07, "Nine": .88, "Satıcı": .94, "Balina": .88, "Robot": 1.14}
LP = {43: 1.1, 72: 1.03, 61: 1.02, 65: 1.0}  # طبقة خاصة لجمل معينة لتبقى واضحة
FX = {"Balina": ",aecho=0.9:0.7:110:0.1", "Robot": ",tremolo=f=32:d=0.35"}
LEAD = [.6, 2.6, 2.8, 2.8, 2.8, 2.4, 1.6, 2.2]; TAIL = [1.3, 1.0, 2.2, 1.2, .9, .9, 2.6, 4.2]; GAP = .42
PRE = {1: .6, 7: .7, 12: .2, 13: 1.4, 20: .7, 22: .5, 23: .5, 25: .6, 26: 1.6, 33: 1.6, 34: 1.2, 38: .8, 41: 1.2, 44: .6, 47: .5, 48: .7, 49: .8, 52: 1.3, 53: .7, 55: 1.1, 60: 1.0, 65: 1.0, 69: .7, 71: 1.0, 73: .6, 76: 1.0, 77: .5, 78: .9, 81: 1.0, 82: 1.0}  # صمت إضافي قبل الجملة للحركة
def pcm(a, *f): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a, *f, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def squeeze(x, keep=.34): # يقصّر الصمت الطويل داخل الجملة
    h = int(.01 * SR); e = np.array([np.sqrt(np.mean(x[a:a + h] ** 2)) for a in range(0, len(x), h)]); q = e < .012 * (np.percentile(e, 95) / .15 + .3); out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        if q[i] and (j - i) * .01 > keep and i > 0 and j < len(q):
            k = int(keep / 2 / .01); a, b = x[i * h:(i + k) * h].copy(), x[(j - k) * h:j * h].copy(); f = np.linspace(1, 0, h); a[-h:] *= f; b[:h] *= f[::-1]; out += [a, b]
        else: out.append(x[i * h:j * h])
        i = j
    return np.concatenate(out)
src = json.load(open(LJ, encoding="utf-8")) if have else None; full = pcm(f"{D}/audio/ch0.wav") if have else None
def clip(i, who, text):
    if not have: return np.zeros(int(SR * (len(text.split()) * .46 + .35)), np.float32)
    x = squeeze(full[int(src[i]["t0"] * SR):int(src[i]["t1"] * SR)])
    if who in PITCH:
        with tempfile.TemporaryDirectory() as t:
            x.tofile(t + "/a.f32"); r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", t + "/a.f32", "-af", f"rubberband=pitch={LP.get(i, PITCH[who])}:formant=shifted{FX.get(who, '')}", "-f", "f32le", "-"], capture_output=True, check=True); x = np.frombuffer(r.stdout, np.float32).copy()
    return x * .09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)
T = 0; i = 0; lines = []; chs = []; put = []
for n, sc in enumerate(dlg["scenes"]):
    s0 = T; T += LEAD[n]
    for j, l in enumerate(sc):
        T += (GAP if j else 0) + PRE.get(i, 0); x = clip(i, *l); d = len(x) / SR; h = SR // FPS; e = np.array([np.sqrt(np.mean(x[a:a + h] ** 2)) for a in range(0, len(x), h)]); pk = np.percentile(e, 92) + 1e-6
        lines.append(dict(who=l[0], text=l[1], t0=round(T, 3), t1=round(T + d, 3), env=[round(float(min(1, v / pk)), 2) for v in e] if have else [round(abs(float(np.sin(k))), 2) for k in range(len(e))])); put.append((T, x)); T += d; i += 1
    T += TAIL[n]; chs.append(dict(name=dlg["chapters"][n], t0=round(s0, 3), t1=round(T, 3)))
caps = []
for l in lines: # كتابة أسفل الشاشة: حتى ٣٤ حرفًا، والقطع عند علامات الترقيم إن أمكن
    ch = []; cur = ""
    for w in l["text"].replace("…", "… ").split():
        if cur and len(cur) + len(w) > 34: ch.append(cur); cur = ""
        cur = (cur + " " + w).strip()
        if w[-1] in ".!?…" : ch.append(cur); cur = ""
    if cur: ch.append(cur)
    for a in range(len(ch) - 1, 0, -1): # كلمة وحيدة تلتحق بجارتها
        if len(ch[a].split()) == 1 and len(ch[a]) + len(ch[a - 1]) < 40: ch[a - 1:a + 1] = [ch[a - 1] + " " + ch[a]]
    if len(ch) > 1 and len(ch[0]) < 7: ch[0:2] = [ch[0] + " " + ch[1]]
    tot = sum(len(q) + 2 for q in ch); t = l["t0"]; d = l["t1"] - l["t0"]
    for q in ch: e = t + d * (len(q) + 2) / tot; caps.append(dict(who=l["who"], x=q, t0=round(t, 3), t1=round(e, 3))); t = e
    caps[-1]["t1"] = round(caps[-1]["t1"] + .25, 3)
json.dump(dict(total=round(T, 3), chapters=chs, lines=lines, caps=caps), open(f"{D}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if have:
    v = np.zeros(int(T * SR) + SR, np.float32)
    for a, x in put: v[int(a * SR):int(a * SR) + len(x)] += x
    v[:int(T * SR)].tofile(f"{D}/audio/voice.f32"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{D}/audio/voice.f32", f"{D}/audio/voice.wav"], check=True); os.remove(f"{D}/audio/voice.f32")
print("total %d:%04.1f" % divmod(T, 60)); [print("%d:%02d" % divmod(int(c["t0"]), 60), c["name"]) for c in chs]
