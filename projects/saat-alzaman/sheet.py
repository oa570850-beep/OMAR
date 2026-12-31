import sys,glob; from PIL import Image
f=sorted(glob.glob(sys.argv[1])); n=int(sys.argv[3]); w=int(sys.argv[4]); h=w*16//9; g=Image.new('RGB',(n*w,-(-len(f)//n)*h))
for i,p in enumerate(f): g.paste(Image.open(p).resize((w,h)),((i%n)*w,i//n*h))
g.save(sys.argv[2])
