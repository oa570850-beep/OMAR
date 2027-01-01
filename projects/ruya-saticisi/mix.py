"""المؤثرات الصوتية (بلا موسيقى) ومزجها مع الأصوات: audio/mix.wav"""
import json, os, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LIB = D + "/../daily-common/sfx_lib/"; SR = 48000
T = json.load(open(D + "/timeline.json", encoding="utf-8")); N = int(T["total"] * SR); L = T["lines"]; R = np.random.default_rng(4)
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
def drone(a, b, g=.06, f0=46): # همس الظلّ: طنين منخفض ونَفَس
    d = b - a; t = tt(d); x = (np.sin(2 * np.pi * f0 * t) + .6 * np.sin(2 * np.pi * f0 * 1.06 * t)) * .5 + .35 * noise(d, 250, 900)[:len(t)] * (.5 + .5 * np.sin(2 * np.pi * .45 * t)); f = int(min(.5, d / 3) * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a, g)
def rise(a, b, g): d = b - a; put(noise(d, 200, 2500) * np.linspace(0, 1, int(d * SR)) ** 2, a, g); put(slide(90, 420, d) * np.linspace(0, 1, len(tt(d))) ** 2, a, g * .7)
t0 = lambda i: L[i]["t0"]; t1 = lambda i: L[i]["t1"]; mid = lambda i, k: t0(i) + (t1(i) - t0(i)) * k; C = [c["t0"] for c in T["chapters"]] + [T["total"]]
def chord(a, fs, g, st=.12, d=2.): [put(bell(f, d), a + i * st, g, .35 + .1 * (i % 4)) for i, f in enumerate(fs)]
def feet(a, b, st, g): [put(lib("steps_wood", .25), q, g, .44 + .12 * (i % 2)) for i, q in enumerate(np.arange(a, b, st))]
def twinkle(a, b, g, seed, notes=(1047, 1175, 1319, 1568, 1760, 2093), rate=.9): # نغمات متفرقة لأجواء الحلم
    r = np.random.default_rng(seed); q = a
    while q < b: put(bell(float(r.choice(notes)), 1.6), q, g, float(r.uniform(.2, .8))); q += float(r.uniform(.5, 1.6)) * rate
def day(a, b, g=1): bed("amb_birds", a, b, .09 * g)
def shopbed(a, b): bed("hushed_crowd", a, b, .035); twinkle(a, b, .014, int(a)); [put(lib("glass_clink"), q, .05, .2 + .6 * (i % 2)) for i, q in enumerate(np.arange(a + 2, b, 5.3))]
def pad(a, b, fs, g): # هواء دافئ خافت تحت المشهد
    d = b - a; t = tt(d); x = sum(np.sin(2 * np.pi * f * t + i) * (.7 + .3 * np.sin(2 * np.pi * (.13 + .05 * i) * t)) for i, f in enumerate(fs)) / len(fs); f = int(min(.8, d / 3) * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x, a, g)
