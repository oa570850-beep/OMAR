"""Free English narration with Kokoro for the long videos (same voice settings as the reels' tts.py).
python3 ../en-long-common/tts_long.py PROJECT_DIR      (KOKORO_DIR = folder with kokoro-v1.0.onnx + voices-v1.0.bin)
Writes audio/intro.wav, and per chapter c: audio/ch{c}.wav + audio/cuts{c}.json (scene cut times)."""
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
VOICE = os.environ.get("VOICE", "am_michael")
SPEED = float(os.environ.get("SPEED", "0.92"))
PITCH = float(os.environ.get("PITCH", "0.96"))
GAP = 0.55
k = Kokoro(os.path.join(KD, "kokoro-v1.0.onnx"), os.path.join(KD, "voices-v1.0.bin"))


def deepen(a, sr):
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
        sf.write(i, a, sr)
        af = (f"asetrate={sr}*{PITCH},aresample={sr},atempo={1 / PITCH:.4f},"
              "bass=g=2:f=140,treble=g=-2:f=6000,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af, o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def say(text):
    a, sr = k.create(text.replace("…", "...").replace("—", ", "), voice=VOICE, speed=SPEED, lang="en-us")
    return deepen(a, sr), sr


os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
a, sr = say(M.HOOK_VOICE)
sf.write(os.path.join(DIR, "audio", "intro.wav"), a, sr)
total = 0.0
for c in sorted({x[0] for x in M.S}):
    items = [x for x in M.S if x[0] == c]
    parts, cuts, t = [], [], 0.0
    for i, it in enumerate(items):
        a, sr = say(it[1])
        parts += [a, np.zeros(int(sr * GAP), dtype=a.dtype)]
        t += len(a) / sr + GAP
        if i < len(items) - 1:
            cuts.append(round(t - GAP / 2, 3))
    sf.write(os.path.join(DIR, "audio", f"ch{c}.wav"), np.concatenate(parts), sr)
    json.dump(cuts, open(os.path.join(DIR, "audio", f"cuts{c}.json"), "w"))
    total += t
    print("chapter", c, f"{t:.1f}s", flush=True)
print("total", f"{total:.1f}s")
