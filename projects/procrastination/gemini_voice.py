"""توليد التعليق الصوتي بالفصحى عبر Gemini TTS.
المفتاح يُقرأ من متغير البيئة GEMINI_API_KEY ولا يُحفظ في أي ملف.
الاستعمال: GEMINI_API_KEY=... python3 gemini_voice.py [اسم_الصوت]
الإخراج: audio/narration.wav
"""
import io
import os
import re
import sys
import wave

from google import genai
from google.genai import types

DIR = os.path.dirname(os.path.abspath(__file__))
VOICE = sys.argv[1] if len(sys.argv) > 1 else "Algenib"
MODELS = ["gemini-3.8-flash-tts", "gemini-2.5-flash-preview-tts"]

# تعليمات الأداء تُرسَل في speech_metadata لا داخل النص، وإلا قرأها النموذج بصوت مسموع
STYLE = ("راوٍ رجالي في الأربعينيات، صوت عميق ودافئ وواضح، سرعة متوسطة مائلة إلى الحيوية وإيقاع واثق، "
         "نبرة تحفيزية هادئة ومطمئنة، فصحى سليمة، ووقفة قصيرة بعد كل جملة")

lines = [l.split("**التعليق الصوتي:**")[1].strip()
         for l in open(os.path.join(DIR, "script.md"), encoding="utf-8")
         if "**التعليق الصوتي:**" in l]
text = "\n\n".join(lines)
contents = [types.Content(role="user", parts=[
    types.Part(text=text, speech_metadata=types.SpeechMetadata(style=STYLE))])]

client = genai.Client(http_options={"api_version": "v1beta"})
cfg = types.GenerateContentConfig(
    response_modalities=["AUDIO"],
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=VOICE))))

import time

MODEL = "gemini-3.8-flash-tts"
for attempt in range(5):
    try:
        resp = client.models.generate_content(model=MODEL, contents=contents, config=cfg)
        part = resp.candidates[0].content.parts[0].inline_data
        data, mime = part.data, part.mime_type or ""
        print("model:", MODEL, "mime:", mime)
        break
    except Exception as e:
        msg = str(e)
        if "429" not in msg or attempt == 4:
            raise SystemExit(f"تعذّر التوليد: {msg[:400]}")
        # الحد المجاني: بضعة طلبات في الدقيقة، فننتظر ثم نعيد
        m = re.search(r"retry in ([0-9.]+)", msg)
        wait = float(m.group(1)) + 5 if m else 65
        print(f"429، انتظار {wait:.0f} ثانية…", flush=True)
        time.sleep(wait)

os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
out = os.path.join(DIR, "audio", "narration.wav")
if data[:4] == b"RIFF":
    open(out, "wb").write(data)
else:  # PCM خام 16 بت
    rate = int(re.search(r"rate=(\d+)", mime).group(1)) if "rate=" in mime else 24000
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(data)
print("saved", out)
