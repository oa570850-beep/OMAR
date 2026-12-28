"""ريل عربي: لماذا يبدو صوتك غريبًا في التسجيل؟"""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "لماذا تكره صوتك في التسجيل؟"
LANG = "ar"
VOICES = {"NARRATOR": ("narrator_ref.wav", 1.0, 1.0, "")}
COLORS = {"NARRATOR": "FFFFFF"}
NAMES = {"NARRATOR": "NARRATOR"}
HOOK_BIG = ("هذا صوتي", "أنا؟")
HOOK_VOICE = ("NARRATOR", "هل هذا صوتي فعلًا؟")
HOOK_SCENE = ("play", 0.5)

S = [
    (0, [("NARRATOR", "تسمع تسجيلًا بصوتك، فتقول فورًا: هذا ليس أنا!")], "", "play"),
    (0, [("NARRATOR", "الحقيقة أنّك تسمع صوتك بطريقتين معًا: عبر الهواء، وعبر عظام رأسك.")], "طريقان إلى أذنك", "paths"),
    (0, [("NARRATOR", "وعظام الرأس تضخّم النغمات العميقة، فيبدو لك صوتك أدفأ وأفخم.")], "العظام تضيف عمقًا", "bones"),
    (0, [("NARRATOR", "أمّا التسجيل فيلتقط ما يمرّ في الهواء فقط، وهو قريبٌ ممّا يسمعه الناس.")], "هذا ما يسمعونه", "mic"),
    (0, [("NARRATOR", "لهذا يبدو لك غريبًا، بينما لا يلاحظ أصدقاؤك أيّ فرق.")], "هم لم يلاحظوا", "friends"),
    (0, [("NARRATOR", "فماذا تفعل؟ استمع إلى تسجيلاتك أكثر، فالأذن تألف ما يتكرّر عليها.")], "كرّر وستألفه", "again"),
    (0, [("NARRATOR", "وتذكّر: هذا هو الصوت الذي يعرفه من يحبّونك.")], "يحبّونه هكذا", "love"),
    (0, [("NARRATOR", "واكتب لي في التعليقات: هل تحذف رسائلك الصوتية بعد سماعها؟")], "", "comment"),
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
