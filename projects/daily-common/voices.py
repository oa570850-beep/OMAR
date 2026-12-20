"""توليد التعليق الصوتي وحوار الشخصيات مجانًا بأداة Chatterbox المفتوحة المصدر (رخصة MIT)، لكل شخصية صوت مختلف.

يقرأ <مشروع>/dialogue.json:
  hook: جملة المقدمة (بصوت الراوي)
  voices: اسم المتكلم ← مرجع صوته في voice_refs (أو default لصوت الأداة الافتراضي)
  scenes: لكل مشهد قائمة [المتكلم، النص، رقم الشخصية التي يتحرّك فمها (اختياري)]
ويكتب في <مشروع>/audio: intro.wav و ch0.wav و cuts0.json (حدود المشاهد) و lines.json (توقيت كل جملة).

يُتحقّق من كل جملة بتفريغها نصًّا (faster-whisper)، وتُعاد إن خرجت مشوّهة.
الاستعمال (بيئة cb): HF_HUB_DISABLE_XET=1 python voices.py <مجلد المشروع> [--only 3,5] [--redo-voice deep2]
"""
import difflib
import json
import os
import re
import sys

import numpy as np
import soundfile as sf
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(HERE, "voice_refs")
SR = 24000
PAUSE_LINE, PAUSE_SCENE = 0.3, 0.42
STYLE = {"narrator": dict(exaggeration=0.5, cfg_weight=0.5)}
CHAR_STYLE = dict(exaggeration=0.75, cfg_weight=0.4)
POST_PITCH = {"young": (1.12, "preserved"),  # رفع خفيف بعد التوليد ليتميّز الصوت أكثر عن الراوي
              "deep2": (0.84, "shifted")}   # صوت عميق واضح: يُولَّد بمرجع الراوي ثم يُخفَض مع تغيير الطابع
VOICE_REF = {"deep2": "narrator"}


