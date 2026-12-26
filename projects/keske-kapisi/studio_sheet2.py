"""SESLER_BOLUM2.md: 2. uzun bölümün AI Studio metinleri + audio/gem/plan.json kayıtları (gbatch.py split s_<ad>)."""
import json, os, voice as V, script_long2 as M
P=dict(el=("إليف","Leda","a cheeky 12-year-old girl with a high, bright, sweet voice"),bb=("الأب","Orus","a cartoon dad in his forties, deep, warm and a little grumpy"),tk=("Tokmak (المقبض)","Algenib","a magical talking door knocker, raspy, mischievous and theatrical"),an=("الأم","Sulafat","a warm, clear cartoon mom in her thirties"),dz=("دنيز","Zephyr","a lively 10-year-old boy with a natural, boyish child voice"),ps=("القط Paşa","Charon","a pompous, sarcastic aristocratic old cat, deep smooth voice, dry humour"),cn=("Can","Laomedeia","a friendly 8-year-old boy with a high child voice"),og=("المعلمة","Kore","a kind, patient female school teacher in her thirties"))
TAG=dict(angry="annoyed",happy="excited",sad="softly, touched",shock="shocked",worry="nervous",sly="teasing",neutral="matter-of-fact")
D={}
for s in M.SCENES:
    for l in s["lines"]:
        if not os.path.exists(f"{V.H}/ses_final/{V.key(l[0],l[2])}.wav"): D.setdefault(l[0],{}).setdefault(l[2],l[3])
B=[]
for b in P:
    q=list(D.get(b,{}).items()); n=2 if len(q)>20 else 1; h=-(-len(q)//n)
    B+=[(b+(str(i+1) if n>1 else ""),b,q[i*h:(i+1)*h]) for i in range(n) if q]
o=["# أصوات الحلقة الثانية من Google AI Studio (دون مفتاح)","","1. افتح `aistudio.google.com/generate-speech` واختر **Single-speaker audio**.",f"2. لكل قسم من الأقسام الـ{len(B)}: اختر الصوت المذكور، والصق **Style instructions**، ثم الصق **النص** كما هو، واضغط Run.","3. نزّل الملف وسمّه بالاسم المذكور.",f"4. أرسل الملفات الـ{len(B)} هنا في المحادثة. القصّ والتركيب عليّ.","","لا تغيّر ترتيب الجمل، ولا تحذف الكلمات بين القوسين، فهي تحدّد الشعور."]
pl=V.H+"/audio/gem/plan.json"; d=json.load(open(pl)) if os.path.exists(pl) else {}
for i,(f,b,q) in enumerate(B,1):
    n,v,s=P[b]; d["s_"+f]=[b,[list(x) for x in q],"studio"]
    o+=["",f"## {i}. {n}: الصوت **{v}**، الملف `{f}.wav`","","**Style instructions:**","```",f"Native Turkish speaker: {s}. Fast, lively, very expressive animated-cartoon acting. Leave two seconds of silence between lines. Do not read the words in brackets.","```",f"**النص ({len(q)} جملة):**","```","\n\n".join(f"[{TAG[e]}] {t}" for t,e in q),"```"]
json.dump(d,open(pl,"w")); open("SESLER_BOLUM2.md","w").write("\n".join(o)+"\n"); print([(f,len(q)) for f,_,q in B],sum(len(q) for *_,q in B))
