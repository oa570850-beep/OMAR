"""ريل عربي: قرقرة البطن"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تقرقر بطنك في أسوأ وقت؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("بطنك", "يتكلّم!")
HOOK_VOICE = ("NARRATOR", "ليس الآن يا بطني!")
HOOK_SCENE = ("quiet", 0.1)

S = [
    (0, [("NARRATOR", "يعمّ الصمت في القاعة… وفجأةً يعلو من بطنك صوتٌ يسمعه الجميع.")], "", "quiet"),
    (0, [("NARRATOR", "معدتك وأمعاؤك تنقبض طوال الوقت، لتدفع الطعام والسوائل والغازات.")], "أمعاءٌ تتحرّك", "tube"),
    (0, [("NARRATOR", "وحين تفرغ، تمرّ بها موجةٌ قويّة تنظّفها من البقايا.")], "موجةُ تنظيف", "wave"),
    (0, [("NARRATOR", "ولأنّها فارغة، لا يوجد طعامٌ يكتم الصوت، فتسمعه عاليًا.")], "لا شيء يكتمه", "echo"),
    (0, [("NARRATOR", "وتتكرّر هذه الموجة كلّ ساعةٍ ونصفٍ تقريبًا ما دمتَ صائمًا.")], "كلّ ٩٠ دقيقة", "clock"),
    (0, [("NARRATOR", "إنه أمرٌ طبيعيّ. لكن إن صاحبه ألمٌ شديد أو إسهالٌ مستمرّ، فراجع طبيبًا.")], "متى تقلق؟", "doctor"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: أين فضحك بطنك آخر مرّة؟")], "", "comment"),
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
