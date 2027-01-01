"""ريل عربي: القشعريرة"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا يقشعرّ جلدك فجأة؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("جلدك", "يقشعرّ!")
HOOK_VOICE = ("NARRATOR", "ما هذه الحبوب؟")
HOOK_SCENE = ("chill", 0.1)

S = [
    (0, [("NARRATOR", "تهبّ نسمةٌ باردة، أو تسمع لحنًا يهزّك… فيمتلئ ذراعك بحبوبٍ صغيرة.")], "", "chill"),
    (0, [("NARRATOR", "عند جذر كلّ شعرةٍ على جلدك عضلةٌ دقيقةٌ جدًّا.")], "عضلةٌ صغيرة", "follicle"),
    (0, [("NARRATOR", "حين تنقبض، تشدّ الشعرة فتنتصب، ويرتفع الجلد حولها.")], "تنتصب الشعرة", "rise"),
    (0, [("NARRATOR", "عند الحيوانات ذات الفرو، يحبس هذا الهواء الدافئ.")], "فروٌ أدفأ", "fur"),
    (0, [("NARRATOR", "ويجعلها تبدو أكبر حين تخاف، كالقطّة أمام خصمها.")], "أبدو أكبر", "cat"),
    (0, [("NARRATOR", "أمّا نحن فقد قلّ شعرنا، فبقيت الحركة ولم تعد تدفئنا كثيرًا.")], "ذكرى قديمة", "us"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: ما الشيء الذي يجعلك تقشعرّ دائمًا؟")], "", "comment"),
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
