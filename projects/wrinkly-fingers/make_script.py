"""ريل عربي: تجعّد الأصابع"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تتجعّد أصابعك في الماء؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("أصابعك", "تجعّدت!")
HOOK_VOICE = ("NARRATOR", "ماذا حدث لأصابعي؟")
HOOK_SCENE = ("hand", 0.1)

S = [
    (0, [("NARRATOR", "تطيل البقاء في الماء، ثم تنظر إلى يديك… فتجد أصابعك مجعّدةً كالزبيب.")], "", "hand"),
    (0, [("NARRATOR", "يظنّ كثيرون أنّ الجلد يشرب الماء فينتفخ. لكنّ هذه ليست القصّة.")], "ليس انتفاخًا", "sponge"),
    (0, [("NARRATOR", "جهازك العصبيّ هو من يفعلها: يأمر الأوعية تحت الجلد بأن تنقبض.")], "أمرٌ من الأعصاب", "order"),
    (0, [("NARRATOR", "فيقلّ حجم ما تحت الجلد، فينكمش سطحه ويتجعّد.")], "ينكمش فيتجعّد", "shrink"),
    (0, [("NARRATOR", "والدليل: من تتلف أعصاب أصابعه، قد لا تتجعّد عنده أصلًا.")], "الدليل", "proof"),
    (0, [("NARRATOR", "ولماذا يفعل جسمك هذا؟ ترى بعض الدراسات أنّه يحسّن قبضتك على الأشياء المبلّلة، مثل أخاديد إطار السيّارة.")], "قبضةٌ أقوى", "tyre"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: هل كنتَ تظنّ أنّه الماء فقط؟")], "", "comment"),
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
