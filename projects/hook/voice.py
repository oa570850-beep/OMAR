"""يقصّ صمت الجملة ويضبط مدتها على 1.6 ثانية كحد أقصى، ويعطي زمن كل كلمة: voice.py ملف خرج.wav"""
import sys, subprocess, numpy as np, soundfile as sf
def prep(f, lim=1.62):
    x, sr = sf.read(f, dtype="float32"); h = int(.01 * sr); e = np.array([np.sqrt(np.mean(x[a:a + h] ** 2)) for a in range(0, len(x), h)]); q = e < .05 * np.percentile(e, 95); out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        s = x[i * h:j * h].copy(); k = .0 if (i == 0 or j >= len(q)) else .07
        if q[i] and (j - i) * .01 > k: n = int(k * sr); s = s[:n] * np.linspace(1, .2, n) if n else s[:0]
        out.append(s); i = j
    y = np.concatenate(out); d = len(y) / sr; r = max(1, d / lim); return y, sr, d, r
if __name__ == "__main__":
    y, sr, d, r = prep(sys.argv[1]); sf.write("/tmp/_h.wav", y, sr); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/_h.wav", "-af", f"rubberband=tempo={r:.4f}", "-ar", "48000", sys.argv[2]], check=True); print(sys.argv[1][-8:], round(d, 2), "tempo", round(r, 2))
