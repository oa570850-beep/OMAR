"""Free English narration with Kokoro (open model, runs locally): python3 tts.py
Needs: pip install kokoro-onnx soundfile, and kokoro-v1.0.onnx + voices-v1.0.bin
(huggingface.co/fastrtc/kokoro-onnx) in $KOKORO_DIR.
Writes audio/intro.wav, audio/ch0.wav (all scenes, one after the other) and audio/cuts0.json (scene cut times)."""
import json
import os

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

import make_script as M

DIR = os.path.dirname(os.path.abspath(__file__))
KD = os.environ.get("KOKORO_DIR", ".")
VOICE = os.environ.get("VOICE", "am_michael")
SPEED = float(os.environ.get("SPEED", "0.92"))   # calm pace
PITCH = float(os.environ.get("PITCH", "0.92"))   # < 1 = deeper voice
GAP = 0.5   # silence between scenes (s)

k = Kokoro(os.path.join(KD, "kokoro-v1.0.onnx"), os.path.join(KD, "voices-v1.0.bin"))


def say(text, speed=SPEED):
    a, sr = k.create(text.replace("…", "..."), voice=VOICE, speed=speed, lang="en-us")
    return deepen(a, sr), sr


def deepen(a, sr):
    """Lower the pitch (keeping the duration) and add warmth, with ffmpeg."""
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
        sf.write(i, a, sr)
        af = (f"asetrate={sr}*{PITCH},aresample={sr},atempo={1 / PITCH:.4f},"
              "bass=g=4:f=140,treble=g=-2:f=6000,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af, o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


a, sr = say(M.HOOK_VOICE)
sf.write(os.path.join(DIR, "audio", "intro.wav"), a, sr)
parts, cuts, t = [], [], 0.0
for i, (narr, _, _) in enumerate(M.S):
    a, sr = say(narr)
    parts += [a, np.zeros(int(sr * GAP), dtype=a.dtype)]
    t += len(a) / sr + GAP
    if i < len(M.S) - 1:
        cuts.append(round(t - GAP / 2, 3))
    print(i + 1, f"{len(a) / sr:.1f}s", flush=True)
sf.write(os.path.join(DIR, "audio", "ch0.wav"), np.concatenate(parts), sr)
json.dump(cuts, open(os.path.join(DIR, "audio", "cuts0.json"), "w"))
print("total", f"{t:.1f}s")
