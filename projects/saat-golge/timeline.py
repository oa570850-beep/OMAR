"""يبني timeline.json (اللقطات، الجمل، الكتابة، شدة الصوت) و audio/voice.wav من مخرجات voices.py. بلا صوت بعد: مدد تقديرية."""
import json, os, re, subprocess, sys, tempfile
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; FPS = 24
dlg = json.load(open(f"{D}/dialogue.json", encoding="utf-8")); LJ = f"{D}/audio/lines.json"; have = os.path.exists(LJ)
PITCH = {"Leyla": 1.06, "Gölge": 0.93, "İhtiyar": 0.86}; FX = {"Gölge": ",aecho=0.9:0.6:55|105:0.22|0.13"}
LEAD = [.5, .4, .4, .35, .7, .35, .35, .5, .5, .4, .5, .45, .4, .9]; TAIL = [.9, .7, .8, .8, 1.0, .9, 1.0, .9, .6, 1.2, 1.4, .5, 1.1, 2.7]; GAP = 0.4
def pcm(a, *f):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a, *f, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).copy()
src = json.load(open(LJ, encoding="utf-8")) if have else None
full = pcm(f"{D}/audio/ch0.wav") if have else None
def clip(i, who, text):
    if not have: return np.zeros(int(SR * (len(text.split()) * 0.48 + 0.3)), np.float32)
    x = full[int(src[i]["t0"] * SR):int(src[i]["t1"] * SR)]
    if who in PITCH:
        with tempfile.TemporaryDirectory() as t:
            x.tofile(t + "/a.f32"); r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", t + "/a.f32", "-af", f"rubberband=pitch={PITCH[who]}:formant=shifted{FX.get(who, '')}", "-f", "f32le", "-"], capture_output=True, check=True); x = np.frombuffer(r.stdout, np.float32).copy()
    return x * 0.09 / (np.sqrt(np.mean(x ** 2)) + 1e-9)
T = 0; i = 0; lines = []; shots = []; put = []
for n, sc in enumerate(dlg["scenes"]):
    s0 = T; T += LEAD[n]
    for j, l in enumerate(sc):
        if j: T += GAP
        x = clip(i, l[0], l[1]); d = len(x) / SR; h = SR // FPS; e = np.array([np.sqrt(np.mean(x[a:a + h] ** 2)) for a in range(0, len(x), h)]); pk = np.percentile(e, 92) + 1e-6
        lines.append(dict(who=l[0], text=l[1], t0=round(T, 3), t1=round(T + d, 3), env=[round(float(min(1, v / pk)), 2) for v in e] if have else [abs(np.sin(k)) for k in range(len(e))])); put.append((T, x)); T += d; i += 1
    T += TAIL[n]; shots.append(dict(t0=round(s0, 3), t1=round(T, 3)))
strip = lambda s: re.sub("[\u064B-\u0652\u0670…]", "", s).strip(" ،,")
caps = []
for l in lines:
    w = l["text"].replace("…", "… ").split(); ch = []; cur = []
    for k, q in enumerate(w):
        cur.append(q)
        if len(cur) == 3 or q[-1] in "،,…!؟?." or (len(cur) == 2 and len(strip(" ".join(cur))) > 10 and len(w) - k - 1 != 1): ch.append(cur); cur = []
    if cur: ch.append(cur)
    P = '،,…!؟?.'
    for a, b in zip(ch, ch[1:]):  # لا كلمة وحيدة في آخر الجملة
        if len(b) == 1 and len(a) > 1 and a[-1][-1] not in P: b.insert(0, a.pop())
    for n in range(len(ch) - 2, -1, -1):
        if len(ch[n]) == 1 and ch[n][0][-1] not in P and len(ch[n + 1]) < 3: ch[n:n + 2] = [ch[n] + ch[n + 1]]
    x = [strip(" ".join(c)) for c in ch]; tot = sum(len(q) + 2 for q in x); t = l["t0"]; d = l["t1"] - l["t0"]
    for q in x: e = t + d * (len(q) + 2) / tot; caps.append(dict(who=l["who"], x=q, t0=round(t, 3), t1=round(e, 3))); t = e
    caps[-1]["t1"] = round(caps[-1]["t1"] + 0.2, 3)

out = dict(total=round(T, 3), shots=shots, lines=lines, caps=caps, tr=dlg['title'][0] == 'Z', title=round(lines[-1]["t1"] + 0.3, 3))
json.dump(out, open(f"{D}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if have:
    v = np.zeros(int(T * SR) + SR, np.float32)
    for a, x in put: v[int(a * SR):int(a * SR) + len(x)] += x
    v[:int(T * SR)].tofile(f"{D}/audio/voice.f32"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{D}/audio/voice.f32", f"{D}/audio/voice.wav"], check=True); os.remove(f"{D}/audio/voice.f32")
print("total", T, [(s["t0"], s["t1"]) for s in shots]); print([c["x"] for c in caps])
