"""مؤثرات صوتية مُركّبة محليًا (بلا مكتبات أصوات خارجية، بلا حقوق) لكل لقطة في الريلز.

الاستعمال (من مجلد المشروع، بعد build.py):
    python3 ../daily-common/sfx.py .
يقرأ sfx.json و timeline.json و audio/lines.json ويكتب audio/sfx.wav بطول الفيديو.

صيغة sfx.json: {"1": [["اسم", وقت, شدة], ...], ...}
- رقم المشهد يبدأ من 1.
- الوقت: رقم بالثواني من بداية المشهد (سالب = من نهايته)،
  أو "L0+0.2" (من بداية الجملة رقم 0 في المشهد) أو "E1-0.1" (من نهاية الجملة 1).
- الأسماء التي تبدأ بـ bed_ أجواء مستمرة تملأ المشهد كله (الوقت يُهمل).
"""
import json
import os
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(7)


# ---------- أدوات ----------
def tt(d):
    return np.arange(int(d * SR)) / SR


def noise(d):
    return rng.standard_normal(int(d * SR))


def band(x, lo, hi):
    n = len(x)
    s = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    s[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(s, n)


def brown(d):
    x = np.cumsum(noise(d))
    x -= np.convolve(x, np.ones(4801) / 4801, mode="same")
    return x / (np.abs(x).max() + 1e-9)


def norm(x, peak=1.0):
    return x / (np.abs(x).max() + 1e-9) * peak


def env_ad(n, a=0.002, d=0.1):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def fade(x, a=0.3, b=0.3):
    n = len(x)
    e = np.ones(n)
    na, nb = min(n, int(a * SR)), min(n, int(b * SR))
    e[:na] *= np.linspace(0, 1, na)
    e[n - nb:] *= np.linspace(1, 0, nb)
    return x * e


def cat(*parts):
    return np.concatenate(parts)


def gap(d):
    return np.zeros(int(d * SR))


def mixl(length, items):
    """items: (إشارة، وقت البدء)."""
    out = np.zeros(int(length * SR))
    for s, t0 in items:
        i = max(0, int(t0 * SR))
        if i >= len(out):
            continue
        j = min(len(out), i + len(s))
        out[i:j] += s[: j - i]
    return out


# ---------- أصوات قصيرة ----------
def click(g=1.0):
    x = band(noise(0.03), 1500, 9000) * env_ad(int(0.03 * SR), 0.0005, 0.004)
    return norm(x, 0.7 * g)


def thump(d=0.12, f=80):
    t = tt(d)
    body = np.sin(2 * np.pi * (f + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 30)
    tick = band(noise(d), 200, 2500) * np.exp(-t * 80) * 0.4
    return norm(body + tick, 0.9)


def step(hard=False):
    d = 0.14
    x = band(noise(d), 80, 900 if not hard else 2500) * env_ad(int(d * SR), 0.003, 0.03)
    return norm(x + 0.5 * thump(d, 70), 0.6)


def steps(n=4, gap_s=0.42, hard=False):
    items = [(step(hard) * rng.uniform(0.7, 1.0), k * gap_s + rng.uniform(-0.02, 0.02)) for k in range(n)]
    return mixl(n * gap_s + 0.2, items)


def run_steps():
    return steps(8, 0.22, hard=True)


def stairs():
    items = []
    for k in range(5):
        items.append((step() * (0.4 + 0.12 * k), k * 0.55))
        items.append((creak(0.35, 340 + 30 * k) * 0.25, k * 0.55 + 0.05))
    return mixl(3.0, items)


def creak(d=0.9, f0=420):
    t = tt(d)
    f = f0 * (1 + 0.25 * np.sin(2 * np.pi * 1.3 * t) + 0.08 * rng.standard_normal(len(t)).cumsum() / np.sqrt(len(t)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    # احتكاك متقطع (stick-slip)
    pulses = (np.sin(ph) > 0.6).astype(float)
    x = band(pulses - pulses.mean(), 300, 3000)
    return norm(fade(x, 0.05, 0.2), 0.5)


def gate():
    return norm(cat(creak(1.6, 180), gap(0.05)) + 0.0, 0.6)


def latch():
    return mixl(0.4, [(click(), 0), (click(0.8), 0.18)])


def cuffs():
    items = [(metal_tick(), k * 0.045) for k in range(7)] + [(click(1.2), 0.4)]
    return mixl(0.7, items)


def metal_tick():
    d = 0.06
    t = tt(d)
    x = sum(np.sin(2 * np.pi * f * t) for f in (3100, 4700, 6900)) * np.exp(-t * 90)
    return norm(x, 0.5)


def ding(notes=(84, 91), d=1.4):
    out = []
    for k, m in enumerate(notes):
        f = 440 * 2 ** ((m - 69) / 12)
        t = tt(d)
        s = sum(a * np.sin(2 * np.pi * f * r * t) for r, a in ((1, 1), (2.76, 0.4), (5.4, 0.2)))
        out.append((s * np.exp(-t * 3.5), k * 0.13))
    return norm(mixl(d + 0.3, out), 0.6)


def sparkle():
    items = [(ding((96 + rng.integers(-3, 4),), 0.8) * 0.5, k * 0.06) for k in range(10)]
    return norm(mixl(2.0, items + [(0.8 * ding((79, 84, 88, 91), 1.6), 0)]), 0.7)


def notify():
    return ding((83, 88), 0.9)


def pop():
    t = tt(0.09)
    f = 900 * np.exp(-t * 25) + 250
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(len(t), 0.001, 0.025)
    return norm(x, 0.6)


def pops(n=3, g=0.4):
    return mixl(n * g + 0.2, [(pop(), k * g) for k in range(n)])


def glass_tink():
    return ding((100, 103), 0.7) * 0.6


def alarm(d=2.4):
    """جرس إنذار كهربائي: مطرقة تضرب جرسًا 18 مرة في الثانية."""
    items = []
    t = tt(0.12)
    strike = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1150, 1), (2900, 0.5), (4300, 0.25))) * np.exp(-t * 25)
    k = 0
    while k / 18 < d:
        items.append((strike * rng.uniform(0.85, 1), k / 18))
        k += 1
    return fade(norm(mixl(d + 0.15, items), 0.6), 0.01, 0.3)


def phone_ring(n=2):
    """رنين الهاتف البريطاني: نغمتا 400 و450 هرتز، رنّتان ثم صمت."""
    t = tt(0.4)
    tone = (np.sin(2 * np.pi * 400 * t) + np.sin(2 * np.pi * 450 * t)) * (np.sin(2 * np.pi * 20 * t) > -0.2)
    tone = fade(tone, 0.01, 0.02)
    one = cat(tone, gap(0.2), tone, gap(1.0))
    return norm(np.tile(one, n), 0.35)


def dial():
    """قرص الهاتف الدوّار: نقرات متتابعة ثم رجوع القرص."""
    items, t0 = [], 0.0
    for digit in (4, 7, 2):
        items.append((creak(0.35, 900) * 0.2, t0))
        for k in range(digit):
            items.append((click(0.7), t0 + 0.4 + k * 0.1))
        t0 += 0.5 + digit * 0.1 + 0.25
    return mixl(t0 + 0.3, items)


def hangup():
    return mixl(0.4, [(thump(0.15, 120) * 0.6, 0), (click(), 0.02)])


def rustle(d=0.8):
    x = band(noise(d), 1500, 9000)
    e = np.zeros(len(x))
    for _ in range(int(d * 22)):
        i = rng.integers(0, len(x))
        L = rng.integers(200, 2400)
        e[i:i + L] += np.exp(-np.arange(min(L, len(x) - i)) / (L / 3)) * rng.uniform(0.3, 1)
    return norm(fade(x * e, 0.05, 0.1), 0.45)


def sniff():
    items = []
    for k in range(4):
        d = 0.12
        x = band(noise(d), 900, 4500) * np.sin(np.pi * tt(d) / d) ** 2
        items.append((x, k * 0.16))
    return norm(mixl(0.8, items), 0.4)


def bark(pitch=1.0):
    d = 0.22
    t = tt(d)
    f = (520 - 260 * t / d) * pitch
    ph = 2 * np.pi * np.cumsum(f) / SR
    src = np.sign(np.sin(ph)) * 0.6 + 0.5 * noise(d)
    x = band(src, 250, 3500) * env_ad(len(t), 0.008, 0.07)
    x = x + 0.5 * band(src, 700, 1400) * env_ad(len(t), 0.008, 0.05)
    return norm(x, 0.7)


def barks(n=2, happy=False):
    g = 0.28 if happy else 0.36
    return mixl(n * g + 0.3, [(bark(1.15 if happy else 1.0) * rng.uniform(0.8, 1), k * g) for k in range(n)])


def car_engine(d=2.5):
    t = tt(d)
    f = 28 + 6 * np.sin(2 * np.pi * 0.7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 9)) + 0.4 * band(noise(d), 40, 400)
    return fade(norm(band(x, 30, 1200), 0.6), 0.4, 0.6)