def bubble(a, g=.1): [put(slide(300 + 90 * i, 700 + 130 * i, .12), a + i * .11, g, .4 + .1 * (i % 3)) for i in range(5)]
def whale(a, g=.14): put(slide(95, 190, 1.1), a, g); put(slide(190, 110, 1.3), a + .9, g * .8)
# المقدمة
shopbed(0, C[1] - .6); put(lib("whoosh"), t0(1) - .6, .18); drone(t0(1), C[1] - .4, .09); rise(mid(1, .4), t1(1), .08); chord(t1(1) + .0, (523, 659, 784, 1047), .05)
# ١
day(C[1], C[2] - .1, 1.2); bed("hushed_crowd", C[1], t0(3) - .3, .07); put(lib("cheer", 1.6), C[1] + .2, .05); [put(boing(.2), q, .035) for q in np.arange(C[1] + .6, t0(3) - .6, 1.26)]; feet(t0(3) - .25, t0(3) + .1, .17, .2); [put(lib("crumple", .25), q, .1) for q in (t0(3) + .5, t0(3) + 1.2)]
put(bell(440, 1.6), t1(4) - .2, .04); put(lib("whoosh"), t0(5) - .3, .12); feet(t0(5) + .4, t1(5), .36, .14); put(lib("crumple", .5), t0(7) - .55, .16); put(lib("glass_clink"), t0(7) + .2, .2); chord(t0(7) + .25, (1319, 1568, 2093), .035); put(lib("pop"), mid(8, .5), .22); put(lib("sparkle"), mid(8, .5), .12)
drone(t0(9), t1(9) + .1, .07); put(slide(500, 140, 1.4), mid(9, .3), .04); bed("amb_night", mid(9, .5), C[2], .1); put(boing(.25), mid(10, .55), .06); put(lib("sparkle"), mid(11, .5), .1)
# ٢: دقات منتصف الليل
bed("amb_night", C[2], t0(13) - .4, .16); po = mid(12, .62); [put(bell(262, 2.4) + .5 * bell(131, 2.4), po - 2.64 + i * .22, .05 + .006 * i, .5) for i in range(12)]; put(lib("impact"), po, .22); put(boing(.45), po, .1); put(lib("sparkle"), po + .05, .25); chord(po + .1, (659, 784, 988, 1319), .05); feet(t1(12) + .4, t0(13) - .6, .3, .22); put(lib("creak", 1.1), t0(13) - 1.0, .16); [put(bell(f, .9), t0(13) - .55 + i * .1, .05) for i, f in enumerate((2093, 1760))]
shopbed(t0(13) - .4, C[3] - .6); put(lib("whoosh"), t0(13) - .2, .1); drone(t0(15) - .1, t1(15), .05); put(lib("sparkle"), t0(17) + .4, .14); bubble(mid(17, .53), .06); chord(mid(17, .53), (784, 988, 1175), .03); put(lib("heartbeat", 1.8), t0(18), .18); drone(mid(19, .45), t1(19) + .2, .09); put(lib("creak_horror", 1.3), t0(20) - .6, .07); drone(t0(20) - .5, t0(21), .09); put(lib("stinger"), t0(21) - .15, .1); put(lib("impact"), t0(21) - .1, .18); [put(lib("glass_clink"), t0(22) + i * .33, .07, .5) for i in range(6)]; drone(t0(22), t1(22) + .3, .07)
put(lib("pop"), t0(23) - .2, .14); rise(t1(23), C[3], .16); put(lib("sparkle"), t1(23), .3); chord(t1(23) + .2, (523, 587, 659, 784, 880, 1047, 1175, 1319), .04, .2)
# ٣
bed("amb_wind", C[3], C[4], .07); pad(C[3], C[4], (196, 247, 294, 392), .022); twinkle(C[3] + .5, C[4] - 1, .02, 5); put(lib("whoosh"), C[3], .16); [bubble(q, .035) for q in (t0(24) + 2, t0(25) + 1.3, t0(29) + 1, t0(31) + 2)]; [put(boing(.18), q, .03) for q in np.arange(t0(25), t1(25), .63)]
x = noise(1.9, 30, 140); put(x * np.sin(np.linspace(0, np.pi, len(x))), t0(26) - 1.7, .24); put(lib("whoosh"), t0(26) - 1.1, .22); [whale(q, g) for q, g in ((t0(26) - 1.0, .16), (t1(28) + .1, .05), (t1(32) + .25, .13), (t0(34) - .9, .1))]; put(bell(392, 1.8), mid(31, .4), .04); put(lib("heartbeat", 1.6), mid(31, .4), .16); chord(mid(32, .6), (659, 784, 988), .035); put(lib("whoosh"), t0(33) - 1.4, .25); put(lib("whoosh"), t0(34) - .8, .18); put(lib("sparkle"), t0(34) - .2, .2); rise(t1(34), C[4], .1)
# ٤
day(C[4], t0(49) - .6, .7); twinkle(C[4] + .4, t0(41), .022, 9, (784, 880, 988, 1175, 1319)); twinkle(t0(41), t0(49) - 1, .014, 12, (784, 880, 988, 1175)); put(lib("tada"), C[4] + .1, .1); [put(tick(i % 2), q, .05, .2 + .6 * ((q - C[4]) % 16) / 16) for i, q in enumerate(np.arange(C[4] + 1, t0(41), .3))]
put(lib("impact"), t0(36) + .05, .25); put(boing(.3), t0(36) + .05, .07); [put(slide(600 + 170 * i, 500 + 190 * i, .07), t0(36) - .05 + .0 + i * .09, .03) for i in range(3)]; [put(lib("latch", .2), t0(38) - .7 + i * .2, .12) for i in range(3)]; put(bell(1175, .8), mid(38, .55), .05); [put(slide(500, 900, .09), t0(40) + .5 + i * .14, .04) for i in range(4)]
put(lib("whoosh"), t0(41) - 1, .15); put(lib("tada"), t0(41) - .75, .16); put(lib("cheer", 2), t0(41) - .5, .05); put(bell(330, 2), t1(43), .045); drone(t0(44) - .2, t1(44) + .2, .07); put(bell(294, 2), t0(45) - .1, .045); put(lib("heartbeat", 2.4), t0(46) + .6, .18); put(lib("pop"), mid(47, .5), .2); chord(mid(47, .52), (784, 988, 1175, 1568), .035); put(lib("sparkle"), mid(48, .15), .12); put(slide(300, 620, .35), mid(48, .28), .07); put(lib("glass_clink"), mid(48, .32), .1); put(lib("sparkle"), mid(48, .5), .25); chord(mid(48, .5), (523, 659, 784, 1047), .05)
rise(t0(49) - .9, t0(49), .12); drone(t0(49) - .8, C[5], .12); put(slide(600, 90, 1.5), t0(49) - .8, .08); put(lib("alarm_bell", 1.5), t0(49), .035)
# ٥
drone(C[5], t0(54), .11); bed("amb_wind", C[5], C[6], .08); [put(lib("impact"), q, g, p) for q, g, p in ((C[5] + .1, .2, .3), (C[5] + 1.5, .12, .7), (t0(51) + .7, .12, .35), (t0(51) + 1.7, .14, .65))]; feet(t0(51) - .4, t0(52) - 1.0, .24, .24); put(lib("heartbeat", 3), t0(52) - .9, .3); put(lib("crumple", .25), mid(52, .7), .1); put(bell(262, 2.4), mid(52, .75), .07); put(bell(247, 2), t0(53) - .1, .035); chord(mid(54, .5), (392, 494, 587, 784), .045); pad(mid(54, .4), t1(54) + .6, (196, 247, 294), .03)
drone(t0(55) - .7, C[6] - .5, .12, 40); put(lib("stinger"), t0(55) - .5, .07); put(lib("heartbeat", 2.5), t0(56) - .1, .28); put(lib("creak_horror", 1.4), mid(58, .72), .2); rise(mid(58, .7), C[6], .14)
# ٦
pad(C[6], t0(71) - .9, (165, 196, 247, 330), .03); bed("amb_night", C[6], t0(71) - .5, .05); twinkle(C[6] + .5, t0(71) - 1, .017, 21, (880, 988, 1175, 1319, 1760)); chord(C[6] + .1, (1319, 1175, 988, 784), .04, .25); put(lib("crumple", .4), t0(60) + .8, .1); put(lib("pop"), t0(61), .1); put(lib("whoosh"), mid(63, .45), .2); chord(mid(63, .5), (440, 523, 622), .03); drone(mid(63, .5), t1(65) + .1, .06); feet(t0(65) - .8, t0(65) - .1, .3, .12); put(lib("heartbeat", 2), t0(64) + .4, .18); put(bell(330, 2.2), t0(67) - .1, .045); [put(boing(.18), q, .045) for q in (t0(68) + .4, t0(68) + .85)]; chord(mid(69, .45), (523, 659, 784, 988, 1175), .05); put(lib("sparkle"), mid(69, .45), .22); put(lib("glass_clink"), t0(70) + 1, .1)
op = mid(71, .3); rise(t0(71) - .8, op, .1); put(lib("pop"), op, .4); put(lib("sparkle"), op + .03, .35); a = mid(71, .62); rise(op + .4, a, .12); put(lib("impact"), a, .16); chord(a, (523, 659, 784, 1047, 1319, 1568), .065, .1, 2.6); day(a, C[7] - .2, 1.4); put(lib("whoosh"), t1(71) + .5, .18); put(lib("sparkle"), t1(71) + .6, .3)
# ٧
day(C[7] - .2, t0(81) - .9, 1.2); chord(C[7] + .2, (784, 988, 1175), .035); put(lib("crumple", .4), t0(72) - .7, .16); put(boing(.25), t0(72) - .65, .06); feet(t0(73) - .3, t0(73) + .5, .17, .16); put(lib("crumple", .3), t0(73) + .6, .08); put(bell(1047, 1.8), mid(75, .6), .05); put(lib("sparkle"), mid(75, .7), .12)
bed("hushed_crowd", t0(76) - .7, t0(81) - .9, .06); put(bell(523, 1.8), t1(76), .035); feet(t0(77), t0(77) + 2.9, .35, .16); put(lib("pop"), t0(78) - .1, .14); [put(boing(.18), q, .035) for q in np.arange(t0(79), t1(79), .52)]; put(lib("pop"), mid(80, .5), .2); put(lib("tada"), mid(80, .62), .13); put(lib("sparkle"), mid(80, .6), .2)
bed("amb_night", t0(81) - .9, C[8], .13); put(lib("whoosh"), t0(81) - .9, .12); [put(lib("pop"), t0(81) - .6 + i * .13, .09, .15 + .045 * i) for i in range(16)]; twinkle(t0(81), C[8] - 1.5, .024, 33); whale(t0(81) + 1.6, .09); whale(t1(82) + .4, .12); pad(t0(81), C[8], (196, 247, 294, 392), .025); put(lib("pop"), mid(82, .62), .3); chord(t1(82) + .3, (523, 659, 784, 1047, 1319), .06, .13, 2.6)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
e = np.convolve(np.abs(v), np.ones(9600) / 9600, "same"); duck = 1 - .5 * np.clip(e / .03, 0, 1)
m = out * duck[:, None] + v[:, None] * 1.25; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
