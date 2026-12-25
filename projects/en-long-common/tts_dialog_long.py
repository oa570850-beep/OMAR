"""Voices a dialogue-only long video: every line with its own character's Kokoro voice (no narrator).
python3 ../en-long-common/tts_dialog_long.py PROJECT_DIR      (KOKORO_DIR = folder with kokoro-v1.0.onnx + voices-v1.0.bin)
make_script.py: S = [(chapter, [(speaker, line), ...], title, scene key)], VOICES = {speaker: (voice, speed, pitch, fx)},
HOOK_VOICE = (speaker, line) or None (no intro).
Writes audio/intro.wav, audio/ch{c}.wav + audio/cuts{c}.json (scene cuts) and audio/lines.json (per scene: speaker,
local start/end, loudness per frame for lip sync)."""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, DIR)
import make_script as M  # noqa: E402

KD = os.environ.get("KOKORO_DIR", ".")
k = Kokoro(os.path.join(KD, "kokoro-v1.0.onnx"), os.path.join(KD, "voices-v1.0.bin"))
FPS, LINE_GAP, SCENE_GAP = 30, 0.4, 0.65
FX = {"radio": ",highpass=f=250,lowpass=f=4500", "deep": ",bass=g=2:f=140", "": ""}


def voice(who, text):
    v, speed, pitch, fx = M.VOICES[who]
    a, sr = k.create(text.replace("…", "...").replace("—", ", "), voice=v, speed=speed, lang="en-us")
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
        sf.write(i, a, sr)
        af = (f"asetrate={sr}*{pitch},aresample={sr},atempo={1 / pitch:.4f},"
              "acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150" + FX[fx])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af, o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b, sr


def envelope(a, sr):
    n = int(sr / FPS)
    e = np.array([np.sqrt(np.mean(a[j:j + n] ** 2)) for j in range(0, len(a), n)])
    return [round(float(x), 3) for x in e / (e.max() + 1e-9)]


os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
if getattr(M, "HOOK_VOICE", None):   # no hook voice = video without an intro
    a, sr = voice(*M.HOOK_VOICE)
    sf.write(os.path.join(DIR, "audio", "intro.wav"), a, sr)
allines, total, n = {}, 0.0, 0
for c in sorted({x[0] for x in M.S}):
    items = [x for x in M.S if x[0] == c]
    parts, cuts, t = [], [], 0.0
    for i, it in enumerate(items):
        n += 1
        scene0 = cuts[-1] if cuts else 0.0
        sl = []
        for j, (who, text) in enumerate(it[1]):
            a, sr = voice(who, text)
            sl.append(dict(who=who, text=text, start=round(t - scene0, 3), end=round(t - scene0 + len(a) / sr, 3),
                           env=envelope(a, sr)))
            parts.append(a)
            t += len(a) / sr
            g = LINE_GAP if j < len(it[1]) - 1 else SCENE_GAP
            parts.append(np.zeros(int(sr * g), dtype=np.float32))
            t += g
        allines[n] = sl
        if i < len(items) - 1:
            cuts.append(round(t - SCENE_GAP / 2, 3))
    sf.write(os.path.join(DIR, "audio", f"ch{c}.wav"), np.concatenate(parts), sr)
    json.dump(cuts, open(os.path.join(DIR, "audio", f"cuts{c}.json"), "w"))
    total += t
    print("chapter", c, f"{t:.1f}s", flush=True)
json.dump(allines, open(os.path.join(DIR, "audio", "lines.json"), "w"))
print("total", f"{total:.1f}s")
