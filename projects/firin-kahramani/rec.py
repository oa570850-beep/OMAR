"""rec.py مجلد [أرقام] [بذرة]: يسجّل الجمل، ويمكن تشغيل أكثر من نسخة معًا (كل نسخة تحجز جملة)"""
import difflib, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + "/../daily-common"); import voices as v, torch, librosa, numpy as np, soundfile as sf
C = json.load(open(D + "/cast.json")); L = [l for s in json.load(open(D + "/dialogue.json"))["scenes"] for l in s]; O = sys.argv[1]; os.makedirs(O, exist_ok=True); ids = list(map(int, sys.argv[2].split(","))) if len(sys.argv) > 2 else range(len(L)); s0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
G = v.Gen(); n = lambda s: re.sub(r"[^a-zçğıöşü0-9]", "", s.replace("İ", "i").replace("I", "ı").replace("â", "a").lower())
for i in ids:
    f = f"{O}/{i:03d}.wav"
    try: os.close(os.open(f"{O}/{i:03d}.{s0}.lock", os.O_CREAT | os.O_EXCL))
    except FileExistsError: continue
    who, text = L[i]; best = None; c = len(n(text))
    for k in range(4):
        torch.manual_seed(31 + s0 + k * 17); w = G.m.generate(text, language_id="tr", audio_prompt_path=f"{D}/../cast/refs/{C[who][0]}.wav", temperature=.6, exaggeration=.5 if who == "Anlatıcı" else .6, cfg_weight=.5); x = v.trim(w.squeeze(0).numpy()); d = len(x) / v.SR
        g = " ".join(q.text for q in G.asr.transcribe(librosa.resample(x.astype(np.float32), orig_sr=v.SR, target_sr=16000), language="tr", beam_size=3)[0]); s = difflib.SequenceMatcher(None, n(text), n(g)).ratio(); r = c / d; q = s - .03 * max(0, 7.5 - r) - .03 * max(0, r - 17)
        if best is None or q > best[0]: best = (q, x, s, r, g, k)
        if q >= .96: break
    sf.write(f, v.loud(best[1]), v.SR); print("R", i, who, round(best[2], 2), "cps", round(best[3], 1), "k", best[5], "|", best[4], flush=True)
