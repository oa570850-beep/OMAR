"""Sound effects for the dialogue reels, synthesized locally with numpy (free, no service needed).

Usage: python3 sfx.py PROJECT_DIR
The project holds sfx_cues.py with a function cues(T) that returns a list of
    (time_in_seconds, sound_name, gain)            one-shot sound
    (start, end, bed_name, gain)                   background bed (faded in and out)
T helps with times: T.s(i) = start of scene i (1-based), T.e(i) = its end,
T.line(i, k) = (start, end) of the k-th spoken line of scene i, all in seconds of the video.
Writes PROJECT_DIR/audio/sfx.wav (stereo, 48 kHz) as long as the video; build.py mixes it under the voices.
"""
import importlib.util
import json
import os
import sys
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(7)


# ---------- building blocks ----------
def tt(d):
    return np.arange(int(d * SR)) / SR


def noise(d):
    return rng.standard_normal(int(d * SR))


def band(x, lo=0.0, hi=20000.0, soft=0.15):
    """Band-pass x in the frequency domain (soft edges)."""
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo > 0:
        g *= 1 / (1 + (lo / np.maximum(f, 1)) ** (1 / soft * 0.5))
    if hi < SR / 2:
        g *= 1 / (1 + (f / hi) ** (1 / soft * 0.5))
    return np.fft.irfft(np.fft.rfft(x) * g, n)


def norm(x, peak=1.0):
    m = np.abs(x).max()
    return x / m * peak if m > 0 else x


def env_ad(d, a=0.005, decay=6.0):
    t = tt(d)
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t * decay)


def fade(x, fi=0.01, fo=0.05):
    n = len(x)
    e = np.ones(n)
    a, b = int(fi * SR), int(fo * SR)
    if a:
        e[:a] = np.linspace(0, 1, a)
    if b:
        e[-b:] = np.minimum(e[-b:], np.linspace(1, 0, b))
    return x * e


def sine(f, d, ph=0.0):
    t = tt(d)
    if callable(f):
        return np.sin(2 * np.pi * np.cumsum(f(t)) / SR + ph)
    return np.sin(2 * np.pi * f * t + ph)


def saw(f, d):
    t = tt(d)
    return 2 * ((f * t) % 1) - 1


def square(f, d):
    return np.sign(sine(f, d))


def mix_at(buf, x, i0):
    i1 = min(len(buf), i0 + len(x))
    if i0 < len(buf) and i1 > i0:
        buf[i0:i1] += x[: i1 - i0]


# ---------- one-shots ----------
def thud(d=0.5, f0=60):
    t = tt(d)
    f = f0 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(d, 0.002, 9)


def boom():
    d = 3.0
    low = band(noise(d), 0, 180) * env_ad(d, 0.01, 1.6)
    crack = band(noise(d), 300, 5000) * env_ad(d, 0.001, 14)
    return norm(norm(low) * 1.0 + norm(crack) * 0.5 + np.pad(thud(1.2, 40), (0, int(1.8 * SR))) * 0.9)


def rumble(d=3.0):
    x = band(noise(d), 0, 120) * (0.6 + 0.4 * sine(3.3, d))
    return norm(fade(x, 0.6, 0.8))


def rocks(d=2.0, n=40):
    out = np.zeros(int(d * SR))
    for _ in range(n):
        dd = rng.uniform(0.05, 0.25)
        x = band(noise(dd), rng.uniform(150, 600), rng.uniform(1200, 4000)) * env_ad(dd, 0.001, rng.uniform(20, 45))
        if rng.random() < 0.3:
            x = x + thud(dd, rng.uniform(50, 110)) * 0.8
        mix_at(out, x * rng.uniform(0.3, 1.0), int(rng.uniform(0, d - dd) * SR))
    return norm(out)


def crack():
    d = 0.9
    x = band(noise(d), 800, 9000) * env_ad(d, 0.0005, 25)
    return norm(norm(x) + np.pad(thud(0.5, 70), (0, int(0.4 * SR))) * 0.7)


def alarm(d=2.4, f=880):
    x = np.zeros(int(d * SR))
    for k in range(int(d / 0.3)):
        b = square(f, 0.15) * 0.5 + sine(f * 2, 0.15) * 0.3
        mix_at(x, fade(b, 0.005, 0.02), int(k * 0.3 * SR))
    return norm(band(x, 200, 6000), 0.9)


def beep(f=1200, d=0.12):
    return fade(sine(f, d) * 0.8 + sine(f * 2, d) * 0.15, 0.004, 0.03)


