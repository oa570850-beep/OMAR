"""أصوات الراوي والشخصيات (Chatterbox): ملف لكل فصل + حدود المشاهد + talk.json.
الاستعمال (بيئة cb): HF_HUB_DISABLE_XET=1 python gen_voice.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "daily-common"))
sys.path.insert(0, DIR)
import voices as V  # noqa: E402
import make_script as M  # noqa: E402
from dialogue import D, VOICES  # noqa: E402

A = os.path.join(DIR, "audio")
C = os.path.join(A, "lines")
os.makedirs(C, exist_ok=True)
G = {}


def pitched(x, f):
    if f == 1.0:
        return x
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
        sf.write(a, x, V.SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af", f"rubberband=pitch={f}:formant=shifted", b], check=True)
        return V.trim(sf.read(b)[0])


def get(text, ref):
    key = text if ref == "narrator" else ref + "|" + text  # مفتاح الراوي نفسه في النسخة السابقة
    p = os.path.join(C, hashlib.md5(key.encode()).hexdigest()[:10] + ".wav")
    if not os.path.exists(p):
        if "g" not in G:
            G["g"] = V.Gen()
        print(ref, text, flush=True)
        sf.write(p, G["g"].line(text, ref, tries=3), V.SR)
    return sf.read(p)[0]


sf.write(os.path.join(A, "intro.wav"), get(M.HOOK_VOICE, "narrator"), V.SR)
lines, T = [], 0.0
for c in sorted(M.CHAPTERS):
    idx = [i + 1 for i, s in enumerate(M.S) if s[0] == c]
    parts, cuts, t = [], [], 0.0

    def add(x):
        global t
        parts.append(x)
        t += len(x) / V.SR

    for k, n in enumerate(idx):
        if k:
            cuts.append(round(t + 0.25, 3))
            add(np.zeros(int(0.5 * V.SR)))
        else:
            add(np.zeros(int(0.1 * V.SR)))
        for j, (who, text, char) in enumerate(D[n]):
            if j:
                add(np.zeros(int(0.3 * V.SR)))
            ref, f, _ = VOICES[who]
            x = pitched(get(text, ref), f)
            lines.append(dict(scene=n, chapter=c, who=who, char=char, text=text,
                              t0=round(t, 3), t1=round(t + len(x) / V.SR, 3)))
            add(x)
    add(np.zeros(int(0.2 * V.SR)))
    y = np.concatenate(parts)
    sf.write(os.path.join(A, f"ch{c}.wav"), y, V.SR)
    json.dump(cuts, open(os.path.join(A, f"cuts{c}.json"), "w"))
    T += len(y) / V.SR
    print(f"== chapter {c}: {len(y) / V.SR:.1f}s  total {T:.1f}s", flush=True)
json.dump(lines, open(os.path.join(A, "talk.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total", round(T, 1), "s")
