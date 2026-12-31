"""المؤثرات الصوتية (بلا موسيقى) ومزجها مع الأصوات: audio/mix.wav"""
import json, os, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LIB = D + "/../daily-common/sfx_lib/"; SR = 48000
T = json.load(open(D + "/timeline.json", encoding="utf-8")); N = int(T["total"] * SR); S = T["shots"]; L = T["lines"]; R = np.random.default_rng(4)
out = np.zeros((N, 2), np.float32)
def load(p): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def lib(n, d=None):
    x = load(LIB + n + ".ogg"); x /= np.abs(x).max() + 1e-6
    if d: x = np.tile(x, int(d * SR / len(x)) + 1)[:int(d * SR)] if d * SR > len(x) else x[:int(d * SR)]
    f = min(len(x) // 4, int(.04 * SR)); x[-f:] *= np.linspace(1, 0, f); return x
def put(x, t, g=1., pan=.5):
    i = int(max(0, t) * SR); x = x[:max(0, N - i)]; out[i:i + len(x), 0] += x * g * np.sqrt(1 - pan) * 1.41; out[i:i + len(x), 1] += x * g * np.sqrt(pan) * 1.41
def bed(n, a, b, g):
    x = lib(n, b - a + .4); f = int(.4 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a - .1, g)
tt = lambda d: np.arange(int(d * SR)) / SR
def bell(f, d=1.1): t = tt(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 14)) * np.exp(-t * 4.2) * np.minimum(1, t / .003)
def noise(d, lo, hi): n = int(d * SR); F = np.fft.rfft(R.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / np.abs(x).max()
def slide(a, b, d): t = tt(d); f = a * (b / a) ** (t / d); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** .6
def boing(d=.35): t = tt(d); return np.sin(2 * np.pi * (190 * t + 260 * t * t + 6 * np.sin(2 * np.pi * 17 * t) / 17)) * np.exp(-t * 7)
bed("amb_night", 0, S[0]["t1"], .16); bed("amb_night", S[4]["t0"], S[5]["t1"], .13); bed("amb_night", S[7]["t0"], T["total"], .1)
for n in (1, 2, 3, 6): bed("amb_wind", S[n]["t0"], S[n]["t1"], .1)
off = T["off"]  # انطفاء القمر: طنين كهرباء يتقطّع ثم يهبط
t = tt(.5); put(np.sign(np.sin(2 * np.pi * 100 * t)) * (np.sin(2 * np.pi * 13 * t) > 0) * noise(.5, 200, 5000), off, .16); put(slide(420, 45, .8), off + .42, .3); put(lib("pop"), off + .45, .4)
s = S[1]; put(noise(s["t1"] - s["t0"], 3500, 9000) * .5, s["t0"], .035, .7); put(boing(), L[2]["t0"] - .2, .22); put(lib("glass_clink"), L[2]["t0"] - .28, .2, .7)
s = S[2]; put(slide(1500, 520, .75), s["t0"] + .05, .1, .7); [put(bell(f), s["t0"] + .6 + i * .07, .06, .7) for i, f in enumerate((1568, 2093, 2637))]; put(slide(500, 210, .5), L[4]["t1"] - .3, .1, .3)
s = S[3]; put(slide(620, 300, .7), s["t0"] + .35, .07); put(boing(), L[5]["t1"] - .75, .13)
s = S[4]; put(lib("whoosh"), L[6]["t0"] + .45, .22); put(lib("creak"), L[6]["t0"] + .7, .06, .7); put(lib("sparkle"), L[6]["t1"] - .05, .28); put(slide(500, 1700, .9), L[6]["t1"] - .1, .05)
s = S[5]; d = s["t1"] - s["t0"]; NW = 110; sc = (1047, 1175, 1319, 1568, 1760, 2093, 2349, 2637)
for i in range(0, NW): # نقرة وجرس صغير لكل نافذة تضيء
    a = s["t0"] + .3 + (d * .84 - .3) * (i / NW) ** .4
    if i < 8 or i % 5 == 0: put(lib("pop"), a, .3 if i < 6 else .12, R.uniform(.25, .75)); put(bell(sc[R.integers(8)]), a, .09 if i < 6 else .035, R.uniform(.2, .8))
put(noise(d, 300, 1800) * np.linspace(0, 1, int(d * SR)) ** 2, s["t0"], .06)
s = S[6]; on = T["on"]; r = noise(on - s["t0"], 250, 3000); put(r * np.linspace(0, 1, len(r)) ** 2.2, s["t0"], .22); put(slide(160, 900, on - s["t0"]) * np.linspace(0, 1, len(tt(on - s["t0"]))) ** 2, s["t0"], .1)
for a in np.arange(s["t0"], on, .11): put(bell(sc[R.integers(8)], .7), a, .035, R.uniform(.1, .9))
put(lib("lever", .6), on - .12, .3); put(lib("impact"), on, .3); put(lib("sparkle"), on + .05, .4); [put(bell(f, 2.2), on + .02, .09) for f in (523, 784, 1047, 1568)]; [put(boing(.2), on + .62 + i * .604, .06) for i in range(4)]
c = T["caps"][-1]["t0"]; put(slide(400, 1300, 1.5), c - .1, .05, .6); put(lib("sparkle"), c + 1.35, .3, .6); put(bell(1568, 2.4), c + 1.4, .1, .6); put(bell(1047, 2.4), T["title"], .08); put(bell(784, 2.6), T["title"] + .1, .07)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .5 * np.clip(e / .03, 0, 1)
m = out * duck[:, None] + v[:, None] * 1.25; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
