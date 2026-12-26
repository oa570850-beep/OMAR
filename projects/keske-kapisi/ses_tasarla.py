import torch,soundfile as sf,sys,time,os
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16 if "bf" in sys.argv else torch.float32,attn_implementation="sdpa")
T="Hey, wait a second! You're not going to believe what just happened to me today. I opened the door, and there it was!"
V=dict(
 kiz="Cartoon voice of a lively 9-year-old little girl. High-pitched, bright, sweet and clear child voice, cheeky and very expressive, fast energetic pace.",
 oglan="Cartoon voice of a 10-year-old boy. Light, natural, slightly husky boyish child voice, energetic, curious and expressive, fast pace.",
 baba="Cartoon dad in his forties. Deep, warm, slightly rough baritone male voice, grumpy but lovable, expressive, brisk pace.",
 anne="Cartoon mom in her thirties. Warm, clear, natural female voice, caring with a playful edge, expressive, brisk pace.",
 tokmak="A magical talking door knocker in a cartoon. Theatrical, raspy, mischievous older male character voice, playful and dramatic.",
 can="Cartoon voice of a cheerful 8-year-old boy, high, slightly nasal, friendly and excited child voice, fast pace.",
 patron="Cartoon evil boss. Loud, booming, nasal, arrogant heavy-set middle-aged male voice, impatient.")
os.makedirs("des",exist_ok=True)
for k,d in V.items():
    if os.path.exists(f"des/{k}.wav"): continue
    t=time.time(); torch.manual_seed(3); w,sr=m.generate_voice_design(text=T,language="English",instruct=d,max_new_tokens=160); sf.write(f"des/{k}.wav",w[0],sr); print(k,len(w[0])/sr,time.time()-t,flush=True)
