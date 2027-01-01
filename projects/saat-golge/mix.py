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
def tick(hi=1): n = int(.03 * SR); x = R.standard_normal(n) * np.exp(-np.arange(n) / (.0035 * SR)); t = np.arange(n) / SR; return x * .4 + np.sin(2 * np.pi * (2600 if hi else 1900) * t) * np.exp(-t * 220)
def tap(): t = tt(.25); return np.sin(2 * np.pi * 95 * t) * np.exp(-t * 26) + .5 * noise(.25, 700, 5000) * np.exp(-t * 90)
def ticks(a, b, g, st=.5):
    for i, q in enumerate(np.arange(a, b, st)): put(tick(i % 2), q, g, .45 + .1 * (i % 2))
def steps(a, b, g0, g1): # عصا الغريب على الحجر
    for q in np.arange(a, b, np.pi / 5.2): k = (q - a) / max(.1, b - a); put(tap(), q, g0 + (g1 - g0) * k, .55)
def street(a, b, g=1): bed("amb_birds", a, b, .13 * g); bed("hushed_crowd", a, b, .1 * g)
def frozen(a, b): # صمت الزمن المتجمد: ريح خافتة وطنين منخفض
    bed("amb_wind", a, b, .07); t = tt(b - a); x = (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 82.6 * t)) * (.7 + .3 * np.sin(2 * np.pi * .3 * t)); f = int(.4 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a, .035)
def stop(a): put(slide(1400, 60, .7), a, .22); put(lib("lever", .5), a - .05, .35); put(lib("impact"), a + .02, .22); put(noise(.8, 400, 6000) * np.linspace(1, 0, int(.8 * SR)) ** 2, a, .12)
RR = S[9]["t1"] - .4; FP = S[4]["t0"] + .75; Z = L[21]["t0"] - .35; E = T["total"]; mid = lambda i, k: L[i]["t0"] + (L[i]["t1"] - L[i]["t0"]) * k
def drone(a, b, g=.06, f0=46): # همس الظلّ: طنين منخفض ونَفَس
    d = b - a; t = tt(d); x = (np.sin(2 * np.pi * f0 * t) + .6 * np.sin(2 * np.pi * f0 * 1.06 * t)) * .5 + .35 * noise(d, 250, 900)[:len(t)] * (.5 + .5 * np.sin(2 * np.pi * .45 * t)); f = int(min(.5, d / 3) * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a, g)
def rise(a, b, g): d = b - a; put(noise(d, 200, 2500) * np.linspace(0, 1, int(d * SR)) ** 2, a, g); put(slide(90, 420, d) * np.linspace(0, 1, len(tt(d))) ** 2, a, g * .7)
frozen(0, S[4]["t0"]); frozen(FP, RR)
c = mid(0, .43); ticks(.3, S[1]["t1"], .07); put(lib("heartbeat", 3), .1, .35); rise(c - .8, c, .14); put(lib("impact"), c, .3); drone(c, S[1]["t1"], .09); put(lib("creak_horror", 1.5), c + .5, .09, .6)
put(bell(880, 1.6), L[2]["t0"] - .1, .04); put(slide(300, 120, .8), L[2]["t0"] - .1, .07)
for q in np.arange(S[2]["t0"] + .2, L[4]["t0"] - .2, .449): put(tap(), q, .16, .35)
put(lib("heartbeat", 2.2), L[4]["t0"], .3)
drone(S[3]["t0"], mid(5, .45), .08); c = mid(5, .45); put(lib("whoosh"), c - .15, .25); put(slide(420, 150, .9), c, .09); put(boing(.25), L[6]["t0"] - .1, .05)
street(S[4]["t0"], FP, 1.2); ticks(S[4]["t0"], FP, .11); stop(FP); rise(FP + .35, FP + 1.7, .13); drone(FP + .6, S[4]["t1"], .09)
c = mid(8, .42); drone(S[5]["t0"], S[5]["t1"], .1); put(lib("whoosh"), c, .28, .6); ticks(c, L[8]["t1"], .16, .2); rise(c + .2, L[8]["t1"], .16); put(lib("lever", .5), L[8]["t1"] - .03, .4); put(lib("impact"), L[8]["t1"] + .03, .32); put(slide(900, 70, .8), L[8]["t1"], .18)
c = mid(9, .36)
for i, q in enumerate(np.arange(S[6]["t0"] + .05, c, np.pi / 9 / 1.35)): put(tap(), q, .3, .42 + .12 * (i % 2))
rise(S[6]["t0"], c, .15); put(lib("heartbeat", 3.2), c, .42); rise(c + .7, c + 1.15, .12); put(lib("impact"), c + 1.1, .2); put(lib("stinger"), c + 1.05, .12); drone(c + .8, S[6]["t1"], .1)
a, b = L[10]["t0"] - .2, S[7]["t1"]; R2 = np.random.default_rng(8)
for q in np.arange(a, b, .13): put(bell(float(R2.choice([784, 880, 988, 1175, 1319, 1568])) * (1 - .35 * (q - a) / (b - a)), .7), q, .018, .3 + .4 * (q - a) / (b - a))
drone(a, b, .08); put(slide(700, 160, b - a), a, .05)
[put(bell(f, 1.3), L[13]["t0"] - .5 + i * .6, .03, .45 + .1 * (i % 2)) for i, f in enumerate((1568, 1319, 1175, 1319, 988, 1175))]; put(bell(523, 2), L[12]["t0"] + .5, .04)
put(lib("whoosh"), L[14]["t0"] + .9, .12); h = L[15]["t1"] + .1; [put(bell(f, 2), h + i * .12, .05) for i, f in enumerate((523, 659, 784, 1047))]; q = RR - h; put(slide(160, 900, q) * np.linspace(0, 1, len(tt(q))) ** 2, h, .1); put(noise(q, 300, 3500) * np.linspace(0, 1, int(q * SR)) ** 2, h, .13)
put(lib("impact"), RR, .25); put(lib("sparkle"), RR + .03, .4); [put(bell(f, 2.2), RR, .08) for f in (523, 784, 1047, 1568)]
street(RR, Z, 1.3); ticks(RR + .5, Z, .07); put(slide(900, 260, 1.1), S[10]["t0"] + .4, .07); put(lib("pop"), S[10]["t0"] + 1.5, .35); [put(boing(.2), S[10]["t0"] + 2.1 + i * .628, .07) for i in range(3)]; [put(boing(.2), S[11]["t0"] + i * .571, .06) for i in range(5)]; put(lib("sparkle"), L[19]["t0"] - .2, .15)
c = mid(20, .45); put(slide(480, 170, .8), c - .05, .1); put(lib("heartbeat", 2.4), c, .32); put(bell(440, 2), L[20]["t1"] + .15, .05)
stop(Z); frozen(Z, E); rise(Z + .4, Z + 2.2, .2); x = noise(E - Z - .4, 28, 110); f = int(SR); x[:f] *= np.linspace(0, 1, f); put(x, Z + .4, .28); put(lib("impact"), Z + 2.15, .4); drone(Z + 1.8, E, .13, 38); put(lib("creak_horror", 2), Z + 2.3, .14); put(lib("pop"), T["title"] - 1.2, .35); put(bell(1047, 2.2), T["title"], .06); put(bell(784, 2.4), T["title"] + .1, .05)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .5 * np.clip(e / .03, 0, 1)
m = out * duck[:, None] + v[:, None] * 1.25; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
