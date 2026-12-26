"""voiceover_ai_studio.md: her karakter için AI Studio'ya yapıştırılacak metin (iki reels)."""
import script_short as A, script_short2 as B
P=dict(
 dz=("دنيز (الولد)","Zephyr","Read in Turkish as a lively 10-year-old boy in a cartoon: natural boyish child voice, quick, expressive, emotions change with each line."),
 el=("إليف (البنت)","Leda","Read in Turkish as a cheeky 12-year-old girl in a cartoon: high, bright, sweet voice, quick and very expressive."),
 bb=("الأب","Orus","Read in Turkish as a cartoon dad in his forties: deep, warm, a little grumpy, brisk and expressive."),
 an=("الأم","Sulafat","Read in Turkish as a cartoon mom in her thirties: warm, clear, playful, brisk pace."),
 tk=("Tokmak (المقبض)","Algenib","Read in Turkish as a magical talking door knocker: raspy, mischievous, theatrical."),
 cn=("Can (الصديق)","Laomedeia","Read in Turkish as an 8-year-old boy in a cartoon: high, friendly, a bit worried."),
 pt=("المدير","Fenrir","Read in Turkish as a loud, impatient cartoon boss."))
o=["# أصوات الريلزين في Google AI Studio","",
"1. افتح `aistudio.google.com/generate-speech` واختر **Single-speaker audio**.",
"2. لكل شخصية: اختر الصوت المذكور، والصق **Style instructions** ثم **النص** كما هو، وشغّل.",
"3. نزّل الملف وسمّه بالاسم المذكور، ثم أرسل الملفات السبعة هنا. أقصّ الجمل وأركّبها بنفسي.","",
"إن لم يعجبك صوت، فجرّب غيره من القائمة. المهم ألّا يتغيّر ترتيب الجمل."]
for b,(n,v,s) in P.items():
    L=[]
    for M in (A,B):
        for q in M.SCENES:
            for l in q["lines"]:
                if l[0]==b and l[2] not in L: L.append(l[2])
    o+=["",f"## {n}: الصوت **{v}**، الملف `{b}.wav`","","**Style instructions:**","```",s+" Leave a clear two-second silence between lines.","```",f"**النص ({len(L)} جمل):**","```","\n\n".join(L),"```"]
open("voiceover_ai_studio.md","w").write("\n".join(o)+"\n")
