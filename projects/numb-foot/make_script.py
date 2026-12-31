"""ريل عربي: تنمّل القدم"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تتنمّل قدمك حين تجلس عليها؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("قدمي", "اختفت!")
HOOK_VOICE = ("NARRATOR", "أين ذهبت قدمي؟")
HOOK_SCENE = ("sit", 0.1)

S = [
    (0, [("NARRATOR", "تجلس طويلًا وقدمك تحتك، ثم تقف… فلا تشعر بها، وكأنّها ليست لك.")], "", "sit"),
    (0, [("NARRATOR", "يظنّ كثيرون أنّ السبب هو الدم وحده. لكنّ الأعصاب لها دورٌ كبير.")], "ليس الدم وحده", "both"),
    (0, [("NARRATOR", "جلوسك يضغط على عصبٍ وعلى أوعيةٍ دمويّةٍ صغيرة.")], "ضغطٌ على العصب", "press"),
    (0, [("NARRATOR", "فتنقطع الرسائل بين قدمك ودماغك، أو تصل مشوّشة.")], "رسائلُ مقطوعة", "lost"),
    (0, [("NARRATOR", "وحين تتحرّك، يزول الضغط، وتستيقظ الأعصاب دفعةً واحدة، فتشعر بوخز الإبر.")], "وخزُ الإبر", "wake"),
    (0, [("NARRATOR", "هذا طبيعيٌّ ويزول سريعًا. لكن إن تكرّر بلا سبب، أو لم يزُل، فاستشر طبيبًا.")], "متى تقلق؟", "doctor"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: هل وقعتَ يومًا بسبب قدمٍ نائمة؟")], "", "comment"),
    (0, [("NARRATOR", "ولا تنسَوا متابعةَ القناة، لتدعمونا ونستمرّ.")], "", "follow"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1]) + len(HOOK_VOICE[1].split())
    out = [f"# {TITLE}\n\n- **المنصة:** يوتيوب شورتس وتيك توك وريلز، عمودي ٩:١٦ (1080×1920)\n",
           f"- **عدد المشاهد:** {len(S)} + خطّاف\n- **عدد الكلمات:** {words}\n\n",
           f"## الخطّاف\n- **النص الكبير:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **الراوي:** {HOOK_VOICE[1]}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## المشهد {i} ({key})\n- **النص على الشاشة:** {title or '—'}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
