"""Arabic voices for a reel with Chatterbox multilingual (MIT license, free, runs on CPU).
Run with the Python of a venv that has chatterbox-tts:  PY tts_ar_cb.py PROJECT_DIR
make_script.py: S = [(chapter, [(speaker, line), ...], title, key)], VOICES = {speaker: (reference wav in audio/, speed, pitch, fx)},
HOOK_VOICE = (speaker, line) or None.
Each speaker's voice is cloned from its reference clip. Writes the same files as tts_dialog_long.py:
audio/intro.wav, audio/ch{c}.wav, audio/cuts{c}.json and audio/lines.json (lip-sync loudness per frame).
Lines are retried (up to 3 takes) when a take is far too long or too short for its text.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf
import torch
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

DIR = os.path.abspath(sys.argv[1])
sys.path.insert(0, DIR)
import make_script as M  # noqa: E402

torch.manual_seed(1)
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
SR = model.sr
FPS, LINE_GAP, SCENE_GAP = 30, 0.35, 0.5
FX = {"radio": ",highpass=f=250,lowpass=f=4500", "deep": ",bass=g=2:f=140", "": ""}
TASHKEEL = re.compile("[\u064B-\u0652\u0670]")


def clean(text):
    t = TASHKEEL.sub("", text).replace("«", "").replace("»", "").replace("…", "، ").replace("—", "، ")
    return re.sub(r"\s+", " ", t).strip()


def trim(a, thr=0.012, pad=0.06):
    e = np.abs(a) > thr
    if not e.any():
        return a
    i0, i1 = np.argmax(e), len(a) - np.argmax(e[::-1])
    p = int(pad * SR)
    return a[max(0, i0 - p): min(len(a), i1 + p)]


def take(text, ref):
    w = model.generate(clean(text), language_id=getattr(M, "LANG", "ar"), audio_prompt_path=ref,
                       exaggeration=0.5, cfg_weight=0.5, temperature=0.7)
    return trim(w.squeeze(0).numpy().astype(np.float32))


def voice(who, text):
    ref, speed, pitch, fx = M.VOICES[who]
    ref = os.path.join(DIR, "audio", ref)
    n = len(clean(text).replace(" ", ""))
    key = os.path.join(DIR, "audio", "takes", hashlib.md5(f"{os.path.basename(ref)}|{clean(text)}".encode()).hexdigest()[:12] + ".wav")
    best = sf.read(key, dtype="float32")[0] if os.path.exists(key) else None
    for k in range(0 if best is not None else 3):   # a sane take speaks about 10-18 letters a second
        a = take(text, ref)
        rate = n / (len(a) / SR)
        if 6.5 <= rate <= 20:
            best = a
            break
        if best is None or abs(rate - 13) < abs(n / (len(best) / SR) - 13):
            best = a
        print(f"  retake {who} ({rate:.1f} letters/s)", flush=True)
    os.makedirs(os.path.dirname(key), exist_ok=True)
    sf.write(key, best, SR)
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.wav"), os.path.join(d, "o.wav")
        sf.write(i, best, SR)
        af = (f"asetrate={SR}*{pitch},aresample={SR},atempo={speed / pitch:.4f},"
              "acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150" + FX[fx])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", i, "-af", af, o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def envelope(a):
    n = int(SR / FPS)
    e = np.array([np.sqrt(np.mean(a[j:j + n] ** 2)) for j in range(0, len(a), n)])
    return [round(float(x), 3) for x in e / (e.max() + 1e-9)]


os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
if getattr(M, "HOOK_VOICE", None):
    sf.write(os.path.join(DIR, "audio", "intro.wav"), voice(*M.HOOK_VOICE), SR)
    print("hook done", flush=True)
allines, total, n = {}, 0.0, 0
for c in sorted({x[0] for x in M.S}):
    items = [x for x in M.S if x[0] == c]
    parts, cuts, t = [], [], 0.0
    for i, it in enumerate(items):
        n += 1
        scene0 = cuts[-1] if cuts else 0.0
        sl = []
        for j, (who, text) in enumerate(it[1]):
            a = voice(who, text)
            sl.append(dict(who=who, text=text, start=round(t - scene0, 3), end=round(t - scene0 + len(a) / SR, 3), env=envelope(a)))
            parts.append(a)
            t += len(a) / SR
            g = LINE_GAP if j < len(it[1]) - 1 else SCENE_GAP
            parts.append(np.zeros(int(SR * g), dtype=np.float32))
            t += g
        allines[n] = sl
        if i < len(items) - 1:
            cuts.append(round(t - SCENE_GAP / 2, 3))
        print("scene", n, f"{t:.1f}s", flush=True)
    sf.write(os.path.join(DIR, "audio", f"ch{c}.wav"), np.concatenate(parts), SR)
    json.dump(cuts, open(os.path.join(DIR, "audio", f"cuts{c}.json"), "w"))
    total += t
json.dump(allines, open(os.path.join(DIR, "audio", "lines.json"), "w"))
print("total", f"{total:.1f}s")
