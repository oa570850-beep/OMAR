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
SPEED = float(os.environ.get("SPEED", "1.05"))
GAP = 0.35  # silence between scenes (s)

k = Kokoro(os.path.join(KD, "kokoro-v1.0.onnx"), os.path.join(KD, "voices-v1.0.bin"))


def say(text, speed=SPEED):
    a, sr = k.create(text.replace("…", "..."), voice=VOICE, speed=speed, lang="en-us")
    return a, sr


a, sr = say(M.HOOK_VOICE, SPEED + 0.05)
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
