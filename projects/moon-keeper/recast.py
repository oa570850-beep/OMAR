"""يستبدل جمل الشخصيات بتسجيلات مختارة ويعيد بناء audio/ch0.wav و lines.json. الاستعمال: recast.py ملف0 ملف1 … (بترتيب جمل الشخصيات)"""
import json, os, sys
import numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(D + "/audio/lines.json", encoding="utf-8")); x, sr = sf.read(D + "/audio/ch0.wav", dtype="float32")
takes = iter(sys.argv[1:]); out = []; T = 0.0
for l in L:
    if l["who"] == "راوي": y = x[int(l["t0"] * sr):int(l["t1"] * sr)]
    else:
        y, r = sf.read(next(takes), dtype="float32")
        if r != sr: y = np.interp(np.arange(int(len(y) * sr / r)) * r / sr, np.arange(len(y)), y).astype(np.float32)
    l["t0"] = round(T, 3); l["t1"] = round(T + len(y) / sr, 3); g = np.zeros(int(.4 * sr), np.float32); out += [y, g]; T += (len(y) + len(g)) / sr
sf.write(D + "/audio/ch0.wav", np.concatenate(out), sr); json.dump(L, open(D + "/audio/lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
