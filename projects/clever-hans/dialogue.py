"""أصوات الشخصيات، والحوار المستخرج من make_script.SC."""
from make_script import SC

# الاسم ← (مرجع الصوت، رفع الطبقة، لون الترجمة BGR)
VOICES = {
    "N": ("narrator", 1.0, None),
    "ف": ("deep", 1.0, "7FE0FF"),
    "ب": ("young", 1.0, "FFC878"),
    "ش": ("kareem", 1.0, "8CE68C"),
    "س": ("default", 1.0, "D8A0FF"),
    "ر": ("deep", 1.07, "C8C8C8"),
    "ط": ("young", 1.32, "8CB4FF"),
    "م": ("kareem", 0.92, "F0E68C"),
}
LABELS = {"ف": "فون أوستن", "ب": "بفونغست", "ش": "شتومبف", "س": "سيدة", "ر": "رجل", "ط": "طفل", "م": "مدير السيرك"}

D = {}
for n, (_, _, ls) in enumerate(SC, 1):
    D[n] = [(p[0], p[1], int(p[2]) if len(p) > 2 else None) for p in (l.split("|") for l in ls)]
