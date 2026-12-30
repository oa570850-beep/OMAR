# يجمع خرائط الأرقام (paint/*-f.png) في ملفات قليلة flats/N.js لأن النسخة المنشورة لا تقبل أكثر من 512 ملفا
# التشغيل: python3 tools/build-flats.py  (بعد اضافة اي لوحة)
import base64,glob,json,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); N=10
fs=sorted(glob.glob(D+"/paint/*-f.png")); ks=[os.path.basename(f)[:-6] for f in fs]
os.makedirs(D+"/flats",exist_ok=True); [os.remove(f) for f in glob.glob(D+"/flats/*.js")]
for i in range(0,len(fs),N):
    open(f"{D}/flats/{i//N}.js","w").write("Object.assign(FLATS,"+json.dumps({k:base64.b64encode(open(f,'rb').read()).decode() for k,f in zip(ks[i:i+N],fs[i:i+N])},separators=(',',':'))+");\n")
open(D+"/flats/index.js","w").write("// يولّده tools/build-flats.py: رقم الملف الذي فيه خريطة كل لوحة\nconst FLATS={},FLAT_AT="+json.dumps({k:i//N for i,k in enumerate(ks)},separators=(',',':'))+";\n")
print(len(ks),"maps in",len(glob.glob(D+"/flats/*.js")),"files")
