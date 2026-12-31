"""يبني audio/ch0.wav و lines.json من التسجيلات المختارة، بترتيب الجمل."""
import json, os, sys
import numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__)); L = [l for s in json.load(open(D + "/dialogue.json", encoding="utf-8"))["scenes"] for l in s]; assert len(sys.argv) - 1 == len(L)
out, J, T = [], [], 0.0
for (who, text), p in zip(L, sys.argv[1:]):
    y, sr = sf.read(p, dtype="float32"); J.append(dict(who=who, text=text, t0=round(T, 3), t1=round(T + len(y) / sr, 3))); g = np.zeros(int(.4 * sr), np.float32); out += [y, g]; T += (len(y) + len(g)) / sr
sf.write(D + "/audio/ch0.wav", np.concatenate(out), sr); json.dump(J, open(D + "/audio/lines.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
