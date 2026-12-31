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
TA = lambda i: L[i]["t0"]; TB = lambda i: L[i]["t1"]
def steps(a, b, n, g=.16): [put(lib("pop"), x, g, .35 + .3 * (i % 2)) or put(noise(.07, 80, 500) * np.linspace(1, 0, int(.07 * SR)), x, g * 1.6) for i, x in enumerate(np.arange(a, b, n))]
def glug(a, b, g=.12):  # صوت انسكاب الشراب
    for x in np.arange(a, b, .17): put(slide(R.uniform(170, 240), R.uniform(330, 460), .13), x + R.uniform(0, .04), g)
def siren(a, b, g):
    t = tt(b - a); f = 720 + 260 * np.sin(2 * np.pi * 1.1 * t); y = np.sin(2 * np.pi * np.cumsum(f) / SR); y = y + .3 * np.sign(y); e = np.minimum(1, np.minimum(t / .2, (b - a - t) / .5)); put(y * e, a, g)
bed("amb_wind", S[1]["t0"], S[2]["t1"], .12); bed("amb_night", S[2]["t0"], S[2]["t1"], .07); bed("amb_wind", S[7]["t0"], S[7]["t1"], .08)
steps(.05, S[0]["t1"], .24); put(boing(), .12, .12); [put(lib("pop"), x, .1, .3) for x in np.arange(.5, S[0]["t1"], .5)]
s = S[1]; c = TA(1) + (TB(1) - TA(1)) * .5; put(lib("whoosh"), c - .15, .2); put(lib("sparkle"), c + .15, .16)
s = S[2]; put(lib("whoosh"), s["t0"] + .05, .16, .3); put(boing(.25), s["t0"] + .35, .1); put(slide(420, 260, .35), TA(3) - .2, .08, .7); put(bell(1568), TA(4) + .05, .12, .7); put(bell(2093), TA(4) + .15, .1, .7); glug(TA(4) + (TB(4) - TA(4)) * .5, TB(4) + .3, .08)
s = S[3]; glug(s["t0"], s["t1"], .06); bed("crumple", s["t0"], s["t1"], .035); put(noise(.25, 900, 3500) * np.hanning(int(.25 * SR)), s["t0"] + .45, .07); put(lib("creak"), TA(6) - .6, .14, .8); steps(TA(6) - .55, TA(6), .2, .12); put(boing(.25), TA(6), .12, .4)
s = S[4]; bed("truck", s["t0"], s["t1"], .2); [put(lib("scroll"), x, .05) for x in np.arange(s["t0"] + .5, s["t1"] - .7, .45)]; put(bell(1319), s["t1"] - .68, .13); put(bell(1760), s["t1"] - .58, .12)
s = S[5]; e1 = TB(8); a9 = TA(9); put(lib("paper"), s["t0"] + .1, .16, .35); [(put(slide(260, 620, .3), e1 + d, .1), put(lib("impact"), e1 + d + .38, .12)) for d in (.12, .62, 1.12)]
for i, x in enumerate(np.arange(a9 - .3, s["t1"], .37)): put(bell(196 + 20 * (i % 2), .5) + .6 * bell(311, .5), x, .1, .4 + .2 * (i % 2))  # رنين برميل فارغ يتأرجح
put(slide(300, 900, .3), a9 - .35, .12)
s = S[6]; put(lib("lever", .6), s["t0"], .2); [put(slide(900 + 300 * (i % 3), 1700, .06), x, .1) for i, x in enumerate(np.arange(s["t0"] + .5, s["t1"], .29))]; put(lib("stinger", 1.6), TB(10) - .05, .16)
s = S[7]; siren(s["t0"], TA(12) + .1, .035); put(lib("car_door"), s["t0"] + .1, .25, .35); put(lib("cuffs"), TA(12) - .35, .22); put(boing(), TB(12) + .1, .15)
s = S[8]; put(lib("gate"), s["t0"] + .02, .3); put(lib("impact"), s["t0"] + .35, .28); f = TA(13) + (TB(13) - TA(13)) * .5
for i in range(22): put(bell(R.uniform(2300, 3300), .35), f + .66 + i * .11, .045, .7)
s = S[9]; put(lib("tada"), s["t0"], .14); a = TA(14) + (TB(14) - TA(14)) * .52; put(lib("pop"), a, .35); put(lib("lever", .3), a + 1.06, .25); put(lib("sparkle"), a + 1.12, .28)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .5 * np.clip(e / .03, 0, 1)
m = out * duck[:, None] + v[:, None] * 1.25; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
