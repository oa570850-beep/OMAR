"""ريل عربي: قراءة السطر مرّتين"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تقرأ السطر نفسه ثلاث مرّات؟"
LANG = "ar"
NO_TEXT = True   # no writing on screen, voice and sound effects only
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ('قرأتَ السطر', 'ولم تفهمه!')
HOOK_VOICE = ("NARRATOR", "أين كان عقلك؟")
HOOK_SCENE = ("read", 0.1)

S = [
    (0, [("NARRATOR", "عيناك تتحرّكان على الكلمات، وتقلب الصفحة… ثم تكتشف أنك لم تفهم شيئًا!")], "", "read"),
    (0, [("NARRATOR", "السبب أنّ عينيك تقرآن، بينما عقلك سافر إلى مكانٍ آخر.")], "عقلك سافر", "travel"),
    (0, [("NARRATOR", "رسالةٌ لم تردّ عليها، أو موعدٌ غدًا، أو ما ستأكله على العشاء.")], "أفكارٌ تسرقك", "thoughts"),
    (0, [("NARRATOR", "يسمّي العلماء هذا شرود الذهن، وهو يحدث لنا جميعًا مرّاتٍ كثيرةً كلّ يوم.")], "شرود الذهن", "brain"),
    (0, [("NARRATOR", "ويزيد حين تكون متعبًا، أو حين يكون هاتفك بقربك.")], "التعب والهاتف", "phone"),
    (0, [("NARRATOR", "جرّب هذا: بعد كلّ فقرة، أغمض عينيك وقل فكرتها بكلمةٍ واحدة.")], "فكرةٌ بكلمة", "trick"),
    (0, [("NARRATOR", "اكتب في التعليقات: كم مرّةً أعدتَ قراءة هذا السؤال؟")], "", "comment"),
    (0, [("NARRATOR", "وتابع القناة، فغدًا سرٌّ جديدٌ من أسرار عقلك.")], "", "follow"),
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
