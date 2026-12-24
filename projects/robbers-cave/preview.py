"""معاينة سريعة للفصول المكتملة صوتيًّا (0..2): python3 preview.py"""
import hashlib
import json
import os
import subprocess
import tempfile

import numpy as np
import soundfile as sf

import anim_rc as A
import build as B
import make_script as M
from dialogue import D, VOICES

SR, CH = 24000, (0, 1, 2)
DIR = B.DIR


def clip(who, text):
    ref, f, _ = VOICES[who]
    key = text if ref == "narrator" else ref + "|" + text
    x = sf.read(os.path.join(DIR, "audio", "lines", hashlib.md5(key.encode()).hexdigest()[:10] + ".wav"))[0]
    if f == 1.0:
        return x
    with tempfile.TemporaryDirectory() as d:
        a, b = d + "/a.wav", d + "/b.wav"
        sf.write(a, x, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af", f"rubberband=pitch={f}:formant=shifted", b], check=True)
        return sf.read(b)[0]


def main():
    info, audio, durs, subs = {}, [], [], [B.ASS_HEAD]
    T = 0.0
    for c in CH:
        parts, t, starts, lines = [], 0.0, [], []
        for n in [i + 1 for i, s in enumerate(M.S) if s[0] == c]:
            pad = 0.5 if parts else 0.1
            starts.append((n, t + 0.25 if parts else 0.0))
            parts.append(np.zeros(int(pad * SR)))
            t += pad
            for j, (who, text, char) in enumerate(D[n]):
                if j:
                    parts.append(np.zeros(int(0.3 * SR)))
                    t += 0.3
                x = clip(who, text)
                lines.append((n, who, char, text, t, t + len(x) / SR))
                parts.append(x)
                t += len(x) / SR
        parts.append(np.zeros(int(1.1 * SR)))
        y = np.concatenate(parts)
        ends = [s for _, s in starts[1:]] + [len(y) / SR]
        for (n, st), en in zip(starts, ends):
            dur = en - st
            env = [y[int((st + i / A.FPS) * SR):int((st + (i + 1) / A.FPS) * SR)] for i in range(int(dur * A.FPS) + 1)]
            env = np.array([np.sqrt(np.mean(e ** 2)) if len(e) else 0 for e in env]) / 0.16
            info[n] = (dur, [(a - st, b - st, ch, tx) for m, _, ch, tx, a, b in lines if m == n], env)
            durs.append(dur)
        for n, who, char, text, a, b in lines:
            if who != "N":
                name = {"ر": "الأفاعي", "ن": "النسور", "ط": "طفل"}.get(who.rstrip("123"), who)
                subs.append(f"Dialogue: 3,{B.ts(T + a)},{B.ts(T + b + 0.2)},Talk,,0,0,0,,"
                            f"{{\\c&H{VOICES[who][2]}&}}{B.rtl(name + ': ' + text)}\n")
        audio.append(y)
        T += len(y) / SR
    sc = os.path.join(DIR, "scenes")
    os.makedirs(sc, exist_ok=True)
    with A.Pool(3) as pool:
        pool.map(A.render, sorted(info.items()), chunksize=1)
    t, ch, titles, names = 0.0, [], [], B.parse()[3]
    for n, d in zip(sorted(info), durs):
        c, _, title = M.S[n - 1]
        if c and (not ch or ch[-1] != c):
            subs.append(f"Dialogue: 2,{B.ts(t + .2)},{B.ts(t + min(3, d - .3))},ChapterBox,,0,0,0,,{B.rtl(names[c])}\n")
        elif title:
            subs.append(f"Dialogue: 1,{B.ts(t + .3)},{B.ts(t + d - .2)},Title,,0,0,0,,{B.rtl(title)}\n")
        ch.append(c)
        t += d
    open(os.path.join(DIR, "scenes", "prev.ass"), "w", encoding="utf-8").write("".join(subs))
    sf.write(os.path.join(sc, "prev.wav"), np.concatenate(audio), SR)
    open(os.path.join(sc, "prev.txt"), "w").write("".join(f"file 'scene_{n:02d}.mp4'\n" for n in sorted(info)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "scenes/prev.txt",
                    "-i", "scenes/prev.wav", "-vf", "ass=scenes/prev.ass,scale=1280:720", "-af", "loudnorm=I=-16:TP=-1.5",
                    "-c:v", "libx264", "-crf", "24", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest",
                    "preview.mp4"], check=True, cwd=DIR)


if __name__ == "__main__":
    main()