def beeps(d=2.0, f=1400):
    x = np.zeros(int(d * SR))
    k = 0
    while k * 0.45 < d - 0.15:
        mix_at(x, beep(f * (1 if k % 2 else 1.26)), int(k * 0.45 * SR))
        k += 1
    return x


def radio(d=0.5):
    x = band(noise(d), 1500, 6000) * 0.6
    return fade(x * (0.5 + 0.5 * (rng.random(len(x)) > 0.3)), 0.005, 0.1)


def radio_beep():
    return np.concatenate([radio(0.25), beep(1800, 0.1), np.zeros(int(0.05 * SR))])


def drill(d=2.5):
    t = tt(d)
    motor = saw(95, d)
    grind = band(noise(d), 800, 5000) * (0.5 + 0.5 * np.sin(2 * np.pi * 38 * t))
    return norm(fade(band(motor, 60, 2000) * 0.5 + grind * 0.7, 0.2, 0.3))


def whoosh(d=0.7, up=True):
    t = tt(d)
    e = np.sin(np.pi * t / d) ** 2
    x = band(noise(d), 300, 3500) * e
    return norm(x, 0.8)


def pop_snd():
    d = 0.18
    return fade(sine(lambda t: 500 + 900 * np.exp(-t * 30), d) * env_ad(d, 0.002, 18), 0, 0.02)


def ding(f=1320, d=1.2):
    t = tt(d)
    x = (sine(f, d) + 0.5 * sine(f * 2.76, d) * np.exp(-t * 3) + 0.25 * sine(f * 5.4, d) * np.exp(-t * 6)) * env_ad(d, 0.002, 3.2)
    return norm(x, 0.8)


def click():
    d = 0.05
    return band(noise(d), 1500, 9000) * env_ad(d, 0.0005, 120)


def sub_click():
    """Mouse click on the subscribe button and the bell."""
    out = np.zeros(int(1.6 * SR))
    mix_at(out, click(), 0)
    mix_at(out, ding(1568, 1.2) * 0.7, int(0.25 * SR))
    mix_at(out, ding(2093, 1.0) * 0.5, int(0.35 * SR))
    return out


def chord(notes, d=1.8, decay=1.6, kind="sine"):
    t = tt(d)
    x = np.zeros(len(t))
    for m in notes:
        f = 440 * 2 ** ((m - 69) / 12)
        g = sine(f, d) + 0.4 * sine(2 * f, d) + (0.25 * saw(f, d) if kind == "saw" else 0)
        x += g
    return norm(band(x, 60, 6000) * env_ad(d, 0.01, decay), 0.8)


def sting_tense():   # low minor hit + drone: something bad happens
    d = 2.2
    return norm(chord([38, 45, 50, 53], d, 1.3, "saw") + np.pad(thud(0.8, 45), (0, int(1.4 * SR))) * 0.8)


def sting_win():     # bright major arpeggio: success
    out = np.zeros(int(2.0 * SR))
    for k, m in enumerate((72, 76, 79, 84)):
        mix_at(out, chord([m], 1.4, 2.5) * 0.6, int(k * 0.09 * SR))
    mix_at(out, chord([60, 64, 67, 72], 2.0, 1.6) * 0.5, 0)
    return norm(out, 0.85)


def sting_mystery():  # two soft notes: a discovery / a clue
    out = np.zeros(int(1.8 * SR))
    mix_at(out, chord([69, 76], 1.4, 2.0), 0)
    mix_at(out, chord([68, 75], 1.4, 2.0) * 0.8, int(0.35 * SR))
    return norm(out, 0.8)


def cheer(d=3.5):
    t = tt(d)
    crowd = band(noise(d), 400, 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t + rng.uniform(0, 6)))
    out = norm(fade(crowd, 0.3, 0.8)) * 0.6
    for _ in range(int(d * 40)):   # claps
        dd = 0.04
        c = band(noise(dd), 900, 6000) * env_ad(dd, 0.001, 90)
        mix_at(out, c * rng.uniform(0.2, 0.6), int(rng.uniform(0, d - 0.6) * SR))
    return norm(out, 0.9)


def steps(d=2.0, rate=2.2):
    out = np.zeros(int(d * SR))
    k = 0
    while k / rate < d - 0.2:
        x = band(noise(0.12), 100, 1500) * env_ad(0.12, 0.002, 40) + thud(0.12, 80) * 0.5
        mix_at(out, x * (0.8 if k % 2 else 1.0), int(k / rate * SR))
        k += 1
    return norm(out, 0.8)


