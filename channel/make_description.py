"""يكتب youtube_description.md لفيديو طويل: يملأ توقيتات الفصول من timeline.json ومدة الخطّاف.
الاستعمال: python3 make_description.py <مجلد المشروع> <ملف القالب>
في القالب يُستبدل {CHAPTERS} بقائمة الفصول.
"""
import importlib.util
import json
import os
import subprocess
import sys

proj, tpl = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("ms", os.path.join(proj, "make_script.py"))
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
intro = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              os.path.join(proj, "audio", "intro.wav")], capture_output=True, text=True).stdout)
hook = max(3.0, intro + 0.9)
starts = json.load(open(os.path.join(proj, "timeline.json")))["chapter_starts"]
lines = []
for c, name in M.CHAPTERS.items():
    t = 0 if c == 0 else starts[str(c)] + hook
    label = name.split(": ", 1)[-1].strip("«»")
    lines.append(f"{int(t // 60)}:{int(t % 60):02d} {label}")
out = open(tpl, encoding="utf-8").read().replace("{CHAPTERS}", "\n".join(lines))
open(os.path.join(proj, "youtube_description.md"), "w", encoding="utf-8").write(out)
print("\n".join(lines))
