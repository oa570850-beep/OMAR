"""ريل عربي: لماذا لا تستطيع دغدغة نفسك؟"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا لا تستطيع دغدغة نفسك؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("دغدغ نفسك", "لن تضحك!")
HOOK_VOICE = ("NARRATOR", "جرّب دغدغة نفسك!")
HOOK_SCENE = ("self", 0.5)

S = [
    (0, [("NARRATOR", "مرّر أصابعك على باطن قدمك… لا شيء يحدث. لكن لو فعلها صديقك، لقفزتَ ضاحكًا.")], "", "self"),
    (0, [("NARRATOR", "والسرّ أنّ دماغك يعرف ما ستفعله قبل أن تفعله.")], "دماغك يعرف مسبقًا", "brain"),
    (0, [("NARRATOR", "فجزءٌ في مؤخّرة الرأس، اسمه المخيخ، يتوقّع الإحساس القادم ويخفّف أثره.")], "المخيخ يتوقّع", "predict"),
    (0, [("NARRATOR", "وفي تجربةٍ، دغدغ المشاركون أنفسهم بذراعٍ آليّة يحرّكونها بأيديهم.")], "ذراعٌ آليّة", "robot"),
    (0, [("NARRATOR", "وحين أخّر الباحثون حركتها جزءًا من الثانية، صار الإحساس أقرب إلى الدغدغة!")], "تأخيرٌ صغير", "delay"),
    (0, [("NARRATOR", "لأنّ توقّع الدماغ لم يعد يطابق ما حدث.")], "المفاجأة هي السرّ", "surprise"),
    (0, [("NARRATOR", "وهذه ميزةٌ مفيدة: تساعدك على تمييز لمستك من لمسةٍ غريبة قد تكون خطرًا.")], "إنذارٌ للخطر", "spider"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: أين تُدغدغ أكثر؟")], "", "comment"),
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