def creak(d=1.4):
    t = tt(d)
    f = 180 + 120 * np.sin(np.pi * t / d) + 20 * np.sin(2 * np.pi * 7 * t)
    x = saw(1, d) * 0
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * (rng.random(len(t)) > 0.15)
    return norm(band(x, 200, 3000) * fade(np.ones(len(t)), 0.1, 0.3), 0.6)


def clang():
    d = 1.6
    t = tt(d)
    x = sum(sine(f, d) * np.exp(-t * k) for f, k in ((310, 2.5), (777, 3.5), (1210, 5), (1850, 7)))
    return norm(x * env_ad(d, 0.001, 1.2) + band(noise(d), 1000, 8000) * env_ad(d, 0.0005, 40) * 0.5, 0.9)


def cell_door():
    out = np.zeros(int(2.0 * SR))
    mix_at(out, clang(), 0)
    mix_at(out, thud(0.6, 50) * 0.9, 0)
    mix_at(out, clang() * 0.4, int(0.25 * SR))
    return norm(out, 0.9)


def train_horn(d=1.6):
    x = sum(saw(f, d) for f in (311, 370, 466))
    return norm(band(x, 150, 2500) * fade(np.ones(len(x)), 0.05, 0.3), 0.8)


def screech(d=2.2):
    t = tt(d)
    f = 3200 - 900 * t / d + 60 * np.sin(2 * np.pi * 9 * t)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    x = s * 0.5 + band(noise(d), 2500, 7000) * 0.4
    return norm(x * fade(np.ones(len(t)), 0.08, 0.6), 0.7)


def clack(d=4.0, rate=1.6):
    """Clickety-clack of a train on rails, with a low engine rumble."""
    out = band(noise(d), 0, 200) * 0.4
    k = 0
    while k / rate < d:
        for off in (0, 0.12):
            x = band(noise(0.1), 300, 3000) * env_ad(0.1, 0.001, 50) + thud(0.1, 90) * 0.6
            mix_at(out, x, int((k / rate + off) * SR))
        k += 1
    return norm(out, 0.8)


def cash():
    out = np.zeros(int(1.4 * SR))
    for k in range(6):   # coins / drawer
        mix_at(out, band(noise(0.05), 3000, 9000) * env_ad(0.05, 0.001, 80) * 0.5, int(k * 0.03 * SR))
    mix_at(out, ding(2637, 1.2) * 0.8, int(0.15 * SR))
    mix_at(out, ding(3520, 1.0) * 0.6, int(0.15 * SR))
    return norm(out, 0.85)


def rustle(d=0.6):
    x = band(noise(d), 2000, 9000) * (rng.random(int(d * SR)) > 0.6)
    return norm(fade(band(x, 1500, 9000), 0.02, 0.2), 0.6)


def dice():
    out = np.zeros(int(0.9 * SR))
    for k in range(7):
        mix_at(out, band(noise(0.03), 1500, 7000) * env_ad(0.03, 0.001, 120), int((k * 0.09 + rng.uniform(0, 0.03)) * SR))
    return norm(out, 0.8)


def engine(d=3.0):
    t = tt(d)
    x = band(saw(42, d) + 0.5 * saw(84, d), 30, 600) * (0.7 + 0.3 * np.sin(2 * np.pi * 8 * t))
    return norm(fade(x, 0.4, 0.6), 0.8)


def winch(d=3.0):
    t = tt(d)
    x = sine(lambda t: 220 + 40 * t, d) * 0.5 + band(noise(d), 800, 3000) * 0.3 * (0.6 + 0.4 * np.sin(2 * np.pi * 12 * t))
    return norm(fade(x, 0.3, 0.5), 0.6)


def tape():
    d = 0.7
    t = tt(d)
    x = band(noise(d), 1500, 8000) * (0.5 + 0.5 * np.sin(2 * np.pi * 60 * t))
    return norm(fade(x, 0.02, 0.15), 0.7)


def splash():
    d = 2.0
    x = band(noise(d), 200, 6000) * env_ad(d, 0.01, 2.5)
    return norm(x + np.pad(thud(0.5, 60), (0, int(1.5 * SR))) * 0.7, 0.9)


def launch(d=5.0):
    t = tt(d)
    x = band(noise(d), 0, 400) * np.minimum(1, t / 1.0) + band(noise(d), 400, 3000) * 0.3 * np.minimum(1, t / 1.5)
    return norm(fade(x, 0.3, 1.0), 0.9)


