"""توليد التعليق الصوتي الهادئ بالفصحى عبر ElevenLabs، ثم مزامنة مدد المشاهد معه.
- يكتب audio/voice_XX.mp3 لكل مشهد.
- يكتب durations.json: مدة كل مشهد = أكبر من مدته في السيناريو ومدة صوته + هامش.
مفتاح API يضيفه وكيل الشبكة تلقائيًا؛ لا يُخزَّن هنا.
"""
import json
import os
import re
import subprocess
import sys
import urllib.request

DIR = os.path.dirname(os.path.abspath(__file__))
API = "https://api.us.elevenlabs.io/v1/text-to-speech/{voice}?output_format=mp3_44100_128"
VOICE_ID = os.environ.get("VOICE_ID", "nPczCjzI2devNBz1zQrb")  # صوت رجالي عميق هادئ
MODEL = "eleven_multilingual_v2"
# إعدادات الهدوء: ثبات عالٍ، بلا مبالغة في الأداء، وسرعة أبطأ قليلًا
SETTINGS = {"stability": 0.8, "similarity_boost": 0.75, "style": 0.0, "use_speaker_boost": True, "speed": 0.9}
PAD_AFTER = 0.6  # صمت بعد كل جملة


def narration():
    text = open(os.path.join(DIR, "script.md"), encoding="utf-8").read()
    return [n.strip() for n in re.findall(r"\*\*التعليق الصوتي:\*\* (.*)", text)]


def tts(text, out):
    body = json.dumps({"text": text, "model_id": MODEL, "language_code": "ar", "voice_settings": SETTINGS}).encode()
    req = urllib.request.Request(API.format(voice=VOICE_ID), data=body, method="POST",
                                 headers={"Content-Type": "application/json", "Accept": "audio/mpeg",
                                          "xi-api-key": "proxy-injected"})
    with urllib.request.urlopen(req, timeout=120) as r:
        open(out, "wb").write(r.read())


def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)


def main():
    from animate import PLAN
    os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
    lines = narration()
    only = {int(a) for a in sys.argv[1:]}
    durs = {}
    for n, line in enumerate(lines, 1):
        out = os.path.join(DIR, "audio", f"voice_{n:02d}.mp3")
        if not os.path.exists(out) or n in only:
            tts(line, out)
        d = duration(out)
        durs[n] = max(PLAN[n][0], round(d + PAD_AFTER + 0.49))  # مدة صحيحة بالثواني
        print(f"voice_{n:02d}: {d:.2f}s -> scene {durs[n]}s")
    json.dump(durs, open(os.path.join(DIR, "durations.json"), "w"), indent=1)
    print("total", sum(durs.values()))


if __name__ == "__main__":
    main()
