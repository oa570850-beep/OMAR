"""مزامنة المشاهد مع التعليق الصوتي: يقرأ audio/narration.wav ويكتب durations.json.
يكتشف الوقفات بـ silencedetect، ثم يختار بالبرمجة الديناميكية ١٠ نقاط قطع (بين ١١ جملة)
تجعل مدة كل مشهد أقرب ما تكون إلى نصيبه المتوقَّع من عدد كلمات جملته.
بعده: python3 animate.py && python3 edit.py
"""
import json
import os
import re
import subprocess

DIR = os.path.dirname(os.path.abspath(__file__))
WAV = os.path.join(DIR, "audio", "narration.wav")
LEAD, TAIL = 0.3, 1.0


def main():
    text = open(os.path.join(DIR, "script.md"), encoding="utf-8").read()
    words = [len(s.split()) for s in re.findall(r"\*\*التعليق الصوتي:\*\* (.*)", text)]
    n = len(words)
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", WAV],
                                 capture_output=True, text=True, check=True).stdout)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", WAV, "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    # منتصف كل وقفة داخلية مرشّح للقطع
    cands = [(a + b) / 2 for a, b in zip(st, en) if 0.5 < a < total - 0.5]
    assert len(cands) >= n - 1, f"وقفات قليلة: {len(cands)}"
    W = sum(words)
    target = [0.0]
    for w in words:
        target.append(target[-1] + total * w / W)
    # dp[i][j]: أقل خطأ عند جعل المرشّح j نهايةَ الجملة i
    INF = float("inf")
    m = len(cands)
    dp = [[INF] * m for _ in range(n - 1)]
    back = [[-1] * m for _ in range(n - 1)]
    for j in range(m):
        dp[0][j] = (cands[j] - target[1]) ** 2
    for i in range(1, n - 1):
        best, bj = INF, -1
        for j in range(m):
            if j - 1 >= 0 and dp[i - 1][j - 1] < best:
                best, bj = dp[i - 1][j - 1], j - 1
            if best < INF:
                dp[i][j] = best + (cands[j] - target[i + 1]) ** 2
                back[i][j] = bj
    j = min(range(m), key=lambda k: dp[n - 2][k])
    cuts = []
    for i in range(n - 2, -1, -1):
        cuts.append(cands[j])
        j = back[i][j]
    cuts = cuts[::-1]
    bounds = [0.0] + cuts + [total]
    durs = {str(i + 1): round(bounds[i + 1] - bounds[i] + (LEAD if i == 0 else 0) + (TAIL if i == n - 1 else 0), 2)
            for i in range(n)}
    json.dump({"lead": LEAD, "durations": durs}, open(os.path.join(DIR, "durations.json"), "w"), indent=1)
    print("cuts:", [round(c, 2) for c in cuts])
    print("durations:", durs)


if __name__ == "__main__":
    main()