def shiver(d=1.2):
    t = tt(d)
    return norm(band(noise(d), 300, 2000) * (0.5 + 0.5 * np.sin(2 * np.pi * 14 * t)) * fade(np.ones(len(t)), 0.1, 0.4), 0.5)


def tick(d=3.0):
    out = np.zeros(int(d * SR))
    for k in range(int(d * 2)):
        mix_at(out, band(noise(0.02), 2000, 8000) * env_ad(0.02, 0.0005, 200) * (1 if k % 2 else 0.6), int(k * 0.5 * SR))
    return out


def heartbeat(d=3.0, bpm=80):
    out = np.zeros(int(d * SR))
    k = 0
    while k * 60 / bpm < d - 0.4:
        mix_at(out, thud(0.25, 45), int(k * 60 / bpm * SR))
        mix_at(out, thud(0.25, 40) * 0.6, int((k * 60 / bpm + 0.22) * SR))
        k += 1
    return norm(out, 0.8)


def drip():
    d = 0.4
    return fade(sine(lambda t: 900 + 1400 * np.exp(-t * 25), d) * env_ad(d, 0.001, 22), 0, 0.05) * 0.7


def tune(d=3.2, cut=None):
    """A short catchy music-box motif that loops (the earworm); cut= stops it early, unfinished."""
    motif = [76, 79, 81, 79, 76, 74, 76, 72]
    out = np.zeros(int(d * SR))
    k = 0
    while k * 0.2 < d:
        if cut is not None and (k % 8) >= cut:
            k += 1
            continue
        m = motif[k % 8]
        f = 440 * 2 ** ((m - 69) / 12)
        nd = 0.35
        x = (sine(f, nd) + 0.3 * sine(2 * f, nd) + 0.1 * sine(3 * f, nd)) * env_ad(nd, 0.003, 7)
        mix_at(out, x, int(k * 0.2 * SR))
        k += 1
    return norm(out, 0.7)


def chew(d=2.5, rate=3.2):
    out = np.zeros(int(d * SR))
    k = 0
    while k / rate < d - 0.1:
        mix_at(out, band(noise(0.07), 300, 2500) * env_ad(0.07, 0.003, 50), int(k / rate * SR))
        k += 1
    return norm(out, 0.6)


def scribble(d=2.0):
    t = tt(d)
    x = band(noise(d), 2500, 8000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 6 * t)))
    return norm(fade(x, 0.05, 0.2), 0.5)


# ---------- background beds (looped noise, quiet) ----------
def bed(name, d):
    t = tt(d)
    if name == "cave":       # deep hum of a mine with water drips
        x = norm(band(noise(d), 0, 150)) * 0.6 + norm(band(noise(d), 150, 600)) * 0.1
        for _ in range(int(d * 0.8)):
            mix_at(x, drip() * rng.uniform(0.3, 0.8), int(rng.uniform(0, d - 0.5) * SR))
        return x
    if name == "wind":
        g = 0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * t + 1) * np.sin(2 * np.pi * 0.07 * t)
        return norm(band(noise(d), 150, 900)) * g
    if name == "night":      # crickets + soft wind
        x = norm(band(noise(d), 100, 600)) * 0.3
        for k in range(int(d * 3)):
            c = sine(4300 + rng.uniform(-200, 200), 0.18) * (np.sin(2 * np.pi * 30 * tt(0.18)) > 0) * env_ad(0.18, 0.01, 6)
            mix_at(x, c * 0.25, int(rng.uniform(0, d - 0.2) * SR))
        return x
    if name == "room":       # indoor room tone with a clock
        x = norm(band(noise(d), 60, 400)) * 0.35
        x += tick(d) * 0.35
        return x
    if name == "control":    # computer hum and soft beeps
        x = norm(band(noise(d), 80, 500)) * 0.3 + sine(120, d) * 0.05
        for k in range(int(d / 1.3)):
            mix_at(x, beep(rng.choice([1800, 2200, 2600]), 0.06) * 0.25, int((k * 1.3 + rng.uniform(0, 0.6)) * SR))
        return x
    if name == "space":      # spacecraft cabin: fans
        return norm(band(noise(d), 200, 1500)) * 0.5 + sine(60, d) * 0.08
    if name == "crowd":      # many people waiting, murmuring
        return norm(band(noise(d), 300, 2500)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.4 * t))
    if name == "desert":
        return norm(band(noise(d), 200, 1200)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.1 * t))
    if name == "train":
        return clack(d)
    if name == "drill":
        return drill(d)
    if name == "tune":
        return tune(d)
    if name == "tune_cut":
        return tune(d, cut=5)
    if name == "chew":
        return chew(d)
    if name == "scribble":
        return scribble(d)
    if name == "winch":
        return winch(d)
    if name == "engine":
        return engine(d)
    if name == "heartbeat":
        return heartbeat(d)
    if name == "street":     # town street: distant traffic
        return norm(band(noise(d), 80, 1200)) * 0.6 + engine(d) * 0.15
    if name == "tension":    # low pulsing drone
        x = sum(sine(f, d) for f in (55, 55.6, 82.4)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * t))
        return norm(x)
    if name == "sea":
        return norm(band(noise(d), 100, 1500)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.12 * t) ** 2)
    raise KeyError(name)