def door_slam():
    return mixl(0.5, [(thump(0.3, 60), 0), (click(0.8), 0.01), (metal_tick() * 0.5, 0.03)])


def siren(d=3.0):
    t = tt(d)
    f = np.where((t % 1.0) < 0.5, 600, 450)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * 0.5 + np.sin(ph)
    x = band(x, 300, 3000) * np.linspace(0.3, 1, len(t))  # يقترب
    return fade(norm(x, 0.35), 0.3, 0.4)


def claps(d=2.0, n=20):
    items = []
    for _ in range(n * int(d)):
        c = band(noise(0.03), 600, 5000) * env_ad(int(0.03 * SR), 0.0005, 0.008)
        items.append((c * rng.uniform(0.3, 1), rng.uniform(0, d)))
    return fade(norm(mixl(d + 0.1, items), 0.5), 0.1, 0.6)


def cheer(d=3.0):
    x = np.zeros(int(d * SR))
    for _ in range(14):
        f1 = rng.uniform(500, 900)
        v = band(noise(d), f1 * 0.8, f1 * 1.25) + 0.6 * band(noise(d), f1 * 1.9, f1 * 2.4)
        sw = np.clip(np.sin(np.pi * (tt(d) / d) * rng.uniform(0.8, 1.2)), 0, 1)
        x += v * sw * rng.uniform(0.5, 1)
    return fade(norm(x + 0.5 * mixl(d, [(claps(d, 30), 0)]), 0.5), 0.3, 0.8)


