"""سيناريو الريلز من dialogue.json (حوار بين الشخصيات، وراوٍ قليل الكلام، بلا مقدمة)."""
import importlib.util
import json
import os

DIR = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(DIR, "dialogue.json"), encoding="utf-8"))

TITLE = D["title"]
HOOK_BIG = ("", "")
HOOK_VOICE = ""
HOOK_DESC = "بلا مقدمة."
CHAPTERS = {0: "القصة"}
S = [(0, " ".join(f"{w}: «{t}»" if w != "راوي" else t for w, t, *_ in sc), ttl, "")
     for sc, ttl in zip(D["scenes"], D["titles"])]

if __name__ == "__main__":
    _s = importlib.util.spec_from_file_location("dc", os.path.join(DIR, "..", "daily-common", "common.py"))
    _c = importlib.util.module_from_spec(_s)
    _s.loader.exec_module(_c)
    _c.write_script(DIR, TITLE, HOOK_BIG, HOOK_VOICE, HOOK_DESC, CHAPTERS, S)