ONESHOTS = {
    "boom": boom, "rumble": rumble, "rocks": rocks, "crack": crack, "alarm": alarm, "beeps": beeps, "radio": radio_beep,
    "drill": drill, "whoosh": whoosh, "pop": pop_snd, "ding": ding, "click": click, "subscribe": sub_click,
    "tense": sting_tense, "win": sting_win, "mystery": sting_mystery, "cheer": cheer, "steps": steps, "creak": creak,
    "clang": clang, "cell": cell_door, "horn": train_horn, "screech": screech, "cash": cash, "rustle": rustle,
    "dice": dice, "engine": engine, "winch": winch, "tape": tape, "splash": splash, "launch": launch, "shiver": shiver,
    "heartbeat": heartbeat, "drip": drip, "tune": tune, "chew": chew, "scribble": scribble, "thud": lambda: thud(0.6, 55),
}


# ---------- mixing ----------
class Times:
    def __init__(self, d):
        tl = json.load(open(os.path.join(d, "timeline.json")))
        self.durs = tl["durations"]
        self.lines = json.load(open(os.path.join(d, "audio", "lines.json")))
        self.starts = [sum(self.durs[:i]) for i in range(len(self.durs))]
        self.total = sum(self.durs)

    def s(self, i):
        return self.starts[i - 1]

    def e(self, i):
        return self.starts[i - 1] + self.durs[i - 1]

    def line(self, i, k=0):
        ln = self.lines[str(i)][k]
        return self.s(i) + ln["start"], self.s(i) + ln["end"]


def render(d):
    spec = importlib.util.spec_from_file_location("sfx_cues", os.path.join(d, "sfx_cues.py"))
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)
    T = Times(d)
    n = int(T.total * SR) + SR
    L, R = np.zeros(n), np.zeros(n)
    for cue in C.cues(T):
        if not isinstance(cue[1], str):   # bed: (start, end, name, gain)
            a, b, name, g = cue
            x = bed(name, b - a)
            x = fade(norm(x) * g, 0.5, 0.6)
            x2 = np.roll(x, int(0.013 * SR))
            mix_at(L, x, int(a * SR))
            mix_at(R, x2, int(a * SR))
        else:
            at, name, g = cue[:3]
            pan = cue[3] if len(cue) > 3 else 0.5
            x = ONESHOTS[name]() * g
            mix_at(L, x * (1 - pan) * 2 ** 0.5, int(max(0, at) * SR))
            mix_at(R, x * pan * 2 ** 0.5, int(max(0, at) * SR))
    st = np.stack([L, R], 1)
    # duck the effects a little while someone is speaking, so the words stay clear
    vp = os.path.join(d, "audio", "ch0.wav")
    if os.path.exists(vp):
        with wave.open(vp) as w:
            vsr, ch = w.getframerate(), w.getnchannels()
            v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, ch).mean(1) / 32767
        hop = int(0.02 * vsr)
        e = np.sqrt(np.convolve(v ** 2, np.ones(hop * 5) / (hop * 5), "same"))[::hop]
        e = np.convolve(e, np.ones(10) / 10, "same")
        g = 1 - 0.45 * np.clip(e / (e.max() * 0.25 + 1e-9), 0, 1)
        gi = np.interp(np.arange(n) / SR, np.arange(len(g)) * 0.02, g, right=1.0)
        st *= gi[:, None]
    st = np.tanh(st * 1.1) / 1.1   # soft limit
    out = os.path.join(d, "audio", "sfx.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
    print(out, f"{T.total:.1f}s")


if __name__ == "__main__":
    render(os.path.abspath(sys.argv[1]))
