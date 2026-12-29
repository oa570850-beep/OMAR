"""ريل عربي: صداع المثلجات"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا يتجمّد رأسك حين تأكل المثلجات؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("لقمةٌ باردة", "وصداع!")
HOOK_VOICE = ("NARRATOR", "آه… رأسي تجمّد!")
HOOK_SCENE = ("bite", 0.1)

S = [
    (0, [("NARRATOR", "تأخذ لقمةً كبيرةً من المثلجات بسرعة… وبعد ثوانٍ يهاجمك ألمٌ حادٌّ في جبهتك.")], "", "bite"),
    (0, [("NARRATOR", "والغريب أنّ دماغك لم يتجمّد أبدًا. البرد كلّه لمس سقف فمك.")], "دماغك بخير", "palate"),
    (0, [("NARRATOR", "هناك أوعيةٌ دمويّة تنقبض من البرد، ثم تتّسع فجأةً لتعيد الدفء.")], "تنقبض ثم تتّسع", "vessel"),
    (0, [("NARRATOR", "فيلتقط عصبٌ في وجهك هذا التغيّر، ويرسل إشارة ألمٍ إلى الدماغ.")], "عصبٌ يصرخ", "nerve"),
    (0, [("NARRATOR", "لكنّ الدماغ يخطئ في تحديد المكان، فتشعر بالألم في جبهتك، لا في فمك.")], "العنوان الخطأ", "wrong"),
    (0, [("NARRATOR", "فما الحلّ؟ ألصق لسانك بسقف فمك لتدفئه، أو اشرب ماءً دافئًا قليلًا.")], "دفّئ سقف فمك", "warm"),
    (0, [("NARRATOR", "والأفضل من ذلك كلّه: كُل مثلجاتك على مهل.")], "على مهل", "slow"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: ما نكهتك المفضّلة؟")], "", "comment"),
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
