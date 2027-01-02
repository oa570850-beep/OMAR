"""المؤثرات الصوتية (بلا موسيقى) ومزجها مع الأصوات: audio/mix.wav"""
import json, os, subprocess
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); LIB = D + "/../daily-common/sfx_lib/"; SR = 48000
T = json.load(open(D + "/timeline.json", encoding="utf-8")); N = int(T["total"] * SR); L = T["lines"]; R = np.random.default_rng(4); S = json.load(open(D + "/shots.json")); SA = {a: (b, c) for a, b, c in S}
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
a = lambda i: SA[i][0]; b = lambda i: SA[i][1]; P = mid
def crunch(t, g=.2): put(noise(.16, 900, 7000) * np.exp(-tt(.16) * 22), t, g, .5); put(tap(), t, g * .8)
def crack(t, g=.25): [crunch(t + d, g * (1 - .2 * i)) for i, d in enumerate((0, .05, .12))]
def boom(t, g=.5, d=1.1): x = tt(d); put(np.sin(2 * np.pi * (44 * x + 46 * (1 - np.exp(-x * 14)) / 14)) * np.exp(-x * 4.5), t, g); put(lib("impact"), t, g * .5); put(noise(.5, 60, 1500) * np.exp(-tt(.5) * 9), t, g * .3)
def rumble(s, e, g=.14): d = e - s; x = noise(d, 28, 130); f = min(len(x) // 3, int(.4 * SR)); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); put(x * (.7 + .3 * np.sin(2 * np.pi * 7 * tt(d)[:len(x)])), s, g)
def growl(t, d=1.1, g=.22, f0=62): x = tt(d); s = np.sign(np.sin(2 * np.pi * (f0 * x + 3 * np.sin(2 * np.pi * 5 * x) / 5))) * .4 + noise(d, 60, 500)[:len(x)] * .7; put(np.convolve(s, np.ones(60) / 60, "same") * np.sin(np.pi * x / d) ** .5 * (.6 + .4 * np.sin(2 * np.pi * 23 * x)), t, g)
def splat(t, g=.3): put(noise(.22, 120, 1800) * np.exp(-tt(.22) * 16), t, g); put(slide(420, 110, .2), t, g * .5)
def blop(t, g=.22, f=180): put(slide(f, f * 2.6, .22), t, g); put(slide(f * .7, f * 1.9, .16), t + .09, g * .6)
def whoo(t, g=.2, pan=.5): put(lib("whoosh"), t, g, pan)
def fire(s, e, g=.05): bed_x = noise(e - s, 120, 900) * (.6 + .4 * np.sin(2 * np.pi * 3.1 * tt(e - s))[:int((e - s) * SR)]); f = int(.3 * SR); bed_x[:f] *= np.linspace(0, 1, f); bed_x[-f:] *= np.linspace(1, 0, f); put(bed_x, s, g * .6); [put(tick(i % 2), q, g * 1.6, float(R.uniform(.25, .6))) for i, q in enumerate(np.sort(R.uniform(s, e, int((e - s) * 5))))]
def squeak(t, g=.06): put(slide(900, 1500, .12), t, g); put(slide(1300, 800, .12), t + .13, g)
def street(i, j, g=1): bed("amb_birds", a(i), b(j), .07 * g); bed("hushed_crowd", a(i), b(j), .03 * g)
def shake(t, g=.05): put(bell(1568, .5), t, g); put(bell(2093, .6), t + .08, g)
night = lambda i, j, g=.11: bed("amb_night", a(i), b(j), g)
# —— طبقة التسجيلات الاحترافية (sfx_lib/pro) ——
PRO = LIB + "pro/"; SY = json.load(open(PRO + "sync.json")); _c = {}
def pro(n):
    if n not in _c:
        y = load(PRO + n + ".ogg"); w = min(len(y), 9600); q = np.cumsum(np.r_[0, y.astype(np.float64) ** 2]); rms = np.sqrt((q[w:] - q[:-w]).max() / w); y = y * min(.13 / (rms + 1e-9), .95 / (np.abs(y).max() + 1e-9)); _c[n] = y.astype(np.float32)
    return _c[n]
def X(n, t, g=1., pan=.5, d=None, off=0., sp=1., end=0): # d مدة القص، off بداية القص، sp السرعة/الطبقة، end: الزمن هو نهاية الصوت
    y = pro(n)[int(off * SR):]; k = SY.get(n, 0)
    if sp != 1: y = np.interp(np.arange(0, len(y) - 1, sp), np.arange(len(y)), y).astype(np.float32); k /= sp
    if d: y = y[:int(d * SR)]
    y = y.copy(); f = min(len(y) // 3, int(.12 * SR)) if d else min(len(y) // 4, 1200); y[-f:] *= np.linspace(1, 0, f); off and y[:480].__imul__(np.linspace(0, 1, 480)); put(y, t - (len(y) / SR if end else k), g, pan)
def XB(n, s0, e0, g): # خلفية ممتدة
    y = pro(n); m = int((e0 - s0) * SR); y = np.tile(y, m // len(y) + 1)[:m].copy(); f = min(m // 3, int(.35 * SR)); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); put(y, s0, g)
_boom, _crunch, _growl, _splat, _k = boom, crunch, growl, splat, [0]
def boom(t, g=.5, d=1.1): _boom(t, g * .6, d); X("cinematic-drum-massive" if g >= .8 else "cinematic-drum-big" if g >= .55 else "impact-deep-hard" if g >= .3 else "impact-heavy-hard", t, .35 + g * .7 if g >= .3 else g * 1.6)
def crunch(t, g=.2): _crunch(t, g * .5); _k[0] += 1; X(("bones", "bite", "bite2")[_k[0] % 3], t, g * 1.1, d=.35)
def growl(t, d=1.1, g=.22, f0=62): _growl(t, d, g * .35, f0); _k[0] += 1; X("roarbig" if g >= .4 else ("growl", "growl2")[_k[0] % 2], t, min(1.1, .35 + g * 1.4) * (1 if g > .15 else .6), d=max(d, .7) if g < .4 else None)
def splat(t, g=.3): _splat(t, g * .5); X("splat", t, g * 1.3, d=.35)
def whoo(t, g=.2, pan=.5): _k[0] += 1; X(("whoosh-fast-hard", "whoosh-medium-hard", "whoosh-fast-medium", "whoosh-medium-medium")[_k[0] % 4], t + .18, g * 2.6, pan)
def boing(d=.35): _k[0] += 1; y = pro("move-spring")[:int(.9 * SR)] if _k[0] % 2 else pro("boing2")[:int(.9 * SR)].copy(); y = y * (1.7 / .5); return y * np.minimum(1, np.linspace(len(y) / 4800, 0, len(y)))
# الافتتاح
bed("amb_wind", 0, b(1), .1); rumble(0, b(0), .2); growl(.15, 1.2, .3, 52); growl(t1(0), .9, .3, 58); boom(a(1), .35); whoo(P(1, .45), .2); shake(P(1, .6)); bed("tension", 0, b(1), .05); put(lib("sparkle"), a(2), .2); put(boing(.25), P(2, .6), .06); pad(a(3), b(3), (110, 165, 220), .05); twinkle(a(3), b(3), .03, 2); boom(C[1] - 1.35, .3); put(lib("tada"), C[1] - 1.3, .12)
for k, c0 in enumerate(C[1:-1]): whoo(c0, .22); put(tap(), c0 + .2, .25); chord(c0 + .25, (523, 659, 784), .03, .07, 1.2); whoo(c0 + 2.0, .1)
# ١
street(4, 5); put(bell(1319, 1.2), a(4) + 1.6, .04); put(lib("crowd_ooh", 1.6), P(5, .6), .09); put(boing(.3), P(5, .56), .07)
fire(a(6), b(8)); whoo(a(6) + .1, .12); [put(tap(), a(6) + .15 + i * .07, .14, .7) for i in range(10)]; put(boing(.2), a(7), .05); put(lib("sparkle"), t1(8), .18)
bed("amb_birds", a(9), b(11), .09); rumble(l9 := t0(9), b(9), .07)
for i, q in enumerate(np.arange(a(9), b(9), .53)): boom(q, .13, .4); crack(q + .02, .09 + .05 * (q > P(9, .6)))
crack(P(9, .68), .34); put(lib("glass_clink"), t1(11), .14)
fire(a(12), b(16), .035); A0 = P(12, .35); whoo(A0, .2); splat(A0 + .46, .4); put(slide(900, 200, .6), A0 + 1.9, .05); splat(A0 + 2.55, .35); put(boing(.35), A0 + 2.6, .07)
q = a(13)
while q < b(13) - .2: splat(q, .14); put(slide(260, 620, .22), q + .05, .05); q += 1 / 2.1
for q in np.arange(a(14) + .5, b(14) - .2, 1 / 3): whoo(q, .08, .3); put(tap(), q + .31, .16, .7)
for q, p in ((P(15, .18), .8), (P(15, .52), .2), (P(15, .86), .5)): whoo(q - .35, .2, p); put(tap(), q, .4, p); put(lib("impact"), q, .1)
put(lib("sparkle"), t1(15) + .5, .15); street(17, 18, .8); squeak(t1(17) - .1, .05)
for i, q in enumerate(np.arange(a(18), b(18) - .1, .21)): put(tap(), q, .09, .4 + .2 * (i % 2)); i % 6 or whoo(q, .07, .6)
[put(bell(880 + 110 * i, .7), P(18, .55) + i * (b(18) - P(18, .55)) / 3, .07) for i in range(3)]
[put(lib("creak", .5), a(19) + (i + .1) * (b(19) - a(19)) / 6.3, .07) for i in range(6)]; [put(lib("glass_clink", .3), q, .035) for q in np.arange(a(19) + .3, b(19) - .5, .45)]; put(lib("sparkle"), b(19) - .8, .2); fire(a(20), b(22), .03); put(boing(.22), t1(22) + .15, .07); squeak(t1(22) + .4, .04)
# ٢
street(23, 25, .8); [put(boing(.18), a(23) + 2.6 + i * .5, .035) for i in range(3)]; z = P(24, .62); put(lib("creak"), z - .5, .2); crack(z, .5); boom(z, .3); put(lib("crowd_ooh", 1.2), z + .5, .05)
bed("amb_birds", a(26), b(27), .09); z = P(26, .66); boom(z, .6); whoo(z, .3); put(slide(300, 1900, 1.9), z + .1, .06); x = t1(27) - .8; bed("amb_wind", t1(27) - .9, b(27), .2); rumble(t1(27) - .9, b(27), .08); whoo(x + .3, .35, .3); whoo(x + .75, .3, .7); put(lib("pop"), x + 1.1, .2)
put(lib("sparkle"), a(28), .2); put(lib("pop"), a(28) + .1, .3); put(lib("pop"), P(28, .35), .25); [put(lib("crumple", .25), q, .07) for q in np.arange(P(28, .5), t1(28), .4)]
bed("amb_birds", a(29), b(33), .08); bed("truck", a(29), P(29, .62), .2); splat(P(29, .62), .55); boom(P(29, .62), .25); bed("car_idle", P(29, .6), t0(32), .09); [splat(q, .1) for q in np.arange(P(29, .7), b(29), .3)]
z = P(32, .78); put(lib("creak", .8), z - .9, .12); boom(z, .5); whoo(z, .4); whoo(z + .2, .3, .8); put(slide(200, 1400, 1.0), z + .05, .07); bed("truck", z, z + 1.3, .2); put(lib("crowd_ooh"), z + .3, .1)
put(lib("impact"), a(34), .2); boom(P(34, .5), .35); bed("amb_birds", a(35), b(35), .07); put(boing(.25), t1(35), .06); whoo(a(36), .15)
bed("amb_wind", a(37), b(39), .08); [put(noise(1.6, 200, 1200) * np.sin(np.linspace(0, np.pi, int(1.6 * SR))) ** 2, q, .05) for q in np.arange(a(37), b(39) - 1.7, 2.4)]
z = P(37, .8); whoo(z - .3, .15); boom(z, .5); put(lib("creak"), z + .2, .18); z = P(38, .9); [put(lib("creak", .7), a(38) + .2 + i * .75, .08 + .04 * i) for i in range(int((z - a(38)) / .75))]; rise(a(38) + .3, z, .2); boom(z, .9, 1.6); crack(z + .03, .5); [put(lib("glass_clink"), z + .25 + i * .17, .14, .2 + .1 * i) for i in range(7)]; put(slide(1500, 300, .8), z + .3, .05)
z = a(40) + .15; put(lib("paper", 1.0), z, .35); boom(z + 1, .6); put(lib("stinger"), z + 1, .12); put(lib("pop"), a(41) + .1, .2)
for q in np.arange(a(41) + .2, b(41) - .2, .45): boom(q, .1, .3)
x = tt(.9); 0 and put(np.sin(2 * np.pi * (420 * x + 190 * x * x + 9 * np.sin(2 * np.pi * 11 * x) / 11)) * np.sin(np.pi * x / .9), t1(41) - .1, .1); drone(a(42), b(42), .05, 55); bed("amb_wind", a(42), b(42), .09)
# ٣
night(43, 46, .13); [put(lib("steps_wood", .2), q, .09, .4 + .2 * (i % 2)) for i, q in enumerate(np.arange(a(43) + .3, b(43), .42))]; put(lib("creak_horror", 2.2), b(43) - 1.4, .08)
[put(tick(i % 2), q, .1) for i, q in enumerate(np.arange(P(44, .45), b(44), .075))]; drone(a(44), b(46), .05); z = P(46, .68); put(lib("latch", .6), z, .4); put(lib("gate", 1.9), z + .2, .3); rumble(z + .1, z + 2.1, .3); chord(z + 1.4, (523, 659, 784, 1047), .04)
pad(a(47), b(53), (147, 220, 294), .03); twinkle(a(47), b(50), .03, 7); put(lib("cheer", 1.0), a(47) + .1, .05); [whoo(q, .1) for q in (P(48, .25), P(48, .6))]; put(lib("sparkle"), P(48, .75), .3); chord(P(48, .75), (784, 988, 1175, 1568), .04); put(lib("paper", .5), a(49), .12); whoo(P(50, .55), .14); boom(a(51), .35); put(lib("creak"), a(51) + .1, .18); put(lib("stinger"), P(51, .5), .07)
put(lib("crumple", .5), P(53, .6), .1); put(lib("paper"), a(54), .2); drone(a(54), b(54), .07); z = P(55, .28); boom(z, .4); rumble(z, b(55), .18); growl(z + .2, 1.2, .2); growl(P(55, .75), 1.0, .16); z = P(56, .42); whoo(a(56) + .2, .25); put(slide(900, 120, z - a(56) - .2), a(56) + .2, .07); boom(z, .6); put(lib("gate", 1.2), z, .2); put(lib("latch"), z + .25, .35)
drone(a(57), b(58), .08); boom(t0(58), .4); put(lib("heartbeat", 1.6), t1(58) - .1, .3); s = (P(59, .6) - t0(59)) / 3; [(whoo(t0(59) + i * s, .18), put(tap(), t0(59) + i * s + .05, .3)) for i in range(3)]; drone(a(60), b(62), .05, 55); put(tap(), P(61, .72), .3); night(63, 63, .15); [put(lib("steps_concrete", .2), q, .14) for q in np.arange(a(63), P(63, .48), .25)]; bed("amb_wind", a(63), b(63), .12)
# ٤
bed("amb_wind", a(64), b(68), .13); drone(a(64), b(65), .09); rumble(P(64, .5), b(64), .2); [crack(q, .3) for q in (P(64, .6), P(64, .75), P(64, .9))]; z = P(65, .3); boom(z, .8, 1.5); growl(z, 1.8, .45, 50); rumble(z, b(65), .25); z = P(65, .72); crack(z, .5); boom(z, .5); whoo(z, .2); growl(t0(66) - .1, 1.6, .2, 55); boom(t0(66), .5); put(lib("impact"), t1(66), .2)
rumble(a(67), b(69 - 1), .1); [crunch(q, .5) for q in np.arange(P(67, .25), b(67) - .9, .25)]; growl(b(67) - .9, .7, .15, 80); z = P(68, .28)
x = noise(b(68) - 1 - z, 500, 2600); put(.25 * x * (.55 + .45 * np.sin(2 * np.pi * 9 * np.arange(len(x)) / SR)), z, .13); [blop(q, .08, 260) for q in np.arange(z, b(68) - 1.1, .33)]; growl(b(68) - .95, .9, .5, 74)
[put(bell(f, .4), a(69) + i * .13, .08) for i, f in enumerate((880, 880, 1175))]; bed("police_siren", a(69) + .5, b(69), .03)
bed("amb_wind", a(70), b(76), .1); bed("hushed_crowd", a(70), b(70), .08); z = P(70, .45); whoo(z - .45, .3); boom(z, .7); chord(z + .5, (523, 659, 784, 1047), .05); growl(a(72), .8, .14, 60); put(boing(.25), a(73), .07)
z = P(74, .12); [whoo(q, .22, .3 + .4 * (i % 2)) for i, q in enumerate(np.linspace(z, P(74, .62), 5))]; rise(z, P(74, .7), .12); put(lib("heartbeat", b(74) - P(74, .7)), P(74, .7), .3); crack(a(75) + .1, .7); put(slide(1400, 300, .7), a(75) + .2, .07); put(slide(700, 120, P(76, .78) - a(76)), a(76), .07); [whoo(a(76) + i * .3, .1, .5 + .1 * i) for i in range(4)]; boom(P(76, .78), .6); put(lib("glass_clink"), P(76, .9), .12); put(lib("crowd_ooh"), P(76, .8), .12)
night(77, 78, .1); drone(a(77), b(78), .05); put(lib("heartbeat", 1.6), P(78, .4), .2); rise(P(78, .5), b(78), .15); rumble(a(79), b(79), .15); [(boom(q, .16, .3), crack(q, .15)) for q in np.arange(a(79), b(79) - .1, .21)]; rise(b(79) - 1.2, b(79), .2)
# ٥
bed("amb_wind", a(80), b(98), .08); z = P(80, .78); rumble(a(80), z, .2); put(slide(500, 90, z - P(80, .45)), P(80, .45), .12); boom(z, 1, 1.6); crack(z, .3); rumble(z, b(81), .18); put(lib("creak"), z + .6, .12); growl(a(82), .9, .13, 60); chord(P(83, .35), (659, 784, 988, 1319), .06); put(lib("sparkle"), P(83, .35), .25); growl(a(84), 1.2, .3, 64); [whoo(q, .2, .7 - .4 * (i % 2)) for i, q in enumerate(np.arange(a(84), b(84), .31))]
for q, p in ((P(86, .15), .85), (P(86, .5), .15), (P(86, .85), .5)): whoo(q - .32, .3, p); boom(q, .45, .6); put(lib("car_door", .4), q, .25, p)
for i in range(5): z = P(87, .4) + i * .28; put(tap(), z, .4, .2 + .15 * i); put(lib("car_door", .35), z, .18, .2 + .15 * i)
put(bell(587, .25) + bell(740, .25), t1(87) + .2, .06); put(bell(587, .25) + bell(740, .25), t1(87) + .42, .06); put(lib("sparkle"), t1(87) + .5, .15)
z = P(88, .15); crack(z, .5); put(lib("creak_horror", b(88) - z), z, .2); rumble(z, b(88), .2); put(lib("crowd_ooh"), z + .4, .2); [put(bell(262, 1.6), q, .1) for q in (z + .6, z + 1.5, z + 2.3)]; z = P(90, .18); boom(z, .6); put(lib("creak"), z + .2, .15); put(lib("creak", .9), P(90, .5), .1); put(tap(), b(90) - .6, .25); put(lib("crowd_cheer", 1.4), b(90) - .7, .2)
for i in range(int((b(91) - a(91)) * 1.25)): z = a(91) + i / 1.25; whoo(z, .22, .3 + .4 * (i % 2)); boom(z + .62 / 1.25, .32, .5)
put(boing(.3), t1(91) + .25, .08); [splat(q, .09) for q in np.arange(a(92), b(92), .35)]; z = P(93, .8); [whoo(q, .1 + .03 * i, .3 + .4 * (i % 2)) for i, q in enumerate(np.linspace(a(93) + .2, z - .1, 9))]; whoo(z, .35); splat(z + .5, .8); boom(z + .5, .4); [put(boing(.25), q, .05) for q in np.arange(a(94) + .3, b(94), .7)]; growl(a(95) + .15, 2.2, .6, 46); rumble(a(95), b(95), .3); [put(lib("glass_clink", .5), q, .1, float(R.uniform(.1, .9))) for q in np.arange(P(95, .5), b(95) - .2, .13)]
pad(a(96), b(99), (196, 247, 294), .04); put(bell(1568, 2), P(96, .55), .05); blop(b(96) - .5, .16, 420); put(lib("impact"), a(100), .15); chord(a(100) + .1, (523, 659, 784, 1047, 1319), .06, .07); put(lib("crowd_cheer", 1.6), t1(100) - .1, .2)
# ٦
bed("hushed_crowd", a(101), b(106), .08); night(101, 107, .06); [splat(q, .08, ) for q in np.arange(a(101) + 2.5, b(101), .4)]; put(tap(), a(103), .35); put(lib("sparkle"), a(104) + .2, .3); twinkle(a(104), b(105), .05, 14, rate=.35); pad(a(104), b(105), (262, 330, 392, 523), .03); x = noise(P(106, .52) - a(106), 2500, 9000); put(x, a(106), .04)
for i, z in enumerate((P(106, .55), P(106, .72), P(106, .88))): blop(z, .4, 170 - 30 * i); boom(z, .3 + .12 * i, .7)
put(slide(70, 180, 1.4), t1(106), .2); put(lib("crowd_ooh"), t1(106) + .2, .15); [blop(q, .12, 120) for q in np.arange(a(107), b(107), .6)]; put(lib("creak"), P(107, .5), .1); fire(a(108), b(113), .09); night(108, 113, .09); whoo(P(108, .8), .35); boom(P(108, .8), .25); growl(a(109), .6, .1, 66); [put(tick(i % 2), q, .05) for i, q in enumerate(np.arange(t0(113) + .3, b(113) - .3, .5))]; [put(slide(140, 90, .8), q, .05) for q in (t1(113) + .2, t1(113) + 1.2)]
bed("amb_birds", b(113) - .5, b(118), .1); chord(a(114), (392, 494, 587, 784), .05, .25, 3); z = P(114, .55); rumble(z, z + 1.6, .2); boom(z + 1.6, .4); put(lib("crowd_cheer", 2.4), z + 1.2, .25); put(lib("tada"), z + 1.6, .15); [crunch(q, .18) for q in np.arange(a(115) + .3, b(115) - .2, .41)]; put(lib("sparkle"), P(115, .8), .2)
z = P(116, .62); put(slide(1200, 170, b(116) - .6 - z), z, .1); twinkle(z, b(116), .05, 9, rate=.3); put(lib("pop"), b(116) - .7, .5); put(boing(.35), b(116) - .65, .08); pad(a(117), b(118), (262, 330, 392), .035); chord(P(117, .7), (784, 988, 1175), .035); squeak(t1(118) + .1, .04)
# ٧
street(119, 119); put(lib("cheer", 1.6), a(119) + 2.8, .1); fire(a(120), b(121), .035); put(tap(), a(120), .3); [crunch(q, .1) for q in (t1(121) + .05, t1(121) + .25)]; bed("amb_birds", a(122), b(122), .08); [put(lib("hammer2", .5), q, .2, .3) for q in np.arange(a(122) + .2, b(122) - .3, .7)]; put(lib("crowd_cheer", 1.5), t1(122) - .5, .1); fire(a(123), b(124), .03); pad(a(123), b(124), (196, 247, 294), .03); put(lib("sparkle"), a(124) + .1, .25); put(lib("crumple", .3), P(125, .32), .1); z = P(125, .68); whoo(z - .1, .3); boom(z, .5); chord(z + .05, (523, 659, 784, 1047), .07, .06); fire(a(126), b(128), .03); put(boing(.3), t1(127), .06); put(boing(.3), P(128, .3), .07)
put(lib("paper", 1.2), a(129), .3); drone(a(129), b(131), .08); [(put(bell(330, .9), P(129, .42) + i * .28 / .95 + .1, .09), put(tap(), P(129, .42) + i * .28 / .95 + .1, .2)) for i in range(6)]; put(lib("stinger"), a(130), .12); boom(a(131), .4); [growl(t1(131) - .2 + i * .25, .5, .07, 50 + 14 * i) for i in range(4)]; bed("amb_night", a(132), b(132), .1); [put(tap(), q, .04) for q in np.arange(a(132) + .2, P(132, .42), .2)]; z = P(132, .55); put(lib("creak"), z, .25); put(slide(140, 420, .6), z, .1); boom(z + .45, .2); put(boing(.3), P(132, .9), .07); squeak(b(132) - .6, .07); put(lib("impact"), a(133), .25); put(boing(.35), t1(133), .07)
pad(a(134), b(134), (147, 220, 294), .03); twinkle(a(134), b(134) - 1, .03, 21); z = P(134, .58); put(lib("pop"), z, .4); put(lib("sparkle"), z + .1, .2); put(lib("latch", .2), t1(134) + .45, .5); put(bell(1568, 1.6), t1(134) + .65, .09); put(bell(2093, 1.6), t1(134) + .77, .08); chord(t1(134) + 1.7, (523, 659, 784, 1047, 1319), .06, .12, 2.6); squeak(t1(134) + 2.6, .05)
# —— مؤثرات مميّزة لكل مشهد ——
X("thunder", .02, .8); X("roarlong", t1(0) - .1, 1, d=1.5); X("panic", t1(0) + .2, .35); X("cinematic-drum-big", a(1), .8); X("sword", P(1, .6), .6); X("scratch", a(2) + .02, .9); X("shimmer-long-soft", a(3), .5); X("cinematic-slam-big", C[1] - 1.33, .9); X("sting-bold-short", C[1] - 1.3, .5)
X("rooster", a(4) + .25, .8); X("shopbell", a(4) + 2.1, .35, d=.9); X("gasp", P(5, .6), .45); X("firewh", a(6), .3, d=1.6); X("ahooga", t1(8) + .02, .75, d=.95); [X("stomp", q, .5, d=.5) for q in np.arange(a(9), b(9), .53)]; X("rocks", P(9, .68), .5, d=2.2); X("gulp", t1(10) + .02, .6); X("shimmer-short-sparkle", t1(11) + .1, .7)
X("slideup", A0 + .05, .45); X("slidedown", A0 + 1.5, .6); X("squish", A0 + 2.55, .8); [X("cork", q + .31, .45, .7) for q in np.arange(a(14) + .5, b(14) - .2, 1 / 3)]; [X("sword2", q, .8, p) for q, p in ((P(15, .18) - .2, .8), (P(15, .52) - .2, .2), (P(15, .86) - .2, .5))]; X("tada", t1(15) + .25, .6, d=1.7); X("blink", t1(16) + .1, .7); X("meow", t1(17) - .1, .7)
XB("run", a(18), b(18), .3); X("catangry", P(18, .32), .5); X("slidewh", P(18, .5), .35); X("skid", b(18) - 1.9, .5, d=1.6); X("catangry", b(18) - .5, .6); [X("woodcreak", a(19) + q, .3) for q in (.6, 2.6, 4.6)]; X("shimmer-medium-bright", b(19) - .9, .7); X("blink", t1(20), .6); X("crickets", t1(22) + .15, .75, d=b(22) - t1(22) - .2); X("blink", t1(22) + .9, .6); X("blink", t1(22) + 1.4, .6, sp=1.15)
X("schoolbell", a(23) + .3, .6, d=2.1); X("doorbreak", P(24, .62), .9); X("doorbreak2", P(24, .62) + .08, .7); X("doorslam", P(24, .62) + .75, .6); X("blink", t1(24) + .2, .7); X("blink", t1(24) + .6, .7); z = P(26, .66); X("kick", z, 1); X("explo", z + .05, .3, d=1.5); X("slideup", z + .3, .5, sp=.7); X("fairy", b(26) - 1.0, .6); X("jet", t1(27) - 1.2, .9, d=2.5, off=2.5)
X("camera", a(28) + .05, .8); X("props-page-turn", P(28, .5), .7); z = P(29, .62); X("mud", z, .8); X("wheelspin", z + .2, .55, d=b(29) - z - .2); X("mud", t1(30) - .1, .4, d=.4); X("backcrack", t1(31) - .15, .8, d=.35); z = P(32, .78); X("ahooga", z + .25, .7, sp=1.12); X("skid", z + .1, .5, d=1); X("jet", z, .5, d=1.3, off=3); X("cinematic-metal-big", P(34, .5), .6); X("badum", t1(35) + .02, .85); X("shimmer-short-bright", a(36) + .1, .6)
X("ship", a(37), .3, d=3); XB("gulls", a(37), b(39), .13); X("doorslam", P(37, .8), .5); z = P(38, .9); [X("metal", a(38) + .2 + i * .85, .3 + .1 * i, sp=1 + .08 * i) for i in range(int((z - a(38)) / .85))]; X("riser-4s-strong", z, .45); X("explo", z, 1, d=3); X("glass", z + .1, .7); [X(n, z + q, .55, p) for n, q, p in (("boing", .5, .2), ("boing2", .9, .8), ("move-spring", 1.35, .5))]
X("rip", a(40) + .1, .9, d=.9); X("cinematic-drum-massive", a(40) + 1.05, .9); X("elephant", t1(41) + .02, .9, d=1.05); X("aww", t1(42) + .1, .6, d=2.2)
X("owl", a(43) + .35, .7); XB("crickets", a(43), b(45), .13); X("teeth", P(44, .45), .5, d=b(44) - P(44, .45)); X("meow", t1(45) + .05, .55, sp=.92); z = P(46, .68); X("anvil", z, .4); X("stonedoor", z + .15, .9, d=2.4); X("choir", z + .9, .5, d=b(47) - z - 1); [X("whoosh-slow-medium", P(48, k), .4) for k in (.25, .6)]; X("chimes", P(48, .74), .55, d=2.6); [X("camera", a(49) + q, .5) for q in (.05, 2.0, 3.6)]; X("shimmer-long-soft", P(50, .55), .5)
X("thunder2", a(51) + .03, .85, d=2.2); X("gasp", a(52), .6, d=.7); X("backcrack", P(53, .62), .7); X("props-page-turn", a(54) + .05, .6); z = P(55, .28); X("roar", z + .2, .45); X("panic", P(55, .7), .3); X("anvil", P(56, .42) + .05, .7); X("doorslam", P(56, .42), .5); XB("time-clock-fast", a(57), b(57), .3); X("cinematic-drum-massive", t1(58) + .1, .8); X("thunder", t1(58) + .5, .5, d=1.5); s = (P(59, .6) - t0(59)) / 3; [X("pop-large-in", t0(59) + i * s + .05, .6) for i in range(3)]; XB("run", a(63), P(63, .48), .4); X("doorslam", P(63, .48), .6)
X("quake", a(64), .45, d=3); [X(n, P(64, k), g) for n, k, g in (("bones", .6, .6), ("glass2", .75, .5), ("glass", .9, .8))]; z = P(65, .3); X("explo", z, .9, d=3); X("roarlong", z + .6, .6, d=2); X("rocks", P(65, .72), .6, d=2); X("roarbig", t0(66) - .15, 1.1); X("roar", t0(66) + .5, .8, sp=.8); X("thunder2", t0(66), .6, d=2); X("panic", t1(66) + .05, .6)
[X("woodcrash", q, .55) for q in np.arange(P(67, .25), b(67) - 1.3, .5)]; X("eat", P(67, .4), .6, d=2.4); X("gulp", b(67) - 1.15, .9, sp=.7); z = P(68, .28); X("slurp", z, .8, d=b(68) - 1.1 - z); X("gulp", b(68) - 1.05, .8, sp=.75); X("static", a(69), .35, d=.3); X("sting-tech-short", a(69) + .1, .35, d=1.2); XB("siren", a(69) + 1.5, b(69), .1)
z = P(70, .45); X("sword", z - .1, .7); X("cinematic-drum-big", z, .7); X("cheer", z + .5, .3, d=2.5); X("gasp", t1(73) + .02, .7, d=.75); z = P(74, .12); X("slideup", z, .4); [X("sword2", q, .6) for q in np.linspace(z + .2, P(74, .6), 4)]; X("drumroll", P(74, .68), .6, d=b(74) - P(74, .68)); X("scratch", a(75), .8); X("backcrack", a(75) + .2, 1); X("bones", a(75) + .3, .6); X("slidedown", a(76) + .05, .6); X("bonk", P(76, .78), .8); X("glass2", P(76, .9), .5)
XB("heart", a(78), b(78), .4); X("riser-2s-strong", a(79), .6); XB("run", a(79), b(79), .5); X("rocks", t1(79) - .6, .5, d=3); X("riser-4s-strong", a(80) + 2.4, .35)
z = P(80, .78); X("bomb", z - 2.6, .4, d=2.6); X("cinematic-metal-massive", z, .8); X("glass", z + .3, .4); X("sting-bold-short", P(83, .35), .6); X("jet", a(84), .35, d=2, off=2.5); [X(n, q, .55, p) for n, q, p in (("skid", P(86, .15) - .45, .85), ("horns", P(86, .5) - .4, .15), ("skid", P(86, .85) - .45, .5))]; X("crash", P(86, .85), .55, d=1.4); X("carlock", t1(87) + .15, .8)
z = P(88, .15); X("bell", z + .5, .6, d=3.5); X("woodcreak", z, .6, sp=.7); X("panic", z + .5, .5); X("metal2", z + .2, .4, d=2.4); z = P(90, .18); X("metal", P(90, .5), .4, sp=.8); X("applause", b(90) - 1.9, .5, d=1.9); [X("whoosh-medium-hard", a(91) + i / 1.25 + .1, .6, .3 + .4 * (i % 2)) for i in range(3)]; X("slidewh", t1(91) - .3, .4); X("boing2", t1(91) + .45, .7, d=1.3); X("squish", a(92) + .1, .6); z = P(93, .8); X("riser-2s-strong", z, .5); X("squish", z + .45, 1); X("splat", z + .5, .9); X("transform-stretch", a(94) + .1, .4); X("transform-stretch", t1(94) + .1, .6)
X("stomach", a(95) + .1, 1.1, sp=.72, d=4.6); X("quake", a(95), .35, d=4.5); [X("glass2", q, .2, p) for q, p in ((P(95, .6), .2), (P(95, .9), .8))]; X("harp", a(96), .3, d=3.5); X("props-splash", b(96) - .6, .4); X("growl", t1(98), .35, d=.9, sp=1.15); X("cheerbig", t1(100) - .05, .6, d=2.6); X("firewh", t1(100) + .1, .5, d=2)
[X("squish", q, .25, .3 + .4 * (i % 2)) for i, q in enumerate(np.arange(a(101) + 2.5, b(101), .8))]; X("blink", b(102) - .4, .6); X("chimes", a(104) + .15, .5, d=4); X("shimmer-long-sparkle", a(104) + .3, .5); X("gasp", t1(105) - .05, .4, d=.35); XB("bubble", P(106, .5), b(106), .3); [X("transform-inflate", P(106, k) - .2, .6, sp=1.1 - .15 * i) for i, k in enumerate((.55, .72, .88))]; X("transform-grow", t1(106) + .3, .6, sp=.5); X("schoolbell", a(107) + .05, .2, d=2.5); XB("bubble", a(107), b(107), .25)
X("train", a(108), .4, d=1.7); X("firewh", P(108, .78), .8, d=2.2); X("stomach2", t1(109) - .2, .5, d=.5); X("blink", t1(111) + .05, .8); XB("time-clock", a(113), b(113), .22); X("snore", t1(113) + .05, .8, d=2.3); X("rooster", a(114) + .02, .45); X("steam" if 0 else "train", P(114, .45), .35, d=1.6); X("cheerbig", P(114, .55) + 1.4, .5, d=2.6); X("bite", t1(115) + .05, .8); X("bite2", t1(115) + .5, .7)
z = P(116, .62); X("transform-deflate", z + .1, .7, sp=.6); X("slidedown", z + .4, .5, sp=.7); X("cork", b(116) - .7, .9); X("harp", t1(117) - .2, .35, d=1.2); X("aww", t1(118) + .05, .6, d=1.5)
X("celebration-popper", a(119) + .35, .8); X("blower", a(119) + .9, .5); X("cheer", a(119) + .6, .4, d=2); X("scratch", a(120), .5); X("bite2", t1(121) + .05, .7); X("bite", t1(121) + .45, .6); XB("gulls", a(122), b(122), .12); [X("anvil", q, .28, .3) for q in np.arange(a(122) + .2, b(122) - .3, .7)]; X("applause", t1(122) - .1, .5, d=1.35); X("sword", a(124) + .1, .5); X("shimmer-medium-bright", a(124) + .2, .5); z = P(125, .68); X("sword", z - .15, .7); X("sting-bold-short", z, .6); X("thunder", z + .05, .35, d=1.8); X("blink", t1(127) - .05, .6); X("gulp", t1(128) + .1, .9)
X("props-page-turn", a(129) + .05, .7); X("bass-sub-drop-medium", t1(129) + .1, .7, d=1.7); X("gasp", t1(130) - .05, .6, d=.7); [X(n, t1(131) + .02 + i * .22, .5, .2 + .2 * i, d=.9, sp=s1) for i, (n, s1) in enumerate((("growl", 1), ("roar", .9), ("growl2", 1.2), ("roarbig", .8)))]; z = P(132, .55); X("anvil", z, .4); X("slideup", z + .05, .4, sp=.8); X("woodcreak", z + .2, .4); X("boing2", P(132, .9), .5, d=1); X("meow", t1(132) + 1.2, .8); X("cinematic-drum-big", a(133) + .02, .6); X("badum", t1(133) - .02, .85)
X("blink", P(134, .58), .6); XB("purr", a(134), b(134), .2); X("sting-playful-long", t1(134) + 1.7, .5); X("meow", t1(134) + 3.3, .7)
v = load(D + "/audio/voice.wav")[:N]; v = np.pad(v, (0, N - len(v)))
q = np.cumsum(np.abs(np.pad(v, (4800, 4800))), dtype=np.float64); e = ((q[9600:] - q[:-9600]) / 9600)[:N].astype(np.float32); del q; duck = (1 - .55 * np.clip(e / .03, 0, 1)).astype(np.float32)
G = np.ones(N, np.float32); db = lambda y: 20 * np.log10(np.sqrt(np.mean(y.astype(np.float64) ** 2)) + 1e-9) # لا تقترب المؤثرات من الكلام أكثر من ١٠ ديسيبل
for i, l in enumerate(L):
    p, q = int((l["t0"] - .04) * SR), int((l["t1"] + .02) * SR); r0 = db(v[p:q] * 1.25) - db(out[p:q].mean(1) * duck[p:q]); G[p:q] = 10 ** (min(0, r0 - (5 if i == 66 else 16 if i in (88, 94) else 10.5)) / 20)
w = int(.06 * SR); q = np.cumsum(np.r_[np.ones(w), G, np.ones(w)], dtype=np.float64); G = ((q[2 * w:] - q[:-2 * w]) / (2 * w))[:N].astype(np.float32); G = np.pad(G, (0, N - len(G)), constant_values=1); duck *= G
m = out; m *= duck[:, None]; np.save(D + "/audio/sfx.npy", m.mean(1).astype(np.float16)); m += (v * 1.25).astype(np.float32)[:, None]; m[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
m.astype(np.float32).tofile(D + "/audio/m.f32")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", D + "/audio/m.f32", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), D + "/audio/mix.wav"], check=True); os.remove(D + "/audio/m.f32")
