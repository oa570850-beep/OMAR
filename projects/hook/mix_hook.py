"""صوت الافتتاحيات: صعود، ضربة عند كل قطع، وجملة منطوقة → work/مشروع.wav (ثانيتان)"""
import json, os, re, subprocess, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); SR = 48000; N = 2 * SR; LIB = D + "/../daily-common/sfx_lib/"; R = np.random.default_rng(3)
def load(p, ch=1): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ar", str(SR), "-ac", str(ch), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
for P, C in json.load(open(D + "/hooks.json", encoding="utf-8")).items():
    if sys.argv[1:] and P not in sys.argv[1:]: continue
    o = np.zeros((N, 2)); tt = lambda d: np.arange(int(d * SR)) / SR
    def put(x, t, g, pan=.5):
        i = max(0, int(t * SR)); x = x[:max(0, N - i)]; o[i:i + len(x), 0] += x * g * np.sqrt(1 - pan) * 1.41; o[i:i + len(x), 1] += x * g * np.sqrt(pan) * 1.41
    def lib(n): x = load(LIB + n + ".ogg"); return x / (np.abs(x).max() + 1e-6)
    def noise(d, lo, hi): n = int(d * SR); F = np.fft.rfft(R.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / np.abs(x).max()
    def boom(): t = tt(.9); return np.sin(2 * np.pi * (46 * t + 34 * (1 - np.exp(-t * 16)) / 16)) * np.exp(-t * 5)
    def rise(d): t = tt(d); return noise(d, 400, 6000)[:len(t)] * (t / d) ** 2.5
    cuts = [c[0] for c in C["cuts"]]; t = tt(2); put((np.sin(2 * np.pi * 41 * t) + .5 * np.sin(2 * np.pi * 61.5 * t)) * np.minimum(1, t * 8), 0, .07)
    for k, c in enumerate(cuts): put(boom(), c, .5 if k else .42); put(lib("impact"), c, .2); put(noise(.14, 1500, 9000) * np.linspace(1, 0, int(.14 * SR)) ** 2, c, .08); k and put(lib("whoosh")[:int(.5 * SR)], c - .16, .22, .3 + .4 * (k % 2))
    put(rise(.5), 1.5, .2); put(lib("whoosh"), 1.68, .25)
    for n, t, g in C.get("sfx", []): x = lib(n); put(x[:int(1.3 * SR)] * np.minimum(1, np.linspace(6, 0, min(len(x), int(1.3 * SR)))), t, g)
    v = load(os.environ.get("VOICE") or f"{D}/voice/{P}.wav"); v *= .13 / np.sqrt(np.mean(v ** 2)); V = np.zeros(N); a = int(.12 * SR); v = v[:N - a]; V[a:a + len(v)] = v; e = np.convolve(np.abs(V), np.ones(4800) / 4800, "same"); m = o * (1 - .68 * np.clip(e / .04, 0, 1))[:, None] + V[:, None] * 1.15; m[:200] *= np.linspace(0, 1, 200)[:, None]
    f = os.environ.get("OUTW") or f"{D}/work/{P}"; m.astype(np.float32).tofile(f + ".f32"); I = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", f + ".f32"]; r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *I, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; L = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *I, "-af", f"volume={-14.3 - L:.2f}dB,alimiter=limit=0.84:level=false", f + ".wav"], check=True); os.remove(f + ".f32"); print(P, "LUFS", L)
