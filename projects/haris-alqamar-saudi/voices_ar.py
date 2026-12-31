"""يسجّل الجمل العربية (Chatterbox) ويتحقق من كل تسجيل بالتفريغ النصي. الاستعمال: voices_ar.py أرقام_الجمل مجلد_الإخراج [بداية_البذرة]"""
import difflib, json, os, re, sys
import librosa, numpy as np, soundfile as sf, torch
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D + "/../daily-common"); import voices as v
dl = json.load(open(D + "/dialogue.json", encoding="utf-8")); L = [l for s in dl["scenes"] for l in s]; G = v.Gen(); O = sys.argv[2]; s0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0
norm = lambda s: re.sub("[^\u0621-\u064a]", "", re.sub("[\u064b-\u0652\u0670]", "", s)).translate(str.maketrans("أإآٱىةؤئ", "ااااي" + "هوي"))
for i in map(int, sys.argv[1].split(",")):
    who, text = L[i][:2]; good = 0
    for k in range(s0, s0 + 5):
        torch.manual_seed(31 + k * 17); w = G.m.generate(text, language_id="ar", audio_prompt_path=f"{v.REFS}/{dl['voices'][who]}.wav", temperature=.6, exaggeration=.5, cfg_weight=.5); x = v.trim(w.squeeze(0).numpy()); d = len(x) / v.SR
        got = " ".join(q.text for q in G.asr.transcribe(librosa.resample(x.astype(np.float32), orig_sr=v.SR, target_sr=16000), language="ar", beam_size=3)[0]); s = difflib.SequenceMatcher(None, norm(text), norm(got)).ratio()
        print("R", f"{i:02d}", k, round(s, 2), round(d, 1), round(len(norm(text)) / d, 1), got, flush=True); sf.write(f"{O}/{i:02d}_{k}.wav", v.loud(x), v.SR); good += (s >= .93) + (s >= .99)
        if good >= 2: break
