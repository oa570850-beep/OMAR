"""Voices every line with its speaker's Kokoro voice and writes audio/voice.wav + timeline.json
(per line: speaker, text, start, end, shot, mouth envelope at 30 fps).
KOKORO_DIR=... python3 tts_dialog.py"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import dialogue as D  # noqa: E402

KD = os.environ.get("KOKORO_DIR", ".")
k = Kokoro(os.path.join(KD, "kokoro-v1.0.onnx"), os.path.join(KD, "voices-v1.0.bin"))
FPS, LEAD, GAP, SHOT_GAP, TAIL = 30, 0.6, 0.35, 0.7, 1.2


def voice(who, text):
    v, speed, pitch = D.VOICES[who]
    a, sr = k.create(text.replace("…", "..."), voice=v, speed=speed, lang="en-us")
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
        sf.write(i, a, sr)
        af = (f"asetrate={sr}*{pitch},aresample={sr},atempo={1 / pitch:.4f},"
              "acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150")
        if who in ("NARRATOR", "COOPER"):
            af += ",bass=g=2:f=140"
        if who == "PILOT":  # the captain talks over the cockpit radio noise a little
            af += ",highpass=f=180,lowpass=f=6500"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af, o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b, sr


def envelope(a, sr):
    n = int(sr / FPS)
    e = np.array([np.sqrt(np.mean(a[j:j + n] ** 2)) for j in range(0, len(a), n)])
    return [round(float(x), 3) for x in e / (e.max() + 1e-9)]


parts, lines, t, sr = [], [], LEAD, 24000
for si, (shot, items) in enumerate(D.SHOTS):
    for li, (who, text) in enumerate(items):
        a, sr = voice(who, text)
        lines.append(dict(who=who, text=text, shot=si, start=round(t, 3), end=round(t + len(a) / sr, 3), env=envelope(a, sr)))
        parts.append((t, a))
        t += len(a) / sr + (GAP if li < len(items) - 1 else SHOT_GAP)
total = t - SHOT_GAP + TAIL
out = np.zeros(int(total * sr), dtype=np.float32)
for t0, a in parts:
    i = int(t0 * sr)
    out[i:i + len(a)] += a
os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
sf.write(os.path.join(DIR, "audio", "voice.wav"), out, sr)
shots, s0 = [], 0.0
for si in range(len(D.SHOTS)):
    ls = [x for x in lines if x["shot"] == si]
    end = total if si == len(D.SHOTS) - 1 else (ls[-1]["end"] + SHOT_GAP / 2)
    shots.append(dict(key=D.SHOTS[si][0], start=round(s0, 3), end=round(end, 3)))
    s0 = end
json.dump(dict(total=round(total, 3), shots=shots, lines=lines), open(os.path.join(DIR, "timeline.json"), "w"))
for x in lines:
    print(f'{x["start"]:6.2f}-{x["end"]:6.2f} {x["who"]:8s} {x["text"]}')
print("total", round(total, 2))