def saw(n=4):
    d = 0.42
    out = []
    for k in range(n):
        t = tt(d)
        stroke = np.sin(np.pi * t / d)
        x = band(noise(d), 1800 if k % 2 else 2400, 7000) * stroke * (1 + 0.6 * np.sin(2 * np.pi * 60 * t))
        out.append(x)
    return norm(np.concatenate(out), 0.4)


def hammer(n=3, g=0.32):
    knock = mixl(0.3, [(thump(0.2, 140), 0), (band(noise(0.05), 800, 4000) * env_ad(int(0.05 * SR), 0.0005, 0.01), 0)])
    return norm(mixl(n * g + 0.3, [(knock * rng.uniform(0.7, 1), k * g) for k in range(n)]), 0.6)


def planks():
    items = []
    for k in range(5):
        d = 0.25
        t = tt(d)
        f = rng.uniform(180, 320)
        w = sum(np.sin(2 * np.pi * f * r * t) / r for r in (1, 2.3, 3.9)) * np.exp(-t * 18)
        items.append((w + 0.3 * thump(d, 90), k * 0.11 + rng.uniform(0, 0.04)))
    return norm(mixl(1.0, items), 0.6)


def heartbeat(n=4):
    beat = mixl(0.6, [(thump(0.15, 50), 0), (thump(0.15, 45) * 0.7, 0.22)])
    return norm(mixl(n * 0.75, [(beat, k * 0.75) for k in range(n)]), 0.7)


def flashlight():
    return mixl(0.2, [(click(1.0), 0), (metal_tick() * 0.3, 0.01)])


def whoosh_long(d=2.5):
    t = tt(d)
    x = noise(d)
    lo = band(x, 150, 900)
    hi = band(x, 900, 4000)
    m = np.sin(np.pi * t / d) ** 2
    pan = t / d
    return norm(lo * m + 0.5 * hi * m ** 2, 0.5), pan