def post(x, voice):
    if voice not in POST_PITCH:
        return x
    f, formant = POST_PITCH[voice]
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
        sf.write(a, x, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af", f"rubberband=pitch={f}:formant={formant}", b], check=True)
        return sf.read(b)[0]

TASH = re.compile("[\u064B-\u0652\u0670ـ]")


def norm(s):
    s = TASH.sub("", s)
    s = re.sub("[إأآا]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    return re.sub(r"[^\u0621-\u064A0-9 ]", " ", s).split()


def trim(x, thr=0.012, pad=0.06):
    env = np.convolve(np.abs(x), np.ones(240) / 240, "same")
    idx = np.where(env > thr)[0]
    if not len(idx):
        return x
    a, b = max(0, idx[0] - int(pad * SR)), min(len(x), idx[-1] + int(pad * SR))
    return x[a:b]


def loud(x, target=0.08):
    r = np.sqrt(np.mean(x ** 2)) + 1e-9
    y = x * (target / r)
    return y / max(1.0, np.abs(y).max() / 0.97)


class Gen:
    def __init__(self):
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        from faster_whisper import WhisperModel
        self.m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
        self.asr = WhisperModel("small", device="cpu", compute_type="int8")

    def score(self, x, text):
        import librosa
        y = librosa.resample(x.astype(np.float32), orig_sr=SR, target_sr=16000)
        segs, _ = self.asr.transcribe(y, language="ar", beam_size=1)
        got = " ".join(s.text for s in segs)
        a, b = "".join(norm(text)), "".join(w for w in norm(got))
        sc = difflib.SequenceMatcher(None, a, b).ratio()
        if len(b) > 1.2 * len(a) + 2:  # كلمات زائدة مكرّرة في آخر الجملة
            sc -= 0.3
        return sc, got

    def line(self, text, voice, tries=4):
        ref = None if voice == "default" else os.path.join(REFS, VOICE_REF.get(voice, voice) + ".wav")
        st = CHAR_STYLE if voice in VOICE_REF else STYLE.get(voice, CHAR_STYLE)
        best = None
        words = len(text.split())
        for k in range(tries):
            torch.manual_seed(11 + k * 7)
            wav = self.m.generate(TASH.sub("", text) if k >= 2 else text, language_id="ar",
                                  audio_prompt_path=ref, temperature=0.7, **st)
            x = trim(wav.squeeze(0).numpy())
            d = len(x) / SR
            sc, got = self.score(x, text)
            rate_ok = 0.9 < words / d < 3.6
            print(f"   try{k} {d:.1f}s score={sc:.2f} rate={words / d:.2f} | {got.strip()}", flush=True)
            cand = (sc + (0.3 if rate_ok else 0), x)
            if best is None or cand[0] > best[0]:
                best = cand
            if sc >= 0.72 and rate_ok:
                break
        return loud(best[1])


def main():
    proj = os.path.abspath(sys.argv[1])
    only = None
    redo = sys.argv[sys.argv.index("--redo-voice") + 1] if "--redo-voice" in sys.argv else None
    if "--only" in sys.argv:
        only = {int(v) for v in sys.argv[sys.argv.index("--only") + 1].split(",")}
    D = json.load(open(os.path.join(proj, "dialogue.json"), encoding="utf-8"))
    out = os.path.join(proj, "audio")
    cache = os.path.join(out, "lines")
    os.makedirs(cache, exist_ok=True)
    G = {}
    old = {}  # ملفات الجمل بالتسمية القديمة (المشهد_الترتيب) تُعاد تسميتها إن لم يتغيّر نصّها
    lp = os.path.join(out, "lines.json")
    if os.path.exists(lp):
        seen = {}
        for l in json.load(open(lp, encoding="utf-8")):
            li = seen.get(l["scene"], 0)
            seen[l["scene"]] = li + 1
            old[(l["scene"], l["text"], l["who"])] = os.path.join(cache, f"s{l['scene']:02d}_{li}.wav")

    def get(key, text, voice, force, legacy=None):
        p = os.path.join(cache, key + ".wav")
        if not os.path.exists(p) and legacy and os.path.exists(legacy):
            os.replace(legacy, p)
        if force or not os.path.exists(p):
            if "g" not in G:
                G["g"] = Gen()
            print(key, voice, text, flush=True)
            sf.write(p, G["g"].line(text, voice), SR)
        return post(sf.read(p)[0], voice)

    if D.get("hook"):  # جملة المقدمة (اختيارية: بلا مقدمة لا يُكتب intro.wav)
        hook = get("hook", D["hook"], "narrator", only is not None and 0 in only)
        sf.write(os.path.join(out, "intro.wav"), hook, SR)
    parts, lines, cuts, t = [], [], [], 0.0
    for si, scene in enumerate(D["scenes"], 1):
        if si > 1:
            parts.append(np.zeros(int(PAUSE_SCENE * SR)))
            cuts.append(round(t + PAUSE_SCENE / 2, 3))
            t += PAUSE_SCENE
        for li, ln in enumerate(scene):
            who, text = ln[0], ln[1]
            idx = ln[2] if len(ln) > 2 else None
            voice = D["voices"][who]
            import hashlib
            h = hashlib.md5((voice + "|" + text).encode()).hexdigest()[:8]
            x = get(f"s{si:02d}_{h}", text, voice, (only is not None and si in only) or voice == redo,
                    legacy=old.get((si, text, who)))
            if li:
                parts.append(np.zeros(int(PAUSE_LINE * SR)))
                t += PAUSE_LINE
            parts.append(x)
            lines.append(dict(scene=si, who=who, char=idx, narrator=voice == "narrator", text=text,
                              t0=round(t, 3), t1=round(t + len(x) / SR, 3)))
            t += len(x) / SR
    parts.append(np.zeros(int(0.3 * SR)))
    sf.write(os.path.join(out, "ch0.wav"), np.concatenate(parts), SR)
    json.dump(cuts, open(os.path.join(out, "cuts0.json"), "w"))
    json.dump(lines, open(os.path.join(out, "lines.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total", round(t, 1), "s")


if __name__ == "__main__":
    main()
