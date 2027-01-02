"""يبني timeline.json و audio/voice.wav من تسجيلات الجمل الخام: python timeline.py مجلد_التسجيلات"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; FPS = 24; V = sys.argv[1]; sys.path.insert(0, D + "/../cast")
dlg = json.load(open(f"{D}/dialogue.json", encoding="utf-8")); C = json.load(open(f"{D}/cast.json")); SM = {118, 121}  # Gurul küçüldükten sonra
LEAD = [.5, 2.8, 2.8, 2.8, 2.8, 2.6, 2.6, 2.6]; TAIL = [1.2, 1.4, 1.6, 1.6, 1.4, 1.6, 1.6, 5.5]; GAP = .4
# صمت بعد الجملة للحركة والمواقف الطريفة (تبقى اللقطة نفسها)
POST = {0: .7, 1: .4, 5: .7, 8: .5, 9: 1.0, 11: .5, 12: 1.1, 13: 1.0, 14: .8, 15: 1.4, 16: .4, 18: 1.5, 19: 1.4, 21: .4, 22: .9, 24: 1.2, 26: 1.7, 27: .8, 29: .7, 32: 1.6, 35: .5, 37: .7, 38: 1.4, 39: .3, 40: .8, 41: .7, 42: .6, 45: .6, 46: 1.5, 48: .8, 50: .4, 51: .5, 54: .6, 58: 1.1, 62: .6, 65: 1.2, 66: .9, 67: 1.5, 68: 1.5, 70: .8, 73: .5, 74: 1.1, 75: .7, 76: .8, 78: .4, 79: 1.3, 80: 1.0, 83: .6, 84: .9, 86: 1.6, 87: .9, 88: 1.0, 90: 1.4, 91: 1.5, 93: 1.5, 94: .5, 95: 1.2, 96: 1.0, 98: .6, 100: .8, 101: .7, 104: .8, 106: 1.6, 107: .7, 108: .9, 111: .3, 112: .5, 113: 1.6, 114: 1.6, 115: .8, 116: 1.8, 117: .6, 119: .7, 121: .6, 122: .8, 125: .6, 128: .5, 129: 1.2, 130: .4, 131: .8, 132: 1.8, 133: .6}
K = float(os.environ.get("K", 1)); POST = {k: v * K for k, v in POST.items()}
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
def clip(i, who, text):
    import vt, soundfile as sf
    f = f"{V}/{i:03d}.wav"
    if not os.path.exists(f): print("EKSİK", i); return np.zeros(int(SR * (len(text) * .075 + .2)), np.float32)
    x, sr = sf.read(f); _, p, fo, fx = (*C[who], "")[:4]
    if i in SM: p, fo, fx = 1.45, 1.06, ""
    if (p, fo) != (1, 1): x = vt.warp(x.astype(np.float64), sr, p, fo)
    with tempfile.TemporaryDirectory() as t: sf.write(t + "/a.wav", np.clip(x, -1, 1), sr); x = pcm(t + "/a.wav", *(["-af", fx] if fx else []))
    x = squeeze(x); return x * .09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)
from concurrent.futures import ThreadPoolExecutor
ALL = [l for s in dlg["scenes"] for l in s]; clips = list(ThreadPoolExecutor(3).map(lambda q: clip(q[0], *q[1]), enumerate(ALL))); have = True
T = 0; i = 0; lines = []; chs = []; put = []
for n, sc in enumerate(dlg["scenes"]):
    s0 = T; T += LEAD[n]
    for j, l in enumerate(sc):
        T += GAP if j else 0; x = clips[i]; d = len(x) / SR; h = SR // FPS; e = np.array([np.sqrt(np.mean(x[a:a + h] ** 2)) for a in range(0, len(x), h)]); pk = np.percentile(e, 92) + 1e-6
        lines.append(dict(who=l[0], text=l[1], t0=round(T, 3), t1=round(T + d, 3), env=[round(float(min(1, v / pk)), 2) for v in e] if have else [round(abs(float(np.sin(k))), 2) for k in range(len(e))])); put.append((T, x)); T += d + POST.get(i, 0); i += 1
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