def truck(d=3.0):
    t = tt(d)
    ph = 2 * np.pi * np.cumsum(22 + 3 * np.sin(2 * np.pi * 0.4 * t)) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 12)) + 0.6 * band(noise(d), 30, 300)
    return fade(norm(band(x, 25, 900), 0.6), 0.8, 0.8)


def march(d=3.0):
    return mixl(d, [(step(True) * 0.7, k * 0.5) for k in range(int(d / 0.5))])


def stinger():
    """ضربة تشويق منخفضة (للمفاجأة)."""
    t = tt(1.6)
    x = sum(np.sin(2 * np.pi * f * t) for f in (55, 82.4, 110)) * np.exp(-t * 2.2)
    return norm(x + 0.6 * thump(1.6, 45)[: len(t)], 0.7)


def tension(d=4.0):
    t = tt(d)
    x = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 58.3 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * t))
    return fade(norm(x, 0.5), 0.8, 0.8)


# ---------- أجواء مستمرة ----------
def bed_room(d):
    return norm(band(brown(d), 30, 400), 0.15)


def bed_night(d):
    x = norm(band(brown(d), 40, 500), 0.12)
    items = []
    for c in range(3):
        f = rng.uniform(4300, 5200)
        t0 = rng.uniform(0, 0.7)
        while t0 < d:
            n = rng.integers(2, 5)
            dd = n * 0.05
            tc = tt(dd)
            chirp = np.sin(2 * np.pi * f * tc) * (np.sin(2 * np.pi * 20 * tc) > 0) * np.hanning(len(tc))
            items.append((chirp * 0.12, t0))
            t0 += rng.uniform(0.6, 1.3)
    return x + mixl(d, items)


def bed_city_night(d):
    return bed_night(d) * 0.7 + norm(band(brown(d), 30, 250), 0.12)


def bed_day(d):
    x = norm(band(brown(d), 60, 1200), 0.08)
    items = []
    t0 = rng.uniform(0, 1)
    while t0 < d:
        for k in range(rng.integers(2, 5)):
            dd = rng.uniform(0.06, 0.14)
            tc = tt(dd)
            f0, f1 = rng.uniform(2500, 4000), rng.uniform(3500, 6000)
            f = np.linspace(f0, f1, len(tc))
            items.append((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(len(tc)) * 0.12, t0 + k * 0.12))
        t0 += rng.uniform(0.9, 2.2)
    return x + mixl(d, items)


def bed_wind(d):
    t = tt(d)
    m = 0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * t + 1) * np.sin(2 * np.pi * 0.07 * t)
    return norm(band(noise(d), 150, 1200) * m, 0.14)


def bed_attic(d):
    x = bed_wind(d) * 0.6 + bed_room(d)
    items = [(creak(0.6, rng.uniform(250, 450)) * 0.25, t0) for t0 in np.arange(1.5, d, 4.0)]
    return x + mixl(d, items)


def bed_tension(d):
    return tension(d) * 0.35 + bed_room(d) * 0.6


def hoof():
    return thump(0.14, 120)


SHORT = {k: v for k, v in globals().items() if callable(v) and not k.startswith(("bed_", "_"))}


# ---------- نسخ محسّنة (تحلّ محل الأولى) ----------
def shape(x, peaks, floor=0.03):
    """تشكيل الطيف بقمم رنين (تردد، عرض، شدة)."""
    n = len(x)
    S = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.full(len(f), floor)
    for fc, bw, a in peaks:
        g += a * np.exp(-((f - fc) / bw) ** 2)
    return np.fft.irfft(S * g, n)


def resonate(exc, modes):
    """إثارة نبضة لأنماط اهتزاز (تردد، زمن خفوت)."""
    t = np.arange(len(exc)) / SR
    out = np.zeros(len(exc))
    for f, dk in modes:
        ir = np.sin(2 * np.pi * f * t) * np.exp(-t / dk)
        out += np.convolve(exc, ir[: int(dk * 6 * SR)], mode="full")[: len(exc)]
    return out


