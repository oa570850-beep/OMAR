"""fit.py مجلد_التسجيلات [مشروع...] : يضع الأصوات الجديدة في مواضع الجمل الأصلية، ويحدّث حركة الفم (env) فقط في timeline.json، ويكتب voice.wav وقائمة الإطارات المطلوب تصييرها"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, librosa
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); from vt import warp
SR = 48000; h = 2000; C = json.load(open(D + "/cast.json")); I = sys.argv[1]; P = sys.argv[2:] or list(C); PITCH = json.load(open(D + "/line_pitch.json")) if os.path.exists(D + "/line_pitch.json") else {}
def squeeze(x, sr, keep=.3):
    n = int(.01 * sr); e = np.array([np.sqrt(np.mean(x[a:a + n] ** 2)) for a in range(0, len(x), n)]); q = e < .06 * np.percentile(e, 95); o = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        s = x[i * n:j * n]; k = int(keep / 2 * sr)
        if q[i] and i and j < len(q) and len(s) > 2 * k: a, b = s[:k].copy(), s[-k:].copy(); a[-n:] *= np.linspace(1, 0, n); b[:n] *= np.linspace(0, 1, n); s = np.concatenate([a, b])
        elif q[i] and (i == 0 or j == len(q)): s = s[-int(.04 * sr):] if i == 0 else s[:int(.08 * sr)]
        o.append(s); i = j
    return np.concatenate(o)
for p in P:
    R = f"{D}/../{p}"; T = json.load(open(R + "/timeline.json")); L = T["lines"]; V, s0 = sf.read(R + "/audio/voice.wav", dtype="float32"); assert s0 == SR; V = V.copy(); fr = set()
    for i, l in enumerate(L):
        if l["who"] not in C[p]: continue
        ref, pit, fo, *fx = C[p][l["who"]]; x, sr = sf.read(f"{I}/{p}/{i:02d}.wav"); x = squeeze(x, sr); d0 = l["t1"] - l["t0"]; nx = L[i + 1]["t0"] if i + 1 < len(L) else T["total"]; room = min(nx - l["t0"] - .12, d0 + .25)
        pit, fo = PITCH.get(f"{p}:{i}", [pit, fo])
        if (pit, fo) != (1, 1): x = warp(x, sr, pit, fo, 1.08)
        r = len(x) / sr / d0; tempo = float(np.clip(r, .88, 1.0)) if r < 1 else max(1.0, len(x) / sr / room)
        af = ",".join(([f"rubberband=tempo={tempo:.4f}"] if abs(tempo - 1) > .01 else []) + fx + ["highpass=f=70", "anull"]); x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
        x = x[:int((nx - l["t0"]) * SR)]; x *= .09 / (np.sqrt(np.mean(x ** 2)) + 1e-9); x[-480:] *= np.linspace(1, 0, 480)
        a = int(l["t0"] * SR); V[a:int(min(nx, l["t1"] + .15) * SR)] = 0; V[a:a + len(x)] += x; e = np.array([np.sqrt(np.mean(x[k:k + h] ** 2)) for k in range(0, len(x), h)]); pk = np.percentile(e, 92) + 1e-6; old = len(l["env"]); l["env"] = [round(float(min(1, v / pk)), 2) for v in e]; l["env"] += [0] * (old - len(l["env"]))
        fr |= set(range(int(l["t0"] * 24) - 3, int(max(l["t1"], l["t0"] + len(x) / SR) * 24) + 5))
        if tempo > 1.12 or len(x) / SR / d0 < .8: print("!", p, i, l["who"], "tempo", round(tempo, 2), "fill", round(len(x) / SR / d0, 2))
    json.dump(T, open(R + "/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); sf.write(R + "/audio/voice.wav", V, SR); n = int(T["total"] * 24); fr = sorted(f for f in fr if 0 <= f < n); json.dump(fr, open(f"{I}/{p}.frames.json", "w")); print(p, "frames", len(fr), "of", n)
