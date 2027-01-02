"""ريل عربي: الاستيقاظ قبل المنبّه"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تستيقظ قبل المنبّه بدقيقة؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ('قبل المنبّه', 'بدقيقة!')
HOOK_VOICE = ("NARRATOR", "كيف عرف جسمك؟")
HOOK_SCENE = ("wake", 0.1)

S = [
    (0, [("NARRATOR", "تفتح عينيك فجأةً، وتنظر إلى الساعة… فإذا المنبّه لم يرنّ بعد!")], "", "wake"),
    (0, [("NARRATOR", "داخل دماغك ساعةٌ خفيّة، تعدّ الساعات حتى وأنت نائم.")], "ساعةٌ في دماغك", "brain"),
    (0, [("NARRATOR", "فإذا اعتدتَ موعدًا ثابتًا، بدأ جسمك يستعدّ للاستيقاظ قبله.")], "يستعدّ قبل الموعد", "curve"),
    (0, [("NARRATOR", "ترتفع هرموناتٌ تنبّهك، فيصير نومك أخفّ، ثم تصحو.")], "نومٌ أخفّ", "light"),
    (0, [("NARRATOR", "وفي تجربةٍ علميّة، ارتفعت هذه الهرمونات لمجرّد أنّ النائمين توقّعوا الاستيقاظ مبكّرًا.")], "مجرّد التوقّع!", "lab"),
    (0, [("NARRATOR", "أمّا إن كنتَ تصحو مبكّرًا كلّ يومٍ قلقًا ولا تعود إلى النوم، فاستشر طبيبًا.")], "متى تقلق؟", "doctor"),
    (0, [("NARRATOR", "اكتب في التعليقات: هل تسبق منبّهك أم يوقظك بصعوبة؟")], "", "comment"),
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