def bark(pitch=1.0):
    d = 0.26
    t = tt(d)
    f0 = (330 + 260 * np.sin(np.pi * np.minimum(t / 0.16, 1)) ** 0.7) * pitch
    ph = 2 * np.pi * np.cumsum(f0) / SR
    src = sum(np.sin(k * ph) / k ** 0.8 for k in range(1, 16)) + 0.9 * noise(d)
    x = shape(src, [(900 * pitch, 260, 1.0), (1700 * pitch, 400, 0.7), (2900, 600, 0.35)])
    e = np.minimum(1, t / 0.006) * np.exp(-np.maximum(0, t - 0.05) / 0.06)
    return norm(x * e, 0.8)


def barks(n=2, happy=False):
    g = 0.3 if happy else 0.42
    return mixl(n * g + 0.3, [(bark(1.12 if happy else 1.0) * rng.uniform(0.8, 1), k * g + rng.uniform(0, 0.04)) for k in range(n)])


def sniff():
    items = []
    for k in range(4):
        d = 0.1
        x = shape(noise(d), [(2600, 900, 1.0), (5200, 1500, 0.5)], floor=0.0)
        x *= np.sin(np.pi * tt(d) / d) ** 3
        items.append((x, k * 0.13))
    return norm(mixl(0.7, items), 0.45)


def clap1():
    d = 0.12
    x = np.zeros(int(d * SR))
    for k in range(3):
        i = int((k * 0.004 + rng.uniform(0, 0.002)) * SR)
        b = noise(0.02) * env_ad(int(0.02 * SR), 0.0003, 0.004)
        x[i:i + len(b)] += b
    x += noise(d) * env_ad(len(x), 0.001, 0.03) * 0.25
    return shape(x, [(rng.uniform(900, 1600), 700, 1.0), (3000, 1500, 0.4)])


def claps(d=2.0, n=20):
    items = []
    for _ in range(n * max(1, int(round(d)))):
        items.append((clap1() * rng.uniform(0.3, 1), rng.uniform(0, d)))
    return fade(norm(mixl(d + 0.2, items), 0.55), 0.15, 0.6)


def cheer(d=3.0):
    t = tt(d)
    x = np.zeros(len(t))
    vowels = [(750, 1200, 2500), (500, 1800, 2500), (400, 900, 2400)]
    for v in range(36):
        f0 = rng.uniform(140, 330) * (1 + 0.04 * np.sin(2 * np.pi * rng.uniform(4, 7) * t))
        f0 *= 1 + 0.15 * np.sin(np.pi * np.clip((t - rng.uniform(0, d * 0.4)) / rng.uniform(0.6, 1.5), 0, 1))
        ph = 2 * np.pi * np.cumsum(f0) / SR + rng.uniform(0, 6)
        src = sum(np.sin(k * ph) / k for k in range(1, 18)) + 0.3 * noise(d)
        F = vowels[v % 3]
        y = shape(src, [(F[0], 120, 1), (F[1], 160, 0.6), (F[2], 250, 0.3)], floor=0.01)
        a0 = rng.uniform(0, d * 0.5)
        a1 = min(d, a0 + rng.uniform(0.8, 2.5))
        e = np.clip((t - a0) / 0.15, 0, 1) * np.clip((a1 - t) / 0.3, 0, 1)
        x += y * e * rng.uniform(0.4, 1)
    x = norm(x, 1) + 0.6 * mixl(d, [(claps(d, 30), 0)])
    return fade(norm(x, 0.55), 0.3, 0.8)


def creak(d=0.9, f0=420):
    """صرير خشب: احتكاك متقطّع بمعدّل منخفض يثير رنين الخشب."""
    n = int(d * SR)
    exc = np.zeros(n)
    t = 0.0
    rate0 = 35 + f0 / 12
    while t < d:
        r = rate0 * (1 + 0.5 * np.sin(2 * np.pi * 0.8 * t + f0)) * rng.uniform(0.85, 1.15)
        i = int(t * SR)
        if i < n:
            exc[i] = rng.uniform(0.6, 1.0)
        t += 1 / r
    x = resonate(exc, [(f0 * 1.6, 0.004), (f0 * 3.1, 0.003), (f0 * 5.3, 0.002), (f0 * 0.9, 0.006)])
    return norm(fade(x, 0.05, 0.2), 0.5)


