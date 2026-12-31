"""ريل عربي: الحازوقة"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تأتيك الحازوقة فجأة؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("حازوقة", "لا تتوقّف!")
HOOK_VOICE = ("NARRATOR", "هيك… ليس الآن!")
HOOK_SCENE = ("hic", 0.1)

S = [
    (0, [("NARRATOR", "تكون جالسًا بهدوء… وفجأةً ينتفض صدرك، ويخرج منك صوتٌ لم تطلبه.")], "", "hic"),
    (0, [("NARRATOR", "تحت رئتيك عضلةٌ اسمها الحجاب الحاجز، وهي التي تساعدك على التنفّس.")], "الحجاب الحاجز", "diaphragm"),
    (0, [("NARRATOR", "وأحيانًا تتشنّج فجأة، فتسحب الهواء إلى الداخل بقوّة.")], "تشنّجٌ مفاجئ", "spasm"),
    (0, [("NARRATOR", "عندها تنغلق الأحبال الصوتيّة بسرعة، فيخرج ذلك الصوت الشهير.")], "البابُ يُغلق", "door"),
    (0, [("NARRATOR", "ومن أسبابها: الأكل بسرعة، والمشروبات الغازيّة، والانفعال الشديد.")], "ما الذي يوقظها؟", "causes"),
    (0, [("NARRATOR", "تزول عادةً وحدها. لكن إن استمرّت أكثر من يومين، فراجع طبيبًا.")], "متى تقلق؟", "doctor"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: ما أغرب طريقةٍ جرّبتَها لإيقافها؟")], "", "comment"),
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
