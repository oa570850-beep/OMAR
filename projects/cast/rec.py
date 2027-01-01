"""rec.py مشروع[:أرقام] ... مجلد : يسجّل جمل الشخصيات بأصوات cast.json، ويختار أوضح تسجيل وأقربه إلى المدة الأصلية"""
import difflib, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + "/../daily-common"); import voices as v, torch, librosa, numpy as np, soundfile as sf
C = json.load(open(D + "/cast.json")); O = sys.argv[-1]; G = v.Gen(); n = lambda s: re.sub(r"[^a-zçğıöşü0-9]", "", s.replace("İ", "i").replace("I", "ı").lower())
for a in sys.argv[1:-1]:
    p, _, ids = a.partition(":"); L = json.load(open(f"{D}/../{p}/timeline.json"))["lines"]; os.makedirs(f"{O}/{p}", exist_ok=True)
    for i in (map(int, ids.split(",")) if ids else range(len(L))):
        l = L[i]; f = f"{O}/{p}/{i:02d}.wav"
        if l["who"] not in C[p] or (os.path.exists(f) and not ids): continue
        best = None; d0 = l["t1"] - l["t0"]
        for k in range(6):
            torch.manual_seed(31 + k * 17 + (500 if ids else 0)); w = G.m.generate(l["text"], language_id="tr", audio_prompt_path=f"{D}/refs/{C[p][l['who']][0]}.wav", temperature=.6, exaggeration=.5, cfg_weight=.5); x = v.trim(w.squeeze(0).numpy()); d = len(x) / v.SR
            g = " ".join(q.text for q in G.asr.transcribe(librosa.resample(x.astype(np.float32), orig_sr=v.SR, target_sr=16000), language="tr", beam_size=3)[0]); s = difflib.SequenceMatcher(None, n(l["text"]), n(g)).ratio(); r = d / d0; q = s - .5 * max(0, abs(np.log(r)) - .16)
            if best is None or q > best[0]: best = (q, x, s, r, g, k)
            if q >= .97: break
        sf.write(f, v.loud(best[1]), v.SR); print("R", p, i, l["who"], round(best[2], 2), "dur", round(best[3], 2), "k", best[5], best[4], flush=True)