def rustle(d=0.8):
    n = int(d * SR)
    x = np.zeros(n)
    dens = 0.4 + 0.6 * np.abs(np.sin(np.pi * np.arange(n) / n * rng.uniform(2, 4)))
    idx = np.where(rng.random(n) < 0.004 * dens)[0]
    x[idx] = rng.standard_normal(len(idx))
    x = band(x, 1800, 12000) + 0.15 * band(noise(d), 2500, 9000) * dens
    return norm(fade(x, 0.03, 0.1), 0.45)


def dial():
    items, t0 = [], 0.0
    for digit in (4, 7, 2):
        for k in range(int(digit * 2.2)):  # لفّ القرص: طقطقة خافتة سريعة
            items.append((click(0.25), t0 + k * 0.03))
        t0 += digit * 0.07 + 0.1
        for k in range(digit):  # رجوع القرص: نبضات منتظمة
            items.append((resonate(click(0.9), [(2400, 0.003), (3700, 0.002)]), t0 + k * 0.1))
        t0 += digit * 0.1 + 0.3
    return norm(mixl(t0 + 0.2, items), 0.5)


def car_engine(d=2.5):
    n = int(d * SR)
    exc = np.zeros(n)
    t = 0.0
    while t < d:
        i = int(t * SR)
        exc[i:i + 30] += rng.uniform(0.7, 1.0)
        t += 1 / (26 * rng.uniform(0.95, 1.05))
    x = resonate(exc, [(60, 0.02), (120, 0.012), (210, 0.008)]) + 0.5 * band(noise(d), 60, 600) * band(exc, 0, 200)
    x = band(x, 25, 900) + 0.05 * band(noise(d), 500, 3000)
    return fade(norm(x, 0.6), 0.4, 0.6)


def truck(d=3.0):
    n = int(d * SR)
    exc = np.zeros(n)
    t = 0.0
    while t < d:
        exc[int(t * SR):int(t * SR) + 40] += rng.uniform(0.7, 1.0)
        t += 1 / (16 * rng.uniform(0.95, 1.05))
    x = resonate(exc, [(45, 0.03), (90, 0.02), (160, 0.01)]) + 0.3 * band(noise(d), 40, 500)
    return fade(norm(band(x, 20, 800), 0.65), 0.8, 0.8)


def door_slam():
    exc = np.zeros(int(0.6 * SR)); exc[0] = 1; exc[60] = 0.6
    body = resonate(exc, [(65, 0.06), (110, 0.04), (240, 0.02)])
    latch = resonate(cat(gap(0.012), click(1.0), gap(0.5))[: len(exc)], [(2900, 0.01), (4600, 0.006)])
    return norm(body + 0.3 * latch + 0.3 * band(noise(0.6), 100, 2000) * env_ad(len(exc), 0.001, 0.02), 0.85)


def cuffs():
    items = []
    t0 = 0.0
    for k in range(9):
        c = resonate(click(1.0), [(3300, 0.006), (5100, 0.004), (7600, 0.003)])
        items.append((c * rng.uniform(0.6, 1), t0))
        t0 += rng.uniform(0.03, 0.05)
    items.append((resonate(click(1.0), [(2600, 0.02), (4100, 0.012)]), t0 + 0.25))
    return norm(mixl(t0 + 0.5, items), 0.6)


def planks():
    items = []
    for k in range(5):
        exc = cat(np.ones(8) * rng.uniform(0.6, 1), gap(0.3))
        f = rng.uniform(250, 420)
        w = resonate(exc, [(f, 0.025), (f * 2.7, 0.012), (f * 4.9, 0.006)])
        items.append((w, k * 0.12 + rng.uniform(0, 0.05)))
    return norm(mixl(1.2, items), 0.6)


def knock_wood(f=300):
    exc = cat(np.ones(6), gap(0.25))
    return norm(resonate(exc, [(f, 0.02), (f * 2.4, 0.01)]) + 0.5 * thump(0.25, 70)[: len(exc)], 0.6)


def stairs():
    items = []
    for k in range(5):
        items.append((step() * (0.4 + 0.12 * k), k * 0.55))
        items.append((knock_wood(rng.uniform(220, 320)) * (0.2 + 0.06 * k), k * 0.55 + 0.01))
        if k in (1, 3):
            items.append((creak(0.4, 380) * 0.2, k * 0.55 + 0.08))
    return mixl(3.0, items)


