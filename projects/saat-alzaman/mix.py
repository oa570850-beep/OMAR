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
L0, S0 = L, S; LM = [0, 1, 2, 3, 6, 7, 8, 9, 10, 16, 17, 18, 19, 21, 22]; SM = [0, 1, 2, 4, 5, 6, 9, 10, 11, 12, 13]; L = [L0[i] for i in LM]; S = [S0[i] for i in SM]  # أرقام النسخة القصيرة ← الطويلة
def tick(hi=1): n = int(.03 * SR); x = R.standard_normal(n) * np.exp(-np.arange(n) / (.0035 * SR)); t = np.arange(n) / SR; return x * .4 + np.sin(2 * np.pi * (2600 if hi else 1900) * t) * np.exp(-t * 220)
def tap(): t = tt(.25); return np.sin(2 * np.pi * 95 * t) * np.exp(-t * 26) + .5 * noise(.25, 700, 5000) * np.exp(-t * 90)
P = S[1]["t1"] - .45; RR = L[11]["t1"] + .3; Z = S[10]["t0"] - .35
def ticks(a, b, g, st=.5):
    for i, q in enumerate(np.arange(a, b, st)): put(tick(i % 2), q, g, .45 + .1 * (i % 2))
def steps(a, b, g0, g1): # عصا الغريب على الحجر
    for q in np.arange(a, b, np.pi / 5.2): k = (q - a) / max(.1, b - a); put(tap(), q, g0 + (g1 - g0) * k, .55)
def street(a, b, g=1): bed("amb_birds", a, b, .13 * g); bed("hushed_crowd", a, b, .1 * g)
def frozen(a, b): # صمت الزمن المتجمد: ريح خافتة وطنين منخفض
    bed("amb_wind", a, b, .07); t = tt(b - a); x = (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 82.6 * t)) * (.7 + .3 * np.sin(2 * np.pi * .3 * t)); f = int(.4 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a, .035)
def stop(a): put(slide(1400, 60, .7), a, .22); put(lib("lever", .5), a - .05, .35); put(lib("impact"), a + .02, .22); put(noise(.8, 400, 6000) * np.linspace(1, 0, int(.8 * SR)) ** 2, a, .12)
s = S[0]; frozen(0, s["t1"]); stop(.12); steps(1.0, s["t1"], .12, .32); put(lib("heartbeat", 2.4), s["t1"] - 2.3, .3); ticks(.5, s["t1"], .05)
s = S[1]; street(s["t0"], P); [put(bell(f), L[1]["t1"] - .4 + i * .07, .05, .6) for i, f in enumerate((1568, 2093, 2637))]; ticks(L[1]["t0"], P, .11)
[put(tick(0) * .6, q, .12, .4) for q in np.arange(L[1]["t0"] + .9, L[1]["t1"] - .5, .35)]; stop(P)
frozen(P, RR); s = S[2]; [put(boing(.22), s["t0"] + .1 + i * .52, .09) for i in range(4)]; put(lib("sparkle"), s["t0"] + .2, .2)
c = L[4]["t0"] + (L[4]["t1"] - L[4]["t0"]) * .36; steps(c - .4, S[3]["t1"], .16, .34); put(lib("heartbeat", 2.2), c, .28)
for q in np.arange(L[5]["t0"] + .7, L[6]["t0"] - .3, .483): put(lib("lever", .2), q, .22)
steps(S[4]["t0"], L[6]["t0"] - .3, .14, .26); steps(L[6]["t0"] - .3, S[4]["t1"], .34, .55); put(lib("heartbeat", 3), S[4]["t1"] - 2.9, .4)
s = S[5]; put(lib("whoosh"), s["t0"] + .25, .3); [put(bell(f, 1.6), s["t0"] + .6, .05) for f in (523, 659, 784)]; put(slide(500, 230, .7), L[8]["t0"] - .3, .05)
q = L0[4]; put(lib("pop"), q["t0"] + .55, .3, .3); put(slide(700, 1500, .5), q["t0"] + .6, .07, .3); put(boing(.3), L0[5]["t0"] + .5, .12, .7); [put(bell(f), L0[5]["t0"] + .55 + i * .08, .04, .7) for i, f in enumerate((1319, 1760, 2093))]
q = L0[12]; put(lib("sparkle"), q["t0"] - .1, .25); [put(bell(f, 1.8), q["t0"] + i * .16, .05) for i, f in enumerate((659, 784, 988, 1319))]; ticks(q["t0"], q["t1"], .07); put(slide(480, 220, .8), L0[13]["t0"] - .2, .06)
c = S0[8]["t0"]; put(lib("glass_clink"), c + .1, .4); [put(lib("glass_clink", .3), c + x, .22, .6) for x in (.8, 1.35, 1.75)]; b = RR - c; x = noise(b, 30, 160) * np.linspace(.4, 1, int(b * SR)); put(x, c, .16); ticks(c, RR, .13, .2); put(lib("heartbeat", 3), c + .3, .35); put(lib("glass_clink", .4), S[7]["t0"] + .1, .25)
put(slide(420, 900, .5), L0[20]["t0"] - .05, .06); put(bell(1568), L0[20]["t0"] + .1, .05)
s = S[6]; put(bell(1047), L[10]["t0"] - .1, .05); ticks(L[10]["t1"] - .8, L[10]["t1"] + .2, .06, .25)
s = S[7]; q = RR - L[11]["t0"] - .6; x = noise(q, 300, 3500) * np.linspace(0, 1, int(q * SR)) ** 2; put(x, RR - q, .2); put(slide(160, 900, q) * np.linspace(0, 1, len(tt(q))) ** 2, RR - q, .1); put(lib("whoosh"), L[11]["t0"] - .1, .16)
put(lib("impact"), RR, .28); put(lib("sparkle"), RR + .03, .4); [put(bell(f, 2.2), RR, .09) for f in (523, 784, 1047, 1568)]; put(slide(60, 1400, .7), RR, .12)
street(RR, Z, 1.3); ticks(RR + .3, Z, .08); put(lib("cheer", 3), RR + .4, .13); [put(boing(.2), S[8]["t0"] + i * .628, .06) for i in range(5)]
c = L[13]["t0"] + (L[13]["t1"] - L[13]["t0"]) * .52; put(slide(480, 180, .7), c - .1, .09); put(lib("heartbeat", 3), c, .32); stop(Z)
frozen(Z, T["total"]); c = L[14]["t0"] + .9; put(lib("creak_horror", 1.6), c + .2, .1, .7); ticks(Z + .4, T["total"] - .4, .08); steps(S[10]["t0"] + .2, L[14]["t0"] + 3.2, .1, .2); put(lib("pop"), T["title"] - 1.2, .35); put(bell(1047, 2.2), T["title"], .07); put(bell(784, 2.4), T["title"] + .1, .06)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .5 * np.clip(e / .03, 0, 1)
m = out * duck[:, None] + v[:, None] * 1.25; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
