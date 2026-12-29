# يجمع اللعبة وصورها ومكتبة الرسم في ملف واحد يعمل دون إنترنت:  python3 build.py مسار/three.min.js
import sys,os
d=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(f,encoding='utf8').read()
s=rd(os.path.join(d,'index.html'));put=lambda s,a,b:(s.replace(a,'<script>'+b.replace('</script','<\\/script')+'</script>') if s.count(a)==1 else sys.exit('لم أجد '+a))
s=put(s,'<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js"></script>',rd(sys.argv[1]))
s=put(s,'<script src="art.js"></script>',rd(os.path.join(d,'art.js')))
open(os.path.join(d,'رالي الكثبان-واقعية.html'),'w',encoding='utf8').write(s)
