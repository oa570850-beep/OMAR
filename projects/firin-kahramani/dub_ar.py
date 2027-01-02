"""دبلجة عربية مجانية: dub_ar.py rec مجلد [رقم،رقم… بذرة]  (135 = جملة الافتتاحية؛ يمكن تشغيل أكثر من نسخة معًا)   ثم   dub_ar.py mix مجلد → dublaj-arapca.mp3 بطول firinci-kahraman-yazisiz.mp4 تمامًا"""
import difflib, json, os, re, subprocess, sys
import numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D + "/../daily-common", D + "/../cast"]
A = json.load(open(D + "/dialogue.ar.json", encoding="utf-8")); TX = A["lines"] + [A["hook"]]; T = json.load(open(D + "/timeline.json", encoding="utf-8")); L = T["lines"]; H = len(L); O = sys.argv[2]; os.makedirs(O, exist_ok=True)
C = json.load(open(D + "/cast.json")); SM = {118, 121}; WHO = [l["who"] for l in L] + ["Anlatıcı"]; cast = lambda w: C[w]; SR = 48000
DUR = [(L[i + 1]["t0"] if i + 1 < H else T["total"]) - l["t0"] - .15 for i, l in enumerate(L)] + [1.8]
if sys.argv[1] == "rec":
    import voices as v, torch, librosa
    G = v.Gen(); n = lambda s: re.sub("[^\u0621-\u064a]", "", re.sub("[\u064b-\u0652\u0670]", "", s)).translate(str.maketrans("أإآٱىةؤئ", "ااااي" + "هوي"))
    for i in (map(int, sys.argv[3].split(",")) if len(sys.argv) > 3 else [H, *range(H)]):
        try: os.close(os.open(f"{O}/{i:03d}.{sys.argv[4] if len(sys.argv) > 4 else 0}.lock", os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        best = None
        for k in range(5):
            torch.manual_seed(31 + k * 17 + int(sys.argv[4] if len(sys.argv) > 4 else 0)); x = v.trim(G.m.generate(TX[i], language_id="ar", audio_prompt_path=f"{D}/../cast/refs/{cast(WHO[i])[0]}.wav", temperature=.6, exaggeration=.5, cfg_weight=.5).squeeze(0).numpy()); d = len(x) / v.SR
            g = " ".join(q.text for q in G.asr.transcribe(librosa.resample(x.astype(np.float32), orig_sr=v.SR, target_sr=16000), language="ar", beam_size=3)[0]); s = difflib.SequenceMatcher(None, n(TX[i]), n(g)).ratio(); q = s - max(0, d / DUR[i] - 1.12)
            if best is None or q > best[0]: best = (q, x, s, d, g, k)
            if q >= (.97 if k < 1 else .9): break
        sf.write(f"{O}/{i:03d}.wav", v.loud(best[1]), v.SR); print("R", i, WHO[i], round(best[2], 2), f"{best[3]:.1f}/{DUR[i]:.1f}s", "k", best[5], best[4], flush=True)
else:
    from vt import warp
    ff = lambda x, sr, af, ch=1: np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
    V = np.zeros(int(T["total"] * SR), np.float32)
    for i in range(H + 1):
        x, sr = sf.read(f"{O}/{i:03d}.wav"); ref, pit, fo, *fx = cast(WHO[i]); pit, fo, fx = (1.45, 1.06, []) if i in SM else (pit, fo, fx); x = warp(x, sr, pit, fo, 1.08) if (pit, fo) != (1, 1) else x
        r = len(x) / sr / DUR[i]; old = (L[i]["t1"] - L[i]["t0"]) if i < H else 1.6; tempo = max(r, 1) if r > 1 else float(np.clip(len(x) / sr / old, .9, 1))
        x = ff(x, sr, ",".join(([f"rubberband=tempo={tempo:.4f}"] if abs(tempo - 1) > .01 else []) + fx + ["highpass=f=70"])); x = x[:int((DUR[i] + .12) * SR)]; x *= .09 / np.sqrt(np.mean(x ** 2)); x[-480:] *= np.linspace(1, 0, 480); print(i, WHO[i], "tempo", round(tempo, 2), "!" if tempo > 1.15 else "")
        if i == H: sf.write(D + "/audio/hook_ar.wav", x, SR)
        else: a = int(L[i]["t0"] * SR); V[a:a + len(x)] += x[:len(V) - a]
    sf.write(D + "/audio/voice_ar.wav", V, SR); m = open(D + "/mix.py", encoding="utf-8").read(); assert "/audio/voice.wav" in m
    exec(compile(m.replace("/audio/voice.wav", "/audio/voice_ar.wav").replace("/audio/mix.wav", "/audio/mix_ar.wav").replace("/audio/m.f32", "/audio/m_ar.f32"), D + "/mix.py", "exec"), {"__file__": D + "/mix.py", "__name__": "__main__"})
    subprocess.run([sys.executable, D + "/../hook/mix_hook.py", "firin-kahramani"], check=True, env={**os.environ, "VOICE": D + "/audio/hook_ar.wav", "OUTW": D + "/audio/hook_mix_ar"})
    dur = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", D + "/firinci-kahraman-yazisiz.mp4"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", D + "/audio/hook_mix_ar.wav", "-i", D + "/audio/mix_ar.wav", "-filter_complex", "[0:a]atrim=0:2,asetpts=N/SR/TB[a];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1,apad[o]", "-map", "[o]", "-t", dur, "-c:a", "libmp3lame", "-b:a", "256k", D + "/dublaj-arapca.mp3"], check=True); print("dur", dur)
