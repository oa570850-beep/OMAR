"""ريل عربي: دموع البصل"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تبكي حين تقطّع البصل؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("بصلةٌ واحدة", "وتبكي!")
HOOK_VOICE = ("NARRATOR", "لماذا أبكي الآن؟")
HOOK_SCENE = ("chop", 0.1)

S = [
    (0, [("NARRATOR", "تبدأ بتقطيع البصل وأنت سعيد، وبعد لحظاتٍ تنهمر دموعك رغمًا عنك.")], "", "chop"),
    (0, [("NARRATOR", "حين يقطع السكّين خلايا البصلة، تختلط موادّ كانت مفصولةً داخلها.")], "خلايا تنكسر", "cells"),
    (0, [("NARRATOR", "فيتكوّن غازٌ لاذع، هو سلاح البصلة ضدّ من يأكلها، ثم يصعد في الهواء نحو وجهك.")], "غازٌ يصعد", "gas"),
    (0, [("NARRATOR", "وحين يلمس عينك، تستشعره الأعصاب، وتظنّه خطرًا.")], "إنذار", "nerve"),
    (0, [("NARRATOR", "فتأمر الغدد الدمعيّة بالعمل، لتغسل العين وتطرده. وهكذا تبكي وأنت لست حزينًا أبدًا.")], "دموعٌ للغسل", "wash"),
    (0, [("NARRATOR", "والحلّ؟ استعمل سكّينًا حادًّا، وبرّد البصلة قليلًا، وافتح النافذة.")], "ثلاث حيل", "tips"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: ما حيلتك أنت؟")], "", "comment"),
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
