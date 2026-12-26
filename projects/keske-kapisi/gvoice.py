"""Google AI Studio (Gemini TTS) sesleri. Anahtar GEMINI_KEY_FILE dosyasından okunur ("x-goog-api-key: ..."), asla depoya yazılmaz.
python gvoice.py short  → audio/v2/<hash>.wav"""
import sys,os,json,base64,time,re,urllib.request,urllib.error,concurrent.futures as cf
import numpy as np,soundfile as sf,voice as V
MODEL=os.environ.get("GEMINI_TTS_MODEL","gemini-3.8-flash-tts"); SR=24000; RAW=V.H+"/audio/gem/"; os.makedirs(RAW,exist_ok=True)
VO=dict(ps=("Charon","a pompous, sarcastic aristocratic old cat, deep smooth voice, dry humour"),og=("Kore","a kind, patient female school teacher in her thirties"),dz=("Zephyr","a lively 10-year-old boy with a natural, boyish child voice"),el=("Leda","a cheeky 12-year-old girl with a high, bright, sweet voice"),an=("Sulafat","a warm, clear cartoon mom in her thirties"),bb=("Orus","a cartoon dad in his forties, deep, warm and a little grumpy"),tk=("Algenib","a magical talking door knocker, raspy, mischievous and theatrical"),cn=("Laomedeia","a friendly 8-year-old boy with a high child voice"),pt=("Fenrir","a loud, impatient cartoon boss"))
EMO=dict(angry="annoyed and fired up",happy="excited and happy",sad="soft, touched, close to tears",shock="shocked and amazed",worry="nervous and hesitant",sly="playful and teasing",neutral="natural and conversational")
def tts(text,voice,style,tries=6):
    body=dict(contents=[dict(parts=[dict(text=f"# AUDIO PROFILE\n{style}\n## DIRECTOR'S NOTES\nNative Turkish speaker. Fast, lively, very expressive animated-cartoon acting. Each line is a separate take with its own emotion; leave two seconds of silence between lines.\n## TRANSCRIPT\n{text}")])],generationConfig=dict(responseModalities=["AUDIO"],speechConfig=dict(voiceConfig=dict(prebuiltVoiceConfig=dict(voiceName=voice)))))
    k,v=open(os.environ["GEMINI_KEY_FILE"]).read().split(": ",1)
    for a in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",json.dumps(body).encode(),{"Content-Type":"application/json",k:v}),timeout=150); d=json.load(r)
            p=d["candidates"][0]["content"]["parts"][0]["inlineData"]; b=base64.b64decode(p["data"])
            if b[:4]==b"RIFF":
                import io; return sf.read(io.BytesIO(b))[0]
            return np.frombuffer(b,"<i2").astype(float)/32768
        except urllib.error.HTTPError as e:
            m=e.read().decode(); w=re.search(r'retry in ([\d.]+)s',m)
            if "per day" in m or e.code not in(429,500,503) or a==tries-1: raise RuntimeError(f"{e.code} {m[:900]}")
            time.sleep(min(62,float(w[1])+1) if w else 4*(a+1))
        except (KeyError,IndexError): time.sleep(1)
    raise RuntimeError("ses gelmedi: "+text)
def finish(x,b):
    x=V.trim(x); x=x*.09/(np.sqrt(np.mean(x**2))+1e-9); return x/max(1,np.abs(x).max()/.96)
TAG=dict(angry="annoyed",happy="excited",sad="softly, touched",shock="shocked",worry="nervous",sly="teasing",neutral="matter-of-fact")
def main():
    ep=sys.argv[1]; M=__import__("script_"+ep); only=sys.argv[2:]; by={}
    for s_ in M.SCENES:
        for l in s_["lines"]: by.setdefault(l[0],{}).setdefault(l[2],l[3])
    def one(b):
        p=f"{RAW}{ep}_{b}.wav"
        if os.path.exists(p) and b not in only: return b,"var"
        x=tts("\n\n[long pause]\n\n".join(f"[{TAG[e]}] {t}" for t,e in by[b].items()),*VO[b]); sf.write(p,x,SR); return b,round(len(x)/SR,1)
    with cf.ThreadPoolExecutor(3) as ex:
        for f in [ex.submit(one,b) for b in by if not only or b in only]:
            try: print(*f.result(),flush=True)
            except Exception as e: print("HATA",e,flush=True)
if __name__=="__main__": main()
