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
STYLE = ("راوٍ رجالي في الأربعينيات، صوت عميق ودافئ وواضح، سرعة متوسطة وإيقاع واثق، "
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

last = None
for model in MODELS:
    try:
        resp = client.models.generate_content(model=model, contents=contents, config=cfg)
        part = resp.candidates[0].content.parts[0].inline_data
        data, mime = part.data, part.mime_type or ""
        print("model:", model, "mime:", mime)
        break
    except Exception as e:  # جرّب النموذج التالي
        last = e
        print("failed:", model, str(e)[:200])
else:
    raise SystemExit(f"تعذّر التوليد: {last}")

os.makedirs(os.path.join(DIR, "audio"), exist_ok=True)
out = os.path.join(DIR, "audio", "narration.wav")
if data[:4] == b"RIFF":
    open(out, "wb").write(data)
else:  # PCM خام 16 بت
    rate = int(re.search(r"rate=(\d+)", mime).group(1)) if "rate=" in mime else 24000
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(data)
print("saved", out)