def pop():
    d = 0.08
    t = tt(d)
    f = 220 + 900 * np.exp(-t * 60)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(len(t), 0.0005, 0.018)
    return norm(x + 0.3 * click(0.8)[: len(t)] if len(click()) >= len(t) else x, 0.6)


SHORT = {k: v for k, v in globals().items() if callable(v) and not k.startswith(("bed_", "_"))}


# ---------- تركيب المسار ----------
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_lib")
_cache = {}


def load_lib(name):
    """صوت مسجّل من sfx_lib (ملفات CC0، انظر sfx_lib/SOURCES.md)."""
    if name not in _cache:
        import subprocess
        f = next(os.path.join(LIB, x) for x in sorted(os.listdir(LIB)) if os.path.splitext(x)[0] == name)
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float)
        _cache[name] = x / (np.abs(x).max() + 1e-9) * 0.8
    return _cache[name]


def lib_bed(name, d):
    x = load_lib(name)
    if len(x) < d * SR:  # تكرار مع تداخل ناعم
        xf = int(0.5 * SR)
        out = x.copy()
        while len(out) < d * SR:
            a = out[:-xf]
            b = out[-xf:] * np.linspace(1, 0, xf) + x[:xf] * np.linspace(0, 1, xf)
            out = np.concatenate([a, b, x[xf:]])
        x = out
    return x[: int(d * SR)]


def resolve(t, s0, s1, lines):
    if isinstance(t, (int, float)):
        return s0 + t if t >= 0 else s1 + t
    kind, rest = t[0], t[1:]
    for op in "+-":
        if op in rest[1:]:
            i, off = rest.split(op, 1)
            off = float(off) * (1 if op == "+" else -1)
            break
    else:
        i, off = rest, 0.0
    ln = lines[int(i)]
    return (ln["t0"] if kind == "L" else ln["t1"]) + off


dir_bed = {k[4:] for k in list(globals()) if k.startswith("bed_")}


def render(proj):
    tl = json.load(open(os.path.join(proj, "timeline.json")))
    durs = tl["durations"]
    spec = json.load(open(os.path.join(proj, "sfx.json")))
    allL = json.load(open(os.path.join(proj, "audio", "lines.json")))
    total = sum(durs)
    L = np.zeros((int(total * SR) + SR, 2))
    starts = np.concatenate([[0], np.cumsum(durs)])

    def put(sig, t0, gain, pan=0.5):
        i = int(max(0, t0) * SR)
        if i >= len(L):
            return
        j = min(len(L), i + len(sig))
        s = sig[: j - i] * gain
        if np.ndim(pan) == 0:
            L[i:j, 0] += s * (1 - pan) * 2 * 0.71
            L[i:j, 1] += s * pan * 2 * 0.71
        else:
            p = pan[: j - i]
            L[i:j, 0] += s * (1 - p) * 1.4
            L[i:j, 1] += s * p * 1.4

    for key, evs in spec.items():
        n = int(key)
        s0, s1 = starts[n - 1], starts[n]
        lines = [l for l in allL if l["scene"] == n]
        for ev in evs:
            name, t = ev[0], ev[1] if len(ev) > 1 else 0
            gain = ev[2] if len(ev) > 2 else 1.0
            pan = ev[3] if len(ev) > 3 else 0.5
            if name.startswith("bed_"):
                d = s1 - s0 + 0.4
                b = lib_bed(name[4:], d) * 0.35 if name[4:] not in dir_bed else globals()[name](d)
                put(fade(b, 0.35, 0.45), s0 - 0.1, gain)
                continue
            if name in SHORT:
                r = SHORT[name]()
            else:
                r = load_lib(name)
                if len(ev) > 4:
                    r = fade(r[: int(ev[4] * SR)], 0.005, 0.15)
            if isinstance(r, tuple):
                r, pan = r
            put(r, resolve(t, s0, s1, lines), gain, pan)
    L = np.clip(L, -1, 1)
    out = os.path.join(proj, "audio", "sfx.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((L * 32767).astype(np.int16).tobytes())
    print(out, f"{total:.1f}s")


if __name__ == "__main__":
    render(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "."))
