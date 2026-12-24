"""تعليق الراوي بأداة Chatterbox (صوت القناة): ملف لكل فصل + حدود المشاهد الدقيقة + lines.json.
الاستعمال (بيئة cb): HF_HUB_DISABLE_XET=1 python gen_voice.py
"""
import hashlib
import json
import os
import sys

import numpy as np
import soundfile as sf

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(DIR, "..", "daily-common"))
sys.path.insert(0, DIR)
import voices as V  # noqa: E402
import make_script as M  # noqa: E402

A = os.path.join(DIR, "audio")
C = os.path.join(A, "lines")
os.makedirs(C, exist_ok=True)
G = {}


def get(text):
    p = os.path.join(C, hashlib.md5(text.encode()).hexdigest()[:10] + ".wav")
    if not os.path.exists(p):
        if "g" not in G:
            G["g"] = V.Gen()
        print(text, flush=True)
        sf.write(p, G["g"].line(text, "narrator", tries=3), V.SR)
    return sf.read(p)[0]


def split(text):
    """الجمل الطويلة تُولَّد على أجزاء ليبقى النطق سليمًا."""
    if len(text.split()) <= 14:
        return [text]
    import re
    parts = [p.strip() for p in re.split(r"(?<=[.؟!:…])\s+", text) if p.strip()]
    out = []
    for p in parts:
        if out and len((out[-1] + " " + p).split()) <= 14:
            out[-1] += " " + p
        else:
            out.append(p)
    return out


def speak(text):
    xs = []
    for k, p in enumerate(split(text)):
        if k:
            xs.append(np.zeros(int(0.22 * V.SR)))
        xs.append(get(p))
    return np.concatenate(xs)


sf.write(os.path.join(A, "intro.wav"), speak(M.HOOK_VOICE), V.SR)
lines, T = [], 0.0
for c in sorted(M.CHAPTERS):
    idx = [i for i, s in enumerate(M.S) if s[0] == c]
    parts, cuts, t = [], [], 0.0
    for k, i in enumerate(idx):
        x = speak(M.S[i][1])
        if k:
            parts.append(np.zeros(int(0.45 * V.SR)))
            cuts.append(round(t + 0.22, 3))
            t += 0.45
        parts.append(x)
        lines.append(dict(scene=i + 1, chapter=c, t0=round(t, 3), t1=round(t + len(x) / V.SR, 3), text=M.S[i][1]))
        t += len(x) / V.SR
    parts.append(np.zeros(int(0.15 * V.SR)))
    y = np.concatenate(parts)
    sf.write(os.path.join(A, f"ch{c}.wav"), y, V.SR)
    json.dump(cuts, open(os.path.join(A, f"cuts{c}.json"), "w"))
    T += len(y) / V.SR
    print(f"== chapter {c}: {len(y) / V.SR:.1f}s  total {T:.1f}s", flush=True)
json.dump(lines, open(os.path.join(A, "lines_raw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total", round(T, 1), "s")
